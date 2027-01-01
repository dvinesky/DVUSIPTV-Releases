import csv
import gzip
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from xml.etree.ElementTree import iterparse

SOURCE_URL = "https://iptv-epg.org/files/epg-us.xml.gz"
ROOT = Path(__file__).resolve().parents[1]
MAPPINGS = ROOT / "epg" / "mappings.json"
MAPPINGS_CSV = ROOT / "epg" / "mappings.csv"
OUTPUT = ROOT / "epg" / "channels"
CHANNEL_INDEX_OUTPUT = ROOT / "epg" / "source-channels"
XMLTV_TIME = re.compile(r"^(\d{14})(?:\s*([+-]\d{4}|Z))?.*$")
SOURCES = {
    "us": ["https://iptv-epg.org/files/epg-us.xml.gz"],
    "ca": ["https://iptv-epg.org/files/epg-ca.xml.gz"],
    "gb": [
        "https://iptv-epg.org/files/epg-uk.xml.gz",
        "https://iptv-epg.org/files/epg-gb.xml.gz",
    ],
}
SOURCE_ALIASES = {
    "uk": "gb",
}


def parse_time(value):
    match = XMLTV_TIME.match((value or "").strip())
    if not match:
        return 0
    local = datetime.strptime(match.group(1), "%Y%m%d%H%M%S")
    offset = match.group(2) or "+0000"
    if offset == "Z":
        tz = timezone.utc
    else:
        sign = 1 if offset[0] == "+" else -1
        minutes = int(offset[1:3]) * 60 + int(offset[3:5])
        tz = timezone(sign * timedelta(minutes=minutes))
    return int(local.replace(tzinfo=tz).timestamp())


def open_source_with_fallback(source_name, urls):
    last_error = None
    for url in urls:
        print(f"Downloading {source_name.upper()} EPG source from {url}")
        request = Request(url, headers={"User-Agent": "DVUSIPTV-EPG-builder/1.0"})
        try:
            return urlopen(request, timeout=180), url
        except (HTTPError, URLError, OSError) as exc:
            print(f"Warning: failed to download {url}: {exc}", file=sys.stderr)
            last_error = exc
    raise last_error


def main():
    mappings = {}
    with MAPPINGS_CSV.open(newline="", encoding="utf-8") as mapping_file:
        reader = csv.DictReader(mapping_file)
        required = {"provider_stream_id", "external_xmltv_id", "provider_name", "source"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"mappings.csv must contain columns: {', '.join(sorted(required))}")
        for line_number, row in enumerate(reader, start=2):
            if None in row or any(not (row.get(column) or "").strip() for column in required):
                raise ValueError(f"Invalid mappings.csv row at line {line_number}: expected 4 populated columns")
            stream_id = row["provider_stream_id"].strip()
            if not stream_id.isdigit():
                raise ValueError(f"Invalid provider_stream_id at line {line_number}: {stream_id}")
            raw_source = row["source"].strip().lower()
            normalized_source = SOURCE_ALIASES.get(raw_source, raw_source)
            mappings[stream_id] = {
                "provider_name": row["provider_name"].strip(),
                "external_xmltv_id": row["external_xmltv_id"].strip(),
                "source": normalized_source,
            }
    MAPPINGS.write_text(
        json.dumps(dict(sorted(mappings.items(), key=lambda item: int(item[0]))), indent=2) + "\n",
        encoding="utf-8",
    )
    now = datetime.now(timezone.utc)
    start_window = int((now - timedelta(hours=12)).timestamp())
    end_window = int((now + timedelta(days=8)).timestamp())
    entries = {stream_id: [] for stream_id in mappings}
    updated_sources = set()

    for source_name, source_urls in SOURCES.items():
        wanted = {}
        for stream_id, item in mappings.items():
            if item["source"] == source_name:
                wanted.setdefault(item["external_xmltv_id"], []).append(stream_id)
        try:
            response, used_url = open_source_with_fallback(source_name, source_urls)
        except Exception as exc:
            if not wanted:
                print(
                    f"Warning: skipping optional unmapped source {source_name.upper()} after error: {exc}",
                    file=sys.stderr,
                )
                continue
            print(
                f"Warning: keeping existing channel files for {source_name.upper()} after download error: {exc}",
                file=sys.stderr,
            )
            continue

        channel_index = []
        with response:
            with gzip.GzipFile(fileobj=response) as source:
                for event, element in iterparse(source, events=("end",)):
                    if element.tag == "channel":
                        names = [
                            (child.text or "").strip()
                            for child in element
                            if child.tag == "display-name" and (child.text or "").strip()
                        ]
                        if names and element.attrib.get("id"):
                            channel_index.append({"id": element.attrib["id"], "names": names})
                        element.clear()
                        continue
                    if element.tag == "programme":
                        external_id = element.attrib.get("channel", "")
                        stream_ids = wanted.get(external_id, [])
                        if stream_ids:
                            start = parse_time(element.attrib.get("start"))
                            stop = parse_time(element.attrib.get("stop"))
                            if start > 0 and stop > start and stop >= start_window and start <= end_window:
                                title = element.findtext("title", default="").strip()
                                description = element.findtext("desc", default="").strip()
                                if title:
                                    for stream_id in stream_ids:
                                        entries[stream_id].append({
                                            "id": f"filtered:{stream_id}:{start}",
                                            "epg_id": external_id,
                                            "title": title,
                                            "description": description,
                                            "metadataSource": "external_filtered",
                                            "fetchedAtMillis": int(now.timestamp() * 1000),
                                            "start_timestamp": str(start),
                                            "stop_timestamp": str(stop),
                                        })
                        element.clear()

        CHANNEL_INDEX_OUTPUT.mkdir(parents=True, exist_ok=True)
        (CHANNEL_INDEX_OUTPUT / f"{source_name}.json").write_text(
            json.dumps(channel_index, separators=(",", ":")), encoding="utf-8"
        )
        updated_sources.add(source_name)
        print(f"{source_name}: {len(channel_index)} EPG channels indexed ({used_url})")

    if not updated_sources:
        raise RuntimeError("All EPG sources failed to download")

    OUTPUT.mkdir(parents=True, exist_ok=True)
    for stream_id, item in mappings.items():
        if item["source"] not in updated_sources:
            continue
        programs = entries[stream_id]
        programs.sort(key=lambda program: int(program["start_timestamp"]))
        (OUTPUT / f"{stream_id}.json").write_text(json.dumps(programs, separators=(",", ":")), encoding="utf-8")
        print(f"{stream_id}: {len(programs)} programs")


if __name__ == "__main__":
    main()

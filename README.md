# DVUSIPTV Releases

Public APK releases for DVUSIPTV.
DVUSIPTV Releases

## External EPG mappings

Edit `epg/mappings.csv` to add or correct a mapping. The columns are:

```text
provider_stream_id,external_xmltv_id,provider_name,source
176012,CinemaxActionPacific.us,USA Cinemax Action West,us
123456,SomeCanadianChannel.ca,USA Example Canada,ca
```

The supported sources are `us`, `ca`, and `gb`, corresponding to `epg-us.xml.gz`, `epg-ca.xml.gz`, and `epg-uk.xml.gz` (with `epg-gb.xml.gz` fallback). The app reads the generated `epg/mappings.json` at runtime, so mapping changes do not require an APK rebuild or version update. A push to `epg/mappings.csv` automatically rebuilds the small per-channel EPG files.

Latest release: v2.0.2

Downloader APK link:
`https://dvinesky.github.io/DVUSIPTV-Releases/DVUSIPTV.apk`

Detailed user guide:
[USER_GUIDE.md](USER_GUIDE.md)

v2.0.2 notes:
- **Local Channels by US State:** Unified all US local broadcast categories (ABC, CBS, FOX, NBC, CW, PBS, MyNetworkTV) under `Local Channels` with a D-pad-friendly horizontal State Picker Bar in Live TV and TV Guide, per-state `Local • <State>` filters in Multi-View, automatic home-state memory, and callsign-based disambiguation for duplicate US city names.
- **Sports-first Multi-View picker:** Redesigned the Multi-View channel picker with `Sports` (live games, scores, league tabs, and watchable feeds), `Favorites`, `Categories`, and `Search` tabs, plus 1-click **Fill Live Games** and auto-advance across empty tiles.
- **Configurable auto-refresh intervals:** Choose how often Movies & Series refresh automatically (`6`, `12`, `18`, or `24 Hours`; default `12 Hours`) and how often Live TV & Sports refresh automatically (`2`, `4`, `6`, or `12 Hours`; default `6 Hours`) in Settings, plus a **Refresh Live Channels Now** button.
- **Richer VOD artwork & descriptions:** Automatically enriches missing or placeholder movie/series/episode descriptions (such as bare `S01E01` labels) and missing posters/backdrops from public metadata sources, and automatically fails over broken provider artwork URLs across alternate panel hosts.

v2.0.1 notes:
- Fixed intermittent crashes (`SQLITE_BUSY` database lock) when opening Sports and selecting live channels while catalog refresh, EPG updates, and background cloud sync ran simultaneously.
- Unified the SQLite database and app container into a single shared process instance with a 30-second WAL busy timeout, and chunked XMLTV guide writes into short transactions so background guide updates never interrupt playback.

v2.0.0 notes:
- Redesigned Movies and Series screens with 3 selectable browse layouts — Sidebar Grid (default), Spotlight Grid, and Cinematic Rows (Netflix-style hero & carousels). Switch layouts anytime from the top-right View button or in Settings > Movies & Series Layout.
- Redesigned Movie Details and Series Details screens with cinematic backdrops, rating/year/genre badges, clearer Season tabs, and improved episode browsing.
- Brand-new Sports Hub with Live Now and Upcoming game cards, live ESPN scores and game clocks, league tabs (All, NFL, NBA, NHL, MLB, NCAAF, NCAAB, Soccer, MMA/UFC, Racing/NASCAR, Darts, and more), and automatic background refresh when returning to Sports.
- Full SQLite catalog & EPG speed overhaul (Room v9): indexed SQLite storage for Live TV, Movies, Series, and EPG schedules eliminates slow loading and out-of-memory crashes on low-RAM Android TV & Fire TV devices, with instant category/sort queries and automatic Newest-first backfill for upgraded boxes.
- Faster EPG loading with a streaming single-pass XMLTV parser, batched SQLite schedule lookups, and background EPG pre-warming.
- Fixed Auto-Play Next Episode stalling on "Preparing playback" after the Series UI redesign.

v1.4.21 notes:
- Fixed movies and episodes restarting from the beginning after buffering, network drops, premature stream ends, or Retry by preserving the current playback/seek timestamp across all retries and URL failover.
- Coalesced rapid fast-forward and rewind presses so scrubbing updates the seek timer bar immediately and sends one clean seek request to the provider instead of triggering disconnects.
- Improved VOD playback resilience with longer HTTP timeouts (15s connect / 25s read), progress-aware 25s buffer stall detection, mid-playback retries on the working URL before failover, CBR seeking support, and a 30-second back-buffer for instant rewinds.

v1.4.20 notes:
- Added Random Movie on the Movies screen with a category picker so you can play a random movie from All Movies, the current category, or any chosen movie category (for example, Horror or Comedy).
- Added an in-player Next Random button during Random Movie playback to roll another non-repeating movie from the same category.
- Fixed accidental auto-favoriting on TV boxes by focusing Play Movie / Resume Movie on Movie Details and Seasons/Episodes on Series Details instead of Add Favorite.
- Fixed mobile and touch fullscreen playback so Exit Player and Android system bars stay hidden during playback and appear only when tapping the video.
- Fixed exact cross-device Cloud Favorites sync with deterministic default group ID mapping, proper re-add revival, custom-group deletion pruning, and serialized background sync.

v1.4.19 notes:
- Batched SQLite EPG lookups across all channels and restored sports channels and categories in Live TV and Guide.

v1.4.18 notes:
- Prevented deleted favorites, favorite groups, and Continue Watching items from reappearing after cloud sync.
- Updated player controls: instant Back exit, 10-second D-pad left/right seek with a dedicated seek timer bar when controls are hidden, +30s/-30s overlay buttons retained, and controls opened on Select.
- Added in-app APK update installer flow and persisted dismissed update versions.

v1.4.17 notes:
- Fixed stale EPG schedules & automatic XMLTV expiration refresh: accurately detects when channel schedules expire or have fewer than 4 hours remaining, automatically refreshing in the background.
- Removed invalid "Upcoming" fallback: channels whose previous broadcasts have ended no longer erroneously show yesterday's programs labeled as upcoming; displays accurate current program spans or "No Guide Info".
- Real-time EPG updates: Guide and Live TV now automatically refresh active channel rows in real-time when fresh EPG data finishes syncing.
- Fixed Guide category loading: optimized channel batching and cached guide lookups to ensure instant rendering across all categories without blocking.
- Timezone & timestamp accuracy: unified UTC and epoch second/millisecond parsing across all EPG sources for precise on-air times.

v1.4.16 notes:
- Fixed missing channel rows: full 9,470 live streams seeded to SQLite catalog, ensuring all channels across USA Entertainment, USA Movies Channels, and all categories display in Guide and Live TV.
- Resolved stale XMLTV EPG caching: channels like AMC+, AMC, Cinemax, Cinevault now reliably load and render full multi-program schedules from SQLite without showing 'No Guide Info'.
- Eliminates main-thread freeze: optimized channel filtering, eliminated redundant regex passes, and introduced Schwartzian transforms for instantaneous sorting on Android TV hardware.
- Live TV & Guide footer preview: displays currently airing program title, air times, and descriptions directly when focused on the channel tile.

v1.4.15 notes:
- SQLite-backed EPG & Stream caching: instantaneous channel guide lookups using batched Room queries (`xmltvDao.getProgramsForChannels`) for zero-lag display.
- Isolated Live TV and Sports category persistence: opening Live TV always restores Live TV categories/default view, and opening Sports always restores Sports categories/default view without cross-contamination.
- Channel cards in Live TV & Sports display live program titles, time ranges, and upcoming broadcasts directly on cards.
- Dynamic VOD backdrops & movie/series ratings display.
- Fixes cloud synchronization across devices for Recently Watched, Continue Watching, Favorites, Favorite Groups, Multiview Presets, and Settings:
  - Adds debounce and concurrency mutex locks to prevent hitting cloud rate limits on app startup.
  - Fixes cloud outbox draining and handles non-existent or conflicting mutations gracefully.
  - Automatically syncs and refreshes cloud state upon entering Home and foregrounding the app.
- Sports enhancements:
  - Adds dedicated Sports hero card on the main Home screen with custom artwork.
  - Sports categories sort alphabetically by default, including virtual NFL (with expandable game subcategories) and NASCAR groupings.
  - Optimizes sports channel loading to prevent blocking on XMLTV guide parsing.

v1.4.14 notes:
- Refreshes the media player D-pad behavior: left/right seeks while the overlay is hidden and navigates overlay options while it is visible.
- Select opens player controls, with Pause/Play first for movies and series.
- Prevents repeated Android audio-effect creation from progressively lowering Volume Boost playback volume.
- Shares cached XMLTV and filtered EPG results between Live TV and Guide so Guide does not need to reload already cached channel data.
- Places NFL game subcategories directly below NFL and lets users expand or collapse them by selecting NFL again.
- Protects cloud Favorite Group names from numeric and placeholder values while preserving valid local names.
- Keeps Multiview search Back navigation inside Multiview when no search result was selected.

v1.4.13.1 notes:
- Fixes cloud Favorites import by mapping the cloud default Favorites group to the app's local default group.
- Refreshes cloud state after migration so Favorites from another signed-in device are applied immediately.

Detailed user guide:
[USER_GUIDE.md](USER_GUIDE.md)

v1.4.13 notes:
- Adds a rebuilt Android TV Diagnostics page with reliable D-pad scrolling, initial focus, and access to every diagnostics section.
- Diagnostic reports now include device, connection, provider-health, player, network speed/latency, and recent playback-failure details while excluding provider credentials and stream URLs.
- Playback failure history now records the related movie, series, episode, or Live TV content ID when available.
- Adds provider-health checks for Live TV, Movies, and Series APIs.
- Adds in-app known service notices and a protected administrator portal for reviewing diagnostic reports and managing notices.
- Improves Live TV and Guide category ordering, filtering, and category handling.

v1.4.12 notes:
- Restores compatibility with provider HTTP login endpoints while retaining scoped cloud HTTPS certificate support.

v1.4.11 notes:
- Improves DVUS Cloud login compatibility on current Android TV devices using the provider's current certificate chain.

v1.4.10 notes:
- Fixes cross-device cloud sync for Continue Watching, Recently Watched, Favorites, and Favorite Groups.
- Refreshes open screens immediately when background cloud sync imports data.
- Improves cloud retry and refresh-token handling after expired or revoked sessions.
- Fixes server handling for queued cloud mutation IDs and local profile mapping.

v1.4.9 notes:
- Updated the Android target SDK to API 34 for improved compatibility with current Android TV and Fire TV devices and reduced outdated-target installation warnings.

v1.4.8 notes:
- Added optional DVUS Cloud account support for cross-device profiles, Favorites, Favorite Groups, Continue Watching/resume, watch history, eligible profile settings, and Multiview presets.
- Added device management and cloud account access through `https://account.dvusiptv.com`.
- Cloud synchronization is offline-first; local app data remains available when cloud access is unavailable.
- Provider credentials remain local and are not uploaded to DVUS Cloud.

v1.4.7 notes:
- Adds optional Guide Auto-Preview control so the previous Live TV channel does not automatically start previewing when the Guide opens.
- Adds optional one-select Guide playback so selecting a channel or program can open it directly in fullscreen instead of previewing first.
- Existing Guide behavior remains unchanged by default.

v1.4.6 notes:
- Limits Multiview presets to five and hides Save Preset at the limit.
- Shows preset confirmations in a temporary popup and increases Multiview tile size.
- Moves Multiview controls beside Refresh with consistent button sizing and spacing.

v1.4.5 notes:
- Increased multiview live buffer headroom to reduce visible jitter during short provider or Wi-Fi stalls.

v1.4.4 notes:
- Multiview now retries tiles after player errors, ended playback, buffering stalls, or a frozen ready state.
- Settings includes a public 5 MB internet download speed test with response time.

v1.4.3 notes:
- Multiview now detects stalled playback even when the player remains in a ready state and automatically retries the affected tile with throttled recovery.

v1.4.2 notes:
- Adds automatic multiview recovery after sustained tile buffering.
- Bounds per-tile buffering to reduce memory pressure when multiple streams are active.

v1.4.1 notes:
- Improves live-TV buffering on TV networks with a larger playback buffer.
- Improves Fire TV compatibility by targeting API 33 while retaining current compile SDK support.

v1.4.0 notes:
- Adds the DVR service for recording and scheduled recordings, with device storage/USB capability checks.
- Adds DVR scheduling and recording management UI.

v1.3.1 notes:
- Uses a direct GitHub Pages APK URL for more reliable Fire OS downloading and installation.

v1.3.0 notes:
- Refreshes stale provider and filtered EPG caches before displaying guide data.
- Prevents old cached EPG entries from hiding current programs on Android TV devices.


v1.2.9 notes:
- Updated the Android TV banner to the DVUSIPTV Premium logo.
- Updated the sign-in screen to use the DVUSIPTV Premium logo.

v1.2.8 notes:
- Preserves Favorites during app updates and same-account provider host changes.
- Protects existing Favorites from being replaced by an empty profile snapshot.
- Improves long-press Favorite actions for Nvidia Shield DPAD/Enter input.

v1.2.7 notes:
- Brightened the guide current-time marker for better visibility.
- Uses one canonical application package for updates.

v1.2.6 notes:
- Checks filtered EPG mappings before the slow provider XMLTV refresh.
- Keeps mapped external EPG results as valid guide data.

v1.2.5 notes:
- Added filtered external EPG lookup by provider stream ID.
- Added off-device EPG filtering workflow so low-memory devices do not download the full source XMLTV feed.

v1.2.4 notes:
- Restored West Coast external EPG fallback on low-memory devices.
- Uses targeted, disk-backed XMLTV parsing to avoid the previous guide crash.

v1.2.3 notes:
- Prevented external XMLTV parsing on low-memory devices to avoid guide crashes.
- Low-memory devices continue using provider and API guide data.

v1.2.2 notes:
- Improved EPG fallback matching for channels with missing provider EPG IDs.
- Added support for channel-name variants such as AMC West and regional East/West feeds.
- Added West Coast schedule offset handling when only an East/base listing is available.
- Prevented duplicate external guide downloads and removed the oversized feed that could cause device memory pressure.

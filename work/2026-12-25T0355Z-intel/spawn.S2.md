Domain: S2 — home region and sector (Switzerland, public sector)
Run id: 2026-12-25T0355Z-intel. Today is 2026-12-25 (verified UTC, run started 2026-12-25T03:55:52Z). window_hours: 26, developing_window_hours: 72 (previous intel run 2026-12-24T0355Z).
Slice: work/2026-12-25T0355Z-intel/slice.S2.md. Dedup: work/2026-12-25T0355Z-intel/prior_coverage_brief.research.md (read before fetching), then `python3 tools/coverage_lookup.py check 2026-12-25T0355Z-intel <CVE|name|url>`; entity names via `coverage_lookup.py entity`.
Ledgers: work/2026-12-25T0355Z-intel/url-liveness.tsv and work/2026-12-25T0355Z-intel/claimed.tsv (claim with `python3 tools/claim.py 2026-12-25T0355Z-intel S2 "<key>" "<title>"` before drilling). Body cache: `python3 tools/fetch_source.py --run 2026-12-25T0355Z-intel ...`.
Close with `python3 tools/findings_close.py 2026-12-25T0355Z-intel S2`.
Watchlist tasking: sector-lens (the watchlists are empty, so the sweep is a no-op).

Extras for this fire:
- Standing policy/regulatory watch: sweep it for movement inside the window.
- Re-checks (reopen condition, then drop again unless met):
  * European Commission staff-data access: reopen on a Commission statement (try `news-search "European Commission staff data access" --days 3 --langs de,fr`).
  * Australian minister names ARTEX: reopen on an ASD or Home Affairs advisory (WebSearch once).

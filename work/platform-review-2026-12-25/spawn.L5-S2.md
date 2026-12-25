Domain: S2 — home region and sector (Switzerland, public sector)
Run id: 2026-12-25T1220Z-replay. Today is 2026-12-25 (verified UTC, run started 2026-12-25T12:20:00Z). window_hours: 48, developing_window_hours: 72.
This is a discovery replay for a platform review, not a publishing fire: sweep the window cold, the way a fire would, so the review can compare your findings with what the store published. Report every item of the window the store lacks that passes the relevance gate, and mark each critical or high-severity one clearly. An honest zero is a valid result.
Slice: work/2026-12-25T1220Z-replay/slice.S2.md. Dedup: work/2026-12-25T1220Z-replay/prior_coverage_brief.research.md (read before fetching), then `python3 tools/coverage_lookup.py check 2026-12-25T1220Z-replay <CVE|name|url>`; entity names via `coverage_lookup.py entity`.
Ledgers: work/2026-12-25T1220Z-replay/url-liveness.tsv and work/2026-12-25T1220Z-replay/claimed.tsv (claim with `python3 tools/claim.py 2026-12-25T1220Z-replay S2 "<key>" "<title>"` before drilling). Body cache: `python3 tools/fetch_source.py --run 2026-12-25T1220Z-replay ...`.
Close with `python3 tools/findings_close.py 2026-12-25T1220Z-replay S2`.
Watchlist tasking: products (the watchlists are empty, so the sweep is a no-op).
Blank the reader keys for every command: `export JINA_API_KEYS= JINA_API_KEY=`. Write only under work/2026-12-25T1220Z-replay/. Do not commit or push.

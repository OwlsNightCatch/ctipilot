Domain: S4 — incidents and disclosures
Run id: 2026-12-25T0355Z-intel. Today is 2026-12-25 (verified UTC, run started 2026-12-25T03:55:52Z). window_hours: 26, developing_window_hours: 72 (previous intel run 2026-12-24T0355Z).
Slice: work/2026-12-25T0355Z-intel/slice.S4.md. Dedup: work/2026-12-25T0355Z-intel/prior_coverage_brief.research.md (read before fetching), then `python3 tools/coverage_lookup.py check 2026-12-25T0355Z-intel <CVE|name|url>`; entity names via `coverage_lookup.py entity`.
Ledgers: work/2026-12-25T0355Z-intel/url-liveness.tsv and work/2026-12-25T0355Z-intel/claimed.tsv (claim with `python3 tools/claim.py 2026-12-25T0355Z-intel S4 "<key>" "<title>"` before drilling). Body cache: `python3 tools/fetch_source.py --run 2026-12-25T0355Z-intel ...`.
Close with `python3 tools/findings_close.py 2026-12-25T0355Z-intel S4`.
Watchlist tasking: suppliers (the watchlists are empty, so the sweep is a no-op).

Extras for this fire:
- Re-checks of last fire's borderline drops (drop again unless the reopen condition is met):
  * TPG / SwissPass numbers: reopen on phishing quoting the numbers or a stated intrusion vector (`news-search "TPG SwissPass" --days 3 --langs de,fr`).
  * Basware: reopen on a Swiss nexus or a vendor statement (`news-search "Basware cyberattaque OR Cyberangriff" --days 3 --langs de,fr`).
  * Sanatorium Kilchberg, Interdiscount, Kelag: reopen on a stated vector or a public-body victim.

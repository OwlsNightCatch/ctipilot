# Spawn brief — S3

- Run id: 2026-12-14T0355Z-intel
- Today (UTC): 2026-12-14, run started 2026-12-14T03:55:47Z
- window_hours: 26 · developing_window_hours: 72 (gap_hours 24, standard window)
- Domain: S3 — Research & reporting
- Slice: work/2026-12-14T0355Z-intel/slice.S3.md (records with tier, lookback, recipe notes, probe's unseen in-window items)
- Dedup: work/2026-12-14T0355Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-14T0355Z-intel <CVE…|"name"|url>` for any candidate; entity names through `coverage_lookup.py entity`.
- Shared ledgers: work/2026-12-14T0355Z-intel/url-liveness.tsv, work/2026-12-14T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `fetch_source.py --run 2026-12-14T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-14T0355Z-intel S3`.
- Watchlist tasking: none
- Domain extras: slice.S3.md closes with English headlines on the window's most-carried threat names (active-threat watch): triage them against covered ground. Flag ANNUAL REPORT items (PD-9). Re-check from last fire's drop: "Dronetag breach (S3)" is not to be re-researched unless a named vector appears.

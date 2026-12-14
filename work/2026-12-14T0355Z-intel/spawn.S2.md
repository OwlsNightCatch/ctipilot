# Spawn brief — S2

- Run id: 2026-12-14T0355Z-intel
- Today (UTC): 2026-12-14, run started 2026-12-14T03:55:47Z
- window_hours: 26 · developing_window_hours: 72 (gap_hours 24, standard window)
- Domain: S2 — Home region & sector
- Slice: work/2026-12-14T0355Z-intel/slice.S2.md (records with tier, lookback, recipe notes, probe's unseen in-window items)
- Dedup: work/2026-12-14T0355Z-intel/prior_coverage_brief.research.md (read before fetching) and `python3 tools/coverage_lookup.py check 2026-12-14T0355Z-intel <CVE…|"name"|url>` for any candidate; entity names through `coverage_lookup.py entity`.
- Shared ledgers: work/2026-12-14T0355Z-intel/url-liveness.tsv, work/2026-12-14T0355Z-intel/claimed.tsv (claim with tools/claim.py before drilling). Body cache via `fetch_source.py --run 2026-12-14T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-14T0355Z-intel S2`.
- Watchlist tasking: sector-lens (public-sector, Switzerland: federal, cantonal, communal; emergency services, armed forces, civil protection)
- Domain extras: slice.S2.md points at the press sweep in slice.S4.md (home-region news-search lines); you own the standing policy/regulatory watch (NCSC.ch/BACS, ISG, NIS2/CRA, e-ID, CoE cybercrime convention, sanctions/LE actions) and home-region CERT/regulator records. Swiss cantonal/communal incidents found by press go to S4 as a pointer unless your slice records carry the primary.

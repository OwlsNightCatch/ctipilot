# Brief: S2 — Home region & sector
Run id: 2026-12-21T0355Z-intel
Today (UTC): 2026-12-21, now 03:5x UTC (run started 2026-12-21T03:55:55Z). Clock verified against external Date header.
window_hours: 26 · developing_window_hours: 72
Slice: work/2026-12-21T0355Z-intel/slice.S2.md
Dedup: work/2026-12-21T0355Z-intel/prior_coverage_brief.research.md (slim view) and `python3 tools/coverage_lookup.py check 2026-12-21T0355Z-intel <CVE…|"name"|url>` for any candidate; entity names via `coverage_lookup.py entity`. Never the full prior_coverage.json or entities/registry.yaml.
Shared ledgers: work/2026-12-21T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2026-12-21T0355Z-intel/claimed.tsv (claim with `python3 tools/claim.py 2026-12-21T0355Z-intel S2 "<key>" "<title>"` before drilling). Body cache on: always `fetch_source.py --run 2026-12-21T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-21T0355Z-intel S2`.
Findings file: work/2026-12-21T0355Z-intel/findings.S2.yaml
Domain: S2 — Home region & sector (category ch-eu / gov / sanctions): Swiss/EU CERTs and regulators, regional DE/FR/IT press, sector-targeting reports, and the standing policy watch (composed into your definition). Press sweep headlines are at the end of slice.S4.md; slice.S2.md points at it: S4 owns incidents, you own policy and sector/region advisories.
Watchlist tasking: sector-lens (public-sector, Switzerland).
Domain extras: sweep the standing policy watch with one OR-joined news-search per language (--days 2 covers the window). Re-check borderline-drop "Neuchâtel preventive shutdowns" only if S4 does not (reopen when the canton names a product/CVE or reports a compromise): leave that to S4.

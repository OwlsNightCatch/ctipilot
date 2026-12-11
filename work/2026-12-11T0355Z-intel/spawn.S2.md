# Brief for S2 — 2026-12-11T0355Z-intel

1. Run id: 2026-12-11T0355Z-intel. Today: 2026-12-11, now 2026-12-11T03:55:59Z (UTC). window_hours=26, developing_window_hours=72.
2. Domain: S2. Slice: work/2026-12-11T0355Z-intel/slice.S2.md.
3. Dedup: work/2026-12-11T0355Z-intel/prior_coverage_brief.research.md; `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel …` for every candidate; `coverage_lookup.py entity "<name>"` for entity names.
4. Ledgers: work/2026-12-11T0355Z-intel/url-liveness.tsv, work/2026-12-11T0355Z-intel/claimed.tsv (tools/claim.py). Body cache: fetch_source.py --run 2026-12-11T0355Z-intel. Close with `python3 tools/findings_close.py 2026-12-11T0355Z-intel S2`.
5. Watchlist tasking: sector-lens (public-sector, Swiss federal/cantonal/communal)
6. Domain extras for this fire:
- Standing policy watch per your definition. Press sweep headlines are in slice.S4.md (S4 owns them); S2 uses its own news-search per language for public-body incidents.
- Open backlog row (held until 2026-12-21): Swiss wastewater treatment plant, operator and canton withheld, office network compromised for months, found after a cantonal police warning in mid-August 2026 that traced back through fedpol. Re-check: has any in-window source named the operator/canton or published vector detail? Try one news-search (de/fr) and the NCSC/BACS pages. Return a finding only if new facts exist.

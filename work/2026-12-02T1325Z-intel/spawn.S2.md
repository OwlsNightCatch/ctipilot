# Brief S2: Home region & sector

- Run id: 2026-12-02T1325Z-intel
- Today: 2026-12-02, now about 13:30 UTC (the container clock was cross-checked against network Date headers)
- window_hours: 24 (intraday fire: the previous intel fire started 2026-12-02T11:35Z, so only the signal published since then is new; zero new items is a normal, healthy outcome)
- Domain: S2, home region and sector (home-region CERTs and regulators, regional press in DE/FR/IT including `fetch_source.py news-search` for local coverage of incidents at public bodies, sector-targeting reports from any region, and the standing policy and regulatory watch in the profile).
- Slice: work/2026-12-02T1325Z-intel/slice.S2.md (every record needs a source_ledger row)
- Dedup: read work/2026-12-02T1325Z-intel/prior_coverage_brief.research.md first (94 entries, the last 14 days, includes the entries the 11:35Z fire published ninety minutes ago). Candidates through `python3 tools/coverage_lookup.py check 2026-12-02T1325Z-intel <CVE|name|URL>`, entities through `coverage_lookup.py entity`.
- Ledgers: work/2026-12-02T1325Z-intel/url-liveness.tsv and work/2026-12-02T1325Z-intel/claimed.tsv. Body cache on through `fetch_source.py --run 2026-12-02T1325Z-intel`.
- Watchlist tasking: sector-lens.
- Extras for this fire:
  - Findings file: work/2026-12-02T1325Z-intel/findings.S2.yaml.
  - Reopen conditions from earlier drops: Basel-Stadt data-protection commissioner cloud VPN and proxy directive (upheld, overturned, or another canton or the federal administration takes a comparable position), Czech DIA citizen-portal defacement (a stated access technique or a Swiss analogue), Italian Ministry of Culture notice (confirmed attribution or vector).

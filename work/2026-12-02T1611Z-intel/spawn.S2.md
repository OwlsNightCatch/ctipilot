# Brief S2: Home region & sector

- Run id: 2026-12-02T1611Z-intel
- Today: 2026-12-02, now about 16:15 UTC (the container clock was cross-checked against network Date headers)
- window_hours: 24 (intraday fire: the previous intel fire started 2026-12-02T15:07Z, so only the signal published since then is new; zero new items is a normal, healthy outcome)
- Domain: S2, home region and sector (home-region CERTs and regulators, regional press in DE/FR/IT including `fetch_source.py news-search` for local coverage of incidents at public bodies, sector-targeting reports from any region, the standing policy watch in prompts/cti-run.md Phase 1; this window is about an hour of new signal, so check what moved since the previous fire with `news-search --days 1`, not the whole watch again).
- Slice: work/2026-12-02T1611Z-intel/slice.S2.md (every record needs a source_ledger row)
- Ledgers: work/2026-12-02T1611Z-intel/url-liveness.tsv and work/2026-12-02T1611Z-intel/claimed.tsv. Body cache on through `fetch_source.py --run 2026-12-02T1611Z-intel`.
- Dedup: read work/2026-12-02T1611Z-intel/prior_coverage_brief.research.md first (96 entries, the last 14 days, includes the entries the 15:07Z fire published about an hour ago). Candidates through `python3 tools/coverage_lookup.py check 2026-12-02T1611Z-intel <CVE|name|URL>`, entities through `coverage_lookup.py entity`.
- Watchlist tasking: sector-lens.
- Extras for this fire:
  - Findings file: work/2026-12-02T1611Z-intel/findings.S2.yaml.
  - Reopen conditions from earlier drops: Basel-Stadt data-protection commissioner cloud VPN and proxy directive (upheld, overturned, or another canton or the federal administration takes a comparable position), Czech DIA citizen-portal defacement (a stated product or flaw, or a Swiss analogue), Smile credential intrusion (a Swiss or public-body client), peer-government AI-enabled intrusions at the European Commission, UK DWP and Canada NEXCOL (a named vector, tool or actor), Flemish eSignFlow supplier (a Swiss link), Quimper and QBO (a Swiss link), Turnitin (a Swiss institution or BACS confirming impact).

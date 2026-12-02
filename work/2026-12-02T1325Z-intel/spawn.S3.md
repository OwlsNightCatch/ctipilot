# Brief S3: Research & reporting

- Run id: 2026-12-02T1325Z-intel
- Today: 2026-12-02, now about 13:30 UTC (the container clock was cross-checked against network Date headers)
- window_hours: 24 (intraday fire: the previous intel fire started 2026-12-02T11:35Z, so only the signal published since then is new; zero new items is a normal, healthy outcome)
- Domain: S3, research and reporting (threat-research labs, investigative reporting; flag `ANNUAL REPORT — {name}` per PD-9).
- Slice: work/2026-12-02T1325Z-intel/slice.S3.md (every record needs a source_ledger row)
- Dedup: read work/2026-12-02T1325Z-intel/prior_coverage_brief.research.md first (94 entries, the last 14 days, includes the entries the 11:35Z fire published ninety minutes ago). Candidates through `python3 tools/coverage_lookup.py check 2026-12-02T1325Z-intel <CVE|name|URL>`, entities through `coverage_lookup.py entity`.
- Ledgers: work/2026-12-02T1325Z-intel/url-liveness.tsv and work/2026-12-02T1325Z-intel/claimed.tsv. Body cache on through `fetch_source.py --run 2026-12-02T1325Z-intel`.
- Watchlist tasking: none.
- Extras for this fire:
  - Findings file: work/2026-12-02T1325Z-intel/findings.S3.yaml.
  - gap is under 24 h, so no outage backfill sweep.
  - Reopen conditions from earlier drops: Check Point Volant Manticore and Okta/ReversingLabs INCEPTION (a European public-sector victim), AIR Security TrojanPony, Group-IB MadApe, SentinelLABS BLA, Zscaler IoT/OT report (a constituency deployment or exploitation).

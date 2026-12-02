# Brief S3: Research & reporting

- Run id: 2026-12-02T1507Z-intel
- Today: 2026-12-02, now about 15:10 UTC (the container clock was cross-checked against network Date headers)
- window_hours: 24 (intraday fire: the previous intel fire started 2026-12-02T13:25Z, so only the signal published since then is new; zero new items is a normal, healthy outcome)
- Domain: S3, research and reporting (threat-research labs, investigative reporting). Flag `ANNUAL REPORT — {name}` (PD-9). Gap is under 24 h so the outage-backfill sweep does not apply.
- Slice: work/2026-12-02T1507Z-intel/slice.S3.md (every record needs a source_ledger row)
- Dedup: read work/2026-12-02T1507Z-intel/prior_coverage_brief.research.md first (95 entries, the last 14 days, includes the entries the 13:25Z fire published ninety minutes ago). Candidates through `python3 tools/coverage_lookup.py check 2026-12-02T1507Z-intel <CVE|name|URL>`, entities through `coverage_lookup.py entity`.
- Ledgers: work/2026-12-02T1507Z-intel/url-liveness.tsv and work/2026-12-02T1507Z-intel/claimed.tsv. Body cache on through `fetch_source.py --run 2026-12-02T1507Z-intel`.
- Watchlist tasking: none.
- Extras for this fire:
  - Findings file: work/2026-12-02T1507Z-intel/findings.S3.yaml.
  - Reopen conditions from earlier drops: DeadTag iOS baseline (Apple naming fixed builds), Okta/ReversingLabs INCEPTION and Check Point Volant Manticore (a European public-sector victim), AIR Security TrojanPony, Group-IB MadApe, SentinelLABS BLA, Zscaler IoT/OT (a constituency deployment or exploitation).

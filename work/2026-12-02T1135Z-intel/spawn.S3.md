# Brief S3: Research & reporting

- Run id: 2026-12-02T1135Z-intel
- Today: 2026-12-02, now about 11:40 UTC (the container clock was cross-checked against network Date headers)
- window_hours: 24 (intraday fire: the previous intel fire started 2026-12-02T03:55Z, so only the signal published since then is new; zero new items is a normal, healthy outcome)
- Domain: S3, research and reporting (threat-research labs, investigative reporting). Flag `ANNUAL REPORT — {name}` for periodic reports (PD-9). Watchlist duty: none.
- Slice: work/2026-12-02T1135Z-intel/slice.S3.md (every record needs a source_ledger row)
- Dedup: read work/2026-12-02T1135Z-intel/prior_coverage_brief.md first (92 entries, the last 14 days, includes the entries the 03:55Z fire published a few hours ago: PPLhost, Microsoft AI-assisted Linux intrusions, Datadog Entra access packages, PXECUTE). Candidates through `python3 tools/coverage_lookup.py check 2026-12-02T1135Z-intel <CVE|name|URL>`, entities through `coverage_lookup.py entity`.
- Ledgers: work/2026-12-02T1135Z-intel/url-liveness.tsv and work/2026-12-02T1135Z-intel/claimed.tsv. Body cache on through `fetch_source.py --run 2026-12-02T1135Z-intel`.
- Watchlist tasking: none.
- Extras for this fire:
  - Findings file: work/2026-12-02T1135Z-intel/findings.S3.yaml.
  - Reopen conditions from earlier borderline drops: Check Point Volant Manticore and Okta/ReversingLabs INCEPTION (reopen on a European public-sector victim), AIR Security TrojanPony, Group-IB MadApe, SentinelLABS BLA and Zscaler's IoT/OT report (reopen on a constituency deployment or exploitation).

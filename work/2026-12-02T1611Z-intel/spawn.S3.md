# Brief S3: Research & reporting

- Run id: 2026-12-02T1611Z-intel
- Today: 2026-12-02, now about 16:15 UTC (the container clock was cross-checked against network Date headers)
- window_hours: 24 (intraday fire: the previous intel fire started 2026-12-02T15:07Z, so only the signal published since then is new; zero new items is a normal, healthy outcome)
- Domain: S3, research and reporting (threat-research labs, investigative reporting). Flag `ANNUAL REPORT — {name}` items. No watchlist duty.
- Slice: work/2026-12-02T1611Z-intel/slice.S3.md (every record needs a source_ledger row)
- Ledgers: work/2026-12-02T1611Z-intel/url-liveness.tsv and work/2026-12-02T1611Z-intel/claimed.tsv. Body cache on through `fetch_source.py --run 2026-12-02T1611Z-intel`.
- Dedup: read work/2026-12-02T1611Z-intel/prior_coverage_brief.research.md first (96 entries, the last 14 days, includes the entries the 15:07Z fire published about an hour ago). Candidates through `python3 tools/coverage_lookup.py check 2026-12-02T1611Z-intel <CVE|name|URL>`, entities through `coverage_lookup.py entity`.
- Watchlist tasking: none.
- Extras for this fire:
  - Findings file: work/2026-12-02T1611Z-intel/findings.S3.yaml.
  - Reopen conditions from earlier drops: Apiiro GitDoor decode (independent corroboration, a KEV listing of CVE-2026-42980, or a European public-sector victim), Unit 42 Microsoft Store authenticator apps and Neural Override (a public-sector victim), Check Point Volant Manticore and Okta/ReversingLabs INCEPTION (a European public-sector victim), OpenSec deno2shell (a constituency deployment).

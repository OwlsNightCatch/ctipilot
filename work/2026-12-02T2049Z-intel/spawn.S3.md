# Brief S3: S3, research and reporting (threat-research labs, investigative reporting; flag ANNUAL REPORT items per PD-9). No watchlist duty.

- Run id: 2026-12-02T2049Z-intel
- Today: 2026-12-02, now about 20:52 UTC (the container clock was cross-checked against network Date headers)
- window_hours: 24 (intraday fire: the previous intel fire started 2026-12-02T18:23Z, so only the signal published since then is new; zero new items is a normal, healthy outcome)
- Ledgers: work/2026-12-02T2049Z-intel/url-liveness.tsv and work/2026-12-02T2049Z-intel/claimed.tsv. Body cache on through `fetch_source.py --run 2026-12-02T2049Z-intel`.
- Dedup: read work/2026-12-02T2049Z-intel/prior_coverage_brief.research.md first (99 entries, the last 14 days). Candidates through `python3 tools/coverage_lookup.py check 2026-12-02T2049Z-intel <CVE|name|URL>`, entities through `coverage_lookup.py entity`.
- Domain: S3, research and reporting (threat-research labs, investigative reporting; flag ANNUAL REPORT items per PD-9). No watchlist duty.
- Slice: work/2026-12-02T2049Z-intel/slice.S3.md (every record needs a source_ledger row)
- Watchlist tasking: none (the watchlists are empty, so the sweep is a no-op; send the line anyway).
- Extras for this fire:
  - Findings file: work/2026-12-02T2049Z-intel/findings.S3.yaml.
  - Reopen conditions from earlier drops: Unit 42 XiSe RAT with an attacker-enrolled ManageEngine agent (a named public-sector victim), Apiiro's Go trojan shipping ignore files for AI review tools (independent corroboration or a constituency importer), UK AISI Zero Energy range and NCSC UK response (a published attack path or stated in-the-wild use), Island DevGating PyPI (a constituency victim or a widely used package), Sophos State of Ransomware 2026 (dropped as survey statistics), Apiiro GitDoor decode (independent corroboration, a KEV listing of CVE-2026-42980, or a European public-sector victim), Unit 42 Microsoft Store authenticator apps and Neural Override (a public-sector victim), Check Point Volant Manticore and Okta/ReversingLabs INCEPTION (a European public-sector victim), OpenSec deno2shell (a constituency deployment).

# Brief S2: Home region & sector

- Run id: 2026-12-02T1135Z-intel
- Today: 2026-12-02, now about 11:40 UTC (the container clock was cross-checked against network Date headers)
- window_hours: 24 (intraday fire: the previous intel fire started 2026-12-02T03:55Z, so only the signal published since then is new; zero new items is a normal, healthy outcome)
- Domain: S2, home region and sector (Switzerland, Swiss public sector at the centre: home-region CERTs and regulators, regional press in DE/FR/IT including `fetch_source.py news-search` for local coverage of incidents at public bodies, sector-targeting reports from any region) plus the standing policy and regulatory watch (compose list in your definition).
- Slice: work/2026-12-02T1135Z-intel/slice.S2.md (every record needs a source_ledger row)
- Dedup: read work/2026-12-02T1135Z-intel/prior_coverage_brief.md first (92 entries, the last 14 days, includes the entries the 03:55Z fire published a few hours ago). Candidates through `python3 tools/coverage_lookup.py check 2026-12-02T1135Z-intel <CVE|name|URL>`, entities through `coverage_lookup.py entity`.
- Ledgers: work/2026-12-02T1135Z-intel/url-liveness.tsv and work/2026-12-02T1135Z-intel/claimed.tsv. Body cache on through `fetch_source.py --run 2026-12-02T1135Z-intel`.
- Watchlist tasking: sector-lens (public-sector, Switzerland).
- Extras for this fire:
  - Findings file: work/2026-12-02T1135Z-intel/findings.S2.yaml.
  - Reopen conditions from earlier borderline drops: Turnitin supplier intrusion (reopen if a Swiss institution or BACS confirms impact), Basel-Stadt data-protection commissioner directive on cloud VPN and proxy (reopen when upheld or overturned, or another canton or the federal administration takes a comparable position), Axess AG ticketing breach (reopen if a Swiss public body is confirmed as a client).
  - BACS week-48 review and hub post 13279 are already cited by earlier entries today; look for BACS output newer than 2026-12-02T04:00Z.

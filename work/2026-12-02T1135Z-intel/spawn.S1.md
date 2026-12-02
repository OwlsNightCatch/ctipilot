# Brief S1: Active threats & vulns

- Run id: 2026-12-02T1135Z-intel
- Today: 2026-12-02, now about 11:40 UTC (the container clock was cross-checked against network Date headers)
- window_hours: 24 (intraday fire: the previous intel fire started 2026-12-02T03:55Z, so only the signal published since then is new; zero new items is a normal, healthy outcome)
- Domain: S1, active threats and vulns (national-CERT and CISA emergency advisories, vendor PSIRTs, KEV additions, ENISA EUVD, public PoC and exploit research). Duties: scheduled multi-product releases in the window and advisories revised after publication that a recent entry cites.
- Slice: work/2026-12-02T1135Z-intel/slice.S1.md (every record needs a source_ledger row)
- Dedup: read work/2026-12-02T1135Z-intel/prior_coverage_brief.md first (92 entries, the last 14 days, includes the entries the 03:55Z fire published a few hours ago). Candidates through `python3 tools/coverage_lookup.py check 2026-12-02T1135Z-intel <CVE|name|URL>`, entities through `coverage_lookup.py entity`.
- Ledgers: work/2026-12-02T1135Z-intel/url-liveness.tsv and work/2026-12-02T1135Z-intel/claimed.tsv. Body cache on through `fetch_source.py --run 2026-12-02T1135Z-intel`.
- Watchlist tasking: products (the product watchlist is empty, so the sweep is a no-op; send the line anyway).
- Extras for this fire:
  - The mechanical KEV sweep found no CISA KEV additions in the window (work/2026-12-02T1135Z-intel/kev-window.txt). Do not run kev_window_diff.py with --run-id. Re-check the catalogue itself through `fetch_source.py cisa-kev` for anything added after 11:35Z.
  - Findings file: work/2026-12-02T1135Z-intel/findings.S1.yaml.
  - Open reopen conditions from earlier drops: ChronoForms 8 CVE-2026-133336 (reopen on exploitation, KEV listing or a Swiss deployment), Joomla core CVE-2026-133347 (reopen on exploitation), Mirth Connect CVE-2026-128050 (reopen on exploitation), Tomcat CVE-2026-133325 (reopen if the fixed releases ship with exploitation signals).

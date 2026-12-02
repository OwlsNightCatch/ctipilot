# Brief S1: Active threats & vulns

- Run id: 2026-12-02T1325Z-intel
- Today: 2026-12-02, now about 13:30 UTC (the container clock was cross-checked against network Date headers)
- window_hours: 24 (intraday fire: the previous intel fire started 2026-12-02T11:35Z, so only the signal published since then is new; zero new items is a normal, healthy outcome)
- Domain: S1, active threats and vulns (national-CERT and CISA emergency advisories, vendor PSIRTs, KEV additions, ENISA EUVD, public PoC and exploit research). Duties: scheduled multi-product releases in the window and advisories revised after publication that a recent entry cites.
- Slice: work/2026-12-02T1325Z-intel/slice.S1.md (every record needs a source_ledger row)
- Dedup: read work/2026-12-02T1325Z-intel/prior_coverage_brief.research.md first (94 entries, the last 14 days, includes the entries the 11:35Z fire published ninety minutes ago). Candidates through `python3 tools/coverage_lookup.py check 2026-12-02T1325Z-intel <CVE|name|URL>`, entities through `coverage_lookup.py entity`.
- Ledgers: work/2026-12-02T1325Z-intel/url-liveness.tsv and work/2026-12-02T1325Z-intel/claimed.tsv. Body cache on through `fetch_source.py --run 2026-12-02T1325Z-intel`.
- Watchlist tasking: products (the product watchlist is empty, so the sweep is a no-op; send the line anyway).
- Extras for this fire:
  - Findings file: work/2026-12-02T1325Z-intel/findings.S1.yaml.
  - The mechanical KEV sweep found no CISA KEV additions since 2026-12-01 (work/2026-12-02T1325Z-intel/kev-window.txt). Do not run kev_window_diff.py with --run-id. Re-check the catalogue itself through `fetch_source.py cisa-kev` for anything added after 11:35Z.
  - Reopen conditions from earlier drops: Movable Type CVE-2026-125615 (a KEV listing, a public-sector deployment or exploitation detail), EDocman 4.3 for Joomla CVE-2026-133349 (vendor confirmation or KEV listing), Exim CVE-2026-141382 (exploitation), ChronoForms 8 CVE-2026-133336 and Joomla core CVE-2026-133347 (exploitation, KEV or a Swiss deployment), Tomcat CVE-2026-133325 (fixed releases with exploitation signals).

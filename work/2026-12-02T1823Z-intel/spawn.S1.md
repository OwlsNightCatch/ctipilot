# Brief S1: S1, active threats and vulns (national-CERT and CISA emergency advisories, vendor PSIRTs, KEV additions, ENISA EUVD, public PoC and exploit research). Duties: scheduled multi-product releases in the window and advisories revised after publication that a recent entry cites.

- Run id: 2026-12-02T1823Z-intel
- Today: 2026-12-02, now about 18:27 UTC (the container clock was cross-checked against network Date headers)
- window_hours: 24 (intraday fire: the previous intel fire started 2026-12-02T16:11Z, so only the signal published since then is new; zero new items is a normal, healthy outcome)
- Ledgers: work/2026-12-02T1823Z-intel/url-liveness.tsv and work/2026-12-02T1823Z-intel/claimed.tsv. Body cache on through `fetch_source.py --run 2026-12-02T1823Z-intel`.
- Dedup: read work/2026-12-02T1823Z-intel/prior_coverage_brief.research.md first (97 entries, the last 14 days). Candidates through `python3 tools/coverage_lookup.py check 2026-12-02T1823Z-intel <CVE|name|URL>`, entities through `coverage_lookup.py entity`.
- Domain: S1, active threats and vulns (national-CERT and CISA emergency advisories, vendor PSIRTs, KEV additions, ENISA EUVD, public PoC and exploit research). Duties: scheduled multi-product releases in the window and advisories revised after publication that a recent entry cites.
- Slice: work/2026-12-02T1823Z-intel/slice.S1.md (every record needs a source_ledger row)
- Watchlist tasking: products (the watchlists are empty, so the sweep is a no-op; send the line anyway).
- Extras for this fire:
  - Findings file: work/2026-12-02T1823Z-intel/findings.S1.yaml.
  - The mechanical KEV sweep found no CISA KEV additions since 2026-12-01 (work/2026-12-02T1823Z-intel/kev-window.txt). Do not run kev_window_diff.py with --run-id. Re-check the catalogue itself through `fetch_source.py cisa-kev` for anything added after the 16:11Z fire.
  - The revision watch found 1 of 104 watched advisories changed (the Quest KACE KB page for PHP2Shell, end of slice.S1.md; most of the added lines are page chrome, read the page and report whether the product status changed) and 1 unreadable page.
  - Reopen conditions from earlier drops: Xen XSA-535 and Citrix CTX697381 (exploitation or a KEV listing), USB2SHELL CVE-2026-98232 (exploitation or a KEV listing), OpenSSL 4.1.1 and 4.0.4 (exploitation), SaltStack Salt 3006.31/3007.18/3008.6, Django 6.1.4/6.0.11/5.2.20 and EUVD PowerISO scdemu.sys (a KEV listing or an exploitation source), Movable Type CVE-2026-125615 (a KEV listing, a public-sector deployment or exploitation detail), EDocman 4.3 for Joomla CVE-2026-133349 (vendor confirmation or KEV listing), Exim CVE-2026-141382 (exploitation), Spring Boot CVE-2026-59414, Wren:AM, JetBooking, OpenShift CVE-2026-140094 (an exploitation source), Android December bulletin (an exploited flag once the page is reachable).

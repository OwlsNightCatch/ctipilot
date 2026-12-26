Run id: 2026-12-26T0355Z-intel · now 2026-12-26T03:55Z UTC · window_hours 26 · developing_window_hours 72
Domain: S1 — active threats and vulnerabilities
Slice: work/2026-12-26T0355Z-intel/slice.S1.md
Dedup: work/2026-12-26T0355Z-intel/prior_coverage_brief.research.md (read before fetching); `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|url>`; entity names via `coverage_lookup.py entity`.
Ledgers: work/2026-12-26T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-26T0355Z-intel/claimed.tsv. Body cache: fetch_source.py --run 2026-12-26T0355Z-intel. Close with `python3 tools/findings_close.py 2026-12-26T0355Z-intel S1`.
Watchlist tasking: products (the list is empty)

Extras for this fire:
- CVE stream: 0 open leads. KEV additions in window: 0.
- Open backlog rows (read state/coverage_backlog.md, the 2026-12-25/26 rows, for each row's wording). Return one item per row, with the current facts from the primary, or say why nothing changed:
  1. RTE Web CVE-2026-155261: read Rocket Software's notice (URL in the row): fix, affected versions, exploitation statement.
  2. MongoDB Ops Manager CVE-2026-155101: read MongoDB's alerts page/bulletin; affected and fixed versions (row notes 8.0.29/9.0.3 disagreement), preconditions, exploitation as of today.
  3. SEPPmail GINA (entry 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina): current state of hotfix 15.1.2.2 on the vendor page.
  4. Java4Shell CVE-2026-114938: re-read https://ubuntu.com/security/CVE-2026-114938, per release and package, what needs Ubuntu Pro; compare with the entry.
  5. IBM Verify Identity Access CVE-2026-125351 (entry 2026-12-24/...): read NCSC-NL NCSC-2026-0597 and both IBM bulletins: preconditions, exploitation, fixes (a priority re-weighing).
  6. Oracle Text CVE-2026-127506 (entry 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves): facts from Oracle's advisory and https://advisories.ncsc.nl/advisory?id=NCSC-2026-0570 for a cves[] row (CVSS, vector, affected, fixed).
- Re-check of a recent drop: Webmin CVE-2026-158983 / CVE-2026-159154 (reopen on exploitation or a fix for CVE-2026-158983): one `news-search "Webmin CVE-2026-158983"`.

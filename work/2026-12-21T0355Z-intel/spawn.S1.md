# Brief:  — S1 Active threats & vulns
Run id: 2026-12-21T0355Z-intel
Today (UTC): 2026-12-21, now 03:5x UTC (run started 2026-12-21T03:55:55Z). Clock verified against external Date header.
window_hours: 26 · developing_window_hours: 72
Slice: work/2026-12-21T0355Z-intel/slice.S1.md
Dedup: work/2026-12-21T0355Z-intel/prior_coverage_brief.research.md (slim view) and `python3 tools/coverage_lookup.py check 2026-12-21T0355Z-intel <CVE…|"name"|url>` for any candidate; entity names via `coverage_lookup.py entity`. Never the full prior_coverage.json or entities/registry.yaml.
Shared ledgers: work/2026-12-21T0355Z-intel/url-liveness.tsv (WebFetch reads only) and work/2026-12-21T0355Z-intel/claimed.tsv (claim with `python3 tools/claim.py 2026-12-21T0355Z-intel S1 "<key>" "<title>"` before drilling). Body cache on: always `fetch_source.py --run 2026-12-21T0355Z-intel`. Close with `python3 tools/findings_close.py 2026-12-21T0355Z-intel S1`.
Findings file: work/2026-12-21T0355Z-intel/findings.S1.yaml
Domain: S1 — Active threats & vulns (category active-breaking / vulns / vendor-psirt).
Watchlist tasking: products (none configured: the product sweep is a no-op; send the sweep line anyway).
Domain extras: (a) the closing sections of the slice list 5 revision-watch advisory changes and the window's 9.0+ EUVD records: triage each as an update-of candidate or a drop with reason. (b) KEV window: 0 additions (kev-window.txt), no KEV duty. (c) Re-check borderline-drop "MIT krb5 CVE-2026-155441 (authenticated kadmind regression in 1.22.4)": reopen on exploitation, a public PoC or a distribution shipping 1.22.4; test with one `coverage_lookup.py check 2026-12-21T0355Z-intel CVE-2026-155441` and a search for the CVE id. (d) Scheduled multi-product releases in the window: every exploited, publicly disclosed or pre-auth CVSS>=9.0 CVE from the vendor's own structured table gets a disposition. Read every CVE of a release before dropping one (v4.147).

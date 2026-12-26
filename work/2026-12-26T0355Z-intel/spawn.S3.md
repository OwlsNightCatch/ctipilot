Run id: 2026-12-26T0355Z-intel · now 2026-12-26T03:55Z UTC · window_hours 26 · developing_window_hours 72
Domain: S3 — research and reporting
Slice: work/2026-12-26T0355Z-intel/slice.S3.md
Dedup: work/2026-12-26T0355Z-intel/prior_coverage_brief.research.md (read before fetching); `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|url>`; entity names via `coverage_lookup.py entity`.
Ledgers: work/2026-12-26T0355Z-intel/url-liveness.tsv (WebFetch reads only), work/2026-12-26T0355Z-intel/claimed.tsv. Body cache: fetch_source.py --run 2026-12-26T0355Z-intel. Close with `python3 tools/findings_close.py 2026-12-26T0355Z-intel S3`.
Watchlist tasking: none

Extras for this fire:
- Backlog row (state/coverage_backlog.md, 2026-12-25): Censys "one operator mass-exploits WordPress file-upload plugins from a university firewall", https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/ . Return it as an item with claim rows (which plugins, which CVEs, what was observed, affected/fixed versions), plus the current deltas for Elementor Pro CVE-2026-32475 and Forminator CVE-2026-15748 it covers (their entries: 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync, 2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce).
- Re-checks of recent drops: SOCRadar ARTEX server findings (reopen on a European victim or a new behaviour); PartyLine skimmer (reopen on an affected European public-sector portal). One news-search each.

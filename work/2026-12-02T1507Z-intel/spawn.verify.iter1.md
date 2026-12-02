# Brief verify.iter1: first pass

- Run id: 2026-12-02T1507Z-intel
- Iteration: 1, role: first (every claim in scope, 24 claims)
- Today: 2026-12-02, now about 15:40 UTC
- Scope file: work/2026-12-02T1507Z-intel/scope.iter1.yaml
- New entry to verify: entries/2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater.md (no updated entries this fire)
- Run record: runs/2026-12-02/2026-12-02T1507Z-intel.md
- Gate result: check_run.py --pre-verify exit 0 (0 fail), quote-literal: no web-sourced evidence quotes added by this run, citation-tokens: 12 date/version/CVSS tokens found on the page their clause cites.
- Dedup context: python3 tools/coverage_lookup.py check 2026-12-02T1507Z-intel <CVE|name|URL>, entities through coverage_lookup.py entity.
- Page reads: the fire's cached bodies under work/2026-12-02T1507Z-intel/quote-bodies/ (fetch_source.py --run 2026-12-02T1507Z-intel cached <URL> prints the path); the Vates advisory pages are living pages (VSA-2026-071 and -072 show Updated 2026-12-02), so read those fresh as well.

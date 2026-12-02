# Brief verify.iter3: confirmation pass

- Run id: 2026-12-02T1507Z-intel
- Iteration: 3, role: confirmation (every claim, cold)
- Today: 2026-12-02, now about 15:58 UTC
- Scope file: work/2026-12-02T1507Z-intel/scope.iter3.yaml
- New entry to verify: entries/2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater.md (no updated entries this fire)
- Run record: runs/2026-12-02/2026-12-02T1507Z-intel.md
- Gate result: check_run.py --pre-verify exit 0 (0 fail). Remaining warnings: the generated facts line (added in Phase 6) and one transient HTTP 403 on the GitHub advisory page from the gate's direct check (the advisory was read through the bridge this run).
- Page reads: the fire's cached bodies under work/2026-12-02T1507Z-intel/quote-bodies/ (fetch_source.py --run 2026-12-02T1507Z-intel cached <URL> prints the path); read the Vates advisory pages fresh as living pages. The GitHub advisory GHSA-639q-f4mp-w69f extract does not carry its publication date or severity: the raw page (fetch_source.py --run 2026-12-02T1507Z-intel url <URL>) shows them.

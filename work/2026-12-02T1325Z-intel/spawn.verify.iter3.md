# Brief: verification iteration 3 (role: confirmation)

- Run id: 2026-12-02T1325Z-intel
- Iteration: 3, role `confirmation`: every claim in scope, cold, fresh page reads.
- Today: 2026-12-02, about 14:15 UTC.
- Scope file: work/2026-12-02T1325Z-intel/scope.iter3.yaml (36 claims, one pass, no shards). Write your outputs to work/2026-12-02T1325Z-intel/verification.iter3.md, verification.iter3.findings.yaml and verification.iter3.claims.yaml (one verdict row per claim in scope).
- New entry: entries/2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial.md
- Updated entry (read whole, check the `## Update` section and every field in the record's `fields`, and that the record's summary states what the section states): entries/2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev.md (update record 2026-12-02T13:48:01Z)
- Run record: runs/2026-12-02/2026-12-02T1325Z-intel.md
- Gate result: `python3 tools/check_run.py 2026-12-02T1325Z-intel --pre-verify` exits 0 with 0 FAIL; quote-literal, citation-cve and citation-tokens pass.
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-02T1325Z-intel <CVE|name|URL>` as in Phase 1.

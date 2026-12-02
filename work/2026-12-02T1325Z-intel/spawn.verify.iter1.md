# Brief: verification iteration 1 (role: first)

- Run id: 2026-12-02T1325Z-intel
- Iteration: 1, role `first`: every claim in scope, fresh page reads.
- Today: 2026-12-02, about 13:55 UTC.
- Scope file: work/2026-12-02T1325Z-intel/scope.iter1.yaml (36 claims, one pass, no shards). Write your outputs to work/2026-12-02T1325Z-intel/verification.iter1.md, verification.iter1.findings.yaml and verification.iter1.claims.yaml (one verdict row per claim in scope).
- New entries:
  - entries/2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial.md
- Updated entries (read each whole, check the new `## Update` section at the end, every field in the record's `fields`, and that the record's summary states what the section states):
  - entries/2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev.md (update record 2026-12-02T13:48:01Z)
- Run record: runs/2026-12-02/2026-12-02T1325Z-intel.md
- Gate result: `python3 tools/check_run.py 2026-12-02T1325Z-intel --pre-verify` exits 0 with 0 FAIL. `quote-literal` found all 8 evidence quotes verbatim on their cited pages. `citation-cve` and `citation-tokens` pass.
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-02T1325Z-intel <CVE|name|URL>` as in Phase 1.
- Points the composer wants checked hard: (1) the SAP update moves the entry from notable to high and rewrites the title, headline, summary, CVSS framing (SAP 6.5, Onapsis 10.0 for the full chain), actions and classification, so check each against the Onapsis page and the older cited sources, and that the Onapsis page date (metadata 2026-12-01, its own timeline says 2026-11-25) is handled honestly. (2) The Accenture entry rests on one first-party report: check the ARTEX attribution stays APEX's moderate-confidence assessment, the timing figures (about five minutes, about 0.9 seconds, 13 documents in 19 seconds, about 8.6 GB across about 8,000 files), that no sentence says the uploaded files were executed as web shells, and that the ATT&CK ids in techniques[] are each supported by a described behavior.

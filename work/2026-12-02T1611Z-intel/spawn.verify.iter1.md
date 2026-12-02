# Brief verify.iter1: cold-reader verification, iteration 1, role first

- Run id: 2026-12-02T1611Z-intel
- Today: 2026-12-02, now about 16:58 UTC
- Iteration: 1, role: first (every claim in scope)
- Scope file: work/2026-12-02T1611Z-intel/scope.iter1.yaml (67 claims, one shard). Write verification.iter1.md, verification.iter1.findings.yaml and verification.iter1.claims.yaml under work/2026-12-02T1611Z-intel/.
- New entry: entries/2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100.md
- Updated entries (read each whole, check the new section and every field its record names, and that the record summary matches the section):
  - entries/2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach.md (update record of this run, main analysis rewritten with cuts, title shortened, DIVD case URL canonicalised to https://csirt.divd.nl/cases/DIVD-2026-00015/, new sources and three new evidence quotes)
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (update record of this run, title shortened, RHEL 9 and RHEL 10 fix status, CISA KEV negative check)
- Run record: runs/2026-12-02/2026-12-02T1611Z-intel.md
- Gate result: check_run.py 2026-12-02T1611Z-intel --pre-verify exits 0. Page-check lines: quote-literal PASS for every evidence quote, citation-tokens clear after fixes, citation-cve PASS, source-date PASS (4 sources not in the cache are left to you), field-tokens PASS.
- Dedup context: coverage_lookup.py as in the definition (python3 tools/coverage_lookup.py check 2026-12-02T1611Z-intel <CVE|name|URL>). The ARTEX, Zammad and NFS2ROOT neighbours are in work/2026-12-02T1611Z-intel/dedup.txt.

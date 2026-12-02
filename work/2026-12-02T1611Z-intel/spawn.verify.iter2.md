# Brief verify.iter2: verification, iteration 2, role post-fix

- Run id: 2026-12-02T1611Z-intel
- Today: 2026-12-02, now about 17:30 UTC
- Iteration: 2, role: post-fix. Scope file: work/2026-12-02T1611Z-intel/scope.iter2.yaml. Write verification.iter2.md, verification.iter2.findings.yaml and verification.iter2.claims.yaml under work/2026-12-02T1611Z-intel/.
- New entry: entries/2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100.md
- Updated entries (read each whole, check the new section and every field the record names, and that the record summary matches the section):
  - entries/2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach.md
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md
- Run record: runs/2026-12-02/2026-12-02T1611Z-intel.md
- Gate result: check_run.py 2026-12-02T1611Z-intel --pre-verify exits 0, no page-check warning.
- Previous findings and the remediation applied: work/2026-12-02T1611Z-intel/verification.iter1.findings.yaml and work/2026-12-02T1611Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

- F3 / fix / NFS2ROOT: takeaway clause now cites Debian tracker, Red Hat CVE record and both errata pages. verify_in_this_iteration: each distribution named (Debian, RHEL 8, 9, 10) is on a cited page.
- F3 / date / NFS2ROOT: Ubuntu and Red Hat Security Data API sources relabelled to the pages' printed publication date (2026-11-19) in sources[] and inline. verify_in_this_iteration: the dates and the 'last updated 1 December 2026' clause.
- F4 / fix / NFS2ROOT: mitigation sentence now says Red Hat and watchTowr name turning off NFSv4.1 and 4.2. verify_in_this_iteration: both pages.
- F3 / modality + F14 / count + F8 / Zammad: 'in the default configuration' restored (Exposure, Detection), seven advisories, Ruby proof-of-concept statement added. verify_in_this_iteration: the Exposure, Detection and takeaway paragraphs, the section, summary and record summary agree on seven fixed advisories and three that matter.
- F3 / scope + F9 + F14 / Sophos: body paragraphs 1 to 3 rewritten, title, headline, summary and sourcing_note reworded, BACS entry added to references. verify_in_this_iteration: every claim of the Sophos entry against the page, the best-evidenced-case sentence against the narrative text, the technique-table sentence against Table 1, AdaptixC2 sentence against both page statements.

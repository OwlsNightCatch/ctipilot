# Brief verify.iter1: cold-reader verification, iteration 1, role first

- Run id: 2026-12-02T1823Z-intel
- Today: 2026-12-02, now about 19:10 UTC
- Iteration: 1, role: first (every claim in scope)
- Scope file: work/2026-12-02T1823Z-intel/scope.iter1.yaml (72 claims, one shard). Write verification.iter1.md, verification.iter1.findings.yaml and verification.iter1.claims.yaml under work/2026-12-02T1823Z-intel/.
- New entries:
  - entries/2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws.md
  - entries/2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request.md
- Updated entry (read whole, check the new section and every field its record names, and that the record summary matches the section): entries/2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection.md (update record of this run: CERT-FR alert CERTFR-2026-ALE-018, headline, summary, title shortened from 449 to 150 characters, one source and one evidence quote added, one evidence quote and one body sentence removed, main analysis trimmed to the 550-word bound, one action clause added)
- Run record: runs/2026-12-02/2026-12-02T1823Z-intel.md
- Gate result: check_run.py 2026-12-02T1823Z-intel --pre-verify exits 0 with 0 fails. The page checks (quote-literal, citation-cve, citation-tokens, source-date, field-tokens) all pass or are not applicable. The Rapid7 page metadata marks 2026-11-30 as its date while its own timeline and feed item date the disclosure 2026-12-02 (the entry's sourcing note says so). The vBulletin write-up prints no date (the entry dates it 2026-12-02 from the CVE records and says so). The CERT-FR page prints no date (JSON record initial version 2026-12-02).
- Dedup context: coverage_lookup.py as in the definition (python3 tools/coverage_lookup.py check 2026-12-02T1823Z-intel <CVE|name|URL>). The neighbours (the July vBulletin and July Zimbra entries) are in work/2026-12-02T1823Z-intel/dedup.txt.

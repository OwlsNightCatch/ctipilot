# Brief verify.iter5: cold-reader verification, iteration 5, role post-fix

- Run id: 2026-12-02T1823Z-intel
- Today: 2026-12-02, now about 20:25 UTC
- Iteration: 5, role: post-fix
- Scope file: work/2026-12-02T1823Z-intel/scope.iter5.yaml (one shard). Write verification.iter5.md, verification.iter5.findings.yaml and verification.iter5.claims.yaml under work/2026-12-02T1823Z-intel/.
- New entries: entries/2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws.md and entries/2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request.md
- Updated entries (read each whole, check the new section and every field its record names, and that the record summary matches the section): entries/2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection.md and entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md
- Run record: runs/2026-12-02/2026-12-02T1823Z-intel.md
- Gate result: check_run.py 2026-12-02T1823Z-intel --pre-verify exits 0 with 0 fails. Warnings: the expected pre-verify fields and source-urls (the gate's own request for the vBulletin vendor note and the Rapid7 tracker pages on github.com returned HTTP 403, all were read at run time and are cached under work/2026-12-02T1823Z-intel/quote-bodies/).
- Note on page reads: extract drops table and sidebar dates on some pages (the previous pass found the CERT-FR version table and the vBulletin write-up timeline only in the cached .html.txt bodies). Check dates and ranges against both the .extract.txt and the .html.txt cache of a page.
- Deltas block (iteration 4 findings and the remediation applied, details in work/2026-12-02T1823Z-intel/remediation.iter4.txt, read it):
  - Mitel: sourcing note now says the CERT-FR page prints 2 December 2026 as its first and last version date, APEX is said to give no flaw ids for its steps (body, the 2026-11-27 section, sourcing note). verify_in_this_iteration: against the CERT-FR and APEX pages.
  - vBulletin: Duarte Santos citation labels, sources[0].date and event_date now 2026-12-01, sourcing note reworded. verify_in_this_iteration: the write-up's timeline and footer date, and that VulnCheck and EUVD date the CVE 2026-12-02.
  - Zimbra: three per-CVE tracker pages added as sources and cited for the range hedge, precondition reworded, one Detection clause and two small phrases cut for the word bound. verify_in_this_iteration: against https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93627.md (and -93628, -93629) and the Rapid7 table, and that the Detection paragraph still states only what its page says.
- Dedup context: coverage_lookup.py as in the definition.

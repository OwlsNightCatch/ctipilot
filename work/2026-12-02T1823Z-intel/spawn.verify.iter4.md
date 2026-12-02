# Brief verify.iter4: cold-reader verification, iteration 4, role post-fix

- Run id: 2026-12-02T1823Z-intel
- Today: 2026-12-02, now about 20:05 UTC
- Iteration: 4, role: post-fix
- Scope file: work/2026-12-02T1823Z-intel/scope.iter4.yaml (one shard). Write verification.iter4.md, verification.iter4.findings.yaml and verification.iter4.claims.yaml under work/2026-12-02T1823Z-intel/.
- New entries: entries/2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws.md and entries/2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request.md
- Updated entries (read each whole, check the new section and every field its record names, and that the record summary matches the section): entries/2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection.md and entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md
- Run record: runs/2026-12-02/2026-12-02T1823Z-intel.md
- Gate result: check_run.py 2026-12-02T1823Z-intel --pre-verify exits 0 with 0 fails. Warnings: the expected pre-verify fields and source-urls (the gate's own request for the vBulletin vendor note and the two Rapid7 tracker pages returned HTTP 403, all three were read at run time and are cached under work/2026-12-02T1823Z-intel/quote-bodies/).
- Deltas block (iteration 3 findings and the remediation applied, details in work/2026-12-02T1823Z-intel/remediation.iter3.txt, read it):
  - Zimbra: cves[].affected strings and the Exposure line carry the tracker's hedges (earliest affected release unknown, complete range unknown), the first two calendar forgeries state their precondition. verify_in_this_iteration: against the per-CVE tracker pages https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93627.md (and -93628, -93629, -50054) and the Rapid7 post's comparison table.
  - vBulletin: sourcing note, the sibling CVEs (CVE-2026-137328 and CVE-2026-137329, patched 19 November, four redacted) and the shortened vendor-note sentence. verify_in_this_iteration: against the write-up's other-vulnerabilities table and the vendor note.
  - Mitel: revision statement dated and cited, partner wording, 'through the five flaws'. verify_in_this_iteration: against Mitel's advisory and CERT-FR. The two file names lsass.dmp and sec.hiv stay on purpose (remediation line 9).
  - nginx2root update section and record summary: Zimbra's row omits the HTTP/3 and resolver flaws. verify_in_this_iteration: against the Zimbra release page and the entry's own list of five.
- Dedup context: coverage_lookup.py as in the definition.

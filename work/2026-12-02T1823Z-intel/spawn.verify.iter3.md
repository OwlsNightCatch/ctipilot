# Brief verify.iter3: cold-reader verification, iteration 3, role post-fix

- Run id: 2026-12-02T1823Z-intel
- Today: 2026-12-02, now about 19:45 UTC
- Iteration: 3, role: post-fix
- Scope file: work/2026-12-02T1823Z-intel/scope.iter3.yaml (75 claims, one shard). Write verification.iter3.md, verification.iter3.findings.yaml and verification.iter3.claims.yaml under work/2026-12-02T1823Z-intel/.
- New entries: entries/2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws.md and entries/2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request.md
- Updated entries (read each whole, check the new section and every field its record names, and that the record summary matches the section): entries/2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection.md and entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md
- Run record: runs/2026-12-02/2026-12-02T1823Z-intel.md
- Gate result: check_run.py 2026-12-02T1823Z-intel --pre-verify exits 0 with 0 fails. Warnings: the expected pre-verify fields, and source-urls (the gate's own request for the vBulletin vendor note and the two Rapid7 tracker pages returned HTTP 403, all three were read at run time and are cached under work/2026-12-02T1823Z-intel/quote-bodies/).
- Deltas block (iteration 2 findings and the remediation applied, details in work/2026-12-02T1823Z-intel/remediation.iter2.txt, read it):
  - Zimbra: the CVE-2026-137843 clause is now cited to the Rapid7 post, the summary no longer says hijacked session. verify_in_this_iteration: both against the Rapid7 post and tracker.
  - vBulletin: the vendor patch note (dated 2026-11-19, readable through the jina rung) is a source and stated in the body, summary and sourcing note, the Detection host signal is reduced to a spawned child process. verify_in_this_iteration: every statement about the vendor note against https://forum.vbulletin.com/forum/vbulletin-announcements/vbulletin-announcements_aa/4513670-security-patch-released-for-self-hosted-vbulletin-6-2-4-6-2-3-and-6-2-2 (cached), and the run record's fetch_failures, bridge_uses and single-source lines.
  - nginx2root update section and record summary: CVE-2026-97629 is now said to be filed by Zimbra in the NGINX2Root row while nginx.org lists it as a TLS session ticket flaw fixed in 1.30.6 and 1.31.7. verify_in_this_iteration: against the nginx.org advisories page and the Zimbra release page.
  - Mitel: the two files are named as CERT-FR lists them (lsass.dmp, sec.hiv) in Detection, the section, the record summary and the action, the exclusivity word about the patch route is removed. verify_in_this_iteration: each against the CERT-FR page.
  - Run record: the Published line accounts for both update records, the vBulletin fetch_failures row is removed, a jina bridge use is added. verify_in_this_iteration: the notes against the entries on disk.
- Dedup context: coverage_lookup.py as in the definition.

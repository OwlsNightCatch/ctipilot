# Brief verify.iter2: cold-reader verification, iteration 2, role post-fix

- Run id: 2026-12-02T1823Z-intel
- Today: 2026-12-02, now about 19:25 UTC
- Iteration: 2, role: post-fix
- Scope file: work/2026-12-02T1823Z-intel/scope.iter2.yaml (68 claims, one shard). Write verification.iter2.md, verification.iter2.findings.yaml and verification.iter2.claims.yaml under work/2026-12-02T1823Z-intel/.
- New entries: entries/2026-12-02/zimbra-collaboration-suite-rapid7-pocs-for-nine-flaws.md and entries/2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request.md
- Updated entries (read each whole, check the new section and every field its record names, and that the record summary matches the section):
  - entries/2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection.md (CERT-FR record of this run, two iteration-1 fixes applied)
  - entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md (NEW this iteration: an update record for the Zimbra 10.1.22 fix row, fields affected_products, body, entities, sources)
- Run record: runs/2026-12-02/2026-12-02T1823Z-intel.md
- Gate result: check_run.py 2026-12-02T1823Z-intel --pre-verify exits 0 with 0 fails. The only warning that is not an expected pre-verify field is source-urls, the gate's own request for the two Rapid7 tracker pages on github.com returned HTTP 403 (the pages were read at run time through fetch_source.py extract, cached under work/2026-12-02T1823Z-intel/quote-bodies/).
- Deltas block (iteration 1 findings and the remediation applied, details in work/2026-12-02T1823Z-intel/remediation.iter1.txt; read it):
  - F3 Mitel APEX date note and Mitel summary hedge: sourcing_note and summary reworded. verify_in_this_iteration: both statements against the cited pages.
  - F3 vBulletin date note: sourcing_note reworded, sources reordered (the write-up is now the primary). verify_in_this_iteration: the date statement, source roles.
  - F3 Zimbra summary modality: summary reworded. verify_in_this_iteration: against the Rapid7 post.
  - F8 Zimbra ranges (tracker added as two sources, cves[].affected and fixed, Exposure line), F9 CVE-2026-50054 CNA score 7.1 against Rapid7's 8.1, F8 Zimbra delegation prerequisite sentence, F14 Exposure wording. verify_in_this_iteration: every range and score against the tracker pages (https://github.com/jburgess-r7/zimbra-vulnerability-tracker and its CVE-2026-50054 page).
  - F8 vBulletin detection scope: Detection and Defender takeaway reworded. verify_in_this_iteration: the telemetry statement against the write-up's proof of concept.
  - F10: Zimbra text names the NGINX2Root patches and the nginx2root entry is in references, plus the new record on the nginx2root entry. verify_in_this_iteration: the record's section and summary against the Zimbra 10.1.22 release page, and that the update-versus-new decision holds.
- Dedup context: coverage_lookup.py as in the definition.

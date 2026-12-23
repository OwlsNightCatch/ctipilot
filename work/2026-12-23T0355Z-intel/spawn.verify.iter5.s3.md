# Brief verify.iter5.s3: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter5.s3.yaml. Write verification.iter5.s3.claims.yaml, verification.iter5.s3.findings.yaml and verification.iter5.s3.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter5.s3` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter5.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md (update, fields actions, body, cves, evidence, headline, summary, tags)
  - entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md (update, fields actions, body, cves, evidence, headline, sources, sourcing_note, summary, title)
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md (update, fields body, evidence, sources, summary, techniques)
  - entries/2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer.md (update, fields actions, body, evidence, sources, sourcing_note, summary, techniques)
- Run record: runs/2026-12-23/2026-12-23T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-23T0355Z-intel --pre-verify at 2026-12-23T05:15:04Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033), so the verifier checks these by hand
  - PASS citation-cve: 7 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 65 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 49 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 21 source date(s) match the publication date their page marks; 18 page(s) mark none; 9 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-23T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-23T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-23T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 8. F11 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer: Microsoft states the retention for sign-in logs only ('Microsoft Entra keeps sign-in logs for 7 days with Microsoft Entra ID Free and for 30 days with P1 or P2. Export the Microsoft Entra sign-in and audit logs'). The parenthesis reads as… | applied: retention stated for sign-in logs
- 11. F11 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack: Low severity. The CCB page the entry cites relays that 'attackers could potentially establish persistence that survives a factory reset or firmware update'; neither this recovery step nor the Defender takeaway says a reset or the 5.5.2 upd… | declined: optional hedge: the analysis is at its word bound and the 2026-11-14 section already states that persistence can survive a reset

## Notes from the main agent

None.

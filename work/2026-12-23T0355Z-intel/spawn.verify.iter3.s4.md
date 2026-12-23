# Brief verify.iter3.s4: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter3.s4.yaml. Write verification.iter3.s4.claims.yaml, verification.iter3.s4.findings.yaml and verification.iter3.s4.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter3.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated.md
  - entries/2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter3.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md (update, fields body, evidence, sources, summary, techniques)
  - entries/2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated.md (update internal, fields cves, evidence, sources, sourcing_note)
- Run record: runs/2026-12-23/2026-12-23T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-23T0355Z-intel --pre-verify at 2026-12-23T05:01:52Z):
  - PASS quote-literal: 21 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033), so the verifier checks these by hand
  - PASS citation-cve: 13 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 62 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 49 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 21 source date(s) match the publication date their page marks; 18 page(s) mark none; 9 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-23T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-23T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-23T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 13. F11 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: The record summary pairs the dismissal with Kintr's warning and leaves out what the section now states, that Babiš says the attack was not the main reason (CTK headline: 'nebyl podle Babiše hlavním důvodem'). It reads as a dismissal for th… | applied: record summary states the stated reason and the hedge
- 14. F11 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: 'The two' has no antecedent in the sentence, and the sentence before names Kintr and Krejčí. CTK means Babiš and Kintr ('se rozcházeli ve filozofii fungování úřadu'). Write 'that he and Kintr differed'. | applied: he and Kintr
- 15. F11 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root: 'changes nobody made' reads as changes that never happened. The cited README says to 'Review the Webmin Actions Log for changes or commands you do not recognize'. Write 'for changes or commands you do not recognise'. | applied: do not recognise
- 16. F11 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root: The README ends the mitigation with 'Install the first Webmin release after 2.680 that includes the fixes below'. 'Until a release above 2.680 ships' lets a reader lift the port restriction when a release appears, before installing it or c… | applied: restriction stays until a fixed release is installed
- 24. F3 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: The cited EUVD record (re-read fresh) carries only the bare reference 'https://customercare.evidian.com/page/q009697' and says nothing about a login. The login wall is on the vendor page, which the delta-66 decision removed from sources. T… | applied: vendor page restored and cited for the login wall
- 25. F6 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: The only source is ENISA's copy of a CVE record on another party's product ('Assigner: OCD'; the CVE record names CNA OCD), with no vendor advisory or discloser cited. The vendor PSIRT page is https://customercare.evidian.com/page/q009697:… | applied: vendor page primary, date basis stated
- 26. F12 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: The national-CERT carve-out covers ENISA only where it is the primary disclosing party or owns the advisory. This record is assigned by OCD ('Assigner: OCD') on Evidian's product and ENISA mirrors it. Set verification: single-source (the s… | applied: single-source
- 28. F3 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: (low confidence) The EUVD record states no 'offers WebAuthn/FIDO2' precondition, only missing authentication in the WebAuthn/FIDO2 REST API of both deployment types. The clause reads as an inference that could let a tenant without FIDO2 si… | applied: precondition removed
- 29. F8 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated: (low confidence) The CNA record the entry already cites for Yokohama also lists '<Zurich Patch 10 Hot Fix 4b', a Zurich bound for a family KB3241765's table (Patch 12 upward) does not list, so a Patch 10 operator finds no fixed build here.… | declined: the KB table is the vendor record; the CNA bounds are self-inconsistent (they also list below Zurich Patch 12), so no bound is added

## Notes from the main agent

None.

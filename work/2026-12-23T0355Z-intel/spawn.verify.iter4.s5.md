# Brief verify.iter4.s5: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter4.s5.yaml. Write verification.iter4.s5.claims.yaml, verification.iter4.s5.findings.yaml and verification.iter4.s5.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter4.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter4.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md (update, fields body, evidence, sources, summary, techniques)
  - entries/2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated.md (update internal, fields cves, evidence, sources, sourcing_note)
  - entries/2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable.md (update, fields actions, body, confidence, cves, evidence, sources, sourcing_note, summary, verification)
- Run record: runs/2026-12-23/2026-12-23T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-23T0355Z-intel --pre-verify at 2026-12-23T05:08:34Z):
  - PASS quote-literal: 24 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033), so the verifier checks these by hand
  - PASS citation-cve: 10 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 65 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 49 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 21 source date(s) match the publication date their page marks; 18 page(s) mark none; 9 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-23T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-23T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-23T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 12. F11 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable: CAREL's sentence is 'preserve the evidence, restrict network access in coordination with site operations and contact psirt@carel.com'. Both surfaces drop the coordination condition, which matters on a refrigeration plant supervisor. Add 'i… | applied: coordination with site operations added
- 13. F11 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable: 'changes nobody made' reads as changes that never happened (the same wording the previous pass had corrected on another entry); the line was rewritten this fire. Write 'changes nobody authorised'. | applied: nobody authorised
- 15. F4 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: (low confidence) No cited page says the advisory holds a fix. The cached copies of https://customercare.evidian.com/page/q009697 show the title and 'This page is only available to logged-in users.' with no fix, version or remediation wordi… | applied: narrowed to content behind a login

## Notes from the main agent

None.

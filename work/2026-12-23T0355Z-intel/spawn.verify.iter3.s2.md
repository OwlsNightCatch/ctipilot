# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/dicker-data-temporary-access-passes-delegated-admin.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md (update, fields actions, body, cves, evidence, headline, sources, sourcing_note, summary, title)
  - entries/2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer.md (update, fields actions, body, evidence, sources, sourcing_note, summary, techniques)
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

- 10. F8 2026-12-23/dicker-data-temporary-access-passes-delegated-admin: The Detection line drops the intruder's two main actions, although the same cited guide gives the check for each: 'review Add user, Update user and any password reset activity', 'Look for apps created since 18 December', and unrecognised u… | applied: guide checks for users, resets and new apps added
- 11. F11 2026-12-23/dicker-data-temporary-access-passes-delegated-admin: The antecedent of 'its' reads as the intruder's own access. The statement says 'They then used our delegated administrative access'. Write 'The intruder then used Dicker Data's delegated administrative access'. | applied: intruder and Dicker Data named
- 12. F11 2026-12-23/dicker-data-temporary-access-passes-delegated-admin: The headline calls Dicker Data a reseller. The company calls itself a 'cloud distributor' whose partners are the resellers, and the entry body says 'distributor'. Write 'Cloud distributor breach'. | applied: distributor
- 17. F11 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer: The section states that the actor searched mailboxes for password, secret, VPN, SQL, connection string and API key, and Microsoft's technique table maps this to T1552.008 ('The actor searched mailboxes for terms such as “password”, “secret… | applied: T1552.008 added

## Notes from the main agent

None.

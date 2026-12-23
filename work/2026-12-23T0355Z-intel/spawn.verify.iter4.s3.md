# Brief verify.iter4.s3: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter4.s3.yaml. Write verification.iter4.s3.claims.yaml, verification.iter4.s3.findings.yaml and verification.iter4.s3.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter4.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/dicker-data-temporary-access-passes-delegated-admin.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter4.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md (update, fields actions, body, cves, evidence, headline, sources, sourcing_note, summary, title)
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields actions, evidence, sources, summary)
  - entries/2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms.md (update, fields body, evidence, headline, sources, sourcing_note, summary, tags)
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

- 6. F11 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: The action says 'during the holidays' and then 'over the holidays' again in one sentence. End it at 'as BACS recommends and the two Basel cantons are doing'. | applied: repetition cut
- 7. F11 2026-12-23/dicker-data-temporary-access-passes-delegated-admin: The sentence names only sign-in logs, so the user, reset, role and consent events read as sign-in log searches. The guide puts them elsewhere: 'In the audit logs, review Add user, Update user and any password reset activity' and 'In the au… | applied: audit logs and app registrations named
- 8. F11 2026-12-23/dicker-data-temporary-access-passes-delegated-admin: Relative status phrase. The statement says 'To date, we have found no evidence that data was stolen or lost' and its metadata shows a revision on 2026-12-22 (published 2026-12-20). Write 'as of 2026-12-22' in place of 'so far'. | applied: as of 2026-12-22

## Notes from the main agent

None.

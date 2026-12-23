# Brief verify.iter5.s4: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter5.s4.yaml. Write verification.iter5.s4.claims.yaml, verification.iter5.s4.findings.yaml and verification.iter5.s4.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter5.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated.md
  - entries/2026-12-23/dicker-data-temporary-access-passes-delegated-admin.md
  - entries/2026-12-23/vaudoise-personal-data-taken-through-a-connected-application.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter5.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms.md (update, fields body, evidence, headline, sources, sourcing_note, summary, tags)
  - entries/2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated.md (update internal, fields cves, evidence, sources, sourcing_note)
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

- 7. F3 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application: blue News carries only 'Kontaktdaten von Kunden und Geschädigten' (customers and injured parties): no former customers and no insured persons on its extract or raw page. Both come from Le Matin ('des clients, d'anciens clients, des assurés… | applied: customers and injured parties
- 9. F11 2026-12-23/dicker-data-temporary-access-passes-delegated-admin: The iteration 3 fix moved users, resets, roles and apps to audit logs but still lists authentication methods under sign-in logs, and drops the guide's scope. The guide puts them at 'Entra ID › Users › select an administrator › Authenticati… | applied: authentication methods page named
- 10. F11 2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms: (pre-existing) A 'Relevance:' label is composition rationale in reader-facing text and is not one of the labelled lines. The sentence is untouched by this fire apart from the file's update; drop the word 'Relevance:' and keep the cited fac… | applied: label removed

## Notes from the main agent

None.

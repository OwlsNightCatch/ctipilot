# Brief verify.iter3.s5: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter3.s5.yaml. Write verification.iter3.s5.claims.yaml, verification.iter3.s5.findings.yaml and verification.iter3.s5.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter3.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/cve-2026-128050-mirth-connect-bridgelink-default-admin.md
  - entries/2026-12-23/vaudoise-personal-data-taken-through-a-connected-application.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter3.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md (update, fields actions, body, cves, evidence, headline, summary, tags)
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

- 9. F11 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application: Le Matin attributes only the banking details to the FAQ ('selon la FAQ publiée par l’assureur'); the former-customers list is its own text on the company statement. Move the Q&A clause to the banking details, and consider adding former cus… | applied: questions and answers moved to the banking details, former customers in exposure
- 18. F8 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack: BSI says 'Bei Verdacht auf eine Kompromittierung sollten alle Zugangsdaten gewechselt werden.' The takeaway and actions now carry no credential change after a compromise, and actions[1] orders a factory reset and nothing about passwords (o… | applied: BSI credential change restored
- 19. F11 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack: Iteration 1 finding 53 named both main-text clauses; only the main-analysis one now says 'in its revision of 22 December'. The takeaway clause still reads as a November fix (the advisory's update log: '22 December,2026: Update'). Add 'sinc… | applied: revision named in the takeaway

## Notes from the main agent

None.

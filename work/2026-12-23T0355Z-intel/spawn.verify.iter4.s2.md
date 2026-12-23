# Brief verify.iter4.s2: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter4.s2.yaml. Write verification.iter4.s2.claims.yaml, verification.iter4.s2.findings.yaml and verification.iter4.s2.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter4.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption.md
  - entries/2026-12-23/vaudoise-personal-data-taken-through-a-connected-application.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter4.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup.md (update internal, fields cves, evidence, sources, sourcing_note)
  - entries/2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer.md (update, fields actions, body, evidence, sources, sourcing_note, summary, techniques)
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

- 9. F11 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer: 'advises' can read as Ivanti's advice. CCB gives it in its own name: 'the CCB advises organisations not to treat the absence of a notification as confirmation that they are unaffected'. Write '..., and itself advises not to treat ...'. | applied: CCB named for its own advice
- 10. F11 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer: Both records, not changed by this fire and shown on the entity pages, are superseded by the new section: Microsoft says 'Since December 18, 2026, Microsoft Defender Experts investigated a campaign' and dates the earliest sign-in to 18 Dece… | applied: two Ivanti registry summaries moved to 2026-12-18
- 11. F11 2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption: The iteration 2 fix (It -> SQL expressions) left one subject for both verbs, so the sentence now says the SQL expressions feature is fixed, not the flaw (the page: 'SQL expressions are enabled by default from Grafana 13.1.0'). Write 'SQL e… | applied: the flaw, not the feature, is fixed

## Notes from the main agent

None.

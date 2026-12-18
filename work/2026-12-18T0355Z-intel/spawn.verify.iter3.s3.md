# Brief verify.iter3.s3: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-18T0355Z-intel/scope.iter3.s3.yaml. Write verification.iter3.s3.claims.yaml, verification.iter3.s3.findings.yaml and verification.iter3.s3.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter3.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username.md
  - entries/2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-18T0355Z-intel --diff --out work/2026-12-18T0355Z-intel/verify.iter3.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md (update, fields body, entities, references, sources)
- Run record: runs/2026-12-18/2026-12-18T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-18T0355Z-intel --pre-verify at 2026-12-18T05:19:07Z):
  - PASS quote-literal: 15 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 22 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 130 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 100 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 12 page(s) mark none; 4 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-18T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-18T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-18T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 5. F11 2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports: The record summary leaves out the section's lead fact, that Ti&m announced on 2026-12-13 its own AI-based cyberattack, which it says it contained (it only alludes to "its own attack"). The record should state what the section states, no mo… | applied: Bedag record summary now opens with Ti&m's own announced attack of 2026-12-13.
- 6. F4 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username: (low confidence) T1078 (Valid Accounts) is the abuse of credentials of existing accounts; the only behavior any cited page states is 'an attacker can register a username that collides with a reserved identity to gain temporary, unintended… | applied: PingAM techniques now T1190 and T1136 (the registration is the only stated behavior); T1078 dropped.
- 7. F14 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username: (low confidence) 'No source' is wider than what was read: the entry's own sourcing_note says 'Ping's advisory SECADV202609 could not be read' (it redirects to a Ping sign-in page), and that advisory is the vendor source most likely to stat… | applied: PingAM: "No cited source states what the elevated access covers".
- 9. F11 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username: (low confidence) The mechanism (a registered username colliding with a reserved identity) does not name the administration console or OAuth clients; those objects presuppose what the elevated access reaches, which the same entry says no so… | applied: PingAM Detection: console and OAuth-client items cut; "the changes made with them" stays.

## Notes from the main agent

Iteration 2 left 31 findings (4 truth, 4 editorial); remediation.iter2.txt records one decision each, all applied. Check each applied fix against its cited passage first. Class sweep done by the main agent beyond the findings: "no source ..." quantifiers in the SIG, Ti&m, FileMaker and PingAM entries were bounded to the pages read ("neither outlet", "Inside IT names no", "no cited page").

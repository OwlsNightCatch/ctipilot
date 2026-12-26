# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-26T0355Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-26T0355Z-intel --diff --out work/2026-12-26T0355Z-intel/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina.md (update, fields actions, body, evidence, headline, immediate_action, sources, sourcing_note, summary, tags, title)
- Threat model records this fire wrote (check only the scope's claims, each against the page or the entry file its `urls` name. An operator's own text is context, never a finding):
  - threat-model/events/EVT-2027-wef-davos.md
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-26T0355Z-intel at 2026-12-26T05:07:29Z):
  - PASS quote-literal: 17 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 19 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 64 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 71 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 11 source date(s) match the publication date their page marks; 22 page(s) mark none; 12 not in the cache
  - summary: 76 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-26T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-26T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 9. F8 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina: This update removed the only statement that attackers also try already-fixed flaws in older versions (the old action 3 and the closing sentence of the old takeaway), and nothing in the entry says it now; an operator whose appliance ran bel… | applied: takeaway states attempts against already-fixed older flaws
- 10. F8 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina: The rewrite dropped how a SEPPmail.cloud tenant tells whether it was hit (the vendor contacts the affected ones directly) and the vendor's data-exposure view for appliances (very unlikely that attackers reached data); the body now states d… | applied: added direct contact with cloud customers and vendor view on appliance data
- 14. F11 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina: The rewritten main analysis and the update section state the same facts twice (only 15.1.2.2 fixes the flaw, 15.1.2.1 does not, CVSS 8.6 with CVE pending), and the takeaway repeats action 1. Cutting the repeats frees the words for the two… | applied: cut the repeated CVSS sentence and the repeated takeaway
- 22. F3 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition: The fix and version come from the page's 'UPDATE 12/22/2026'. The 2026-12-16 text the label dates said 'fixes are in development'. The clause names no revision, so it dates the fix six days early. Fix: 'Rocket's notice, updated 22 December… | applied: names the 22 December update
- 23. F8 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition: 'Unexpected clients' has no baseline and no cited fact gives one, so that half of the Detection line cannot be run. Cut it and keep the runnable sign: connections from the RTE Web host to internal addresses that are not configured hosts. | applied: unexpected-clients clause cut
- 24. F9 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition: (low confidence) The CVE record says 'All 10.* versions of RTE Web are affected', while Rocket's first notice on the cited page says 'security vulnerabilities affecting all releases of RTE Web'. That section is marked 'the update above rep… | applied: adds that the first notice said all releases
- 25. F16 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition: (low confidence) Exploitation is vendor-reported, the flaw is unauthenticated and network-reachable, and Rocket asks for an immediate upgrade plus mainframe credential changes. For anyone running it that is a decision within 7 days beyond… | declined: niche product and no confirmed constituency exposure; doubt resolves to notable
- 26. F11 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition: Repeats actions[1] ('Change every mainframe credential ... whether or not the upgrade is done') and the summary. Cut the takeaway. | applied: takeaway cut

## Notes from the main agent

None.

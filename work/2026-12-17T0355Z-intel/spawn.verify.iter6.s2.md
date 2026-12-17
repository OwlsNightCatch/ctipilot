# Brief verify.iter6.s2: cold-reader verification, iteration 6, role confirmation

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 6, role: confirmation (every claim in scope, read cold). Scope file: work/2026-12-17T0355Z-intel/scope.iter6.s2.yaml. Write verification.iter6.s2.claims.yaml, verification.iter6.s2.findings.yaml and verification.iter6.s2.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter6.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter6.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md (update, fields body, headline, sources, summary)
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md (update, fields actions, body, cves, evidence, headline, immediate_action, priority, sources, sourcing_note, summary, tags, title)
  - entries/2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania.md (improvement, fields evidence, sources, sourcing_note, body)
- Run record: runs/2026-12-17/2026-12-17T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-17T0355Z-intel --pre-verify at 2026-12-17T05:50:35Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 11 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 98 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 85 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 16 page(s) mark none; 3 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

None.

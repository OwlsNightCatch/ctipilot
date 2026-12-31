# Brief verify.iter6.s3: cold-reader verification, iteration 6, role confirmation

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-28T0355Z-intel
- Iteration: 6, role: confirmation (every claim in scope, read cold). Scope file: work/2026-12-28T0355Z-intel/scope.iter6.s3.yaml. Write verification.iter6.s3.claims.yaml, verification.iter6.s3.findings.yaml and verification.iter6.s3.notes.yaml under work/2026-12-28T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-28T0355Z-intel iter6.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-28/blackboard-lms-unauthorised-access-to-some-customer.md
  - entries/2026-12-28/cve-2026-110355-imperia-cms-unauthenticated-server-side.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-28T0355Z-intel --diff --out work/2026-12-28T0355Z-intel/verify.iter6.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields sources, body)
- Run record: runs/2026-12-28/2026-12-28T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-28T0355Z-intel --pre-verify at 2026-12-28T05:59:39Z):
  - PASS quote-literal: 16 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 7 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 22 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 12 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 12 source date(s) match the publication date their page marks; 9 page(s) mark none; 1 not in the cache
  - summary: 84 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-28T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

None.

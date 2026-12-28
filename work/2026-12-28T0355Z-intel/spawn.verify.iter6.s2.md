# Brief verify.iter6.s2: cold-reader verification, iteration 6, role confirmation

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-28T0355Z-intel
- Iteration: 6, role: confirmation (every claim in scope, read cold). Scope file: work/2026-12-28T0355Z-intel/scope.iter6.s2.yaml. Write verification.iter6.s2.claims.yaml, verification.iter6.s2.findings.yaml and verification.iter6.s2.notes.yaml under work/2026-12-28T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-28T0355Z-intel iter6.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-28/basware-intruders-took-historical-supplier-and-invoice.md
  - entries/2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws.md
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

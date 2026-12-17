# Brief verify.iter6.s8: cold-reader verification, iteration 6, role confirmation

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 6, role: confirmation (every claim in scope, read cold). Scope file: work/2026-12-17T0355Z-intel/scope.iter6.s8.yaml. Write verification.iter6.s8.claims.yaml, verification.iter6.s8.findings.yaml and verification.iter6.s8.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter6.s8` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms.md
  - entries/2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap.md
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

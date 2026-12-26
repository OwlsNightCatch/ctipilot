# Brief verify.iter4.s3: cold-reader verification, iteration 4, role confirmation

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 4, role: confirmation (every claim in scope, read cold). Scope file: work/2026-12-26T0355Z-intel/scope.iter4.s3.yaml. Write verification.iter4.s3.claims.yaml, verification.iter4.s3.findings.yaml and verification.iter4.s3.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter4.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition.md
  - entries/2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-26T0355Z-intel --diff --out work/2026-12-26T0355Z-intel/verify.iter4.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves.md (improvement internal, fields cves, sources, evidence)
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-26T0355Z-intel at 2026-12-26T05:22:53Z):
  - PASS quote-literal: 17 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 71 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 73 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 22 page(s) mark none; 12 not in the cache
  - summary: 76 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

None.

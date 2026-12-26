# Brief verify.iter1.s6: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-26T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-26T0355Z-intel/scope.iter1.s6.yaml. Write verification.iter1.s6.claims.yaml, verification.iter1.s6.findings.yaml and verification.iter1.s6.notes.yaml under work/2026-12-26T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-26T0355Z-intel iter1.s6` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-26/adminer-unauthenticated-remote-code-execution-through.md
  - entries/2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-26T0355Z-intel --diff --out work/2026-12-26T0355Z-intel/verify.iter1.s6.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync.md (update, fields cves, evidence, headline, sources, sourcing_note, summary, tags, title)
- Run record: runs/2026-12-26/2026-12-26T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-26T0355Z-intel --pre-verify at 2026-12-26T04:47:45Z):
  - PASS quote-literal: 18 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 59 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 72 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 13 source date(s) match the publication date their page marks; 20 page(s) mark none; 12 not in the cache
  - summary: 79 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-26T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

None.

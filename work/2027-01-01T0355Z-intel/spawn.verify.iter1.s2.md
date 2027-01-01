# Brief verify.iter1.s2: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2027-01-01T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2027-01-01T0355Z-intel/scope.iter1.s2.yaml. Write verification.iter1.s2.claims.yaml, verification.iter1.s2.findings.yaml and verification.iter1.s2.notes.yaml under work/2027-01-01T0355Z-intel/ and close with `python3 tools/verify_close.py 2027-01-01T0355Z-intel iter1.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2027-01-01T0355Z-intel --diff --out work/2027-01-01T0355Z-intel/verify.iter1.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo.md (update, fields affected_products, cves, sources, body)
  - entries/2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated.md (update internal, fields cves, evidence, sources)
  - entries/2026-12-29/cve-2026-160357-hitachi-content-platform.md (update, fields actions, body, cves, summary)
- Run record: runs/2027-01-01/2027-01-01T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2027-01-01T0355Z-intel --pre-verify at 2027-01-01T04:47:05Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 33 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 42 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 7 page(s) mark none; 3 not in the cache
  - summary: 86 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2027-01-01T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

None.

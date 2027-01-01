# Brief verify.iter1.s1: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2027-01-01T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2027-01-01T0355Z-intel/scope.iter1.s1.yaml. Write verification.iter1.s1.claims.yaml, verification.iter1.s1.findings.yaml and verification.iter1.s1.notes.yaml under work/2027-01-01T0355Z-intel/ and close with `python3 tools/verify_close.py 2027-01-01T0355Z-intel iter1.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2027-01-01T0355Z-intel --diff --out work/2027-01-01T0355Z-intel/verify.iter1.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root.md (update, fields actions, affected_products, headline, sources, summary, techniques, body)
  - entries/2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset.md (update, fields body, cves, sources, summary, tags)
- Run record: runs/2027-01-01/2027-01-01T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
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

# Brief verify.iter1.s6: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-24T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-24T0355Z-intel/scope.iter1.s6.yaml. Write verification.iter1.s6.claims.yaml, verification.iter1.s6.findings.yaml and verification.iter1.s6.notes.yaml under work/2026-12-24T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-24T0355Z-intel iter1.s6` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-24T0355Z-intel --diff --out work/2026-12-24T0355Z-intel/verify.iter1.s6.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure.md (update, fields cves, evidence, headline, sources, sourcing_note, summary, tags, body)
  - entries/2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags, title, verification)
- Run record: runs/2026-12-24/2026-12-24T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-24T0355Z-intel --pre-verify at 2026-12-24T04:51:03Z):
  - PASS quote-literal: 27 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494), so the verifier checks these by hand
  - PASS citation-cve: 20 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 80 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 119 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 19 source date(s) match the publication date their page marks; 29 page(s) mark none; 4 not in the cache
  - summary: 74 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-24T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

None.

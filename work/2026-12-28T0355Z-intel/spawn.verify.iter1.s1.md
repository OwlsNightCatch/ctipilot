# Brief verify.iter1.s1: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-28T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-28T0355Z-intel/scope.iter1.s1.yaml. Write verification.iter1.s1.claims.yaml, verification.iter1.s1.findings.yaml and verification.iter1.s1.notes.yaml under work/2026-12-28T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-28T0355Z-intel iter1.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-28T0355Z-intel --diff --out work/2026-12-28T0355Z-intel/verify.iter1.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce.md (correction, fields actions, body, cves, evidence)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields sources, body)
- Run record: runs/2026-12-28/2026-12-28T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-28T0355Z-intel --pre-verify at 2026-12-28T05:03:39Z):
  - PASS quote-literal: 16 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 7 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 22 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 12 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 14 source date(s) match the publication date their page marks; 9 page(s) mark none; 1 not in the cache
  - summary: 84 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-28T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- Halo status page: it is a living incident page whose metadata states no date; its visible text prints "December 28, 2026 4:31AM UTC" (latest update) and "December 27, 2026 11:38PM UTC". Its printed WAF rules block every POST to /api/tickets and /api/kbarticle/vote; Huntress describes narrower rules. The entry follows the vendor page.
- Pexip security bulletins and network-deployment pages carry no date. The bulletin table has one row per CVE with month, affected and fixed versions: CVE-2026-138599 is a November 2026 row, CVE-2026-156884 and CVE-2026-138585 are December rows. 19 CVEs across both months.
- Basware: the Rhätische Bahn page is Basware's own undated customer case study. No public Basware statement on the breach was found.
- pirobase imperia release page: dated 2026-08-26; German. The researcher advisory (RCE Security) is dated 2026-10-20.
- verify_in_this_iteration: the Danfoss correction record (software 5.5.2 fixes CVE-2026-129713, affected 5.4.0 and earlier) against both Danfoss advisories and the Claroty post, including that 5.5.2 is newer than the R4.3.1 fix build.

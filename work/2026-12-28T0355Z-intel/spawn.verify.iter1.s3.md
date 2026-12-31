# Brief verify.iter1.s3: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-28T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-28T0355Z-intel/scope.iter1.s3.yaml. Write verification.iter1.s3.claims.yaml, verification.iter1.s3.findings.yaml and verification.iter1.s3.notes.yaml under work/2026-12-28T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-28T0355Z-intel iter1.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-28/adesso-se-intruders-reached-its-jira-confluence-and-in-house.md
  - entries/2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws.md
- Run record: runs/2026-12-28/2026-12-28T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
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

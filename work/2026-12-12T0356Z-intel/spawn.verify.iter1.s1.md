# Brief verify.iter1.s1: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-12T0356Z-intel/scope.iter1.s1.yaml. Write verification.iter1.s1.claims.yaml, verification.iter1.s1.findings.yaml and verification.iter1.s1.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter1.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter1.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md (update, fields summary, evidence, body)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T04:47:20Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 13 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 57 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 58 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 13 page(s) mark none; 4 not in the cache
  - summary: 69 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.

## Notes from the main agent

- NCSC-CH hub posts (13354 NetScaler, 13357-13360, 13353, 13320, 13336, 13358/13359 Apache) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`, not `extract`.
- Fortinet FG-IR-26-290 (FortiManager entry update): the page prints only "Initial publication 2026-12-09" and its Recovery section is undated. The entry states the Recovery guidance as Fortinet's, with no date for when it was added.
- Huntress ARTEX page (NemesIIS entry update): the page says 2026-12-08 in "Update #7" and 2026-12-09 in its background paragraph for the first exploitation it saw. The entry uses 2026-12-08, the dated statement.
- MSRC CVE-2026-105519 is a living page (revision 2 on 2026-12-11): read it fresh. CVE-2026-142748 is rev 2.1, 2026-12-09, unchanged.
- The Bedag communique (bedag.ch) was unreachable from here on every transport: the entry rests on Inside IT, Polizei.news and Keystone-SDA relays, so a claim about "what Bedag says" must be checked against those relays, not a Bedag page.
- The God Mode entry's primary is eaton-works.com's own post (found with `url --grep god-mode` on the homepage); databreaches.net 403s.
- Backlog row AIM Consulting SA was struck this fire (moved to ## Struck), the run record's notes say so.

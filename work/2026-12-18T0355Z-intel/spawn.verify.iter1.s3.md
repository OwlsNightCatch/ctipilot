# Brief verify.iter1.s3: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-18T0355Z-intel/scope.iter1.s3.yaml. Write verification.iter1.s3.claims.yaml, verification.iter1.s3.findings.yaml and verification.iter1.s3.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter1.s3` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-18T0355Z-intel --diff --out work/2026-12-18T0355Z-intel/verify.iter1.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve.md (update, fields actions, body, cves, headline, sources, summary, tags, techniques)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields affected_products, entities, sources)
  - entries/2026-12-17/cve-2026-151754-barracuda-email-security-gateway.md (update internal, fields cves, evidence, sources)
- Run record: runs/2026-12-18/2026-12-18T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-18T0355Z-intel --pre-verify at 2026-12-18T04:49:49Z):
  - PASS quote-literal: 15 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 22 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 117 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 96 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 11 page(s) mark none; 4 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-18T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- The Unit 42 file (GitHub timely-threat-intel) carries no metadata date; its own heading names 2026-12-15, which is the date the ARTEX entry's source record cites.
- Redis and HashiCorp bulletins are living pages with dated update blocks (Redis: 2026-12-16 18:00 and 2026-12-17 23:26 UTC; HashiCorp HCSEC-2026-64: updated 2026-12-17 20:22 UTC); the entries cite the page's publication date (2026-12-16 and 2026-12-07) by the source-date rule and name the update date in prose. The cached bodies hold every update block.
- Mitel MISA-2026-0015 lists 15 CVEs on its page today; the entry's cves[] carries all 15 (the 2026-12-04 record carried 12).
- The FileMaker entry's EUVD source is dated by the page's printed publication date (2026-09-23); the CISA KEV feed is the 2026-12-16 listing.

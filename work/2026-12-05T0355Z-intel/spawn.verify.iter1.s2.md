# Brief verify.iter1.s2: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-05T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-05T0355Z-intel/scope.iter1.s2.yaml. Write verification.iter1.s2.claims.yaml, verification.iter1.s2.findings.yaml and verification.iter1.s2.notes.yaml under work/2026-12-05T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-05T0355Z-intel iter1.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-05/cve-2025-54253-adobe-experience-manager-forms-on-jee.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-05T0355Z-intel --diff --out work/2026-12-05T0355Z-intel/verify.iter1.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev.md (update, fields title, headline, summary, tags, cves, sources, evidence, sourcing_note, body)
- Run record: runs/2026-12-05/2026-12-05T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-05T0355Z-intel --pre-verify at 2026-12-05T05:06:15Z):
  - PASS quote-literal: 5 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 8 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 59 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 88 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 7 source date(s) match the publication date their page marks; 8 page(s) mark none; 5 not in the cache
  - summary: 67 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-05T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- The CISA KEV rows (Ping pair added 2026-12-04, CVE-2025-54253 added 2025-10-15, CVE-2025-54254 absent as of the 2026-12-04 catalogue release) were read with `python3 tools/fetch_source.py --run 2026-12-05T0355Z-intel cisa-kev <ids>`; the catalogue JSON it cites is a data feed, not a page, so judge those clauses by that recipe's output.
- Ping Identity's own advisory PingIDM-SECADV202607 is behind a customer sign-in on every transport; the Ping entry's mechanics, scores and versions rest on the CNA records served by ENISA EUVD, cited by page URL.
- The AEM Forms bulletin APSB25-82 prints its table row as `| APSB25-82 | August 5, 2025 | 1 |`; read the Affected versions, Solution and Vulnerability details tables from the raw page if `extract` drops one.
- Four existing entries carry this fire's changelog record; two of them (Zimbra, CODESYS) had wording fixed in place after the record was added, still inside this fire's one record.

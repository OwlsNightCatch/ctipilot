# Brief verify.iter1.s4: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-22T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-22T0355Z-intel/scope.iter1.s4.yaml. Write verification.iter1.s4.claims.yaml, verification.iter1.s4.findings.yaml and verification.iter1.s4.notes.yaml under work/2026-12-22T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-22T0355Z-intel iter1.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup.md
  - entries/2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable.md
- Run record: runs/2026-12-22/2026-12-22T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-22T0355Z-intel --pre-verify at 2026-12-22T04:36:05Z):
  - PASS quote-literal: 9 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 2 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 19 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 52 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS field-tokens: 4 version(s) or score(s) not on the readable pages of an entry with an unreadable cited page (not machine-checkable; left to the verifier)
  - PASS source-date: 12 source date(s) match the publication date their page marks; 8 page(s) mark none
  - summary: 73 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-22T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- The Ivanti cloud status page (https://status.ivanticloud.com/incidents/7s1snlgcr914) and the ClickDimensions status page (https://status.clickdimensions.com/) are client-rendered; the composer read them through WebFetch, so they may not be in the fire's cache. Read them fresh (WebFetch with the outbound-links template) before judging the quotes and statements that rest on them.
- The CAREL entry rests on one CSIRT Italia alert (Italian). Its exploitation sentence, score, affected versions and mitigation wording are the claims to read against the Italian original; the CVE record and EUVD were unreachable.
- The Apple CVE-2026-145459 entry deliberately carries no CVSS (Apple, the CNA, gives none); vector and auth in `cves[]` follow the CVE record's CISA-ADP vector and are not claims about Apple's page.
- Updated entries (Drupal, Java4Shell, NemesIIS, ARTEX): the record's `fields` come from the tool's diff; read the new section and every changed field.

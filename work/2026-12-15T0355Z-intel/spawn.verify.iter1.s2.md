# Brief verify.iter1.s2: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-15T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-15T0355Z-intel/scope.iter1.s2.yaml. Write verification.iter1.s2.claims.yaml, verification.iter1.s2.findings.yaml and verification.iter1.s2.notes.yaml under work/2026-12-15T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-15T0355Z-intel iter1.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-15T0355Z-intel --diff --out work/2026-12-15T0355Z-intel/verify.iter1.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields affected_products, entities, evidence, sources, sourcing_note, body)
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md (update, fields actions, body, cves, summary)
- Run record: runs/2026-12-15/2026-12-15T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-15T0355Z-intel --pre-verify at 2026-12-15T04:47:38Z):
  - PASS quote-literal: 14 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 84 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 27 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 6 page(s) mark none; 1 not in the cache
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-15T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- Etherscan's incident page (status.etherscan.io) prints no date; The Hacker News dates its report of it 2026-12-14, and the entry's inline cite of Etherscan carries no date for that reason.
- The Inside IT article on the Primarschule Wilen is paywalled in `extract`; the school presidency's statement sits in the cached raw HTML of that URL (read it there, the passage starts "Die Primarschule Wilen im Kanton Thurgau hat am 21. November").
- The Fortinet FG-IR-26-280 page's `extract` drops the sidebar; the CVSS 9.8 (CRITICAL) on the FortiWeb entry is cited to the NCSC-CH hub post instead, whose text carries "CVSS3.1: 9.8 (CRITICAL)".
- The PAN-OS CVE record (security.paloaltonetworks.com/json/CVE-2026-0342) is a JSON feed whose timeline carries four ETA-removal stamps (2026-12-10T17:30, 2026-12-11T17:30, 2026-12-11T23:45, 2026-12-14T04:45); the entry's new section quotes them.
- Europol's own release for Operation Dystopia returned nothing on `extract`; the Dystopia entry's sourcing note says so.

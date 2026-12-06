# Brief verify.iter1: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-06T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-06T0355Z-intel/scope.iter1.yaml. Write verification.iter1.claims.yaml, verification.iter1.findings.yaml and verification.iter1.notes.yaml under work/2026-12-06T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-06T0355Z-intel iter1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-06T0355Z-intel --diff --out work/2026-12-06T0355Z-intel/verify.iter1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix.md (update, fields body, evidence, sources, sourcing_note, summary)
  - entries/2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily.md (update, fields body, classification, headline, sources, sourcing_note, summary)
- Run record: runs/2026-12-06/2026-12-06T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-06T0355Z-intel --pre-verify at 2026-12-06T04:21:13Z):
  - PASS quote-literal: 1 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: no cited clause names a CVE id
  - PASS citation-tokens: 16 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: no fix field of this run states a version
  - PASS source-date: 3 source date(s) match the publication date their page marks; 1 page(s) mark none
  - summary: 64 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-06T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- Both entries are updates: check the new section and every field in the record's `fields` against its cited pages. The Infomaniak status page prints its event date as "05/12/2026 10:00" (5 December 2026) and its text is French (quoted in translation); the DPO Partage page is French too. GL.iNet's timeline page prints times as "Nov 20, 05:44" and "Dec 1, 14:20" in a table without the year; the year is 2026 from the page title and URL. RemoteToHome's page has no publication date (its text says "Last reviewed: 2026-12-05 23:26 UTC"); the entry keeps 2026-11-23 as that source's date from the earlier record.
- The Infomaniak update reorders `sources[]` (the status page is now first and primary, Fuites Infos corroborating) and moves `classification.reliability` from C to B because the first-party statement is now the primary: check that the rating follows its sourcing.
- GL.iNet: the main analysis was cut in two places to stay under the word bound (a duplicated clause about the vendor's earlier single indicator, and a sentence already carried in the 2026-11-29 section); confirm nothing the entry still relies on was lost.

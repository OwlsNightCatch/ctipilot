# Brief verify.iter1: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-14T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-14T0355Z-intel/scope.iter1.yaml. Write verification.iter1.claims.yaml, verification.iter1.findings.yaml and verification.iter1.notes.yaml under work/2026-12-14T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-14T0355Z-intel iter1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-14T0355Z-intel --diff --out work/2026-12-14T0355Z-intel/verify.iter1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, evidence, sources, techniques)
- Run record: runs/2026-12-14/2026-12-14T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-14T0355Z-intel --pre-verify at 2026-12-14T04:25:31Z):
  - PASS quote-literal: 2 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: no cited clause names a CVE id
  - PASS citation-tokens: 4 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: no fix field of this run states a version
  - PASS source-date: 1 source date(s) match the publication date their page marks
  - summary: 71 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-14T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

The only changed entry is the NemesIIS entry: this fire's record (update, 2026-12-14) appends a section drawn from Unit 42's revised brief and Sophos MDR's post of 2026-12-13, plus two evidence quotes, one source and two ATT&CK ids. The Unit 42 page's metadata prints date_published 2026-12-11 and date_modified 2026-12-13 with the headline marked "Updated Dec 12"; the entry cites it by its publication date. The run record's notes hold borderline-drop lines and one next-fire pointer only.

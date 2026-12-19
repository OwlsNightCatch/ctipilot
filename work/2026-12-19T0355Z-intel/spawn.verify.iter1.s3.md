# Brief verify.iter1.s3: cold-reader verification, iteration 1, role first

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-19T0355Z-intel
- Iteration: 1, role: first (every claim in scope). Scope file: work/2026-12-19T0355Z-intel/scope.iter1.s3.yaml. Write verification.iter1.s3.claims.yaml, verification.iter1.s3.findings.yaml and verification.iter1.s3.notes.yaml under work/2026-12-19T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-19T0355Z-intel iter1.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-19/university-of-basel-reports-theft-of-about-54-000-personal.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-19T0355Z-intel --diff --out work/2026-12-19T0355Z-intel/verify.iter1.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, sources)
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md (update, fields actions, body, evidence, headline, immediate_action, sourcing_note, summary)
- Run record: runs/2026-12-19/2026-12-19T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-19T0355Z-intel --pre-verify at 2026-12-19T05:05:05Z):
  - PASS quote-literal: 22 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 6 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 39 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 3 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 44 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 16 source date(s) match the publication date their page marks; 6 page(s) mark none; 5 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-19T0355Z-intel <CVE|name|URL>`.

## Notes from the main agent

- Acronis pages (security-advisory.acronis.com advisories and updates) are client-rendered: the fetcher's extract returns a shell and the jina pool is out of credit, so the readable copies are the jina snapshots in `work/2026-12-19T0355Z-intel/quote-bodies/*.jina.txt` (grep them: SEC-12765, SEC-12778, UPD-2612-a721-d5bc, UPD-2612-c862-3fbe). Read those, not a fresh fetch.
- The Red Hat CVE page for CVE-2026-127227 prints no date; the entry gives 2026-12-15 from the Keycloak 26.8.3 release post, which names both CVEs and is dated 2026-12-15.
- The updated entries (Oracle, tl, 1Password, FortiWeb, SonicWall, NemesIIS, Acronis) carry this fire's record on top of earlier history: check the new section and every changed field against its cited page; earlier sections are not in scope unless this fire's record rewrote them.

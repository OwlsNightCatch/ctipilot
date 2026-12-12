# Brief verify.iter4.s2: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter4.s2.yaml. Write verification.iter4.s2.claims.yaml, verification.iter4.s2.findings.yaml and verification.iter4.s2.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter4.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template.md
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter4.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, cves, entities, evidence, sources, sourcing_note, techniques, immediate_action)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T05:25:02Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 15 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 84 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 62 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 23 source date(s) match the publication date their page marks; 16 page(s) mark none; 4 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-12T0356Z-intel/verification.iter3*.findings.yaml and work/2026-12-12T0356Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 4. F11 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: Reader-facing prose points at 'the existing entry' and 'the existing IIS patching and key-rotation work' (composition cross-reference). Name the flaw and its fix state in a clause (CVE-2026-142748, fixed 2026-12-08, exploited) and leave th… | applied: Czech entry Detection and takeaway now name CVE-2026-142748, fixed 2026-12-08 and exploited, instead of "the existing entry".
- 9. F16 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template: (low confidence) A pre-authentication code-execution flaw that ENISA marks exploited from the day of publication, on a Basel-made CMS whose vendor case study lists a Swiss city (the Lugano case study, undated, says the city started using M… | declined: Magnolia stays notable: constituency evidence is an undated vendor case study and exploitation rests on one EUVD field; doubt resolves to notable.

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`. 13353 is the CVE-2026-105519 IIS advisory and 13320 the CVE-2026-142748 one.
- The Magnolia entry cites the 6.4.12 release notes and known-issues pages (read fresh this fire, both updated 2026-12-07) and labels the 6.4.11 release notes with the printed update date 2026-10-29 (its JSON-LD dateModified is 2026-12-02). Its priority stays notable on purpose: the constituency evidence is an undated vendor case study and exploitation rests on one EUVD field.
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday.
- The NetScaler entry carries the Console bulletin CTX697402 (Critical, published 2026-12-10, CVE-2026-141122 and CVE-2026-141123, fixed in NetScaler Console 14.1-74.36); its title was shortened to 154 characters this iteration.
- Iteration 3 fixes to check first: Czech entry Detection and takeaway now name CVE-2026-142748; Secret Blizzard "most prominently targeted" wording; Vite mass-scanning sentence; God Mode Exposure wording; run-record contradictions note, ncsc-csh bridge_uses outcome and Coverage gaps line.

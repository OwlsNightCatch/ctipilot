# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-13T0356Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-13T0356Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-13T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-13T0356Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-13/french-treasury-directorate-breached-through-a-recent.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-13T0356Z-intel --diff --out work/2026-12-13T0356Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw.md (update, fields body, sources, sourcing_note, summary, immediate_action)
  - entries/2026-12-12/czech-interior-ministry-shuts-down-its-network-after.md (update, fields body, headline, sources, sourcing_note, summary)
- Run record: runs/2026-12-13/2026-12-13T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-13T0356Z-intel --pre-verify at 2026-12-13T04:48:33Z):
  - PASS quote-literal: 2 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 1 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 22 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: no fix field of this run states a version
  - PASS source-date: 13 source date(s) match the publication date their page marks; 1 page(s) mark none; 1 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-13T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-13T0356Z-intel/verification.iter2*.findings.yaml and work/2026-12-13T0356Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 3. F4 2026-12-13/french-treasury-directorate-breached-through-a-recent: (low confidence) T1190 is Exploit Public-Facing Application, but neither the communiqué ('une récente faille critique liée à un applicatif Microsoft') nor the Challenges/AFP report says the application is internet-facing; iteration 1 remov… | declined: T1190 stays: the communiqué says a critical flaw in a Microsoft application was exploited to access the directorate's system, and T1190 is the closest active id for exploiting a flaw for initial access; the entry never says the application…
- 5. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: Tenable (published and last modified 2026-12-10, before Microsoft's revision 2.1) carries the earlier condition: 'IIS applications that use ASP.NET Forms authentication and configuration-based access restrictions on a protected endpoint, a… | applied: IIS Exposure: the condition cites the MSRC page (revision 2.1 FAQ), Tenable is kept for "not every deployment uses these settings" and named as relaying the earlier wording.
- 6. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: The clause ends on the MSRC CVE page, which carries the revision log and the FAQ but no prioritisation list. The list ('IIS servers that rely on URL-based authorization, such as deny rules that protect sensitive paths') is on the MSRC cust… | applied: IIS section: the revision clause ends on the MSRC page, the guidance's priority list is its own clause cited to the MSRC blog.
- 7. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: (low confidence) The guidance page's own change log dates this statement to a revision: 'December 12, 2026: Clarified that the December 10 Windows update doesn't include the December 8 .NET Framework security update'. Tenable on 2026-12-10… | applied: IIS section: the statement that the update does not include the .NET Framework update is dated as clarified on 2026-12-12 (the guidance's change log).
- 8. F3 2026-12-12/czech-interior-ministry-shuts-down-its-network-after: (low confidence) BleepingComputer's text never names the agency: it reads 'the announcement said' with the link text pointing at https://www.dia.gov.cz/cs/aktuality/docasna-nedostupnost-czechpoint-portalu-obcana-pvs-a-edokladu, which now r… | applied: Czech entry: the agency's name replaced by "an announcement it links on dia.gov.cz" in the body and the sourcing note.

## Notes from the main agent

- Fix round 2 changed: the SOCRadar and Hudson Rock clauses in the NemesIIS entry, the IIS Exposure citation and the revision clauses (MSRC page versus MSRC customer guidance, the guidance's 2026-12-12 clarification), the Czech entry's wording for the BleepingComputer-linked announcement, the Booba summary's RESE unaffected clause and the run record's Published paragraph.
- Finding 3 of iteration 2 (T1190 on the Treasury entry, low confidence) was declined with a rebuttal in remediation.iter2.txt.

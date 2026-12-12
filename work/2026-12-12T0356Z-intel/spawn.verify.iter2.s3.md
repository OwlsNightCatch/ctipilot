# Brief verify.iter2.s3: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter2.s3.yaml. Write verification.iter2.s3.claims.yaml, verification.iter2.s3.findings.yaml and verification.iter2.s3.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter2.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads.md
  - entries/2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-12T0356Z-intel --diff --out work/2026-12-12T0356Z-intel/verify.iter2.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, cves, entities, evidence, sources, sourcing_note, techniques)
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T05:02:08Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 15 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 78 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 60 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 23 source date(s) match the publication date their page marks; 14 page(s) mark none; 4 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-12T0356Z-intel/verification.iter1*.findings.yaml and work/2026-12-12T0356Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 15. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: the cited Polizeiticker page says only 'Der Kanton Neuenburg hat am Freitag (11.12.2026) zahlreiche Onlinedienste aufgrund neu entdeckter kritischer Sicherheitslücken vorsorglich abgeschaltet' and names no earlier shutdown, so 'second' (an… | applied: "second" dropped from the section and the record summary, the first shutdown of 2026-12-09 is cited to ICTjournal.
- 19. F14 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries: (low confidence) the researcher's own page describes the Sri Lanka exposure as 'Vulnerabilities in the Readmission Case Management System (RCMS) made it possible to manage deportation/readmission applications for 40k individuals' and Zambi… | applied: title and headline now say visa, passport and migration data.
- 21. F3 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: The EUVD page prints 'Published Nov 30, 2026, 10:25:25 PM, updated Dec 11, 2026, 9:03:17 PM'. The label and sources[].date carry the 2026-12-11 revision stamp, 11 days after the page's publication date. Label it 2026-11-30 and name the rev… | applied: EUVD cites and sources[].date relabelled 2026-11-30 (the page's publication date), the prose names the 2026-12-11 update.
- 25. F11 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: No range is stated above in the body: the prose gives only the fixed releases, the affected ranges (4.0.0 to before 6.4.6, 7.0.0 to before 7.3.8, 8.0.0 to before 8.1.7, 8.2.0 to before 8.2.5, 8.3.0 to before 8.3.7, vite-plus before 1.5.1)… | applied: affected ranges stated in Exposure with the GHSA cite.
- 26. F11 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads: (low confidence) The quote is a JSON key fragment, not page prose: the visible EUVD text reads 'Exploited since Dec 11, 2026, 12:00:00 AM.' and the embedded raw JSON reads "exploitedSince":"Dec 11, 2026, 12:00:00 AM" with no space after th… | applied: evidence quote replaced with the visible sentence "Exploited since Dec 11, 2026, 12:00:00 AM."

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`.
- The NetScaler entry now carries the Console bulletin CTX697402 (read fresh this fire: Critical, initial publication 2026-12-10, CVE-2026-141122 and CVE-2026-141123, NetScaler Console 14.1-74.36). Check the new cves[] rows, the added sources[] row, the summary, action and Exposure clauses against that page and CTX697390.
- Finding 22 (Magnolia source date) and 27 (Magnolia priority) were declined with a rebuttal, see Deltas.
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday.

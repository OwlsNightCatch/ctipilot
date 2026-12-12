# Brief verify.iter3.s4: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-12T0356Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-12T0356Z-intel/scope.iter3.s4.yaml. Write verification.iter3.s4.claims.yaml, verification.iter3.s4.findings.yaml and verification.iter3.s4.notes.yaml under work/2026-12-12T0356Z-intel/ and close with `python3 tools/verify_close.py 2026-12-12T0356Z-intel iter3.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template.md
  - entries/2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries.md
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md
- Run record: runs/2026-12-12/2026-12-12T0356Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-12T0356Z-intel --pre-verify at 2026-12-12T05:14:25Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 15 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 1 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 84 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 62 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 23 source date(s) match the publication date their page marks; 16 page(s) mark none; 4 not in the cache
  - summary: 70 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-12T0356Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-12T0356Z-intel/verification.iter2*.findings.yaml and work/2026-12-12T0356Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F14 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template: No cited page can support 'the only source to say so'; the EUVD record says only 'Exploited since Dec 11, 2026, 12:00:00 AM.' The entry's own body bounds it ('no other source reviewed says whether it is exploited'), and the summary drops t… | applied: summary now says "the only source reviewed to say so".
- 2. F14 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template: Same unbounded 'only' as the summary; nothing cited shows no other source states exploitation (the vendor pages do not mention it, which the greps confirm, but that covers the vendor only). Write 'the only source reviewed that states explo… | applied: sourcing_note now says "the only source reviewed that states exploitation".
- 3. F8 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template: The vendor's 6.4 line has moved on and the entry never says so. https://docs.magnolia-cms.com/product-docs/releases/release-notes-for-magnolia-dx-core-6.4.12/ (delivered 2026-11-12, updated 2026-12-07) says 'The Mail module renders FreeMar… | applied: Magnolia 6.4.12 release notes and known-issues pages read (6.4.12 includes the 6.4.11-sp1 change, 6.4.12-sp2 fixes further vulnerabilities): both added as sources, cited in the body, summary and action name 6.4.12-sp2.
- 4. F3 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template: (low confidence) The page's visible dateline is 'Delivered on October 13, 2026 • Page updated on October 29, 2026'; 2026-12-02 is only the JSON-LD dateModified, about five weeks after the printed update date. The rebuttal that the CVE note… | applied: label and sources[].date now the printed update date 2026-10-29, the body says the page carries the note without dating it.
- 14. F14 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries: The researcher's page (https://eaton-works.com/2026/12/10/god-mode-at-the-border/) describes the Sri Lanka exposure as 'Vulnerabilities in the Readmission Case Management System (RCMS) made it possible to manage deportation/readmission app… | applied: Exposure scoped to the systems where applications were exposed, contact fields stated as those of the published files.
- 15. F14 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries: Same defect as the Exposure line: Sri Lanka's exposed system is the RCMS deportation/readmission case system (researcher's page), not a portal officials submit travel applications to, and no cited page ties service-passport numbers, itiner… | applied: takeaway narrowed to Nigeria, Ethiopia, Fiji and Ghana.
- 16. F14 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries: (low confidence) The researcher's page describes Zambia's exposure as 'A vulnerable web API in the Zambia Immigration Management System (ZIMS) opened to door to searching the passport/traveler database' and Fiji's as an account-based view… | applied: headline says "immigration systems".

## Notes from the main agent

- NCSC-CH hub posts (13354, 13359, 13353, 13320) cache no body under their human URL: read them with `python3 tools/fetch_source.py --run <run-id> ncsc-csh post <id>`.
- The Magnolia entry now cites the 6.4.12 release notes and known-issues pages (read fresh this fire, both updated 2026-12-07) and labels the 6.4.11 release notes with the printed update date 2026-10-29 (its JSON-LD dateModified is 2026-12-02).
- The Booba entry's weekday phrasing ("the Thursday morning before this 2026-12-11 article") is deliberate: the gate refuses a date it derives from a weekday.
- The NetScaler entry carries the Console bulletin CTX697402 (Critical, published 2026-12-10, CVE-2026-141122 and CVE-2026-141123, fixed in NetScaler Console 14.1-74.36).

# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-02T2049Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-02T2049Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.md, verification.iter2.s2.findings.yaml and verification.iter2.s2.claims.yaml under work/2026-12-02T2049Z-intel/.
- Updated entries (read each whole, check this fire's section and every field its record names, and that the record summary states what the section states; `python3 tools/entry_record.py review <id> --run-id 2026-12-02T2049Z-intel` shows the changes):
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (update, fields affected_products, body, entities, sources, summary)
  - entries/2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds.md (update, fields body, entities, evidence, sources, sourcing_note, techniques, verification)
- Run record: runs/2026-12-02/2026-12-02T2049Z-intel.md
- Gate result (check_run.py 2026-12-02T2049Z-intel --pre-verify at 2026-12-02T21:27:21Z):
  - PASS quote-literal: 3 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 4 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 25 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 31 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 4 source date(s) match the publication date their page marks
  - summary: 62 pass · 4 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-02T2049Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-02T2049Z-intel/verification.iter1*.findings.yaml and work/2026-12-02T2049Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 5. F3 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce: The Cisco page's header reads 'First Published: 2026 November 18 16:00 GMT' and 'Last Updated: 2026 December 2 19:47 GMT' (raw HTML, fresh); the revision table gives 1.0 initial release 2026-NOV-18 and 1.5 on 2026-NOV-30. The label 2026-11… | applied: Cisco label changed to the page's First Published date 2026-11-18 on all eight citations and in sources[]; the 1.6 revision stays in the prose
- 6. F9 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce: The newest section says Cisco's advisory 'reached version 1.6 (status Final, 2026-DEC-02)' and now says workarounds exist for a number of products; the summary and the Exposure line still present version 1.5 as the advisory's current state… | applied: summary, Exposure line and the 2026-11-26 section now say version 1.6 (Catalyst Center, IOS XE, ISE not affected and Secure Network Analytics, Secure Workload affected hold on the 1.6 page)
- 10. F8 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce: The Arista page says under Resolution, for CloudVision Portal, CloudVision Appliance Software and DMF alike, 'This section will be updated once fixed releases are available', and for DMF 'Specific details are still being evaluated' (no aff… | applied: section now says Arista lists no fixed release as of 2026-12-02 and gives no DMF versions, so the script is a mitigation

## Notes from the main agent

- Veeam KB4892 (the Veeam ONE bulletin, last modified 2026-08-25): its text extract drops the per-CVE fixed-build lists. The raw page cached at work/2026-12-02T2049Z-intel/quote-bodies/49416437e68daa38.html.txt carries them (13.1 build 13.1.0.7034 and 13.0.2 Patch 1 build 13.0.2.7159 for all seven CVEs, 12.3 Patch 1 build 12.3.0.7165 for CVE-2026-58074, CVE-2026-64631 and CVE-2026-64632).
- Date labels after iteration 1: Cisco is labelled 2026-11-18 (its First Published date, from the raw page header) on every citation and in sources[], with the 1.6 revision of 2026-12-02 named in prose. The Arista page prints Date: November 19, 2026 and is labelled 2026-11-19 with revision 1.1 of 2026-12-02 named in prose. The CCCS advisory prints Date: August 4, 2026 and Updated: December 2, 2026 and is labelled 2026-08-04. Bishop Fox is labelled 2026-08-26.
- Iteration 1 declined one finding: the Veeam entry keeps priority notable (reason in remediation.iter1.txt) and keeps `auth: post-auth` on CVE-2026-58072 because the flaw alone needs an agent certificate that CVE-2026-58073 supplies, which the takeaway now says.

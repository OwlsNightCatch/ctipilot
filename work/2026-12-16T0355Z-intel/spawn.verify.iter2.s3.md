# Brief verify.iter2.s3: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-16T0355Z-intel/scope.iter2.s3.yaml. Write verification.iter2.s3.claims.yaml, verification.iter2.s3.findings.yaml and verification.iter2.s3.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter2.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-16/bacs-week-50-two-ceo-fraud-attempts-through-microsoft-teams.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-16T0355Z-intel --diff --out work/2026-12-16T0355Z-intel/verify.iter2.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution.md (update, fields actions, body, cves, headline, priority, sourcing_note, summary)
- Run record: runs/2026-12-16/2026-12-16T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-16T0355Z-intel --pre-verify at 2026-12-16T05:19:33Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-146593), so the verifier checks these by hand
  - PASS citation-cve: 21 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 101 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 136 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 13 page(s) mark none; 5 not in the cache
  - summary: 76 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-16T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-16T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-16T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 21. F3 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: the bulletin (https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/) says 'Successful exploitation could result in arbitrary code execution with the privileges of the TeamViewer service or daemon'; the entry… | applied: 'code could run with the privileges' in the body
- 22. F3 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: same dropped hedge in the 2026-12-16 section: the bulletin says 'Successful exploitation could result in arbitrary code execution with the privileges of the TeamViewer service or daemon'; the section says 'code runs with'. Keep 'could'. | applied: same in the 2026-12-16 section
- 23. F4 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: 'unattended' appears on neither cited page (0 mentions in the TeamViewer bulletin raw and extract, 0 in BleepingComputer); the bulletin only lists 'TeamViewer Host' in its fixed-versions table and recommends updating 'all affected installa… | applied: 'unattended' dropped from actions[0]
- 24. F4 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: the Defender takeaway attributes 'unattended Host' to the cited TeamViewer bulletin, which never uses 'unattended' (0 mentions); it says 'updating all affected installations, including those operating exclusively in LAN environments'. Drop… | applied: 'unattended Host' dropped from the takeaway
- 25. F14 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: (low confidence) 'needs only' is not the bulletin's word: it says 'Successful exploitation requires an attacker to know the target device's TeamViewer ID and be able to initiate a connection to the affected client', so the headline drops t… | applied: headline, summary, action and record summary reworded to the bulletin's requirements (knows the ID and can initiate a connection); fixed build qualified 'on desktop'
- 26. F14 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: (low confidence) no cited page says 'all supported platforms'; the bulletin lists a fixed build for each client it names (desktop, mobile, Assist AR, SDK, legacy 15.64 / 14.7 / 13.2) and says 'Update all TeamViewer Clients to the fixed ver… | applied: summary says the bulletin lists a fixed build for every client it names
- 27. F3 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: (low confidence) in the fixed-versions table only the Full Client rows of v14.7 and v13.2 carry 'In-product update only'; the v15.64 Full Client row (Windows 7 & 8, 15.64.12) has an empty Info cell. 'the older versions' reads as covering 1… | applied: names 14.7 and 13.2 for the in-product-only Full Client
- 28. F3 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: (low confidence) the bulletin prints only 'Issue Date Dec 7, 2026' and 'Last Update Dec 15, 2026'; it does not show that the technical details and attack requirements were added in the 2026-12-15 revision rather than an earlier one (the se… | applied: body, summary and record say 'last updated 2026-12-15'
- 29. F8 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: (low confidence) the update removed the per-client fixed builds from cves[].fixed and body (previously 15.84.325 Android Quick Support, 15.84.326 Host Android, 15.64.12 for Windows 7 and 8, 14.7.48883, 13.2.36233 / 13.2.154025 / 13.2.15402… | declined: the fixed-versions table has more than four rows, so it stays on its page (v4.122); cves[].fixed names the desktop build and points to the table

## Notes from the main agent

- Oracle CSPU page (cspudec2026.html) prints no release date; its footer says patches are released on the third Tuesday of each month, which is 2026-12-15, and Tenable's post says Oracle released it on December 15. The page's own metadata reads 2026-12-10 (pre-staging). The 2026-12-15 label stands.
- The three CISA ADP records cited by the Trellix entry are raw JSON files; their `dateUpdated` is 2026-12-15 and the SSVC `Exploitation` option reads none in each.
- The DrayTek 4.4.6.4 release note carries no date and is not cited; the entry says the fixed version rests on the repository and the VulDB relay.
- The Broadcom 39639 page prints Initial Publication Date 18 November 2026; the Java4shell entry's labels now read 2026-11-18. The Cisco static-credential advisory prints First Published 2026 July 29; the FMC entry's label now reads 2026-07-29.
- New entry this iteration: the Swiss wastewater plant entry (single 20 Minuten article of 2026-12-03, read fresh by the fire; routine incident floor, empty techniques[] by design).

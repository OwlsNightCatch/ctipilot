# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-16T0355Z-intel/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter2.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long.md
  - entries/2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves.md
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

- 15. F14 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves: The antecedent of 'Four of them' is the 27 CVEs (31 rows), but the sentence then lists seven CVEs at 9.8 (XML DB 1, OID 4, MFT 1, Forms 1) in four components; the Oracle matrices (https://www.oracle.com/security-alerts/cspudec2026.html) sh… | applied: 'Seven of them, at 9.8, sit in four network-reachable ...' (counted from the cached matrix: XML DB 1, OID 4, MFT 1, Forms 1)
- 16. F5 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves: The sentence carries no citation (its neighbours cite the Oracle matrices). It also leaves out the CVSS 9.0 rows on the same page: CVE-2026-127581 (OPERA 5, 9.0, Privs Required Low) and CVE-2026-127436 (BPM Composer, 9.0, Local, Remote Exp… | applied: sentence cited to the Oracle matrices and widened to rows at 9.0 to 9.9 that are not remotely exploitable without authentication; no count asserted
- 17. F8 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves: The body names 12 of the 31 rows. The other 19 are never characterised even in one clause, though the matrices carry them: CVE-2026-98432 (Linux Kernel, TCP/IP, 9.8) in four Communications products incl. Session Border Controller, EAGLE Ap… | applied: one sentence names the other 19 rows from the cached matrix (4 Linux kernel rows, 9 more Unified Assurance rows, 2 Utilities Framework, BI EE, MCE, ASAP, NADD)
- 18. F3 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves: (low confidence) The Oracle page prints no release date, and its own page metadata reads Updated Date 2026-12-10T19:24:51Z (meta tag and pageData.pageInfo.updatedDate), five days before the 2026-12-15 label. The date itself is probably rig… | declined: the page prints no release date; its footer says patches are released on the third Tuesday of each month (15 December 2026) and Tenable states 'On December 15, Oracle released'; the 2026-12-10 metadata is a pre-staging update

## Notes from the main agent

- Oracle CSPU page (cspudec2026.html) prints no release date; its footer says patches are released on the third Tuesday of each month, which is 2026-12-15, and Tenable's post says Oracle released it on December 15. The page's own metadata reads 2026-12-10 (pre-staging). The 2026-12-15 label stands.
- The three CISA ADP records cited by the Trellix entry are raw JSON files; their `dateUpdated` is 2026-12-15 and the SSVC `Exploitation` option reads none in each.
- The DrayTek 4.4.6.4 release note carries no date and is not cited; the entry says the fixed version rests on the repository and the VulDB relay.
- The Broadcom 39639 page prints Initial Publication Date 18 November 2026; the Java4shell entry's labels now read 2026-11-18. The Cisco static-credential advisory prints First Published 2026 July 29; the FMC entry's label now reads 2026-07-29.
- New entry this iteration: the Swiss wastewater plant entry (single 20 Minuten article of 2026-12-03, read fresh by the fire; routine incident floor, empty techniques[] by design).

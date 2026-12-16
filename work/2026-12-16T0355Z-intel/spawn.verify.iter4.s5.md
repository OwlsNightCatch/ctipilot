# Brief verify.iter4.s5: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-16T0355Z-intel/scope.iter4.s5.yaml. Write verification.iter4.s5.claims.yaml, verification.iter4.s5.findings.yaml and verification.iter4.s5.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter4.s5` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-16T0355Z-intel --diff --out work/2026-12-16T0355Z-intel/verify.iter4.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix.md (update, fields actions, body, evidence, sources, summary, techniques)
  - entries/2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo.md (update, fields affected_products, body, cves, entities, evidence, sources)
- Run record: runs/2026-12-16/2026-12-16T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-16T0355Z-intel --pre-verify at 2026-12-16T05:47:57Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-146593), so the verifier checks these by hand
  - PASS citation-cve: 22 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 105 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 160 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 13 page(s) mark none; 5 not in the cache
  - summary: 76 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-16T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-16T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-16T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 4. F3 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo: The label dates Schneider's advisory and fix 2026-12-15, but the cited CSAF (ICSA-26-349-03) gives "initial_release_date": "2026-12-08T08:00:00.000000Z" (revision 1, "Original Release") and dates only the CISA republication 2026-12-15 (rev… | applied: Brotli: Schneider label now reads advisory of 2026-12-08, republished by CISA on 2026-12-15 (CSAF initial_release_date confirmed).
- 12. F3 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: The iteration-2 fix changed the clause text to 2026-07-29 (cisa-kev: 'CVE-2026-20316 · added 2026-07-29') but left the citation label 2026-09-09 beside it. The label matches neither the clause's own date nor the feed's date (cisa-kev heade… | applied: FMC: CVE-2026-20316 clause labelled 2026-07-29 with a matching source record for the feed (dateAdded 2026-07-29).
- 13. F3 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: Cisco's advisory (https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-onprem-fmc-authbypass-5JPp45V2) says of the same check: 'If the log message in the output includes /var/tmp/license.tmp ... this vulne… | applied: FMC action: a license.tmp hit "may indicate the chain was exploited" (Cisco's hedge).
- 14. F3 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: (low confidence) Cisco's advisory says 'could allow an unauthenticated, remote attacker to bypass authentication and execute script files on an affected device to obtain root access'; the summary's flat 'lets' drops the advisory's verb (ch… | declined: Exploitation of CVE-2026-20079 is confirmed by Talos (three post-compromise clusters) and the KEV listing, and VulnCheck's chain runs as root, so the flat "lets" in the summary, title and first body sentence rests on cited exploitation; th…
- 16. F3 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: (pre-existing) text this fire did not touch. The advisory prints 'First Published: 2026 March 4' and its revision table dates 1.0 2026-MAR-04, 2.0 to 2.2 2026-JUL-31, 2.3 and 2.4 2026-AUG-05, 2.5 and 2.6 2026-SEP-16; no row or printed date… | declined: Pre-existing label convention on text this fire did not touch (advisory First Published 2026-03-04, revision table dates 2.5 as 2026-09-16); left for the audit, which the finding itself names.
- 23. F8 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912: (low confidence) The NCSC Ireland PDF prints 'CVSS Score 1:10' (footnote marker 1, then 10; 'Common Weakness Enumeration 2:CWE-121' follows the same pattern), and the CNA record (VulDB, read with fetch_source.py cve-record, published 2026-… | applied: DrayTek: cvss stays null, and the sourcing_note says the NCSC Ireland CVSS field reads "1:10" in its text layer.

## Notes from the main agent

- The CISA KEV feed now reads catalogue 2026.12.15 (released 2026-12-15): CVE-2026-141110 to -141113 are not in it, CVE-2026-20316 has dateAdded 2026-07-29 and CVE-2026-123890 2026-11-20. The NetScaler entry's KEV clause and source label are re-anchored on the 2026-12-15 release; the FMC entry carries a second source record for the same feed dated 2026-07-29 for its CVE-2026-20316 clause.
- The Schneider CSAF ICSA-26-349-03 gives initial_release_date 2026-12-08 and the CISA republication 2026-12-15; the Brotli entry's label says so. The ONLYOFFICE EUVD page prints "updated Dec 16, 2026" and "Exploited since Dec 15, 2026"; the entry anchors on the 2026-12-16 update.
- The DrayTek NCSC Ireland PDF prints "CVSS Score 1:10" and the CNA record (VulDB) gives 10 CRITICAL; the entry keeps cvss null by design and says the field reads "1:10".
- Declined with rebuttals in remediation.iter3.txt: the flat "lets" in the FMC summary (exploitation confirmed by Talos and CISA), the pre-existing FMC advisory label convention (left for the audit), and the 2026-11-26 Java4shell section (a dated snapshot).
- verify_in_this_iteration: confirm the three sourcing notes (DrayTek, FortiWeb, TYPO3) read as provenance only, and that the new TYPO3 Detection tokens and the Bedag ransom clause hold on their pages.

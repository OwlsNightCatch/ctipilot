# Brief verify.iter2.s7: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-16T0355Z-intel/scope.iter2.s7.yaml. Write verification.iter2.s7.claims.yaml, verification.iter2.s7.findings.yaml and verification.iter2.s7.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter2.s7` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-16T0355Z-intel --diff --out work/2026-12-16T0355Z-intel/verify.iter2.s7.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix.md (update, fields actions, body, evidence, sources, techniques)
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

- 49. F3 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: Sophos (https://www.sophos.com/en-us/blog/additional-details-on-cisco-fmc-attacks-delivering-cyclops-blink) says the attackers 'conducted internal discovery by probing internal Active Directory accounts' and that 'Network telemetry did not… | applied: AD-query check dropped from actions[1]
- 50. F3 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: Sophos says: 'Network telemetry did not indicate if Cyclops Blink or Chisel enabled the post-compromise activity, so it is possible the threat actors used alternative backdoor access channels.' The page does not show movement from the appl… | applied: takeaway and section reworded to what Sophos found; the movement into Active Directory is no longer tied to the appliances
- 51. F13 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: No cited page states this. Sophos lists specific crontab entries and AD probing by the attackers but gives no baseline. Cisco's own documentation (https://docs.manage.security.cisco.com/t_synchronize-users-and-groups_2.html) says 'the Fire… | applied: the AD clause dropped, the cron clause softened to the three mechanisms Sophos describes
- 52. F13 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: The preceding sentence's actors (account creation, beaconing to the download address) are carried over as 'they'. Sophos says: 'Evidence indicated that other threat actors obtained access to the compromised FMC devices. However, a direct l… | applied: 'other threat actors, whom it could not tie directly to the Cyclops Blink activity'; 'same estate' dropped
- 53. F3 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: The cited Cisco advisory (cisco-sa-fmc-static-cred-BET3Cjh) carries the 'used with other Cisco Secure FMC Software vulnerabilities to elevate privileges' clause but says nothing about CISA's KEV listing (it says 'In July 2026, the Cisco PS… | applied: KEV listing cited to the catalogue feed
- 54. F3 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: The page prints 'First Published: 2026 July 29 16:00 GMT' (Last Updated 2026 September 16); 2026-08-03 is only the date of revision 1.2 in its revision table. A page revised in place keeps its publication date as the label (2026-07-29). Th… | applied: Cisco static-cred label and sources[] date set to 2026-07-29 (First Published)
- 55. F5 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: The fact is true (cisa-kev: CVE-2026-20079 added 2026-09-09) but the sentence carries no inline citation, and the 2026-09-10 section it points to has none either. Cite the KEV catalogue (https://www.cisa.gov/sites/default/files/feeds/known… | applied: KEV addition cited inline
- 63. F13 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912: No cited page says yikesoftware discovered the flaw, and the repository page carries no CVE id. The repo page (cached body and rendered page) has no credit, author or disclosure statement (grep for discover, credit, reported, disclos finds… | applied: 'discoverer' label replaced by 'the repository NCSC Ireland's references list' in the summary, body and publisher
- 64. F13 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912: Same unsupported 'discoverer' label as the first body clause: the repository page states no author or reporter (see the finding on claim 56773fac3b); the facts that follow are on the page, the label is not. | applied: same in the body
- 65. F13 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912: The summary repeats the unsupported label: no cited page names yikesoftware as discoverer (see the finding on claim 56773fac3b). Write 'The PoC repository'. | applied: same in the summary
- 66. F13 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912: The sourcing note repeats the unsupported label: no cited page names yikesoftware as discoverer (see the finding on claim 56773fac3b). The rest of the note (NCSC Ireland relays the VulDB record, the repo marks no date) holds: the CVE recor… | applied: sourcing note says the repository names no reporter and carries no CVE id
- 68. F8 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912: The fix claim (title, headline, cves[].fixed) rests on the repository and a VulDB relay only, and the entry never read DrayTek's own artifact although NCSC Ireland links the firmware directory. DrayTek's 4.4.6.4 release note for Vigor2962… | applied: sourcing note states the fixed version comes from the repository and the VulDB relay and that DrayTek's own page was not read; the vendor release note carries no date, so it is not cited
- 69. F11 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912: The Exposure line says all five models are exposed 'running DrayOS 4.4.6.3 or lower', but the repository it relies on bounds Vigor2962 and Vigor2962P at 3.9.3 and Vigor3912 and Vigor3912S at 4.3.5.1, as the entry's own cves[].affected stat… | applied: Exposure line gives the per-model ranges

## Notes from the main agent

- Oracle CSPU page (cspudec2026.html) prints no release date; its footer says patches are released on the third Tuesday of each month, which is 2026-12-15, and Tenable's post says Oracle released it on December 15. The page's own metadata reads 2026-12-10 (pre-staging). The 2026-12-15 label stands.
- The three CISA ADP records cited by the Trellix entry are raw JSON files; their `dateUpdated` is 2026-12-15 and the SSVC `Exploitation` option reads none in each.
- The DrayTek 4.4.6.4 release note carries no date and is not cited; the entry says the fixed version rests on the repository and the VulDB relay.
- The Broadcom 39639 page prints Initial Publication Date 18 November 2026; the Java4shell entry's labels now read 2026-11-18. The Cisco static-credential advisory prints First Published 2026 July 29; the FMC entry's label now reads 2026-07-29.
- New entry this iteration: the Swiss wastewater plant entry (single 20 Minuten article of 2026-12-03, read fresh by the fire; routine incident floor, empty techniques[] by design).

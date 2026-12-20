# Brief verify.iter2.s5: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T1406Z-audit
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T1406Z-audit/scope.iter2.s5.yaml. Write verification.iter2.s5.claims.yaml, verification.iter2.s5.findings.yaml and verification.iter2.s5.notes.yaml under work/2026-12-20T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-20T1406Z-audit iter2.s5` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-20T1406Z-audit --diff --out work/2026-12-20T1406Z-audit/verify.iter2.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-07-09/unk-masstraction-roundcube-edge-exploitation.md (correction, fields actions, body, headline, regions, summary)
  - entries/2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass.md (correction, fields body, headline, title)
  - entries/2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable.md (correction, fields actions, body, classification, cves, evidence, sources)
  - entries/2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce.md (correction, fields body, sourcing_note)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields affected_products, body, evidence, sources)
  - entries/2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap.md (update, fields body)
- Run record: runs/2026-12-20/2026-12-20T1406Z-audit.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Audit report: docs/audits/2026-12-20-quality-audit.md belongs to shard s1. Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-20T1406Z-audit --pre-verify at 2026-12-20T17:11:12Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 27 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 251 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 132 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 13 page(s) mark none; 6 not in the cache
  - summary: 78 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-20T1406Z-audit <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-20T1406Z-audit/verification.iter1*.findings.yaml and work/2026-12-20T1406Z-audit/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 4. F3 2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce: The Wordfence post (read fresh and cached) prints 'CVSS Rating 8.1 (High)' with no CVSS version label anywhere, and gives 'a CVSS v4.0 score of 9.2 (Critical)' for the advisory. The '3.1' is on no cited page. Drop '3.1' ('Wordfence rates t… | applied: 'CVSS 3.1' dropped; Wordfence's 8.1 (High) only
- 5. F3 2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce: Same page, same gap: https://www.wordfence.com/blog/2026/09/psa-critical-unauthenticated-path-traversal-vulnerability-patched-in-wordpress-core/ prints only 'CVSS Rating 8.1 (High)'; no version label. Remove '3.1' in the section as in the… | applied: 'CVSS 3.1' dropped; Wordfence's 8.1 (High) only
- 6. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Etherscan's update says 'As of 14 December, we have found no further sign of ongoing activity, and the affected servers have been secured.' That is a status as of 14 December, not a finding that no activity occurred 'since' it. Write 'as o… | applied: 'as of 14 December'
- 7. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) ASEC's condition is 'contains a colon (:) in a location other than immediately after a drive letter'. 'holds a colon after the drive letter' reads as the ordinary drive colon, which every absolute path has, and inverts the… | applied: colon condition reworded to ASEC's 'other than immediately after a drive letter'
- 8. F9 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: ASEC (https://asec.ahnlab.com/en/97175/): 'less than or equal to 4.6.2 or is not specified'. Bitdefender (citing Searchlight): 'older than 4.6.2, or not declared'. Huntress: 'target .NET Framework 4.6.2 or later'. Under ASEC's boundary a s… | applied: takeaway adds ASEC's 4.6.2-or-unspecified boundary
- 9. F8 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The entry's new section cites ASEC, which says 'Malware persists even after restarting the web service: ... the same request is executed again using the malicious DLL remaining in the compilation cache' and 'you must delete the malicious c… | applied: Detection and section add ASEC's compilation-cache persistence and deletion
- 54. F4 2026-07-09/unk-masstraction-roundcube-edge-exploitation: Proofpoint says 'The webshell is timestomped by copying the last modified time of a legitimate plugin to blend into the environment'; 'sibling' appears nowhere on the page, and the entry's own 2026-12-20 section (corrected in this fire) sa… | applied: 'sibling' -> 'legitimate plugin' in actions and Triage
- 55. F4 2026-07-09/unk-masstraction-roundcube-edge-exploitation: Same word as actions[1]: Proofpoint's page says the time was copied from 'a legitimate plugin', not a sibling plugin, and the Correction section written in this fire says 'a legitimate plugin's modification time'. The Triage line was rewri… | applied: 'sibling' -> 'legitimate plugin' in actions and Triage
- 59. F3 2026-07-09/unk-masstraction-roundcube-edge-exploitation: (low confidence) Proofpoint's Attribution section lists four bases: access to the covert network, 'the low volume targeting of Canadian and US universities, VShell usage, and the presence of Chinese language artifacts within the phishing e… | applied: attribution bases add the low-volume targeting
- 60. F9 2026-07-09/unk-masstraction-roundcube-edge-exploitation: The 2026-12-20 correction removes the unsourced premise that Roundcube is widely deployed in European academic and public-sector mail, but the summary still extends the action to 'EU research/education mail' and regions still lists europe,… | applied: EU clause dropped from the summary; regions [us]
- 62. F11 2026-07-09/unk-masstraction-roundcube-edge-exploitation: Both narrate the edit instead of stating a current fact (check 10d). Drop the sentence from the reader-facing section and state what the record changes in neutral terms. | applied: section and record state the current fact without edit narration
- 66. F11 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable: The reader-facing correction record summary narrates the edit and names an Admiralty rating ('credibility moves to 2') and the removals, none of which the 2026-12-20T15:25:21Z section states (the section states only the Fortinet affected a… | applied: record summary cut to FG-IR-24-535's affected and fixed versions
- 67. F11 2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable: The correction removed the attacker-chosen account name and the Windows `.ENCRT` extension as indicators, but the attacker-chosen Linux extension `.GNRA` stays in actions[1] and in the 'good news' paragraph ('which append `.GNRA`'). The sa… | applied: '.GNRA' removed from actions[1] and body (ELF variant named instead)
- 74. F9 2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass: Calif says 'it was only the second. screensharingd actually had two critical flaws, not one' (fG!'s bug fixed in 26.6 plus CVE-2026-65400), but Huntress says 'The PoC, tracked as CVE-2026-65400' is fG!'s proof of concept, i.e. one defect.… | applied: title drops the two-flaw count (Calif's count stays attributed in the summary)
- 78. F11 2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass: 26.6.1 is the Tahoe build only; Apple's Sequoia and Sonoma fixes are 15.7.9 and 14.8.9 (EUVD: 'macOS Sequoia 15.7.9, macOS Sonoma 14.8.9, macOS Tahoe 26.6.1'). The headline, rewritten this fire, names one build without the platform, so a S… | applied: headline names 26.6.1, 15.7.9 and 14.8.9

## Notes from the main agent

- The Zimbra entry (2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited) was restored to its committed state after iteration 1 (findings 56, 64); it carries no record of this run and is out of scope.
- Trend Micro Japan's notice (https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html) dates its title revision in its own table as 2026年12月17日 15:50; the NemesIIS section's "revised its notice on 2026-12-17" rests on that row.
- The LiteLLM and Starlette GitHub advisories print "8.7" and "6.5" as the CVSS overall score on the raw page; the cached trafilatura extract drops that line, so read the raw body (`fetch_source.py --run <run-id> --grep 'CVSS|overall' cached <URL>` shows both copies) before ruling on the restored scores.
- Declined in iteration 1 and not to be re-raised without a new passage: ServiceNow priority high (23), F5 APM rating (71), Abacus T1486 (81), Barracuda priority critical (94).

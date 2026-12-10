# Brief verify.iter3.s4: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter3.s4.yaml. Write verification.iter3.s4.claims.yaml, verification.iter3.s4.findings.yaml and verification.iter3.s4.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter3.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md
  - entries/2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter3.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md (update, fields body, sources, techniques)
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (update, fields affected_products, entities, sources, body)
  - entries/2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, techniques, title)
- Run record: runs/2026-12-10/2026-12-10T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-10T0355Z-intel --pre-verify at 2026-12-10T05:37:35Z):
  - PASS quote-literal: 22 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 17 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 145 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 123 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 21 page(s) mark none; 7 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-10T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-10T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-10T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 18. F3 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer: summary follows a sentence naming FortiManager and FortiAnalyzer and offers the restriction as an alternative to updating without limiting it to FortiManager. FG-IR-26-290 says 'Workaround: - For FortiManager, you may add local-in policies… | applied: FortiManager summary: restriction scoped to FortiManager.
- 19. F3 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer: immediate_action.title has the same unscoped workaround as the summary: FG-IR-26-290 gives the local-in policy, trusted-hosts and interface-disable workarounds 'For FortiManager' only. The action text below it is scoped correctly; make the… | applied: FortiManager immediate_action title: "restrict FortiManager administrative access".
- 22. F11 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer: (low confidence) 'bundle' is pipeline jargon neither Fortinet page uses. The two advisories share a publication date but different fixed builds (FG-IR-26-295 fixed in 8.0.2 and 7.6.8, FG-IR-26-290 affects 8.0.1 through 8.0.2 and 7.6.8), so… | applied: FortiManager: "Fortinet published a second advisory the same day" in the summary and body.
- 25. F9 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet: The Hacker News, which the same entry cites as corroborating, says 'the group shares overlaps with Cyber Aveng3rs (aka Bauxite), a pro-Iranian hacktivist persona', while Dragos's post says 'Dragos has not corroborated any connection and tr… | applied: Dragos: The Hacker News's reported overlap with Cyber Aveng3rs stated next to Dragos's non-corroboration.
- 26. F8 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet: The cited Hacker News article (quoting Dragos's Jay Deen) names what TURNTAG changed: 'Alarm and fault timers were extended, bypass and shutdown-status bits were forced, limits were moved out of range, equipment was switched on, and alarm… | applied: Dragos Detection: the tag classes TURNTAG changed (Jay Deen via The Hacker News).
- 27. F9 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write: Synology's revision table (https://www.synology.com/en-global/support/security/Synology_SA_26_21) shows '5 | 2026-12-09 | Update fix status for DSM 6.2', and the new section says revision 5 'now lists 6.2.4-25556-9 as the fixed release'. S… | applied: Synology 2026-11-29 section: "every affected branch except DSM 6.2 now has a fixed release" (revision table re-read in iteration 1).
- 28. F3 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write: (low confidence) The only exploitation source is Tom's Hardware relaying one Reddit user's post, and the page says 'Large-scale exploitation has so far been limited to older CVEs, but one Reddit user recently got bit by one of the latest b… | applied: Synology: actively-exploited tag dropped (single unconfirmed owner report), record fields amended; the status stays exploited with the body hedge.

## Notes from the main agent

- Iteration 2 fixes (29 findings, 28 applied, #16 declined): NemesIIS Huntress count now split by snapshot (2,261 hosts at 2026-12-10 02:30 UTC; breakdown at 2026-12-09 21:00 UTC), legacy-path hedge, Neuchatel date, IIS2Bleed sentence shortened (CVE-2026-145705 is in cves[]); body at 549/550 words.
- PAN-OS (CVE-2026-0342): status stays exploited on purpose (cve_status has no attempt-level value; the advisory's exploit maturity is Attacked and it reports exploit attempts); summary and Detection now say "repeated crafted SAML responses" and a reboot into maintenance mode after repeated attempts.
- Cisco sourcing_note, FortiManager summary and immediate_action title, TeamViewer Exposure and cves[].affected and sourcing_note, Dragos Detection (tag classes via The Hacker News) and overlap clause, Nestle summary and technique T1657, Synology tag dropped and 2026-11-29 sentence, Shibboleth actions[1] removed, Apereo section lead and record summary, Publica record summary, HashiCorp action, F5 CERT-FR clause, Linux "since 2026-12-09" and EUVD update date.
- Run record: Published paragraph names six critical records (five new plus Apereo rewritten) and Nestle as the only routine-floor incident; the KEV facts line was refilled from a forced re-run of kev_window_diff.
- verify_in_this_iteration: the Dragos Detection line, the TeamViewer Exposure and sourcing_note, the NemesIIS second paragraph, and the run-record Published paragraph carry the largest text changes.

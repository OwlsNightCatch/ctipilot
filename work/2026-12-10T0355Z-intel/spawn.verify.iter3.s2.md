# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md
  - entries/2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now.md (update, fields actions, body, entities, evidence, headline, immediate_action, priority, sectors, sources, sourcing_note, summary, tags, techniques, title)
  - entries/2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily.md (update, fields actions, body, headline, sourcing_note, summary)
  - entries/2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693.md (update internal, fields cves)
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

- 11. F3 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now: Update section lead drops the hedge that iteration 1 restored in title, headline, actions[0] and immediate_action. CrowdStrike (https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/) says 'Wh… | applied: Apereo section lead: CrowdStrike "links three compromises ... to the September flaw as the likely entry point".
- 12. F3 2026-09-11/apereo-cas-embargoed-rce-7-3-8-3-patch-now: The update record summary states the compromises happened 'through' the September flaw. CrowdStrike did not observe the first exploit and calls the SpEL injection 'likely' and 'closely match'. Reword the record (and keep it in step with th… | applied: Apereo record summary amended the same way.
- 14. F3 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw: The advisory (https://security.paloaltonetworks.com/CVE-2026-0342) says a crafted SAML response causes a denial of service and 'Repeated attempts to trigger this issue cause the firewall to reboot and enter maintenance mode.' The summary d… | applied: PAN-OS summary: "repeated crafted SAML responses".
- 15. F3 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw: (low confidence) The advisory says 'Repeated attempts to trigger this issue cause the firewall to reboot and enter maintenance mode', i.e. repeated attempts cause a reboot into maintenance mode, not repeated reboots. A hunt keyed on repeat… | applied: PAN-OS Detection: a reboot into maintenance mode after repeated attempts.
- 16. F3 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw: (low confidence) The advisory's only exploitation statement is 'Palo Alto Networks has become aware of exploit attempts on unpatched PAN-OS devices without mitigations applied' (CVSS exploit maturity E:A, Attacked). The title, headline and… | declined: cve_status in site/taxonomy.yaml has no attempt-level value; the advisory's exploit maturity is Attacked and the vendor reports exploit attempts on unpatched devices, which the vocabulary files under exploited. Title, headline and body kee…
- 20. F3 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: (low confidence) the bulletin TV-2026-1017 lists fixed builds per client and platform and says only 'Devices running an affected version'; it states no affected range or first affected build, and BleepingComputer names the affected product… | applied: TeamViewer: no affected range stated by the bulletin; Exposure and cves[].affected reworded.
- 21. F3 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: (low confidence) the only page that speaks to proof of concept is BleepingComputer: 'The company said there are no proof-of-concept exploits targeting this flaw'. That is TeamViewer's statement, relayed, while the note reads as the pipelin… | applied: TeamViewer sourcing_note attributes the no-public-proof-of-concept statement to TeamViewer via BleepingComputer.

## Notes from the main agent

- Iteration 2 fixes (29 findings, 28 applied, #16 declined): NemesIIS Huntress count now split by snapshot (2,261 hosts at 2026-12-10 02:30 UTC; breakdown at 2026-12-09 21:00 UTC), legacy-path hedge, Neuchatel date, IIS2Bleed sentence shortened (CVE-2026-145705 is in cves[]); body at 549/550 words.
- PAN-OS (CVE-2026-0342): status stays exploited on purpose (cve_status has no attempt-level value; the advisory's exploit maturity is Attacked and it reports exploit attempts); summary and Detection now say "repeated crafted SAML responses" and a reboot into maintenance mode after repeated attempts.
- Cisco sourcing_note, FortiManager summary and immediate_action title, TeamViewer Exposure and cves[].affected and sourcing_note, Dragos Detection (tag classes via The Hacker News) and overlap clause, Nestle summary and technique T1657, Synology tag dropped and 2026-11-29 sentence, Shibboleth actions[1] removed, Apereo section lead and record summary, Publica record summary, HashiCorp action, F5 CERT-FR clause, Linux "since 2026-12-09" and EUVD update date.
- Run record: Published paragraph names six critical records (five new plus Apereo rewritten) and Nestle as the only routine-floor incident; the KEV facts line was refilled from a forced re-run of kev_window_diff.
- verify_in_this_iteration: the Dragos Detection line, the TeamViewer Exposure and sourcing_note, the NemesIIS second paragraph, and the run-record Published paragraph carry the largest text changes.

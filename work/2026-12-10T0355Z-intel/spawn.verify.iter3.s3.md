# Brief verify.iter3.s3: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter3.s3.yaml. Write verification.iter3.s3.claims.yaml, verification.iter3.s3.findings.yaml and verification.iter3.s3.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter3.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated.md
  - entries/2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution.md
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md
  - entries/2026-12-10/nestle-investigates-an-incident-claimed-by-emperador.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter3.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow.md (update, fields sources, body)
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

- 5. F3 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow: The answer says "Die Analysen zeigten jedoch, dass die Daten lediglich pseudonymisiert und nicht vollständig anonymisiert wurden" (not fully anonymised), and the section itself writes "only pseudonymised and not fully anonymised". The reco… | applied: Publica record summary: "not fully anonymised", names the supplier's anonymisation process.
- 13. F14 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: HCSEC-2026-64 (https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844) says only 'Use official distribution channels when obtaining Terraform providers, including the Terraform Registry'. The act… | applied: HashiCorp action: "obtain Terraform providers through official channels such as the Terraform Registry" (bulletin line re-read).
- 17. F4 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated: sourcing_note says the Cisco advisory prints no CVE id. The raw advisory page (work/2026-12-10T0355Z-intel/quote-bodies/0fd77dbf1b86c06a.html.txt, lines 5123 and 5156) carries a CVEList block reading 'CVE-2026-131530' beside 'CWE-95' and C… | applied: Cisco sourcing_note: the advisory's own CVE list names CVE-2026-131530 (raw page lines 5123 and 5156 re-read).
- 23. F3 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador: BleepingComputer (https://www.bleepingcomputer.com/news/security/nestl-investigates-cyberattack-claimed-by-two-hacking-groups/) says only 'Nestlé has not confirmed whether any data was stolen or disclosed how the incident occurred', and th… | applied: Nestle summary: "how the incident occurred".
- 24. F4 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador: (low confidence) Same point as iteration 1, read cold. T1087.004 is Cloud Account Discovery, an adversary enumerating cloud accounts. BleepingComputer and finanzen.ch describe no account enumeration: only claims of stolen Entra ID director… | applied: Nestle techniques: T1657 Financial Theft (extortion demand stated) replaces T1087.004 (account discovery not described).
- 29. F3 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution: (low confidence) CERT-FR says only 'F5 indique que les vulnérabilités CVE-2026-145717 et CVE-2026-144435 sont activement exploitées' and lists three F5 bulletins (K000163962, K000163963, K000164431); CISA names CVE-2026-144435 as 'F5 AI Gu… | applied: F5: "in the same CERT-FR advisory".

## Notes from the main agent

- Iteration 2 fixes (29 findings, 28 applied, #16 declined): NemesIIS Huntress count now split by snapshot (2,261 hosts at 2026-12-10 02:30 UTC; breakdown at 2026-12-09 21:00 UTC), legacy-path hedge, Neuchatel date, IIS2Bleed sentence shortened (CVE-2026-145705 is in cves[]); body at 549/550 words.
- PAN-OS (CVE-2026-0342): status stays exploited on purpose (cve_status has no attempt-level value; the advisory's exploit maturity is Attacked and it reports exploit attempts); summary and Detection now say "repeated crafted SAML responses" and a reboot into maintenance mode after repeated attempts.
- Cisco sourcing_note, FortiManager summary and immediate_action title, TeamViewer Exposure and cves[].affected and sourcing_note, Dragos Detection (tag classes via The Hacker News) and overlap clause, Nestle summary and technique T1657, Synology tag dropped and 2026-11-29 sentence, Shibboleth actions[1] removed, Apereo section lead and record summary, Publica record summary, HashiCorp action, F5 CERT-FR clause, Linux "since 2026-12-09" and EUVD update date.
- Run record: Published paragraph names six critical records (five new plus Apereo rewritten) and Nestle as the only routine-floor incident; the KEV facts line was refilled from a forced re-run of kev_window_diff.
- verify_in_this_iteration: the Dragos Detection line, the TeamViewer Exposure and sourcing_note, the NemesIIS second paragraph, and the run-record Published paragraph carry the largest text changes.

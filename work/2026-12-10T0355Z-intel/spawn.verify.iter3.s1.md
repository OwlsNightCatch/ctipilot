# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md
  - entries/2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-25/greynoise-gt13-check-point-management-servers.md (improvement, fields body)
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md (update, fields affected_products, sources, body)
  - entries/2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the.md (update, fields body, evidence, sourcing_note, summary)
- Run record: runs/2026-12-10/2026-12-10T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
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

- 1. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Splices two Huntress figures. Update #3 gives only "As of December 10 at 2:30 UTC, we've seen 2261 hosts impacted by exploitation activity"; the breakdown ("most of the compromised servers have only been probed so far", "A minority of serv… | applied: NemesIIS: the 2,261 count is stated for 2026-12-10 02:30 UTC and the breakdown for the 2026-12-09 21:00 UTC snapshot (Huntress Update #2 re-read).
- 2. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Both cited pages hedge: Huntress "Reports also say the exploit needs legacy path handling, which is on for a default web.config and for applications that target a framework older than 4.6.2"; watchTowr "Legacy path handling is currently be… | applied: NemesIIS: "Huntress and watchTowr report that exploitation is believed to need legacy path handling".
- 3. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) The release is dated "Publié le 09 décembre 2026" and says "a décidé de désactiver temporairement ... l'accès à l'ensemble des services concernés a été suspendu"; it gives no date for the shutdown itself, only for the rele… | applied: Neuchatel: "said on 2026-12-09 that it had disabled".
- 4. F3 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after: (low confidence) The exploited flag is current state of a record revised in place: page header "Published Jun 19, 2026, 2:43:33 PM, updated Dec 9, 2026, 9:32:29 PM ... Exploited since Dec 9, 2026". The clause carries the 2026-06-19 publica… | applied: Linux: EUVD record "updated 2026-12-09" lists exploitation since that day.
- 6. F18 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the: (low confidence) actions[1] restates the body's **Detection:** line almost word for word (web-server logs, not the SP's own, ECP endpoint, SAMLResponse/Signature/SigAlg, "search the full retention period"), which F18(b) names; keep it only… | applied: Shibboleth actions[1] removed (it restated the Detection line); record fields amended to body, evidence, sourcing_note, summary.
- 7. F4 runs/2026-12-10/2026-12-10T0355Z-intel: entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md carries `priority: critical` (iteration 1 raised it, and the run record's own generated facts line lists five new vulnerability/critical entries). The Publis… | applied: Run record Published paragraph rewritten: five new critical entries including PAN-OS, Apereo as the sixth critical record, Nestle the only routine-floor incident.
- 8. F11 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after: Advisory: "the same day" sits next to 2026-06-19 and reads as that date, while the EUVD flag says "Exploited since Dec 9, 2026" (the catalogue day). Write "since 2026-12-09". | applied: Linux summary: "since 2026-12-09".
- 9. F11 runs/2026-12-10/2026-12-10T0355Z-intel: Advisory: the generated facts line keeps the Phase 0 count, while `python3 tools/kev_window_diff.py --since 2026-12-07` now reports 7 additions with 2 not covered (CVE-2026-144435 mention-only, CVE-2026-23871 not covered) and the notes bel… | applied: kev-window.txt refreshed with --force and the facts line refilled, so the count is the current state.
- 10. F11 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after: (low confidence) Advisory, state not entry: `coverage_lookup.py check` still prints the registry summary for CVE-2026-52910 as "use-after-free race", the term iteration 1 removed from the entry because no cited page says it (CISA: "Race Co… | applied: cves_seen title for CVE-2026-52910 replaced with "race condition".

## Notes from the main agent

- Iteration 2 fixes (29 findings, 28 applied, #16 declined): NemesIIS Huntress count now split by snapshot (2,261 hosts at 2026-12-10 02:30 UTC; breakdown at 2026-12-09 21:00 UTC), legacy-path hedge, Neuchatel date, IIS2Bleed sentence shortened (CVE-2026-145705 is in cves[]); body at 549/550 words.
- PAN-OS (CVE-2026-0342): status stays exploited on purpose (cve_status has no attempt-level value; the advisory's exploit maturity is Attacked and it reports exploit attempts); summary and Detection now say "repeated crafted SAML responses" and a reboot into maintenance mode after repeated attempts.
- Cisco sourcing_note, FortiManager summary and immediate_action title, TeamViewer Exposure and cves[].affected and sourcing_note, Dragos Detection (tag classes via The Hacker News) and overlap clause, Nestle summary and technique T1657, Synology tag dropped and 2026-11-29 sentence, Shibboleth actions[1] removed, Apereo section lead and record summary, Publica record summary, HashiCorp action, F5 CERT-FR clause, Linux "since 2026-12-09" and EUVD update date.
- Run record: Published paragraph names six critical records (five new plus Apereo rewritten) and Nestle as the only routine-floor incident; the KEV facts line was refilled from a forced re-run of kev_window_diff.
- verify_in_this_iteration: the Dragos Detection line, the TeamViewer Exposure and sourcing_note, the NemesIIS second paragraph, and the run-record Published paragraph carry the largest text changes.

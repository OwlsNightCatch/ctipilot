# Brief verify.iter4.s4: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter4.s4.yaml. Write verification.iter4.s4.claims.yaml, verification.iter4.s4.findings.yaml and verification.iter4.s4.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter4.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated.md
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter4.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md (update, fields body, sources, techniques)
  - entries/2026-11-25/greynoise-gt13-check-point-management-servers.md (improvement, fields body)
  - entries/2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the.md (update, fields body, evidence, sourcing_note, summary)
- Run record: runs/2026-12-10/2026-12-10T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-10T0355Z-intel --pre-verify at 2026-12-10T05:47:45Z):
  - PASS quote-literal: 22 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 17 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 146 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 123 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 21 page(s) mark none; 7 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-10T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-10T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-10T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 10. F3 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer: FG-IR-26-290 (https://fortiguard.fortinet.com/psirt/FG-IR-26-290) says the flaw 'may allow an unauthenticated attacker to execute unauthorized code or commands via crafted HTTP or HTTPS requests' and says only that exploitation in the wild… | applied: FortiManager summary: "may allow an unauthenticated attacker to run code or commands".
- 11. F3 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer: Same dropped hedge as the summary: FG-IR-26-290 says 'may allow an unauthenticated attacker to execute unauthorized code or commands'. The headline states 'unauthenticated code execution' as established; a headline wording such as 'exploit… | applied: FortiManager headline: "exploited, may allow unauthenticated code execution" (104 chars).
- 12. F3 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer: immediate_action.action states the impact flatly; FG-IR-26-290 says 'may allow an unauthenticated attacker to execute unauthorized code or commands via crafted HTTP or HTTPS requests'. Restore 'may allow' (or 'Fortinet says may let an atta… | applied: FortiManager immediate_action: "Fortinet says crafted HTTP or HTTPS requests ... may let an attacker run code without authentication".
- 13. F3 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse: SpyCloud (https://spycloud.com/blog/artex-analysis-ai-driven-intrusion-and-targeting/) says 'each of these points of attribution could also fit other actors: the same activity runs from roughly 04:00 to 13:00 in Moscow, the logs cover only… | applied: ARTEX section: SpyCloud's own wording, activity runs from roughly 04:00 to 13:00 in Moscow, logs cover two days, an agent can run unattended.
- 14. F11 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer: Garbled grammar in reader-facing body text ('a flaw a path traversal'); FG-IR-26-295's title is 'Improper limitation of a pathname to a restricted directory in clusterd'. Write 'for a path traversal [CWE-22] flaw in the clusterd component'. | applied: FortiManager body: "for a path traversal [CWE-22] flaw in the clusterd component".

## Notes from the main agent

- Iteration 3 fixes (14 findings, 13 applied, #6 Infomaniak priority declined): NemesIIS Detection wording now Huntress's ("do not reliably show ... does not by itself show a server is patched"), GreyNoise dropped from the sourcing_note, Neuchatel clause dates its patch 2026-12-09, a day after Microsoft's release; the CVSS parenthetical and the reverse-shell clause were cut to hold the 550-word bound.
- FortiManager: summary, headline and immediate_action restored to the vendor's "may allow" modality; clusterd grammar fixed. F5: NCSC-NL's CVSS 3.1 9.8 and the EUVD copy of F5's CNA record's CVSS 4.0 9.3 are stated separately. Nestle summary dates the statement as reported on 2026-12-08. HashiCorp Exposure narrowed to the credentials, releases and distribution processes still under assessment (signing-key check is complete). ARTEX uses SpyCloud's own Moscow 04:00 to 13:00 wording. CODESYS entities[] now links the six product keys the update registered (record amended with entities). Run record KEV paragraph explains the facts-line count.
- Infomaniak stays routine: T1530 is mapped, so the routine-incident prose floor does not bind, and this update's new facts are the reader-facing delta.
- verify_in_this_iteration: the NemesIIS second and fourth paragraphs, the F5 first paragraph and the FortiManager summary, headline and immediate_action carry the largest text changes.

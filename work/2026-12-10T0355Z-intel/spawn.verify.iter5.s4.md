# Brief verify.iter5.s4: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter5.s4.yaml. Write verification.iter5.s4.claims.yaml, verification.iter5.s4.findings.yaml and verification.iter5.s4.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter5.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution.md
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md
  - entries/2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter5.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the.md (update, fields body, evidence, sourcing_note, summary)
  - entries/2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693.md (update internal, fields cves)
- Run record: runs/2026-12-10/2026-12-10T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-10T0355Z-intel --pre-verify at 2026-12-10T05:56:54Z):
  - PASS quote-literal: 22 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 17 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 146 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 123 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 21 page(s) mark none; 7 not in the cache
  - summary: 68 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-10T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-10T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-10T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 10. F3 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer: FG-IR-26-295 (https://fortiguard.fortinet.com/psirt/FG-IR-26-295) says the clusterd path traversal "may allow an unauthenticated attacker to execute arbitrary code or commands via specially crafted packets". The summary states the second f… | applied: FortiManager summary: "a clusterd path traversal, CVE-2026-149137, that may allow unauthenticated code execution and is not reported exploited".
- 11. F3 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer: (low confidence) FG-IR-26-290 (https://fortiguard.fortinet.com/psirt/FG-IR-26-290) says only "This vulnerability was found being exploited in the wild on FortiManager with the following indicators of compromise"; the passive sentence does… | applied: FortiManager summary and immediate_action: "Fortinet reports it exploited in the wild", matching the advisory's passive sentence.

## Notes from the main agent

- Iteration 4 fixes (15 findings, 13 applied, #9 Synology immutable-record residual declined): the dropped-hedge class (F3 modality) was swept on Cisco (title, headline, summary, immediate_action, body paragraph 1: "could let ... run commands as root"), FortiManager (clusterd clause "may allow", "Fortinet reports ... exploited"), Publica (section and record summary: "Publica currently assumes"), ARTEX record summary ("confirms with high confidence ... among the victims").
- TeamViewer: priority kept notable (doubt resolves to notable), the takeaway's "this week" replaced by the bulletin's "urges immediately", the KEV statement carries the 2026-12-09 catalogue date. Apereo sourcing_note: CERT-FR "also published" the advisory. NemesIIS Exposure attributes the product list to reports Huntress relays. Synology actions[1] removed (restated Detection). Run record gained a Source health line.
- verify_in_this_iteration: Cisco title, headline, summary, immediate_action and body paragraph 1; the FortiManager summary and immediate_action; the Publica section and record summary; the ARTEX record summary.

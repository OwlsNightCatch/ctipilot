# Brief verify.iter5.s1: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter5.s1.yaml. Write verification.iter5.s1.claims.yaml, verification.iter5.s1.findings.yaml and verification.iter5.s1.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter5.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter5.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow.md (update, fields sources, body)
  - entries/2026-11-25/greynoise-gt13-check-point-management-servers.md (improvement, fields body)
  - entries/2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily.md (update, fields actions, body, headline, sourcing_note, summary)
- Run record: runs/2026-12-10/2026-12-10T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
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

- 1. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) Huntress writes 'Reports name Exchange (Outlook on the web), RD Web Access, WSUS and Citrix portals among the exposed products': unnamed outside reports, not products Huntress collected. 'reports Huntress collected add' re… | applied: NemesIIS Exposure: "Huntress relays reports naming Outlook on the web, RD Web Access and WSUS" (Huntress's own "Reports name ..." wording).
- 6. F3 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow: the Federal Council's answer (ws.parlament.ch Business 20268086) says 'Nach aktuellem Kenntnisstand geht Publica davon aus, dass Personendaten aus der Testumgebung ihrer Softwarelieferantin abgeflossen sind. Der Umfang ist noch in Abklärun… | applied: Publica section: "Publica currently assumes that personal data left the test environment of its software supplier" (the Federal Council's "geht Publica davon aus").
- 7. F3 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow: the 2026-12-10 record summary carries the same dropped hedge: the answer says 'geht Publica davon aus, dass Personendaten ... abgeflossen sind' (Publica assumes), not that Publica knows data left. Align the record summary with the correcte… | applied: Publica record summary aligned with the corrected section (amend --summary-file).

## Notes from the main agent

- Iteration 4 fixes (15 findings, 13 applied, #9 Synology immutable-record residual declined): the dropped-hedge class (F3 modality) was swept on Cisco (title, headline, summary, immediate_action, body paragraph 1: "could let ... run commands as root"), FortiManager (clusterd clause "may allow", "Fortinet reports ... exploited"), Publica (section and record summary: "Publica currently assumes"), ARTEX record summary ("confirms with high confidence ... among the victims").
- TeamViewer: priority kept notable (doubt resolves to notable), the takeaway's "this week" replaced by the bulletin's "urges immediately", the KEV statement carries the 2026-12-09 catalogue date. Apereo sourcing_note: CERT-FR "also published" the advisory. NemesIIS Exposure attributes the product list to reports Huntress relays. Synology actions[1] removed (restated Detection). Run record gained a Source health line.
- verify_in_this_iteration: Cisco title, headline, summary, immediate_action and body paragraph 1; the FortiManager summary and immediate_action; the Publica section and record summary; the ARTEX record summary.

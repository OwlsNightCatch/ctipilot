# Brief verify.iter5.s3: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-10T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-10T0355Z-intel/scope.iter5.s3.yaml. Write verification.iter5.s3.claims.yaml, verification.iter5.s3.findings.yaml and verification.iter5.s3.notes.yaml under work/2026-12-10T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-10T0355Z-intel iter5.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution.md
  - entries/2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated.md
  - entries/2026-12-10/nestle-investigates-an-incident-claimed-by-emperador.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-10T0355Z-intel --diff --out work/2026-12-10T0355Z-intel/verify.iter5.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (update, fields affected_products, entities, sources, body)
  - entries/2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, techniques, title)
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

- 2. F16 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: The entry itself sets a seven-day decision (update this week, stop the application where it cannot be updated) and is a vulnerability entry that passes the relevance gate only by demanding action beyond the regular patch cycle. Bulletin TV… | applied: TeamViewer priority stays notable (no exploitation, no public proof of concept, details withheld; doubt resolves to notable); the deadline option was taken: the takeaway no longer sets "this week".
- 4. F11 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: Relative date ('this week') in reader-facing text; the cited BleepingComputer page and the bulletin say 'immediately' and give no weekly deadline. Write 'now' or the date (check 8). | applied: TeamViewer takeaway: "to its fixed build, which TeamViewer urges immediately" (bulletin wording).
- 5. F11 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: A status that can change is stated with no as-of date. The KEV tool read in this pass prints 'CISA KEV catalogue 2026.12.09, released 2026-12-09 ... CVE-2026-125690 not in KEV', so the claim holds; write 'as of the 2026-12-09 catalogue' (c… | applied: TeamViewer sourcing_note: "CISA's catalogue of 2026-12-09 does not list it".
- 8. F18 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write: (low confidence) this item restates the body's Detection paragraph ('an update does not remove an account or boot-time script already planted, so check both after patching') and the Defender takeaway ('treat an unexplained administrator pa… | applied: Synology actions[1] removed (it restated the Detection paragraph and the Defender takeaway); the record already names actions.
- 9. F9 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write: (low confidence) this fire edited the 2026-11-29 section to 'except DSM 6.2' (revision table: '5 | 2026-12-09 | Update fix status for DSM 6.2.'), but that section's own immutable record summary still says every branch had a fixed build on… | declined: The 2026-11-29 record is immutable and its summary was true of that day's reading; the section now carries the revision-table fact (DSM 6.2 fixed on 2026-12-09) and the 2026-12-10 record states it. Residual accepted.
- 12. F3 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated: Cisco's advisory (https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-esa-code-inj-8zUTerfW) says the flaw "could allow an unauthenticated, remote attacker to inject arbitrary code and execute arbitrary c… | applied: Cisco summary: "could let an unauthenticated attacker run commands as root"; title no longer says "root code injection", headline "a crafted email could run code as root".
- 13. F3 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated: Same advisory: "A successful exploit could allow the attacker to inject arbitrary code, leading to command execution with root privileges." immediate_action.action states the root outcome flatly after "Cisco PSIRT reports active exploitati… | applied: Cisco immediate_action: "Cisco says one crafted email ... could run commands as root".
- 14. F3 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated: Advisory: "could allow an unauthenticated, remote attacker to inject arbitrary code and execute arbitrary commands with root privileges" and "A successful exploit could allow the attacker ... command execution with root privileges". The bo… | applied: Cisco body paragraph 1: "could let an unauthenticated remote attacker send a crafted email".

## Notes from the main agent

- Iteration 4 fixes (15 findings, 13 applied, #9 Synology immutable-record residual declined): the dropped-hedge class (F3 modality) was swept on Cisco (title, headline, summary, immediate_action, body paragraph 1: "could let ... run commands as root"), FortiManager (clusterd clause "may allow", "Fortinet reports ... exploited"), Publica (section and record summary: "Publica currently assumes"), ARTEX record summary ("confirms with high confidence ... among the victims").
- TeamViewer: priority kept notable (doubt resolves to notable), the takeaway's "this week" replaced by the bulletin's "urges immediately", the KEV statement carries the 2026-12-09 catalogue date. Apereo sourcing_note: CERT-FR "also published" the advisory. NemesIIS Exposure attributes the product list to reports Huntress relays. Synology actions[1] removed (restated Detection). Run record gained a Source health line.
- verify_in_this_iteration: Cisco title, headline, summary, immediate_action and body paragraph 1; the FortiManager summary and immediate_action; the Publica section and record summary; the ARTEX record summary.

# Brief verify.iter2.s3: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-17T0355Z-intel/scope.iter2.s3.yaml. Write verification.iter2.s3.claims.yaml, verification.iter2.s3.findings.yaml and verification.iter2.s3.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter2.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-17T0355Z-intel --diff --out work/2026-12-17T0355Z-intel/verify.iter2.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md (update, fields actions, body, cves, evidence, headline, immediate_action, priority, sources, sourcing_note, summary, tags, title)
- Run record: runs/2026-12-17/2026-12-17T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-17T0355Z-intel --pre-verify at 2026-12-17T05:18:42Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 11 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 96 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 83 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 16 page(s) mark none; 3 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-17T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-17T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 51. F3 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access: (low confidence) The advisory says the module 'doesn’t sufficiently check access to restricted data and values' and that 'sensitive data may be exposed'; the title states 'exposes restricted data' flat. The summary and body keep the adviso… | applied: Drupal title states the vendor says it is exploited
- 58. F3 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: The cached CCCS page is titled 'Fortinet security advisory (AV26-1256) - Update 2' and covers FortiAnalyzer, FortiAuthenticator, FortiManager, FortiOS, FortiSIEM and FortiWeb, so it is not 'its FortiWeb advisory'. Its metadata gives date_p… | applied: FortiWeb raised to critical with immediate_action, headline and actions[0] state CISA lists it as exploited and upgrade is due today, CCCS labelled 2026-12-10, EUVD flag added
- 59. F16 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: The entry now treats the flaw as exploited (CISA KEV addition of 2026-12-16, 'based on evidence of active exploitation') and it is a pre-auth administrator bypass on the FortiWeb WAF management GUI (Fortinet table: Attack Type Unauthentica… | applied: FortiWeb raised to critical with immediate_action, headline and actions[0] state CISA lists it as exploited and upgrade is due today, CCCS labelled 2026-12-10, EUVD flag added
- 60. F3 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: (low confidence) Text outside this fire's changes, so only advisory. The EUVD page read this fire prints 'Published Dec 9, 2026, 9:58:39 PM, updated Dec 16, 2026, 8:58:29 PM' and 'Exploited since Dec 16, 2026, 12:00:00 AM', not an update o… | applied: FortiWeb raised to critical with immediate_action, headline and actions[0] state CISA lists it as exploited and upgrade is due today, CCCS labelled 2026-12-10, EUVD flag added
- 61. F11 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: The summary gives the status with no as-of day; the body says 'when read on 2026-12-17'. A status that can change should read 'as of 2026-12-17' on every surface that states it. | applied: FortiWeb raised to critical with immediate_action, headline and actions[0] state CISA lists it as exploited and upgrade is due today, CCCS labelled 2026-12-10, EUVD flag added

## Notes from the main agent

- Acronis update notice (UPD-2612-a721-d5bc): its page body carries no date line; the extract copy is a script shell and the jina copy (`6c6677ef580dacf2.jina.txt`) holds the text. The label date 2026-12-15 is the publication date in Acronis's advisory-database feed. Read the jina copy for the quotes and the Fixed build line.
- Limes changelog (plc2shell.com/.../changelog/): the page's own `article:modified_time` is 2026-12-16, so every inline label and the sources[] row for it now read 2026-12-16 (they read 2026-12-09 before this round).
- verify_in_this_iteration: Cisco Fixed Releases table (ASA 9.20.4.54, 9.22.3.50, 9.24.10.3; FTD hot fixes) against the SSL VPN advisory's Fixed Releases section, and that "heap-based" is attributed to CISA only. Barracuda and FortiWeb are now `critical` with an `immediate_action`: check the exploitation, first-report and no-default-mitigation facts behind the v4.95 bar. The CODESYS record is retyped `update` and `updated_at` moved to the record's `at`.

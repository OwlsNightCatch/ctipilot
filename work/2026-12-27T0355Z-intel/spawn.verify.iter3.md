# Brief verify.iter3: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-27T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-27T0355Z-intel/scope.iter3.yaml. Write verification.iter3.claims.yaml, verification.iter3.findings.yaml and verification.iter3.notes.yaml under work/2026-12-27T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-27T0355Z-intel iter3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication.md
  - entries/2026-12-27/freshworks-intruder-reached-freshdesk-production-databases.md
  - entries/2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised.md
  - entries/2026-12-27/rhysida-affiliate-built-its-intrusion-framework.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-27T0355Z-intel --diff --out work/2026-12-27T0355Z-intel/verify.iter3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm.md (correction, fields actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title, verification)
  - entries/2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no.md (update, fields actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags)
  - entries/2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be.md (update, fields body, evidence, summary, tags, techniques)
- Run record: runs/2026-12-27/2026-12-27T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 2, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 2.
- Gate result (check_run.py 2026-12-27T0355Z-intel --pre-verify at 2026-12-27T05:18:57Z):
  - PASS quote-literal: 15 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 3 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 45 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 18 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 5 source date(s) match the publication date their page marks; 6 page(s) mark none
  - summary: 81 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-27T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-27T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-27T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-12-27/freshworks-intruder-reached-freshdesk-production-databases: The FAQ gives a different ground: 'Based on the observed activity, we suggest that you treat the information accessed as potentially exfiltrated.' The logs sentence that follows explains something else: 'so we cannot independently determin… | applied: FAQ's own ground restored: no evidence of exfiltration, treat as potentially exfiltrated from observed activity, logs limit record count
- 2. F11 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no: Microsoft, the primary, says the attacker 'could forge validly signed SMB requests and responses', and the title ('could let') and body ('could then forge') keep that hedge; only the summary says 'can let' (Samba's advisory says 'allows',… | applied: "could let"
- 3. F11 2026-12-27/freshworks-intruder-reached-freshdesk-production-databases: 'including' attaches to 'organisations', so the line reads as if ticket text were one of the organisations. Fix: 'organisations running a Freshdesk help desk; what staff and citizens wrote into tickets is in scope'. | applied: Exposure sentence recast
- 4. F8 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication: Dropped step: the action says to reconfigure Release Stations but not to upgrade them. The bulletin (https://www.papercut.com/kb/Main/security-bulletin-dec-2026/) says "step 2.b stops existing Release Station connections until they are upg… | applied: Release Stations are upgraded as well as reconfigured
- 5. F18 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication: This clause duplicates actions[0] of the in-window entry 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing ("Block all inbound internet access to PaperCut NG and MF servers at the firewall ... until 26.0.8 or 25.0.15 i… | applied: internet-block clause dropped from the action; takeaway and the 25 December action carry it
- 6. F11 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be: "it" has no antecedent in the section (nothing there names ZeroTier), so it reads as the FAQ or the post never holding the keys. The page says "your controller keys were never held by ZeroTier". Fix: "because ZeroTier never held their keys… | applied: "ZeroTier never held their keys"
- 7. F8 2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised: (low confidence) The cited S-EDV page adds a step the entry lacks: 'Automatische Läufe anhalten: geplante Übertragungen aus ERP und Buchhaltung stoppen, damit sich nach der Rückkehr des Dienstes keine alten Aufträge stauen.' A payment sent… | applied: S-EDV's stop-scheduled-transfers step added to the takeaway, attributed
- 8. F11 2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised: The start of the period is dropped: BornCity says '(72-Stunden-Frist ab Kenntnis)' and S-EDV 'mit einer Frist von 72 Stunden ab Kenntnis'. Without it a reader could count from 17 or 23 December. Write '72 hours from awareness'. | applied: "72 hours from awareness"
- 9. F11 2026-12-27/rhysida-affiliate-built-its-intrusion-framework: (low confidence) No cited page names a technology-sector victim or target: CloudSEK lists 'education, healthcare, logistics, e-commerce, telecom and manufacturing targets' and the Atos blog and report name no victim sector. Drop 'technolog… | applied: "technology" sector dropped

## Notes from the main agent

None.

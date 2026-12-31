# Brief verify.iter3.s8: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py`. The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-31T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-31T0355Z-intel/scope.iter3.s8.yaml. Write verification.iter3.s8.claims.yaml, verification.iter3.s8.findings.yaml and verification.iter3.s8.notes.yaml under work/2026-12-31T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-31T0355Z-intel iter3.s8` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-31/cve-2026-113588-redcap-unauthenticated-visitors-can-be.md
  - entries/2026-12-31/cve-2026-162357-and-two-9-6-flaws-ubiquiti-unifi-os.md
  - entries/2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-31T0355Z-intel --diff --out work/2026-12-31T0355Z-intel/verify.iter3.s8.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing.md (update, fields actions, body, cves, evidence, headline, rule_admission, sources, sourcing_note, summary, techniques, verification)
  - entries/2026-12-29/ansible-galaxy-compromised-through-a-zero-day.md (update, fields actions, body, sources, summary, title)
- Run record: runs/2026-12-31/2026-12-31T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-31T0355Z-intel at 2026-12-31T05:59:33Z):
  - PASS quote-literal: 35 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 34 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 160 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 186 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 29 source date(s) match the publication date their page marks; 58 page(s) mark none; 5 not in the cache
  - summary: 81 pass · 0 warn · 4 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-31T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-31T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. `now:` is the text that stands. CHECK marks a fix that may not have been made. Check every applied fix against its cited passage before you walk the scope.

- 23. F3 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing: The new Lupovis bullet was inserted between the first three Detection bullets and the PaperCut citation on 'Application logs' that covered them, so their first following citation is now Lupovis. That page carries none of them: no 'Developm… | applied: moved the Requests bullet below Application logs | now: (no claim row held the quoted text: check the file)
- 25. F3 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing: Drops the condition that the section and the bulletin keep: 'Upgrade to 26.0.8. If something prevents you moving to version 26, 25.0.15 also contains the fixes in this bulletin.' The summary reads as an equal choice for version 24 sites. F… | applied: record summary keeps the cannot-move-to-26 condition | now: "…catalogue on 30 December; PaperCut's revisions add an unverified device sign and let version 24 sites that cannot move to 26 use 25.0.15, and Lupovis reports a mining crew using a PaperCut route from 25 December."
- 27. F17 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing: Contradicted by what this fire added to the entry. CISA lists four of the flaws 'based on evidence of active exploitation', and Lupovis looked for itself ('a PaperCut sensor of ours received an XML-RPC call on port 9191'; it also obtained… | applied: verification multi-source, sourcing_note rewritten | now: "{"classification": {"credibility": 2, "reliability": "A"}, "event_date": "2026-12-24", "priority": "critical", "techniques": ["T1190", "T1136.001", "T1496"], "verification": "multi-source"}"
- 37. F11 2026-12-29/ansible-galaxy-compromised-through-a-zero-day: Advice written on 28 December, before the 30 December restart and the Community's finding of no tampering, stands undated as current. Date it in the prose ('StepSecurity advised on 28 December, before the restart, not to re-download until… | applied: advice dated before the restart | now: "Before the restart, StepSecurity advised not to re-download until Red Hat says which versions were affected ("
- 47. F11 2026-12-31/cve-2026-162357-and-two-9-6-flaws-ubiquiti-unifi-os: The site shows each cves[] record on its own, including on the CVE's entity page, where "as above" points at nothing. Fix: repeat "UniFi OS 6.1.12 and earlier; Express 7 5.2.17 and earlier; UniFi OS Server 6.0.24 and earlier" in both recor… | applied: affected repeated in both records | now: (no claim row held the quoted text: check the file)
- 61. F3 2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account: The cited Ransom-ISAC page hedges this: MFG-1 is "(Probable)" ("Confirmed for GOV-1. Probable for MFG-1.") and, of the manual, "It does not prove that Hyflock wrote it, and it does not by itself confirm a breach of MFG-1." The entry states… | applied: probable second intrusion with the Ransom-ISAC limit | now: "A case manual in the operator's storage describes a probable second intrusion, at a manufacturer, through a VPN test account with a trivial password, then ZeroLogon and DCSync; Ransom-ISAC says the manual alone does not…"
- 64. F11 2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account: Garbled sentence introduced by the iteration 1 fix (missing comma and conjunction). The page also says of the print jobs "The logs do not show whether paper came out." Fix: "... to stop Microsoft Defender, ran the encryptor and had its scr… | applied: sentence repaired | now: "…TB, one holding live file shares, used a vulnerable K7 driver to stop Microsoft Defender, ran the encryptor and had its scripts send the ransom note to a victim printer, although no log line shows an encrypted file ("

## Notes from the main agent

None.

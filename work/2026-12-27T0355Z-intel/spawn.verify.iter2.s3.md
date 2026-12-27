# Brief verify.iter2.s3: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-27T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-27T0355Z-intel/scope.iter2.s3.yaml. Write verification.iter2.s3.claims.yaml, verification.iter2.s3.findings.yaml and verification.iter2.s3.notes.yaml under work/2026-12-27T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-27T0355Z-intel iter2.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised.md
  - entries/2026-12-27/rhysida-affiliate-built-its-intrusion-framework.md
- Run record: runs/2026-12-27/2026-12-27T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-27T0355Z-intel --pre-verify at 2026-12-27T05:12:11Z):
  - PASS quote-literal: 15 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 3 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 45 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 20 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 5 source date(s) match the publication date their page marks; 6 page(s) mark none
  - summary: 81 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-27T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-27T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-27T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 16. F8 2026-12-27/rhysida-affiliate-built-its-intrusion-framework: The egress detection names no sign. Atos records "AzCopy resume unreliability (Oct 24) produced a 6-part exfiltration protocol"; the CloudSEK page the entry cites says "Monitor for AzCopy execution on servers and for large outbound transfe… | applied: AzCopy and unowned Azure Blob accounts, cited to CloudSEK
- 17. F8 2026-12-27/rhysida-affiliate-built-its-intrusion-framework: The backup product is not named, so a reader cannot tell who is exposed. The Atos report names the skill "ahsay-precommand-pivot", i.e. Ahsay backup. Fix: "Ahsay backup's pre-command feature" (the product name, not the skill name). | applied: Ahsay named as the skill's target (the skill name itself is not printed)
- 18. F8 2026-12-27/rhysida-affiliate-built-its-intrusion-framework: The home-region fact on the cited CloudSEK page is missing: "Both collections also reference the same victims, including the US manufacturer and the Swiss tax office described in Hunt.io's report." It changes how soon a Swiss public body h… | applied: CloudSEK's Swiss tax office overlap added, attributed
- 19. F11 2026-12-27/rhysida-affiliate-built-its-intrusion-framework: The Triage line restates the "Management platforms" detection bullet (same telemetry, same source sentence) and gives no discriminator. Cut one of the two. | applied: Triage line cut
- 20. F11 2026-12-27/rhysida-affiliate-built-its-intrusion-framework: "one nearly recovered encrypted data" is hard to parse; the source says "A Synology NAS nearly recovered encrypted data during the GMG lockdown". Fix: "after a Synology NAS nearly recovered encrypted data". | applied: Synology NAS named
- 21. F3 2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised: S-EDV says the status page confirms more than an outage: 'Die Zahlungsplattform konfipay ist nach einem Sicherheitsvorfall abgeschaltet, das bestätigt die Statusseite am 25. Dezember 2026' and 'Die Systeme wurden vorsorglich abgeschaltet,… | applied: status notice confirms incident, shutdown, investigation
- 22. F8 2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised: Missing decision in BornCity's item: 'konfipay agiert als Auftragsdatenverarbeiter ... Daher kann und dürfte der Vorfall für die Kunden selbst eine Meldepflicht nach Art. 33 DSGVO ... auslösen (72-Stunden-Frist ab Kenntnis)'. An affected c… | applied: BornCity notification-duty clause added
- 27. F11 2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised: The Detection line repeats actions[0] ('check every transaction and open order on connected bank and PayPal accounts since 17 December') with nothing added. Cut one of the two (the line). | applied: Detection line cut
- 28. F11 2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised: Current-state clause on a page revised in place (published 2025-03-11, modified 2026-12-23) cited by the 2025 date. Add 'as of 27 December' (or name the 23 December revision) in the prose. | applied: "as of 27 December"

## Notes from the main agent

Delta checks for this pass:
- ZeroTier: prose now names the post's second update (a FAQ) instead of dating it; the date exists only as an epoch in the page JSON.
- PaperCut: the advance notice of 24 December was added as a source; priority raised to high; check the action and takeaway against both PaperCut pages.

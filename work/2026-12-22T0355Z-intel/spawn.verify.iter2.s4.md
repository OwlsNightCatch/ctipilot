# Brief verify.iter2.s4: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-22T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-22T0355Z-intel/scope.iter2.s4.yaml. Write verification.iter2.s4.claims.yaml, verification.iter2.s4.findings.yaml and verification.iter2.s4.notes.yaml under work/2026-12-22T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-22T0355Z-intel iter2.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup.md
  - entries/2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable.md
- Run record: runs/2026-12-22/2026-12-22T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-22T0355Z-intel --pre-verify at 2026-12-22T04:48:02Z):
  - PASS quote-literal: 9 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 2 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 24 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 52 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS field-tokens: 4 version(s) or score(s) not on the readable pages of an entry with an unreadable cited page (not machine-checkable; left to the verifier)
  - PASS source-date: 12 source date(s) match the publication date their page marks; 8 page(s) mark none
  - summary: 73 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-22T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-22T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-22T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 21. F3 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable: The title states the impact flat ("give unauthenticated admin access") beside "exploited". CSIRT Italia (https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-prodotti-carel) says "Un attaccante remoto non autenticato, con accesso di… | applied: Title says can give
- 22. F3 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable: Two imprecisions. (1) "gives unauthenticated admin access" is flat where the alert says "potrebbe sfruttare ... per ottenere accesso amministrativo" (could). (2) "update to SP 1.15.0" is wrong for boss mini: the alert lists "boss mini, ver… | applied: Headline says can give and drops the Service Pack version
- 23. F3 2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup: (low confidence) Apple's page (https://support.apple.com/en-us/150281) says only "Apple is aware of a report that this issue may have been exploited in an extremely sophisticated attack against specific targeted individuals"; the entry's o… | declined: Apple's own statement is the exploitation report; status exploited and the tag follow the store's convention for Apple's wording, and title, headline, summary, body and evidence keep the hedge
- 24. F17 2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup: The sole primary is Apple Product Security's own document on its own product (https://support.apple.com/en-us/150281), which the org rule rates A (a vendor PSIRT on its own product is A). The store's Apple CoreGraphics entry (2026-09-30) a… | applied: reliability A, credibility 2
- 25. F8 2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup: Apple's MobileBackup entry gives the device scope: "Available for: iPhone 11 and later, iPad Pro 12.9-inch 4th generation and later, iPad Pro 11-inch 2nd generation and later, iPad Air 4th generation and later, iPad 9th generation and late… | applied: Exposure and affected carry Apple's device list and say the document lists no fix for older hardware
- 26. F11 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable: The evidence quote is untranslated Italian in a reader-facing field, with `original` repeating it. The store's convention (for example the Danfoss entry of 2026-10-13) puts the English text with "(translated from Italian)" in `quote` and t… | applied: Evidence quote is the English translation marked translated from Italian, original kept

## Notes from the main agent

None.

# Brief verify.iter7: cold-reader verification, iteration 7, role fix-check

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-17T0355Z-intel
- Iteration: 7, role: fix-check (only the claims the early-exit fixes changed and the sentences that restate them: is each fix right, and did it add nothing new). Scope file: work/2026-12-17T0355Z-intel/scope.iter7.yaml. Write verification.iter7.claims.yaml, verification.iter7.findings.yaml and verification.iter7.notes.yaml under work/2026-12-17T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-17T0355Z-intel iter7` in the same call: it renders the report and prints the lines you return.
- Entries holding a changed claim. Read no review file: the scope file carries each changed claim with its passages and the deltas say what each fix did. Open an entry only for the context a claim needs (the section a record summary must match, the sentence around a changed clause), with `grep -n` or a ranged Read:
  - entries/2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows.md
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md
  - entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md
- Run record: runs/2026-12-17/2026-12-17T0355Z-intel.md is yours only where a fix moved a fact its notes state (a code, count, version or field a remediated finding changed). No whole-run checks (19, 20) in a fix-check.
  - No note line changed since iteration 6.
- Gate result (check_run.py 2026-12-17T0355Z-intel --pre-verify at 2026-12-17T06:04:21Z):
  - PASS quote-literal: 26 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 11 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 98 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 85 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 22 source date(s) match the publication date their page marks; 16 page(s) mark none; 3 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-17T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-17T0355Z-intel/verification.iter6*.findings.yaml and work/2026-12-17T0355Z-intel/remediation.iter6.txt (check each fix first).

## Deltas

Iteration 6 findings on this brief's entries, numbered as in remediation.iter6.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F13 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows: (low confidence) In the sourcing_note "which reported the flaws" follows "the four notes", so it can be read as Onapsis having reported all four flaws. Onapsis pages say "discovered and reported by the Onapsis Research Labs" only for ICM2S… | applied: SAP sourcing_note: "which reported the flaws" removed; the body already names the Web Dispatcher, ICM and Gateway flaws as the ones Onapsis reported.
- 2. F14 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows: (low confidence) The Defender takeaway ends with this sentence after naming note 3849308 and the Gateway parameter, so "the notes" reads as all notes. The ICM2SHELL page says "Applying SAP Security Notes #3778530 and #3778556 is the only c… | applied: SAP Defender takeaway: Onapsis's "only complete fix" is now tied to notes 3778530 and 3778556 and ICM2SHELL, the pair whose page says it.
- 3. F14 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol: (low confidence) 'only lever' is an exclusivity claim; VDE-2026-169 gives one Mitigation (restrict network access to the online protocol services) and a Remediation (4.24.0.0 planned for December 2026) but never says the restriction is the… | applied: CODESYS takeaway: "the only lever" became "the advisory's only mitigation", the page's single Mitigation entry.
- 4. F4 2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports: (low confidence) Bedag's 2026-12-16 status says only 'Umfassende Analysen bestätigen, dass nur Systeme der Berner Kantonsverwaltung betroffen waren' and names no analyst; its 2026-12-11 13:00 entry says 'Mit Unterstützung externer Speziali… | applied: Bedag sourcing_note: "its own analyses" became "its own statement", as the Defender takeaway already says.
- 5. F3 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: The 2026-12-16 BACS page also counts AI-agent incidents: 'In diesen Analysen hat das BACS ebenfalls Hinweise zu über 1'000 Cybervorfällen gefunden, welche von KI-Agenten durchgeführt wurden ... Dabei konnte das BACS auch 17 betroffene Unte… | applied: BACS sourcing_note: the 2026-12-16 page counts mandatory reports and gives no count of confirmed AI-agent cases, besides indications of over 1,000 agent-run incidents (the page's 1'000 and the section agree).

## Notes from the main agent

- BACS sourcing_note: the 2026-12-16 BACS page (https://www.bacs.admin.ch/de/26-ki-agenten-2-de) counts mandatory cyberattack reports and reports indications of over 1,000 agent-run incidents and 17 notified Swiss companies; the note now says it gives no count of confirmed AI-agent cases besides those indications.
- SAP: the takeaway ties "only complete fix" to notes 3778530 and 3778556 and ICM2SHELL; the sourcing_note no longer says Onapsis reported the flaws (the body names the Web Dispatcher, ICM and Gateway flaws it reported).
- CODESYS: "the advisory's only mitigation" matches the single Mitigation entry of VDE-2026-169. Bedag: "its own statement".
- Declined with reasons: Drupal stays high; the tl entry keeps its one required theme tag.

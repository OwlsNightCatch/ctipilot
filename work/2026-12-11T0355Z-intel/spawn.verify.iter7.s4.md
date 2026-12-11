# Brief verify.iter7.s4: cold-reader verification, iteration 7, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 7, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter7.s4.yaml. Write verification.iter7.s4.claims.yaml, verification.iter7.s4.findings.yaml and verification.iter7.s4.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter7.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter7.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md (update, fields body, headline, sources, summary, title)
  - entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md (update, fields actions, body, headline, summary, title)
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md (update internal, fields cves, sources, sourcing_note, tags, evidence)
  - entries/2026-12-10/nestle-investigates-an-incident-claimed-by-emperador.md (update, fields body, sources, sourcing_note, summary)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T06:33:53Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: https://security-hub.ncsc.admin.ch/#/posts/13337), so the verifier checks these by hand
  - PASS citation-cve: 9 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 80 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 1 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 76 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 18 page(s) mark none; 12 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-11T0355Z-intel/verification.iter6*.findings.yaml and work/2026-12-11T0355Z-intel/remediation.iter6.txt (check each fix first).

## Deltas

Iteration 6 findings on this brief's entries, numbered as in remediation.iter6.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 6. F11 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador: sourcing_note is reader-facing and 'reach the entry' is composition language (this fire rewrote the sentence); say 'Nestlé's statements are known through BleepingComputer, Inside IT and Dow Jones' instead. Advisory only. | applied: Nestle sourcing_note: "are known through" instead of "reach the entry through"
- 8. F16 2026-08-15/france-dgfip-tax-authority-credential-intrusion: (low confidence) Read cold, a single-victim event dated 2026-08-14 (119 days before 2026-12-11) with no Swiss nexus and no decision inside 7 days beyond the regular cycle matches the check-13 'single-victim event older than 30 days' patter… | declined: DGFiP priority high: advisory, low confidence, repeat of the iteration 5 finding; the priority was not changed by this fire and the audit's priority calibration owns it

## Notes from the main agent

- Iteration 6 fixes under review: Xerox affected strings now credit the 122.xxx boundaries to XRX26-022 (2026-12-10) and the rest to XRX26-016 (2026-11-06); Xerox takeaway, actions[0] and summary name SPAR 122.xxx.056.31800; the Xerox record summary says "Xerox's revision of XRX26-016 dated 2026-11-13" (the PDF prints no revision number).
- The PAN-OS record for this fire is now `type: update` (non-internal) with an `## Update` section and `updated_at` set to the record time, because the PSIRT clarification and the KEV listing postdate the entry; the run record counts it as one of eleven update records, with two internal KEV-tag records.
- IIS: the title says to complete any restart the package requires; hotpatch builds were added from the Microsoft Support KB pages for KB5143587 and KB5143588 (build notation as printed there, "OS Build 26100.33922"; the 10187 builds for Windows 11), and the Exposure line now says those rows are the hotpatch package.
- Danfoss: BACS wording narrowed in the sourcing_note, the section and the record summary to what BACS report sections 2.3 and 3.2 say (approach described as unsophisticated in most cases; newly found authentication-bypass flaws a second possible route).
- Nestle sourcing_note wording ("are known through").
- Declined: NemesIIS references[] link (advisory, the body names the separate CVE); DGFiP priority (fourth time, advisory, low confidence).

# Brief verify.iter6.s2: cold-reader verification, iteration 6, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 6, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter6.s2.yaml. Write verification.iter6.s2.claims.yaml, verification.iter6.s2.findings.yaml and verification.iter6.s2.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter6.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter6.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md (update, fields body, headline, sources, summary, title)
  - entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md (update, fields actions, body, headline, summary, title)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, evidence, sources, sourcing_note, summary, techniques)
  - entries/2026-12-10/nestle-investigates-an-incident-claimed-by-emperador.md (update, fields body, sources, sourcing_note, summary)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T06:18:05Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: https://security-hub.ncsc.admin.ch/#/posts/13337), so the verifier checks these by hand
  - PASS citation-cve: 9 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 80 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 1 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 76 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 16 page(s) mark none; 12 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-11T0355Z-intel/verification.iter5*.findings.yaml and work/2026-12-11T0355Z-intel/remediation.iter5.txt (check each fix first).

## Deltas

Iteration 5 findings on this brief's entries, numbered as in remediation.iter5.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 10. F16 2026-08-15/france-dgfip-tax-authority-credential-intrusion: (low confidence) Read cold on 2026-12-11 the entry is a single-victim event dated 2026-08-14 (119 days old) with no Swiss nexus and no decision inside 7 days beyond the regular cycle; check 13 lists 'a single-victim event older than 30 day… | declined: already declined in iterations 3 and 4: priority is unchanged by this fire and calibration of an older entry belongs to the monthly audit
- 11. F14 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (low confidence) The only source for the exclusivity is Truesec, which scopes it to its own list of four reports published by 2026-12-10 morning: 'Among the organizations listed here, it is the only one reporting attempts to execute ransom… | applied: NemesIIS record summary and section lead: "the reports cited here" and "the ransomware attempts reported in the cited sources"

## Notes from the main agent

- The PAN-OS entry's record for this fire was an internal KEV record; it is now a `correction` with a section, because the PSIRT page's timeline (2026-12-10, "Updated Workarounds and Mitigations section to clarify SSL Decryption requirements for Threat ID") shows the decryption condition changed and the entry's Defender takeaway had dropped it. The KEV listing is stated in that section too.
- Iteration 5 narrowed Xerox EC81xx back to the 123.xxx boundary only, because XRX26-022 lists no EC81xx row.
- Declined for the third time: DGFiP priority (advisory, low confidence).
- The Contracon evidence quote was replaced with a Forescout clause that carries no attacker-chosen account name.

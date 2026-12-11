# Brief verify.iter5.s3: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter5.s3.yaml. Write verification.iter5.s3.claims.yaml, verification.iter5.s3.findings.yaml and verification.iter5.s3.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter5.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw.md
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter5.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md (update, fields body, headline, sources, summary, title)
  - entries/2026-12-10/nestle-investigates-an-incident-claimed-by-emperador.md (update, fields body, sources, sourcing_note, summary)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T06:08:34Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: https://security-hub.ncsc.admin.ch/#/posts/13337), so the verifier checks these by hand
  - PASS citation-cve: 9 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 71 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 76 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 16 page(s) mark none; 12 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-11T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-11T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 3. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: (low confidence) Tenable, cited in the entry, says 'Microsoft released out-of-band Windows updates on December 10 and says a restart is needed. Its update table marks some hotpatch packages as not requiring one' (the Windows Server 2025 an… | applied: IIS summary and immediate_action carry Tenable's note that some hotpatch packages need no restart
- 7. F14 2026-08-15/france-dgfip-tax-authority-credential-intrusion: The CNIL (https://www.cnil.fr/fr/mise-en-demeure-dgfip) counts 'plus d'un million de particuliers et professionnels'; Silicon.fr splits the e-contacts figure into '352 926 particuliers et 251 143 professionnels' with SIREN numbers, i.e. bu… | applied: DGFiP title: "over one million individuals and professionals" (145 to 156 characters, under the 160 bound)
- 8. F3 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador: (low confidence) Inside IT (https://www.inside-it.ch/nestle-bestaetigt-unbefugten-zugriff-auf-geschaeftsdaten-20261210) gives the data classes as a preliminary result: 'Vorläufigen Untersuchungsergebnissen zufolge handelt es sich dabei unt… | applied: Nestlé summary: preliminary findings point, among other things, to the data classes
- 9. F3 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador: (low confidence) Same dropped hedge as the summary: Inside IT reports the data classes as 'Vorläufigen Untersuchungsergebnissen zufolge ... unter anderem', and the section says 'preliminary findings point, among other things'. The record s… | applied: Nestlé record summary says the same
- 12. F16 2026-08-15/france-dgfip-tax-authority-credential-intrusion: (low confidence) Read cold on 2026-12-11 the entry is 119 days old and its delta is a French regulator's formal notice listing control failures: no Swiss nexus, no exploited flaw, no decision within 7 days beyond the regular cycle, which t… | declined: already declined in iteration 3: priority is unchanged by this fire and calibration of an older entry belongs to the monthly audit
- 13. F11 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: Advisory only: the versions and fixed builds are right (PSIRT table: 8.0.2 through 8.0.5 -> 8.0.6, 7.6.5 through 7.6.9 -> 7.6.10, 7.4.10 through 7.4.12 -> 7.4.14, 7.2.12 -> 7.2.13), but the run-on list reads '7.2.12 to 8.0.6' as a cross-br… | applied: FortiWeb actions[0] pairs each affected range with its fixed build

## Notes from the main agent

- XRX26-022 lists 16 model rows, every one "122.xxx.036.21800 and previous" affected and "122.xxx.056.31800 (R26-08 SPAR) and later" fixed; the Xerox cves[].affected boundary is now stated per branch.
- The Xerox v7 bulletin of 2026-11-13 is the newest revision the bulletins index lists; no cited source says the Fiery patches shipped.
- Declined for the second time: DGFiP priority (advisory, low confidence); the IIS main analysis keeps "which need a restart" quoted from MSRC while the summary and immediate_action carry the Tenable hotpatch note.
- PLUME summary was reworded so the July 2025 to July 2026 window dates GTIG's investigations, not the actor's access.

# Brief verify.iter4.s3: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter4.s3.yaml. Write verification.iter4.s3.claims.yaml, verification.iter4.s3.findings.yaml and verification.iter4.s3.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter4.s3` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter4.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md (update, fields body, headline, sources, summary, title)
  - entries/2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries.md (update, fields body, headline, sources, summary, techniques, title, sourcing_note)
  - entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md (update, fields body, cves, sources, summary, sourcing_note)
  - entries/2026-12-10/nestle-investigates-an-incident-claimed-by-emperador.md (update, fields body, sources, sourcing_note, summary)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T05:58:41Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: https://security-hub.ncsc.admin.ch/#/posts/13337), so the verifier checks these by hand
  - PASS citation-cve: 9 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 70 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 76 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 16 page(s) mark none; 12 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-11T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-11T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: (low confidence) The summary says XRX26-016 leaves these rows 'affected', the label of revision v6 (2026-11-06: 'Xerox WorkCentre 3655, EC7836, EC7856 Affected A System Software Patch to Reduce Exposure'). The current revision v7 (2026-11-… | applied: Xerox summary: the WorkCentre and AltaLink C80xx/B80xx rows are "mitigated, not fixed" (v7 labels them Mitigated); the section and record summary name the relabel from Affected to Mitigated
- 7. F16 2026-08-15/france-dgfip-tax-authority-credential-intrusion: (low confidence) Priority stays high for a single-victim French event dated 2026-08-14 (119 days old), with no Swiss nexus and no exploited flaw, and this fire's delta is a regulator's list of control failures that the section itself calls… | declined: priority is unchanged by this fire's record; calibration of an older entry belongs to the monthly audit, which gets it as a retro suggestion
- 9. F3 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries: Iteration 2 finding 20 (the same quote) is recorded as applied, but the updates[] record summary in the entry file is unchanged (lines 69-71). The series still ends in 'against a government entity in North America', so it reads as the targ… | applied: Vapor Panda record summary separates the telecommunications provider from the North America government entity (the earlier amend had matched only the frontmatter summary)
- 10. F3 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries: The page's hedge is 'directly': 'Staged in an open directory with a legitimate JetBrains executable ... no deployment was directly observed' (https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/). 'No deplo… | applied: Vapor Panda: "no deployment directly observed"
- 15. F9 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries: (low confidence) The sourcing_note was not touched by this update, but the entry now cites two CrowdStrike reports (2026-10-29 and 2026-12-10, sources[] and the update section). 'A single vendor report' is stale against the newest section;… | applied: Vapor Panda sourcing_note: two reports from a single vendor, record fields extended

## Notes from the main agent

- CERT-FR advisory CERTFR-2026-AVI-1716 (2026-12-10) restates Palo Alto Networks' exploitation report for CVE-2026-0342; the PAN-OS sourcing_note no longer says anything about other national CERTs.
- The Xerox rows for WorkCentre 3655, EC7836, EC7856 and AltaLink C80xx and B80xx read Affected in v6 and Mitigated in v7; the entry's body cites v6 for its "stay affected" statement and the summary and the section cite v7.
- Iteration 3 declined three advisory points (DGFiP priority, the NemesIIS Bitdefender timing figures, the IIS hotpatch restart exception) with the reasons in remediation.iter3.txt.
- The IIS main analysis is at the 550-word bound after the fix; the Contracon action and takeaway gained SOCRadar's rebuild-and-rotate step.

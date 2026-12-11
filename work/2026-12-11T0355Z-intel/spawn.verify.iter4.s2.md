# Brief verify.iter4.s2: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter4.s2.yaml. Write verification.iter4.s2.claims.yaml, verification.iter4.s2.findings.yaml and verification.iter4.s2.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter4.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter4.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md (update, fields actions, body, cves, headline, sources, summary, title)
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (update, fields actions, body, cves, headline, summary)
  - entries/2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858.md (update internal, fields cves, sources, sourcing_note, tags, evidence)
  - entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md (update, fields actions, body, headline, summary, title)
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md (update internal, fields cves, sources, sourcing_note, tags, evidence)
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

- 2. F11 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: Changeable status with no 'as of' date: the statement comes from the page's 'Update: December 9, 2026' block (dateModified 2026-12-09) but the clause is labelled [N-able, 2026-12-07] and the record summary states it in the present tense. A… | applied: N-able section clause and record summary carry "as of 2026-12-09" for the missing indicator-of-compromise procedure
- 14. F14 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer: (low confidence) The ENISA EUVD record the entry cites (https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-152089) also states 'Exploited since Dec 9, 2026, 12:00:00 AM'. The record is probably derived from Fortinet's advisory, which is… | applied: FortiManager sourcing_note: the exploitation statement comes from Fortinet, ENISA's record also lists it as exploited since 2026-12-09

## Notes from the main agent

- CERT-FR advisory CERTFR-2026-AVI-1716 (2026-12-10) restates Palo Alto Networks' exploitation report for CVE-2026-0342; the PAN-OS sourcing_note no longer says anything about other national CERTs.
- The Xerox rows for WorkCentre 3655, EC7836, EC7856 and AltaLink C80xx and B80xx read Affected in v6 and Mitigated in v7; the entry's body cites v6 for its "stay affected" statement and the summary and the section cite v7.
- Iteration 3 declined three advisory points (DGFiP priority, the NemesIIS Bitdefender timing figures, the IIS hotpatch restart exception) with the reasons in remediation.iter3.txt.
- The IIS main analysis is at the 550-word bound after the fix; the Contracon action and takeaway gained SOCRadar's rebuild-and-rotate step.

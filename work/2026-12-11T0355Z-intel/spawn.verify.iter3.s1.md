# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter3.s1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md (update, fields body, sources, sourcing_note)
  - entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md (update, fields body, cves, sources, summary, sourcing_note)
  - entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md (update, fields actions, body, cves, headline, sources, summary, title)
  - entries/2026-12-10/nestle-investigates-an-incident-claimed-by-emperador.md (update, fields body, sources, sourcing_note, summary)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Gate result (check_run.py 2026-12-11T0355Z-intel --pre-verify at 2026-12-11T05:45:08Z):
  - PASS quote-literal: 13 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: https://security-hub.ncsc.admin.ch/#/posts/13337), so the verifier checks these by hand
  - PASS citation-cve: 9 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 70 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 69 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 15 source date(s) match the publication date their page marks; 16 page(s) mark none; 12 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-11T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-11T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-11T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 5. F9 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: (low confidence) Field Effect (cited in the entry) says 'HF3 permanently removes the Legacy API, which closes the configuration that the 4EverAble2Shell chain relied on ... Upgrading to HF3 is now the primary control and supersedes the int… | applied: N-able (Field Effect re-read: "HF3 permanently removes the Legacy API"): the Legacy API check is out of actions[0] and the takeaway scopes it to a server not yet upgraded, with the "no later hotfix fixes it" hedge dropped
- 14. F4 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: The XRX26-022 bulletin this fire added to sources[] does state it: 'Both vulnerabilities can be exploited by an unauthenticated remote attacker who sends crafted HTTP requests over the network ... No user interaction is required' and 'expl… | applied: Xerox sourcing_note: XRX26-022 states the unauthenticated remote vector, XRX26-016 does not
- 15. F4 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: Xerox's bulletin index (https://security.business.xerox.com/en-us/documents/bulletins/) lists XRX26-016 as 'v7 ... November 13, 2026', and the v7 PDF (https://securitydocs.business.xerox.com/wp-content/uploads/2026/11/Xerox-Security-Bullet… | applied: Xerox: v7 (updated 2026-11-13) read in full: Ticketing Tool and Supplies Tracker remediated by Xerox, review complete, Fiery dates unchanged; v7 added to sources[], summary, cves[], main analysis and the section corrected
- 16. F4 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: XRX26-016 v7 (2026-11-13) lists 'Worldwide Ticketing Tool | Remediated | Fix applied by Xerox; no customer action required', so the affected and fixed fields keep a superseded state of the product (see the finding on claim 968934b225 for t… | applied: Xerox cves[CVE-2026-109618]: Ticketing Tool dropped from affected, fixed says remediated by Xerox (bulletin 2026-11-13)
- 17. F4 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november: Same as claim 07e2bda271 for CVE-2026-109619: XRX26-016 v7 (2026-11-13) says 'Worldwide Ticketing Tool | Remediated | Fix applied by Xerox; no customer action required'; the affected and fixed fields keep the superseded 'fix in development… | applied: Xerox cves[CVE-2026-109619]: same

## Notes from the main agent

- Xerox XRX26-016 v7 (updated 2026-11-13) was added this fire as a source and is cached (`fetch_source.py pdf`); it keeps the Fiery target dates, the remediated AltaLink and VersaLink rows, the mitigated WorkCentre and AltaLink C80xx/B80xx rows and the not-impacted list of v6.
- Fortinet PSIRT FG-IR-26-280 ("Known Exploited" = No) is readable only through WebFetch; the cached extract drops that panel.
- Iteration 2's fixes dropped three clauses rather than rewording them: the DGFiP "ministry's August count" aside, the nfs2root "last updated on 2026-11-28" clause and the N-able "N-able does not say a later hotfix fixes it" hedge. Check that nothing else in those entries still leans on them.
- The N-able check of the Legacy API stays in the Defender takeaway only, scoped to a server not yet upgraded; Field Effect (page dated 2026-11-09, updated 2026-11-16) says Hotfix 3 removes it.

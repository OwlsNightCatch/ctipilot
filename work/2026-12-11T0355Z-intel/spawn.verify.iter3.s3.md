# Brief verify.iter3.s3: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter3.s3.yaml. Write verification.iter3.s3.claims.yaml, verification.iter3.s3.findings.yaml and verification.iter3.s3.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter3.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter3.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries.md (update, fields body, headline, sources, summary, techniques, title)
  - entries/2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858.md (update internal, fields cves, sources, sourcing_note, tags, evidence)
  - entries/2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities.md (update, fields actions, body, headline, summary, title)
  - entries/2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer.md (update internal, fields cves, sources, sourcing_note, tags, evidence)
- Run record: runs/2026-12-11/2026-12-11T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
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

- 3. F8 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities: Revision-bound clause that does not say what it rests on. Mitel's revision history (read in the cached body) lists revision 2.0 only as 'Solution updated with additional compatibility for MiCollab hardening script.' and no archived copy of… | applied: Mitel: record summary attributes the R2.1.0.9-2 reading of revision 1.0 to CERT-FR's relay (Mitel's revision history lists only the hardening-script change)
- 9. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: Tenable (the only page that treats this, https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched) says 'Microsoft's advisory does not list the December 8 .NET Framework upd… | applied: IIS summary: Microsoft's advisory lists only the out-of-band Windows updates (Tenable), so NemesIIS-only servers should still take it
- 10. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: immediate_action restates the same escalation as the summary finding: Tenable says Microsoft's advisory 'lists only its out-of-band Windows updates, not the December 8 .NET Framework updates for NemesIIS', not that the NemesIIS update lack… | applied: IIS immediate_action reworded the same way
- 11. F3 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw: actions[0] gives as its reason a fact Tenable does not state ('Microsoft does not list its update as a fix for CVE-2026-105519'; 'Microsoft does not say whether the out-of-band update includes the December 8 .NET Framework updates'). Rewor… | applied: IIS actions[0] reason reworded the same way
- 18. F3 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries: The page scopes all of it to one victim: 'At one targeted telecom provider, VAPOR PANDA targeted the identity layer. They harvested signed SAML responses from verbose SSO debug logs on two identity provider (IdP) servers. VAPOR PANDA also… | applied: Vapor Panda body: SAML harvest and golden ticket scoped to one targeted telecommunications provider
- 19. F3 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries: (low confidence) The series ends in 'against a government entity in North America', which can be read as the target of all three items. The page puts the SAML harvest and golden ticket at 'one targeted telecom provider' and only the two ph… | applied: Vapor Panda summary: the victims are separated
- 20. F3 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries: (low confidence) Same ambiguity as the summary clause: the page attributes the SAML harvest and golden ticket to one telecom provider and the device-code phishing page to a North America-based government entity; the record summary lets 'ag… | applied: Vapor Panda record summary: the victims are separated

## Notes from the main agent

- Xerox XRX26-016 v7 (updated 2026-11-13) was added this fire as a source and is cached (`fetch_source.py pdf`); it keeps the Fiery target dates, the remediated AltaLink and VersaLink rows, the mitigated WorkCentre and AltaLink C80xx/B80xx rows and the not-impacted list of v6.
- Fortinet PSIRT FG-IR-26-280 ("Known Exploited" = No) is readable only through WebFetch; the cached extract drops that panel.
- Iteration 2's fixes dropped three clauses rather than rewording them: the DGFiP "ministry's August count" aside, the nfs2root "last updated on 2026-11-28" clause and the N-able "N-able does not say a later hotfix fixes it" hedge. Check that nothing else in those entries still leans on them.
- The N-able check of the Legacy API stays in the Defender takeaway only, scoped to a server not yet upgraded; Field Effect (page dated 2026-11-09, updated 2026-11-16) says Hotfix 3 removes it.

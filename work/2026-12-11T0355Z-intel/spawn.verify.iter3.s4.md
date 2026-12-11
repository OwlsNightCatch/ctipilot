# Brief verify.iter3.s4: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter3.s4.yaml. Write verification.iter3.s4.claims.yaml, verification.iter3.s4.findings.yaml and verification.iter3.s4.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter3.s4` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md
  - entries/2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter3.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (update, fields actions, body, cves, headline, summary)
  - entries/2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw.md (update internal, fields cves, sources, sourcing_note, tags, evidence)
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

- 4. F11 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw: Reader-facing wording reads as self-contradictory: sources[] now lists the CISA alert beside the PSIRT page ('the only source'), and CISA is itself a national CERT that published the KEV alert ('no national CERT had relayed it'). Say 'the… | applied: PAN-OS: sourcing_note says the advisory is the only source for the exploitation report and that no national CERT other than CISA had issued an advisory
- 7. F4 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: Body paragraph 'Distribution status' (line 183): the sentence was rewritten this fire but still says 'only'. Ubuntu's page (https://ubuntu.com/security/CVE-2026-99362, Last updated 10 December 2026) lists fixed 24.04 LTS noble kernels too:… | applied: nfs2root body: "lists a fixed generic linux kernel for 26.04 LTS and 26.10 only"
- 8. F3 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: The page's rows for those exact package names on 24.04 LTS noble read 'linux-aws | 24.04 LTS noble | Vulnerable', 'linux-azure-fde | 24.04 LTS noble | Vulnerable', 'linux-oracle | 24.04 LTS noble | Vulnerable' and 'linux-gcp | 24.04 LTS no… | applied: nfs2root section: package names carry the -7.0 suffix the Ubuntu page uses for the fixed 24.04 rows
- 13. F3 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root: (low confidence) (pre-existing) The cached EUVD record read this fire (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130020) shows 'dateUpdated: Dec 8, 2026, 12:59:40 PM', not 2026-11-28; text this fire did not change, and… | applied: nfs2root: the "last updated on 2026-11-28" clause is dropped; the EUVD record shows dateUpdated 8 Dec and carries the four versions
- 23. F3 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: The PSIRT page's field is 'Known Exploited' with the value 'No' (read through WebFetch: "Known Exploited" = No), which is absence of known exploitation, not a statement that the flaw is not exploited; the body carries the field correctly.… | applied: FortiWeb summary: "lists it as not known to be exploited", "may allow a remote unauthenticated attacker"
- 24. F3 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: NCSC-CH post 13337 (read in full through the ncsc-csh recipe) says only 'The affected ranges begin at the CVE-2025-64446 fixed builds' and, in its summary, 'the actively exploited CVE-2025-64446'; it never describes CVE-2025-64446 as a pat… | applied: FortiWeb body: "path traversal" dropped from the NCSC-CH-cited clause
- 25. F18 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: The single action bundles the versioned upgrade with the stopgap hardening (Defender takeaway) and the administrator and configuration audit (Detection line, sourced from NCSC-CH's post-upgrade review), which the body already states. Keep… | applied: FortiWeb actions[0] is the versioned upgrade only
- 26. F11 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path: Summary, body and sourcing_note describe the entry's own citation list ('no page cited here', 'no source of its own here') instead of stating what the sources say; say 'neither Fortinet nor NCSC-CH describes an attack'. | applied: FortiWeb summary, body and sourcing_note state what the two sources say instead of describing the citation list

## Notes from the main agent

- Xerox XRX26-016 v7 (updated 2026-11-13) was added this fire as a source and is cached (`fetch_source.py pdf`); it keeps the Fiery target dates, the remediated AltaLink and VersaLink rows, the mitigated WorkCentre and AltaLink C80xx/B80xx rows and the not-impacted list of v6.
- Fortinet PSIRT FG-IR-26-280 ("Known Exploited" = No) is readable only through WebFetch; the cached extract drops that panel.
- Iteration 2's fixes dropped three clauses rather than rewording them: the DGFiP "ministry's August count" aside, the nfs2root "last updated on 2026-11-28" clause and the N-able "N-able does not say a later hotfix fixes it" hedge. Check that nothing else in those entries still leans on them.
- The N-able check of the Legacy API stays in the Defender takeaway only, scoped to a server not yet upgraded; Field Effect (page dated 2026-11-09, updated 2026-11-16) says Hotfix 3 removes it.

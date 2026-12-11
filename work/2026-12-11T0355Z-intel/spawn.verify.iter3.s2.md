# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-11T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-11T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-11T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-11T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-11T0355Z-intel --diff --out work/2026-12-11T0355Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md (update, fields body, headline, sources, summary, title)
  - entries/2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693.md (update, fields body, cves, evidence, sources, summary)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields body, evidence, sources, sourcing_note, summary, techniques)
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

- 1. F3 2026-08-15/france-dgfip-tax-authority-credential-intrusion: The iteration-1 fix added 'the ministry's August count of 678,000' inside a clause whose only citation is The Register. The Register page (read fresh) carries the 2 million claim, the MFA-bypass claim and the retained-access claim, and nev… | applied: DGFiP: the aside "against the ministry's August count of 678,000" is dropped from the Register-cited clause; the count stays where the ministry page carries it
- 2. F3 2026-08-15/france-dgfip-tax-authority-credential-intrusion: The CNIL page says 'le serveur professionnel des données cadastrales' and never uses the abbreviation SPDC (grep of the cached body and raw page finds no 'SPDC'); the abbreviation appears only on the Silicon.fr page. Low severity: drop '(S… | applied: DGFiP: "(SPDC)" removed from the CNIL-cited clause and introduced in the Silicon.fr clause that uses it
- 6. F16 2026-08-15/france-dgfip-tax-authority-credential-intrusion: (low confidence) The entry stays 'high' with its underlying event 119 days old, a French single-victim breach with no Swiss nexus, and this fire's delta is a regulator's list of control failures with no new technique or actor and no decisi… | declined: priority is unchanged by this fire's record, the entry tracks the wider ZeroBytes thread and the regulator's 2026-12-10 formal notice is a new development on it; calibration belongs to the monthly audit
- 12. F3 2026-12-11/contracon-ransomware-affiliate-server-holds-fortigate-admin: The absence claim is wrong as written. SOCRadar (https://socradar.io/blog/contracon-ransomware-the-gentlemen-krybit/) names CVE-2024-55591 and CVE-2025-24472, the FortiOS flaws Forescout's cited report covers: 'Matching account naming conv… | applied: Contracon Exposure: SOCRadar names no access-path vulnerability, cites CVE-2024-55591 and CVE-2025-24472 only for the 2025 Mora_001 campaign (passage re-read in the cached page), cited
- 21. F13 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: The record summary ties CISA's flag to Bitdefender's and Huntress's reports. The KEV feed record carries only knownRansomwareCampaignUse: "Known", CISA's alert of 2026-12-10 has no ransomware text and no Bitdefender mention, Bitdefender's… | applied: NemesIIS record summary and section: CISA does not say what the ransomware flag rests on
- 22. F13 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: 'behind the flag' asserts that Bitdefender's telemetry is what CISA's known-ransomware flag stands on. The cited Bitdefender advisory says only 'we saw multiple attempted ransomware deployments on IIS servers, including ransomware detected… | applied: NemesIIS section: "the public reports of ransomware attempts are vendor telemetry"

## Notes from the main agent

- Xerox XRX26-016 v7 (updated 2026-11-13) was added this fire as a source and is cached (`fetch_source.py pdf`); it keeps the Fiery target dates, the remediated AltaLink and VersaLink rows, the mitigated WorkCentre and AltaLink C80xx/B80xx rows and the not-impacted list of v6.
- Fortinet PSIRT FG-IR-26-280 ("Known Exploited" = No) is readable only through WebFetch; the cached extract drops that panel.
- Iteration 2's fixes dropped three clauses rather than rewording them: the DGFiP "ministry's August count" aside, the nfs2root "last updated on 2026-11-28" clause and the N-able "N-able does not say a later hotfix fixes it" hedge. Check that nothing else in those entries still leans on them.
- The N-able check of the Legacy API stays in the Defender takeaway only, scoped to a server not yet upgraded; Field Effect (page dated 2026-11-09, updated 2026-11-16) says Hotfix 3 removes it.

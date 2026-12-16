# Brief verify.iter4.s1: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-16T0355Z-intel/scope.iter4.s1.yaml. Write verification.iter4.s1.claims.yaml, verification.iter4.s1.findings.yaml and verification.iter4.s1.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter4.s1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-16T0355Z-intel --diff --out work/2026-12-16T0355Z-intel/verify.iter4.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce.md (update, fields actions, body, cves, evidence, headline, immediate_action, priority, sources, sourcing_note, summary, tags, techniques, title, verification)
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md (update, fields body, evidence, sources, sourcing_note, summary)
- Run record: runs/2026-12-16/2026-12-16T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 3, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 3.
- Gate result (check_run.py 2026-12-16T0355Z-intel --pre-verify at 2026-12-16T05:47:57Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-146593), so the verifier checks these by hand
  - PASS citation-cve: 22 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 105 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 160 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 13 page(s) mark none; 5 not in the cache
  - summary: 76 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-16T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-16T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-16T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F3 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce: Body paragraph 1 states the impact flat. Broadcom advisory 39626 section 3h says: "A malicious actor with local administrative privileges on a virtual machine may exploit this issue to execute code as the virtual machine's VMX process runn… | applied: vCenter body: CVE-2026-123912 "may let an administrator inside a virtual machine execute code as the VMX process" (headline, summary and actions[2] already hedged).
- 2. F3 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce: Section 2026-12-16T04:42:42Z cites the 8.0 U3m release notes (https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/release-notes/vcenter-server-update-and-patch-release-notes/vsphere-vcenter-server-80u3m-release-notes.html),… | applied: vCenter section: the 8.0 U3m notes "only CVE-2026-123890", no adjective the cited page lacks.
- 3. F3 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical: (low confidence) the cited feed (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) now reads catalogVersion '2026.12.15', dateReleased '2026-12-15T17:48:53Z', so the page no longer shows the 2026-12-11 re… | applied: NetScaler summary, body clause and KEV source label re-anchored on the 2026-12-15 release (cisa-kev read: the four CVEs are not in KEV).

## Notes from the main agent

- The CISA KEV feed now reads catalogue 2026.12.15 (released 2026-12-15): CVE-2026-141110 to -141113 are not in it, CVE-2026-20316 has dateAdded 2026-07-29 and CVE-2026-123890 2026-11-20. The NetScaler entry's KEV clause and source label are re-anchored on the 2026-12-15 release; the FMC entry carries a second source record for the same feed dated 2026-07-29 for its CVE-2026-20316 clause.
- The Schneider CSAF ICSA-26-349-03 gives initial_release_date 2026-12-08 and the CISA republication 2026-12-15; the Brotli entry's label says so. The ONLYOFFICE EUVD page prints "updated Dec 16, 2026" and "Exploited since Dec 15, 2026"; the entry anchors on the 2026-12-16 update.
- The DrayTek NCSC Ireland PDF prints "CVSS Score 1:10" and the CNA record (VulDB) gives 10 CRITICAL; the entry keeps cvss null by design and says the field reads "1:10".
- Declined with rebuttals in remediation.iter3.txt: the flat "lets" in the FMC summary (exploitation confirmed by Talos and CISA), the pre-existing FMC advisory label convention (left for the audit), and the 2026-11-26 Java4shell section (a dated snapshot).
- verify_in_this_iteration: confirm the three sourcing notes (DrayTek, FortiWeb, TYPO3) read as provenance only, and that the new TYPO3 Detection tokens and the Bedag ransom clause hold on their pages.

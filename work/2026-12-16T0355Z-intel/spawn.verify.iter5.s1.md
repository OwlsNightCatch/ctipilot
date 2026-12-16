# Brief verify.iter5.s1: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-16T0355Z-intel/scope.iter5.s1.yaml. Write verification.iter5.s1.claims.yaml, verification.iter5.s1.findings.yaml and verification.iter5.s1.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter5.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md
  - entries/2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves.md
- Run record: runs/2026-12-16/2026-12-16T0355Z-intel.md is yours only for the deltas on it and the note lines changed since iteration 4, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 4.
- Gate result (check_run.py 2026-12-16T0355Z-intel --pre-verify at 2026-12-16T05:58:26Z):
  - PASS quote-literal: 20 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-146593), so the verifier checks these by hand
  - PASS citation-cve: 22 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 3 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 106 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 160 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 17 source date(s) match the publication date their page marks; 13 page(s) mark none; 5 not in the cache
  - summary: 76 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-16T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-16T0355Z-intel/verification.iter4*.findings.yaml and work/2026-12-16T0355Z-intel/remediation.iter4.txt (check each fix first).

## Deltas

Iteration 4 findings on this brief's entries, numbered as in remediation.iter4.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 6. F3 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves: (low confidence) Oracle's risk matrix (https://www.oracle.com/security-alerts/cspudec2026.html) reads the BI row as 'CVE-2026-127566 | Oracle Business Intelligence Enterprise Edition | BI Platform Security | TLS | Yes | 9.1', while the ASA… | applied: Oracle: the BI Enterprise Edition row is named BI Platform Security, only ASAP and Network Analytics Data Director are labelled Security.

## Notes from the main agent

- The Cisco advisory cisco-sa-oct2026-node-js-Jj3SQ19u is at version 1.17 (2026-12-09) and its table reads Secure Workload 4.1.x (Feb 2027); the Brotli summary no longer states a Secure Workload version, and the dated 2026-10-27 and 2026-11-29 sections keep the figures of those dates.
- The DrayTek repository README names the Vigor2962 4.4.6.3 firmware as the PoC's reference target and tells users to use a fresh emulation image for repeated rounds; the entry now says the reference target.
- TYPO3: SA-2026-040 gives the Development-context impact and the backend administrator prerequisite (now in the entry), and references[] lists the November TYPO3 entry (a different CVE, CVE-2026-125160, no clause).
- Declined with rebuttals in remediation.iter4.txt: the Java4shell 2026-11-26 section (third time), and the FMC 2026-09-16 label on the revision-table clause.
- verify_in_this_iteration: confirm the Trellix SSVC "as of 2026-12-15" anchors and that no process statement ("not read") remains in this fire's sourcing notes.

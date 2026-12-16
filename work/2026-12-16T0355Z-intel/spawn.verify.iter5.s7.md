# Brief verify.iter5.s7: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-16T0355Z-intel/scope.iter5.s7.yaml. Write verification.iter5.s7.claims.yaml, verification.iter5.s7.findings.yaml and verification.iter5.s7.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter5.s7` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-16T0355Z-intel --diff --out work/2026-12-16T0355Z-intel/verify.iter5.s7.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution.md (update, fields actions, body, cves, headline, priority, sourcing_note, summary)
- Run record: runs/2026-12-16/2026-12-16T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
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

- 8. F14 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution: the TeamViewer bulletin (https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/) names TeamViewer DEX, Frontline and Engage under '5. Products not affected' with no fixed build, and it states no affected rang… | applied: TeamViewer summary: "lists fixed builds per client and platform, including 15.84.7 on desktop".
- 13. F3 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912: (low confidence) The README bounds the demonstration: "The PoC in this repository uses the DrayTek Vigor2962 firmware version 4.4.6.3 as the reference target", "use a fresh emulation image for repeated rounds", and "The stack addresses mus… | applied: DrayTek summary and body: the proof of concept uses the Vigor2962 4.4.6.3 firmware as its reference target (README), "working" dropped.

## Notes from the main agent

- The Cisco advisory cisco-sa-oct2026-node-js-Jj3SQ19u is at version 1.17 (2026-12-09) and its table reads Secure Workload 4.1.x (Feb 2027); the Brotli summary no longer states a Secure Workload version, and the dated 2026-10-27 and 2026-11-29 sections keep the figures of those dates.
- The DrayTek repository README names the Vigor2962 4.4.6.3 firmware as the PoC's reference target and tells users to use a fresh emulation image for repeated rounds; the entry now says the reference target.
- TYPO3: SA-2026-040 gives the Development-context impact and the backend administrator prerequisite (now in the entry), and references[] lists the November TYPO3 entry (a different CVE, CVE-2026-125160, no clause).
- Declined with rebuttals in remediation.iter4.txt: the Java4shell 2026-11-26 section (third time), and the FMC 2026-09-16 label on the revision-table clause.
- verify_in_this_iteration: confirm the Trellix SSVC "as of 2026-12-15" anchors and that no process statement ("not read") remains in this fire's sourcing notes.

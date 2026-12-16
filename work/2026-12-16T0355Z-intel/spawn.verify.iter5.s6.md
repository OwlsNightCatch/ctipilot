# Brief verify.iter5.s6: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-16T0355Z-intel/scope.iter5.s6.yaml. Write verification.iter5.s6.claims.yaml, verification.iter5.s6.findings.yaml and verification.iter5.s6.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter5.s6` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-16T0355Z-intel --diff --out work/2026-12-16T0355Z-intel/verify.iter5.s6.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix.md (update, fields actions, body, evidence, sources, summary, techniques)
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (update, fields body, cves, sources)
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

- 7. F11 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce: Advisory, unchanged from iteration 3 (finding 19): the section lost the sentence, but the locked 2026-11-26 updates[] record still summarises it ('with fixes for AirWave and Orchestrator, a ClearPass fix expected on 2026-12-01'), so record… | declined: Third pass on the same advisory item: the 2026-11-26 section is a dated snapshot of the bulletin's first revision and the new section carries revision 2; no archived Revision 1 copy supports restoring the sentence.
- 10. F3 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: (low confidence) The facts of the clause hold (revision table: 2.0 to 2.2 2026-JUL-31, 2.3 and 2.4 2026-AUG-05), but the label added in this fire, 2026-09-16, is the page's Last Updated date; the page prints "First Published: 2026 March 4"… | declined: The 2026-09-16 label is the revision the clause reads (the table's latest row and the page's Last Updated), matching the entry's existing source record for that revision; the whole label convention of this advisory is left for the audit wi…
- 11. F3 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: (low confidence) Sophos states the route: "moved laterally into critical domain infrastructure via multiple administrative accounts the threat actors had likely compromised". What it could not establish is whether the implant or the tunnel… | applied: FMC takeaway: administrative accounts Sophos believes were compromised, with no telemetry showing whether the implant or the tunnel enabled it.
- 12. F18 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: (low confidence) The first sentence of this action is the bounded compromise check on named systems with a named artifact and is correct (hedge now matches Cisco: "may have been exploited"). The added second sentence restates the Defender… | applied: FMC action: dropped the second sentence that restated the takeaway.

## Notes from the main agent

- The Cisco advisory cisco-sa-oct2026-node-js-Jj3SQ19u is at version 1.17 (2026-12-09) and its table reads Secure Workload 4.1.x (Feb 2027); the Brotli summary no longer states a Secure Workload version, and the dated 2026-10-27 and 2026-11-29 sections keep the figures of those dates.
- The DrayTek repository README names the Vigor2962 4.4.6.3 firmware as the PoC's reference target and tells users to use a fresh emulation image for repeated rounds; the entry now says the reference target.
- TYPO3: SA-2026-040 gives the Development-context impact and the backend administrator prerequisite (now in the entry), and references[] lists the November TYPO3 entry (a different CVE, CVE-2026-125160, no clause).
- Declined with rebuttals in remediation.iter4.txt: the Java4shell 2026-11-26 section (third time), and the FMC 2026-09-16 label on the revision-table clause.
- verify_in_this_iteration: confirm the Trellix SSVC "as of 2026-12-15" anchors and that no process statement ("not read") remains in this fire's sourcing notes.

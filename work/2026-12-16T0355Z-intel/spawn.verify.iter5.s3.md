# Brief verify.iter5.s3: cold-reader verification, iteration 5, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-16T0355Z-intel
- Iteration: 5, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-16T0355Z-intel/scope.iter5.s3.yaml. Write verification.iter5.s3.claims.yaml, verification.iter5.s3.findings.yaml and verification.iter5.s3.notes.yaml under work/2026-12-16T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-16T0355Z-intel iter5.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-16T0355Z-intel --diff --out work/2026-12-16T0355Z-intel/verify.iter5.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path.md (update, fields actions, body, cves, evidence, sources, sourcing_note, summary, tags, techniques)
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md (update, fields body, evidence, sources, sourcing_note, summary)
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

- 2. F8 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure: SA-2026-040 (https://news.typo3.com/security/advisory/typo3-core-sa-2026-040) gives the prerequisite and the impact the body drops: 'In this context, all backend administrators are treated as system maintainers, and the sudo mode verificat… | applied: TYPO3 SA-2026-040 clause now carries the Development-context impact and the backend administrator prerequisite, cited to SA-2026-040.
- 3. F8 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure: (low confidence) SA-2026-054 (https://news.typo3.com/security/advisory/typo3-ext-sa-2026-054) says the PHP file generator 'writes the request URI, response header values and the page content into the generated PHP cache files', so every ca… | applied: TYPO3 Detection names the cache files whose request-URI-derived content holds PHP code instead of "PHP code inside the cache files".
- 4. F8 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure: (low confidence) The store holds 2026-11-18/typo3-core-security-releases-2026-11-17-installer-chain, whose summary says 'TYPO3 states that SA-029, a Medium information disclosure in the Form Framework ... is known to be actively exploited'… | partial: TYPO3 references[] now lists the earlier TYPO3 entry; no clause added about the November flaw (a different CVE and advisory, nothing in this finding depends on it).
- 5. F11 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure: The reader-facing sourcing_note refers to 'this finding', the same self-reference as 'this entry' (workflow wording). Prefer 'The same release carries further core advisories (SA-2026-037 to 039 and 041 to 044) on other components.' | applied: TYPO3 sourcing_note: dropped the sentence about the other core advisories.

## Notes from the main agent

- The Cisco advisory cisco-sa-oct2026-node-js-Jj3SQ19u is at version 1.17 (2026-12-09) and its table reads Secure Workload 4.1.x (Feb 2027); the Brotli summary no longer states a Secure Workload version, and the dated 2026-10-27 and 2026-11-29 sections keep the figures of those dates.
- The DrayTek repository README names the Vigor2962 4.4.6.3 firmware as the PoC's reference target and tells users to use a fresh emulation image for repeated rounds; the entry now says the reference target.
- TYPO3: SA-2026-040 gives the Development-context impact and the backend administrator prerequisite (now in the entry), and references[] lists the November TYPO3 entry (a different CVE, CVE-2026-125160, no clause).
- Declined with rebuttals in remediation.iter4.txt: the Java4shell 2026-11-26 section (third time), and the FMC 2026-09-16 label on the revision-table clause.
- verify_in_this_iteration: confirm the Trellix SSVC "as of 2026-12-15" anchors and that no process statement ("not read") remains in this fire's sourcing notes.

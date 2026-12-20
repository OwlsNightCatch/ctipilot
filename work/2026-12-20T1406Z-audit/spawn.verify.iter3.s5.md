# Brief verify.iter3.s5: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T1406Z-audit
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T1406Z-audit/scope.iter3.s5.yaml. Write verification.iter3.s5.claims.yaml, verification.iter3.s5.findings.yaml and verification.iter3.s5.notes.yaml under work/2026-12-20T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-20T1406Z-audit iter3.s5` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-20T1406Z-audit --diff --out work/2026-12-20T1406Z-audit/verify.iter3.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix.md (correction, fields body, evidence, headline, sources, summary, title)
  - entries/2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws.md (correction, fields body, sources, sourcing_note)
  - entries/2026-11-22/monai-label-path-traversal-zero-day-found-by-cairn-ai-agents.md (update, fields actions, body, headline, sources, summary)
  - entries/2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical.md (update, fields actions, body, cves, evidence, headline, sources, sourcing_note, summary, title, verification)
  - entries/2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure.md (correction, fields body)
  - entries/2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap.md (update, fields body)
- Run record: runs/2026-12-20/2026-12-20T1406Z-audit.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Audit report: docs/audits/2026-12-20-quality-audit.md belongs to shard s1. Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-20T1406Z-audit --pre-verify at 2026-12-20T17:40:28Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 27 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 261 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 1 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 145 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 26 page(s) mark none; 6 not in the cache
  - summary: 79 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-20T1406Z-audit <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-20T1406Z-audit/verification.iter2*.findings.yaml and work/2026-12-20T1406Z-audit/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 23. F3 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: VulnCheck: "it's likely the only time the target will be exploitable is shortly after boot, *or* on systems that aren’t commonly interacted with or directly authenticated to the web UI." "Nobody logs into" drops the hedge "commonly" and st… | applied: 'appliances nobody logs into' replaced by 'appliances rarely used or logged into' in the record summary, main analysis and section
- 24. F3 2026-08-04/cve-2026-20079-cisco-secure-fmc-auth-bypass-root-hotfix: Same clause as the section: VulnCheck's second arm is "on systems that aren’t commonly interacted with or directly authenticated to the web UI", not appliances nobody logs into. Align the record summary with the corrected section wording. | applied: same as 23
- 35. F11 2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws: 'that release' has no antecedent now that the sentence no longer names the October release (the replaced text read 'the item the October release left open'); the only release in the sentence is 'The release' that fixes the flaw, so the cla… | applied: 'left open by the October emergency release'
- 48. F3 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical: (low confidence) The title says Trellix ties the exploited zero-day to no CVE, but the advisory (https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/) reads: 'additional security measures designed to fully remediate CVE… | applied: title now 'Trellix confirms an exploited zero-day but not which CVE'
- 54. F11 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure: The corrected body and Exposure line now carry SA-2026-035's unauthenticated file deletion when the form has an upload field ('the attacker can delete files and folders in the file storage, up to the storage root. No authentication is need… | applied: Defender takeaway adds a check of the file storage for deleted files where a form has an upload field; record summary restated

## Notes from the main agent

- N-able 33 (2026-11-10): the twelve N-able CNA records added this pass (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126961 to 126972, CVE-2026-129276 to 129287) are JSON API records cached in this fire's body cache; each carries `datePublished` Nov 17, 2026 and its `description`, which is the source for the cves[] affected and auth values of those ids.
- Barracuda (2026-12-17): the indicator table the Detection line points to sits on the advisory page under "Updated December 18, 2026 ... Indicators of compromise (IOCs) have been added"; the page's own date stays 2026-12-16.
- VMSA (2026-11-25): the VCF 5.x (KB344935) and Telco (KB467817) vCenter rows are in VMSA-2026-0012's response matrix on Broadcom 39937 (cached).
- Gunra (2026-08-11): the system-directory purpose ("To avoid dedicating encryption resources to non-critical files"), ChaCha20 + RSA-4096 and the Leveraged Tools table (AnyDesk, 7-Zip, RClone, FileZilla) are on the joint advisory AA26-222A (cached).
- F5 iControl (2026-05-17): the 2026-12-17 section was restored to its original wording on purpose; the 2026-12-20 correction states the current EUVD reading and supersedes it.

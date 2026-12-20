# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T1406Z-audit
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T1406Z-audit/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-20T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-20T1406Z-audit iter3.s1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-20T1406Z-audit --diff --out work/2026-12-20T1406Z-audit/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-09-08/stylesmuggler-cve-2026-75650-magento-adobe-commerce-rce.md (correction, fields actions, body, cves, immediate_action, references, summary)
  - entries/2026-11-25/greynoise-gt13-check-point-management-servers.md (correction, fields headline, summary, body)
  - entries/2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve.md (improvement internal, fields body)
  - entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md (correction, fields body, headline, sources, sourcing_note, summary)
  - entries/2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms.md (improvement internal, fields sources, sourcing_note, body)
  - entries/2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering.md (improvement, fields actions, body, cves, priority, sources)
- Run record: runs/2026-12-20/2026-12-20T1406Z-audit.md is yours only for the deltas on it and the note lines changed since iteration 2, listed below. No whole-run checks (19, 20) in a post-fix pass: the first and confirmation passes run them.
  - No note line changed since iteration 2.
- Audit report: docs/audits/2026-12-20-quality-audit.md (yours: every checkable claim it makes about entries, records, findings files and state holds on disk, its counts match the generated facts line, check 19)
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

- 1. F18 2026-09-08/stylesmuggler-cve-2026-75650-magento-adobe-commerce-rce: The correction moved immediate_action and the Defender takeaway to the VULN-39341 hotfix plus APSB26-153 because Sansec's page says 'Applying the StyleSmuggler hotfix alone does not stop it' (Blockstrap, CVE-2026-103849). actions[0] still… | applied: actions[0] adds the APSB26-153 update (Blockstrap, CVE-2026-103849) beside the VULN-39341 hotfix
- 2. F4 docs/audits/2026-12-20-quality-audit.md: Sections 2 and 3 of the same report (and the run record's Truth passes line) say 17 entries were brought back and 16 of them were non-clean; Rejetto (2026-07-13) is clean in truth-TA..TF. grep of entries/2026-0[789]-* for run_id 2026-12-13… | applied: report section 9 item 2 now says sixteen of the 17 entries were non-clean
- 3. F4 docs/audits/2026-12-20-quality-audit.md: On disk the window now holds high 9 / notable 14 (python read of entries with discovered_at in the window, and window_review.py --since 2026-12-13T14:06Z --now 2026-12-20T16:04Z prints 'critical 3 high 9 notable 14 routine 6; high share 28… | applied: report section 5 item 5 counts corrected to critical 3, high 9, notable 14, routine 6, high share 28%, Keycloak named as re-graded by this fire's improvement and included in the re-grade
- 4. F3 2026-09-08/stylesmuggler-cve-2026-75650-magento-adobe-commerce-rce: (low confidence) The page prints 'Last updated: September 14, 2026, 17:00 UTC', but its JSON-LD dateModified and article:modified_time read 2026-10-15T15:42:55Z and it carries the 'October 13, 2026' Blockstrap note, so the printed label is… | applied: Sansec page date now 'as read on 2026-12-20' instead of the printed label
- 5. F3 2026-09-08/stylesmuggler-cve-2026-75650-magento-adobe-commerce-rce: (low confidence) Same label problem inside the section: a page 'last updated 2026-09-14' cannot add the Blockstrap note the next sentence reports (fixed 'October 13, 2026'); the page's metadata modified date is 2026-10-15T15:42:55Z. State… | applied: same as 4 in the 2026-12-20 section
- 6. F3 2026-09-08/stylesmuggler-cve-2026-75650-magento-adobe-commerce-rce: (low confidence) The cited Sansec page says StyleSmuggler 'injects malicious code into Magento's template system' and 'it can evade existing safeguards'; 'template filter' appears only on The Hacker News page, as Disrex's remark about the… | applied: 'template filter' replaced by 'template system'
- 7. F3 2026-09-08/stylesmuggler-cve-2026-75650-magento-adobe-commerce-rce: (low confidence) Sansec heads the passage 'A different post-exploitation toolkit' and writes 'A store compromised on September 9 had a different approach'; its IOC list labels the same day '# September 9 chain, var/report and log poisoning… | applied: 'through a different chain' replaced by 'with a different post-exploitation toolkit' in the body
- 8. F3 2026-09-08/stylesmuggler-cve-2026-75650-magento-adobe-commerce-rce: (low confidence) Record summary repeats the body's wording; Sansec's heading is 'A different post-exploitation toolkit' (see the finding on the body clause). Say 'with a different post-exploitation toolkit'. | applied: same wording in the record summary
- 26. F8 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering: The Red Hat page this fire added for CVE-2026-114461 (https://access.redhat.com/security/cve/CVE-2026-114461) puts the flaw in "the WebAuthn Passwordless Authenticator component of Keycloak" (a different precondition from brokering), rates… | applied: cves row for CVE-2026-114461 carries the WebAuthn passwordless condition and Red Hat fixed builds; Exposure, actions[0], section and record summary widened

## Notes from the main agent

- N-able 33 (2026-11-10): the twelve N-able CNA records added this pass (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126961 to 126972, CVE-2026-129276 to 129287) are JSON API records cached in this fire's body cache; each carries `datePublished` Nov 17, 2026 and its `description`, which is the source for the cves[] affected and auth values of those ids.
- Barracuda (2026-12-17): the indicator table the Detection line points to sits on the advisory page under "Updated December 18, 2026 ... Indicators of compromise (IOCs) have been added"; the page's own date stays 2026-12-16.
- VMSA (2026-11-25): the VCF 5.x (KB344935) and Telco (KB467817) vCenter rows are in VMSA-2026-0012's response matrix on Broadcom 39937 (cached).
- Gunra (2026-08-11): the system-directory purpose ("To avoid dedicating encryption resources to non-critical files"), ChaCha20 + RSA-4096 and the Leveraged Tools table (AnyDesk, 7-Zip, RClone, FileZilla) are on the joint advisory AA26-222A (cached).
- F5 iControl (2026-05-17): the 2026-12-17 section was restored to its original wording on purpose; the 2026-12-20 correction states the current EUVD reading and supersedes it.

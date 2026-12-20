# Brief verify.iter3.s3: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T1406Z-audit
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T1406Z-audit/scope.iter3.s3.yaml. Write verification.iter3.s3.claims.yaml, verification.iter3.s3.findings.yaml and verification.iter3.s3.notes.yaml under work/2026-12-20T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-20T1406Z-audit iter3.s3` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-20T1406Z-audit --diff --out work/2026-12-20T1406Z-audit/verify.iter3.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a.md (correction, fields actions, body)
  - entries/2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725.md (correction, fields actions, body, cves, sectors, sources, summary, techniques)
  - entries/2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass.md (correction, fields body, headline, title)
  - entries/2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass.md (correction, fields actions, body, cves, headline, immediate_action, sources, summary, title)
  - entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md (correction, fields actions, body, sources, summary)
  - entries/2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912.md (correction, fields body, cves, evidence, headline, sources, sourcing_note, summary, tags, techniques, title)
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

- 22. F3 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a: The cited CISA alert (https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog) says only "CISA has added 22 new vulnerabilities to its Known Exploited Vulnerabilities (KEV) Catalog, based on… | applied: actions[1] names the EUVD record as the source of the 2026-12-16 start (the day CISA listed the flaw)
- 27. F11 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a: This fire rewrote the body of the 2026-12-17 Update section to the new date but left that update's record summary at 2026-11-23, so one changelog entry states two dates, and the new correction then describes a statement the earlier section… | applied: 2026-12-17 section restored to its original wording (EUVD updated 2026-12-16, exploited since 2026-11-23); the correction supersedes it
- 31. F3 2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass: (low confidence) The cited JFrog page gives CVE-2026-66384 only as 'Medium | ... | <7.146.35; 7.161.0 -> 7.161.16 | 12 Aug 2026 | 12 Aug 2026' (Date Published / Date Updated) and its fix table (7.146.35, 7.161.16); it prints no patch-relea… | applied: 'patched 12 August' replaced by 'advisory published 12 August'
- 46. F11 2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass: (low confidence) The earlier residential/university wording was removed from the 2026-08-11 section in this same correction, so "stated earlier" points at text no longer in the entry. State only Calif's current explanation. | applied: 'without the residential and university split stated earlier' dropped
- 52. F3 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws: The citation label is the page's last-revision date. The page prints 'Publish Time: 2026-11-19 15:47:17 UTC+8' (Last Updated 2026-12-11, revision 7), and the entry's other three citations of this page are labelled 2026-11-19. A page revise… | applied: Synology citation relabelled 2026-11-19 (publication date)
- 53. F3 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws: Same label defect in the Correction section: the page's publication date is 2026-11-19 ('Publish Time: 2026-11-19 15:47:17 UTC+8'); 2026-12-11 is its revision 7, which the prose already names. Label the citation 2026-11-19. | applied: second citation relabelled; duplicate 2026-12-11 sources[] record removed
- 62. F14 2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725: Huntress writes 'a half-dozen incidents at unrelated organizations ... that were so mechanically similar that by the latest case we could predict the next artifact', and 'Not every victim experienced all seven beats' (itsecurityguru: 'a si… | applied: 'mechanically similar'
- 64. F11 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912: After the correction the title, headline and summary no longer assert code execution (NCSC Ireland and EUVD-2026-156454 say only 'stack-based buffer overflow ... The attack may be launched remotely'); the theme tag rce still does, and code… | applied: tag rce dropped

## Notes from the main agent

- N-able 33 (2026-11-10): the twelve N-able CNA records added this pass (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126961 to 126972, CVE-2026-129276 to 129287) are JSON API records cached in this fire's body cache; each carries `datePublished` Nov 17, 2026 and its `description`, which is the source for the cves[] affected and auth values of those ids.
- Barracuda (2026-12-17): the indicator table the Detection line points to sits on the advisory page under "Updated December 18, 2026 ... Indicators of compromise (IOCs) have been added"; the page's own date stays 2026-12-16.
- VMSA (2026-11-25): the VCF 5.x (KB344935) and Telco (KB467817) vCenter rows are in VMSA-2026-0012's response matrix on Broadcom 39937 (cached).
- Gunra (2026-08-11): the system-directory purpose ("To avoid dedicating encryption resources to non-critical files"), ChaCha20 + RSA-4096 and the Leveraged Tools table (AnyDesk, 7-Zip, RClone, FileZilla) are on the joint advisory AA26-222A (cached).
- F5 iControl (2026-05-17): the 2026-12-17 section was restored to its original wording on purpose; the 2026-12-20 correction states the current EUVD reading and supersedes it.

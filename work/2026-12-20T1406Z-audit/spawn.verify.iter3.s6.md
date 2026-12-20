# Brief verify.iter3.s6: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T1406Z-audit
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T1406Z-audit/scope.iter3.s6.yaml. Write verification.iter3.s6.claims.yaml, verification.iter3.s6.findings.yaml and verification.iter3.s6.notes.yaml under work/2026-12-20T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-20T1406Z-audit iter3.s6` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities.md
  - entries/2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-20T1406Z-audit --diff --out work/2026-12-20T1406Z-audit/verify.iter3.s6.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-07-09/unk-masstraction-roundcube-edge-exploitation.md (correction, fields actions, body, headline, regions, sectors, summary)
  - entries/2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow.md (correction internal, fields sources, evidence, body)
  - entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md (update, fields sources, techniques, body)
  - entries/2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo.md (improvement, fields body)
  - entries/2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after.md (improvement internal, fields body)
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

- 20. F3 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse: (low confidence) Okta (https://www.okta.com/blog/threat-intelligence/agentic-attacks-target/) says 'We assess that this activity was almost certainly conducted using pentest2browser' of the account reconnaissance, and of the compromise onl… | applied: record summary: reconnaissance almost certainly pentest2browser, tenant compromise very likely linked
- 40. F14 2026-07-09/unk-masstraction-roundcube-edge-exploitation: (low confidence) New wording written to replace the removed deployment claim. Proofpoint says the targeted departments "were all running versions of Roundcube vulnerable to the n-day vulnerabilities"; patched instances are not affected, an… | applied: 'any exposed unpatched Roundcube instance'
- 45. F11 2026-07-09/unk-masstraction-roundcube-edge-exploitation: (low confidence) The correction says the premise that Roundcube is widely deployed in European academic and public-sector mail rested on no cited page, and Proofpoint names only US and Canadian university departments. The first action and… | applied: actions[0] drops 'public-sector'; sectors now [education, technology]
- 59. F3 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities: (low confidence) The page says 'Zudem wurde unser Mailserver angegriffen. Der Server wurde überwacht, darum sind nur wenige E-Mails abgeflossen. Es sind jedoch Kontaktinformationen von Mitarbeitenden der Abacus und ihrer Vertriebspartner e… | applied: summary and Exposure: mail server attacked and contact information taken, without saying it was taken from the server

## Notes from the main agent

- N-able 33 (2026-11-10): the twelve N-able CNA records added this pass (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126961 to 126972, CVE-2026-129276 to 129287) are JSON API records cached in this fire's body cache; each carries `datePublished` Nov 17, 2026 and its `description`, which is the source for the cves[] affected and auth values of those ids.
- Barracuda (2026-12-17): the indicator table the Detection line points to sits on the advisory page under "Updated December 18, 2026 ... Indicators of compromise (IOCs) have been added"; the page's own date stays 2026-12-16.
- VMSA (2026-11-25): the VCF 5.x (KB344935) and Telco (KB467817) vCenter rows are in VMSA-2026-0012's response matrix on Broadcom 39937 (cached).
- Gunra (2026-08-11): the system-directory purpose ("To avoid dedicating encryption resources to non-critical files"), ChaCha20 + RSA-4096 and the Leveraged Tools table (AnyDesk, 7-Zip, RClone, FileZilla) are on the joint advisory AA26-222A (cached).
- F5 iControl (2026-05-17): the 2026-12-17 section was restored to its original wording on purpose; the 2026-12-20 correction states the current EUVD reading and supersedes it.

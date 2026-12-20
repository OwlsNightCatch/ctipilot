# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T1406Z-audit
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T1406Z-audit/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-20T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-20T1406Z-audit iter3.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-20T1406Z-audit --diff --out work/2026-12-20T1406Z-audit/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce.md (correction, fields body, sectors)
  - entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md (correction, fields body, entities)
  - entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md (update, fields actions, body, cves, headline, sources, summary, title)
  - entries/2026-11-11/vates-xen-orchestra-vsa-2026-062-auth-bypass-exploited.md (correction, fields body, cves, headline, priority, sourcing_note, summary, title)
  - entries/2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania.md (improvement, fields sources, sourcing_note, summary, body)
  - entries/2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack.md (correction internal, fields tags)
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

- 9. F11 2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania: The reader-facing section's only content is a 12-versus-13 participant count (Europol's release prose names 12 and its authorities list names 13), which changes no defender decision, and the record summary narrates the edit ('added as a pr… | applied: record summary names Europol's release of 2026-12-14, 13 countries, Singapore among them, against Eurojust's 12
- 12. F5 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: The cited pages give only 'CVE-2026-129283 (7.1): XXE in custom service import' (Huntress) and 'N-central custom service import XML external entity injection | 7.1' (Tenable, HF3 release notes). None says 'file read', 'outbound requests' o… | applied: N-able CNA records for CVE-2026-129276 to -129287 (EUVD-2026-126961 to -126972) added to sources[] and cited in the Hotfix 3 section; they state the XXE impact and authentication
- 13. F5 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: Huntress says only 'CVE-2026-129284, CVE-2026-129285 (5.3): SSRF in Report Manager and Data Export settings' and Tenable 'Report Manager and Data Export settings SSRF'; no cited page carries 'loopback', 'internal addresses' or a post-auth… | applied: same CNA records support the SSRF row (loopback and internal addresses, authenticated)
- 14. F5 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: Huntress says 'CVE-2026-129286 (9.2): Path traversal in software update metadata leads to code execution as the N-central service account' and Tenable/HF3 'SIS GenericFiles version path traversal leads to RCE'. 'Download location', 'file w… | applied: same CNA records support the update-metadata row
- 15. F5 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: Huntress says 'CVE-2026-129287 (8.3): XXE in the software repository parser' and Tenable 'SIS repository parser XML external entity injection'. No cited page carries 'file read', 'outbound requests', 'an attacker who can supply the files'… | applied: same CNA records support the repository XXE row
- 16. F5 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: Huntress says 'Multiple ServerUI SOAP operations don't check the caller's session, permissions, or customer scope. In some cases without logging in' and Tenable/HF3 'ServerUI SOAP operations missing authorization checks'. 'ServerUI2' is on… | applied: CNA record EUVD-2026-126965 names ServerUI and ServerUI2
- 18. F9 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: Superseded by the 2026-12-20 section. N-able's release notes say 2026.4.2 'addresses the remaining security issues identified in the November 9 disclosures' and its blog says 'Action required: Upgrade your N-central server to version 2026.… | applied: Exposure restated against 2026.4.2 (server) and 2026.4.2.8 (Agents and Probes), citing N-able's blog and release notes
- 19. F9 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: (low confidence) The title sets 'completes the fixes' beside the exploited 4EverAble2Shell chain, but neither N-able page (release notes, blog) names Apache Axis or CVE-2026-90436 (grep for 'Axis' and '90436' finds nothing on either), N-ab… | applied: title scoped to 'completes the November 9 fixes'
- 25. F3 2026-08-15/france-dgfip-tax-authority-credential-intrusion: (low confidence) ZATAZ: "Le parquet cite également plusieurs autres organisations parmi les victimes des attaques attribuées au groupe. France Travail, la Fédération française de handball, Intermarché, SFR, Bureau Vallée et Pulsy apparaiss… | applied: the six organisations are now named by the prosecutor, as ZATAZ reports, among victims of attacks attributed to the group
- 50. F5 2026-11-11/vates-xen-orchestra-vsa-2026-062-auth-bypass-exploited: The Correction section's only citation is the Vates advisory, which ends the first sentence and does not carry the CVE record. The record is the ENISA EUVD API entry (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-133254, pr… | applied: EUVD record citation added to the CVE-record sentence
- 51. F5 2026-11-11/vates-xen-orchestra-vsa-2026-062-auth-bypass-exploited: An absence and content claim about GHSA-2r3w-c2vx-fv5g with no citation in its sentence or paragraph (the paragraph cites only the Vates advisory). The advisory text I read (https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA… | applied: GitHub advisory citation added
- 55. F16 2026-11-11/vates-xen-orchestra-vsa-2026-062-auth-bypass-exploited: (pre-existing) Vates says 'This vulnerability is actively exploited by a threat actor', the flaw is pre-authentication, gives Admin on the XCP-ng management plane and is in CISA KEV (added 2026-11-25), with fixed releases available: a deci… | applied: priority raised notable to high (exploited, pre-authentication, KEV, management plane); report row updated

## Notes from the main agent

- N-able 33 (2026-11-10): the twelve N-able CNA records added this pass (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126961 to 126972, CVE-2026-129276 to 129287) are JSON API records cached in this fire's body cache; each carries `datePublished` Nov 17, 2026 and its `description`, which is the source for the cves[] affected and auth values of those ids.
- Barracuda (2026-12-17): the indicator table the Detection line points to sits on the advisory page under "Updated December 18, 2026 ... Indicators of compromise (IOCs) have been added"; the page's own date stays 2026-12-16.
- VMSA (2026-11-25): the VCF 5.x (KB344935) and Telco (KB467817) vCenter rows are in VMSA-2026-0012's response matrix on Broadcom 39937 (cached).
- Gunra (2026-08-11): the system-directory purpose ("To avoid dedicating encryption resources to non-critical files"), ChaCha20 + RSA-4096 and the Leveraged Tools table (AnyDesk, 7-Zip, RClone, FileZilla) are on the joint advisory AA26-222A (cached).
- F5 iControl (2026-05-17): the 2026-12-17 section was restored to its original wording on purpose; the 2026-12-20 correction states the current EUVD reading and supersedes it.

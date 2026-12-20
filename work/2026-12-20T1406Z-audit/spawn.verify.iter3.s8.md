# Brief verify.iter3.s8: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T1406Z-audit
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T1406Z-audit/scope.iter3.s8.yaml. Write verification.iter3.s8.claims.yaml, verification.iter3.s8.findings.yaml and verification.iter3.s8.notes.yaml under work/2026-12-20T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-20T1406Z-audit iter3.s8` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-20T1406Z-audit --diff --out work/2026-12-20T1406Z-audit/verify.iter3.s8.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix.md (correction, fields body, classification, sourcing_note, summary, title, verification)
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md (update, fields actions, body, cves, headline, sources, summary)
  - entries/2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce.md (update, fields actions, body, cves, immediate_action, sources, summary)
  - entries/2026-11-26/1password-employee-github-account-backend-compromise.md (correction internal, fields event_date)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields affected_products, body, evidence, sources)
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md (correction internal, fields body)
  - entries/2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine.md (update, fields actions, body, evidence, summary)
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

- 10. F11 2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix: (pre-existing) Composition rationale about a frontmatter field ('the score is left unset because ...') in a reader-facing sourcing_note; two sentences of provenance suffice (Rapid7 gives no score, The Hacker News reports 8.8). | applied: sourcing_note drops the composition rationale about the unset score
- 28. F18 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce: The 'because CISA lists CVE-2026-123903 as exploited' rationale does not hold for the population this fire added, vCenters already on 9.1.2 or 8.0 U3m: those builds already carry the CVE-2026-123903 fix (Hive Pro: 'Upgrade to vCenter 8.0 U… | applied: actions[0] scoped to vCenters below 9.1.2, 9.0.2.0300 or 8.0 U3m, preferably to the VMSA-2026-0012 builds; the already-fixed population dropped
- 29. F8 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce: VMSA-2026-0012's vCenter response matrix (Broadcom 39937) has two more fixed-version rows the entry drops, although its VMSA-2026-0011 rows carry the equivalent VCF line ('VCF 5.2.5 (KB88287)'): 'VMware Cloud Foundation | vCenter | 5.x | .… | applied: fixed fields of CVE-2026-149565/-149566/-149567 add VCF 5.x async patch to 8.0 U3n (KB344935) and Telco KB467817; section and record summary add the same, citing Broadcom 39937
- 34. F3 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce: (low confidence) Changed this fire: the citation labels moved from 2026-12-14 to 2026-12-18 (9.0.2.0300 notes) and 2026-12-17 (9.1.2 notes), which are the pages' JSON-LD datePublished values, while the clause still says the notes were read… | applied: 'As read on 2026-12-16' dropped from the earlier section
- 36. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Record summary: "Siemens's list adds SiPass and Siveillance Video". The SSA-774070 revision history prints V1.0 (2026-12-10) publication, V1.1 (2026-12-10) "Added Desigo CC family V10 to the list of affected products" and V1.2 (2026-12-14)… | applied: record summary and section name SSA-774070 V1.2 (2026-12-14) instead of saying the list adds the products
- 37. F9 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Main analysis: "As of 2026-12-11 22:31 UTC Huntress counts at least 3,374 impacted servers"; the newest section (same Huntress page, Update #9) gives "at least 3,722 impacted servers in about 3,354 organisations under 1,712 partners as of… | applied: main analysis count now 3,722 servers as of 2026-12-15 19:21 UTC
- 38. F8 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Detection line: "After patching a compromised host, delete its ASP.NET compilation cache". The same ASEC page says of those files "These files are not deleted even after patching, making them key evidence for post-incident investigations"… | applied: Detection: copy the compilation cache as evidence, then delete it
- 41. F11 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: A section dated 2026-12-16T04:48:28Z now reports a 2026-12-17 revision, an event after the section's own timestamp, and the new 2026-12-20 section repeats the same fact. Leave the 12-16 section's wording as it was (the revision is carried… | applied: 2026-12-16 section restored to 'Trend Micro's customer notice of 2026-12-15'; the revision stays in the 2026-12-20 section
- 47. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: (pre-existing) The watchTowr page says only "Legacy path handling is currently believed to be a requirement for exploitation to be possible" and never mentions web.config, a default configuration or 4.6.2; the default and older-than-4.6.2… | applied: legacy path handling attributed to watchTowr, the default-web.config and pre-4.6.2 conditions to Huntress, each cited
- 56. F3 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack: This fire's summary trim removed 'and including': Midnight Blue's page gives 'Affected versions: All up to and including 5.4.0' and adds that 'version 5.4.0 ... still contains the highlighted vulnerabilities'. 'up to 5.4.0' can be read as… | applied: summary says 'up to and including 5.4.0'
- 57. F13 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack: (low confidence) The shortened summary says the later waves reached the French blood service, dropping the earlier 'through a supplier'. The entry's own 2026-11-05 section says EFS reports an incident at a refrigeration-equipment supplier… | applied: summary restores 'through a refrigeration supplier' for the French blood service
- 60. F11 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack: The software page is undated and revised in place; 'now lists' (also in the record summary) states a status that can change without the day it was read. Write 'as of 2026-12-20' in the section. | applied: section and record summary say 'as of 2026-12-20 lists'

## Notes from the main agent

- N-able 33 (2026-11-10): the twelve N-able CNA records added this pass (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-126961 to 126972, CVE-2026-129276 to 129287) are JSON API records cached in this fire's body cache; each carries `datePublished` Nov 17, 2026 and its `description`, which is the source for the cves[] affected and auth values of those ids.
- Barracuda (2026-12-17): the indicator table the Detection line points to sits on the advisory page under "Updated December 18, 2026 ... Indicators of compromise (IOCs) have been added"; the page's own date stays 2026-12-16.
- VMSA (2026-11-25): the VCF 5.x (KB344935) and Telco (KB467817) vCenter rows are in VMSA-2026-0012's response matrix on Broadcom 39937 (cached).
- Gunra (2026-08-11): the system-directory purpose ("To avoid dedicating encryption resources to non-critical files"), ChaCha20 + RSA-4096 and the Leveraged Tools table (AnyDesk, 7-Zip, RClone, FileZilla) are on the joint advisory AA26-222A (cached).
- F5 iControl (2026-05-17): the 2026-12-17 section was restored to its original wording on purpose; the 2026-12-20 correction states the current EUVD reading and supersedes it.

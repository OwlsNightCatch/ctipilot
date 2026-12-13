# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-13T1406Z-audit
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-13T1406Z-audit/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-13T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-13T1406Z-audit iter3.s1` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-13T1406Z-audit --diff --out work/2026-12-13T1406Z-audit/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725.md (update internal, fields actions, cves, sources, evidence)
  - entries/2026-07-13/rejetto-hfs-session-forgery-prng-rce-cve-2026-61500.md (update internal, fields cves, sources, evidence)
  - entries/2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix.md (update internal, fields body, cves, sourcing_note, sources, evidence)
  - entries/2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule.md (update internal, fields body, cves)
  - entries/2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover.md (correction, fields body, cves, sourcing_note, sources)
  - entries/2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited.md (improvement internal, fields body, sources, evidence, headline)
  - entries/2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions.md (update internal, fields body, cves, sources, evidence)
  - entries/2026-09-08/stylesmuggler-cve-2026-75650-magento-adobe-commerce-rce.md (update internal, fields body, cves, sources, evidence)
  - entries/2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce.md (update internal, fields cves, sources, evidence)
  - entries/2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow.md (update, fields actions, body, evidence, sources, summary, classification, title)
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md (update, fields actions, body, cves, evidence, sources, summary, title)
  - entries/2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november.md (correction, fields body, event_date, evidence, sources)
  - entries/2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo.md (update, fields affected_products, body, cves, entities, sources, sourcing_note)
  - entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md (correction, fields body, cves, sourcing_note, evidence)
  - entries/2026-11-11/vates-xen-orchestra-vsa-2026-062-auth-bypass-exploited.md (update internal, fields cves, sources, evidence)
  - entries/2026-11-18/typo3-core-security-releases-2026-11-17-installer-chain.md (update internal, fields cves, sourcing_note, sources, evidence, title)
  - entries/2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap.md (correction, fields body)
  - entries/2026-12-01/react2keys-react2shell-credential-harvest-cloudsek.md (update internal, fields cves, sources, evidence)
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields affected_products, body, entities, evidence, sources, sourcing_note, techniques, event_date)
  - entries/2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template.md (correction, fields actions, body, summary)
- Run record: runs/2026-12-13/2026-12-13T1406Z-audit.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Audit report: docs/audits/2026-12-13-quality-audit.md (yours: every checkable claim it makes about entries, records, findings files and state holds on disk, its counts match the generated facts line, check 19)
- Gate result (check_run.py 2026-12-13T1406Z-audit --pre-verify at 2026-12-13T17:26:32Z):
  - PASS quote-literal: 27 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 2 quote(s) not machine-checkable, no direct transport read the page (2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated: https://security-hub.ncsc.admin.ch/#/posts/13350; 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated: https://security-hub.ncsc.admin.ch/#/posts/13350), so the verifier checks these by hand
  - PASS citation-cve: 34 CVE mention(s) found on the page their clause cites
  - PASS citation-cve: 4 CVE mention(s) not machine-checkable (no direct transport read the cited page, or it is an image-only PDF), left to the verifier
  - PASS citation-tokens: 119 date/version/CVSS token(s) found on the page their clause cites
  - PASS citation-tokens: 1 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 101 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 7 source date(s) match the publication date their page marks; 25 page(s) mark none; 3 not in the cache
  - summary: 73 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-13T1406Z-audit <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-13T1406Z-audit/verification.iter2*.findings.yaml and work/2026-12-13T1406Z-audit/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 7. F4 docs/audits/2026-12-13-quality-audit.md: Stale after the iteration-1 fixes. The gate's own count (check_run._main_words, as facts.json report_counts.main_analysis_words) is now Gambit 1,084/1,100 (opening sentence added), Zimbra 547/550 (the record summary on the entry says 857 t… | applied: report: Gambit 1,084/1,100, Zimbra 857 to 547, Publica 550/550, LiteLLM 1,220/1,100, NemesIIS four update records in three days
- 9. F11 2026-11-18/typo3-core-security-releases-2026-11-17-installer-chain: (low confidence) The title's parenthesis can be read as both SA-026 and SA-027 being Critical; the SA-026 page says 'Severity: High' and only SA-027 is Critical (the summary says so). Place 'Critical' after SA-027 with the rating of SA-026… | applied: title now "(SA-027 Critical)"; record fields add title
- 10. F11 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated: (low confidence) 'client-rendered' and 'no reader here' describe the pipeline's fetch route, not provenance. Two sentences of provenance suffice: the CVE list, scores and affected versions come from NCSC-CH and CERT-FR, Ivanti's own statem… | applied: Ivanti sourcing_note reduced to plain provenance (NCSC-CH and CERT-FR for the CVE list, scores and versions; Ivanti's blog for its statements)
- 11. F11 docs/audits/2026-12-13-quality-audit.md: (low confidence) The list reads as the set of over-length entries, but on the gate's own count 19 entries of 2026-10 to 2026-12 exceed their bound, for example 2026-10-21 php-critical-release-pre-announced-cve-2026-109618-109619 at 1,917/5… | applied: report states the selection rule (carried from 2026-12-06 plus entries this fire touched) and the store-wide count of 19
- 12. F5 2026-09-24/wordpress-cve-2026-87902-page-template-traversal-rce: This fire added cisa-kev to cves[CVE-2026-87902].status (record: 'CISA lists CVE-2026-87902 in its Known Exploited Vulnerabilities catalog'), but none of the four cited pages (GHSA-7hp8-65ch-5whp, ressl.ch, Patchstack, Wordfence) mentions… | applied: CISA KEV JSON feed added as a corroborating source with the catalogue's vulnerabilityName as an evidence quote; class sweep: the same on the 13 other entries where this fire added cisa-kev without a cited KEV page (MassTraction, CitrixBlee…
- 14. F8 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo: This fire added SAP Commerce Cloud JavaScript Storefront (COM_CLOUD 2211-JDK21, SAP note 3854530) to cves[].affected, cves[].fixed, affected_products, entities and a dated section (SAP's December Patch Day table: '[3854530] [CVE-2026-11149… | applied: Brotli Exposure and Defender takeaway name SAP Commerce Cloud COM_CLOUD 2211-JDK21 and SAP note 3854530; the Siemens "neither addresses exploitation" clause cut to hold the analysis at 549/550
- 15. F3 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions: The cited GHSA page (read fresh) prints 'Published: 2026-04-21T17:19:18Z · updated 2026-09-15T14:20:40Z' and 'Apr 21, 2026'; no June date appears on it. The 2026-06-09 in the label (and in this sources[] record) is the date of the store's… | applied: confirmed fresh: "Published: 2026-04-21T17:19:18Z"; clause now "disclosed in April 2026", label and sources[] date 2026-04-21

## Notes from the main agent

- Bedag's incident page (https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php) carries no metadata date; its visible text prints "Datum 13.12.2026" and the dated statuses "13.12.2026: 14:00 Uhr" and "12.12.2026: 12:00 Uhr", so the label 2026-12-13 is the page's own date. The page is a living status page: read it fresh once.
- The CISA KEV JSON feed (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) is cached for this fire; each new evidence quote on it is the catalogue's `vulnerabilityName` for the tagged CVE, and the source's date is that CVE's `dateAdded` (the later one where an entry carries two). `python3 tools/fetch_source.py cisa-kev <CVE>` prints both.
- Both Limes PLC2Shell pages print JSON-LD dateModified 2026-12-10 (the basis of "last modified on 2026-12-10").
- The BerriAI GHSA-v4p8-mg3p-g94g page prints "Published: 2026-04-21T17:19:18Z · updated 2026-09-15T14:20:40Z" (read fresh this fire).
- verify_in_this_iteration: deltas 1-3 (CODESYS), 8 (Bedag), 12-13 and the class sweep (KEV feed on 14 entries), 14 (Brotli labelled lines), 15 (LiteLLM).

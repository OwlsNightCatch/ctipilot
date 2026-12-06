# Brief verify.iter2.s1: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-06T1406Z-audit
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-06T1406Z-audit/scope.iter2.s1.yaml. Write verification.iter2.s1.claims.yaml, verification.iter2.s1.findings.yaml and verification.iter2.s1.notes.yaml under work/2026-12-06T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-06T1406Z-audit iter2.s1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-06T1406Z-audit --diff --out work/2026-12-06T1406Z-audit/verify.iter2.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md (update, fields actions, body, cves, headline, sources, summary)
  - entries/2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws.md (update, fields affected_products, body, entities, sources)
  - entries/2026-11-20/vmware-vcenter-cve-2026-123890-auth-bypass-exploited-gtig.md (improvement internal, fields evidence, sources)
  - entries/2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory.md (improvement, fields body, cves, sources)
  - entries/2026-11-24/f5-big-ip-six-unauth-tmm-stack-overflows-engineering-hotfix.md (improvement internal, fields cves)
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields body, evidence, headline, sources, summary, title, sourcing_note)
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (improvement internal, fields sources, body)
  - entries/2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day.md (update, fields body, evidence, sourcing_note, summary)
  - entries/2026-11-28/sap-github-environment-intrusion-project-granite.md (improvement internal, fields body, evidence, sources)
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md (update, fields body, cves, headline, sourcing_note, summary, tags)
  - entries/2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the.md (correction, fields body, sources, sourcing_note, cves)
- Run record: runs/2026-12-06/2026-12-06T1406Z-audit.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Audit report: docs/audits/2026-12-06-quality-audit.md (yours: every checkable claim it makes about entries, records, findings files and state holds on disk, its counts match the generated facts line, check 19)
- Gate result (check_run.py 2026-12-06T1406Z-audit --pre-verify at 2026-12-06T16:00:35Z):
  - PASS quote-literal: 5 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 10 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 36 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 3 source date(s) match the publication date their page marks; 6 page(s) mark none; 2 not in the cache
  - summary: 66 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-06T1406Z-audit <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-06T1406Z-audit/verification.iter1*.findings.yaml and work/2026-12-06T1406Z-audit/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 3. F10 2026-12-02/shibboleth-sp-opensaml-c-critical-forged-session-flaw-in-the: ENISA's EUVD record EUVD-2026-145859 (https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-145859), published 2026-12-06 08:07 UTC, aliases CVE-2026-145755 and GHSA-w8pm-5f44-vc43 and carries CVSS 4.0 9.1 for this OpenSAML C++ fla… | applied: Shibboleth: cves[] row CVE-2026-145755 (CVSS 4.0 9.1, OpenSAML C++ before 3.3.2, SP 3.6.1 on Windows) cited to EUVD-2026-145859, added to sources, main-analysis sentence, correction section and sourcing_note; record amended (+cves); cves_s…
- 4. F8 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory: `python3 tools/fetch_source.py cisa-kev CVE-2026-139934` prints "added 2026-12-04 · Microsoft Azure API Management (APIM) · Microsoft Azure API Management Incorrect Authorization Vulnerability" (catalogue 2026.12.04 released 2026-12-04T18:… | applied: Azure APIM: status [exploited, cisa-kev], CISA alert of 2026-12-04 added to sources and cited in this fire's improvement section; record amended (+cves, sources)
- 6. F3 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland: (low confidence) BACS's page (https://www.bacs.admin.ch/en/26-ki-agenten-1-en) says "Various organisations and operators of critical infrastructure across at least two sectors have been affected", so it does state a sector count (none name… | applied: (low confidence) BACS sourcing_note: "gives no case count and names no sector, victim or entry point"
- 10. F4 2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day: (low confidence) No cached Previdian page carries 216 attempts from 21 addresses: the tracker (https://previdian.com/VULN-2026-0010) prose says 'Previdian sensors recorded 22 exploitation attempts from 1 unique attacker IP beginning on 202… | applied: (low confidence) Cacti sourcing_note: 216 attempts from 21 addresses restored as the tracker's counters read on 2026-11-28
- 12. F11 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: Reader-facing section narrates its own edits to earlier sections (what was 'dropped' and why); the record summary adds 'Two earlier Tenable-sourced clauses are re-cited to N-able or dropped, and N-able's and Tenable's living pages carry th… | applied: N-able section states the fact (Tenable's revised FAQ no longer says N-able had no fix) without narrating the edit; record summary drops the composition sentence
- 14. F18 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: (pre-existing) actions[0] bundles the upgrade with the hunt that the body's Detection line already gives ('For 4EverAble2Shell, Huntback names POST requests to the Axis endpoint /dms/services/ServerUI, a symlink at the N-central flag file… | declined: (pre-existing) N-able actions[0] restating the detection: text this fire did not change; carried forward to the next audit's truth pass in the report

## Notes from the main agent

- cisa.gov refuses the container's transport: read https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog with `WebFetch` (outbound-links template) or `python3 tools/fetch_source.py cisa-kev CVE-2026-139934` for the catalogue row.
- The EUVD citation https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859 is a client-rendered page: `python3 tools/fetch_source.py --run 2026-12-06T1406Z-audit extract <that URL>` reads it from the EUVD API (CVE-2026-145755, CVSS 4.0 9.1, published 2026-12-06 08:07 UTC).
- verify_in_this_iteration: deltas 1 (Mitel sourcing note against NCSC-NL CSAF ncsc-2026-0514 and CERT-FR ALE-018), 3 (Shibboleth CVE row, sentence and section against EUVD-2026-145859), 4 (Azure APIM KEV status and section sentence against CISA's alert), 9 (Java4Shell Tenable attribution against the FAQ's own update list).

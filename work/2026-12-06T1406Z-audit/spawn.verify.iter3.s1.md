# Brief verify.iter3.s1: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-06T1406Z-audit
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-06T1406Z-audit/scope.iter3.s1.yaml. Write verification.iter3.s1.claims.yaml, verification.iter3.s1.findings.yaml and verification.iter3.s1.notes.yaml under work/2026-12-06T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-06T1406Z-audit iter3.s1` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-06T1406Z-audit --diff --out work/2026-12-06T1406Z-audit/verify.iter3.s1.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited.md (update, fields body, sources, summary, techniques)
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md (correction internal, fields sources, sourcing_note)
  - entries/2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits.md (update, fields body, summary)
  - entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md (update, fields affected_products, body, entities, sources, summary, title, evidence)
  - entries/2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory.md (improvement, fields body, cves, sources, tags)
  - entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md (update, fields body, evidence, headline, sources, summary, title, sourcing_note)
  - entries/2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root.md (improvement internal, fields sources, body)
  - entries/2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day.md (update, fields body, evidence, sourcing_note, summary)
  - entries/2026-11-28/sap-github-environment-intrusion-project-granite.md (improvement internal, fields body, evidence, sources)
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md (update, fields body, cves, headline, sourcing_note, summary, tags)
  - entries/2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request.md (update, fields body, sources, sourcing_note, summary)
- Run record: runs/2026-12-06/2026-12-06T1406Z-audit.md (yours: the truth of its notes and the whole-run checks 19 and 20)
- Audit report: docs/audits/2026-12-06-quality-audit.md (yours: every checkable claim it makes about entries, records, findings files and state holds on disk, its counts match the generated facts line, check 19)
- Gate result (check_run.py 2026-12-06T1406Z-audit --pre-verify at 2026-12-06T16:30:31Z):
  - PASS quote-literal: 5 evidence quote(s) found verbatim on their cited page
  - PASS citation-cve: 10 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 2 clause(s) cite a page the cache does not hold (not machine-checkable; left to the verifier)
  - PASS field-tokens: 36 version(s) in fix fields found on the entry's cited pages
  - PASS source-date: 3 source date(s) match the publication date their page marks; 6 page(s) mark none; 2 not in the cache
  - summary: 66 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-06T1406Z-audit <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-06T1406Z-audit/verification.iter2*.findings.yaml and work/2026-12-06T1406Z-audit/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 1. F4 docs/audits/2026-12-06-quality-audit: state/cves_seen.json is modified on disk: `git diff HEAD -- state/cves_seen.json` adds CVE-2026-145755 (first_seen 2026-12-06, primary_source_url shibboleth.net secadv_20261130.txt) and moves last_updated to 2026-12-06. The report's own fa… | applied: Report section 7: state/cves_seen.json gained CVE-2026-145755 (Shibboleth), no longer "unchanged"
- 2. F4 docs/audits/2026-12-06-quality-audit: work/2026-12-06T1406Z-audit/page-checks.txt closes with 'summary: 5 pass · 17 warn · 0 fail' and holds 17 ' WARN' rows (2 quote-literal, 14 field-tokens, 1 source-date); the report's own list sums to 17 (1+1+1+1+12+1). The 18 comes from co… | applied: Report section 1: 17 page-check WARNs (page-checks.txt holds 17 WARN rows)
- 3. F4 docs/audits/2026-12-06-quality-audit: The bullets under G1 enumerate 26 items (#1 to #27 except the recovered #5; findings.G1.yaml holds 27 items) and under G3 12 items (#1, #3 to #13; findings.G3.yaml holds 13, #2 recovered). 26+15+12 = 53 is what the same section states ('th… | applied: Report section 4: G1 26 items, G3 12 items (26 + 15 + 12 = 53)
- 4. F4 docs/audits/2026-12-06-quality-audit: `python3 tools/entry_record.py outline 2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev` prints 'main analysis 546/550 words (39 in citation anchors), headroom 4', and check_run._main_words gives 546. Fix: 546 (the C… | applied: Report section 3: SD-WAN main analysis 546 words (entry_record.py outline)
- 5. F11 docs/audits/2026-12-06-quality-audit: `git diff HEAD -- tools/revision_watch.py` also ships a third change the report and the run record never mention: NORM = 4 with _VOLATILE_V4 and _BULLET (reader 'Published Time:' headers, cookie banners and '*' versus '-' bullets stop coun… | applied: Report section 7 and run record: revision_watch.py normalisation 4 (reader headers, cookie banners, list markers) named
- 6. F4 runs/2026-12-06/2026-12-06T1406Z-audit: (low confidence) node-js v1.16 is the Cisco row behind the 2026-11-07 Brotli entry, which is a carried lead outside the 43 truth-passed entries and outside the 12 non-clean ones (truth-T{A..E}.yaml hold no Brotli entry; report section 3 sa… | applied: (low confidence) Run record revision-watch note restated: 8 of 12 in-scope plus Cacti and Brotli; two surfaced (nginx v1.9, node-js v1.16 behind Brotli), six unwatched page families, the rest Citrix/VulnCheck/ordinary articles
- 7. F4 runs/2026-12-06/2026-12-06T1406Z-audit: (low confidence) work/2026-12-06T1406Z-audit/budget.tsv logs the same spawns at G1 267202, G2 204379 and G3 176475 (the truth-TA..TE rows agree in both files, and the 2026-11-29 audit's G rows agree too). One of the two sets is wrong; the… | applied: (low confidence) Run record sub_agents G1/G2/G3 tokens set to the completion notifications' 267202/204379/176475 (budget.tsv was right)
- 10. F11 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol: A status that can change should read 'as of <date>': Ostorlab's page states 'no in-the-wild exploitation is reported, and the CVE is not in CISA KEV as of 2026-12-05', and this fire's section carries the date but the takeaway line does not… | applied: CODESYS Defender takeaway: "no in-the-wild exploitation is reported as of 2026-12-05"
- 11. F11 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory: (low confidence) the entry now carries CISA KEV status in cves[] but its tags list lacks `cisa-kev`, which the vCenter CVE-2026-123890 and Cisco SD-WAN CVE-2026-76504 entries carry beside the same status. Add the tag if that is the convent… | applied: (low confidence) Azure APIM tags gain cisa-kev; record amended (+tags)
- 14. F4 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws: Cisco's advisory at v1.9 (https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-nginx-nov-2026-e8jska2s) lists about 28 affected products besides Intersight (Secure Network Analytics, Business Process Autom… | applied: nginx summary: Intersight and 28 other products (29 rows in Cisco v1.9's affected table), fixes dated November 2026 to December 2027 (Business Process Automation row) or TBD
- 17. F11 2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request: (low confidence) The record summary narrates the edit ('the entry no longer says') instead of stating the delta. Reword to the fact: VulnCheck's advisory page lists CVE-2026-137330 in VulnCheck KEV without naming an exploitation report, an… | applied: (low confidence) vBulletin record summary states the fact ("exploitation is signalled but unconfirmed") instead of the edit

## Notes from the main agent

- cisa.gov refuses the container's transport: read CISA pages with `WebFetch` (outbound-links template) or `python3 tools/fetch_source.py cisa-kev <CVE>` for catalogue rows.
- The EUVD citation https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859 is client-rendered: `python3 tools/fetch_source.py --run 2026-12-06T1406Z-audit extract <that URL>` reads it from the EUVD API.
- Cisco's nginx advisory (v1.9) affected-products table holds 29 rows, Intersight among them; the cached HTML body (`fetch_source.py --run 2026-12-06T1406Z-audit cached <advisory URL>`) carries the table whole.
- The sub-agent token figures in the run record and budget.tsv come from the harness completion notifications; the transcript is not in the repository.
- verify_in_this_iteration: deltas 12 (Java4Shell 2026-11-19 update now attributes only Keycloak's option to Tenable's update of 2026-11-18), 14 (nginx summary product count and fix-date range), 15 (CyberAv3ngers title, summary and takeaway attribution), 1 to 4 (report counts).

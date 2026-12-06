# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-06T1406Z-audit
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the earlier defect classes and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-06T1406Z-audit/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-06T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-06T1406Z-audit iter2.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-06T1406Z-audit --diff --out work/2026-12-06T1406Z-audit/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited.md (update, fields body, sources, summary, techniques)
  - entries/2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev.md (correction, fields sources, body)
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md (correction internal, fields sources, sourcing_note)
  - entries/2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits.md (update, fields body, summary)
  - entries/2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo.md (update, fields cves, body)
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (update, fields affected_products, body, entities, summary)
  - entries/2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection.md (update, fields body, evidence, references, sourcing_note, actions)
  - entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md (update, fields affected_products, body, entities, sources, summary, title, evidence)
  - entries/2026-12-01/unit42-cyberav3ngers-tgr-sta-1128-vps-staging-exposed-plcs.md (correction, fields body)
  - entries/2026-12-02/vbulletin2shell-cve-2026-137330-unauthenticated-one-request.md (update, fields body, sources, sourcing_note, summary)
- Run record: runs/2026-12-06/2026-12-06T1406Z-audit.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Audit report: docs/audits/2026-12-06-quality-audit.md belongs to shard s1. Open it only for a fact one of your claims rests on.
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

- 1. F4 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection: NCSC-NL's CSAF (https://advisories.ncsc.nl/csaf/v2/2026/ncsc-2026-0514.json) says "Inmiddels is er actief misbruik bekend van in elk geval CVE-2026-133323" (revision summary: "Actief misbruik CVE-2026-133323 waargenomen"), and CERT-FR's al… | applied: Mitel sourcing_note narrowed: APEX gives no flaw ids, NCSC-NL's 2026-12-01 assessment names CVE-2026-133323, CERT-FR ties its indicator list to no single flaw (CSAF ncsc-2026-0514 "actief misbruik ... CVE-2026-133323" confirmed)
- 2. F3 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits: The Hacker News (https://thehackernews.com/2026/12/whatsapp-to-force-iphone-users-to.html) quotes the spokesperson as confirming "DarkSword and Coruna are the major strains it's concerned about in communicating the update to users", after… | applied: DeadTag record summary restated with the spokesperson's wording: the major strains the company is concerned about in communicating its forced iOS update (THN line confirmed)
- 5. F3 2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited: (low confidence) Huntback says "we opened no victim data" and names no operator, but its pipeline table states "Drops the botnet's own 17 servers ( `infra.txt`), the 4,027 addresses in `roster_ips.txt`" and the intro mentions "a list of ma… | applied: (low confidence) Zimbra: narrowed to "gives no count of Zimbra servers the kit compromised" (Huntback's 4,027 roster spans all products)
- 7. F13 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection: (low confidence) CERT-FR's alert (https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-018/) says Mitel reports new actively exploited vulnerabilities affecting MiCollab 10.3.0.18 and earlier with fixes "en attente de publication"; it doe… | applied: (low confidence) Mitel section: inference clause about AWV-patched servers removed; the affected range MiCollab 10.3.0.18 and earlier stays cited to CERT-FR
- 8. F13 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection: (low confidence) Same inference as the section clause: CERT-FR's alert names the affected range (MiCollab 10.3.0.18 and earlier, fixes pending) and does not state that AWV-patched servers are reached. The record summary restates it as fact. | applied: (low confidence) Mitel record summary restated with the range (MiCollab 10.3.0.18 and earlier, MiVoice Business SVI R2.1.0.9-2 and earlier)
- 9. F3 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce: (low confidence) The cached Tenable FAQ (modified 2026-12-02) lists the 2026-11-18 update as adding 'fixed builds from other Java distributions, mitigation guidance from Keycloak' and the 2026-11-19 update as 'updated fixed builds from Lin… | applied: (low confidence) Java4Shell: the distribution status is attributed to Tenable's FAQ with the page's own "as of 2026-11-18", only Keycloak's interim option to the 2026-11-18 update (its changelog lists Keycloak mitigation guidance for that…
- 11. F11 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack: The correction record's summary names only the Midnight Blue date change, but the sourcing_note was rewritten from about 25 lines to six (the BFMTV-alone, Ransom-ISAC, Unit 42, Reuters/NBC, Sekoia, Dixell and CERT-FR-revision provenance ca… | applied: Danfoss internal record summary now also states the sourcing note's cut to two sentences
- 13. F11 2026-10-02/cve-2026-76504-cisco-catalyst-sd-wan-manager-auth-bypass-kev: Reader-facing correction section narrates the removal of text from the 2026-10-03 update; the fact a reader needs (the Live Protect guide URL now returns a not-found page, so the monitoring/enforce description is unverified) can be stated… | applied: SD-WAN correction section states the fact (the guide cited for modes and shield releases returns not found) without narrating the removal
- 15. F11 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws: The body diff also deletes the Unit 42 clause from the Defender takeaway ('and, if it stays on elsewhere, leaves connection pressure ([Unit 42, 2026-11-24] ...)'), 'of 2026-11-23' after nginx 1.31.10 and 1.30.8, and '(translated from Germa… | applied: nginx record summary now discloses the Unit 42 connection-pressure remark, the 1.31.10/1.30.8 release date and the CERT.at translation note leaving the text (3 words of headroom, so not restored)

## Notes from the main agent

- cisa.gov refuses the container's transport: read https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog with `WebFetch` (outbound-links template) or `python3 tools/fetch_source.py cisa-kev CVE-2026-139934` for the catalogue row.
- The EUVD citation https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-145859 is a client-rendered page: `python3 tools/fetch_source.py --run 2026-12-06T1406Z-audit extract <that URL>` reads it from the EUVD API (CVE-2026-145755, CVSS 4.0 9.1, published 2026-12-06 08:07 UTC).
- verify_in_this_iteration: deltas 1 (Mitel sourcing note against NCSC-NL CSAF ncsc-2026-0514 and CERT-FR ALE-018), 3 (Shibboleth CVE row, sentence and section against EUVD-2026-145859), 4 (Azure APIM KEV status and section sentence against CISA's alert), 9 (Java4Shell Tenable attribution against the FAQ's own update list).

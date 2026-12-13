# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-13T1406Z-audit
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-13T1406Z-audit/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-13T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-13T1406Z-audit iter3.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-13T1406Z-audit --diff --out work/2026-12-13T1406Z-audit/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce.md (correction, fields actions, body, classification, cves, headline, sources, summary, techniques)
  - entries/2026-07-09/unk-masstraction-roundcube-edge-exploitation.md (update internal, fields cves, sourcing_note, sources, evidence)
  - entries/2026-08-08/cve-2026-65400-macos-screen-sharing-auth-state-bypass.md (update internal, fields cves)
  - entries/2026-08-11/gunra-raas-fortios-mfa-backdoor-linux-prng-recoverable.md (update internal, fields cves)
  - entries/2026-08-15/france-dgfip-tax-authority-credential-intrusion.md (correction, fields body, sourcing_note)
  - entries/2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass.md (update internal, fields cves, immediate_action, body, sources, evidence)
  - entries/2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain.md (correction, fields body, cves, sourcing_note, sources)
  - entries/2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes.md (improvement internal, fields body)
  - entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md (improvement internal, fields sourcing_note)
  - entries/2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce.md (correction, fields affected_products, body, cves, entities)
  - entries/2026-11-19/idunno-anticsrf-cve-2026-131914-exploited-no-patch-w3wp-rce.md (update internal, fields cves, sources, evidence)
  - entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md (update, fields actions, body, headline, sources, summary)
  - entries/2026-11-22/monai-label-path-traversal-zero-day-found-by-cairn-ai-agents.md (update internal, fields cves, title, sourcing_note, sources, evidence)
  - entries/2026-11-25/greynoise-gt13-check-point-management-servers.md (correction, fields body, headline, summary, title, cves, sources, tags)
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md (correction, fields body, summary)
  - entries/2026-12-07/extendthemes-plugin-vendor-feeds-poisoned-kubio-and-seven.md (update, fields actions, body, evidence, headline, sources, sourcing_note, summary, verification)
  - entries/2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution.md (correction, fields body)
  - entries/2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after.md (improvement, fields body, evidence, sources, sourcing_note)
  - entries/2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart.md (update internal, fields cves, sources, evidence)
  - entries/2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports.md (update, fields body, sources, summary, sourcing_note)
  - entries/2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center.md (correction, fields actions, affected_products, body, cves, entities, sources, summary, title)
- Run record: runs/2026-12-13/2026-12-13T1406Z-audit.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Audit report: docs/audits/2026-12-13-quality-audit.md belongs to shard s1. Open it only for a fact one of your claims rests on.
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

- 1. F3 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol: The cited exposure page now reads '1,287 confirmed CODESYS controllers - 44 countries - 0 of 591 with a known version are patched' and carries neither 1,094 nor 417. 1,094 (43 countries) is on the Limes changelog (https://plc2shell.com/en/… | applied: CODESYS section: first count re-cited to the Limes changelog (1,094 controllers in 43 countries) and the 417 figure to Ostorlab; record summary amended to match
- 2. F3 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol: No revision date. Both cited Limes pages (https://plc2shell.com/en/plc2shell-vulnerability/ and .../internet-exposure/) print a modified date of 2026-12-10 (read 2026-12-13). Write 'Limes revised its PLC2Shell pages on 2026-12-10' (or name… | applied: "Limes' PLC2Shell pages, last modified on 2026-12-10, now say" (JSON-LD dateModified 2026-12-10 on both pages)
- 3. F8 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol: The clause rests on an earlier revision of the cited page. The cached current page (modified 2026-12-10) says 'OEM PLC built on the CODESYS runtime' and names no Modicon M241; no revision note or archived copy shows the earlier state. Only… | applied: Modicon M241 now attributed to Ostorlab's account of the research (cited); the claim about the earlier page state dropped
- 4. F3 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain: OffSeq's page is a living record (datePublished 2026-09-05, dateModified 2026-09-15, 'Data as of 12 Dec 2026, 22:03 UTC', 'GitHub proofs of concept, the Metasploit, Exploit-DB and nuclei-templates index as of 13 Dec 2026'). The clause stat… | applied: OffSeq clause now "read on 2026-12-13" in the main analysis
- 5. F3 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain: Same defect as the body clause (claim f58104f2f7) in the 2026-12-13 Correction section: the OffSeq page's current state ('GitHub proofs of concept ... index as of 13 Dec 2026', 'Data as of 12 Dec 2026, 22:03 UTC') is stated under the 2026-… | applied: same wording in the 2026-12-13 Correction section
- 6. F3 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain: The record summary restates the section's OffSeq clause (claim a73864ef01) without the day the living page was read (2026-12-13). Keep the record summary equal to the corrected section. | applied: same wording in the record summary (amended)
- 8. F10 2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports: G2#1 is not borderline and its own notes say 'The 12 Dec 12:00 update lay in the window of the 2026-12-13T0356Z fire and is missing from the entry'. The audit report's section 4 dispositions G2#2 to G2#18 and names only 'the Bedag status o… | applied: Bedag update record (2026-12-13T17:23:00Z) carrying the 12 Dec 12:00 and 13 Dec 14:00 statuses from Bedag's incident page, added as a primary source; summary and sourcing_note moved; report sections 2, 4 and 10 and the run record's notes u…
- 13. F5 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart: This fire added cisa-kev to cves[CVE-2026-56164].status (record: 'CISA lists CVE-2026-56164 in its Known Exploited Vulnerabilities catalog'), but the only two cited pages (Google GTI post, MSRC CVE-2026-56164: 'Exploited: Yes. Latest softw… | applied: as 12 (PLUME CASTLE, dateAdded 2026-07-14)
- 16. F5 2026-07-09/unk-masstraction-roundcube-edge-exploitation: (low confidence) The only cited page (Proofpoint, 2026-07-07) calls the flaws 'n-day vulnerabilities' but no sentence says a patch exists or gives a patch year (grep for patch, fixed, upgrade, update to finds nothing). Same pattern iterati… | applied: cves[CVE-2024-42009].fixed set to null
- 17. F5 2026-07-09/unk-masstraction-roundcube-edge-exploitation: (low confidence) Proofpoint describes only the CVE-2025-49113 deserialization exploit chain; it states neither that a patch exists nor a patch year. Same fix as for CVE-2024-42009: null, or cite a Roundcube notice that prints the CVE id. | applied: cves[CVE-2025-49113].fixed set to null
- 18. F11 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws: The six flaws that make 1.31.11 / 1.30.9 / Plus 37.3.2.1 the update target appear only in the section; cves[] carries no rows for them although it carries rows for the entry's other secondary flaws (for example CVE-2026-132779, CVE-2026-12… | declined: advisory: the section names the six CVEs and the update targets, coverage_lookup's store-wide index reports a CVE named only in text (NAMED), and six rows would each need the flaw's own affected range from per-CVE records this record does…

## Notes from the main agent

- Bedag's incident page (https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php) carries no metadata date; its visible text prints "Datum 13.12.2026" and the dated statuses "13.12.2026: 14:00 Uhr" and "12.12.2026: 12:00 Uhr", so the label 2026-12-13 is the page's own date. The page is a living status page: read it fresh once.
- The CISA KEV JSON feed (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) is cached for this fire; each new evidence quote on it is the catalogue's `vulnerabilityName` for the tagged CVE, and the source's date is that CVE's `dateAdded` (the later one where an entry carries two). `python3 tools/fetch_source.py cisa-kev <CVE>` prints both.
- Both Limes PLC2Shell pages print JSON-LD dateModified 2026-12-10 (the basis of "last modified on 2026-12-10").
- The BerriAI GHSA-v4p8-mg3p-g94g page prints "Published: 2026-04-21T17:19:18Z · updated 2026-09-15T14:20:40Z" (read fresh this fire).
- verify_in_this_iteration: deltas 1-3 (CODESYS), 8 (Bedag), 12-13 and the class sweep (KEV feed on 14 entries), 14 (Brotli labelled lines), 15 (LiteLLM).

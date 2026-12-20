# Brief verify.iter2.s2: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T1406Z-audit
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T1406Z-audit/scope.iter2.s2.yaml. Write verification.iter2.s2.claims.yaml, verification.iter2.s2.findings.yaml and verification.iter2.s2.notes.yaml under work/2026-12-20T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-20T1406Z-audit iter2.s2` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-20T1406Z-audit --diff --out work/2026-12-20T1406Z-audit/verify.iter2.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce.md (correction, fields body, sectors)
  - entries/2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover.md (correction, fields body, headline, sourcing_note, summary, techniques, title)
  - entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md (update, fields sources, techniques, body)
  - entries/2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline.md (update, fields actions, body, cves, headline, sources, summary, title)
  - entries/2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical.md (correction internal, fields body)
  - entries/2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives.md (update, fields body, cves)
- Run record: runs/2026-12-20/2026-12-20T1406Z-audit.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Audit report: docs/audits/2026-12-20-quality-audit.md belongs to shard s1. Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-20T1406Z-audit --pre-verify at 2026-12-20T17:11:12Z):
  - PASS quote-literal: 8 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 27 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 251 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 132 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 13 page(s) mark none; 6 not in the cache
  - summary: 78 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-20T1406Z-audit <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-20T1406Z-audit/verification.iter1*.findings.yaml and work/2026-12-20T1406Z-audit/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 30. F3 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: The title states 'completes the fixes' as fact. The release notes (https://status.n-able.com/2026/12/14/n-central-2026-4-2-release-notes/) say only 'This release addresses the remaining security issues identified in the November 9 disclosu… | applied: title: 'N-able says 2026.4.2 completes the fixes'
- 31. F3 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: The summary (and the record summary) widen N-able's 'November 9 disclosures' (release notes and blog wording) to 'the November disclosures', in a paragraph that has just described the second disclosure of 2026-11-12 (4EverAble2Shell), whic… | applied: summary and record say 'issues reported in the November 9 disclosures'
- 32. F5 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: No cited page carries 'CNA wording: before 2026.4.1 HF3' or 'task state, times': the sources[] hold no CNA/EUVD record for CVE-2026-129276/-129277/-129278 (the cited ones are EUVD-2026-122942, -122961, -122957 and -151498 to -151505). N-ab… | applied: 'CNA wording' parentheticals removed (all 16 occurrences) and affected strings use Huntress/N-able wording
- 33. F5 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: Same gap as CVE-2026-129278: 'CNA wording: before 2026.4.1 HF3' and 'asset-discovery' (derived from the CNA operation name) are on no cited page; Tenable and the Hotfix 3 notes say 'ServerMMS2 asset data submission missing authentication'.… | applied: 'CNA wording' parentheticals removed (all 16 occurrences) and affected strings use Huntress/N-able wording
- 34. F5 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: Same gap: Huntress carries the 'reading or cancelling pending maintenance actions' impact, but 'CNA wording: before 2026.4.1 HF3' is on no cited page. Cite the CNA record or drop the parenthetical. | applied: 'CNA wording' parentheticals removed (all 16 occurrences) and affected strings use Huntress/N-able wording
- 39. F3 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives: The page's own metadata gives dateModified 2026-12-19T06:07:18Z and its 'Update: No Livepatch for Older Debian Kernels' block carries no date; it says only that CloudLinux 'said on December 18' and 'the latest update on December 18' (the K… | applied: 'The Hacker News added an undated update to its report, modified on 2026-12-19'
- 45. F11 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline: Record-keeping about cves[].affected wording is not a reader-relevant delta and the Update section does not state it; drop the sentence from the reader-facing summary or make it an internal record. | applied: record-keeping sentence dropped from the record summary
- 58. F3 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse: (low confidence) Okta's page, two paragraphs on, says 'We assess that this activity was almost certainly conducted using pentest2browser', and cites ARTEX only as a pattern match to 'prior attacks using ARTEX and similar agentic frameworks… | applied: section adds Okta's pentest2browser assessment
- 95. F11 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover: Record summary narrates the edit ('so that technique is removed; the title names the takeover and the listing'), field-level bookkeeping a reader does not need. State the delta only: CISA lists the flaw as known exploited, and Sansec descr… | applied: headline and summary add the CISA KEV listing; record summary neutral
- 96. F11 2026-08-16/cve-2026-71362-adobe-commerce-customer-account-takeover: Title now says 'listed by CISA as exploited' but headline ('Sansec says its WAF is already blocking attempts') and summary ('Adobe states ... it is not aware of any exploits in the wild') still carry the pre-KEV picture and omit the KEV li… | applied: headline and summary add the CISA KEV listing; record summary neutral
- 97. F3 2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce: (pre-existing) '(defeating double-extension tricks)' ends in the Balbooa changelog citation, which says only 'Uploaded files now receive randomly generated server-side filenames instead of preserving client filenames'. The double-extension… | applied: mySites.guru cited for the double-extension remark
- 98. F11 2026-07-09/cve-2026-56291-balbooa-forms-joomla-unauth-file-upload-rce: The correction removes the claim that the extension runs on municipal and public-sector estates as unsourced, yet `sectors: [public-sector, technology]` still lists public-sector and no cited page names a public-sector install. Also the re… | applied: sectors [technology]; record summary neutral

## Notes from the main agent

- The Zimbra entry (2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited) was restored to its committed state after iteration 1 (findings 56, 64); it carries no record of this run and is out of scope.
- Trend Micro Japan's notice (https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html) dates its title revision in its own table as 2026年12月17日 15:50; the NemesIIS section's "revised its notice on 2026-12-17" rests on that row.
- The LiteLLM and Starlette GitHub advisories print "8.7" and "6.5" as the CVSS overall score on the raw page; the cached trafilatura extract drops that line, so read the raw body (`fetch_source.py --run <run-id> --grep 'CVSS|overall' cached <URL>` shows both copies) before ruling on the restored scores.
- Declined in iteration 1 and not to be re-raised without a new passage: ServiceNow priority high (23), F5 APM rating (71), Abacus T1486 (81), Barracuda priority critical (94).

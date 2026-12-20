# Brief verify.iter2.s7: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T1406Z-audit
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T1406Z-audit/scope.iter2.s7.yaml. Write verification.iter2.s7.claims.yaml, verification.iter2.s7.findings.yaml and verification.iter2.s7.notes.yaml under work/2026-12-20T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-20T1406Z-audit iter2.s7` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-20T1406Z-audit --diff --out work/2026-12-20T1406Z-audit/verify.iter2.s7.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule.md (correction, fields actions, body, summary, title)
  - entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md (update, fields actions, body, cves, headline, sources, summary)
  - entries/2026-11-22/monai-label-path-traversal-zero-day-found-by-cairn-ai-agents.md (update, fields actions, body, headline, sources, summary)
  - entries/2026-11-26/1password-employee-github-account-backend-compromise.md (correction internal, fields event_date)
  - entries/2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol.md (update, fields actions, affected_products, sources, body)
  - entries/2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms.md (improvement internal, fields sources, sourcing_note, body)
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

- 26. F3 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol: The record summary says the revised advisory 'version 4.0.0' adds Easy Modicon M310, HMISCU, BESS, EMO-M and HMI tools. SEVD-2026-341-01's revision table: 3.0.0 (2026-12-09) added Easy Modicon M310; 4.0.0 (2026-12-18) added HMISCU, GP-Pro… | applied: record summary says what version 4.0.0 lists
- 27. F11 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol: Record summary ends 'the action keeps the advisory's possible-impact wording for the web-server flaws', which narrates an edit the section never states (check 10d). Also, the section's delta is products added as affected with fixes only pl… | partial: narration removed from the record summary; the record stays reader-facing because the newly affected products change the reader's action
- 28. F11 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack: The record summary closes 'the summary is cut to the current state', which narrates a length trim; an editorial trim is declared through fields only. Drop that clause. | applied: length-trim clause dropped from the record summary
- 72. F3 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule: Check Point does use the label: the page has an h2 section heading 'FudModule v3.1' (raw HTML and a fresh fetch both carry it), directly above 'Except for a novel, completely different exploit chain, this FudModule's post-exploitation beha… | applied: FudModule v3.1 label restored (Check Point h2 'FudModule v3.1'); section and record summary rewritten
- 73. F4 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule: The updates[] record summary repeats the false 'not v3.1' statement: the cited Check Point post titles its FudModule section 'FudModule v3.1' (h2 in the raw page). Rewrite the summary to match the corrected section. | applied: FudModule v3.1 label restored (Check Point h2 'FudModule v3.1'); section and record summary rewritten
- 75. F11 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule: The reader-facing Correction section and its record summary narrate the edit ('had no source and is removed', 'the label is removed', 'were cut to bring the analysis within its bound') instead of stating the current fact. 'within its bound… | applied: section states Check Point's facts and the earlier advice's lack of basis; record summary neutral
- 80. F4 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities: No cited page names St. Gallen. Abacus's incident page prints only 'Abacus-Platz 1<br>9300 Wittenbach<br>Schweiz' (raw HTML), Netzwoche calls it 'der Ostschweizer Softwarehersteller Abacus' and IT Reseller gives no location. Replace with '… | applied: 'eastern Swiss ERP vendor'
- 81. F4 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities: (low confidence) techniques lists T1486 (Data Encrypted for Impact) while the only cited page says encryption did not happen: 'konnte die Verschlüsselung unserer Server verhindert werden' and the body says the same. T1657 (ransom demand) a… | declined: T1486 kept: the body frames it as an attempted ransomware attack Abacus stopped before encryption
- 82. F11 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities: Exposure line glosses 'sales partners that sell and support Abacus'; the page says only 'Vertriebspartner' (sales partners). 'and support' is not on any cited page. | applied: 'Abacus's sales partners'

## Notes from the main agent

- The Zimbra entry (2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited) was restored to its committed state after iteration 1 (findings 56, 64); it carries no record of this run and is out of scope.
- Trend Micro Japan's notice (https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html) dates its title revision in its own table as 2026年12月17日 15:50; the NemesIIS section's "revised its notice on 2026-12-17" rests on that row.
- The LiteLLM and Starlette GitHub advisories print "8.7" and "6.5" as the CVSS overall score on the raw page; the cached trafilatura extract drops that line, so read the raw body (`fetch_source.py --run <run-id> --grep 'CVSS|overall' cached <URL>` shows both copies) before ruling on the restored scores.
- Declined in iteration 1 and not to be re-raised without a new passage: ServiceNow priority high (23), F5 APM rating (71), Abacus T1486 (81), Barracuda priority critical (94).

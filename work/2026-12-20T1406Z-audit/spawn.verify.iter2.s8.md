# Brief verify.iter2.s8: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-20T1406Z-audit
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-20T1406Z-audit/scope.iter2.s8.yaml. Write verification.iter2.s8.claims.yaml, verification.iter2.s8.findings.yaml and verification.iter2.s8.notes.yaml under work/2026-12-20T1406Z-audit/ and close with `python3 tools/verify_close.py 2026-12-20T1406Z-audit iter2.s8` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-20T1406Z-audit --diff --out work/2026-12-20T1406Z-audit/verify.iter2.s8.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725.md (correction, fields actions, body, cves, sectors, sources, summary, techniques)
  - entries/2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain.md (correction, fields body, headline, sources, summary)
  - entries/2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve.md (improvement internal, fields body)
  - entries/2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting.md (correction, fields body, headline, sources, sourcing_note, summary)
  - entries/2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912.md (correction, fields body, cves, evidence, headline, sources, sourcing_note, summary, techniques, title)
  - entries/2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack.md (correction internal, fields tags)
  - entries/2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine.md (update, fields actions, body, evidence, summary)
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

- 29. F11 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting: The record summary names the edit's mechanics ('corrected in the headline, summary, sourcing note and the 2026-12-20 section'), i.e. field names and record-keeping in a reader-facing correction record. State the current fact only: the FMEP… | applied: record summary states the fact: the FMEP confirmed the attack in its own notice of 2026-12-16
- 38. F3 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912: The surviving sources (NCSC Ireland PDF and EUVD-2026-156454) say only 'The manipulation results in stack-based buffer overflow. The attack may be launched remotely. The exploit has been released to the public and may be used for attacks.'… | applied: title, headline, summary attribute code execution to the removed repository; techniques T1190; Detection rewritten
- 46. F11 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912: The correction summary narrates the edit ('is now stated'); state the current fact instead (the affected range is up to 4.4.6.3 per NCSC Ireland and VulDB's record, and the PoC repository's lower bounds are no longer verifiable). | applied: record summary states the affected range per NCSC Ireland and VulDB
- 65. F3 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain: The only citation on this changed clause is OffSeq, whose page carries the CVE, CWE-96, pre-auth RCE, CVSS 10 and the 2026-09-06 record date (description: 'N-central is vulnerable to a pre-auth remote code execution This issue affects N-ce… | applied: N-able Status cited for Hotfix 4's date, Huntress for the third researcher; OffSeq kept for CVE/CWE/score
- 68. F11 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain: 'in a month' is a rounded, undated duration: Hotfix 1 is dated 2 August (Huntress: 'On August 2, N-able released a hotfix') and Hotfix 4 6 September, 35 days, and the body of the same entry says 'four emergency hotfixes in five weeks'. Use… | applied: headline 'in five weeks'
- 69. F11 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain: The correction record summary narrates the edit ('so the headline, summary and takeaway keep its hedge') and states a fact the 2026-12-20T15:34:08Z section does not ('the timing of the third researcher's report is not dated by any source')… | applied: record summary states the facts without narration
- 105. F4 2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725: Citrix CTX693420 names only ICA and PCoIP: "we recommend running the following commands to terminate all active ICA and PCoIP sessions ... kill icaconnection -all, kill pcoipConnection -all"; Huntress says "Terminate outstanding sessions".… | applied: 'ICA and PCoIP' sessions per CTX693420
- 106. F14 2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725: Huntress: "the session the operator hijacks often belongs to a normal user ... These accounts are often unprivileged." "usually" is a stronger quantifier than the page's "often". Use "often". | applied: 'usually' -> 'often'
- 107. F3 2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725: (low confidence) Huntress's own attribution note: "we cannot say with certainty that the pattern we captured is clearly an IAB or a DragonForce affiliate itself ... We find it likely that the activity we've captured is a common and highly… | applied: summary: 'which Huntress assesses is likely run by an IAB'
- 110. F14 2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: (low confidence) The section says only that "neither source offers a stable first date"; the record summary asserts that none exists, which no cited page says (ENISA gives Dec 16, 2026 and a KEV row is dated 2026-12-16). Write "neither ENI… | applied: record summary: neither source gives a stable first date
- 111. F8 2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725: The rewritten affected list omits a statement of the same Citrix table: "NetScaler ADC and NetScaler Gateway versions 12.1 and 13.0 are now End Of Life (EOL) and are vulnerable. Customers are recommended to upgrade their appliances to one… | applied: EOL 12.1/13.0 added to affected, the action and the section
- 115. F11 2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725: Record summary narrates body trims and citation housekeeping the section does not state; keep the record to the reader-relevant deltas (hedged token persistence, Citrix fixed builds and score, T1550.004, no sectors). | applied: record summary keeps the reader-relevant deltas only

## Notes from the main agent

- The Zimbra entry (2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited) was restored to its committed state after iteration 1 (findings 56, 64); it carries no record of this run and is out of scope.
- Trend Micro Japan's notice (https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html) dates its title revision in its own table as 2026年12月17日 15:50; the NemesIIS section's "revised its notice on 2026-12-17" rests on that row.
- The LiteLLM and Starlette GitHub advisories print "8.7" and "6.5" as the CVSS overall score on the raw page; the cached trafilatura extract drops that line, so read the raw body (`fetch_source.py --run <run-id> --grep 'CVSS|overall' cached <URL>` shows both copies) before ruling on the restored scores.
- Declined in iteration 1 and not to be re-raised without a new passage: ServiceNow priority high (23), F5 APM rating (71), Abacus T1486 (81), Barracuda priority critical (94).

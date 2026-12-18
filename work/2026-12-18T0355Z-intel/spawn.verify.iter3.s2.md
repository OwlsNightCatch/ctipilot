# Brief verify.iter3.s2: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-18T0355Z-intel/scope.iter3.s2.yaml. Write verification.iter3.s2.claims.yaml, verification.iter3.s2.findings.yaml and verification.iter3.s2.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter3.s2` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-18T0355Z-intel --diff --out work/2026-12-18T0355Z-intel/verify.iter3.s2.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve.md (update, fields actions, body, cves, headline, sources, sourcing_note, summary, tags, techniques)
- Run record: runs/2026-12-18/2026-12-18T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-18T0355Z-intel --pre-verify at 2026-12-18T05:19:07Z):
  - PASS quote-literal: 15 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 22 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 130 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 100 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 12 page(s) mark none; 4 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-18T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-18T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-18T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 2. F3 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve: The per-CVE tracker page (https://github.com/jburgess-r7/zimbra-vulnerability-tracker/blob/main/vulnerabilities/CVE-2026-93645.md) separates the two: "confirmed_vulnerable | ZCS 10.1.16, 10.1.21, 10.1.22 and 10.1.23 Network Edition on Ubun… | applied: Zimbra cves[CVE-2026-93645].affected: ZCS 10.1.0 through 10.1.23, introduced release unknown, with the four tested builds as the confirmation set (tracker page re-read).
- 3. F8 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve: Zimbra's own ZCS 10.1.23 release notes (https://wiki.zimbra.com/wiki/Zimbra_Releases/10.1.23, release date Dec 17, 2026, read fresh) list under Security Fixes: "Fixed a local privilege escalation vulnerability by restricting sudo permissio… | applied: Zimbra: 10.1.23 release notes added to sources[] (date 2026-12-17) and cited in the update section; cves[CVE-2026-93640].fixed names the vendor's zmunbound sudo restriction beside Rapid7's incomplete-fix finding.
- 4. F3 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve: (low confidence) Rapid7's part 4 Overview says the Postfix, mailbox-startup and statistics-log findings "each provide arbitrary root command execution. The fourth flaw uses Zimbra's DNS-cache wrapper to read protected files and create or a… | applied: Zimbra summary, record summary and section: three escalations to root command execution and a fourth that reads and writes root-owned files.
- 8. F14 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based: (low confidence) Inside IT (https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217) says only 'Der genaue Ablauf sei Gegenstand der laufenden forensischen Analysen' and names no vector, actor or data, but the sourcing_note… | applied: Ti&m body and summary bounded to "Inside IT names/reports no vector, actor or data".

## Notes from the main agent

Iteration 2 left 31 findings (4 truth, 4 editorial); remediation.iter2.txt records one decision each, all applied. Check each applied fix against its cited passage first. Class sweep done by the main agent beyond the findings: "no source ..." quantifiers in the SIG, Ti&m, FileMaker and PingAM entries were bounded to the pages read ("neither outlet", "Inside IT names no", "no cited page").

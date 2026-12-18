# Brief verify.iter4.s7: cold-reader verification, iteration 4, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 4, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-18T0355Z-intel/scope.iter4.s7.yaml. Write verification.iter4.s7.claims.yaml, verification.iter4.s7.findings.yaml and verification.iter4.s7.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter4.s7` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-18T0355Z-intel --diff --out work/2026-12-18T0355Z-intel/verify.iter4.s7.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md (update, fields entities, references, sources, techniques)
  - entries/2026-12-17/cve-2026-151754-barracuda-email-security-gateway.md (update internal, fields cves, evidence, sources, tags)
- Run record: runs/2026-12-18/2026-12-18T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-18T0355Z-intel --pre-verify at 2026-12-18T05:32:56Z):
  - PASS quote-literal: 16 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 24 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 131 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 100 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 13 page(s) mark none; 4 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-18T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-18T0355Z-intel/verification.iter3*.findings.yaml and work/2026-12-18T0355Z-intel/remediation.iter3.txt (check each fix first).

## Deltas

Iteration 3 findings on this brief's entries, numbered as in remediation.iter3.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 13. F2 2026-12-17/cve-2026-151754-barracuda-email-security-gateway: The new corroborating source (and the evidence[] source_url for the quote 'Barracuda Email Security Gateway OS Command Injection Vulnerability') is the whole-catalogue KEV feed (catalogVersion 2026.12.17, count 1853), a listing index and n… | applied: Barracuda KEV source and evidence re-pointed to CISA's 2026-12-17 alert page (read, lists the CVE line verbatim); Drupal swept the same way. PingAM and FileMaker keep the KEV feed because their quotes come from its shortDescription row, wh…
- 22. F11 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse: advisory: with Okta as the subject of the sentence, 'its TTPs and infrastructure' reads as Okta's own; the page's words are 'some TTPs and infrastructure of this activity are similar to reporting from CrowdStrike on VAPOR PANDA'. Write 'th… | applied: ARTEX "the cluster's TTPs" per Okta's wording.
- 23. F11 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse: advisory: placed after the ARTEX link it can be read as the access vector of the ARTEX intrusions, yet The Register (https://www.theregister.com/cyber-crime/2026/12/17/inception-joins-the-artex-hacking-party/5317534) says 'the threat hunte… | applied: ARTEX Unit 42 vector clause rewritten as The Register's report that the hunters do not know whether the intruders came in by a fake help-desk call or by using the framework.

## Notes from the main agent

- SIG Geneva: SIG's own notice (ww2.sig-ge.ch/vol-donnees) prints no date; its source date is the day it was read (2026-12-18). The Keystone-ATS relay via bluewin and 20 Minutes carry SIG's 2026-12-17 statement.
- Barracuda and Drupal (internal records): the KEV source is CISA's 2026-12-17 alert page "CISA Adds Three Known Exploited Vulnerabilities to Catalog", which lists the Barracuda, Drupal and PingAM CVE lines. PingAM and FileMaker keep the KEV feed JSON as source because their quotes come from its shortDescription row.
- Mitel: the revised advisory page no longer names the hardening script for MiCollab v10.2 SP1 FP2 and v9.8 SP3 FP2; the section says so neutrally.
- Zimbra: the CVE record (updated 2026-12-10) lists 10.1.16 to 10.1.21 as affected; Rapid7 confirmed CVE-2026-93645 on 10.1.16, 10.1.21, 10.1.22 and 10.1.23.
- Redis, HashiCorp, FortiWeb: living pages; dates in prose are update dates, source dates stay the first publication dates.

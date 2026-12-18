# Brief verify.iter3.s7: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-18T0355Z-intel/scope.iter3.s7.yaml. Write verification.iter3.s7.claims.yaml, verification.iter3.s7.findings.yaml and verification.iter3.s7.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter3.s7` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-18T0355Z-intel --diff --out work/2026-12-18T0355Z-intel/verify.iter3.s7.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md (update, fields entities, references, sources, techniques)
  - entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md (update, fields body)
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

- 28. F8 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse: The 2026-12-18 section drops the sentence that follows on the same Okta page (https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/): 'In addition to CrowdStrike’s prior research that… | applied: ARTEX section: Okta's statement that several IP addresses from Wiz's ARTEX research are in the O-UNC-103 cluster.
- 29. F13 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3: (low confidence) ENISA's record (https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-159596) says only 'The issue has been exploited in the wild.' and names no basis; mySites.guru says 'We forwarded the report to the Joomla Security Strik… | applied: Joomla sourcing_note: ENISA repeats the CNA's exploited-in-the-wild statement without naming a basis.
- 30. F11 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3: mySites.guru (https://mysites.guru/blog/regular-labs-library-joomla-3-file-include-cve-2026-149344/) describes 'an IMAP password-guessing script against a third-party mailbox' started from the compromised server (981 attempts), which the e… | applied: Joomla techniques: T1110.001 added (IMAP password guessing from the compromised server).
- 31. F11 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse: The new section names VAPOR PANDA with no pointer to the store's own entry 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (CrowdStrike, VAPOR PANDA runs ARTEX), which is not in references[]. Advisory: add it to references… | applied: ARTEX references[]: the VAPOR PANDA entry added.

## Notes from the main agent

Iteration 2 left 31 findings (4 truth, 4 editorial); remediation.iter2.txt records one decision each, all applied. Check each applied fix against its cited passage first. Class sweep done by the main agent beyond the findings: "no source ..." quantifiers in the SIG, Ti&m, FileMaker and PingAM entries were bounded to the pages read ("neither outlet", "Inside IT names no", "no cited page").

# Brief verify.iter3.s5: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-18T0355Z-intel/scope.iter3.s5.yaml. Write verification.iter3.s5.claims.yaml, verification.iter3.s5.findings.yaml and verification.iter3.s5.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter3.s5` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-18T0355Z-intel --diff --out work/2026-12-18T0355Z-intel/verify.iter3.s5.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net.md (update, fields affected_products, entities, sources)
  - entries/2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access.md (update internal, fields cves, evidence, sources, sourcing_note, tags, verification)
  - entries/2026-12-17/redis-development-systems-compromised-secret-dumping-github.md (update, fields actions, body, evidence, headline, priority, sourcing_note, summary)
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

- 16. F3 2026-12-17/redis-development-systems-compromised-secret-dumping-github: (low confidence) Redis writes 'New Redis releases are paused while we restore our build and release systems with new credentials and signing keys held outside those systems'. 'Rebuilt' is a different act from 'restore'; the section body ke… | applied: Redis summary: "restored" for the build systems.
- 17. F3 2026-12-17/redis-development-systems-compromised-secret-dumping-github: (low confidence) Same wording as the summary: the page says 'restore our build and release systems', not rebuild. | applied: Redis record summary: "restored".
- 18. F18 2026-12-17/redis-development-systems-compromised-secret-dumping-github: (low confidence) The post says 'remove the old signing key and configure the new one ... (see the APT and RPM instructions in the December 16 update below)', but the cached and a fresh read of the post carry no APT or RPM key steps: the 16… | applied: Redis actions[0]: the post points to APT and RPM instructions but the page carries no key steps as of 2026-12-18 (page re-read), so the action says to take them from Redis.
- 19. F9 2026-12-17/redis-development-systems-compromised-secret-dumping-github: (low confidence) The entry cites Aikido, whose page still advises 'keep automatic upgrades of Redis software suspended and stay pinned to versions released before 14 December', while Redis's 2026-12-17 update says 'you do not need to roll… | applied: Redis update section: Aikido's 2026-12-16 pin advice predates Redis's review, which says no rollback, pinning or reinstall is needed.
- 25. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: ESET (https://www.eset.com/blog/en/research/iis-servers-siege-week-nemesiis-exploitation/) says 'scans for vulnerable IIS servers worldwide began as early as December 4th, or four days before Microsoft disclosed the flaw'. The clause drops… | applied: NemesIIS section: "as early as 2026-12-04".
- 26. F3 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net: Record summary drops two bounds the ESET page carries and the section keeps in part: 'scans ... began as early as December 4th' and 'at least three China-aligned advanced persistent threat (APT) groups'. Write 'scanning from as early as fo… | applied: NemesIIS record summary: "as early as four days before disclosure and at least three China-aligned groups".

## Notes from the main agent

Iteration 2 left 31 findings (4 truth, 4 editorial); remediation.iter2.txt records one decision each, all applied. Check each applied fix against its cited passage first. Class sweep done by the main agent beyond the findings: "no source ..." quantifiers in the SIG, Ti&m, FileMaker and PingAM entries were bounded to the pages read ("neither outlet", "Inside IT names no", "no cited page").

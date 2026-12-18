# Brief verify.iter2.s4: cold-reader verification, iteration 2, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-18T0355Z-intel
- Iteration: 2, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-18T0355Z-intel/scope.iter2.s4.yaml. Write verification.iter2.s4.claims.yaml, verification.iter2.s4.findings.yaml and verification.iter2.s4.notes.yaml under work/2026-12-18T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-18T0355Z-intel iter2.s4` in the same call: it renders the report and prints the lines you return.
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-18T0355Z-intel --diff --out work/2026-12-18T0355Z-intel/verify.iter2.s4.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws.md (update, fields body)
  - entries/2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed.md (update, fields actions, body, evidence, headline, sources, sourcing_note, summary, title)
  - entries/2026-12-17/redis-development-systems-compromised-secret-dumping-github.md (update, fields actions, body, evidence, headline, priority, sourcing_note, summary)
- Run record: runs/2026-12-18/2026-12-18T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-18T0355Z-intel --pre-verify at 2026-12-18T05:07:15Z):
  - PASS quote-literal: 15 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431), so the verifier checks these by hand
  - PASS citation-cve: 22 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 125 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 97 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 10 source date(s) match the publication date their page marks; 11 page(s) mark none; 4 not in the cache
  - summary: 75 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-18T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-18T0355Z-intel/verification.iter1*.findings.yaml and work/2026-12-18T0355Z-intel/remediation.iter1.txt (check each fix first).

## Deltas

Iteration 1 findings on this brief's entries, numbered as in remediation.iter1.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 19. F3 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws: The record summary calls the Private 5G Dashboard fix new, but the 2026-12-02 section already stated "the Private 5G Management Dashboard 1.25.2.2 and below, fixed in 1.25.2.3 and above", and this fire's section says "The Private 5G Manage… | applied: nginx record summary dropped the Private 5G Dashboard; new fixes are Central On-Premises and ArubaOS-CX only.
- 32. F4 2026-12-17/redis-development-systems-compromised-secret-dumping-github: The entry's own cited pages carry independent release checks. Aikido (https://www.aikido.dev/blog/redis-github-accounts-compromised): "We checked releases across the Redis orgs since 7 December. Each repo's usual authors or release bots pu… | applied: Redis: sourcing_note now credits Aikido's and StepSecurity's partial public-record checks through 2026-12-16.
- 33. F4 2026-12-17/redis-development-systems-compromised-secret-dumping-github: Same defect as the sourcing_note: the cited StepSecurity page says "Nothing released since the attack traces to the attacker" and the cited Aikido page says "We checked releases across the Redis orgs since 7 December. Each repo's usual aut… | applied: Redis: update-section closing sentence rewritten the same way (passages re-read on both pages).
- 34. F9 2026-12-17/redis-development-systems-compromised-secret-dumping-github: The redis.io update says the workflows in the public Search, RedisJSON and Time Series repositories never ran ("GitHub held them for approval and none were approved"). Aikido, cited in the unchanged paragraph, assesses "that the workflows… | applied: Redis: main analysis dates Aikido's assessment (2026-12-16); update section reconciles it with Redis's statement that the three module workflows never ran and notes Redis does not say what it found elsewhere.
- 36. F3 2026-12-17/redis-development-systems-compromised-secret-dumping-github: (low confidence) StepSecurity's sentence is a conditional written 2026-12-16 before the rotation: "If the key did leave CI, Redis would have to ship a new key and every user would have to import it: APT users pin the current one in `/usr/s… | applied: Redis actions[0]: StepSecurity-attributed key paths replaced by "follow the APT and RPM instructions in Redis's incident post".
- 42. F3 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: HashiCorp's 2026-12-17 update says 'We have found no evidence that customer data within the HCP Terraform platform was accessed through a compromise of the platform or its cryptographic systems.' That bounds the finding to customer data ac… | applied: HashiCorp: headline now "no evidence of customer-data access via the platform, but customer API tokens possibly misused" (119 chars); title and summary already carry the bulletin's scope.
- 43. F5 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: No cited page names 'team and user tokens' (grep of the HashiCorp bulletin, both Aikido pages and both StepSecurity pages: no 'team token' or 'user token'). The bulletin says 'customer API tokens' only. The aikido hcp-terraform-unauthorize… | applied: HashiCorp: "customer API tokens", the review advice attributed to the reader-facing derivation, in actions[] and takeaway.
- 44. F5 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: Same gap in the body: the only citation is the HashiCorp bulletin, which advises customers about 'customer API tokens' and audit retention to 2026-12-28 but names no 'team and user tokens', and does not advise reviewing the audit trail or… | applied: HashiCorp: team and user tokens wording removed everywhere.
- 45. F11 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed: The entry now carries a 2026-12-17 update and the bulletin read in this run (updated 2026-12-17, 20:22 UTC) still lists the pin and pause-upgrades precautions (2026-12-07 and 2026-12-08 blocks) and withdraws nothing, so the as-of date can… | applied: HashiCorp: pin advice dated "as of 2026-12-17" in body and summary.

## Notes from the main agent

Iteration 1 left 51 numbered findings; remediation.iter1.txt records one decision each (50 applied, #11 declined: `probe.failed` is generated by run_record.py fill as the failed plus stale-feed sources, so calif-codex belongs there). Check every applied fix against the cited passage first. Entries touched by a fix text that a class sweep finds on a sibling surface (headline, summary, immediate_action, actions[], sourcing_note, record summary and section, run-record notes) count as the same defect.

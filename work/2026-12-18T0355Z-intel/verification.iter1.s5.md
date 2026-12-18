**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-18T04:50:44Z · ended_at=2026-12-18T04:55:58Z · duration_seconds=314

## Verification report: 2026-12-18T0355Z-intel (iter1.s5, role first)

### F3 Citation does not support the claim

#4 · 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3 · claim dc4cbb2e3d · "sourcing_note: "ENISA's record carries no exploited flag" (low confidence)"
  (low confidence) The ENISA record's description says "The issue has been exploited in the wild." and its vector sets E:A (the entry's own body says so), so a reader takes "no exploited flag" as the record not reporting exploitation. EUVD's structured data has no separate exploited field, which may be what the note means. Say instead that ENISA's record repeats the CNA's statement that the issue has been exploited in the wild and rests on the same report.
  class: exploitation

#5 · 2026-12-17/redis-development-systems-compromised-secret-dumping-github · claim 283d34ddca · "actions[0]: "(StepSecurity: APT users pin the current key in /usr/share/keyrings/redis-archive-keyring.gpg, RPM users run rpm --import)" (low confidence)"
  (low confidence) StepSecurity's sentence is a conditional written 2026-12-16 before the rotation: "If the key did leave CI, Redis would have to ship a new key and every user would have to import it: APT users pin the current one in `/usr/share/keyrings/redis-archive-keyring.gpg`, and RPM users import it with `rpm --import`." It is not StepSecurity's instruction for Redis's replacement keys, and Redis created separate APT and RPM keys and points to its own APT and RPM instructions, which the cached Redis page does not carry. Attribute the paths as StepSecurity's description of the mechanism, or cite Redis's instructions.
  class: modality

### F4 Unsupported / hallucinated facts

#1 · 2026-12-17/redis-development-systems-compromised-secret-dumping-github · claim 10a863faf7 · "sourcing_note: "no independent check of the no-tampering finding was read""
  The entry's own cited pages carry independent release checks. Aikido (https://www.aikido.dev/blog/redis-github-accounts-compromised): "We checked releases across the Redis orgs since 7 December. Each repo's usual authors or release bots published all of them." StepSecurity (https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline): "Nothing released since the attack traces to the attacker. We found no new Docker image, APT or RPM index, crate, PyPI release or module tag since the attack". Both are partial public-record checks dated 2026-12-16, before Redis's 2026-12-17 review, but they are independent checks of the same question. Reword to say they found no release traceable to the attacker as of 2026-12-16 and that Redis's conclusion on non-public storage rests on its own audit records.
  class: scope

#2 · 2026-12-17/redis-development-systems-compromised-secret-dumping-github · claim 8c62726393 · "## Update section: "These are Redis's own findings, and no independent check of them was read.""
  Same defect as the sourcing_note: the cited StepSecurity page says "Nothing released since the attack traces to the attacker" and the cited Aikido page says "We checked releases across the Redis orgs since 7 December. Each repo's usual authors or release bots published all of them." Both predate Redis's 2026-12-17 post and cover public records only, so the sentence should say the independent checks are earlier and partial rather than that none was read.
  class: scope

### F8 Needs more research

#6 · 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3 · "**Detection:** "web access logs for requests to the Joomla AJAX entry point naming the Regular Labs plugin, and for query strings that mention the PEAR command script or `config-`""
  The mySites.guru page gives the log signature the entry drops: "Requests with `option=com_ajax&plugin=regularlabs`, or to `/component/ajax/`, whose query string has `rlatt_` parameters and a `&+` sequence." The SEF route `/component/ajax/` is the one the page says got past the first guard plugin, so a hunt that keys only on the AJAX entry point misses it. Add the SEF route and the `rlatt_` parameter to the Detection line.
  class: scope

### F9 Surface contradiction

#3 · 2026-12-17/redis-development-systems-compromised-secret-dumping-github · "main analysis: "Aikido assesses that the workflows likely ran and that the actor likely obtained the secrets" and "workflow runs were deleted afterwards" versus update section: "The malicious workflows added to the public Redis Search, RedisJSON and Redis Time Series repositories never ran, because GitHub held them for approval and none was approved""
  The redis.io update says the workflows in the public Search, RedisJSON and Time Series repositories never ran ("GitHub held them for approval and none were approved"). Aikido, cited in the unchanged paragraph, assesses "that the workflows likely ran and that the threat actor obtained the secrets" for the public repos ("Redis has since confirmed that the workflows ran in its internal repos ... The factors below cover the public repos"), and StepSecurity infers deleted runs (RediSearch "runs #1 to #4 existed and were deleted"). The entry places the two accounts side by side without saying Redis's finding contradicts Aikido's assessment for those three repositories and does not say what Redis found for the other six. Add the reconciliation to the update section or qualify the Aikido sentence.
  class: scope

### Verdict

NEEDS_FIXES (truth: 2, editorial: 2, advisory: 2)

Coverage: no missed angle found in shard s5 scope (whole-run checks 19 and 20 belong to shard s1)
Claims: 34 in scope, 34 with a verdict row (F3 2, F4 2, ok 30)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-17/redis-development-systems-compromised-secret-dumping-github
  claim_id: 10a863faf7
  url_or_quote: 'sourcing_note: "no independent check of the no-tampering finding was read"'
  summary: 'The entry''s own cited pages carry independent release checks. Aikido (https://www.aikido.dev/blog/redis-github-accounts-compromised): "We checked releases across the Redis orgs since 7 December. Each repo''s usual authors or release bots published all of them." StepSecurity (https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline): "Nothing released since the attack traces to the attacker. We found no new Docker image, APT or RPM index, crate, PyPI release or module tag since the attack". Both are partial public-record checks dated 2026-12-16, before Redis''s 2026-12-17 review, but they are independent checks of the same question. Reword to say they found no release traceable to the attacker as of 2026-12-16 and that Redis''s conclusion on non-public storage rests on its own audit records.'
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-17/redis-development-systems-compromised-secret-dumping-github
  claim_id: 8c62726393
  url_or_quote: '## Update section: "These are Redis''s own findings, and no independent check of them was read."'
  summary: 'Same defect as the sourcing_note: the cited StepSecurity page says "Nothing released since the attack traces to the attacker" and the cited Aikido page says "We checked releases across the Redis orgs since 7 December. Each repo''s usual authors or release bots published all of them." Both predate Redis''s 2026-12-17 post and cover public records only, so the sentence should say the independent checks are earlier and partial rather than that none was read.'
- code: F9
  category: surface-contradiction
  class: scope
  entry: 2026-12-17/redis-development-systems-compromised-secret-dumping-github
  url_or_quote: 'main analysis: "Aikido assesses that the workflows likely ran and that the actor likely obtained the secrets" and "workflow runs were deleted afterwards" versus update section: "The malicious workflows added to the public Redis Search, RedisJSON and Redis Time Series repositories never ran, because GitHub held them for approval and none was approved"'
  summary: 'The redis.io update says the workflows in the public Search, RedisJSON and Time Series repositories never ran ("GitHub held them for approval and none were approved"). Aikido, cited in the unchanged paragraph, assesses "that the workflows likely ran and that the threat actor obtained the secrets" for the public repos ("Redis has since confirmed that the workflows ran in its internal repos ... The factors below cover the public repos"), and StepSecurity infers deleted runs (RediSearch "runs #1 to #4 existed and were deleted"). The entry places the two accounts side by side without saying Redis''s finding contradicts Aikido''s assessment for those three repositories and does not say what Redis found for the other six. Add the reconciliation to the update section or qualify the Aikido sentence.'
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3
  claim_id: dc4cbb2e3d
  url_or_quote: 'sourcing_note: "ENISA''s record carries no exploited flag" (low confidence)'
  summary: (low confidence) The ENISA record's description says "The issue has been exploited in the wild." and its vector sets E:A (the entry's own body says so), so a reader takes "no exploited flag" as the record not reporting exploitation. EUVD's structured data has no separate exploited field, which may be what the note means. Say instead that ENISA's record repeats the CNA's statement that the issue has been exploited in the wild and rests on the same report.
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-17/redis-development-systems-compromised-secret-dumping-github
  claim_id: 283d34ddca
  url_or_quote: 'actions[0]: "(StepSecurity: APT users pin the current key in /usr/share/keyrings/redis-archive-keyring.gpg, RPM users run rpm --import)" (low confidence)'
  summary: '(low confidence) StepSecurity''s sentence is a conditional written 2026-12-16 before the rotation: "If the key did leave CI, Redis would have to ship a new key and every user would have to import it: APT users pin the current one in `/usr/share/keyrings/redis-archive-keyring.gpg`, and RPM users import it with `rpm --import`." It is not StepSecurity''s instruction for Redis''s replacement keys, and Redis created separate APT and RPM keys and points to its own APT and RPM instructions, which the cached Redis page does not carry. Attribute the paths as StepSecurity''s description of the mechanism, or cite Redis''s instructions.'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-18/cve-2026-149344-regular-labs-library-for-joomla-3
  url_or_quote: '**Detection:** "web access logs for requests to the Joomla AJAX entry point naming the Regular Labs plugin, and for query strings that mention the PEAR command script or `config-`"'
  summary: 'The mySites.guru page gives the log signature the entry drops: "Requests with `option=com_ajax&plugin=regularlabs`, or to `/component/ajax/`, whose query string has `rlatt_` parameters and a `&+` sequence." The SEF route `/component/ajax/` is the one the page says got past the first guard plugin, so a hunt that keys only on the AJAX entry point misses it. Add the SEF route and the `rlatt_` parameter to the Detection line.'
```

## Retro

The scope's pre-located passages matched the claims well; the pages block listed each cached body so one read per page sufficed.
The Redis post refers to APT and RPM instructions in its 16 December update that neither cached copy carries; a note on collapsed page sections in the scope would save a fresh fetch.
none beyond that

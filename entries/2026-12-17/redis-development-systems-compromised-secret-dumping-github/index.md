---
schema: 1
kind: incident
title: "Redis development systems compromised: secret-dumping GitHub Actions workflows pushed to nine public repositories, package-signing keys replaced"
headline: "Redis breach: no Redis software was modified, but remove the old packages.redis.io key before your next install"
summary: >
  Redis says an attacker used compromised GitHub tokens on 2026-12-14 to add malicious workflows to public and internal repositories, exposing a limited number of credentials. Its release review, completed 2026-12-17, found the attacker did not modify, replace or publish any Redis software, and Redis says no rollback, pinning or reinstall is needed. Redis replaced its package-signing keys and re-signed packages.redis.io, so users of that repository must remove the old key and configure the new one before their next install or update; as of Redis's 2026-12-17 update, new releases are paused while build systems are restored.
discovered_at: "2026-12-17T04:28:37Z"
updated_at: "2026-12-18T04:42:22Z"
event_date: "2026-12-14"
run_id: 2026-12-17T0355Z-intel
priority: notable
immediate_action: null
tags: [supply-chain, data-breach]
regions: [global]
sectors: [technology]
entities: ["incident:redis-development-systems-compromise-2026-12"]
techniques: [T1677, T1550.001]
affected_products: ["Redis Open Source", "GitHub Actions"]
cves: []
sources:
  - url: "https://redis.io/blog/security-incident-redis-development-systems-122026/"
    publisher: "Redis"
    date: "2026-12-16"
    role: primary
  - url: "https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline"
    publisher: "StepSecurity"
    date: "2026-12-16"
    role: corroborating
  - url: "https://www.aikido.dev/blog/redis-github-accounts-compromised"
    publisher: "Aikido Security"
    date: "2026-12-16"
    role: corroborating
closed_sources: []
evidence:
  - quote: "On December 14, an attacker used compromised GitHub tokens to add malicious workflows to public and internal Redis repositories."
    publisher: "Redis"
    source_url: "https://redis.io/blog/security-incident-redis-development-systems-122026/"
  - quote: "The attacker did not modify, replace, or publish any Redis software."
    publisher: "Redis"
    source_url: "https://redis.io/blog/security-incident-redis-development-systems-122026/"
verification: multi-source
sourcing_note: >
  Redis states the incident and its own release-review result, which for non-public storage rests on its own audit records, while Aikido's and StepSecurity's partial public-record release checks through 2026-12-16 found no release traceable to the attacker. StepSecurity reconstructs the pushes from public GitHub records, Aikido's view that the workflows ran is its own assessment and Redis contradicts it for three public repositories, and Redis does not say how the tokens were obtained.
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "Before the next Redis install or update from packages.redis.io, remove the old signing key and configure Redis's replacement (Redis's post points to APT and RPM instructions but carries no key steps on the page as of 2026-12-18, so take them from Redis), keeping APT signature verification enabled; Redis says no rollback, pinning or reinstall of Redis itself is needed."
updates:
  - at: "2026-12-18T04:42:22Z"
    run_id: 2026-12-18T0355Z-intel
    type: update
    summary: >
      Redis's completed release review found that the attacker did not modify, replace or publish any
      Redis software, so the earlier "no confirmed tampering" status is now a finding and the only
      customer step is swapping the packages.redis.io signing key. New Redis releases are paused while its
      build systems are restored.
    fields: [actions, body, evidence, headline, priority, sourcing_note, summary]
migrated_from: null
---

Redis says that on 2026-12-13 an attacker reached a service it uses to manage software test results and used a compromised access key to read stored credentials, and that on 2026-12-14 the attacker used compromised GitHub tokens to add malicious workflows to public and internal Redis repositories ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). The workflows ran in internal repositories and exposed a limited number of credentials, and Redis disabled GitHub Actions in the nine public repositories where it found malicious workflow files, which include projects that provide the Search, JSON and Time Series features of Redis 8 and Redis Stack ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). StepSecurity reconstructs from public records that one account pushed 27 commits to nine repositories, a probe and then 26 that add a secret-dumping workflow, and that workflow runs were deleted afterwards ([StepSecurity, 2026-12-16](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline)); Aikido assessed on 2026-12-16 that the workflows likely ran and that the actor likely obtained the secrets ([Aikido Security, 2026-12-16](https://www.aikido.dev/blog/redis-github-accounts-compromised)). Redis's review of its software releases, completed 2026-12-17, found that the attacker did not modify, replace or publish any Redis software, and Redis does not say how the tokens were obtained ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)).

Redis replaced its previous Open Source signing key, created separate signing keys for APT and RPM, and re-signed the APT repository metadata and the RPM packages currently at packages.redis.io ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). StepSecurity adds that the payloads pushed to one public repository targeted a Build environment with no branch rule and no reviewers, whose 8 December release log shows a job importing the private key that signs the APT indexes ([StepSecurity, 2026-12-16](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline)).

**Exposure:** a host that installs or updates Redis from packages.redis.io through APT or RPM, which Redis tells to remove the old key and configure the replacement before the next install or update ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). Redis also says the attacker retrieved 8.4 MB of backup data from 26 entry-level Redis databases bought through third-party services, whose owners it contacted directly, and that its Redis Cloud Terraform provider version 2.21.0, published on 2026-12-14, was verified clean, per Redis's 2026-12-17 23:26 UTC update ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). A GitHub Actions estate is in the same position as Redis was where a secret sits in an environment without a branch limit or an independent reviewer, since StepSecurity says an environment protects a secret only if it limits which branches can use it or needs a reviewer the attacker does not control ([StepSecurity, 2026-12-16](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline)).

**Detection:** GitHub audit-log and workflow-run telemetry is the class that shows this activity. Redis used the audit logs to identify the credentials passed to the malicious jobs and reviewed the audit records for deleted runs ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)); StepSecurity found the deleted runs as gaps in run numbering and advises listing runs per workflow, not per repository, and warns that on GitHub Enterprise Cloud the audit log keeps Git events for seven days ([StepSecurity, 2026-12-16](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline)).

**Defender takeaway:** if you install or update Redis from packages.redis.io, swap the old signing key for Redis's replacement before the next package operation and keep signature verification on, as Redis advises ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)); as of its 2026-12-17 update Redis says no rollback, pinning or reinstall is needed and that new releases are paused until its build pipelines are restored ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)); in your own GitHub estate, check that no secret that signs or publishes sits in an environment any pushed branch can use.

## Update — 2026-12-18T04:42:22Z

Redis updated its incident post at 2026-12-17 23:26 UTC with the result of its release review: the attacker did not modify, replace or publish any Redis software, across Redis Open Source, Redis Software, Redis Cloud, its modules, the official container images, the client libraries and the Redis Cloud Terraform provider, and customers need not roll back, pin or reinstall any version ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). The 2026-12-16 post had reported no confirmed tampering while the review continued ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)).

The malicious workflows added to the public Redis Search, RedisJSON and Redis Time Series repositories never ran, because GitHub held them for approval and none was approved ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). That differs from Aikido's 2026-12-16 assessment that the workflows likely ran ([Aikido Security, 2026-12-16](https://www.aikido.dev/blog/redis-github-accounts-compromised)), and Redis does not say what it found for the other public repositories where it disabled Actions. Redis deployed no Redis Cloud release during the incident and found no attacker access to the systems that run customer databases ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). It verified Terraform provider 2.21.0 as clean by reviewing every commit since 2.20.0, validating the release signature and matching all 13 platform archives to signed checksums and registry records ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)).

The one customer step left is the signing-key swap for packages.redis.io, and new Redis releases are paused while Redis restores its build and release systems with new credentials and signing keys held outside them, resuming as each pipeline is restored ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). The review is Redis's own: Aikido and StepSecurity ran partial checks of public releases through 2026-12-16 and found none traceable to the attacker ([Aikido Security, 2026-12-16](https://www.aikido.dev/blog/redis-github-accounts-compromised); [StepSecurity, 2026-12-16](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline)), while Redis's conclusion on non-public storage rests on its own audit records. Aikido's advice of 2026-12-16 to stay pinned to versions released before 2026-12-14 predates Redis's review, which says no rollback, pinning or reinstall is needed.

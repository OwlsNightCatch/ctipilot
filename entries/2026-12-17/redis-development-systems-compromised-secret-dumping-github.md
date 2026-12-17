---
schema: 1
kind: incident
title: "Redis development systems compromised: secret-dumping GitHub Actions workflows pushed to nine public repositories, package-signing keys replaced"
headline: "Redis breach: replace the old packages.redis.io key before the next install; no tampering confirmed as of 2026-12-16"
summary: >
  Redis says an attacker used compromised GitHub tokens on 2026-12-14 to add malicious workflows to public and internal repositories, exposing a limited number of credentials. Redis replaced its Open Source package-signing key, created separate APT and RPM keys and re-signed packages.redis.io, tells users to remove the old key and configure the replacement before their next install or update, and reports no confirmed tampering of packages or container images as of 2026-12-16.
discovered_at: "2026-12-17T04:28:37Z"
updated_at: null
event_date: "2026-12-14"
run_id: 2026-12-17T0355Z-intel
priority: high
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
  - quote: "To date, we have no confirmed tampering of Redis packages or container images in the distribution logs and Docker Hub activity we reviewed."
    publisher: "Redis"
    source_url: "https://redis.io/blog/security-incident-redis-development-systems-122026/"
verification: multi-source
sourcing_note: >
  Redis states the incident for its own systems and StepSecurity reconstructs the workflow pushes from public GitHub records; Aikido's view that the workflows ran is its own assessment, and Redis does not say how the tokens were obtained.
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
  - "Before the next Redis install or update from packages.redis.io, remove the old signing key (StepSecurity lists its fingerprint) and configure Redis's replacement (StepSecurity: APT users pin the current key in /usr/share/keyrings/redis-archive-keyring.gpg, RPM users run rpm --import), keep APT signature verification enabled and, until Redis says whether the old key was exposed, pin package versions and checksums or install from your own mirror, because Redis replaced its signing keys after the compromise of its development systems."
updates: []
migrated_from: null
---

Redis says that on 2026-12-13 an attacker reached a service it uses to manage software test results and used a compromised access key to read stored credentials, and that on 2026-12-14 the attacker used compromised GitHub tokens to add malicious workflows to public and internal Redis repositories ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). The workflows ran in internal repositories and exposed a limited number of credentials, and Redis disabled GitHub Actions in the nine public repositories where it found malicious workflow files, which include projects that provide the Search, JSON and Time Series features of Redis 8 and Redis Stack ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). StepSecurity reconstructs from public records that one account pushed 27 commits to nine repositories, a probe and then 26 that add a secret-dumping workflow, and that workflow runs were deleted afterwards ([StepSecurity, 2026-12-16](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline)); Aikido assesses that the workflows likely ran and that the actor likely obtained the secrets ([Aikido Security, 2026-12-16](https://www.aikido.dev/blog/redis-github-accounts-compromised)). Redis reports no confirmed tampering of its packages or container images in the logs it reviewed as of 2026-12-16, says its release review continues and does not say how the tokens were obtained ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)).

Redis replaced its previous Open Source signing key, created separate signing keys for APT and RPM, and re-signed the APT repository metadata and the RPM packages currently at packages.redis.io ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). StepSecurity adds that the payloads pushed to one public repository targeted a Build environment with no branch rule and no reviewers, whose 8 December release log shows a job importing the private key that signs the APT indexes ([StepSecurity, 2026-12-16](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline)).

**Exposure:** a host that installs or updates Redis from packages.redis.io through APT or RPM, which Redis tells to remove the old key and configure the replacement before the next install or update ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). Redis also says the attacker retrieved 8.4 MB of backup data from 26 entry-level Redis databases bought through third-party services, whose owners it contacted directly, and that its Redis Cloud Terraform provider version 2.21.0, published on 2026-12-14, is still being verified against its source and build records ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)). A GitHub Actions estate is in the same position as Redis was where a secret sits in an environment without a branch limit or an independent reviewer, since StepSecurity says an environment protects a secret only if it limits which branches can use it or needs a reviewer the attacker does not control ([StepSecurity, 2026-12-16](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline)).

**Detection:** GitHub audit-log and workflow-run telemetry is the class that shows this activity. Redis used the audit logs to identify the credentials passed to the malicious jobs and reviewed the audit records for deleted runs ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)); StepSecurity found the deleted runs as gaps in run numbering and advises listing runs per workflow, not per repository, and warns that on GitHub Enterprise Cloud the audit log keeps Git events for seven days ([StepSecurity, 2026-12-16](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline)).

**Defender takeaway:** if you install or update Redis from packages.redis.io, swap the old signing key for Redis's replacement before the next package operation and keep signature verification on, as Redis advises ([Redis, 2026-12-16](https://redis.io/blog/security-incident-redis-development-systems-122026/)), and, because Redis has not said whether the old key was exposed, pin package versions and checksums or install from your own mirror ([StepSecurity, 2026-12-16](https://www.stepsecurity.io/blog/redis-ci-account-compromise-timeline)); in your own GitHub estate, check that no secret that signs or publishes sits in an environment any pushed branch can use.

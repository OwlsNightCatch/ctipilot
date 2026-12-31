---
schema: 1
kind: incident
title: "Adoptium CI compromise: project bot accounts exposed Eclipse Temurin release secrets and re-signed a download listing"
headline: "Adoptium CI compromise exposed Temurin release secrets: pause apt installs from packages.adoptium.net"
summary: >
  On 24 December 2026 two Adoptium bot accounts pushed workflows that exposed Eclipse Temurin release
  secrets in public CI logs, including the package repository upload login and the marketplace signing
  key, which was used to point one Temurin 17 listing at an outside host for about four minutes. Probe
  files were uploaded with the upload login, and StepSecurity found no new package in the
  indexes at 16:15 UTC. Adoptium has rotated the secrets and says its checks to date found no tampering
  with Temurin release files, but its statement does not cover the package repositories. Pause apt installs from
  packages.adoptium.net.
discovered_at: "2026-12-25T04:24:00Z"
updated_at: "2026-12-31T07:44:21Z"
event_date: "2026-12-24"
run_id: 2026-12-25T0355Z-intel
priority: high
immediate_action: null
tags: [supply-chain, cloud]
regions: [global]
sectors: [public-sector, technology]
entities: ["incident:adoptium-ci-compromise-2026-12", "product:eclipse-temurin"]
techniques: [T1677, T1552, T1078.004, T1195.002]
affected_products: ["Eclipse Temurin"]
cves: []
sources:
  - url: "https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin"
    publisher: "StepSecurity"
    date: "2026-12-24"
    role: primary
  - url: "https://github.com/adoptium/infrastructure/issues/4634"
    publisher: "SafeDep, issue on adoptium/infrastructure"
    date: "2026-12-24"
    role: corroborating
  - url: "https://safedep.io/blog/adoptium-ci-secrets"
    publisher: "SafeDep"
    date: "2026-12-24"
    role: corroborating
  - url: "https://www.rescana.com/post/eclipse-adoptium-temurin-ci-compromise-release-secrets-signing-key-verify-downloads-now"
    publisher: "Rescana, quoting Adoptium's statements"
    date: "2026-12-25"
    role: corroborating
  - url: "https://github.com/adoptium/adoptium.net/pull/1606"
    publisher: "Adoptium, website notice"
    date: "2026-12-25"
    role: corroborating
  - url: "https://github.com/adoptium/marketplace-data/pull/336"
    publisher: "Adoptium marketplace-data repository"
    date: "2026-12-24"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The marketplace signing key was then used to re-sign a modified Temurin 17 Linux x64 marketplace listing whose download link pointed at an outside host."
    publisher: "StepSecurity"
  - quote: "this is a potential security incident, not a vulnerability in Temurin."
    publisher: "SafeDep, issue on adoptium/infrastructure"
  - quote: "At about 18:20 UTC, SafeDep checked the Temurin releases, the package repositories and the official Docker image. It found no change."
    publisher: "SafeDep"
verification: multi-source
sourcing_note: "StepSecurity and SafeDep analysed the public logs separately, up to the evening of 24 December; SafeDep also opened the issue on Adoptium's tracker. Adoptium made its statements of 24 and 25 December on X, and Rescana quotes them."
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 1
watchlist_hit: false
actions:
  - "Pause apt installs and upgrades from packages.adoptium.net, including adoptium-ca-certificates, until Adoptium reports a review of its package repositories (it says the secrets are rotated), and search CI job logs from 12:49 UTC on 24 December for installs from it and pulls of adoptopenjdk/* images, saving suspect files and logs before replacing anything."
updates:
  - at: "2026-12-31T07:44:21Z"
    run_id: 2026-12-27T1406Z-audit
    type: update
    change:
      kind: action
      line: "Adoptium rotated its secrets and found no tampered Temurin release files so far. Keep apt installs from packages.adoptium.net paused: the statement leaves it out."
    summary: >
      Adoptium says its investigation and integrity checks to date have found no evidence of tampering
      with Eclipse Temurin release binaries, that all affected secrets are rotated and that its download
      API is back online.
    fields: [actions, body, sources, sourcing_note, summary]
migrated_from: null
---

Two automation accounts of Adoptium, the project that builds Eclipse Temurin JDKs, pushed 61 commits to 11 repositories on 24 December 2026, many adding GitHub Actions workflows that printed CI secrets into public job logs in an encoding GitHub's log masking did not hide ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)). The targets included the upload login for the apt, yum and apk package repository, the marketplace signing key, Docker Hub logins and bot and Jenkins tokens, and a workflow on the `api.adoptium.net` deploy branch logged in to the project's Azure subscription with Contributor rights and printed access tokens ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)). The leaked upload login was used: probe files went into the `deb`, `rpm` and `apk` repositories between 13:13 and 13:52 UTC ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)).

The signing key was then used to re-sign a modified Temurin 17 Linux x64 marketplace listing whose download link pointed at an outside host; the change stayed in the repository for 4 minutes 10 seconds ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)), through a pull request of one bot account that the repository shows as merged ([Adoptium marketplace-data, 2026-12-24](https://github.com/adoptium/marketplace-data/pull/336)). Pipeline code that Jenkins runs was also changed to reach credentials and the release GPG signing job; StepSecurity could not tell whether it ran or whether that key was obtained ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)). Indexes it checked held no new package at 16:15 UTC, and the latest releases it checked showed no asset changes after 8 December ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)). SafeDep found no change in the Temurin releases, the package repositories or the official Docker image at about 18:20 UTC ([SafeDep, 2026-12-24](https://safedep.io/blog/adoptium-ci-secrets)). Some commit messages refer to a pentest, with no public confirmation from Adoptium ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)). SafeDep opened a public issue on Adoptium's tracker calling it a potential security incident and asking to revoke all CI secrets ([SafeDep on adoptium/infrastructure, 2026-12-24](https://github.com/adoptium/infrastructure/issues/4634)), and the same evening Adoptium said it had rotated all affected secrets and taken its API offline as a precaution; on 25 December it reported the API back online ([Rescana, 2026-12-25](https://www.rescana.com/post/eclipse-adoptium-temurin-ci-compromise-release-secrets-signing-key-verify-downloads-now)).

**Exposure:** Hosts and builds that install Temurin from `packages.adoptium.net`, with apt at highest risk because Debian packages are not individually signed, use of the legacy `adoptopenjdk/*` Docker images, and downloads of Temurin 17.0.21.1+2 for Linux x64 through the adoptium.net marketplace page or API on 24 December; no direct route was found to the official `eclipse-temurin` image, and Homebrew, SDKMAN and Coursier were not touched by the listing change ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)).

**Detection:** Search CI job logs from 12:49 UTC on 24 December for installs from `packages.adoptium.net` and pulls of `adoptopenjdk/*`, check installed `temurin-*` packages and their install dates, verify archives downloaded since then, and search runner, proxy and DNS logs for the outside host StepSecurity lists among its indicators ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)).

**Defender takeaway:** Pause apt installs and upgrades from the Adoptium repository until the project confirms that it has reviewed the repository, keep `gpgcheck=1` (zypper also `pkg_gpgcheck=1`), set `verify-signature: true` on `actions/setup-java` v6, pin `adoptopenjdk/*` images to a digest from before 24 December, and quarantine rather than delete cached or mirrored Adoptium files fetched since 12:49 UTC that day ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)).

## Update — 2026-12-31T07:44:21Z

Adoptium says its investigation and integrity checks to date have found no evidence of tampering with Eclipse Temurin release binaries, that all affected secrets are rotated and that its download API is back online. These statements of 24 and 25 December do not address the package repositories, the marketplace listing or the release signing key ([Rescana, 2026-12-25](https://www.rescana.com/post/eclipse-adoptium-temurin-ci-compromise-release-secrets-signing-key-verify-downloads-now)). The investigation and the integrity checks continue ([Adoptium, 2026-12-25](https://github.com/adoptium/adoptium.net/pull/1606)), so the pause on apt installs from `packages.adoptium.net` stays in place.

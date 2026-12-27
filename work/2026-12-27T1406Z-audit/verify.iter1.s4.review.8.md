# review entries/2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 5/5, evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Adoptium CI compromise: project bot accounts exposed Eclipse Temurin release secrets and re-signed a download listing"
    5  headline: "Adoptium CI compromise exposed Temurin release secrets: pause apt installs from packages.adoptium.net"
    6  summary: >
    7    On 24 December 2026 two Adoptium bot accounts pushed workflows that exposed Eclipse Temurin release
    8    secrets in public CI logs, including the package repository upload login and the marketplace signing
    9    key, which was used to point one Temurin 17 listing at an outside host for about four minutes. The
   10    attacker used the leaked login to upload probe files, and StepSecurity found no new package in the
   11    indexes it checked at 16:15 UTC. Adoptium took api.adoptium.net offline on 25 December, and it answers again
   12    as of 2026-12-27. Pause apt installs from
   13    packages.adoptium.net.
   14  discovered_at: "2026-12-25T04:24:00Z"
   15  updated_at: "2026-12-27T15:22:50Z"
   16  event_date: "2026-12-24"
   17  run_id: 2026-12-25T0355Z-intel
   18  priority: high
   19  immediate_action: null
   20  tags: [supply-chain, cloud]
   21  regions: [global]
   22  sectors: [public-sector, technology]
   23  entities: ["incident:adoptium-ci-compromise-2026-12", "product:eclipse-temurin"]
   24  techniques: [T1677, T1552, T1078.004, T1195.002]
   25  affected_products: ["Eclipse Temurin"]
   26  cves: []
   27  sources:
        … 5 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 28-47
   48  closed_sources: []
   49  evidence:
        … 3 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 50-55
   56  verification: multi-source
   57  sourcing_note: "StepSecurity and SafeDep analysed the public logs separately, up to the evening of 24 December; SafeDep also opened the issue on Adoptium's tracker, and Adoptium's own API notice of 25 December said only that it was investigating a security incident."
   58  confidence: medium
   59  references: []
   60  deep_dive: false
   61  deep_dive_category: null
   62  org_triage: null
   63  classification:
   64    reliability: B
   65    credibility: 1
   66  watchlist_hit: false
   67  actions:
   68    - "Pause apt installs and upgrades from packages.adoptium.net, including adoptium-ca-certificates, until Adoptium confirms rotated publishing credentials and a repository review, and search CI job logs from 12:49 UTC on 24 December for installs from it and pulls of adoptopenjdk/* images, saving suspect files and logs before replacing anything."
   69  updates:
   70    - at: "2026-12-27T15:22:50Z"
   71      run_id: 2026-12-27T1406Z-audit
   72      type: update
   73      summary: >
   74        The Adoptium API, taken offline on 25 December, answers requests again as of 27 December. Adoptium
   75        has published no findings yet.
   76      fields: [body, sourcing_note, summary]
   77  migrated_from: null
   78  ---
   79  
   80  Two automation accounts of Adoptium, the project that builds Eclipse Temurin JDKs, pushed 61 commits to 11 repositories on 24 December 2026, many adding GitHub Actions workflows that printed CI secrets into public job logs in an encoding GitHub's log masking did not hide ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)). The targets included the upload login for the apt, yum and apk package repository, the marketplace signing key, Docker Hub logins and bot and Jenkins tokens, and a workflow on the `api.adoptium.net` deploy branch logged in to the project's Azure subscription with Contributor rights and printed access tokens ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)). The leaked upload login was used: probe files went into the `deb`, `rpm` and `apk` repositories between 13:13 and 13:52 UTC ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)).
   81  
   82  The signing key was then used to re-sign a modified Temurin 17 Linux x64 marketplace listing whose download link pointed at an outside host; the change stayed in the repository for 4 minutes 10 seconds ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)), through a pull request of one bot account that the repository shows as merged ([Adoptium marketplace-data, 2026-12-24](https://github.com/adoptium/marketplace-data/pull/336)). Pipeline code that Jenkins runs was also changed to reach credentials and the release GPG signing job; StepSecurity could not tell whether it ran or whether that key was obtained ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)). Indexes it checked held no new package at 16:15 UTC, and the latest releases it checked showed no asset changes after 8 December ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)). SafeDep found no change in the Temurin releases, the package repositories or the official Docker image at about 18:20 UTC ([SafeDep, 2026-12-24](https://safedep.io/blog/adoptium-ci-secrets)). Some commit messages refer to a pentest, with no public confirmation from Adoptium ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)). SafeDep opened a public issue on Adoptium's tracker calling it a potential security incident and asking to revoke all CI secrets ([SafeDep on adoptium/infrastructure, 2026-12-24](https://github.com/adoptium/infrastructure/issues/4634)), and on 25 December Adoptium took `api.adoptium.net` offline as a precaution while it investigated a security incident and asked CI users to pause automatic retries. The API answers again as of 2026-12-27 ([Adoptium API, 2026-12-25](https://api.adoptium.net/v3/info/available_releases)).
   83  
   84  **Exposure:** Hosts and builds that install Temurin from `packages.adoptium.net`, with apt at highest risk because Debian packages are not individually signed, use of the legacy `adoptopenjdk/*` Docker images, and downloads of Temurin 17.0.21.1+2 for Linux x64 through the adoptium.net marketplace page or API on 24 December; no direct route was found to the official `eclipse-temurin` image, and Homebrew, SDKMAN and Coursier were not touched by the listing change ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)).
   85  
   86  **Detection:** Search CI job logs from 12:49 UTC on 24 December for installs from `packages.adoptium.net` and pulls of `adoptopenjdk/*`, check installed `temurin-*` packages and their install dates, verify archives downloaded since then, and search runner, proxy and DNS logs for the outside host StepSecurity lists among its indicators ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)).
   87  
   88  **Defender takeaway:** Pause apt installs and upgrades from the Adoptium repository until the project confirms rotation and review, keep `gpgcheck=1` (zypper also `pkg_gpgcheck=1`), set `verify-signature: true` on `actions/setup-java` v6, pin `adoptopenjdk/*` images to a digest from before 24 December, and quarantine rather than delete cached or mirrored Adoptium files fetched since 12:49 UTC that day ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)).
   89  
   90  ## Update — 2026-12-27T15:22:50Z
   91  
   92  The Adoptium API answers requests again as of 2026-12-27 ([Adoptium API, 2026-12-25](https://api.adoptium.net/v3/info/available_releases)). Adoptium has not said what it found, so an API that works is no statement that the builds are clean.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -11,2 +11,2 @@ summary: >
  indexes it checked at 16:15 UTC.[-As of 25 December,-] Adoptium [-had temporarily taken-]{+took+} api.adoptium.net [-offline.-]{+offline on 25 December, and it answers again+}
{+  as of 2026-12-27.+} Pause apt installs from
@@ -15 +15 @@ discovered_at: "2026-12-25T04:24:00Z"
updated_at: [-null-]{+"2026-12-27T15:22:50Z"+}
@@ -57 +57 @@ verification: multi-source
… the issue on Adoptium's tracker, and Adoptium's own API notice [-says-]{+of 25 December said+} only that it [-is-]{+was+} investigating a security incident."
@@ -69 +69,8 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-27T15:22:50Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      The Adoptium API, taken offline on 25 December, answers requests again as of 27 December. Adoptium+}
{+      has published no findings yet.+}
{+    fields: [body, sourcing_note, summary]+}
@@ -75 +82 @@ Two automation accounts of Adoptium, the project that builds Eclipse Temurin JDK
… to revoke all CI secrets ([SafeDep on adoptium/infrastructure, 2026-12-24](https://github.com/adoptium/infrastructure/issues/4634)), and {+on 25 December+} Adoptium [-has taken-]{+took+} `api.adoptium.net` offline as a precaution while it [-investigates-]{+investigated+} a security [-incident, asking-]{+incident and asked+} CI users to pause automatic [-retries ([Adoptium-]{+retries. The+} API [-notice,-]{+answers again as of 2026-12-27 ([Adoptium API,+} 2026-12-25](https://api.adoptium.net/v3/info/available_releases)).
@@ -81,0 +89,4 @@ The signing key was then used to re-sign a modified Temurin 17 Linux x64 marketp

{+## Update — 2026-12-27T15:22:50Z+}

{+The Adoptium API answers requests again as of 2026-12-27 ([Adoptium API, 2026-12-25](https://api.adoptium.net/v3/info/available_releases)). Adoptium has not said what it found, so an API that works is no statement that the builds are clean.+}

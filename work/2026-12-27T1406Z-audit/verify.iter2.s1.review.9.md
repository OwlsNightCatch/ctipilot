# review entries/2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 4/6, evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Adoptium CI compromise: project bot accounts exposed Eclipse Temurin release secrets and re-signed a download listing"
    5  headline: "Adoptium CI compromise exposed Temurin release secrets: pause apt installs from packages.adoptium.net"
    6  summary: >
    7    On 24 December 2026 two Adoptium bot accounts pushed workflows that exposed Eclipse Temurin release
    8    secrets in public CI logs, including the package repository upload login and the marketplace signing
    9    key, which was used to point one Temurin 17 listing at an outside host for about four minutes. The
   10    attacker uploaded probe files with it, and StepSecurity found no new package in the
   11    indexes at 16:15 UTC. Adoptium has rotated the secrets and says its checks to date found no tampering
   12    with Temurin release files, but its statement does not cover the package repositories. Pause apt installs from
   13    packages.adoptium.net.
   14  discovered_at: "2026-12-25T04:24:00Z"
   15  updated_at: "2026-12-31T07:44:21Z"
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
        … 3 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 28-39
   40    - url: "https://www.rescana.com/post/eclipse-adoptium-temurin-ci-compromise-release-secrets-signing-key-verify-downloads-now"
   41      publisher: "Rescana, quoting Adoptium's statements"
   42      date: "2026-12-25"
   43      role: corroborating
   44    - url: "https://github.com/adoptium/adoptium.net/pull/1606"
   45      publisher: "Adoptium, website notice"
   46      date: "2026-12-25"
   47      role: corroborating
        … 1 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 48-51
   52  closed_sources: []
   53  evidence:
        … 3 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 54-59
   60  verification: multi-source
   61  sourcing_note: "StepSecurity and SafeDep analysed the public logs separately, up to the evening of 24 December; SafeDep also opened the issue on Adoptium's tracker. Adoptium made its statements of 24 and 25 December on X, and Rescana quotes them."
   62  confidence: medium
   63  references: []
   64  deep_dive: false
   65  deep_dive_category: null
   66  org_triage: null
   67  classification:
   68    reliability: B
   69    credibility: 1
   70  watchlist_hit: false
   71  actions:
   72    - "Pause apt installs and upgrades from packages.adoptium.net, including adoptium-ca-certificates, until Adoptium reports a review of its package repositories (it says the secrets are rotated), and search CI job logs from 12:49 UTC on 24 December for installs from it and pulls of adoptopenjdk/* images, saving suspect files and logs before replacing anything."
   73  updates:
   74    - at: "2026-12-31T07:44:21Z"
   75      run_id: 2026-12-27T1406Z-audit
   76      type: update
   77      change:
   78        kind: action
   79        line: "Adoptium rotated its secrets and found no tampered Temurin release files so far. Keep apt installs from packages.adoptium.net paused: the statement leaves it out."
   80      summary: >
   81        Adoptium says its investigation and integrity checks to date have found no evidence of tampering
   82        with Eclipse Temurin release binaries, that all affected secrets are rotated and that its download
   83        API is back online.
   84      fields: [actions, body, sources, sourcing_note, summary]
   85  migrated_from: null
   86  ---
   87  
   88  Two automation accounts of Adoptium, the project that builds Eclipse Temurin JDKs, pushed 61 commits to 11 repositories on 24 December 2026, many adding GitHub Actions workflows that printed CI secrets into public job logs in an encoding GitHub's log masking did not hide ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)). The targets included the upload login for the apt, yum and apk package repository, the marketplace signing key, Docker Hub logins and bot and Jenkins tokens, and a workflow on the `api.adoptium.net` deploy branch logged in to the project's Azure subscription with Contributor rights and printed access tokens ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)). The leaked upload login was used: probe files went into the `deb`, `rpm` and `apk` repositories between 13:13 and 13:52 UTC ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)).
   89  
   90  The signing key was then used to re-sign a modified Temurin 17 Linux x64 marketplace listing whose download link pointed at an outside host; the change stayed in the repository for 4 minutes 10 seconds ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)), through a pull request of one bot account that the repository shows as merged ([Adoptium marketplace-data, 2026-12-24](https://github.com/adoptium/marketplace-data/pull/336)). Pipeline code that Jenkins runs was also changed to reach credentials and the release GPG signing job; StepSecurity could not tell whether it ran or whether that key was obtained ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)). Indexes it checked held no new package at 16:15 UTC, and the latest releases it checked showed no asset changes after 8 December ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)). SafeDep found no change in the Temurin releases, the package repositories or the official Docker image at about 18:20 UTC ([SafeDep, 2026-12-24](https://safedep.io/blog/adoptium-ci-secrets)). Some commit messages refer to a pentest, with no public confirmation from Adoptium ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)). SafeDep opened a public issue on Adoptium's tracker calling it a potential security incident and asking to revoke all CI secrets ([SafeDep on adoptium/infrastructure, 2026-12-24](https://github.com/adoptium/infrastructure/issues/4634)), and the same evening Adoptium said it had rotated all affected secrets and taken its API offline as a precaution; on 25 December it reported the API back online ([Rescana, 2026-12-25](https://www.rescana.com/post/eclipse-adoptium-temurin-ci-compromise-release-secrets-signing-key-verify-downloads-now)).
   91  
   92  **Exposure:** Hosts and builds that install Temurin from `packages.adoptium.net`, with apt at highest risk because Debian packages are not individually signed, use of the legacy `adoptopenjdk/*` Docker images, and downloads of Temurin 17.0.21.1+2 for Linux x64 through the adoptium.net marketplace page or API on 24 December; no direct route was found to the official `eclipse-temurin` image, and Homebrew, SDKMAN and Coursier were not touched by the listing change ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)).
   93  
   94  **Detection:** Search CI job logs from 12:49 UTC on 24 December for installs from `packages.adoptium.net` and pulls of `adoptopenjdk/*`, check installed `temurin-*` packages and their install dates, verify archives downloaded since then, and search runner, proxy and DNS logs for the outside host StepSecurity lists among its indicators ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)).
   95  
   96  **Defender takeaway:** Pause apt installs and upgrades from the Adoptium repository until the project confirms that it has reviewed the repository, keep `gpgcheck=1` (zypper also `pkg_gpgcheck=1`), set `verify-signature: true` on `actions/setup-java` v6, pin `adoptopenjdk/*` images to a digest from before 24 December, and quarantine rather than delete cached or mirrored Adoptium files fetched since 12:49 UTC that day ([StepSecurity, 2026-12-24](https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin)).
   97  
   98  ## Update — 2026-12-31T07:44:21Z
   99  
  100  Adoptium says its investigation and integrity checks to date have found no evidence of tampering with Eclipse Temurin release binaries, that all affected secrets are rotated and that its download API is back online. These statements of 24 and 25 December do not address the package repositories, the marketplace listing or the release signing key ([Rescana, 2026-12-25](https://www.rescana.com/post/eclipse-adoptium-temurin-ci-compromise-release-secrets-signing-key-verify-downloads-now)). The investigation and the integrity checks continue ([Adoptium, 2026-12-25](https://github.com/adoptium/adoptium.net/pull/1606)), so the pause on apt installs from `packages.adoptium.net` stays in place.

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -10,3 +10,3 @@ summary: >
  attacker [-used the leaked login to upload-]{+uploaded+} probe [-files,-]{+files with it,+} and StepSecurity found no new package in the
  indexes[-it checked-] at 16:15 UTC.[-As of 25 December,-] Adoptium [-had temporarily taken api.adoptium.net-]
[-  offline.-]{+has rotated the secrets and says its checks to date found no tampering+}
{+  with Temurin release files, but its statement does not cover the package repositories.+} Pause apt installs from
@@ -15 +15 @@ discovered_at: "2026-12-25T04:24:00Z"
updated_at: [-null-]{+"2026-12-31T07:44:21Z"+}
@@ -40,2 +40,6 @@ sources:
  - url: [-"https://api.adoptium.net/v3/info/available_releases"-]{+"https://www.rescana.com/post/eclipse-adoptium-temurin-ci-compromise-release-secrets-signing-key-verify-downloads-now"+}
    publisher: [-"Adoptium API-]{+"Rescana, quoting Adoptium's statements"+}
{+    date: "2026-12-25"+}
{+    role: corroborating+}
{+  - url: "https://github.com/adoptium/adoptium.net/pull/1606"+}
{+    publisher: "Adoptium, website+} notice"
@@ -57 +61 @@ verification: multi-source
… of 24 December; SafeDep also opened the issue on Adoptium's [-tracker,-]{+tracker. Adoptium made its statements of 24+} and [-Adoptium's own API notice says only that it is investigating a security incident."-]{+25 December on X, and Rescana quotes them."+}
@@ -68,2 +72,13 @@ actions:
… apt installs and upgrades from packages.adoptium.net, including adoptium-ca-certificates, until Adoptium [-confirms rotated publishing credentials and-]{+reports+} a [-repository review,-]{+review of its package repositories (it says the secrets are rotated),+} and search CI job logs from 12:49 UTC on 24 …
updates:
  [-[]-]{+- at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: update+}
{+    change:+}
{+      kind: action+}
{+      line: "Adoptium rotated its secrets and found no tampered Temurin release files so far. Keep apt installs from packages.adoptium.net paused: the statement leaves it out."+}
{+    summary: >+}
{+      Adoptium says its investigation and integrity checks to date have found no evidence of tampering+}
{+      with Eclipse Temurin release binaries, that all affected secrets are rotated and that its download+}
{+      API is back online.+}
{+    fields: [actions, body, sources, sourcing_note, summary]+}
@@ -75 +90 @@ Two automation accounts of Adoptium, the project that builds Eclipse Temurin JDK
… to revoke all CI secrets ([SafeDep on adoptium/infrastructure, 2026-12-24](https://github.com/adoptium/infrastructure/issues/4634)), and {+the same evening+} Adoptium [-has-]{+said it had rotated all affected secrets and+} taken [-`api.adoptium.net`-]{+its API+} offline as a [-precaution while-]{+precaution; on 25 December+} it [-investigates a security incident, asking CI users to pause automatic retries ([Adoptium-]{+reported the+} API [-notice, 2026-12-25](https://api.adoptium.net/v3/info/available_releases)).-]{+back online ([Rescana, 2026-12-25](https://www.rescana.com/post/eclipse-adoptium-temurin-ci-compromise-release-secrets-signing-key-verify-downloads-now)).+}
@@ -81 +96,5 @@ The signing key was then used to re-sign a modified Temurin 17 Linux x64 marketp
… and upgrades from the Adoptium repository until the project confirms [-rotation and review,-]{+that it has reviewed the repository,+} keep `gpgcheck=1` (zypper also `pkg_gpgcheck=1`), set `verify-signature: true` on `actions/setup-java` …

{+## Update — 2026-12-31T07:44:21Z+}

{+Adoptium says its investigation and integrity checks to date have found no … (77 words, whole in the current state above) … 2026-12-25](https://github.com/adoptium/adoptium.net/pull/1606)), so the pause on apt installs from `packages.adoptium.net` stays in place.+}

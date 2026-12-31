# review entries/2026-12-29/ansible-galaxy-compromised-through-a-zero-day.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 3/4, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Ansible Galaxy compromised through a zero-day; the registry is back with uploads disabled"
    5  headline: "Ansible Galaxy compromised: verify collections downloaded since 7 December"
    6  summary: >
    7    An attacker compromised Ansible Galaxy through a zero-day. It has been back with uploads disabled since 30 December, and
    8    the Ansible Community found no tampered artifacts. Verify collections downloaded since 7 December anyway.
    9  discovered_at: "2026-12-29T04:36:00Z"
   10  updated_at: "2026-12-31T04:48:33Z"
   11  event_date: "2026-12-07"
   12  run_id: 2026-12-29T0355Z-intel
   13  priority: high
   14  immediate_action: null
   15  tags: [supply-chain, zero-day, actively-exploited, identity, cloud]
   16  regions: [global]
   17  sectors: [technology, public-sector]
   18  entities:
   19    - incident:ansible-galaxy-compromise-2026-12
   20    - product:ansible-galaxy
   21  techniques: [T1190, T1059.006, T1528, T1552]
   22  affected_products: ["Ansible Galaxy"]
   23  cves: []
   24  sources:
        … 3 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 25-36
   37    - url: "https://lava.security/blog/ansible-galaxy-zero-day-breach"
   38      publisher: "Lava Security"
   39      date: "2026-12-29"
   40      role: corroborating
   41  closed_sources: []
   42  evidence:
        … 2 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 43-48
   49  verification: multi-source
   50  sourcing_note: null
   51  confidence: high
   52  references: []
   53  deep_dive: false
   54  deep_dive_category: null
   55  org_triage: null
   56  classification:
   57    reliability: B
   58    credibility: 1
   59  surface_hit: false
   60  actions:
   61    - "List Ansible collections and roles pulled from Galaxy since 7 December, mirrors and caches included. Check each role came from the expected repository, and compare collection archive SHA-256 with the checksum recorded at approval (without one, compare installed files with the publisher's git tag or release). Where an unexplained mismatch ran, treat those hosts as potentially compromised and rotate the credentials the automation could reach."
   62    - "Revoke the 'Ansible Galaxy' OAuth app on GitHub for accounts that signed in with GitHub, and issue new Galaxy API tokens for publishing, since Galaxy invalidated all old ones."
   63    - "Self-hosted galaxy_ng or Private Automation Hub that accepts uploads: set run_ansible_doc = False in the importer configuration, review imports since 7 December for collections with doc fragments or filter plugins, and rotate import-worker credentials."
   64  updates:
   65    - at: "2026-12-31T04:48:33Z"
   66      run_id: 2026-12-31T0355Z-intel
   67      type: update
   68      change:
   69        kind: action
   70        line: "Galaxy is back with uploads off and all Galaxy API tokens invalidated: issue new publishing tokens; the team found no tampered artifacts."
   71      summary: >
   72        Galaxy has been in limited functionality since 30 December 2026: downloads work, uploads are off,
   73        sessions and Galaxy tokens are invalidated, and the Community saw no tampering. Lava says public
   74        import logs exposed 31 Galaxy and 62 GitHub tokens.
   75      fields: [actions, body, sources, summary, title]
   76  migrated_from: null
   77  ---
   78  
   79  Lava Security says that on 26 December it discovered an attacker had exploited a zero-day to compromise Ansible Galaxy's production infrastructure, dates the attack to 7 December ([Lava Security, 2026-12-28](https://lava.security/blog/ansible-galaxy-compromise)); it published the full technical details on 29 December ([Lava Security, 2026-12-29](https://lava.security/blog/ansible-galaxy-zero-day-breach)). Lava reports that the Ansible Community said credentials had been rotated and all Galaxy sessions invalidated ([Lava Security, 2026-12-29](https://lava.security/blog/ansible-galaxy-zero-day-breach)). On 30 December 2026 the Community brought Galaxy back with downloads working and uploads disabled, after inspecting every artifact in the database and seeing no corruption or tampering ([Ansible Community Forum, 2026-12-26](https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041)).
   80  
   81  StepSecurity assesses that the importer ran `ansible-doc` on uploads, executing their Python code inside the import worker that holds the database password, storage access and a Kubernetes service-account token. It also assesses that uploads on 7 December targeted cloud and cluster credentials, the database and users' GitHub OAuth tokens. It found no malicious change to any collection a user would install among the versions published 7 to 26 December that it recovered, and states this is not an all-clear ([StepSecurity, 2026-12-28](https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)).
   82  
   83  **Exposure:** organisations that downloaded collections since 7 December, directly or through a mirror or cache ([Lava Security, 2026-12-28](https://lava.security/blog/ansible-galaxy-compromise)), accounts that signed in to Galaxy with GitHub, and self-hosted galaxy_ng or Private Automation Hub instances that accept uploads, for which no Red Hat fix is out ([StepSecurity, 2026-12-28](https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)).
   84  
   85  **Detection:** proxy logs since 7 December show Galaxy downloads as connections to `galaxy.ansible.com` for the API and `ansible-galaxy-ng.s3.dualstack.us-east-1.amazonaws.com` for the archive; a CI network monitor shows both from the `ansible-galaxy` process (shown as `python3`) ([StepSecurity, 2026-12-28](https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)).
   86  
   87  **Defender takeaway:** community content on Galaxy is unsigned, so signature checks do not help. Keep CI and repository caches that synced from Galaxy as evidence, do not purge or re-sync them yet, and compare their content with a source outside Galaxy. Do not re-download from Galaxy until Red Hat publishes which versions, if any, were affected ([StepSecurity, 2026-12-28](https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)).
   88  
   89  ## Update — 2026-12-31T04:48:33Z
   90  
   91  Galaxy has been in limited functionality since 30 December 2026: downloads work, uploads are off, all sessions and `GALAXY_TOKEN`s are invalidated, and the Ansible Community saw no corruption or tampering in any artifact ([Ansible Community Forum, 2026-12-26](https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041)). Lava Security says import workers ran `ansible-doc` on uploads and public import logs exposed 31 Galaxy tokens and 62 GitHub tokens ([Lava Security, 2026-12-29](https://lava.security/blog/ansible-galaxy-zero-day-breach)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4 +4 @@ kind: incident
title: "Ansible Galaxy compromised through a zero-day; the[-collection-] registry is [-offline"-]{+back with uploads disabled"+}
@@ -7,2 +7,2 @@ summary: >
  An attacker compromised Ansible [-Galaxy's production infrastructure-]{+Galaxy+} through a [-zero-day,-]{+zero-day. It has been back with uploads disabled since 30 December,+} and
  the [-registry is offline as of 28 December.-]{+Ansible Community found no tampered artifacts.+} Verify [-every collection-]{+collections+} downloaded since 7 [-December, including mirrored or cached copies.-]{+December anyway.+}
@@ -10 +10 @@ discovered_at: "2026-12-29T04:36:00Z"
updated_at: [-null-]{+"2026-12-31T04:48:33Z"+}
@@ -36,0 +37,4 @@ sources:
  {+- url: "https://lava.security/blog/ansible-galaxy-zero-day-breach"+}
{+    publisher: "Lava Security"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
@@ -58 +62 @@ actions:
… on GitHub for accounts that signed in with GitHub, and [-rotate-]{+issue new+} Galaxy API tokens[-used-] for [-publishing."-]{+publishing, since Galaxy invalidated all old ones."+}
@@ -60 +64,12 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-31T04:48:33Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: action+}
{+      line: "Galaxy is back with uploads off and all Galaxy API tokens invalidated: issue new publishing tokens; the team found no tampered artifacts."+}
{+    summary: >+}
{+      Galaxy has been in limited functionality since 30 December 2026: downloads work, uploads are off,+}
{+      sessions and Galaxy tokens are invalidated, and the Community saw no tampering. Lava says public+}
{+      import logs exposed 31 Galaxy and 62 GitHub tokens.+}
{+    fields: [actions, body, sources, summary, title]+}
@@ -64 +79 @@ migrated_from: null
… Ansible Galaxy's production infrastructure, dates the attack to 7 December [-and is withholding-]{+([Lava Security, 2026-12-28](https://lava.security/blog/ansible-galaxy-compromise)); it published the full+} technical details [-while it coordinates with Red Hat-]{+on 29 December+} ([Lava Security, [-2026-12-28](https://lava.security/blog/ansible-galaxy-compromise)). As updated on 28 December,-]{+2026-12-29](https://lava.security/blog/ansible-galaxy-zero-day-breach)). Lava reports that+} the Ansible Community [-says it has taken the site offline, rotated-]{+said+} credentials {+had been rotated+} and[-invalidated-] all Galaxy [-sessions, and-]{+sessions invalidated ([Lava Security, 2026-12-29](https://lava.security/blog/ansible-galaxy-zero-day-breach)). On 30 December 2026+} the [-site stays offline during-]{+Community brought Galaxy back with downloads working and uploads disabled, after inspecting every artifact in+} the [-investigation-]{+database and seeing no corruption or tampering+} ([Ansible Community Forum, 2026-12-26](https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041)).
@@ -72 +87,5 @@ StepSecurity assesses that the importer ran `ansible-doc` on uploads, executing
… help. Keep CI and repository caches that synced from Galaxy [-without purging-]{+as evidence, do not purge+} or [-re-syncing them,-]{+re-sync them yet,+} and [-do-]{+compare their content with a source outside Galaxy. Do+} not re-download from Galaxy until Red Hat [-says-]{+publishes+} which versions, if any, were affected ([StepSecurity, 2026-12-28](https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)).

{+## Update — 2026-12-31T04:48:33Z+}

{+Galaxy has been in limited functionality since 30 December 2026: downloads work, … (61 words, whole in the current state above) … logs exposed 31 Galaxy tokens and 62 GitHub tokens ([Lava Security, 2026-12-29](https://lava.security/blog/ansible-galaxy-zero-day-breach)).+}

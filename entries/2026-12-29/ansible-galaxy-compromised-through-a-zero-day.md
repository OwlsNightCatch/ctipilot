---
schema: 1
kind: incident
title: "Ansible Galaxy compromised through a zero-day; the registry is back with uploads disabled"
headline: "Ansible Galaxy compromised: verify collections downloaded since 7 December"
summary: >
  An attacker compromised Ansible Galaxy through a zero-day. It has been back with uploads disabled since 30 December, and
  the Ansible Community found no tampered artifacts. Verify collections downloaded since 7 December anyway.
discovered_at: "2026-12-29T04:36:00Z"
updated_at: "2026-12-31T04:48:33Z"
event_date: "2026-12-07"
run_id: 2026-12-29T0355Z-intel
priority: high
immediate_action: null
tags: [supply-chain, zero-day, actively-exploited, identity, cloud]
regions: [global]
sectors: [technology, public-sector]
entities:
  - incident:ansible-galaxy-compromise-2026-12
  - product:ansible-galaxy
techniques: [T1190, T1059.006, T1528, T1552]
affected_products: ["Ansible Galaxy"]
cves: []
sources:
  - url: "https://lava.security/blog/ansible-galaxy-compromise"
    publisher: "Lava Security"
    date: "2026-12-28"
    role: primary
  - url: "https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041"
    publisher: "Ansible Community Forum"
    date: "2026-12-26"
    role: primary
  - url: "https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure"
    publisher: "StepSecurity"
    date: "2026-12-28"
    role: corroborating
  - url: "https://lava.security/blog/ansible-galaxy-zero-day-breach"
    publisher: "Lava Security"
    date: "2026-12-29"
    role: corroborating
closed_sources: []
evidence:
  - quote: "an attacker had exploited a zero-day vulnerability to compromise Ansible Galaxy’s production infrastructure"
    publisher: "Lava Security"
    source_url: "https://lava.security/blog/ansible-galaxy-compromise"
  - quote: "The Ansible Community leadership is aware of a security incident related to Ansible Community Galaxy"
    publisher: "Ansible Community Forum"
    source_url: "https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041"
verification: multi-source
sourcing_note: null
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 1
surface_hit: false
actions:
  - "List Ansible collections and roles pulled from Galaxy since 7 December, mirrors and caches included. Check each role came from the expected repository, and compare collection archive SHA-256 with the checksum recorded at approval (without one, compare installed files with the publisher's git tag or release). Where an unexplained mismatch ran, treat those hosts as potentially compromised and rotate the credentials the automation could reach."
  - "Revoke the 'Ansible Galaxy' OAuth app on GitHub for accounts that signed in with GitHub, and issue new Galaxy API tokens for publishing, since Galaxy invalidated all old ones."
  - "Self-hosted galaxy_ng or Private Automation Hub that accepts uploads: set run_ansible_doc = False in the importer configuration, review imports since 7 December for collections with doc fragments or filter plugins, and rotate import-worker credentials."
updates:
  - at: "2026-12-31T04:48:33Z"
    run_id: 2026-12-31T0355Z-intel
    type: update
    change:
      kind: action
      line: "Galaxy is back with uploads off and all Galaxy API tokens invalidated: issue new publishing tokens; the team found no tampered artifacts."
    summary: >
      Galaxy has been in limited functionality since 30 December 2026: downloads work, uploads are off,
      sessions and Galaxy tokens are invalidated, and the Community saw no tampering. Lava says public
      import logs exposed 31 Galaxy and 62 GitHub tokens.
    fields: [actions, body, sources, summary, title]
migrated_from: null
---

Lava Security says that on 26 December it discovered an attacker had exploited a zero-day to compromise Ansible Galaxy's production infrastructure, dates the attack to 7 December ([Lava Security, 2026-12-28](https://lava.security/blog/ansible-galaxy-compromise)); it published the full technical details on 29 December ([Lava Security, 2026-12-29](https://lava.security/blog/ansible-galaxy-zero-day-breach)). Lava reports that the Ansible Community said credentials had been rotated and all Galaxy sessions invalidated ([Lava Security, 2026-12-29](https://lava.security/blog/ansible-galaxy-zero-day-breach)). On 30 December 2026 the Community brought Galaxy back with downloads working and uploads disabled, after inspecting every artifact in the database and seeing no corruption or tampering ([Ansible Community Forum, 2026-12-26](https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041)).

StepSecurity assesses that the importer ran `ansible-doc` on uploads, executing their Python code inside the import worker that holds the database password, storage access and a Kubernetes service-account token. It also assesses that uploads on 7 December targeted cloud and cluster credentials, the database and users' GitHub OAuth tokens. It found no malicious change to any collection a user would install among the versions published 7 to 26 December that it recovered, and states this is not an all-clear ([StepSecurity, 2026-12-28](https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)).

**Exposure:** organisations that downloaded collections since 7 December, directly or through a mirror or cache ([Lava Security, 2026-12-28](https://lava.security/blog/ansible-galaxy-compromise)), accounts that signed in to Galaxy with GitHub, and self-hosted galaxy_ng or Private Automation Hub instances that accept uploads, for which no Red Hat fix is out ([StepSecurity, 2026-12-28](https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)).

**Detection:** proxy logs since 7 December show Galaxy downloads as connections to `galaxy.ansible.com` for the API and `ansible-galaxy-ng.s3.dualstack.us-east-1.amazonaws.com` for the archive; a CI network monitor shows both from the `ansible-galaxy` process (shown as `python3`) ([StepSecurity, 2026-12-28](https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)).

**Defender takeaway:** community content on Galaxy is unsigned, so signature checks do not help. Keep synced CI and repository caches as evidence, without purging or re-syncing them, and compare them with another source. Before the restart, StepSecurity advised against re-downloading until Red Hat says which versions, if any, were affected ([StepSecurity, 2026-12-28](https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)).

## Update — 2026-12-31T04:48:33Z

Galaxy has been in limited functionality since 30 December 2026: downloads work, uploads are off, all sessions and `GALAXY_TOKEN`s are invalidated, and the Ansible Community saw no corruption or tampering in any artifact ([Ansible Community Forum, 2026-12-26](https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041)). Lava Security says import workers ran `ansible-doc` on uploads and public import logs exposed 31 Galaxy tokens and 62 GitHub tokens ([Lava Security, 2026-12-29](https://lava.security/blog/ansible-galaxy-zero-day-breach)).

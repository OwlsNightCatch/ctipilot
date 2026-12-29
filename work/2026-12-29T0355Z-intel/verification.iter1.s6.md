**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:09:06Z · ended_at=2026-12-29T05:12:40Z · duration_seconds=214

## Verification report: 2026-12-29T0355Z-intel (iter1.s6, role first)

### F3 Citation does not support the claim

#1 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · claim 03ab233596 · "The Ansible Community has taken the site offline, rotated credentials and invalidated all Galaxy sessions (...) [Ansible Community Forum, 2026-12-26](https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041)"
  The clause dates to 26 December a statement the post only carries since its update: the first post ends "Updated 14:20 UTC 2026-12-28", and StepSecurity's timeline says the post of 26 December first described maintenance ("Galaxy taken offline, first described as maintenance") and the community confirmed the incident and the containment on "28 Dec, 14:20". Fix: keep the 26 December link label and name the revision in the prose ("As updated on 28 December, the Ansible Community says it has ..."), which also gives the offline status its as-of date.
  class: revision

### F4 Unsupported / hallucinated facts

#2 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · claim 01ad96b079 · "event_date: "2026-12-28""
  event_date is the date of the Lava report, not of the event. The primary dates the incident: "since December 7, when the attack took place" (discovery 26 December). Fix: event_date 2026-12-07.
  class: date

### F5 Claims missing inline citation

#3 · 2026-12-29/datasport-attackers-copied-online-registrations-and-the-myds · claim 9968e15a4e · "On 28 December 2026, attackers copied about 100,000 online registrations and the myDS athlete database with more than one million entries: names, birth dates, contact and registration data, and for some participants the IBAN."
  The first body paragraph carries no citation, and the one closing the next paragraph does not reach it. The facts are on https://datasport.com/en/cyberangriff. Fix: add the [Datasport, 2026-12-28] link to this paragraph or join the two paragraphs.
  class: uncited

### F8 Needs more research

#4 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · "**Detection:** compare saved archive checksums with those recorded at approval, since a fresh download only shows what Galaxy serves now"
  The line repeats actions[0] and the entry gives no way to find which jobs and hosts downloaded from Galaxy, the first question of any response. StepSecurity (cited): "Downloads from Galaxy show up as two connections from the ansible-galaxy process (shown as python3): one to galaxy.ansible.com for the API and one to ansible-galaxy-ng.s3.dualstack.us-east-1.amazonaws.com for the archive itself." Fix: replace the Detection line with this sign (proxy, CI and process network logs since 7 December).

#5 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · "compare archive SHA-256 checksums with those recorded at approval"
  actions[0] and the Detection line only work for teams that recorded checksums at approval and kept the archive. The sources give the fallback: Lava "If you kept only the installed files, compare them with a trusted copy from an approved build", StepSecurity "Use the publisher's git tag or GitHub release, or the public mirror's first copy". StepSecurity also says roles download from GitHub, so the check for a role is its source repository, not a checksum. Fix: in actions[0] add "or, where none was recorded, with the publisher's git tag or release".

#6 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · "**Exposure:** organisations that downloaded collections since 7 December, directly or through a mirror or cache."
  The line names one exposed group, while actions[1] and actions[2] act on others that no body text calls exposed. StepSecurity (cited): "Your GitHub account, if you ever logged in to Galaxy with GitHub" and "Self-hosted galaxy_ng or Private Automation Hub. If you run your own instance that lets users upload collections ... until Red Hat ships a fix". A team that downloaded nothing in the window would read itself as unaffected. Fix: add both groups to the Exposure line (the pinning sentence can go if words are short) and say no Red Hat fix is out for self-hosted instances.
  class: scope

### F11 Editorial / less-is-more flags

#7 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · "It found no malicious change to any installable collection among the versions published 7 to 26 December that it recovered"
  StepSecurity says "no malicious change to any collection a user would install". The attacker's 14 uploads were installable, and the same page says they "should not exist anywhere in your environment". Fix: "any collection a user would install".
  class: scope

#8 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · "treat hosts that ran an unexplained difference as potentially compromised"
  A host does not run a difference. Lava: "treat the systems where the collection ran as potentially compromised". Fix: "where a collection with an unexplained difference ran, treat the hosts as potentially compromised".
  class: actions

#9 · 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket · "unrestricted transport-factory selection in WebSocket connectors"
  Apache says the product "does not sufficiently restrict transport-factory selection"; "unrestricted" says there is no restriction at all. Fix: "insufficiently restricted transport-factory selection".
  class: modality

#10 · 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket · "**Detection:** firewall or proxy logs for upgrade requests to the WebSocket ports from outside the expected client networks"
  A firewall log records connections, not HTTP upgrade requests, and the line does not name the port the entry itself gives (61614). Fix: "connections to the WebSocket ports (61614 in the shipped configuration) from outside the expected client networks, in firewall or proxy logs".

### Verdict

NEEDS_FIXES (truth: 2, editorial: 4, advisory: 4)

Coverage: whole-run coverage checks belong to shard s1; not run here
Claims: 42 in scope, 42 with a verdict row (F3 1, F4 1, F5 1, ok 39)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  claim_id: "03ab233596"
  url_or_quote: "The Ansible Community has taken the site offline, rotated credentials and invalidated all Galaxy sessions (...) [Ansible Community Forum, 2026-12-26](https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041)"
  summary: 'The clause dates to 26 December a statement the post only carries since its update: the first post ends "Updated 14:20 UTC 2026-12-28", and StepSecurity''s timeline says the post of 26 December first described maintenance ("Galaxy taken offline, first described as maintenance") and the community confirmed the incident and the containment on "28 Dec, 14:20". Fix: keep the 26 December link label and name the revision in the prose ("As updated on 28 December, the Ansible Community says it has ..."), which also gives the offline status its as-of date.'
- code: F4
  category: hallucinated-fact
  class: date
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  claim_id: "01ad96b079"
  url_or_quote: 'event_date: "2026-12-28"'
  summary: 'event_date is the date of the Lava report, not of the event. The primary dates the incident: "since December 7, when the attack took place" (discovery 26 December). Fix: event_date 2026-12-07.'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-29/datasport-attackers-copied-online-registrations-and-the-myds
  claim_id: "9968e15a4e"
  url_or_quote: "On 28 December 2026, attackers copied about 100,000 online registrations and the myDS athlete database with more than one million entries: names, birth dates, contact and registration data, and for some participants the IBAN."
  summary: 'The first body paragraph carries no citation, and the one closing the next paragraph does not reach it. The facts are on https://datasport.com/en/cyberangriff. Fix: add the [Datasport, 2026-12-28] link to this paragraph or join the two paragraphs.'
- code: F8
  category: needs-more-research
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  url_or_quote: "**Detection:** compare saved archive checksums with those recorded at approval, since a fresh download only shows what Galaxy serves now"
  summary: 'The line repeats actions[0] and the entry gives no way to find which jobs and hosts downloaded from Galaxy, the first question of any response. StepSecurity (cited): "Downloads from Galaxy show up as two connections from the ansible-galaxy process (shown as python3): one to galaxy.ansible.com for the API and one to ansible-galaxy-ng.s3.dualstack.us-east-1.amazonaws.com for the archive itself." Fix: replace the Detection line with this sign (proxy, CI and process network logs since 7 December).'
- code: F8
  category: needs-more-research
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  url_or_quote: "compare archive SHA-256 checksums with those recorded at approval"
  summary: 'actions[0] and the Detection line only work for teams that recorded checksums at approval and kept the archive. The sources give the fallback: Lava "If you kept only the installed files, compare them with a trusted copy from an approved build", StepSecurity "Use the publisher''s git tag or GitHub release, or the public mirror''s first copy". StepSecurity also says roles download from GitHub, so the check for a role is its source repository, not a checksum. Fix: in actions[0] add "or, where none was recorded, with the publisher''s git tag or release".'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  url_or_quote: "**Exposure:** organisations that downloaded collections since 7 December, directly or through a mirror or cache."
  summary: 'The line names one exposed group, while actions[1] and actions[2] act on others that no body text calls exposed. StepSecurity (cited): "Your GitHub account, if you ever logged in to Galaxy with GitHub" and "Self-hosted galaxy_ng or Private Automation Hub. If you run your own instance that lets users upload collections ... until Red Hat ships a fix". A team that downloaded nothing in the window would read itself as unaffected. Fix: add both groups to the Exposure line (the pinning sentence can go if words are short) and say no Red Hat fix is out for self-hosted instances.'
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  url_or_quote: "It found no malicious change to any installable collection among the versions published 7 to 26 December that it recovered"
  summary: 'StepSecurity says "no malicious change to any collection a user would install". The attacker''s 14 uploads were installable, and the same page says they "should not exist anywhere in your environment". Fix: "any collection a user would install".'
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  url_or_quote: "treat hosts that ran an unexplained difference as potentially compromised"
  summary: 'A host does not run a difference. Lava: "treat the systems where the collection ran as potentially compromised". Fix: "where a collection with an unexplained difference ran, treat the hosts as potentially compromised".'
- code: F11
  category: editorial-advisory
  class: modality
  entry: 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket
  url_or_quote: "unrestricted transport-factory selection in WebSocket connectors"
  summary: 'Apache says the product "does not sufficiently restrict transport-factory selection"; "unrestricted" says there is no restriction at all. Fix: "insufficiently restricted transport-factory selection".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/cve-2026-149118-apache-activemq-classic-websocket
  url_or_quote: "**Detection:** firewall or proxy logs for upgrade requests to the WebSocket ports from outside the expected client networks"
  summary: 'A firewall log records connections, not HTTP upgrade requests, and the line does not name the port the entry itself gives (61614). Fix: "connections to the WebSocket ports (61614 in the shipped configuration) from outside the expected client networks, in firewall or proxy logs".'
```

## Retro

The scope and cached bodies were small and sufficient; no fresh fetch was needed beyond the CVE record and KEV lookups.
Nothing in the scope flagged that the forum post's dated label precedes its 28 December update; a revision-note passage for forum posts that print 'Updated ...' would point there directly.

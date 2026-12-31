**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:35:38Z · ended_at=2026-12-29T05:39:40Z · duration_seconds=242

## Verification report: 2026-12-29T0355Z-intel (iter2.s3, role post-fix)

### Deltas

- 22 authentik stopgap action: confirmed fixed (IT-Connect carries it; authentik SECURITY.md lists only 2026.8.x and 2026.11.x as supported).
- 27 authentik as-of date: confirmed fixed ("as of 28 December").
- 28 kbarticle/vote bullet: confirmed fixed, cited to Huntress with extra_actions/sqllookup; the neighbouring IIS bullet now takes that citation as its next one (new F3).
- 29 change line vs section: section now carries preserve and check steps, but the new sentence places the checks before the upgrade (new F3).
- 30 title effects per CVE: confirmed fixed.
- 34 Triage citation: partly fixed; the three-requests clause is carried by the Halo guide, the renderer clause on the same line only by Huntress (new F3).
- 38 actions[1] after-hit condition: confirmed fixed (isolate, keep logs, contact Halo support).
- 39 SQL account and portal login hardening: confirmed fixed, both citations carry it.
- 41 stages that start no process: confirmed restored, Huntress carries it.
- 43 status page date: confirmed fixed (post stamped 28 December 3:58PM UTC).
- 86 SonicWall summary impact: applied, but it drops "where SSH is reachable" (new F3).
- 87 SonicWall record summary unconfirmed clause: confirmed fixed.

### F3 Citation does not support the claim

#1 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · claim 01d7301362 · "Before upgrading, copy the IIS logs and SentItems folders and back up the database, then run Halo's compromise checks"
  The sentence added by the fix drops the upgrade step, so it orders the compromise checks before the upgrade. Halo's guide: 'Just before you upgrade, copy the IIS logs ... Then upgrade and run the checks, which show whether the flaw was used before the upgrade.' The change line and actions[1] say upgrade first. Fix: 'Before upgrading, copy the IIS logs and SentItems folders and back up the database; after upgrading, run Halo's compromise checks: ...'.
  class: fix

#2 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · claim 0dbbfc20e9 · "**Triage:** HaloPSA itself runs the renderer for email-template previews, and each of the three requests is normal alone"
  The line's only citation is Halo's checking guide, which never says HaloPSA runs a renderer for previews (no 'render' in the extract or raw page; it only lists processes started by w3wp.exe or wkhtmltoimage.exe). Huntress carries it: 'HaloPSA renders the preview with its bundled wkhtmltoimage.exe'. Fix: add the Huntress citation to the line.
  class: attribution

#3 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · claim a67d49b18e · "IIS logs, all retained: any path containing `/Attachments/SentItems/`, or one non-browser client sending several anonymous `POST /api/Tickets`, then `POST /api/EmailStore` and `POST /api/EmailTemplate/preview`, answered 2xx."
  The bullet has no citation of its own and the next one in the Detection list is Huntress, which has no EmailStore request, no SentItems request path and no non-browser condition (it shows SentItems only as a file path in the process tree). Halo's checking guide carries all of it. Fix: cite the Halo guide on this bullet.
  class: uncited

#4 · 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api · claim dff307829c · "It lets attackers read and change settings, maybe the OS too."
  The restored summary clause drops the condition on operating-system takeover. SonicWall: 'On appliances where SSH is reachable, the attacker may be able to take control of the underlying operating system.' The body keeps it. Fix: 'maybe the OS too where SSH is reachable'.
  class: modality

### F8 Needs more research

#5 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · "one non-browser client sending several anonymous `POST /api/Tickets`, then `POST /api/EmailStore` and `POST /api/EmailTemplate/preview`, answered 2xx"
  The IIS request sign needs all three steps, so an intrusion that stops after stage 1 (database access and admin API key, which the entry says start no process) is not matched by any log sign except a plain kbarticle vote bullet. Huntress Update #2 (in-window, from the attack it saw) gives a stage-1 pattern: 'POST /api/Tickets followed within seconds by POST /api/Tickets?includeallwarnings=true from the same IP address, where the server responds 201'; Halo's guide also flags several POST /api/Tickets within seconds as step 1. Decision: whether a server with no SentItems or preview hit is still suspect. Fix: add that sequence to the first bullet as a sign of its own (https://www.huntress.com/blog/halo2shell-halopsa).
  class: exploitation

### F11 Editorial / less-is-more flags

#6 · 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated · "On 28 December Halo reported exploitation of some unpatched self-hosted HaloPSA servers, whose flaws are now CVE-2026-160777 and CVE-2026-160778 and are fixed in 2.250.115 (stable) and 2.264.9 (beta)."
  The record summary states less than its section, which also says to preserve logs and a database backup, run the compromise checks, remove sysadmin and xp_cmdshell from the SQL account and require portal logins. Fix: add one clause for these.
  class: actions

### Verdict

NEEDS_FIXES (truth: 4, editorial: 1, advisory: 1)

Coverage: no missed angle found (whole-run missed angles belong to shard s1)
Claims: 44 in scope, 44 with a verdict row (F3 4, ok 40)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  claim_id: 01d7301362
  url_or_quote: Before upgrading, copy the IIS logs and SentItems folders and back up the database, then run Halo's compromise checks
  summary: 'The sentence added by the fix drops the upgrade step, so it orders the compromise checks before the upgrade. Halo''s guide: ''Just before you upgrade, copy the IIS logs ... Then upgrade and run the checks, which show whether the flaw was used before the upgrade.'' The change line and actions[1] say upgrade first. Fix: ''Before upgrading, copy the IIS logs and SentItems folders and back up the database; after upgrading, run Halo''s compromise checks: ...''.'
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  claim_id: 0dbbfc20e9
  url_or_quote: '**Triage:** HaloPSA itself runs the renderer for email-template previews, and each of the three requests is normal alone'
  summary: 'The line''s only citation is Halo''s checking guide, which never says HaloPSA runs a renderer for previews (no ''render'' in the extract or raw page; it only lists processes started by w3wp.exe or wkhtmltoimage.exe). Huntress carries it: ''HaloPSA renders the preview with its bundled wkhtmltoimage.exe''. Fix: add the Huntress citation to the line.'
- code: F3
  category: claim-not-supported
  class: uncited
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  claim_id: a67d49b18e
  url_or_quote: 'IIS logs, all retained: any path containing `/Attachments/SentItems/`, or one non-browser client sending several anonymous `POST /api/Tickets`, then `POST /api/EmailStore` and `POST /api/EmailTemplate/preview`, answered 2xx.'
  summary: 'The bullet has no citation of its own and the next one in the Detection list is Huntress, which has no EmailStore request, no SentItems request path and no non-browser condition (it shows SentItems only as a file path in the process tree). Halo''s checking guide carries all of it. Fix: cite the Halo guide on this bullet.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api
  claim_id: dff307829c
  url_or_quote: It lets attackers read and change settings, maybe the OS too.
  summary: 'The restored summary clause drops the condition on operating-system takeover. SonicWall: ''On appliances where SSH is reachable, the attacker may be able to take control of the underlying operating system.'' The body keeps it. Fix: ''maybe the OS too where SSH is reachable''.'
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  url_or_quote: one non-browser client sending several anonymous `POST /api/Tickets`, then `POST /api/EmailStore` and `POST /api/EmailTemplate/preview`, answered 2xx
  summary: 'The IIS request sign needs all three steps, so an intrusion that stops after stage 1 (database access and admin API key, which the entry says start no process) is not matched by any log sign except a plain kbarticle vote bullet. Huntress Update #2 (in-window, from the attack it saw) gives a stage-1 pattern: ''POST /api/Tickets followed within seconds by POST /api/Tickets?includeallwarnings=true from the same IP address, where the server responds 201''; Halo''s guide also flags several POST /api/Tickets within seconds as step 1. Decision: whether a server with no SentItems or preview hit is still suspect. Fix: add that sequence to the first bullet as a sign of its own (https://www.huntress.com/blog/halo2shell-halopsa).'
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated
  url_or_quote: On 28 December Halo reported exploitation of some unpatched self-hosted HaloPSA servers, whose flaws are now CVE-2026-160777 and CVE-2026-160778 and are fixed in 2.250.115 (stable) and 2.264.9 (beta).
  summary: 'The record summary states less than its section, which also says to preserve logs and a database backup, run the compromise checks, remove sysadmin and xp_cmdshell from the SQL account and require portal logins. Fix: add one clause for these.'
```

## Retro

Cost was low: every cited page was cached and short; only the Halo guide and Huntress post needed a full read.
The scope marked CVE-2026-160778 cve_uncached although the cached VulnCheck page names it in its description; counting page metadata would save a cve-record lookup.

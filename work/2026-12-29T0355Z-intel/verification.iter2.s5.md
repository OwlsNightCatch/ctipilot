**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:35:39Z · ended_at=2026-12-29T05:40:58Z · duration_seconds=319

## Verification report: 2026-12-29T0355Z-intel (iter2.s5, role post-fix)

### Deltas

- 14 (CleverReach 06:02 detected, 06:52 ended): confirmed fixed against the notice.
- 45 (Evidian sourcing_note names ENISA and Orange): confirmed fixed; Assigner OCD on EUVD supports 'the CNA'.
- 46 (Orange no longer said to assign the CVE): confirmed fixed.
- 47 (section revokes FIDO2 credentials): confirmed fixed; CCB carries it.
- 48 (partial, workaround in CVE record): accepted; CERT-FR points there and the record does carry a workaround (read this pass).
- 49 (HotFix builds in cves[].fixed and section): confirmed against Orange; the missing upgrade step is raised as a new F8.
- 50 (9.0.10 gap stated): confirmed applied.
- 68 (statement dated 'as updated on 28 December'): confirmed fixed.
- 69 (event_date 2026-12-07): confirmed fixed.
- 71 (Detection finds Galaxy downloads): applied; process-name overreach for proxy logs raised low confidence.
- 72 (git tag or release fallback): applied; roles still lack a fitting check (F18).
- 73 (Exposure names GitHub-login accounts and self-hosted hubs): confirmed fixed.
- 74 ('any collection a user would install'): confirmed fixed.
- 75 (hosts where a differing collection ran): confirmed fixed.
- 78 (F5 paragraph reports Lupovis sensors): confirmed fixed.
- 79 (EUVD 2026-12-05): confirmed against the cached record; the record summary omits the change (new F8).
- 80 (window 'reachable before it was hotfixed'): confirmed fixed.
- 81 (two requests three seconds apart): confirmed; the evidence quote is a fragment (F11).
- 82 (change line says a script installing an iRule was found): confirmed fixed.
- 83 (exploit request paths in Detection): confirmed fixed; 'Unexpected executables in /tmp' is the source's own wording, not re-raised.
- 88 (T1036 added): confirmed.

### F3 Citation does not support the claim

#6 · 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution · claim d6d3fb7f45 · "A mitigation you did not deploy therefore means compromise."
  (low confidence) The sentence sits after the Lupovis citation, so the ENISA EUVD citation that follows covers it, and that page says nothing on mitigations. The support is on the Lupovis page ("A virtual patch you did not deploy means someone exploited the box and closed the door"). Fix: move the sentence inside the Lupovis citation (before its parenthesis).
  class: uncited

#7 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · claim 8a4b849d41 · "proxy, CI and process network logs since 7 December show Galaxy downloads as two connections from the `ansible-galaxy` process (shown as `python3`)"
  (low confidence) StepSecurity states the process view for its own CI monitor ("select Network Events. Search for galaxy. Downloads from Galaxy show up as two connections from the ansible-galaxy process (shown as python3)"). A proxy log carries no process name. Fix: "proxy logs show connections to galaxy.ansible.com and the Galaxy S3 bucket; a CI network monitor shows both from the ansible-galaxy process (shown as python3)".
  class: scope

### F8 Needs more research

#1 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · "**Defender takeaway:** community content on Galaxy is unsigned, so signature checks do not help here"
  No surface says to keep the evidence or to hold off re-downloading, and both change what a responder does. StepSecurity (cited): "Do not re-download from Galaxy when it returns until Red Hat publishes which versions, if any, were affected. Keep using the copies you already have." and "Keep CI caches, Artifactory or Nexus remotes and private Automation Hub caches that synced from Galaxy. Do not purge or re-sync them yet." Lava (cited): "Preserve relevant build logs, downloaded archives and cached artifacts". A team that flushes or re-syncs caches as containment destroys the files actions[0] tells it to compare. Fix: replace the takeaway (or add to it) with "keep CI and repository caches that synced from Galaxy without purging or re-syncing them, and do not re-download from Galaxy until Red Hat says which versions were affected", cited to StepSecurity.
  class: fix

#4 · 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated · "Install the 9.0.10 Evolution 10 HotFix for your patch level"
  The affected range is 9.0.7.5 to 9.0.9.10, but no surface says that such an install has no HotFix of its own and has to move to a 9.0.10 build. A team on 9.0.9.x has no "9.0.10 patch level". https://advisories.orangecyberdefense.com/api/advisories/170/ (cited) lists affected "9.0.9.10" and fixed builds only on 9.0.10.8 to 9.0.10.15. This changes the plan (an upgrade, with the workaround meanwhile, not a quick HotFix). Fix, in the section and actions[0]: "No HotFix is listed below 9.0.10, so move an affected install to a listed 9.0.10 build and apply its HotFix". The section's "apply it there too" and its opening "Then revoke" then also get a clear instruction to refer to.
  class: version

#5 · 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution · "Lupovis reports that on 27 December one unauthenticated request to one of its BIG-IP APM sensors created an administrator account, and a second, signed in as it, opened a reverse shell; files it obtained from one operator include a script installing an iRule that blocks the same flaw, beside a tunnelling tool."
  The record summary of 2026-12-29T04:46:00Z does not state what its section states: the section also corrects the exploitation start ("ENISA's record now dates exploitation from 2026-12-05, four days before F5's fix, where it earlier read 2024-12-05"). This reverses a published fact (two years before disclosure becomes four days before the fix) and sets the compromise-check window, so the update history must carry it. Fix: add to the record summary "ENISA's record now dates exploitation from 2026-12-05, four days before the fix, not 2024-12-05".
  class: date

### F11 Editorial / less-is-more flags

#8 · 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution · "in two requests three seconds apart. The first"
  The new evidence quote is a cut-off fragment (end of one sentence and two words of the next), meaningless on its own. Replace it with a whole clause of the Lupovis page, for example "a single HTTP request to one of our F5 BIG-IP APM sensors created a new administrator account, and three seconds later used it to open a reverse shell."

#9 · 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution · "ENISA's record now dates exploitation from 2026-12-05"
  The record revised its date without moving its "updated Dec 16, 2026" stamp, so name the day it was read: "as read on 29 December" instead of "now".
  class: revision

#10 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · "through a zero-day and the registry is offline."
  A status that can change carries no date in the summary. Fix: "the registry is offline as of 28 December" (the date of the forum update).
  class: date

### F18 Action-item discipline

#2 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · claim 2edebe02e5 · "List Ansible collections and roles pulled from Galaxy since 7 December, directly or through a mirror or cache, and compare archive SHA-256 checksums with those recorded at approval"
  The action lists roles but its only integrity check (archive checksums) does not fit them. https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure: "Check roles. Roles download their code from GitHub; only Galaxy's pointer to the repository could have changed. Check that each role you installed came from the repository you expect". A redirected role pointer is not looked for. Fix: add "for roles, check that each came from the repository you expect".
  class: actions

#3 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · claim aabee378d8 · "review imports since 7 December and rotate import-worker credentials"
  The sign to look for is dropped, so the review has no criterion. StepSecurity (cited): "review imports since 7 December for collections with doc fragments or filter plugins". Fix: "review imports since 7 December for collections with doc fragments or filter plugins".
  class: actions

### Verdict

NEEDS_FIXES (truth: 0, editorial: 5, advisory: 5)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 43 in scope, 43 with a verdict row (F18 2, F3 2, ok 39)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  url_or_quote: "**Defender takeaway:** community content on Galaxy is unsigned, so signature checks do not help here"
  summary: 'No surface says to keep the evidence or to hold off re-downloading, and both change what a responder does. StepSecurity (cited): "Do not re-download from Galaxy when it returns until Red Hat publishes which versions, if any, were affected. Keep using the copies you already have." and "Keep CI caches, Artifactory or Nexus remotes and private Automation Hub caches that synced from Galaxy. Do not purge or re-sync them yet." Lava (cited): "Preserve relevant build logs, downloaded archives and cached artifacts". A team that flushes or re-syncs caches as containment destroys the files actions[0] tells it to compare. Fix: replace the takeaway (or add to it) with "keep CI and repository caches that synced from Galaxy without purging or re-syncing them, and do not re-download from Galaxy until Red Hat says which versions were affected", cited to StepSecurity.'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  claim_id: "2edebe02e5"
  url_or_quote: "List Ansible collections and roles pulled from Galaxy since 7 December, directly or through a mirror or cache, and compare archive SHA-256 checksums with those recorded at approval"
  summary: 'The action lists roles but its only integrity check (archive checksums) does not fit them. https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure: "Check roles. Roles download their code from GitHub; only Galaxy''s pointer to the repository could have changed. Check that each role you installed came from the repository you expect". A redirected role pointer is not looked for. Fix: add "for roles, check that each came from the repository you expect".'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  claim_id: "aabee378d8"
  url_or_quote: "review imports since 7 December and rotate import-worker credentials"
  summary: 'The sign to look for is dropped, so the review has no criterion. StepSecurity (cited): "review imports since 7 December for collections with doc fragments or filter plugins". Fix: "review imports since 7 December for collections with doc fragments or filter plugins".'
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated
  url_or_quote: "Install the 9.0.10 Evolution 10 HotFix for your patch level"
  summary: 'The affected range is 9.0.7.5 to 9.0.9.10, but no surface says that such an install has no HotFix of its own and has to move to a 9.0.10 build. A team on 9.0.9.x has no "9.0.10 patch level". https://advisories.orangecyberdefense.com/api/advisories/170/ (cited) lists affected "9.0.9.10" and fixed builds only on 9.0.10.8 to 9.0.10.15. This changes the plan (an upgrade, with the workaround meanwhile, not a quick HotFix). Fix, in the section and actions[0]: "No HotFix is listed below 9.0.10, so move an affected install to a listed 9.0.10 build and apply its HotFix". The section''s "apply it there too" and its opening "Then revoke" then also get a clear instruction to refer to.'
- code: F8
  category: needs-more-research
  class: date
  entry: 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution
  url_or_quote: "Lupovis reports that on 27 December one unauthenticated request to one of its BIG-IP APM sensors created an administrator account, and a second, signed in as it, opened a reverse shell; files it obtained from one operator include a script installing an iRule that blocks the same flaw, beside a tunnelling tool."
  summary: 'The record summary of 2026-12-29T04:46:00Z does not state what its section states: the section also corrects the exploitation start ("ENISA''s record now dates exploitation from 2026-12-05, four days before F5''s fix, where it earlier read 2024-12-05"). This reverses a published fact (two years before disclosure becomes four days before the fix) and sets the compromise-check window, so the update history must carry it. Fix: add to the record summary "ENISA''s record now dates exploitation from 2026-12-05, four days before the fix, not 2024-12-05".'
- code: F3
  category: claim-not-supported
  class: uncited
  entry: 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution
  claim_id: "d6d3fb7f45"
  url_or_quote: "A mitigation you did not deploy therefore means compromise."
  summary: '(low confidence) The sentence sits after the Lupovis citation, so the ENISA EUVD citation that follows covers it, and that page says nothing on mitigations. The support is on the Lupovis page ("A virtual patch you did not deploy means someone exploited the box and closed the door"). Fix: move the sentence inside the Lupovis citation (before its parenthesis).'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  claim_id: "8a4b849d41"
  url_or_quote: "proxy, CI and process network logs since 7 December show Galaxy downloads as two connections from the `ansible-galaxy` process (shown as `python3`)"
  summary: '(low confidence) StepSecurity states the process view for its own CI monitor ("select Network Events. Search for galaxy. Downloads from Galaxy show up as two connections from the ansible-galaxy process (shown as python3)"). A proxy log carries no process name. Fix: "proxy logs show connections to galaxy.ansible.com and the Galaxy S3 bucket; a CI network monitor shows both from the ansible-galaxy process (shown as python3)".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution
  url_or_quote: "in two requests three seconds apart. The first"
  summary: 'The new evidence quote is a cut-off fragment (end of one sentence and two words of the next), meaningless on its own. Replace it with a whole clause of the Lupovis page, for example "a single HTTP request to one of our F5 BIG-IP APM sensors created a new administrator account, and three seconds later used it to open a reverse shell."'
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution
  url_or_quote: "ENISA's record now dates exploitation from 2026-12-05"
  summary: 'The record revised its date without moving its "updated Dec 16, 2026" stamp, so name the day it was read: "as read on 29 December" instead of "now".'
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  url_or_quote: "through a zero-day and the registry is offline."
  summary: 'A status that can change carries no date in the summary. Fix: "the registry is offline as of 28 December" (the date of the forum update).'
```

## Retro

The scope file and review views were enough; the cached bodies answered every claim, one cve-record lookup aside.
A JSON API advisory and a JS-shell human page (Orange) cost two extra fetches; none needed otherwise.

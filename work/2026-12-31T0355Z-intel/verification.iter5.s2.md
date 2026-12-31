**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T06:29:38Z · ended_at=2026-12-31T06:36:00Z · duration_seconds=382

## Verification report: 2026-12-31T0355Z-intel (iter5.s2, role post-fix)

### Deltas

- #3 NetScaler: confirmed fixed, both summaries name the 13.1 FIPS/NDcPP build 13.1-37.296 (SOCRadar table).
- #5 Zabbix: confirmed fixed, the body says a reproducer is published (ticket 'Reproducer' section and Dockerfile attachment) and poc-public is tagged.
- #9 DarkSword: confirmed fixed (second paragraph states what the kits take and what to do after a hit, ReconX carries both).
- #10 Dirty Wrap: confirmed fixed (OpenShift 4 and 5 node images 'Affected' in Red Hat's package_state; summaries say RHEL).
- #12 PaperCut credibility: confirmed applied (1, classification in the record fields).
- #13 PaperCut T1059.007: confirmed applied (Lupovis ATT&CK table).
- #14 PaperCut record summary: confirmed fixed, it carries the post-upgrade review.
- #15 Trellix title: confirmed fixed, it says CISA lists all three as exploited (KEV added 2026-12-30).

### F3 Citation does not support the claim

#5 · 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function · claim 68debea6e9 · "have the host stop attacker processes running from /tmp (they restore deleted files)"
  Low severity: the hedge and the condition are dropped. https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/ says of baby.php only: "It can also leave a PHP process running from `/tmp`, from a file ending `xhand.Lock`, that restores a deleted file.", and step 5 reads "If you found `baby.php`, ask the host to stop its process in `/tmp`". The action states that attacker processes in /tmp restore files (the kit's restorer is the .g- PHP file). Fix: "have the host stop attacker processes running from /tmp (one can restore deleted files)".
  class: modality

### F8 Needs more research

#1 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · "In a post of 30 December, ClickDimensions asks customers to review activity from 16 December, starting with the Dynamics CRM audit logs"
  The record of 2026-12-31T04:48:33Z has no change line, although its section tells a team that already worked this 9-day-old entry to do something different: review from 16 December instead of 18, read the Dynamics CRM audit logs and, for over-privileged identities, the Microsoft 365 audit logs. https://status.clickdimensions.com/incidents/ssjkfrq1f1h4: "make the following reviews beginning December 16, 2026 forward". Fix: add to the record change {kind: action, line: "ClickDimensions now asks for review from 16 December, not 18, starting with Dynamics CRM audit logs: extend any review already run."}.
  class: date

#2 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · "review them from 2026-12-16 for unrecognised sign-ins"
  The Detection line gives no baseline, while the cited status page gives one. https://status.clickdimensions.com/incidents/ssjkfrq1f1h4: "Sign-in logs: Sign-in logs, under service principal sign-ins, for each of these applications. Look for sign-ins from the networks listed below." and "Sign-ins from these networks used the client identifiers" (two named); the 30 December post repeats the list. Neither the Detection line, the action nor the section says that the vendor publishes source networks and client identifiers to match. Fix, without printing any value: "review them from 2026-12-16 for sign-ins from the networks and client identifiers the vendor's status page lists, and any other you do not recognise".
  class: scope

#3 · 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset · "Patched packages exist for [Red Hat] ... no fix is listed for Debian 11, Ubuntu 20.04 and older or RHEL 7 and older"
  A branch without a fix is missing. https://access.redhat.com/security/cve/cve-2026-136270, "Package states (unfixed or not affected)": "Red Hat OpenShift Container Platform 4 | openshift/ose-rhel-coreos-8 | Affected", the same for coreos-9, and "Platform 5" coreos-10 and coreos-9 "Affected", with no advisory in the fixed table. A platform team reads "patched packages exist for Red Hat" as covering its nodes. Fix: end the sentence "... or RHEL 7 and older; Red Hat also lists OpenShift 4 and 5 node images (RHEL CoreOS) as affected with no fix listed", and add the same to cves[].fixed.
  class: scope

#4 · 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more · "**Defender takeaway:** fetch your pages as an iPhone would, and start with script files changed on 13 August, 26 August and 3 September 2026"
  A site owner who checks these three days misses other waves on the same page. https://reconx.io/research/darksword-iphone-hack-infected-websites, waves table: "10 July | 6", "13 August | 53", "26 August | 19", "3 September | 11", "19 September to 11 October | 13", "12 December | 5". The wave of 19 September to 11 October is larger than that of 3 September, 12 December is the latest, and the Detection line searches logs "since July". Fix: "... start with script files changed on a day nobody worked on the site; ReconX's waves run from 10 July to 12 December 2026, the largest on 13 August".
  class: date

### Verdict

NEEDS_FIXES (truth: 1, editorial: 4, advisory: 0)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 37 in scope, 37 with a verdict row (F3 1, ok 36)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: date
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  url_or_quote: "In a post of 30 December, ClickDimensions asks customers to review activity from 16 December, starting with the Dynamics CRM audit logs"
  summary: >-
    The record of 2026-12-31T04:48:33Z has no change line, although its section tells a team that already worked this 9-day-old entry to do something different: review from 16 December instead of 18, read the Dynamics CRM audit logs and, for over-privileged identities, the Microsoft 365 audit logs. https://status.clickdimensions.com/incidents/ssjkfrq1f1h4: "make the following reviews beginning December 16, 2026 forward". Fix: add to the record change {kind: action, line: "ClickDimensions now asks for review from 16 December, not 18, starting with Dynamics CRM audit logs: extend any review already run."}.
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  url_or_quote: "review them from 2026-12-16 for unrecognised sign-ins"
  summary: >-
    The Detection line gives no baseline, while the cited status page gives one. https://status.clickdimensions.com/incidents/ssjkfrq1f1h4: "Sign-in logs: Sign-in logs, under service principal sign-ins, for each of these applications. Look for sign-ins from the networks listed below." and "Sign-ins from these networks used the client identifiers" (two named); the 30 December post repeats the list. Neither the Detection line, the action nor the section says that the vendor publishes source networks and client identifiers to match. Fix, without printing any value: "review them from 2026-12-16 for sign-ins from the networks and client identifiers the vendor's status page lists, and any other you do not recognise".
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset
  url_or_quote: "Patched packages exist for [Red Hat] ... no fix is listed for Debian 11, Ubuntu 20.04 and older or RHEL 7 and older"
  summary: >-
    A branch without a fix is missing. https://access.redhat.com/security/cve/cve-2026-136270, "Package states (unfixed or not affected)": "Red Hat OpenShift Container Platform 4 | openshift/ose-rhel-coreos-8 | Affected", the same for coreos-9, and "Platform 5" coreos-10 and coreos-9 "Affected", with no advisory in the fixed table. A platform team reads "patched packages exist for Red Hat" as covering its nodes. Fix: end the sentence "... or RHEL 7 and older; Red Hat also lists OpenShift 4 and 5 node images (RHEL CoreOS) as affected with no fix listed", and add the same to cves[].fixed.
- code: F8
  category: needs-more-research
  class: date
  entry: 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more
  url_or_quote: "**Defender takeaway:** fetch your pages as an iPhone would, and start with script files changed on 13 August, 26 August and 3 September 2026"
  summary: >-
    A site owner who checks these three days misses other waves on the same page. https://reconx.io/research/darksword-iphone-hack-infected-websites, waves table: "10 July | 6", "13 August | 53", "26 August | 19", "3 September | 11", "19 September to 11 October | 13", "12 December | 5". The wave of 19 September to 11 October is larger than that of 3 September, 12 December is the latest, and the Detection line searches logs "since July". Fix: "... start with script files changed on a day nobody worked on the site; ReconX's waves run from 10 July to 12 December 2026, the largest on 13 August".
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function
  claim_id: "68debea6e9"
  url_or_quote: "have the host stop attacker processes running from /tmp (they restore deleted files)"
  summary: >-
    Low severity: the hedge and the condition are dropped. https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/ says of baby.php only: "It can also leave a PHP process running from `/tmp`, from a file ending `xhand.Lock`, that restores a deleted file.", and step 5 reads "If you found `baby.php`, ask the host to stop its process in `/tmp`". The action states that attacker processes in /tmp restore files (the kit's restorer is the .g- PHP file). Fix: "have the host stop attacker processes running from /tmp (one can restore deleted files)".
```

## Retro

The CERT-Bund 'unpatched' clause cost two fetches: the portal URL reads through CSAF, which carries no patch status; the flag sits only in BSI's list API (noPatch) and feed title.
Printing a BSI list payload through jina's failure path dumped 60 KB; a fetch_source recipe printing one advisory's noPatch flag would avoid it.

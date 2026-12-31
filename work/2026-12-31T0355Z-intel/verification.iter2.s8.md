**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T05:42:59Z · ended_at=2026-12-31T05:50:39Z · duration_seconds=460

## Verification report: 2026-12-31T0355Z-intel (iter2.s8, role post-fix)

### Deltas

- 97 Webmin takeaway: confirmed fixed.
- 98 Webmin Planck release wording: confirmed fixed.
- 99 Webmin sudo-login precondition: confirmed fixed in the section and cves[].
- 108 ClickDimensions 'consider': confirmed fixed.
- 109 ClickDimensions 30 December post named: confirmed fixed.
- 110 ClickDimensions eSentire citation placement: confirmed fixed.
- 111 ClickDimensions uncited sentence: confirmed removed.
- 112 ClickDimensions CRM audit logs: confirmed added in section and action.
- 113 ClickDimensions over-privilege condition: applied, but the rewritten action lost the check for secrets added to other applications and limits Entra audit logs to over-privileged registrations (F8).
- 114 change line declined: accepted, entry_record.py supports an action line on a notable entry only for a largely new action.
- 115 Webmin KEV citation: confirmed fixed, neither id is in catalogue 2026.12.30.
- 117 partial: 'As of 31 December' stands on the VulnCheck listing in the section.
- 118 Webmin record summary: confirmed fixed.
- 119 declined: no change needed.
- 134, 135 QEMU shut down and start wording: confirmed fixed.
- 136 QEMU 'As of 31 December': confirmed fixed.
- 144 glibc proof-of-concept sentence: confirmed fixed.
- 145 glibc Exposure: applied, but 'and many servers' was dropped (F8).
- 146 glibc chfn: confirmed fixed.
- 147 glibc branches without fix: Ubuntu and RHEL added, Debian 11 still missing (F8).
- 148 OTRS sourcing_note and NCSC-NL sentence: confirmed fixed, NCSC-2026-0515 is still at version 1.0.0 of 25 November.
- 149 OTRS revision date: NOT fixed, the sentence still carries no date (F3).
- 150 OTRS Detection merge: confirmed fixed.

### F3 Citation does not support the claim

#1 · 2026-12-31/cve-2026-93584-otrs-external-survey-endpoint-unauthenticated · claim 6e773ff910 · "OTRS's advisory, revised after publication, states that CVE-2026-93584 is currently exploited."
  Iteration 1 finding 149 is not fixed: the sentence still names neither the revision date nor the read date, so it is the undated 'later updated' form. A reader cannot tell when OTRS began reporting exploitation, and NCSC-NL reported none on 25 November; the cached page shows date_modified 2026-12-30. Fix: 'OTRS's advisory, revised on 30 December, states that CVE-2026-93584 is currently exploited.'
  class: revision

### F5 Claims missing inline citation

#6 · 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest · claim f692ea6602 · "RHEL 8, 9, 10 and OpenShift packages are still marked affected, and the change costs some CPU and network throughput."
  The sentence follows the section's only citation, so nothing cites it. Red Hat's page carries both facts (the 'Affected' package rows and 'expect a modest increase in host CPU usage and slightly lower VM network throughput'). Fix: move the Red Hat citation to the end of the paragraph, or repeat it.
  class: uncited

### F8 Needs more research

#2 · 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · claim ec95fe3e68 · "review since 2026-12-16 the application's service-principal sign-ins, the Dynamics CRM audit logs for its service user and credentials, and connector activity, extending to Entra and Microsoft 365 audit logs where the registration or a service account held more than the Dynamics 365 System Administrator role"
  This fire's rewrite removed 'secrets added to other applications' from the action and now asks for Entra audit logs only where the registration was over-privileged. The vendor's 30 December post asks everyone to 'Examine sign-in logs and audit logs associated with the ClickDimensions application registration ... for ... modifications to application permissions or owners, newly created credentials', and eSentire saw six new secrets added across three applications, which deleting the original secret does not remove. A team working the action misses that persistence. Fix: restore 'and the Entra audit logs for secrets, certificates, owners or permissions added to it or to any other application registration'.
  class: actions

#3 · 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset · claim 49a17c3eb8 · "exploitation needs installed translations, which desktops have; on RHEL and its rebuilds the translations of `su` and `umount` are enough even in an English install"
  The iteration 1 fix dropped 'and many servers'. Wakefield: 'Desktop installs have them, and so do many servers', and it got root on Debian 12 from official images with default settings. Beside the Ubuntu server exception, a Debian or SUSE server owner now reads this as not exposed. Fix: 'which desktops and many servers have (default Debian 12 images included)'.
  class: scope

#4 · 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset · claim 140c0adf96 · "no fix is listed for Ubuntu 20.04 and older ([Ubuntu]) or RHEL 7 and older"
  The glibc-version condition is missing, so RHEL 7 era hosts read as exposed with no fix. Wakefield says the attack relies on changes 'from glibc 2.32 and 2.33' (backported to RHEL 8 and Debian 11) and lists 'Amazon Linux 2 and CentOS 7, whose glibc versions are too old for our technique' under Not affected; the only range the entry gives is 'glibc 2.2 to 2.44'. Fix: add to Exposure 'Wakefield's technique does not work on CentOS 7 or Amazon Linux 2'.
  class: version

#5 · 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset · claim 987444c7af · "Patched packages exist for Red Hat, Ubuntu and Debian; no fix is listed for Ubuntu 20.04 and older"
  Debian 11 is a branch without a listed fix that the entry omits, although Wakefield rooted it ('Debian 11 | chfn | About 1 in 9'). The cited Debian tracker shows fixed rows for bookworm, trixie, forky and sid only and has no bullseye row, so a Debian 11 owner reads 'Patched packages exist for ... Debian' as update and done. Fix: 'no fix is listed for Debian 11, Ubuntu 20.04 and older or RHEL 7 and older', citing the Debian tracker for the first.
  class: fix

#7 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · claim 8db6f99206 · "until then turn off 'Support full PAM conversations?' after confirming another login path, and limit the Webmin port to trusted addresses."
  (low confidence) The interim step was written for CVE-2026-156569 and does not close the CVE this fire added. Webmin's page gives CVE-2026-158983 as sudo login enabled with 'full PAM conversations or local authentication', so switching PAM conversations off leaves the local-authentication case. Fix: say in the action that the interim step does not cover CVE-2026-158983.
  class: actions

### F11 Editorial / less-is-more flags

#9 · 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset · claim 726a1ae453 · "Fixes for current releases shipped on 8 December"
  The cited Red Hat table dates the RHEL 9 fix (RHSA-2026:110819) 2026-12-09. Fix: 'from 8 December'.
  class: date

### F16 Org-triage or priority miscalibration

#8 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "priority: notable"
  (low confidence) This fire set the flaw to exploited (pre-auth root on a management interface, fix released) and left the priority at notable. The calibration bar gives 'high' for such a flaw where a default setting already protects, and the two settings it needs are not defaults. Fix: raise to high, or keep notable if the two-setting precondition is judged too rare in the constituency.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 5, advisory: 3)

Coverage: no missed angle found
Claims: 61 in scope, 61 with a verdict row (F3 1, F5 1, ok 59)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-31/cve-2026-93584-otrs-external-survey-endpoint-unauthenticated
  claim_id: "6e773ff910"
  url_or_quote: 'OTRS''s advisory, revised after publication, states that CVE-2026-93584 is currently exploited.'
  summary: 'Iteration 1 finding 149 is not fixed: the sentence still names neither the revision date nor the read date, so it is the undated ''later updated'' form. A reader cannot tell when OTRS began reporting exploitation, and NCSC-NL reported none on 25 November; the cached page shows date_modified 2026-12-30. Fix: ''OTRS''s advisory, revised on 30 December, states that CVE-2026-93584 is currently exploited.'''
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline
  claim_id: "ec95fe3e68"
  url_or_quote: 'review since 2026-12-16 the application''s service-principal sign-ins, the Dynamics CRM audit logs for its service user and credentials, and connector activity, extending to Entra and Microsoft 365 audit logs where the registration or a service account held more than the Dynamics 365 System Administrator role'
  summary: 'This fire''s rewrite removed ''secrets added to other applications'' from the action and now asks for Entra audit logs only where the registration was over-privileged. The vendor''s 30 December post asks everyone to ''Examine sign-in logs and audit logs associated with the ClickDimensions application registration ... for ... modifications to application permissions or owners, newly created credentials'', and eSentire saw six new secrets added across three applications, which deleting the original secret does not remove. A team working the action misses that persistence. Fix: restore ''and the Entra audit logs for secrets, certificates, owners or permissions added to it or to any other application registration''.'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset
  claim_id: "49a17c3eb8"
  url_or_quote: 'exploitation needs installed translations, which desktops have; on RHEL and its rebuilds the translations of `su` and `umount` are enough even in an English install'
  summary: 'The iteration 1 fix dropped ''and many servers''. Wakefield: ''Desktop installs have them, and so do many servers'', and it got root on Debian 12 from official images with default settings. Beside the Ubuntu server exception, a Debian or SUSE server owner now reads this as not exposed. Fix: ''which desktops and many servers have (default Debian 12 images included)''.'
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset
  claim_id: "140c0adf96"
  url_or_quote: 'no fix is listed for Ubuntu 20.04 and older ([Ubuntu]) or RHEL 7 and older'
  summary: 'The glibc-version condition is missing, so RHEL 7 era hosts read as exposed with no fix. Wakefield says the attack relies on changes ''from glibc 2.32 and 2.33'' (backported to RHEL 8 and Debian 11) and lists ''Amazon Linux 2 and CentOS 7, whose glibc versions are too old for our technique'' under Not affected; the only range the entry gives is ''glibc 2.2 to 2.44''. Fix: add to Exposure ''Wakefield''s technique does not work on CentOS 7 or Amazon Linux 2''.'
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset
  claim_id: "987444c7af"
  url_or_quote: 'Patched packages exist for Red Hat, Ubuntu and Debian; no fix is listed for Ubuntu 20.04 and older'
  summary: 'Debian 11 is a branch without a listed fix that the entry omits, although Wakefield rooted it (''Debian 11 | chfn | About 1 in 9''). The cited Debian tracker shows fixed rows for bookworm, trixie, forky and sid only and has no bullseye row, so a Debian 11 owner reads ''Patched packages exist for ... Debian'' as update and done. Fix: ''no fix is listed for Debian 11, Ubuntu 20.04 and older or RHEL 7 and older'', citing the Debian tracker for the first.'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest
  claim_id: "f692ea6602"
  url_or_quote: 'RHEL 8, 9, 10 and OpenShift packages are still marked affected, and the change costs some CPU and network throughput.'
  summary: 'The sentence follows the section''s only citation, so nothing cites it. Red Hat''s page carries both facts (the ''Affected'' package rows and ''expect a modest increase in host CPU usage and slightly lower VM network throughput''). Fix: move the Red Hat citation to the end of the paragraph, or repeat it.'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  claim_id: "8db6f99206"
  url_or_quote: 'until then turn off ''Support full PAM conversations?'' after confirming another login path, and limit the Webmin port to trusted addresses.'
  summary: '(low confidence) The interim step was written for CVE-2026-156569 and does not close the CVE this fire added. Webmin''s page gives CVE-2026-158983 as sudo login enabled with ''full PAM conversations or local authentication'', so switching PAM conversations off leaves the local-authentication case. Fix: say in the action that the interim step does not cover CVE-2026-158983.'
- code: F16
  category: org-triage
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: 'priority: notable'
  summary: '(low confidence) This fire set the flaw to exploited (pre-auth root on a management interface, fix released) and left the priority at notable. The calibration bar gives ''high'' for such a flaw where a default setting already protects, and the two settings it needs are not defaults. Fix: raise to high, or keep notable if the two-setting precondition is judged too rare in the constituency.'
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset
  claim_id: "726a1ae453"
  url_or_quote: 'Fixes for current releases shipped on 8 December'
  summary: 'The cited Red Hat table dates the RHEL 9 fix (RHSA-2026:110819) 2026-12-09. Fix: ''from 8 December''.'
```

## Retro

Dated posts on a Statuspage incident need the raw HTML for their timestamps; a per-post date list in the cached extract would make those claims one read.

**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T04:55:48Z · ended_at=2026-12-23T04:59:52Z · duration_seconds=244

## Verification report: 2026-12-23T0355Z-intel (iter2.s3, role post-fix)

### Deltas

- 20 (ivanti takeaway): confirmed fixed. Expel carries the 'compromised' statement, Microsoft disable sign-in and log export, CCB the 'at least 17 December 2026, and earlier where logs allow' bound and Anonymous User.
- 21 (ivanti Detection): confirmed fixed. AADServicePrincipalSignInLogs and the Microsoft-infrastructure-address caveat are back, both on Nomios.
- 22 (ivanti Exposure): confirmed fixed, 'all commercial ITSM customers' matches Expel.
- 36 (webmin action): confirmed fixed. Alternative and prior-login check match the README (end condition wording is an advisory below).
- 37 (webmin pre-2.680 flaw): confirmed fixed. webmin.com/security lists it under 'Webmin prior to 2.680' with 'Upgrading immediately is recommended!'.
- 38 (webmin Exposure/Detection): confirmed fixed. Config keys and benign lookalike match the README.
- 39 (webmin summary date): confirmed fixed, 'as of 2026-12-21'. GitHub releases, read fresh, still show 2.680 as the newest.
- 40 (apple sourcing_note): confirmed fixed. KEV lists CVE-2026-145459, added 2026-12-22, and sourcing_note is in the record's fields.

### F11 Editorial / less-is-more flags

#1 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "**Detection:** ... new accounts, SSH keys and cron jobs for changes nobody made"
  'changes nobody made' reads as changes that never happened. The cited README says to 'Review the Webmin Actions Log for changes or commands you do not recognize'. Write 'for changes or commands you do not recognise'.

#2 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "actions[0]: 'limit access to Webmin's port to a VPN or trusted addresses until a release above 2.680 ships'"
  The README ends the mitigation with 'Install the first Webmin release after 2.680 that includes the fixes below'. 'Until a release above 2.680 ships' lets a reader lift the port restriction when a release appears, before installing it or checking that it carries the fixes. Write 'until you have installed a release above 2.680 that includes the upstream fixes'.
  class: actions

#3 · 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · "techniques: [T1199, T1078.004, T1087.004, T1069.003, T1098.001, T1114.002, T1119, T1555.006, T1580]"
  The section states that the actor searched mailboxes for password, secret, VPN, SQL, connection string and API key, and Microsoft's technique table maps this to T1552.008 ('The actor searched mailboxes for terms such as “password”, “secret”, “vpn”, and “connection string” to find credentials stored in email.'). It is the one row of that table the entry leaves out. Add T1552.008.

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks belong to s1)
Claims: 35 in scope, 35 with a verdict row (ok 35)

### Findings summary (machine-readable)

```yaml
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root"
  url_or_quote: "**Detection:** ... new accounts, SSH keys and cron jobs for changes nobody made"
  summary: "'changes nobody made' reads as changes that never happened. The cited README says to 'Review the Webmin Actions Log for changes or commands you do not recognize'. Write 'for changes or commands you do not recognise'."
- code: "F11"
  category: "editorial-advisory"
  class: "actions"
  entry: "2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root"
  url_or_quote: "actions[0]: 'limit access to Webmin's port to a VPN or trusted addresses until a release above 2.680 ships'"
  summary: "The README ends the mitigation with 'Install the first Webmin release after 2.680 that includes the fixes below'. 'Until a release above 2.680 ships' lets a reader lift the port restriction when a release appears, before installing it or checking that it carries the fixes. Write 'until you have installed a release above 2.680 that includes the upstream fixes'."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer"
  url_or_quote: "techniques: [T1199, T1078.004, T1087.004, T1069.003, T1098.001, T1114.002, T1119, T1555.006, T1580]"
  summary: "The section states that the actor searched mailboxes for password, secret, VPN, SQL, connection string and API key, and Microsoft's technique table maps this to T1552.008 ('The actor searched mailboxes for terms such as “password”, “secret”, “vpn”, and “connection string” to find credentials stored in email.'). It is the one row of that table the entry leaves out. Add T1552.008."
```

## Retro

Reading the scope file with its long mentions block for a sourcing_note absence claim cost more context than the claim needed.
No tool or page problem. One change: none.

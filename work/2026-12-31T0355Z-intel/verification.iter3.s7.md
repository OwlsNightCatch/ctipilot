**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T06:03:19Z · ended_at=2026-12-31T06:09:41Z · duration_seconds=382

## Verification report: 2026-12-31T0355Z-intel (iter3.s7, role post-fix)

### Deltas

- 13 dirty-wrap Red Hat date: confirmed (page public_date 2026-12-16; sources[] and citation say 2026-12-16)
- 14 dirty-wrap Ubuntu date: confirmed (page: Publication date 16 December, Last updated 27 December; label 16 December, prose names 27 December)
- 15 dirty-wrap CloudLinux attribution: confirmed in section, record summary and sourcing_note
- 16 dirty-wrap summary names Red Hat: confirmed
- 21 dirty-wrap section names the Red Hat fix: confirmed (update section now ends with it)
- 22 dirty-wrap takeaway repeat (declined): reasoning holds, the takeaway carries the only cited mitigation text
- 33 UI-TARS takeaway: confirmed, follows Pluto (investigate, then rotate) with the reachable-server condition
- 35 UI-TARS summary: confirmed, opens with In HTTP mode
- 17 synkloader Watch sentence: confirmed, citation repeated after it
- 18 synkloader record summary: confirmed, states three intrusions and the upload in two
- 48 blackboard record summary: confirmed, carries restoration and the remaining SAML step
- 65 OTRS revision date: confirmed (page dateModified 2026-12-30)
- 49 XWiki record summary: confirmed, names 16.10.18, 17.10.9 and 18.4.0
- 51 YOOtheme fixed field: confirmed (page: 4.5.37 has the security fixes)
- 57 YOOtheme cleanup action: cron jobs, processes and administrators added; the stop-process-before-deleting condition is still missing (finding 1)
- 67 glibc servers: confirmed
- 68 glibc CentOS 7 and Amazon Linux 2: confirmed
- 69 glibc Debian 11: confirmed in the body; cves[].fixed not updated (finding 2)
- 73 glibc 'from 8 December': confirmed

### F8 Needs more research

#1 · 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function · "wait 5 minutes, delete all attacker files across the account together, remove cron jobs, processes and administrator accounts you did not create"
  The action puts process removal after file deletion and drops the one condition the cited cleanup sets before it. https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/ step 5 (before step 6, delete) reads "If you found `baby.php`, ask the host to stop its process in `/tmp` before you delete anything", and the same page says that loader "can also leave a PHP process running from `/tmp`, from a file ending `xhand.Lock`, that restores a deleted file". A site cleaned in the order written can get the files back. Fix: after "wait 5 minutes," add "have the host stop any attacker PHP process running from /tmp (it restores deleted files)," with no file names, and keep cron jobs and administrator accounts after the deletion.
  class: actions

### F9 Surface contradiction

#3 · 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader · "restricting or disabling external and cross-tenant Teams chat removes the delivery path outright"
  (low confidence) The new section reports a wave where, in Unit 42's words, "Actors pose as IT help desk staff over external chat and voice calls", with no platform named, while the older takeaway still says the Teams chat restriction "removes the delivery path outright" and the action says delivery depends on an unsolicited message from an outside tenant. Voice calls that do not run through Teams external access would not be covered. Fix: bound the sentence to the chain Expel observed ("removes the delivery path Expel observed") or add that Unit 42's wave also uses voice calls.

### F11 Editorial / less-is-more flags

#2 · 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset · "Debian bookworm and trixie packages; none listed for Ubuntu 20.04 and older or RHEL 7 and older"
  The fix for the Debian 11 gap reached the body ("no fix is listed for Debian 11") but not cves[].fixed, whose "none listed for" list still names only Ubuntu and RHEL. The cited Debian tracker has rows for bookworm, trixie, forky and sid only. Fix: "none listed for Debian 11, Ubuntu 20.04 and older or RHEL 7 and older".
  class: fix

#4 · 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer · "through behaviour that included single sign-on forgery"
  The new section reports a behaviour (https://www.blackboard.com/outage-updates: "including single sign-on forgery") that techniques[] does not carry; it lists only T1190. Fix: add T1606 (Forge Web Credentials) and name techniques in the record fields.

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 3)

Coverage: no missed angle found in shard scope (a web search surfaced no public glibc proof of concept; CISA KEV 2026.12.30 lists none of the shard's new CVEs)
Claims: 39 in scope, 39 with a verdict row (ok 39)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function
  url_or_quote: "wait 5 minutes, delete all attacker files across the account together, remove cron jobs, processes and administrator accounts you did not create"
  summary: 'The action puts process removal after file deletion and drops the one condition the cited cleanup sets before it. https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/ step 5 (before step 6, delete) reads "If you found `baby.php`, ask the host to stop its process in `/tmp` before you delete anything", and the same page says that loader "can also leave a PHP process running from `/tmp`, from a file ending `xhand.Lock`, that restores a deleted file". A site cleaned in the order written can get the files back. Fix: after "wait 5 minutes," add "have the host stop any attacker PHP process running from /tmp (it restores deleted files)," with no file names, and keep cron jobs and administrator accounts after the deletion.'
- code: F11
  category: editorial-advisory
  class: fix
  entry: 2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset
  url_or_quote: "Debian bookworm and trixie packages; none listed for Ubuntu 20.04 and older or RHEL 7 and older"
  summary: 'The fix for the Debian 11 gap reached the body ("no fix is listed for Debian 11") but not cves[].fixed, whose "none listed for" list still names only Ubuntu and RHEL. The cited Debian tracker has rows for bookworm, trixie, forky and sid only. Fix: "none listed for Debian 11, Ubuntu 20.04 and older or RHEL 7 and older".'
- code: F9
  category: surface-contradiction
  entry: 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader
  url_or_quote: "restricting or disabling external and cross-tenant Teams chat removes the delivery path outright"
  summary: '(low confidence) The new section reports a wave where, in Unit 42''s words, "Actors pose as IT help desk staff over external chat and voice calls", with no platform named, while the older takeaway still says the Teams chat restriction "removes the delivery path outright" and the action says delivery depends on an unsolicited message from an outside tenant. Voice calls that do not run through Teams external access would not be covered. Fix: bound the sentence to the chain Expel observed ("removes the delivery path Expel observed") or add that Unit 42''s wave also uses voice calls.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer
  url_or_quote: "through behaviour that included single sign-on forgery"
  summary: 'The new section reports a behaviour (https://www.blackboard.com/outage-updates: "including single sign-on forgery") that techniques[] does not carry; it lists only T1190. Fix: add T1606 (Forge Web Credentials) and name techniques in the record fields.'
```

## Retro

The brief's entry list and deltas (dirty-wrap, YOOtheme, SMB, XWiki, glibc) do not match the scope file (glibc, UI-TARS, OTRS, SynkLoader, Blackboard): the scope files were rewritten about two minutes after the briefs with a different shard split, across all s1-s8.
Covering both cost one extra read of four updated entries; regenerate the spawn briefs whenever claim_ledger re-splits so deltas travel with their scope.

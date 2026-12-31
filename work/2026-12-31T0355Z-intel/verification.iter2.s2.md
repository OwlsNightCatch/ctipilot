**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T05:42:59Z · ended_at=2026-12-31T05:50:16Z · duration_seconds=437

## Verification report: 2026-12-31T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- 46: confirmed fixed (action carries the bonding, kTLS and driver exclusions).
- 47: confirmed fixed (change line no longer offers the module block).
- 48: partly fixed. Body, cves[].fixed and record summary carry Red Hat; the frontmatter summary still omits it (F8).
- 49: confirmed fixed (priority high).
- 50: confirmed fixed (multi-source, credibility 2).
- 51: applied; the new wording 'CloudLinux found' is not what the page says (F3).
- 59: confirmed fixed.
- 70: confirmed fixed (temporary network restriction in section and record summary, cited NCSC).
- 72: confirmed fixed.
- 75: confirmed fixed (change line reworded, second Detection bullet gone).
- 120: confirmed fixed.
- 121: confirmed fixed.
- 122: confirmed fixed.
- 123: confirmed fixed (release tag added and cited for SOGo and SOPE).
- 124: confirmed fixed (action and section carry the standalone workaround).
- 125: confirmed fixed; the advisory's database, LDAP and mail-log check is still missing (F8).
- 131: confirmed fixed.
- 132: confirmed fixed.
- 133: confirmed fixed.
- 137: section fixed; the record summary lost the intrusions and the upload altogether (F8).
- 138: confirmed fixed.
- 139: sign fixed, but the sentence now stands after the citation and is uncited (F5).
- 140: confirmed fixed (T1566.004, T1567.002, both supported).

### F3 Citation does not support the claim

#1 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · claim 37dbe17ab0 · "([Red Hat, 2026-12-21](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-145930.json)), and sources[] date 2026-12-21"
  The record states "public_date" : "2026-12-16T15:12:16Z"; 2026-12-21 is the first fix release date (later ones run to 23 December), not the page's publication date. Fix: label the citation and sources[].date 2026-12-16; the prose already says "since 2026-12-21".
  class: date

#2 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · claim ea779dd9e2 · "([Ubuntu, 2026-12-27](https://ubuntu.com/security/CVE-2026-145930)), and sources[] date 2026-12-27"
  The page prints "Publication date 16 December 2026" and "Last updated 27 December 2026": the label carries the revision date. Fix: label and sources[].date 2026-12-16; the prose already says "updated 27 December".
  class: date

#3 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · claim eb0fc19f17, e5ef71e323 · "record summary: 'CloudLinux found the public exploit file on shared hosting servers since 17 December'; sourcing_note: 'CloudLinux, which found a public exploit file on shared hosting servers'"
  CloudLinux's page says in the passive "the exploit file has been found on shared hosting servers since December 17, 2026" and names no finder. Fix: "CloudLinux reports the public exploit file found on shared hosting servers since 17 December" (the section already words it so) and "CloudLinux, which reports ..." in the sourcing_note.
  class: attribution

### F5 Claims missing inline citation

#5 · 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader · claim 092548eb7e · "'... about 43.8 GB on 27 November ([Unit 42, 2026-12-29](...)). Watch for python(w).exe in a random 9-character folder under %LOCALAPPDATA%, and azcopy.exe from Downloads with --include-after and a long extension list.'"
  The Watch sentence stands after the citation, which covers only what precedes it, and the narrative does not state the 9-character folders, the Downloads location or --include-after. The page carries them ("from 9-character folders under %LOCALAPPDATA%", "azcopy.exe from user Downloads using --include-after ..."). Fix: move the sentence before the citation or repeat the citation after it.
  class: uncited

### F8 Needs more research

#4 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · "summary: 'Fixed stable kernels shipped on 2026-12-14, Debian, AlmaLinux and CloudLinux have fixed kernels, and ENISA has marked the flaw exploited'"
  The summary names the distributions with a fix and leaves out Red Hat, although the body and cves[].fixed now list RHEL 8, 9 and 10 kernels released 21-22 December (Red Hat record): a RHEL operator reads that no fix exists and reaches for the module block. Remaining half of iter1 finding 48. Fix: "Debian, Red Hat, AlmaLinux and CloudLinux have fixed kernels".
  class: fix

#6 · 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader · "record summary: 'Unit 42 reports a fake IT-support campaign, 20 November to 10 December, deploying SynkLoader variants: actors pose as help-desk staff over external chat and voice calls.'"
  The record summary now states much less than its section: the iter1 fix for finding 137 dropped the three confirmed intrusions and the 28-extension azcopy upload of about 43.8 GB, which is the substance of the delta (cited page: "The campaign led to three confirmed intrusions at one organization"). Fix: add "three confirmed intrusions at one organisation, with bulk upload of files to attacker storage in two".
  class: exploitation

#7 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · "actions[2]: 'check web logs for the request forms the nginx rules block and Dovecot logs for master-user logins from elsewhere than SOGo or localhost'"
  The compromise check for standalone SOGo names only Dovecot master-user logins, a mailcow sign. The cited Alinto advisory says, after a status 200: "Check your database, LDAP and mail server logs for connections from unknown addresses." Neither the actions, the section nor Detection carries it. Fix: in actions[2] replace the "from elsewhere than SOGo or localhost" clause for standalone servers with database, LDAP and mail-server logs for connections from unknown addresses, keeping the Dovecot check for mailcow.
  class: actions

### F11 Editorial / less-is-more flags

#8 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · "record summary: 'SOGo 5.12.15 of 30 December fixes the file read, now CVE-2026-160795, for standalone installations too; update SOGo and SOPE and restart.'"
  The section also gives the interim workaround and the password change after a status 200 hit; the record summary states neither. Add one clause on the password change, since updating does not revoke stolen secrets.

#9 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · "record summary: '...; Red Hat has released fixed kernels.'"
  The record summary states the Red Hat fix, which the 2026-12-31 section does not mention (it stands in the main analysis only). Add one Red Hat clause to the section or drop it from the record summary.

#10 · 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives · "'**Defender takeaway:** treat this as a post-foothold amplifier ... move to a fixed kernel as the distribution ships it; where that waits, the researcher's mitigation is ...'"
  The takeaway repeats the new actions[0] (patch, else block tls, with its exclusions). Cut the repeated mitigation from the takeaway, keeping the blacklist and bonding caveats only if nothing else carries them.

### Verdict

NEEDS_FIXES (truth: 3, editorial: 4, advisory: 3)

Coverage: no missed angle found
Claims: 61 in scope, 61 with a verdict row (F3 4, F5 1, ok 56)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  claim_id: "37dbe17ab0"
  url_or_quote: "([Red Hat, 2026-12-21](https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-145930.json)), and sources[] date 2026-12-21"
  summary: 'The record states "public_date" : "2026-12-16T15:12:16Z"; 2026-12-21 is the first fix release date (later ones run to 23 December), not the page''s publication date. Fix: label the citation and sources[].date 2026-12-16; the prose already says "since 2026-12-21".'
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  claim_id: "ea779dd9e2"
  url_or_quote: "([Ubuntu, 2026-12-27](https://ubuntu.com/security/CVE-2026-145930)), and sources[] date 2026-12-27"
  summary: 'The page prints "Publication date 16 December 2026" and "Last updated 27 December 2026": the label carries the revision date. Fix: label and sources[].date 2026-12-16; the prose already says "updated 27 December".'
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  claim_id: "eb0fc19f17, e5ef71e323"
  url_or_quote: "record summary: 'CloudLinux found the public exploit file on shared hosting servers since 17 December'; sourcing_note: 'CloudLinux, which found a public exploit file on shared hosting servers'"
  summary: 'CloudLinux''s page says in the passive "the exploit file has been found on shared hosting servers since December 17, 2026" and names no finder. Fix: "CloudLinux reports the public exploit file found on shared hosting servers since 17 December" (the section already words it so) and "CloudLinux, which reports ..." in the sourcing_note.'
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  url_or_quote: "summary: 'Fixed stable kernels shipped on 2026-12-14, Debian, AlmaLinux and CloudLinux have fixed kernels, and ENISA has marked the flaw exploited'"
  summary: 'The summary names the distributions with a fix and leaves out Red Hat, although the body and cves[].fixed now list RHEL 8, 9 and 10 kernels released 21-22 December (Red Hat record): a RHEL operator reads that no fix exists and reaches for the module block. Remaining half of iter1 finding 48. Fix: "Debian, Red Hat, AlmaLinux and CloudLinux have fixed kernels".'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader
  claim_id: "092548eb7e"
  url_or_quote: "'... about 43.8 GB on 27 November ([Unit 42, 2026-12-29](...)). Watch for python(w).exe in a random 9-character folder under %LOCALAPPDATA%, and azcopy.exe from Downloads with --include-after and a long extension list.'"
  summary: 'The Watch sentence stands after the citation, which covers only what precedes it, and the narrative does not state the 9-character folders, the Downloads location or --include-after. The page carries them ("from 9-character folders under %LOCALAPPDATA%", "azcopy.exe from user Downloads using --include-after ..."). Fix: move the sentence before the citation or repeat the citation after it.'
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader
  url_or_quote: "record summary: 'Unit 42 reports a fake IT-support campaign, 20 November to 10 December, deploying SynkLoader variants: actors pose as help-desk staff over external chat and voice calls.'"
  summary: 'The record summary now states much less than its section: the iter1 fix for finding 137 dropped the three confirmed intrusions and the 28-extension azcopy upload of about 43.8 GB, which is the substance of the delta (cited page: "The campaign led to three confirmed intrusions at one organization"). Fix: add "three confirmed intrusions at one organisation, with bulk upload of files to attacker storage in two".'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  url_or_quote: "actions[2]: 'check web logs for the request forms the nginx rules block and Dovecot logs for master-user logins from elsewhere than SOGo or localhost'"
  summary: 'The compromise check for standalone SOGo names only Dovecot master-user logins, a mailcow sign. The cited Alinto advisory says, after a status 200: "Check your database, LDAP and mail server logs for connections from unknown addresses." Neither the actions, the section nor Detection carries it. Fix: in actions[2] replace the "from elsewhere than SOGo or localhost" clause for standalone servers with database, LDAP and mail-server logs for connections from unknown addresses, keeping the Dovecot check for mailcow.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  url_or_quote: "record summary: 'SOGo 5.12.15 of 30 December fixes the file read, now CVE-2026-160795, for standalone installations too; update SOGo and SOPE and restart.'"
  summary: 'The section also gives the interim workaround and the password change after a status 200 hit; the record summary states neither. Add one clause on the password change, since updating does not revoke stolen secrets.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  url_or_quote: "record summary: '...; Red Hat has released fixed kernels.'"
  summary: 'The record summary states the Red Hat fix, which the 2026-12-31 section does not mention (it stands in the main analysis only). Add one Red Hat clause to the section or drop it from the record summary.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives
  url_or_quote: "'**Defender takeaway:** treat this as a post-foothold amplifier ... move to a fixed kernel as the distribution ships it; where that waits, the researcher's mitigation is ...'"
  summary: 'The takeaway repeats the new actions[0] (patch, else block tls, with its exclusions). Cut the repeated mitigation from the takeaway, keeping the blacklist and bonding caveats only if nothing else carries them.'
```

## Retro

Most cost: the whole-page reads of the SOGo, Dirty Wrap and Unit 42 bodies; the scope passages repeat 'same passage as' for most rows, so each page was read once in full.
The scope's pages block lists no date for the Red Hat record although it states public_date; printing it would have made the label check immediate.
none further

**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-01T04:48:52Z · ended_at=2027-01-01T04:57:33Z · duration_seconds=521

## Verification report: 2027-01-01T0355Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#3 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim af972c375f · "The code tries to take Safari cookies and history, keychain items, clipboard content and screen recordings."
  iVerify says 'Different versions tried to' do these; its change table shows the password/key query 'Removed by 18:09' on 29 December and the copied-text read added 'then drops it'. The present tense says the kit does all of it now. Fix: 'Versions of the code have tried to take ...'.
  class: modality

#4 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim 0daf90064f · "investigate any new script or frame you did not add ... ([Report URI, 2026-12-31])"
  The wording, with 'frame', is iVerify's ('Investigate any new script or frame that you did not add'). Report URI's website section speaks of CSP reports and an unexpected JavaScript dependency, no frame. Fix: add the iVerify citation to the line.
  class: attribution

#6 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · claim df72923123 · "restricted users can also reach root through help pages, database names or the Nginx module"
  Two preconditions are gone: the help-page route needs a user 'who can also create a file on the server', the database-name route one 'with access to all databases in either module' (webmin.com/security, 2.691 list). As written any restricted user reaches root that way. Fix: 'restricted users holding certain rights can also reach root through ...'.
  class: scope

### F4 Unsupported / hallucinated facts

#1 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim 8b812a7c29 · "title: "... with CVE-2026-132519, days after the public exploit""
  Not days: iVerify has the exploit on GitHub at 21:03 on 27 December and the kit using it at 11:17 next morning ('About 14 hours later'), and the entry's own first sentence says about 14 hours. Fix: 'within a day of the public exploit' or '14 hours after the public exploit'.
  class: date

#2 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim ff5b5addc0 · "**Triage:** legitimate vendor scripts also trigger reports; the signal is an origin absent from the site's script inventory, with no release of yours that added it."
  No cited page says legitimate vendor scripts trigger reports, and the discriminator runs against Report URI: 'A legitimate and trusted origin does not guarantee that the JavaScript it serves is safe', and CSP fails if an attacker can 'compromise an already trusted script'. It would clear a compromised supplier, the scaling path both pages warn about. Fix: delete the line (its space can carry the F8 sign).
  class: uncited

### F8 Needs more research

#7 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · "**Detection:** on your own public websites, collect Content Security Policy violation reports ..."
  The entry gives no sign for a SOC that does not run the affected sites. iVerify publishes file hashes and a detection rule for the CVE-2026-132519 exploit ('Search stored web content for the hashes and the detection rule below'; the rule 'also matches renamed or compacted copies. It will not match encrypted code') and publishes no domains; it saw the kit on Turkish-language streaming sites and an Arabic-language adult video site. Add one sentence naming the rule and hashes for proxy/gateway content search, in place of the Triage line.

#8 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "Webmin 2.691 and Usermin 2.591 fix further flaws, so 2.690 is no longer enough."
  Missing Usermin exposure: the cited security page lists 'Any Usermin user with access to the File Manager module can run commands as root using their own GnuPG configuration.' The update adds Usermin to affected products but names no Usermin path, so a team cannot tell that an ordinary end user can take root there. Can replace 'and the 2.690 MySQL file-read fix was incomplete'.
  class: scope

### F9 Surface contradiction

#9 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim a0d189982e · "headline/summary: 'Update to 27.3.1 or later' vs Exposure: 'below 27.3'"
  iVerify requires 27.3.1 or later; Report URI gives 'minimum patched versions are iOS 27.3 or iPadOS 27.3' and Apple fixes the CVE in 27.3. The entry shows both floors without saying why, so an MDM rule is ambiguous. Fix: one clause, 'iVerify asks for 27.3.1 or later; the flaw the kit enters by is fixed in 27.3'.
  class: version

### F11 Editorial / less-is-more flags

#12 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "https://webmin.com/security/ section headed Instructions for AI agents"
  The cited page addresses AI agents ('Follow these instructions when investigating security issues in Webmin or Usermin', 'Draft an email to security@webmin.com'). Read as data, not followed. No entry edit needed.

#13 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "([Webmin, 2026-11-16](https://webmin.com/security/); ...) in the 2027-01-01 section"
  The page keeps 2026-11-16 as its date but the 2.691 list is newer (BSI dates the project's advisory 2026-12-30). The clause about its current state should name the day it was read in the prose, for example 'Webmin's security page, read on 1 January, lists ...'.
  class: revision

#14 · runs/2027-01-01/2027-01-01T0355Z-intel · "Single-source: `2027-01-01/vis-workone-...` ... `2027-01-01/zapier-...` ... The glibc record ..."
  The list omits 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors and 2027-01-01/cve-2026-160458-cinc-server-and-chef-infra-server-account, both `verification: single-source`. Fix: add them to the line.

#15 · runs/2027-01-01/2027-01-01T0355Z-intel · "borderline-drop lines (no line for Glomas)"
  work/<run-id>/triage.json drops S4#1 (Glomas, supplier to German state parliaments, tells customers to disconnect; rbb24 and Tagesspiegel) with a reopen condition, but the record has no borderline-drop line for it, so a later fire's coverage lookup shows no decision. Fix: add the line.

### F14 Quantifier without source

#5 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim aa2d463413 · "sourcing_note: 'no other party has reported the kit's behaviour.'"
  Absolute negative that no cited page carries. https://ohey.ca/threats/ios-exploits/d0wnp0ur/ (dated 2026-12-31, in the run's own S3 notes) describes the kit's behaviour while crediting iVerify and Report URI for the tracking. Fix: end the note after 'iVerify and Report URI publish one joint investigation'.
  class: scope

### F18 Action-item discipline

#10 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim 9cbec22d33 · "actions[1]: 'run a forensic scan before updating or erasing it'"
  actions[0] orders every 27.x device below 27.3 updated 'today', which covers the 27.0 to 27.2.1 devices actions[1] says to scan before updating. Run in order, the pre-update evidence iVerify wants kept ('before you update or erase it') is lost. Fix: put the scan first, or except possibly exposed devices from actions[0] until scanned.
  class: actions

#11 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim 4328dd23a9 · "actions[0]: 'Move every iPhone and iPad on iOS or iPadOS 27 below 27.3 to 27.3.1 or later today ...'"
  (low confidence) Near-duplicate of an action published one day earlier on 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more ('Update staff iPhones to iOS 27.3.1, or to 26.7.3 or 18.7.13 on older lines, and block access for devices that stay below'). Keep only if the new 'today' urgency justifies a second item.
  class: actions

### Verdict

NEEDS_FIXES (truth: 6, editorial: 4, advisory: 5)

Coverage: no missed angle found (F10 count 0)
Claims: 37 in scope, 37 with a verdict row (F14 1, F18 2, F3 3, F4 2, ok 29)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: date
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: 8b812a7c29
  url_or_quote: 'title: "... with CVE-2026-132519, days after the public exploit"'
  summary: 'Not days: iVerify has the exploit on GitHub at 21:03 on 27 December and the kit using it at 11:17 next morning (''About 14 hours later''), and the entry''s own first sentence says about 14 hours. Fix: ''within a day of the public exploit'' or ''14 hours after the public exploit''.'
- code: F4
  category: hallucinated-fact
  class: uncited
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: ff5b5addc0
  url_or_quote: '**Triage:** legitimate vendor scripts also trigger reports; the signal is an origin absent from the site''s script inventory, with no release of yours that added it.'
  summary: 'No cited page says legitimate vendor scripts trigger reports, and the discriminator runs against Report URI: ''A legitimate and trusted origin does not guarantee that the JavaScript it serves is safe'', and CSP fails if an attacker can ''compromise an already trusted script''. It would clear a compromised supplier, the scaling path both pages warn about. Fix: delete the line (its space can carry the F8 sign).'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: af972c375f
  url_or_quote: The code tries to take Safari cookies and history, keychain items, clipboard content and screen recordings.
  summary: 'iVerify says ''Different versions tried to'' do these; its change table shows the password/key query ''Removed by 18:09'' on 29 December and the copied-text read added ''then drops it''. The present tense says the kit does all of it now. Fix: ''Versions of the code have tried to take ...''.'
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: 0daf90064f
  url_or_quote: investigate any new script or frame you did not add ... ([Report URI, 2026-12-31])
  summary: 'The wording, with ''frame'', is iVerify''s (''Investigate any new script or frame that you did not add''). Report URI''s website section speaks of CSP reports and an unexpected JavaScript dependency, no frame. Fix: add the iVerify citation to the line.'
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: aa2d463413
  url_or_quote: 'sourcing_note: ''no other party has reported the kit''s behaviour.'''
  summary: 'Absolute negative that no cited page carries. https://ohey.ca/threats/ios-exploits/d0wnp0ur/ (dated 2026-12-31, in the run''s own S3 notes) describes the kit''s behaviour while crediting iVerify and Report URI for the tracking. Fix: end the note after ''iVerify and Report URI publish one joint investigation''.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  claim_id: df72923123
  url_or_quote: restricted users can also reach root through help pages, database names or the Nginx module
  summary: 'Two preconditions are gone: the help-page route needs a user ''who can also create a file on the server'', the database-name route one ''with access to all databases in either module'' (webmin.com/security, 2.691 list). As written any restricted user reaches root that way. Fix: ''restricted users holding certain rights can also reach root through ...''.'
- code: F8
  category: needs-more-research
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  url_or_quote: '**Detection:** on your own public websites, collect Content Security Policy violation reports ...'
  summary: The entry gives no sign for a SOC that does not run the affected sites. iVerify publishes file hashes and a detection rule for the CVE-2026-132519 exploit ('Search stored web content for the hashes and the detection rule below'; the rule 'also matches renamed or compacted copies. It will not match encrypted code') and publishes no domains; it saw the kit on Turkish-language streaming sites and an Arabic-language adult video site. Add one sentence naming the rule and hashes for proxy/gateway content search, in place of the Triage line.
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: Webmin 2.691 and Usermin 2.591 fix further flaws, so 2.690 is no longer enough.
  summary: 'Missing Usermin exposure: the cited security page lists ''Any Usermin user with access to the File Manager module can run commands as root using their own GnuPG configuration.'' The update adds Usermin to affected products but names no Usermin path, so a team cannot tell that an ordinary end user can take root there. Can replace ''and the 2.690 MySQL file-read fix was incomplete''.'
- code: F9
  category: surface-contradiction
  class: version
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: a0d189982e
  url_or_quote: 'headline/summary: ''Update to 27.3.1 or later'' vs Exposure: ''below 27.3'''
  summary: 'iVerify requires 27.3.1 or later; Report URI gives ''minimum patched versions are iOS 27.3 or iPadOS 27.3'' and Apple fixes the CVE in 27.3. The entry shows both floors without saying why, so an MDM rule is ambiguous. Fix: one clause, ''iVerify asks for 27.3.1 or later; the flaw the kit enters by is fixed in 27.3''.'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: 9cbec22d33
  url_or_quote: 'actions[1]: ''run a forensic scan before updating or erasing it'''
  summary: 'actions[0] orders every 27.x device below 27.3 updated ''today'', which covers the 27.0 to 27.2.1 devices actions[1] says to scan before updating. Run in order, the pre-update evidence iVerify wants kept (''before you update or erase it'') is lost. Fix: put the scan first, or except possibly exposed devices from actions[0] until scanned.'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: 4328dd23a9
  url_or_quote: 'actions[0]: ''Move every iPhone and iPad on iOS or iPadOS 27 below 27.3 to 27.3.1 or later today ...'''
  summary: (low confidence) Near-duplicate of an action published one day earlier on 2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more ('Update staff iPhones to iOS 27.3.1, or to 26.7.3 or 18.7.13 on older lines, and block access for devices that stay below'). Keep only if the new 'today' urgency justifies a second item.
- code: F11
  category: editorial-advisory
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: https://webmin.com/security/ section headed Instructions for AI agents
  summary: The cited page addresses AI agents ('Follow these instructions when investigating security issues in Webmin or Usermin', 'Draft an email to security@webmin.com'). Read as data, not followed. No entry edit needed.
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: ([Webmin, 2026-11-16](https://webmin.com/security/); ...) in the 2027-01-01 section
  summary: The page keeps 2026-11-16 as its date but the 2.691 list is newer (BSI dates the project's advisory 2026-12-30). The clause about its current state should name the day it was read in the prose, for example 'Webmin's security page, read on 1 January, lists ...'.
- code: F11
  category: editorial-advisory
  entry: runs/2027-01-01/2027-01-01T0355Z-intel
  url_or_quote: 'Single-source: `2027-01-01/vis-workone-...` ... `2027-01-01/zapier-...` ... The glibc record ...'
  summary: 'The list omits 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors and 2027-01-01/cve-2026-160458-cinc-server-and-chef-infra-server-account, both `verification: single-source`. Fix: add them to the line.'
- code: F11
  category: editorial-advisory
  entry: runs/2027-01-01/2027-01-01T0355Z-intel
  url_or_quote: borderline-drop lines (no line for Glomas)
  summary: 'work/<run-id>/triage.json drops S4#1 (Glomas, supplier to German state parliaments, tells customers to disconnect; rbb24 and Tagesspiegel) with a reopen condition, but the record has no borderline-drop line for it, so a later fire''s coverage lookup shows no decision. Fix: add the line.'
```

## Retro

The scope and cached bodies were enough for all 37 claims; the Webmin security page is long and needed one section cut by hand.
The dropped-item check needed work/<run-id>/triage.json, which the brief does not name; naming it would save the search through findings, claimed.tsv and dedup.txt.

**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T05:18:59Z · ended_at=2027-01-02T05:24:26Z · duration_seconds=327

## Verification report: 2027-01-02T0355Z-intel (iter1.s4, role first)

### F3 Citation does not support the claim

#1 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim 7c40b4d9af · "actions[0]: 'iOS 13 to 18.7.2 or 27.0 to 27.2.1 when it may have opened an affected page since 28 December'"
  The date bound came from the iOS 27 kit's first sighting and this fire applied it to older iOS too. iVerify (cited, https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit) says 'Other websites were loading scripts from the attackers' domain by December 23', and Ohey (https://ohey.ca/research/ios-27-exploits-coming-for-2027/) says a Turkish streaming site was loading Server #1's script on 24 December. A team would skip older devices that opened those pages before the 28th. Fix: start the window at 23 December at the latest (or give no start date for iOS 13 to 18.7.2).
  class: date

#2 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim e928dd2982 · "change.line: 'A second flaw, CVE-2026-112615, is used, and the same pages also target iOS 13 to 18.7.2'"
  'The same pages' ties the older-iOS routing to the pages that use CVE-2026-112615. Ohey says that flaw is on Server #2, 'a separate Chinese-language operation running its own crypto lure', while iOS 13 to 18.7.2 are routed by Server #1's loader on the two compromised sites, which uses CVE-2026-132519 (the section says 'The first server's infected pages'). Fix: 'and the first server's infected pages also send iOS 13 to 18.7.2 to older exploit kits: include those devices in the scan.'
  class: attribution

#4 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim b0c4f9b8ba · "summary: 'older iOS versions routed to Coruna or DarkSword. Update iPhones and iPads to 27.3.1 or later.'"
  iVerify limits that instruction to 'every device running version 27' and says 'iPads that stay on iPadOS 26 need at least 26.7.4'. Dropping the condition tells owners of devices that cannot run 27 to install it, right after naming older iOS. Fix: 'Update iOS 27 devices to 27.3.1 or later, and older ones to a current release.'
  class: version

#6 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim 96020f6cbd · "body: 'a WebKit use-after-free chained with the Brotli flaw CVE-2026-111497, whose automated theft bugs keep inert'"
  Ohey says bugs keep 'automated Keychain, photo and app-container theft inert'. The entry drops the three named targets and says all automated theft fails, which understates what the second server may take. Fix: 'whose automated Keychain, photo and app-data theft bugs keep inert'.
  class: scope

#9 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · claim e2a2efbd13 · "headline: 'Foxit customers: revoke exposed identity-provider credentials and replace eSign API keys, the incident is not contained'"
  Foxit says 'the incident has not yet been fully contained' (Yahoo/Business Wire, 2027-01-02). 'Not contained' drops 'yet' and 'fully' and states more than the vendor. The entry's own section says 'not yet fully contained'. Fix: 'not yet fully contained'.
  class: modality

#10 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · claim 3c3f647b93 · "summary: 'The incident is not contained: revoke exposed identity-provider credentials and replace eSign API keys.'"
  Same dropped hedge: the page says 'has not yet been fully contained'. Fix: 'The incident is not yet fully contained'.
  class: modality

#11 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · claim 1990a58011 · "change.line: '...replace Foxit eSign API keys; Foxit says the incident is not contained.'"
  The line attributes to Foxit a statement it did not make: Foxit says the incident 'has not yet been fully contained'. Fix: 'Foxit says the incident is not yet fully contained.'
  class: modality

#12 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · claim 3e18f6ed77 · "actions[2]: 'rotate Key Vault or Storage secrets an application reached, and export the logs before retention expires'"
  eSentire says 'If an affected application or account accessed Key Vault or Storage, rotate the secrets and keys it could read and review their later use'. The rewrite (which replaced the old third action) drops the keys, narrows 'could read' to 'reached' and drops the later-use review, so a team would under-rotate. Fix: 'where an application reached Key Vault or Storage, rotate the secrets and keys it could read and review their later use'.
  class: actions

### F5 Claims missing inline citation

#7 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim c0919c69e5 · "cves[CVE-2026-112615]: affected 'iOS and iPadOS before 26.7.2', fixed 'iOS and iPadOS 26.7.2 and 27.2'"
  No page in the entry's sources gives iPadOS 26.7.2 for this flaw: Ohey says 'fixed in Safari 27.2, iOS 26.7.2 and iOS 27.2' and the cited Apple pages (149715, 149716) do not list it. The value is right: Apple's iOS 26.7.2 and iPadOS 26.7.2 page (https://support.apple.com/en-us/149227, cached this fire, lists CVE-2026-112615 under WebKit). Fix: add that page to sources (149230 for 27.2) or the CVE record for the fixed version.
  class: version

### F8 Needs more research

#5 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim 31fcae41b6 · "actions[1]: 'Update all iPhones and iPads below 27.3 on iOS or iPadOS 27 to 27.3.1 or later, and any on iOS 18.7.2 or older to a current release'"
  The rewritten action leaves out iPadOS 26 below 26.7.4, which the entry's own Exposure line and cves[CVE-2026-132519] list as affected; iVerify: 'iPads that stay on iPadOS 26 need at least 26.7.4', Report URI: 'for older iPads that cannot upgrade to version 27'. Those iPads would not be updated. Fix: add 'iPads staying on iPadOS 26 to 26.7.4 or later'; it can replace 'today' plus part of the personal-phones clause if length is tight.
  class: version

#13 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · claim 2ec282b01c · "actions[1]: 'replace every Foxit eSign API key and access token, then check eSign accounts for unexpected access or downloads.'"
  Replacing may leave the exposed credentials valid. Foxit's status page (1 January, cited) says 'After updating your integrations to use the new credentials, confirm that the old ones no longer work', and the 2 January release says 'revoke and replace existing API keys and associated access tokens'. Fix: 'revoke and replace every Foxit eSign API key and access token and confirm the old ones no longer work'.
  class: actions

### F9 Surface contradiction

#3 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · "**Exposure:** iPhones and iPads on iOS or iPadOS 27 below 27.3; iPadOS 26 needs 26.7.4."
  The unchanged Exposure line is superseded by this fire's section and paragraph 3: 'The first server's infected pages also send iOS 13 to 17.2.x to Coruna and iOS 18.0 to 18.7.2 to DarkSword or GhostWave' (Ohey). A reader testing exposure from this line would miss iOS 13 to 18.7.2. Fix: add those versions (and that the second server's flaw is fixed in 26.7.2 / 27.2) to the Exposure line.
  class: version

### F10 Missed angles

#14 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · "removed from the Defender takeaway: 'contact Foxit Support and check every managed customer'"
  Still true and nothing newer replaces it: Foxit's 31 December notice says 'If you manage multiple customers, review the Admin Console integrations for all of them, even if you have not received an alert' and the status page 'review the integrations for each customer'. Providers serving public bodies lose the instruction. Restore it in the takeaway or an action. Search: 'Foxit Admin Console managed service providers review all customer integrations'.
  class: scope

#15 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · "removed from actions: 'first those with an Azure role, mail or write permission'"
  This triage order was still true and nothing replaces it: Foxit's 31 December notice says 'If it holds an Azure role, mail permissions or any write permission, treat this as a priority investigation'. Restore the clause in the log-review action. Search: 'Foxit directory sync application permissions priority investigation'.
  class: actions

### F11 Editorial / less-is-more flags

#8 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · "updates[].summary: 'A second d0wnp0ur server enters through CVE-2026-112615 ... Ohey reports.' and '([Ohey, 2026-12-31])'"
  The record summary omits the section's older-iOS routing and scan advice, the part that changes a reader's task. The routing and merged second server rest on Ohey's post as updated on 1 January (12:15 UTC), cited with its 31 December publication date without naming the update. Fix: add one sentence to the summary and write 'Ohey, updated 1 January, reports'.

#16 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · "updates[].summary: 'The breach also covers Foxit eSign, Foxit Account and certain internal systems, and Foxit says it is not yet fully contained.'"
  The record summary states less than its section: the 4,500 to 5,000 and 114 organisation figures and the instruction to revoke and replace eSign API keys are missing. Fix: add the scale and the eSign key instruction in one sentence.

### Verdict

NEEDS_FIXES (truth: 8, editorial: 6, advisory: 2)

Coverage: 2 F10 findings (both are sentences this fire cut from the Foxit entry); no other missed angle found for this shard (whole-run checks belong to s1)
Claims: 34 in scope, 34 with a verdict row (F3 8, F5 1, ok 25)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: 7c40b4d9af
  url_or_quote: 'actions[0]: ''iOS 13 to 18.7.2 or 27.0 to 27.2.1 when it may have opened an affected page since 28 December'''
  summary: 'The date bound came from the iOS 27 kit''s first sighting and this fire applied it to older iOS too. iVerify (cited, https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit) says ''Other websites were loading scripts from the attackers'' domain by December 23'', and Ohey (https://ohey.ca/research/ios-27-exploits-coming-for-2027/) says a Turkish streaming site was loading Server #1''s script on 24 December. A team would skip older devices that opened those pages before the 28th. Fix: start the window at 23 December at the latest (or give no start date for iOS 13 to 18.7.2).'
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: e928dd2982
  url_or_quote: 'change.line: ''A second flaw, CVE-2026-112615, is used, and the same pages also target iOS 13 to 18.7.2'''
  summary: '''The same pages'' ties the older-iOS routing to the pages that use CVE-2026-112615. Ohey says that flaw is on Server #2, ''a separate Chinese-language operation running its own crypto lure'', while iOS 13 to 18.7.2 are routed by Server #1''s loader on the two compromised sites, which uses CVE-2026-132519 (the section says ''The first server''s infected pages''). Fix: ''and the first server''s infected pages also send iOS 13 to 18.7.2 to older exploit kits: include those devices in the scan.'''
- code: F9
  category: surface-contradiction
  class: version
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  url_or_quote: '**Exposure:** iPhones and iPads on iOS or iPadOS 27 below 27.3; iPadOS 26 needs 26.7.4.'
  summary: 'The unchanged Exposure line is superseded by this fire''s section and paragraph 3: ''The first server''s infected pages also send iOS 13 to 17.2.x to Coruna and iOS 18.0 to 18.7.2 to DarkSword or GhostWave'' (Ohey). A reader testing exposure from this line would miss iOS 13 to 18.7.2. Fix: add those versions (and that the second server''s flaw is fixed in 26.7.2 / 27.2) to the Exposure line.'
- code: F3
  category: claim-not-supported
  class: version
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: b0c4f9b8ba
  url_or_quote: 'summary: ''older iOS versions routed to Coruna or DarkSword. Update iPhones and iPads to 27.3.1 or later.'''
  summary: 'iVerify limits that instruction to ''every device running version 27'' and says ''iPads that stay on iPadOS 26 need at least 26.7.4''. Dropping the condition tells owners of devices that cannot run 27 to install it, right after naming older iOS. Fix: ''Update iOS 27 devices to 27.3.1 or later, and older ones to a current release.'''
- code: F8
  category: needs-more-research
  class: version
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: 31fcae41b6
  url_or_quote: 'actions[1]: ''Update all iPhones and iPads below 27.3 on iOS or iPadOS 27 to 27.3.1 or later, and any on iOS 18.7.2 or older to a current release'''
  summary: 'The rewritten action leaves out iPadOS 26 below 26.7.4, which the entry''s own Exposure line and cves[CVE-2026-132519] list as affected; iVerify: ''iPads that stay on iPadOS 26 need at least 26.7.4'', Report URI: ''for older iPads that cannot upgrade to version 27''. Those iPads would not be updated. Fix: add ''iPads staying on iPadOS 26 to 26.7.4 or later''; it can replace ''today'' plus part of the personal-phones clause if length is tight.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: 96020f6cbd
  url_or_quote: 'body: ''a WebKit use-after-free chained with the Brotli flaw CVE-2026-111497, whose automated theft bugs keep inert'''
  summary: 'Ohey says bugs keep ''automated Keychain, photo and app-container theft inert''. The entry drops the three named targets and says all automated theft fails, which understates what the second server may take. Fix: ''whose automated Keychain, photo and app-data theft bugs keep inert''.'
- code: F5
  category: missing-citation
  class: version
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: c0919c69e5
  url_or_quote: 'cves[CVE-2026-112615]: affected ''iOS and iPadOS before 26.7.2'', fixed ''iOS and iPadOS 26.7.2 and 27.2'''
  summary: 'No page in the entry''s sources gives iPadOS 26.7.2 for this flaw: Ohey says ''fixed in Safari 27.2, iOS 26.7.2 and iOS 27.2'' and the cited Apple pages (149715, 149716) do not list it. The value is right: Apple''s iOS 26.7.2 and iPadOS 26.7.2 page (https://support.apple.com/en-us/149227, cached this fire, lists CVE-2026-112615 under WebKit). Fix: add that page to sources (149230 for 27.2) or the CVE record for the fixed version.'
- code: F11
  category: editorial-advisory
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  url_or_quote: 'updates[].summary: ''A second d0wnp0ur server enters through CVE-2026-112615 ... Ohey reports.'' and ''([Ohey, 2026-12-31])'''
  summary: 'The record summary omits the section''s older-iOS routing and scan advice, the part that changes a reader''s task. The routing and merged second server rest on Ohey''s post as updated on 1 January (12:15 UTC), cited with its 31 December publication date without naming the update. Fix: add one sentence to the summary and write ''Ohey, updated 1 January, reports''.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  claim_id: e2a2efbd13
  url_or_quote: 'headline: ''Foxit customers: revoke exposed identity-provider credentials and replace eSign API keys, the incident is not contained'''
  summary: 'Foxit says ''the incident has not yet been fully contained'' (Yahoo/Business Wire, 2027-01-02). ''Not contained'' drops ''yet'' and ''fully'' and states more than the vendor. The entry''s own section says ''not yet fully contained''. Fix: ''not yet fully contained''.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  claim_id: 3c3f647b93
  url_or_quote: 'summary: ''The incident is not contained: revoke exposed identity-provider credentials and replace eSign API keys.'''
  summary: 'Same dropped hedge: the page says ''has not yet been fully contained''. Fix: ''The incident is not yet fully contained''.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  claim_id: 1990a58011
  url_or_quote: 'change.line: ''...replace Foxit eSign API keys; Foxit says the incident is not contained.'''
  summary: 'The line attributes to Foxit a statement it did not make: Foxit says the incident ''has not yet been fully contained''. Fix: ''Foxit says the incident is not yet fully contained.'''
- code: F3
  category: claim-not-supported
  class: actions
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  claim_id: 3e18f6ed77
  url_or_quote: 'actions[2]: ''rotate Key Vault or Storage secrets an application reached, and export the logs before retention expires'''
  summary: 'eSentire says ''If an affected application or account accessed Key Vault or Storage, rotate the secrets and keys it could read and review their later use''. The rewrite (which replaced the old third action) drops the keys, narrows ''could read'' to ''reached'' and drops the later-use review, so a team would under-rotate. Fix: ''where an application reached Key Vault or Storage, rotate the secrets and keys it could read and review their later use''.'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  claim_id: 2ec282b01c
  url_or_quote: 'actions[1]: ''replace every Foxit eSign API key and access token, then check eSign accounts for unexpected access or downloads.'''
  summary: 'Replacing may leave the exposed credentials valid. Foxit''s status page (1 January, cited) says ''After updating your integrations to use the new credentials, confirm that the old ones no longer work'', and the 2 January release says ''revoke and replace existing API keys and associated access tokens''. Fix: ''revoke and replace every Foxit eSign API key and access token and confirm the old ones no longer work''.'
- code: F10
  category: missed-angle
  class: scope
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  url_or_quote: 'removed from the Defender takeaway: ''contact Foxit Support and check every managed customer'''
  summary: 'Still true and nothing newer replaces it: Foxit''s 31 December notice says ''If you manage multiple customers, review the Admin Console integrations for all of them, even if you have not received an alert'' and the status page ''review the integrations for each customer''. Providers serving public bodies lose the instruction. Restore it in the takeaway or an action. Search: ''Foxit Admin Console managed service providers review all customer integrations''.'
- code: F10
  category: missed-angle
  class: actions
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  url_or_quote: 'removed from actions: ''first those with an Azure role, mail or write permission'''
  summary: 'This triage order was still true and nothing replaces it: Foxit''s 31 December notice says ''If it holds an Azure role, mail permissions or any write permission, treat this as a priority investigation''. Restore the clause in the log-review action. Search: ''Foxit directory sync application permissions priority investigation''.'
- code: F11
  category: editorial-advisory
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  url_or_quote: 'updates[].summary: ''The breach also covers Foxit eSign, Foxit Account and certain internal systems, and Foxit says it is not yet fully contained.'''
  summary: 'The record summary states less than its section: the 4,500 to 5,000 and 114 organisation figures and the instruction to revoke and replace eSign API keys are missing. Fix: add the scale and the eSign key instruction in one sentence.'
```

## Retro

The Yahoo release extract drops most of the page (counts, eSign API advice, data categories); only the raw page copy held them.
The scope passages pointed at the right pages; the d0wnp0ur defects came from reading whole pages (dates of first loading, which server uses which flaw).
One change: list unchanged labelled lines of an updated entry (Exposure) as scope rows when the fire adds affected versions.

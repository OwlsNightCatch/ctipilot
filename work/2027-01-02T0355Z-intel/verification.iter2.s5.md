**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T05:35:19Z · ended_at=2027-01-02T05:40:19Z · duration_seconds=300

## Verification report: 2027-01-02T0355Z-intel (iter2.s5, role post-fix)

### Deltas

- #28 confirmed fixed: actions[0] scans since 23 December, as iVerify states.
- #29 confirmed fixed: change line names the first server's infected pages.
- #30 fix applied as recorded (Exposure now has iPadOS 26 below 26.7.4 and iOS 13 to 18.7.2); iPhones on iOS 26 remain absent, see the F8 finding.
- #31 confirmed fixed: summary limits 27.3.1 to iOS 27.
- #32 confirmed fixed for iPadOS 26; iPhones on iOS 26 are still in no group of actions[1], see the F8 finding.
- #33 confirmed fixed: Keychain, photo and app-container theft named as Ohey words it.
- #34 confirmed fixed: Apple 149227 and 149230 list CVE-2026-112615 and are cited in the section.
- #35 confirmed fixed: record summary carries the older-iOS routing and the section names the 1 January update.
- #36 confirmed fixed: headline says 'not yet fully contained'.
- #37 confirmed fixed: summary says 'not yet fully contained'.
- #38 confirmed fixed: change line says 'not yet fully contained'.
- #39 confirmed fixed: keys, 'could read' and later-use review restored, matching eSentire.
- #40 confirmed fixed: revoke and replace, confirm old ones no longer work; the 2 January 'contact Foxit before reconnecting' for eSign is still absent, see the F8 finding.
- #41 confirmed fixed: managed-provider instruction is in actions[0].
- #42 confirmed fixed: priority order for Azure role, mail or write permission is in actions[2].
- #43 confirmed fixed: record summary carries the scale and the eSign key instruction.

### F8 Needs more research

#1 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · "actions[1]: "Update iOS or iPadOS 27 devices below 27.3 to 27.3.1 or later, iPads staying on iPadOS 26 to 26.7.4 or later and devices on iOS 18.7.2 or older to a current release""
  iPhones on iOS 26 are in none of the three groups, and the Exposure line ('version 27 below 27.3, iPadOS 26 below 26.7.4 and iOS 13 to 18.7.2') leaves them out too. They are affected: the entry's own cves[CVE-2026-132519] says 'iOS and iPadOS before 27.3', the CVE record lists iOS and iPadOS '0 < 27.3' with the 26.7.4 fix for iPadOS only, Report URI gives '26.7.4 for older iPads' as the only 26 fix, and Apple's iOS 27.3 page (150141) is for iPhone 11 and later. An admin working the list leaves an iOS 26 iPhone unpatched. Fix, no longer than now: 'Update every iPhone and iPad below 27.3 to 27.3.1 or later, iPads that stay on iPadOS 26 to 26.7.4 or later and devices that cannot run 27 to their latest release'; in Exposure write 'iPhones below 27.3 (iOS 26 included)'.
  class: version

#2 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · "headline: "Foxit: revoke exposed identity-provider credentials and replace eSign API keys, incident not yet fully contained" / summary: "revoke exposed identity-provider credentials and replace eSign API keys.""
  Both narrow the main task. Foxit says 'Even if you have not seen any suspicious activity, delete all client secrets used for Foxit directory sync, including older and replacement secrets'; 'revoke exposed' applies only to other integrations ('If a credential may have been exposed, revoke it'). A reader of headline and summary would delete only secrets known to be exposed (the headline before this run said 'delete every Foxit app's client secrets in Entra ID', and the body no longer states the deletion as a task). Fix: 'Foxit: delete its Entra ID sync secrets and replace eSign API keys, incident not yet fully contained', and in the summary 'delete every directory-sync client secret, even without suspicious activity'.
  class: scope

#4 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · "actions[1]: "revoke and replace every Foxit eSign API key and access token, confirm the old ones no longer work and check eSign accounts for unexpected access or downloads.""
  The 2 January condition on eSign is dropped: 'Organizations using the Foxit eSign API should revoke and replace existing API keys and associated access tokens ... Contact Foxit before reconnecting affected integrations and follow Foxit's instructions on the secure generation of replacement credentials.' The action asks to contact Foxit only for Google, Okta and other identity-provider integrations, so a team would reconnect eSign with self-made keys while the incident is not contained. Fix: 'revoke and replace every Foxit eSign API key and access token and contact Foxit before reconnecting that integration, confirm the old ones no longer work ...'.
  class: actions

### F10 Missed angles

#3 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · "removed from the main analysis: "It also saw unauthorised sign-ins to Entra ID applications." (and from the summary: "unauthorised Entra ID application sign-ins were seen")"
  Still true and nothing newer replaces it: Foxit's 31 December notice and the status page say 'Foxit also observed unauthorized sign-ins to Microsoft Entra ID applications', and the 2 January update says nothing against it. The entry now carries only eSentire's token observation, so Foxit's own confirmation that the stolen Entra secrets were used is gone, which is why a team treats them as used. Fix: restore the sentence in the first paragraph with its Morningstar citation (restoring published text is not a cut candidate). Search: 'Foxit observed unauthorized sign-ins Microsoft Entra ID applications'.
  class: exploitation

### F11 Editorial / less-is-more flags

#5 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · "change.line: "A second flaw, CVE-2026-112615, is used; ...""
  The entry already names two flaws the kit uses (CVE-2026-132519 and CVE-2026-113897), and this update adds two more, so 'a second flaw' miscounts: it is a second server's entry flaw. Fix: 'A second server enters through another Safari flaw, CVE-2026-112615; ...'.

#6 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · "updates[].summary: "Identity credentials of an estimated 4,500 to 5,000 organisations may be exposed""
  Foxit and the section say identity-provider credentials; 'identity credentials' reads as user identities. Fix: 'Identity-provider credentials'.

### Verdict

NEEDS_FIXES (truth: 0, editorial: 4, advisory: 2)

Coverage: one F10: a still-true Foxit statement on unauthorised Entra ID sign-ins was cut from the Foxit entry; no other missed angle on these two entries (run-wide coverage belongs to shard s1)
Claims: 33 in scope, 33 with a verdict row (ok 33)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: version
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  url_or_quote: 'actions[1]: "Update iOS or iPadOS 27 devices below 27.3 to 27.3.1 or later, iPads staying on iPadOS 26 to 26.7.4 or later and devices on iOS 18.7.2 or older to a current release"'
  summary: "iPhones on iOS 26 are in none of the three groups, and the Exposure line ('version 27 below 27.3, iPadOS 26 below 26.7.4 and iOS 13 to 18.7.2') leaves them out too. They are affected: the entry's own cves[CVE-2026-132519] says 'iOS and iPadOS before 27.3', the CVE record lists iOS and iPadOS '0 < 27.3' with the 26.7.4 fix for iPadOS only, Report URI gives '26.7.4 for older iPads' as the only 26 fix, and Apple's iOS 27.3 page (150141) is for iPhone 11 and later. An admin working the list leaves an iOS 26 iPhone unpatched. Fix, no longer than now: 'Update every iPhone and iPad below 27.3 to 27.3.1 or later, iPads that stay on iPadOS 26 to 26.7.4 or later and devices that cannot run 27 to their latest release'; in Exposure write 'iPhones below 27.3 (iOS 26 included)'."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  url_or_quote: 'headline: "Foxit: revoke exposed identity-provider credentials and replace eSign API keys, incident not yet fully contained" / summary: "revoke exposed identity-provider credentials and replace eSign API keys."'
  summary: "Both narrow the main task. Foxit says 'Even if you have not seen any suspicious activity, delete all client secrets used for Foxit directory sync, including older and replacement secrets'; 'revoke exposed' applies only to other integrations ('If a credential may have been exposed, revoke it'). A reader of headline and summary would delete only secrets known to be exposed (the headline before this run said 'delete every Foxit app's client secrets in Entra ID', and the body no longer states the deletion as a task). Fix: 'Foxit: delete its Entra ID sync secrets and replace eSign API keys, incident not yet fully contained', and in the summary 'delete every directory-sync client secret, even without suspicious activity'."
- code: F10
  category: missed-angle
  class: exploitation
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  url_or_quote: 'removed from the main analysis: "It also saw unauthorised sign-ins to Entra ID applications." (and from the summary: "unauthorised Entra ID application sign-ins were seen")'
  summary: "Still true and nothing newer replaces it: Foxit's 31 December notice and the status page say 'Foxit also observed unauthorized sign-ins to Microsoft Entra ID applications', and the 2 January update says nothing against it. The entry now carries only eSentire's token observation, so Foxit's own confirmation that the stolen Entra secrets were used is gone, which is why a team treats them as used. Fix: restore the sentence in the first paragraph with its Morningstar citation (restoring published text is not a cut candidate). Search: 'Foxit observed unauthorized sign-ins Microsoft Entra ID applications'."
- code: F8
  category: needs-more-research
  class: actions
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  url_or_quote: 'actions[1]: "revoke and replace every Foxit eSign API key and access token, confirm the old ones no longer work and check eSign accounts for unexpected access or downloads."'
  summary: "The 2 January condition on eSign is dropped: 'Organizations using the Foxit eSign API should revoke and replace existing API keys and associated access tokens ... Contact Foxit before reconnecting affected integrations and follow Foxit's instructions on the secure generation of replacement credentials.' The action asks to contact Foxit only for Google, Okta and other identity-provider integrations, so a team would reconnect eSign with self-made keys while the incident is not contained. Fix: 'revoke and replace every Foxit eSign API key and access token and contact Foxit before reconnecting that integration, confirm the old ones no longer work ...'."
- code: F11
  category: editorial-advisory
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  url_or_quote: 'change.line: "A second flaw, CVE-2026-112615, is used; ..."'
  summary: "The entry already names two flaws the kit uses (CVE-2026-132519 and CVE-2026-113897), and this update adds two more, so 'a second flaw' miscounts: it is a second server's entry flaw. Fix: 'A second server enters through another Safari flaw, CVE-2026-112615; ...'."
- code: F11
  category: editorial-advisory
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  url_or_quote: 'updates[].summary: "Identity credentials of an estimated 4,500 to 5,000 organisations may be exposed"'
  summary: "Foxit and the section say identity-provider credentials; 'identity credentials' reads as user identities. Fix: 'Identity-provider credentials'."
```

## Retro

The cached extract of the Foxit 2 January page stops at 'change that password as well' (4 KB); the figures, the eSign API instruction and the damage list are only in the raw page, so the scope passages could not point to them.
Extending the extractor to continue past a 'Story Continues' break on press-release mirrors would remove that extra read.

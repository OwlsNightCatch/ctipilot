**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-01T05:20:47Z · ended_at=2027-01-01T05:23:33Z · duration_seconds=166

## Verification report: 2027-01-01T0355Z-intel (iter4.s2, role post-fix)

### Deltas

- 3 (Foxit F8): applied, user and service principal sign-ins are in actions[1] and the first Detection bullet and session revocation is added, but the condition reads 'infrastructure that is not yours' where eSentire says 'unfamiliar infrastructure' (F3 below).
- 4 (Hitachi F8): confirmed fixed, actions[0] reads 'gateway and Solr logs' as the advisory supports.
- 5 (d0wnp0ur F3): confirmed fixed, summary and registry summary name iPhones as the target and the update advice keeps iPads.
- 6 (d0wnp0ur F9): 'high reliability according to Report URI' is on the page, but the fix moved the whole sentence's citation from iVerify to Report URI, which carries none of the other facts (F3 below).
- 7 (d0wnp0ur F11): confirmed fixed, actions[0] and actions[1] no longer contradict each other.

### F3 Citation does not support the claim

#1 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim 4867f528b9 · "It is unreliable (a harmless system file was uploaded in 3 of 21 attempts on a virtual iOS 27.0.1 device), and iVerify has seen no theft from any device, though ... with high reliability according to Report URI ([Report URI, 2026-12-31](https://blog.report-uri.com/discovering-d0wnp0ur-a-new-ios-27-exploit-kit-in-the-wild/))"
  Introduced by the iter3 fix (delta 6): Report URI replaced the iVerify citation for the whole sentence. The Report URI page has no 3 of 21, no harmless file, no unreliability and no "no theft"; it also now covers the uncited "keychain items ... screen recordings" sentence before it, which its table (cookie upload, password access, clipboard) does not carry. Those are iVerify's words: "Read a harmless system file and uploaded it in 3 of 21 attempts", "We have not seen d0wnp0ur take cookies, messages or passwords from any device", "query the keychain, read copied text and record the screen". Fix: cite both, "([iVerify, 2026-12-31](https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit); [Report URI, 2026-12-31](https://blog.report-uri.com/discovering-d0wnp0ur-a-new-ios-27-exploit-kit-in-the-wild/))".
  class: attribution

#2 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · claim 8128355c6a · "actions[1]: "revoke sessions of users who signed in through them from infrastructure that is not yours""
  eSentire, the source of this step, says "If user accounts signed in through the application from unfamiliar infrastructure, revoke their sessions" (https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments). "Not yours" is wider than "unfamiliar": staff signing in from home, mobile or travel networks are not on the organisation's infrastructure, so the action as written revokes their sessions too. Fix: "from infrastructure unfamiliar for that user".
  class: actions

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 0)

Coverage: no missed angle found (checks 19 and 20 belong to shard s1)
Claims: 21 in scope, 21 with a verdict row (F3 2, ok 19)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: "4867f528b9"
  url_or_quote: 'It is unreliable (a harmless system file was uploaded in 3 of 21 attempts on a virtual iOS 27.0.1 device), and iVerify has seen no theft from any device, though ... with high reliability according to Report URI ([Report URI, 2026-12-31](https://blog.report-uri.com/discovering-d0wnp0ur-a-new-ios-27-exploit-kit-in-the-wild/))'
  summary: 'Introduced by the iter3 fix (delta 6): Report URI replaced the iVerify citation for the whole sentence. The Report URI page has no 3 of 21, no harmless file, no unreliability and no "no theft"; it also now covers the uncited "keychain items ... screen recordings" sentence before it, which its table (cookie upload, password access, clipboard) does not carry. Those are iVerify''s words: "Read a harmless system file and uploaded it in 3 of 21 attempts", "We have not seen d0wnp0ur take cookies, messages or passwords from any device", "query the keychain, read copied text and record the screen". Fix: cite both, "([iVerify, 2026-12-31](https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit); [Report URI, 2026-12-31](https://blog.report-uri.com/discovering-d0wnp0ur-a-new-ios-27-exploit-kit-in-the-wild/))".'
- code: F3
  category: claim-not-supported
  class: actions
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  claim_id: "8128355c6a"
  url_or_quote: 'actions[1]: "revoke sessions of users who signed in through them from infrastructure that is not yours"'
  summary: 'eSentire, the source of this step, says "If user accounts signed in through the application from unfamiliar infrastructure, revoke their sessions" (https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments). "Not yours" is wider than "unfamiliar": staff signing in from home, mobile or travel networks are not on the organisation''s infrastructure, so the action as written revokes their sessions too. Fix: "from infrastructure unfamiliar for that user".'
```

## Retro

A changed claim's scope row shows only the new citation: printing the previous pass's citation beside it would expose a swapped source without grepping the older claims file.
The Hitachi API advisory is a single JSON line, so any grep on it returns the whole document; a pretty-printed cache copy would cut that cost.

**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T05:47:59Z · ended_at=2026-12-26T05:52:00Z · duration_seconds=241

## Verification report: 2026-12-26T0355Z-intel (iter6.s3, role confirmation)

### F8 Needs more research

#2 · 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication · "**Exposure:** releases before 2026.5.9, and 2026.8.0 to 2026.8.6 (...); the first flaw only with the nginx forward-auth integration (...), the second only where an OAuth2 provider accepts JWTs from federated OIDC sources"
  Decision: whether a deployment using neither integration must upgrade now. As written it reads as not exposed, but the same releases fix https://github.com/goauthentik/authentik/security/advisories/GHSA-hp5v-fgcf-jhrh ('All deployments are affected', session takeover, 'Workarounds None') and https://github.com/goauthentik/authentik/security/advisories/GHSA-jw8g-8f5p-9pwm (default authentication flow: while policy execution errors occur, anyone knowing a username or email signs in without password or second factor), plus GHSA-j3px-vjgh-6p6f (proxy providers with non-exact Unauthenticated Paths). Name them in one cited sentence replacing the first sentence, add them to sources and evidence as needed, and say every deployment should upgrade; the two interim workarounds cover only the two CVE flaws. Then re-weigh priority (notable to high).
  class: scope

### F11 Editorial / less-is-more flags

#3 · 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition · claim 3635c1030c · "Rocket's first notice said all releases; Rocket TE Desktop deployments managed through WDM are affected too"
  The fragment is elliptical ('said all releases' of what, affected or not) and cites a notice the page marks as replaced ('the update above replaces this information') next to 'every 10.x release', leaving the reader unsure whether pre-10 releases are exposed. Cut the clause or write that Rocket's since-replaced first notice named all releases of RTE Web as affected.

### F14 Quantifier without source

#1 · 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication · claim 62f9f698a3 · "authentik fixed two authentication flaws on 25 November."
  No page says two. authentik's advisory list (pages 1 and 2) shows eleven advisories dated 25 November, and the 2026.8.7 release notes list eleven security backports. Besides the two covered, at least three are authentication or session flaws: GHSA-hp5v-fgcf-jhrh (Critical, 'take over the sessions of other active users'), GHSA-jw8g-8f5p-9pwm (Critical, sign in as a user 'without their password or second factor') and GHSA-j3px-vjgh-6p6f ('Authentication bypass in proxy providers'). Fix: say these are the two that got CVE ids, among further flaws fixed the same day.
  class: count

### Verdict

NEEDS_FIXES (truth: 1, editorial: 1, advisory: 1)

Coverage: no F10 in this shard; the unmentioned authentik advisories of 25 November are filed under F8
Claims: 35 in scope, 35 with a verdict row (F14 1, ok 34)

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication
  claim_id: "62f9f698a3"
  url_or_quote: "authentik fixed two authentication flaws on 25 November."
  summary: "No page says two. authentik's advisory list (pages 1 and 2) shows eleven advisories dated 25 November, and the 2026.8.7 release notes list eleven security backports. Besides the two covered, at least three are authentication or session flaws: GHSA-hp5v-fgcf-jhrh (Critical, 'take over the sessions of other active users'), GHSA-jw8g-8f5p-9pwm (Critical, sign in as a user 'without their password or second factor') and GHSA-j3px-vjgh-6p6f ('Authentication bypass in proxy providers'). Fix: say these are the two that got CVE ids, among further flaws fixed the same day."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication
  url_or_quote: "**Exposure:** releases before 2026.5.9, and 2026.8.0 to 2026.8.6 (...); the first flaw only with the nginx forward-auth integration (...), the second only where an OAuth2 provider accepts JWTs from federated OIDC sources"
  summary: "Decision: whether a deployment using neither integration must upgrade now. As written it reads as not exposed, but the same releases fix https://github.com/goauthentik/authentik/security/advisories/GHSA-hp5v-fgcf-jhrh ('All deployments are affected', session takeover, 'Workarounds None') and https://github.com/goauthentik/authentik/security/advisories/GHSA-jw8g-8f5p-9pwm (default authentication flow: while policy execution errors occur, anyone knowing a username or email signs in without password or second factor), plus GHSA-j3px-vjgh-6p6f (proxy providers with non-exact Unauthenticated Paths). Name them in one cited sentence replacing the first sentence, add them to sources and evidence as needed, and say every deployment should upgrade; the two interim workarounds cover only the two CVE flaws. Then re-weigh priority (notable to high)."
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition
  claim_id: "3635c1030c"
  url_or_quote: "Rocket's first notice said all releases; Rocket TE Desktop deployments managed through WDM are affected too"
  summary: "The fragment is elliptical ('said all releases' of what, affected or not) and cites a notice the page marks as replaced ('the update above replaces this information') next to 'every 10.x release', leaving the reader unsure whether pre-10 releases are exposed. Cut the clause or write that Rocket's since-replaced first notice named all releases of RTE Web as affected."
```

## Retro

Scope passages covered only the two cited authentik advisories; the count error showed only after reading the vendor's advisory list for the same date.
One change: when an entry counts a vendor's fixes on a date, put that release's security-fix list in the scope pages.

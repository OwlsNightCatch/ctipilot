**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-01T05:13:29Z · ended_at=2027-01-01T05:17:42Z · duration_seconds=253

## Verification report: 2027-01-01T0355Z-intel (iter3.s1, role post-fix)

### Deltas

- 6 (Webmin sudo logins): confirmed in summary, affected field, Exposure and section against the 2.690 list; still wrong in the main analysis ('can happen only when ... PAM-only users', F9) and absent from the record summary (F8).
- 7 (Foxit application registrations): confirmed fixed; actions[0], headline, summary and Exposure match eSentire's 'any Foxit application registration' and its synchronisation caveat.
- 8 ('certain' in the registry summary): confirmed fixed.
- 10 (token lifetime sentence): confirmed; eSentire says issued tokens work until expiry, approximately one hour.
- 17 (CNEWS evidence quote): confirmed; whole sentence in original and translation, faithful.
- 18 ('0xRuby published' and 'among others'): confirmed against IT-Connect and CNEWS.

### F8 Needs more research

#2 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "updates[2027-01-01T04:36:21Z].summary: 'Webmin 2.691 and Usermin 2.591 fix further flaws, so 2.690 is no longer enough.'"
  The record summary does not state what its section now states: 'Besides PAM-only users, sudo logins also open the login bypass fixed in 2.690' (added after iteration 2). That widens who was exposed, so who has to check logs for earlier use, and a reader of the record alone misses it. Source: https://webmin.com/security/, 2.690 list. Fix: append 'Sudo logins, not only PAM-only users, also open the login bypass fixed in 2.690.'
  class: scope

#3 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · "actions[1]: 'Review service principal sign-ins, Entra audit, Graph and Azure activity logs of the Foxit applications'; Detection: 'Entra ID service principal sign-ins of the Foxit applications from 24 November'"
  The cited eSentire advisory asks to 'Review user and service principal sign-ins to the application' and, 'If user accounts signed in through the application from unfamiliar infrastructure, revoke their sessions'. The entry names service principal sign-ins only, so a responder skips user sign-ins through a Foxit application (eSentire names 'Foxit SSO' among them) and any session revocation. Fix: write 'user and service principal sign-ins' in actions[1] and the first Detection bullet, and add 'revoke sessions of users who signed in through it from infrastructure that is not yours'.
  class: actions

### F9 Surface contradiction

#1 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "main analysis: 'The project's fix says it can happen only when PAM conversation logins and PAM-only users are both enabled'"
  The sudo-login fix left this sentence in place. The entry's Exposure line now says 'Sudo logins expose it too', and https://webmin.com/security/ (2.690 list) says 'Webmin also allows sudo logins or logins by Unix users without a Webmin account, an attacker can get a root session'. A reader of the analysis concludes that sudo-login servers are safe. Fix: replace the 'only when' clause, for example 'The project's fix commit names only PAM-only users ([commit]); Webmin's security page adds sudo logins ([Webmin])'.
  class: scope

### Verdict

NEEDS_FIXES (truth: 0, editorial: 3, advisory: 0)

Coverage: no missed angle found (whole-run checks not run on a post-fix pass)
Claims: 34 in scope, 34 with a verdict row (ok 34)

### Findings summary (machine-readable)

```yaml
- code: F9
  category: surface-contradiction
  class: scope
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: 'main analysis: ''The project''s fix says it can happen only when PAM conversation logins and PAM-only users are both enabled'''
  summary: 'The sudo-login fix left this sentence in place. The entry''s Exposure line now says ''Sudo logins expose it too'', and https://webmin.com/security/ (2.690 list) says ''Webmin also allows sudo logins or logins by Unix users without a Webmin account, an attacker can get a root session''. A reader of the analysis concludes that sudo-login servers are safe. Fix: replace the ''only when'' clause, for example ''The project''s fix commit names only PAM-only users ([commit]); Webmin''s security page adds sudo logins ([Webmin])''.'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: 'updates[2027-01-01T04:36:21Z].summary: ''Webmin 2.691 and Usermin 2.591 fix further flaws, so 2.690 is no longer enough.'''
  summary: 'The record summary does not state what its section now states: ''Besides PAM-only users, sudo logins also open the login bypass fixed in 2.690'' (added after iteration 2). That widens who was exposed, so who has to check logs for earlier use, and a reader of the record alone misses it. Source: https://webmin.com/security/, 2.690 list. Fix: append ''Sudo logins, not only PAM-only users, also open the login bypass fixed in 2.690.'''
- code: F8
  category: needs-more-research
  class: actions
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  url_or_quote: 'actions[1]: ''Review service principal sign-ins, Entra audit, Graph and Azure activity logs of the Foxit applications''; Detection: ''Entra ID service principal sign-ins of the Foxit applications from 24 November'''
  summary: 'The cited eSentire advisory asks to ''Review user and service principal sign-ins to the application'' and, ''If user accounts signed in through the application from unfamiliar infrastructure, revoke their sessions''. The entry names service principal sign-ins only, so a responder skips user sign-ins through a Foxit application (eSentire names ''Foxit SSO'' among them) and any session revocation. Fix: write ''user and service principal sign-ins'' in actions[1] and the first Detection bullet, and add ''revoke sessions of users who signed in through it from infrastructure that is not yours''.'
```

## Retro

Cost was low: the 13 cited pages are short except the Webmin security page, which needed a section-bounded read.
A fix that widens an exposure condition should also list the analysis sentence and record summary that still carry the old condition; one such prompt in the remediation step would have saved two findings.

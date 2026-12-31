**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T06:03:18Z · ended_at=2026-12-31T06:09:23Z · duration_seconds=365

## Verification report: 2026-12-31T0355Z-intel (iter3.s2, role post-fix)

### Deltas

- #19 (SOGo F8, database/LDAP/mail log check): confirmed applied in actions[2] and the section, matching the GHSA step 3; the mailcow Dovecot check still sits under 'Standalone SOGo' (new F18).
- #20 (SOGo F11, record summary password change): applied, but the added clause drops the sogo.conf bound (new F3 on the record summary).
- #26 (Samba F3, trixie fix for CVE-2026-125632): confirmed fixed; the restored Debian CVE-2026-125632 tracker page shows trixie (security) deb13u3 fixed and is cited in body and section.
- #32 (NCSC-NL F14, 'often'): confirmed fixed; text says 'sometimes' with the digit as an example, matching the page's 'Soms ... bijv.'.
- #36 (NCSC-NL F8, password spraying): confirmed fixed; the raw page carries 'password spraying en andere vormen van brute-force aanvallen', Detection and T1110.003 added.
- #70 (QEMU F5, uncited sentence): confirmed fixed; citation repeated and the Red Hat page carries both the 'Affected' rows and the CPU/network cost.

### F3 Citation does not support the claim

#1 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · claim 80c1fb39ce · "change line: 'update SOGo and SOPE to 5.12.15 and search web logs for successful backslash requests.'"
  The line is wider than its section (check 10i). The 2026-12-31T04:44:48Z section never says to search web logs or names a backslash request in them, and its compromise check opens with 'After a status 200 hit' with no antecedent, so a reader of the update cannot tell what hit. The Alinto advisory says to search web server and SOGo logs, and under 'This one lists only the requests that succeeded', 'Status 200: a file was very probably read'. Fix: insert before that sentence 'Search web server and SOGo logs for backslash requests to the static resource paths (/SOGo/WebServerResources/, /SOGo/y/); a status 200 means a file was very probably read (Alinto, 2026-12-29).'
  class: actions

#2 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · claim f8a1b3c6f0 · "record summary: 'update SOGo and SOPE, restart, and after a successful exploit request change every password and secret.'"
  Introduced by the iter2 fix (#20). The section and the advisory bound the change: 'Change every password and secret in `sogo.conf` (database, LDAP, OpenID...) and any mail server master password SOGo can read.' Unbounded 'every password and secret' reads as an organisation-wide reset. Fix: 'change every password and secret in sogo.conf and the mail master password'.
  class: scope

### F8 Needs more research

#4 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · "Exposure: 'where the web server passes a raw backslash, such as nginx with a plain `proxy_pass` or Apache with `nocanon`'"
  A condition that decides who is exposed is missing. The cited Alinto advisory says 'Apache with the `nocanon` option, which our default configuration uses', so a standalone Apache install on SOGo's shipped configuration is exposed by default. Fix (replaces nothing longer than a clause): 'or Apache with `nocanon`, which SOGo's default Apache configuration uses'.
  class: scope

### F11 Editorial / less-is-more flags

#5 · 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch · "evidence[0].quote 'We schatten in dat op korte termijn ...' and evidence[1].quote 'Vanwege een beveiligingsincident heeft de bank ...'"
  Both evidence quotes are untranslated Dutch in `quote`, which the entry page renders to readers; English throughout applies, with originals only in `evidence[].original`. Fix: put an English translation ending '(translated from Dutch)' in `quote` and move the Dutch sentence to `original:`.

#6 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · "'... while the LDAP flaws are specific to AD domain controllers (...). Debian fixes this flaw and CVE-2026-135113: ...'"
  'this flaw' follows a clause about the LDAP flaws, so its referent is unclear. Fix: 'Debian fixes CVE-2026-125632 and CVE-2026-135113'.

### F18 Action-item discipline

#3 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · claim f58db54e78 · "actions[2]: 'Standalone SOGo: update SOGo and SOPE to 5.12.15 and restart. On exposed servers, check web logs ..., Dovecot logs (mailcow) for master-user logins not from SOGo or localhost, ...'"
  The only compromise check for mailcow sits inside an action labelled 'Standalone SOGo'; a mailcow team works actions[0] and [1] and skips this one, so the check for the exploited flaw is lost to them (before this fire actions[2] was addressed to 'exposed mailcow servers'). Fix: open the second sentence with 'On every exposed server, mailcow included, check ...', or split the compromise check from the standalone upgrade step.
  class: actions

### Verdict

NEEDS_FIXES (truth: 2, editorial: 2, advisory: 2)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 39 in scope, 39 with a verdict row (F18 1, F3 2, ok 36)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: actions
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  claim_id: 80c1fb39ce
  url_or_quote: 'change line: ''update SOGo and SOPE to 5.12.15 and search web logs for successful backslash requests.'''
  summary: 'The line is wider than its section (check 10i). The 2026-12-31T04:44:48Z section never says to search web logs or names a backslash request in them, and its compromise check opens with ''After a status 200 hit'' with no antecedent, so a reader of the update cannot tell what hit. The Alinto advisory says to search web server and SOGo logs, and under ''This one lists only the requests that succeeded'', ''Status 200: a file was very probably read''. Fix: insert before that sentence ''Search web server and SOGo logs for backslash requests to the static resource paths (/SOGo/WebServerResources/, /SOGo/y/); a status 200 means a file was very probably read (Alinto, 2026-12-29).'''
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  claim_id: f8a1b3c6f0
  url_or_quote: 'record summary: ''update SOGo and SOPE, restart, and after a successful exploit request change every password and secret.'''
  summary: 'Introduced by the iter2 fix (#20). The section and the advisory bound the change: ''Change every password and secret in `sogo.conf` (database, LDAP, OpenID...) and any mail server master password SOGo can read.'' Unbounded ''every password and secret'' reads as an organisation-wide reset. Fix: ''change every password and secret in sogo.conf and the mail master password''.'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  claim_id: f58db54e78
  url_or_quote: 'actions[2]: ''Standalone SOGo: update SOGo and SOPE to 5.12.15 and restart. On exposed servers, check web logs ..., Dovecot logs (mailcow) for master-user logins not from SOGo or localhost, ...'''
  summary: 'The only compromise check for mailcow sits inside an action labelled ''Standalone SOGo''; a mailcow team works actions[0] and [1] and skips this one, so the check for the exploited flaw is lost to them (before this fire actions[2] was addressed to ''exposed mailcow servers''). Fix: open the second sentence with ''On every exposed server, mailcow included, check ...'', or split the compromise check from the standalone upgrade step.'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  url_or_quote: 'Exposure: ''where the web server passes a raw backslash, such as nginx with a plain `proxy_pass` or Apache with `nocanon`'''
  summary: 'A condition that decides who is exposed is missing. The cited Alinto advisory says ''Apache with the `nocanon` option, which our default configuration uses'', so a standalone Apache install on SOGo''s shipped configuration is exposed by default. Fix (replaces nothing longer than a clause): ''or Apache with `nocanon`, which SOGo''s default Apache configuration uses''.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-31/ncsc-nl-ai-tool-probing-of-account-onboarding-apis-at-dutch
  url_or_quote: evidence[0].quote 'We schatten in dat op korte termijn ...' and evidence[1].quote 'Vanwege een beveiligingsincident heeft de bank ...'
  summary: 'Both evidence quotes are untranslated Dutch in `quote`, which the entry page renders to readers; English throughout applies, with originals only in `evidence[].original`. Fix: put an English translation ending ''(translated from Dutch)'' in `quote` and move the Dutch sentence to `original:`.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  url_or_quote: '''... while the LDAP flaws are specific to AD domain controllers (...). Debian fixes this flaw and CVE-2026-135113: ...'''
  summary: '''this flaw'' follows a clause about the LDAP flaws, so its referent is unclear. Fix: ''Debian fixes CVE-2026-125632 and CVE-2026-135113''.'
```

## Retro

Costliest read: grepping the NCSC-NL raw page printed its JSON blob and spilled to a saved file; a --grep that reads glossary terms out of the cached extract would have avoided it.
The DLA-5016-1 date (2026-12-29) stands on no page in the scope file (the LTS page is bot-walled); it took a BSI record to confirm. Listing that BSI record on the date claim would save the search.

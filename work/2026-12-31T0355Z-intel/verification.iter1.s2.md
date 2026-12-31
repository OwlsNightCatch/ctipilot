**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T05:08:06Z · ended_at=2026-12-31T05:17:14Z · duration_seconds=548

## Verification report: 2026-12-31T0355Z-intel (iter1.s2, role first)

### F4 Unsupported / hallucinated facts

#4 · 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass · claim 3caa0264db · ""after the root chain published against the earlier June/July bulletin on 2026-08-15""
  watchTowr published the chain on 2026-08-14 (page datePublished 2026-08-14; the 2026-07-01 entry's own section says "On 2026-08-14 watchTowr Labs published a chain"); 08-15 is the date of that store update, and "five days" only holds from 08-14. Inherited wording in a sentence this run edited (it dropped "affecting this constituency"). Fix: 2026-08-14.
  class: date

#14 · 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution · claim b8bed012b8 · ""**Triage:** in a real OIDC setup only the authenticating proxy sets these headers""
  Neither cited page (Orange Cyberdefense advisory, issue #2378) mentions an authenticating proxy or who legitimately sets OIDC_CLAIM_ headers; both only say the endpoint trusts client-supplied headers. The premise matches how Apache mod_auth_openidc works, but no cited page carries it. Fix: cite https://ravada.readthedocs.io/en/latest/docs/auth_openid.html (Ravada runs OpenID through the Apache module, though that page does not name the header variables) or narrow to "OIDC_CLAIM_ headers arriving from an external client are the signal".
  class: uncited

### F5 Claims missing inline citation

#15 · 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution · claim 0af8aa7d11 · ""Ravada is an open-source virtual desktop broker.""
  The only citation of the paragraph, the Orange Cyberdefense advisory, says nothing about virtual desktops or open source (it names "UPC Ravada" and its rvd_front web frontend), and neither does the issue. Fix: cite the project repository (https://github.com/UPC/ravada, described as "Remote Virtual Desktops Manager") or drop "open-source".
  class: uncited

### F7 Drop

#17 · 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution · "sectors: [public-sector, education]; priority notable"
  (low confidence) Ravada is a niche VDI broker (the repository shows 657 stars, 189 forks) and neither cited page names any deployment in Switzerland or among public bodies. It meets the pre-auth RCE with public reproduction bar, so this is a judgement call: drop only if the run's bar requires a deployment nexus.

### F8 Needs more research

#3 · 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass · ""Detection here is thin by nature — an authentication bypass on an appliance leaves no failed-credential trail""
  The source this run added gives the request-level sign the entry says does not exist: "look for POST requests to `/cgi/samlauth` with a RelayState value that starts with `Y3R4P`, the Base64 form of `ctx=`" (leads, not proof; needs request-body visibility). It changes what a hunter searches for. Fix: add it to the new section, worded as behaviour (POST to /cgi/samlauth whose RelayState decodes to text starting ctx=).

#10 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · ""Debian ships a bookworm fix for this flaw, 2:4.17.12+dfsg-0+deb12u5""
  DLA-5016-1, the cited page, references this release's other flaws too, CVE-2026-135113 (the pre-auth AD DC LDAP overflow with no workaround) among them, and the tracker marks bookworm deb12u5 as the fixed version for it. "for this flaw", and a cves[] row for CVE-2026-135113 without the Debian build, leave a bookworm DC admin unsure whether the unworkaroundable flaw is closed. Fix: replace with "Debian ships bookworm fixes, 2:4.17.12+dfsg-0+deb12u5, for this flaw and CVE-2026-135113" in Exposure, section and record summary. Secondary: BSI, already cited, lists DSA-6719 of 17 December, which fixes trixie with 2:4.22.11+dfsg-0+deb13u3.
  class: fix

#11 · 2026-12-31/cve-2026-52728-and-cve-2020-15175-glpi-two-flaws-cisa-lists · "Detection: "Server: a missing `.htaccess` in `files/`; object types created or changed outside administration." and actions[1]"
  The compromise check covers only CVE-2020-15175. For the exploited code injection the cited CISA entry names the artifact, "can inject PHP code into generated locale files" (chained to unauthenticated code execution), and neither the Detection lines nor the check tell a team to look there. Fix: add "injected PHP in GenericObject's generated locale files" to the Server detection bullet (or replace the .htaccess-only scope of actions[1] with both artifacts).

#12 · 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution · ""**Detection:** frontend and proxy logs for `/login_openid` requests that carry `OIDC_CLAIM_` headers from a client""
  Default web access logs do not record request headers, so this sign is usually not visible. The cited issue gives one that is: the second step is a GET of `/user_settings?language=...` carrying a value with a double quote that breaks into Perl, and the payload stays in `users.language` and runs "on every request". Fix: replace with: /user_settings requests whose language parameter contains a quote, and users.language values that are not a language code (the persistence and compromise check).

#13 · 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution · "actions[0]: "until then block the /login_openid path or strip client-supplied OIDC_CLAIM_ headers at the reverse proxy.""
  The workaround closes only the unauthenticated path. The advisory says "/user_settings endpoint then stores the language parameter without validation" and evaluates it, so any logged-in user (students on a university VDI) can still run code until 2.4.8. Fix: append "this does not stop an account holder; only 2.4.8 does".
  class: fix

### F9 Surface contradiction

#2 · 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass · "body: "Fixed builds are 14.1-73.32, 13.1-63.21, 14.1-73.32 FIPS and 13.1-37.277" and the new section "Upgrading does not end a stolen session: terminate every active session""
  The new section cites SOCRadar, whose advice is "upgrade to 14.1-73.64 or 13.1-64.43, then terminate every active session" and whose FAQ says the first fixed builds lack later fixes. The entry adds the session step and leaves the build boundary unstated, so it reads as if 14.1-73.32 were still enough. Fix: add to the 31 December section one cited sentence: the current minimum builds are 14.1-73.64 and 13.1-64.43 (13.1 FIPS/NDcPP 13.1-37.296), since the builds that first fixed this flaw lack later fixes.
  class: version

#6 · 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · "sourcing_note: "Exploitation attempts rest on Previdian's sensors alone; the flaw, fix and settings rest on PaperCut's bulletin, the wider-attack warning on its 24 December notice." with verification: single-source"
  Superseded by this run's own section: CISA now lists CVE-2026-94182 "based on evidence of active exploitation", so the exploited status no longer rests on Previdian or PaperCut alone. The sourcing note never names CISA and the entry still says single-source. Fix: rewrite the note to say CISA's 30 December listing establishes exploitation and Previdian's sensors show attempts, set verification to multi-source, and declare both fields in the record.
  class: exploitation

### F11 Editorial / less-is-more flags

#5 · 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass · "sourcing_note: "it is recorded as pre-authentication because the SIP ALG path processes NAT traffic before any authentication step, an assessment rather than a quoted claim""
  Record-keeping and composition rationale in a reader-facing field this run rewrote. Fix: two sentences of provenance, e.g. keep the first sentence and say only that neither source states an authentication requirement for CVE-2026-19489 and that pre-authentication is an assessment.

#8 · 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · "record summary: "CISA added CVE-2026-94182 to its exploited catalogue on 30 December, which PaperCut's bulletin of 10 December had not reported.""
  A bulletin of 10 December cannot report a listing of 30 December; the section says the bulletin "had said it was not aware of exploitation". Fix: "CISA added CVE-2026-94182 to its exploited catalogue on 30 December; PaperCut's bulletin, last updated 17 December, had said it was not aware of exploitation."

#9 · 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · "summary: "as exploited since 30 December 2026""
  Reads as if exploitation began on 30 December, while the entry reports attempts from 18 December; 30 December is the listing date. Fix: "CISA has listed ... as exploited since 30 December".
  class: date

#16 · 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution · ""Orange Cyberdefense reports no exploitation in the wild.""
  A status that can change carries no date. Fix: "As of 30 December, Orange Cyberdefense reports no exploitation in the wild."
  class: date

### F17 Classification missing or inconsistent

#7 · 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · "classification: {reliability: B, credibility: 3}"
  Credibility 3 was set when only unconfirmed sensor attempts and a general vendor warning stood. The flaw is now confirmed by the vendor bulletin and listed as exploited by CISA, so the number is inconsistent with the corroboration shown (1, or at least 2). Fix: raise credibility and name classification in the record fields.

### F18 Action-item discipline

#1 · 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass · claim 5d7a6250b7 · "actions[0]: "patch any appliance that matches to 14.1-73.32, 13.1-63.21, 14.1-73.32 FIPS or 13.1-37.277 now""
  Superseded target builds, in an action this run edited. The SOCRadar page this update cites says "CVE-2026-19490 was first fixed in 14.1-73.32 and 13.1-63.21, but those builds lack later fixes. As of December 29, 2026, the minimum builds are 14.1-73.64 and 13.1-64.43" (table: 14.1-73.64 FIPS, 13.1-37.296 for 13.1 FIPS/NDcPP; bulletin CTX697390 of 10 December). The store already carries these (2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical). A team that follows the action stays exposed to later flaws, the exploited CVE-2026-88771 among them. Fix: make the action upgrade to at least 14.1-73.64, 13.1-64.43, 14.1-73.64 FIPS or 13.1-37.296, saying 14.1-73.32 / 13.1-63.21 is only where this flaw was first fixed, and add actions and sourcing to the record fields as needed.
  class: actions

### Verdict

NEEDS_FIXES (truth: 2, editorial: 10, advisory: 5)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 54 in scope, 54 with a verdict row (F18 1, F4 2, F5 1, ok 50)

### Findings summary (machine-readable)

```yaml
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass
  claim_id: 5d7a6250b7
  url_or_quote: 'actions[0]: "patch any appliance that matches to 14.1-73.32, 13.1-63.21, 14.1-73.32 FIPS or 13.1-37.277 now"'
  summary: 'Superseded target builds, in an action this run edited. The SOCRadar page this update cites says "CVE-2026-19490 was first fixed in 14.1-73.32 and 13.1-63.21, but those builds lack later fixes. As of December 29, 2026, the minimum builds are 14.1-73.64 and 13.1-64.43" (table: 14.1-73.64 FIPS, 13.1-37.296 for 13.1 FIPS/NDcPP; bulletin CTX697390 of 10 December). The store already carries these (2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical). A team that follows the action stays exposed to later flaws, the exploited CVE-2026-88771 among them. Fix: make the action upgrade to at least 14.1-73.64, 13.1-64.43, 14.1-73.64 FIPS or 13.1-37.296, saying 14.1-73.32 / 13.1-63.21 is only where this flaw was first fixed, and add actions and sourcing to the record fields as needed.'
- code: F9
  category: surface-contradiction
  class: version
  entry: 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass
  url_or_quote: 'body: "Fixed builds are 14.1-73.32, 13.1-63.21, 14.1-73.32 FIPS and 13.1-37.277" and the new section "Upgrading does not end a stolen session: terminate every active session"'
  summary: 'The new section cites SOCRadar, whose advice is "upgrade to 14.1-73.64 or 13.1-64.43, then terminate every active session" and whose FAQ says the first fixed builds lack later fixes. The entry adds the session step and leaves the build boundary unstated, so it reads as if 14.1-73.32 were still enough. Fix: add to the 31 December section one cited sentence: the current minimum builds are 14.1-73.64 and 13.1-64.43 (13.1 FIPS/NDcPP 13.1-37.296), since the builds that first fixed this flaw lack later fixes.'
- code: F8
  category: needs-more-research
  entry: 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass
  url_or_quote: '"Detection here is thin by nature — an authentication bypass on an appliance leaves no failed-credential trail"'
  summary: 'The source this run added gives the request-level sign the entry says does not exist: "look for POST requests to `/cgi/samlauth` with a RelayState value that starts with `Y3R4P`, the Base64 form of `ctx=`" (leads, not proof; needs request-body visibility). It changes what a hunter searches for. Fix: add it to the new section, worded as behaviour (POST to /cgi/samlauth whose RelayState decodes to text starting ctx=).'
- code: F4
  category: hallucinated-fact
  class: date
  entry: 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass
  claim_id: 3caa0264db
  url_or_quote: '"after the root chain published against the earlier June/July bulletin on 2026-08-15"'
  summary: 'watchTowr published the chain on 2026-08-14 (page datePublished 2026-08-14; the 2026-07-01 entry''s own section says "On 2026-08-14 watchTowr Labs published a chain"); 08-15 is the date of that store update, and "five days" only holds from 08-14. Inherited wording in a sentence this run edited (it dropped "affecting this constituency"). Fix: 2026-08-14.'
- code: F11
  category: editorial-advisory
  entry: 2026-08-20/cve-2026-19490-netscaler-gateway-aaa-auth-bypass
  url_or_quote: 'sourcing_note: "it is recorded as pre-authentication because the SIP ALG path processes NAT traffic before any authentication step, an assessment rather than a quoted claim"'
  summary: 'Record-keeping and composition rationale in a reader-facing field this run rewrote. Fix: two sentences of provenance, e.g. keep the first sentence and say only that neither source states an authentication requirement for CVE-2026-19489 and that pre-authentication is an assessment.'
- code: F9
  category: surface-contradiction
  class: exploitation
  entry: 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication
  url_or_quote: 'sourcing_note: "Exploitation attempts rest on Previdian''s sensors alone; the flaw, fix and settings rest on PaperCut''s bulletin, the wider-attack warning on its 24 December notice." with verification: single-source'
  summary: 'Superseded by this run''s own section: CISA now lists CVE-2026-94182 "based on evidence of active exploitation", so the exploited status no longer rests on Previdian or PaperCut alone. The sourcing note never names CISA and the entry still says single-source. Fix: rewrite the note to say CISA''s 30 December listing establishes exploitation and Previdian''s sensors show attempts, set verification to multi-source, and declare both fields in the record.'
- code: F17
  category: classification
  entry: 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication
  url_or_quote: 'classification: {reliability: B, credibility: 3}'
  summary: 'Credibility 3 was set when only unconfirmed sensor attempts and a general vendor warning stood. The flaw is now confirmed by the vendor bulletin and listed as exploited by CISA, so the number is inconsistent with the corroboration shown (1, or at least 2). Fix: raise credibility and name classification in the record fields.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication
  url_or_quote: 'record summary: "CISA added CVE-2026-94182 to its exploited catalogue on 30 December, which PaperCut''s bulletin of 10 December had not reported."'
  summary: 'A bulletin of 10 December cannot report a listing of 30 December; the section says the bulletin "had said it was not aware of exploitation". Fix: "CISA added CVE-2026-94182 to its exploited catalogue on 30 December; PaperCut''s bulletin, last updated 17 December, had said it was not aware of exploitation."'
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication
  url_or_quote: 'summary: "as exploited since 30 December 2026"'
  summary: 'Reads as if exploitation began on 30 December, while the entry reports attempts from 18 December; 30 December is the listing date. Fix: "CISA has listed ... as exploited since 30 December".'
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  url_or_quote: '"Debian ships a bookworm fix for this flaw, 2:4.17.12+dfsg-0+deb12u5"'
  summary: 'DLA-5016-1, the cited page, references this release''s other flaws too, CVE-2026-135113 (the pre-auth AD DC LDAP overflow with no workaround) among them, and the tracker marks bookworm deb12u5 as the fixed version for it. "for this flaw", and a cves[] row for CVE-2026-135113 without the Debian build, leave a bookworm DC admin unsure whether the unworkaroundable flaw is closed. Fix: replace with "Debian ships bookworm fixes, 2:4.17.12+dfsg-0+deb12u5, for this flaw and CVE-2026-135113" in Exposure, section and record summary. Secondary: BSI, already cited, lists DSA-6719 of 17 December, which fixes trixie with 2:4.22.11+dfsg-0+deb13u3.'
- code: F8
  category: needs-more-research
  entry: 2026-12-31/cve-2026-52728-and-cve-2020-15175-glpi-two-flaws-cisa-lists
  url_or_quote: 'Detection: "Server: a missing `.htaccess` in `files/`; object types created or changed outside administration." and actions[1]'
  summary: 'The compromise check covers only CVE-2020-15175. For the exploited code injection the cited CISA entry names the artifact, "can inject PHP code into generated locale files" (chained to unauthenticated code execution), and neither the Detection lines nor the check tell a team to look there. Fix: add "injected PHP in GenericObject''s generated locale files" to the Server detection bullet (or replace the .htaccess-only scope of actions[1] with both artifacts).'
- code: F8
  category: needs-more-research
  entry: 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution
  url_or_quote: '"**Detection:** frontend and proxy logs for `/login_openid` requests that carry `OIDC_CLAIM_` headers from a client"'
  summary: 'Default web access logs do not record request headers, so this sign is usually not visible. The cited issue gives one that is: the second step is a GET of `/user_settings?language=...` carrying a value with a double quote that breaks into Perl, and the payload stays in `users.language` and runs "on every request". Fix: replace with: /user_settings requests whose language parameter contains a quote, and users.language values that are not a language code (the persistence and compromise check).'
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution
  url_or_quote: 'actions[0]: "until then block the /login_openid path or strip client-supplied OIDC_CLAIM_ headers at the reverse proxy."'
  summary: 'The workaround closes only the unauthenticated path. The advisory says "/user_settings endpoint then stores the language parameter without validation" and evaluates it, so any logged-in user (students on a university VDI) can still run code until 2.4.8. Fix: append "this does not stop an account holder; only 2.4.8 does".'
- code: F4
  category: hallucinated-fact
  class: uncited
  entry: 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution
  claim_id: b8bed012b8
  url_or_quote: '"**Triage:** in a real OIDC setup only the authenticating proxy sets these headers"'
  summary: 'Neither cited page (Orange Cyberdefense advisory, issue #2378) mentions an authenticating proxy or who legitimately sets OIDC_CLAIM_ headers; both only say the endpoint trusts client-supplied headers. The premise matches how Apache mod_auth_openidc works, but no cited page carries it. Fix: cite https://ravada.readthedocs.io/en/latest/docs/auth_openid.html (Ravada runs OpenID through the Apache module, though that page does not name the header variables) or narrow to "OIDC_CLAIM_ headers arriving from an external client are the signal".'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution
  claim_id: 0af8aa7d11
  url_or_quote: '"Ravada is an open-source virtual desktop broker."'
  summary: 'The only citation of the paragraph, the Orange Cyberdefense advisory, says nothing about virtual desktops or open source (it names "UPC Ravada" and its rvd_front web frontend), and neither does the issue. Fix: cite the project repository (https://github.com/UPC/ravada, described as "Remote Virtual Desktops Manager") or drop "open-source".'
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution
  url_or_quote: '"Orange Cyberdefense reports no exploitation in the wild."'
  summary: 'A status that can change carries no date. Fix: "As of 30 December, Orange Cyberdefense reports no exploitation in the wild."'
- code: F7
  category: drop
  entry: 2026-12-31/cve-2026-162564-upc-ravada-unauthenticated-code-execution
  url_or_quote: 'sectors: [public-sector, education]; priority notable'
  summary: '(low confidence) Ravada is a niche VDI broker (the repository shows 657 stars, 189 forks) and neither cited page names any deployment in Switzerland or among public bodies. It meets the pre-auth RCE with public reproduction bar, so this is a judgement call: drop only if the run''s bar requires a deployment nexus.'
```

## Retro

Scope passages for long actions[] rows pointed at unrelated KEV rows (the NetScaler action got a TrueConf row); the superseded-build defect showed only on a full read of the cited SOCRadar page.
One change that would help: for an updated entry, print the later store entries for the same product (newer fixed builds) beside its actions[].
debian.org DLA pages are bot-walled and the tracker page is undated; the BSI CSAF reference list was the only place to confirm the DLA date.

**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-27T16:08:39Z · ended_at=2026-12-27T16:18:33Z · duration_seconds=594

## Verification report: 2026-12-27T1406Z-audit (iter1.s8, role first)

### F1 Broken / unreachable URLs

#19 · 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities · claim 6235616477 · "https://www.abacus.ch/cyberangriff"
  Lands on a password login form, not the notices. In the changed closing-notice sentence, Netzwoche (16 December) carries the ransomware, prevention and no-ransom facts but neither 'the same evening' nor 'the alarm in the night of Wednesday 2026-12-09'; both are unverifiable now. Fix: cut the two details (or date them as read on Abacus's page on 20 December) and move the other abacus.ch citations to Netzwoche where it carries the fact.
  class: date

### F3 Citation does not support the claim

#2 · 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay · claim 6b8bc21046 · "SP Page Builder 6.7.1 did not fix CVE-2026-65876, as its CVE record first said."
  Reads as 'the CVE record first said 6.7.1 did not fix it', the reverse of the page: 'the CVE record's original statement that 6.7.1 fixed it was wrong'. The same sentence is the updates[] record summary. Fix in both: 'SP Page Builder 6.7.1 did not fix CVE-2026-65876, although its CVE record first said it did.'
  class: fix

#9 · 2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass · claim 555370acad · "It closes CVE-2026-74253 but is affected by CVE-2026-102802, published on 2 November, and the later CVE-2026-129425."
  Drops who is affected. The page says CVE-2026-102802 'lets PHP in an article pulled in by Articles Anywhere run under the including article's trust' (CNA record: 'when used with Articles Anywhere extension < 20.1.1'); CVE-2026-129425 needs PHP inserted by another extension. Fix: 'is affected by two later flaws that run PHP inserted by companion extensions (CVE-2026-102802 with Articles Anywhere, CVE-2026-129425 with ReReplacer, Snippets or Users Anywhere)'.
  class: scope

#10 · 2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass · claim ace8a17b6e · "The discloser now says to run Sourcerer 18.0.0, and ReReplacer 16.4.0, Snippets 11.2.0 and Users Anywhere 3.1.0 where they are installed ([mySites.guru, 2026-08-17]"
  The advice is from the page's update of 23 November 2026, cited under its 17 August publication date with no revision named; a reader takes it for August advice. Fix: 'The page's update of 23 November 2026 says to run ...'.
  class: revision

#13 · 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication · claim c3a6c8109d · "An attacker who reaches an unpatched authentik server over the network can take over other users' active sessions."
  The advisory says 'could take over the sessions of other active users' (CVSS AC:H); the hedge is dropped to 'can'. Fix: 'could take over'.
  class: modality

#14 · 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication · claim f01b6b9e03 · "Anyone who reaches an unpatched authentik server can take over active sessions, with no workaround. Upgrade within days."
  Same escalation on the change line, the most read sentence: the advisory says 'could take over'. Fix: 'could take over'.
  class: modality

#16 · 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · claim 2be8d323ae · "Its notice of 2026-10-15 passes on the supplier's finding that personal data must be assumed to have left, as the NZZ quoted it ([NZZ, 2026-10-17]"
  The NZZ says the BPK 'bestätigte ... gegenüber der NZZ' and names no notice of 15 October; that fact is on the BPK page. Fix: add the [BPK, 2026-10-30] citation beside the NZZ one.
  class: attribution

### F4 Unsupported / hallucinated facts

#1 · 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay · claim 9f7175968d · "A further hole in the opt-in form's mail recipient check is fixed in 6.9.1, so that is the version to run"
  The cited page says the opt-in form kept the broken CAPTCHA line ('That captcha pattern had a longer life ... the opt-in form kept the same line until we reported it again in September, fixed in 6.9.1'); it is no recipient check. https://mysites.guru/blog/sp-page-builder-sql-injection-captcha-bypass-disclosure/ (fetched now) calls it a captcha bypass (CVE-2026-79700). Fix: 'A CAPTCHA bypass in the opt-in form, left in place by 6.7.1, is fixed in 6.9.1' (that page also lists an Author-level SQL injection fixed in 6.9.1, the stronger reason to run it).
  class: fix

#6 · 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader · claim 45c0c411b1 · "The sixth module installs persistence."
  Expel sends persistence second ('two more payloads: a persistence module and an interesting phishing module' right after the profiler) and the entry's own body lists it second; the sixth in both is the screen-streaming VNC module. Fix: delete the sentence.
  class: count

#7 · 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader · claim 5fdf2fb619 · "For the lock-screen module, the honest discriminator is that Windows never asks a user to re-authenticate through a newly launched application"
  This fire attached the Expel citation to the Triage paragraph; the page says nothing about how Windows asks for re-authentication or about the owning process. Fix: cut that clause and keep the missing blur, or use the page's own sign: the fake does not check the password, so 'the screen can be bypassed by entering anything'.
  class: scope

#18 · 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities · claim daf186e6fe · "Abacus's incident page now answers with a bot check."
  The page redirects to a password login ('Informationen zum aktuellen Cyberangriff auf die Abacus Research AG / Anmelden / Passwort:'); a verification interstitial showed on one of my fetches only. No cited page carries 'bot check'. It is also the record summary. Fix: 'is now behind a password login', or make the whole record internal.
  class: revision

### F8 Needs more research

#3 · 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay · "SP Page Builder 6.7.1 left an unauthenticated SQL injection open, reported as exploited; update to 6.9.1"
  The cited page's own 12 August box says 6.8.0 'also fixes a pre-authentication remote code execution flaw we reported on 27 July' and that 6.7.1 is affected; the entry never says so. The linked write-up https://mysites.guru/blog/sp-page-builder-pre-auth-rce-file-inclusion-disclosure/ (fetched now; CVE-2026-67285 9.2 and CVE-2026-67286, in no store entry, not in KEV) says to treat a site that ran a vulnerable version as potentially compromised and check for unexpected files and admin users. That changes the compromise check: actions[0] and the takeaway only reset passwords and rotate the secret. Name the RCE in the section and add the file and admin-user check to the action; the opt-in-form sentence can make room.
  class: fix

#4 · 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay · "**Triage:** the SQL injection produces web-server access-log entries that look entirely legitimate — a valid CSRF token, an ordinary Dynamic Content endpoint path"
  This fire made CVE-2026-65876 the exploited flaw, but the only Triage sign is for CVE-2026-65766 (Dynamic Content sort direction, with a token). The cited page says 65876 is the catid parameter of loadMoreArticles, read from the raw request body with no token, so the reader hunts the wrong endpoint. Add to the Triage line: requests to loadMoreArticles whose catid is not a list of integers, visible only where request bodies are logged.
  class: exploitation

#11 · 2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass · claim 5f49418252 · "Upgrade Sourcerer to 18.0.0 on every Joomla site, with ReReplacer 16.4.0, Snippets 11.2.0 and Users Anywhere 3.1.0 where installed"
  Omits Articles Anywhere 20.1.1. The cited page's 31 October update gives the safe floor as Sourcerer 17.0.1 'together with Articles Anywhere 20.1.1 if that is installed' (CVE-2026-102802). A site that updates the four named products can keep an old Articles Anywhere. Add 'Articles Anywhere 20.1.1 or later' to the action and the section.
  class: fix

#12 · 2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass · "treat any site that updated to 14.0.0, 14.0.1 or 15.0.0 between 17 and 26 August as having been exploitable"
  (pre-existing) No compromise check for an exploited flaw. The cited page says: 'Check the site for administrator accounts you did not create, and audit for files that changed when you were not deploying.' The action says to treat sites as exposed but not what to check.
  class: actions

### F11 Editorial / less-is-more flags

#5 · 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay · "Update every SP Page Builder instance to 6.9.1"
  (low confidence) Joomla 3 sites cannot install 6.9.1 per the September write-up (https://mysites.guru/blog/sp-page-builder-sql-injection-captcha-bypass-disclosure/: 'Sites still on Joomla 3 cannot install it'), which the entry does not cite; say what a Joomla 3 site does (migrate, or the vendor's 5.6.1-only patch).
  class: fix

#8 · 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader · "techniques: [..., T1059.001, ...]"
  (pre-existing) The page's main loader is Python that runs 'arbitrary Python code' from the C2; T1059.006 is unmapped.
  class: scope

#15 · 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication · "The priority is now high. ... authentik signs people in to other systems, so plan the upgrade for this week."
  Record-keeping narration in a reader section ('The priority is now high', also the whole record summary) and a relative date ('this week'). Fix: drop the first sentence, write 'upgrade within days', and give the record summary the section's content.
  class: date

#17 · 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · "The NZZ quoted that correctly."
  Comments on the entry's own earlier wording, changes nothing a reader does, and cites only the BPK page. Fix: delete.
  class: attribution

#20 · 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities · "## Improvement — 2026-12-27T15:10:03Z"
  The section only narrates a re-citation and repeats the closing notice already in the body; per the changelog contract it should be an internal record.
  class: revision

#22 · 2026-07-09/unc1151-ghostwriter-gmail-realtime-2fa-phishing · "for any staff whose Google/Gmail identity intersects public-administration, law-enforcement status"
  This fire's edit left a broken phrase. Fix: 'for any public-administration or law-enforcement staff who use Gmail or Google identities'.
  class: actions

#23 · 2026-07-09/unc1151-ghostwriter-gmail-realtime-2fa-phishing · "entities: ["campaign:frostyneighbor-2026-05-campaign"]"
  (pre-existing) The registry record is ESET's campaign against Ukrainian government bodies with PicassoLoader, not the Gmail phishing of Polish users; the entry belongs on actor:frostyneighbor.
  class: attribution

#24 · 2026-08-08/dprk-contagious-interview-blast-radius-flemish-government · "The advice to scope contractor access rests on the researcher's own remark about a couple of contractors ..., and an agency should count its employees' developer machines in the same review."
  Narrates the entry's own reasoning, and actions[0] does not carry the employee machines the sentence adds. Fix: cut the sentence and add 'and your own developers' machines' to the action.
  class: actions

#25 · 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule · "a process that has no business calling Graph connecting to it, not the destination"
  The edited Detection sentence is garbled ('the anchor is ... a process ... connecting to it'). Fix: 'look for a process with no reason to use Microsoft Graph connecting to it; the destination itself is legitimate'. The new section's MSRC citation also lacks its date (2026-08-11).
  class: actions

### F18 Action-item discipline

#21 · 2026-07-09/unc1151-ghostwriter-gmail-realtime-2fa-phishing · claim 112a6ac157 · "Search Google sign-in logs for a login from an unfamiliar network shortly after the user opened a page that imitates the Gmail login."
  An open-ended hunt that restates the takeaway's detection ('login from an unfamiliar ASN immediately after a user touches a flagged phishing URL'), with no baseline, and on logs an organisation does not hold for the personal Gmail accounts CERT Polska describes. Fix: drop the action; keep 'do not hunt by sender domain' in the section.
  class: actions

### Verdict

NEEDS_FIXES (truth: 11, editorial: 4, advisory: 10)

Coverage: no missed angle found in shard s8 (checks 19 and 20 belong to s1); the SP Page Builder pre-auth RCE CVE-2026-67285 is uncovered store-wide and is reported as F8 on the SP entry
Claims: 106 in scope, 106 with a verdict row (F18 1, F3 6, F4 4, ok 94, unreadable 1)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: fix
  entry: 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay
  claim_id: 9f7175968d
  url_or_quote: A further hole in the opt-in form's mail recipient check is fixed in 6.9.1, so that is the version to run
  summary: 'The cited page says the opt-in form kept the broken CAPTCHA line (''That captcha pattern had a longer life ... the opt-in form kept the same line until we reported it again in September, fixed in 6.9.1''); it is no recipient check. https://mysites.guru/blog/sp-page-builder-sql-injection-captcha-bypass-disclosure/ (fetched now) calls it a captcha bypass (CVE-2026-79700). Fix: ''A CAPTCHA bypass in the opt-in form, left in place by 6.7.1, is fixed in 6.9.1'' (that page also lists an Author-level SQL injection fixed in 6.9.1, the stronger reason to run it).'
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay
  claim_id: 6b8bc21046
  url_or_quote: SP Page Builder 6.7.1 did not fix CVE-2026-65876, as its CVE record first said.
  summary: 'Reads as ''the CVE record first said 6.7.1 did not fix it'', the reverse of the page: ''the CVE record''s original statement that 6.7.1 fixed it was wrong''. The same sentence is the updates[] record summary. Fix in both: ''SP Page Builder 6.7.1 did not fix CVE-2026-65876, although its CVE record first said it did.'''
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay
  url_or_quote: SP Page Builder 6.7.1 left an unauthenticated SQL injection open, reported as exploited; update to 6.9.1
  summary: 'The cited page''s own 12 August box says 6.8.0 ''also fixes a pre-authentication remote code execution flaw we reported on 27 July'' and that 6.7.1 is affected; the entry never says so. The linked write-up https://mysites.guru/blog/sp-page-builder-pre-auth-rce-file-inclusion-disclosure/ (fetched now; CVE-2026-67285 9.2 and CVE-2026-67286, in no store entry, not in KEV) says to treat a site that ran a vulnerable version as potentially compromised and check for unexpected files and admin users. That changes the compromise check: actions[0] and the takeaway only reset passwords and rotate the secret. Name the RCE in the section and add the file and admin-user check to the action; the opt-in-form sentence can make room.'
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay
  url_or_quote: '**Triage:** the SQL injection produces web-server access-log entries that look entirely legitimate — a valid CSRF token, an ordinary Dynamic Content endpoint path'
  summary: 'This fire made CVE-2026-65876 the exploited flaw, but the only Triage sign is for CVE-2026-65766 (Dynamic Content sort direction, with a token). The cited page says 65876 is the catid parameter of loadMoreArticles, read from the raw request body with no token, so the reader hunts the wrong endpoint. Add to the Triage line: requests to loadMoreArticles whose catid is not a list of integers, visible only where request bodies are logged.'
- code: F11
  category: editorial-advisory
  class: fix
  entry: 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay
  url_or_quote: Update every SP Page Builder instance to 6.9.1
  summary: '(low confidence) Joomla 3 sites cannot install 6.9.1 per the September write-up (https://mysites.guru/blog/sp-page-builder-sql-injection-captcha-bypass-disclosure/: ''Sites still on Joomla 3 cannot install it''), which the entry does not cite; say what a Joomla 3 site does (migrate, or the vendor''s 5.6.1-only patch).'
- code: F4
  category: hallucinated-fact
  class: count
  entry: 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader
  claim_id: 45c0c411b1
  url_or_quote: The sixth module installs persistence.
  summary: 'Expel sends persistence second (''two more payloads: a persistence module and an interesting phishing module'' right after the profiler) and the entry''s own body lists it second; the sixth in both is the screen-streaming VNC module. Fix: delete the sentence.'
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader
  claim_id: 5fdf2fb619
  url_or_quote: For the lock-screen module, the honest discriminator is that Windows never asks a user to re-authenticate through a newly launched application
  summary: 'This fire attached the Expel citation to the Triage paragraph; the page says nothing about how Windows asks for re-authentication or about the owning process. Fix: cut that clause and keep the missing blur, or use the page''s own sign: the fake does not check the password, so ''the screen can be bypassed by entering anything''.'
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader
  url_or_quote: 'techniques: [..., T1059.001, ...]'
  summary: (pre-existing) The page's main loader is Python that runs 'arbitrary Python code' from the C2; T1059.006 is unmapped.
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass
  claim_id: 555370acad
  url_or_quote: It closes CVE-2026-74253 but is affected by CVE-2026-102802, published on 2 November, and the later CVE-2026-129425.
  summary: 'Drops who is affected. The page says CVE-2026-102802 ''lets PHP in an article pulled in by Articles Anywhere run under the including article''s trust'' (CNA record: ''when used with Articles Anywhere extension < 20.1.1''); CVE-2026-129425 needs PHP inserted by another extension. Fix: ''is affected by two later flaws that run PHP inserted by companion extensions (CVE-2026-102802 with Articles Anywhere, CVE-2026-129425 with ReReplacer, Snippets or Users Anywhere)''.'
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass
  claim_id: ace8a17b6e
  url_or_quote: The discloser now says to run Sourcerer 18.0.0, and ReReplacer 16.4.0, Snippets 11.2.0 and Users Anywhere 3.1.0 where they are installed ([mySites.guru, 2026-08-17]
  summary: 'The advice is from the page''s update of 23 November 2026, cited under its 17 August publication date with no revision named; a reader takes it for August advice. Fix: ''The page''s update of 23 November 2026 says to run ...''.'
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass
  claim_id: 5f49418252
  url_or_quote: Upgrade Sourcerer to 18.0.0 on every Joomla site, with ReReplacer 16.4.0, Snippets 11.2.0 and Users Anywhere 3.1.0 where installed
  summary: Omits Articles Anywhere 20.1.1. The cited page's 31 October update gives the safe floor as Sourcerer 17.0.1 'together with Articles Anywhere 20.1.1 if that is installed' (CVE-2026-102802). A site that updates the four named products can keep an old Articles Anywhere. Add 'Articles Anywhere 20.1.1 or later' to the action and the section.
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass
  url_or_quote: treat any site that updated to 14.0.0, 14.0.1 or 15.0.0 between 17 and 26 August as having been exploitable
  summary: '(pre-existing) No compromise check for an exploited flaw. The cited page says: ''Check the site for administrator accounts you did not create, and audit for files that changed when you were not deploying.'' The action says to treat sites as exposed but not what to check.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication
  claim_id: c3a6c8109d
  url_or_quote: An attacker who reaches an unpatched authentik server over the network can take over other users' active sessions.
  summary: 'The advisory says ''could take over the sessions of other active users'' (CVSS AC:H); the hedge is dropped to ''can''. Fix: ''could take over''.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication
  claim_id: f01b6b9e03
  url_or_quote: Anyone who reaches an unpatched authentik server can take over active sessions, with no workaround. Upgrade within days.
  summary: 'Same escalation on the change line, the most read sentence: the advisory says ''could take over''. Fix: ''could take over''.'
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication
  url_or_quote: The priority is now high. ... authentik signs people in to other systems, so plan the upgrade for this week.
  summary: 'Record-keeping narration in a reader section (''The priority is now high'', also the whole record summary) and a relative date (''this week''). Fix: drop the first sentence, write ''upgrade within days'', and give the record summary the section''s content.'
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow
  claim_id: 2be8d323ae
  url_or_quote: Its notice of 2026-10-15 passes on the supplier's finding that personal data must be assumed to have left, as the NZZ quoted it ([NZZ, 2026-10-17]
  summary: 'The NZZ says the BPK ''bestätigte ... gegenüber der NZZ'' and names no notice of 15 October; that fact is on the BPK page. Fix: add the [BPK, 2026-10-30] citation beside the NZZ one.'
- code: F11
  category: editorial-advisory
  class: attribution
  entry: 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow
  url_or_quote: The NZZ quoted that correctly.
  summary: 'Comments on the entry''s own earlier wording, changes nothing a reader does, and cites only the BPK page. Fix: delete.'
- code: F4
  category: hallucinated-fact
  class: revision
  entry: 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities
  claim_id: daf186e6fe
  url_or_quote: Abacus's incident page now answers with a bot check.
  summary: 'The page redirects to a password login (''Informationen zum aktuellen Cyberangriff auf die Abacus Research AG / Anmelden / Passwort:''); a verification interstitial showed on one of my fetches only. No cited page carries ''bot check''. It is also the record summary. Fix: ''is now behind a password login'', or make the whole record internal.'
- code: F1
  category: broken-url
  class: date
  entry: 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities
  claim_id: '6235616477'
  url_or_quote: https://www.abacus.ch/cyberangriff
  summary: 'Lands on a password login form, not the notices. In the changed closing-notice sentence, Netzwoche (16 December) carries the ransomware, prevention and no-ransom facts but neither ''the same evening'' nor ''the alarm in the night of Wednesday 2026-12-09''; both are unverifiable now. Fix: cut the two details (or date them as read on Abacus''s page on 20 December) and move the other abacus.ch citations to Netzwoche where it carries the fact.'
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities
  url_or_quote: '## Improvement — 2026-12-27T15:10:03Z'
  summary: The section only narrates a re-citation and repeats the closing notice already in the body; per the changelog contract it should be an internal record.
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-07-09/unc1151-ghostwriter-gmail-realtime-2fa-phishing
  claim_id: 112a6ac157
  url_or_quote: Search Google sign-in logs for a login from an unfamiliar network shortly after the user opened a page that imitates the Gmail login.
  summary: 'An open-ended hunt that restates the takeaway''s detection (''login from an unfamiliar ASN immediately after a user touches a flagged phishing URL''), with no baseline, and on logs an organisation does not hold for the personal Gmail accounts CERT Polska describes. Fix: drop the action; keep ''do not hunt by sender domain'' in the section.'
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-07-09/unc1151-ghostwriter-gmail-realtime-2fa-phishing
  url_or_quote: for any staff whose Google/Gmail identity intersects public-administration, law-enforcement status
  summary: 'This fire''s edit left a broken phrase. Fix: ''for any public-administration or law-enforcement staff who use Gmail or Google identities''.'
- code: F11
  category: editorial-advisory
  class: attribution
  entry: 2026-07-09/unc1151-ghostwriter-gmail-realtime-2fa-phishing
  url_or_quote: 'entities: ["campaign:frostyneighbor-2026-05-campaign"]'
  summary: (pre-existing) The registry record is ESET's campaign against Ukrainian government bodies with PicassoLoader, not the Gmail phishing of Polish users; the entry belongs on actor:frostyneighbor.
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-08-08/dprk-contagious-interview-blast-radius-flemish-government
  url_or_quote: The advice to scope contractor access rests on the researcher's own remark about a couple of contractors ..., and an agency should count its employees' developer machines in the same review.
  summary: 'Narrates the entry''s own reasoning, and actions[0] does not carry the employee machines the sentence adds. Fix: cut the sentence and add ''and your own developers'' machines'' to the action.'
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule
  url_or_quote: a process that has no business calling Graph connecting to it, not the destination
  summary: 'The edited Detection sentence is garbled (''the anchor is ... a process ... connecting to it''). Fix: ''look for a process with no reason to use Microsoft Graph connecting to it; the destination itself is legitimate''. The new section''s MSRC citation also lacks its date (2026-08-11).'
```

## Retro

The costly reads were the follow-up posts that living vendor pages link from their dated update boxes (SP Page Builder, Sourcerer); they held the RCE, the captcha and the companion-extension facts.
The Abacus page is now login-gated; reading an archived copy was denied by the auto mode permission check, so claim 6235616477 stays unreadable and was not retried.
Cheaper next time: have the scope list each cited page's dated update boxes with the claims on that page.

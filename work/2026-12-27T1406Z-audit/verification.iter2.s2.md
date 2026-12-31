**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T07:50:48Z · ended_at=2026-12-31T08:05:13Z · duration_seconds=865

## Verification report: 2026-12-27T1406Z-audit (iter2.s2, role post-fix)

### Deltas

- 51 confirmed fixed (action now hunts managed endpoints and domain).
- 52 not fixed: the clause now says the latest Huntress update reports almost all cloud servers patched; that sentence is the 3 August update, not the latest (finding F3).
- 53, 54, 55 confirmed fixed (Censys wording restored for CVE-2025-41450, sentences rewritten as facts).
- 66 partly fixed: the summary covers the domain account but still omits the PhantomKiller correction (F11).
- 67 declined as pre-existing; unchanged.
- 69 confirmed fixed.
- 115 confirmed fixed (date restored).
- 118, 119, 120 confirmed fixed (one confirmed case, relay sentence removed, caller-ID spoofing separated).
- 176, 177, 178 confirmed fixed.
- 179 applied but the sign it added sits beside a query-string discriminator the cited page contradicts (F3).
- 180 partly fixed: the Joomla 3 limit is stated but the separate 5.6.1-only patch and the lack of a fix for other versions are not (F8).
- 184, 185, 186 confirmed fixed.
- 187 applied but the compromise check is bound to the wrong set of sites (F18).

### F3 Citation does not support the claim

#1 · 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited · claim 1e17f918b4 · "while the latest update of Huntress's own post says almost all cloud-hosted servers are patched"
  https://www.huntress.com/blog/n-able-vulnerability-exploitation: 'almost all of the cloud-hosted servers are now patched' stands in the 'Update: 8/3/26 @ 2:15 PM ET' block, not in the latest one; the page carries later updates of 8/6, 9/5 and 9/6 (the 9/6 one opens on a new zero-day, CVE-2026-86218, and Hotfix 4). 'patched' on 3 August also meant Hotfix 1 (2026.3.1.7), which this entry says does not close the flaw. Fix: 'Huntress's update of 3 August said almost all cloud-hosted servers had applied the first hotfix', or cut the clause.
  class: date

#2 · 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay · claim 8f6cf780c6 · "long or syntactically complex query-string values on that endpoint"
  https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/ says the Dynamic Content sort direction is taken 'raw from the request body', and that the loadMoreArticles endpoint takes its parameters 'straight out of the raw request body'. Nothing is in the query string, and access logs do not record POST bodies, so the sort-direction and catid discriminators cannot be run from the access logs the Triage line names. Fix: say the parameters are in the request body and need body logging or a WAF log, drop 'query-string', and keep the request-burst sign as the access-log one.

#15 · 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code · claim 0f6176d85e · "CVE-2026-148717, where the Extension Repository Application is installed"
  (low confidence) https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-r68m-9j4f-xcvp: affected 'When the Extension Repository Application and Extension Repository Server are installed (they are not by default)'. The section drops the Server condition that the cves[] row keeps; I cannot confirm the two can be installed separately. Fix: add 'and Server'.
  class: scope

### F8 Needs more research

#3 · 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay · "Update every SP Page Builder instance to 6.9.1"
  https://mysites.guru/blog/sp-page-builder-sql-injection-captcha-bypass-disclosure/: Joomla 3 sites 'cannot install it and need the separate patch'; the Joomla 3 Security Patch (1.0.3, 30 September) 'will not run on anything except SP Page Builder 5.6.1 exactly', and 'For the other 97%, this patch will not install, and neither will 6.9.1'. The action cannot be carried out on Joomla 3 and the section only says 'Joomla 3 sites cannot install it'. Fix (section sentence): 'Joomla 3 sites need the separate Joomla 3 patch, which installs only over 5.6.1; on any other version there is no fix, so migrate or remove the extension', citing the same page.
  class: actions

#4 · 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited · "Upgrade every self-hosted N-able N-central server to 2026.3.1.10 (Hotfix 2) or later"
  The entry is critical and its cited Huntress page (update of 9/6) says 'N-central On-Premises Environments: Upgrade to 2026.3 HF4 immediately' for the pre-authentication RCE CVE-2026-86218; entry 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain asks for build 2026.3.1.14 even on HF3. A reader who stops at .10, as the immediate action and action allow, stays exposed, and references[] is empty. Fix: target the current release, at least 2026.3.1.14 (HF4), in action and immediate_action, and add the 09-07 entry to references[].
  class: version

#10 · 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · "It asks them to limit direct internet access to the controller, and to take DMZ appliances and agent addresses off the internet or put an inspecting proxy in front of them"
  https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/ also lists 'Restrict WebUI and SSH access to trusted IP ranges'. The correction replaced the takeaway 'shut the console off from networks that untrusted hosts reach' with the narrower 'limit direct internet access to the controller', and neither takeaway, section nor action now asks to restrict WebUI and SSH, so a reader can leave the admin interface open to untrusted networks. The page also conditions the DMZ advice on 'Where agents must connect from the internet'. Fix: add 'restrict WebUI and SSH access to trusted IP ranges' to the takeaway and action.
  class: scope

#12 · 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code · "Two more need the later 17.10.10 or 18.4.1 on the newer branches: CVE-2026-148717"
  https://security-hub.ncsc.admin.ch/#/posts/13402 lists a fourth guest RCE, 'CVE-2026-151563 CVSS4.0: 9.3 (CRITICAL) - Guest RCE via unescaped width parameter in ConfluenceFloat macro', which the entry omits. It is in the XWiki Pro Macros extension (not bundled, affected from 1.23.2, fixed 1.31.3: https://github.com/xwikisas/xwiki-pro-macros/security/advisories/GHSA-2m38-cvpc-75xg), so the platform upgrade the action asks for leaves it open. Fix: add one sentence 'Sites with XWiki Pro Macros also need 1.31.3 (CVE-2026-151563)'.
  class: version

#14 · 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code · "A proof of concept exists for another flaw that lets guests run code in a standard setup, CVE-2026-152679 (CVSS 9.3)."
  The record summary states only the first paragraph of its section. The second raises the fix floor for CVE-2026-148717 and CVE-2026-149710 to 17.10.10 or 18.4.1, while the update record of the same day told readers 17.10.9 and 18.4.0, so a team that applied those is not told it is still exposed. Fix: add 'Two more conditional guest flaws need 17.10.10 or 18.4.1.' to the summary.
  class: version

#16 · 2026-07-10/helix-data-extortion-devicecode-vishing-sharepoint-exfil · "Not every Helix case has a confirmed phone call."
  (pre-existing) ReliaQuest's page carries an 'Updated July 10, 2026' note: a second, separately compromised account is used solely to post the extortion message in Teams and email, with no exfiltration activity, so defenders must hunt exfiltration across all accounts, widen the window by one to two months and review non-interactive sign-in logs. The entry has none of this, which changes the scope of a response.

### F9 Surface contradiction

#13 · 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code · "By default, unauthenticated visitors can run code on XWiki through WikiManager.CreateWiki and two further flaws"
  This run's section adds CVE-2026-152679, another flaw that lets guests run code 'in a standard setup' (NCSC: the WikiManager application is 'included by default'), so the summary's count of two further default flaws is superseded. Fix: 'and three further flaws'.
  class: count

### F11 Editorial / less-is-more flags

#5 · 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited · "Build 2026.3.1.7 does not close this flaw for good: N-able requires Hotfix 2, build 2026.3.1.10. Sophos does not say that the new domain account was created on the N-central server."
  The record summary still omits the section's other correction, the PhantomKiller description from Sophos (partial remediation of iteration 1 finding 66). Fix: add one sentence.

#7 · 2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass · "two later flaws run PHP that companion extensions insert: CVE-2026-102802 with Articles Anywhere, and CVE-2026-129425"
  This run added both CVE ids to the body, but cves[] lists neither, so the CVE index does not resolve them to this entry (coverage_lookup prints 'names it in its text without listing it'). Fix: add both rows or say why they are left out.

#9 · 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse · "Self-registered Okta accounts are not suspect in themselves where an organisation offers self-registration."
  The change repairs an instruction that was wrong (removing self-created accounts nobody provisioned would delete legitimate self-registrations): that is a correction, not an 'improvement'. Fix: file the record and heading as a correction.

#11 · 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical · "Trellix does not ask customers to cut the console off from every untrusted network."
  The record summary gives only the denial, not what Trellix does ask, so the brief's changelog line tells a reader what not to do and nothing to do instead. Fix: add the limit-internet-access and restrict-WebUI/SSH sentence.

#17 · 2026-07-10/helix-data-extortion-devicecode-vishing-sharepoint-exfil · "was covered earlier today in the Huntress Railway/LSHIY analysis (see references)"
  (pre-existing) Relative date and composition pointer in reader-facing text. Fix: name the analysis without 'earlier today' and 'see references'.

### F18 Action-item discipline

#6 · 2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass · claim cb553e2f42 · "treat any site that updated to 14.0.0, 14.0.1 or 15.0.0 between 17 and 26 August as having been exploitable the entire window"
  The compromise check is bound to sites that updated to 14.x or 15.0.0 in that window only. https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/ says 'Because this one was exploited before a working fix existed, updating is not the whole job. Check the site for administrator accounts you did not create, and audit for files that changed when you were not deploying', which covers every site that ran an affected build, including 13.x sites never updated or updated late. Fix: apply the check to every site that ran a version below 16.0.0, and keep the 17 to 26 August sentence as a note that a 'clean' report from that window is not evidence.
  class: actions

#8 · 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse · claim 3c0635ab34 · "disable those that show the reported pattern: a quick Okta Verify enrollment, then single sign-on attempts"
  https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/: the attacker created five accounts, enrolled Okta Verify on three of them and signed in with one. The criterion as written disables at most the accounts that enrolled and then signed in, and leaves the other attacker accounts live. Fix: 'and disable those that show that pattern or were created from the Storm-0940 addresses Expel lists' (no address quoted).
  class: actions

### Verdict

NEEDS_FIXES (truth: 2, editorial: 8, advisory: 7)

Coverage: no missed angle found (the unlisted XWiki Pro Macros flaw is filed as F8)
Claims: 100 in scope, 100 with a verdict row (F18 2, F3 3, ok 95)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited
  claim_id: 1e17f918b4
  url_or_quote: while the latest update of Huntress's own post says almost all cloud-hosted servers are patched
  summary: 'https://www.huntress.com/blog/n-able-vulnerability-exploitation: ''almost all of the cloud-hosted servers are now patched'' stands in the ''Update: 8/3/26 @ 2:15 PM ET'' block, not in the latest one; the page carries later updates of 8/6, 9/5 and 9/6 (the 9/6 one opens on a new zero-day, CVE-2026-86218, and Hotfix 4). ''patched'' on 3 August also meant Hotfix 1 (2026.3.1.7), which this entry says does not close the flaw. Fix: ''Huntress''s update of 3 August said almost all cloud-hosted servers had applied the first hotfix'', or cut the clause.'
- code: F3
  category: claim-not-supported
  entry: 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay
  claim_id: 8f6cf780c6
  url_or_quote: long or syntactically complex query-string values on that endpoint
  summary: 'https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/ says the Dynamic Content sort direction is taken ''raw from the request body'', and that the loadMoreArticles endpoint takes its parameters ''straight out of the raw request body''. Nothing is in the query string, and access logs do not record POST bodies, so the sort-direction and catid discriminators cannot be run from the access logs the Triage line names. Fix: say the parameters are in the request body and need body logging or a WAF log, drop ''query-string'', and keep the request-burst sign as the access-log one.'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay
  url_or_quote: Update every SP Page Builder instance to 6.9.1
  summary: 'https://mysites.guru/blog/sp-page-builder-sql-injection-captcha-bypass-disclosure/: Joomla 3 sites ''cannot install it and need the separate patch''; the Joomla 3 Security Patch (1.0.3, 30 September) ''will not run on anything except SP Page Builder 5.6.1 exactly'', and ''For the other 97%, this patch will not install, and neither will 6.9.1''. The action cannot be carried out on Joomla 3 and the section only says ''Joomla 3 sites cannot install it''. Fix (section sentence): ''Joomla 3 sites need the separate Joomla 3 patch, which installs only over 5.6.1; on any other version there is no fix, so migrate or remove the extension'', citing the same page.'
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited
  url_or_quote: Upgrade every self-hosted N-able N-central server to 2026.3.1.10 (Hotfix 2) or later
  summary: 'The entry is critical and its cited Huntress page (update of 9/6) says ''N-central On-Premises Environments: Upgrade to 2026.3 HF4 immediately'' for the pre-authentication RCE CVE-2026-86218; entry 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain asks for build 2026.3.1.14 even on HF3. A reader who stops at .10, as the immediate action and action allow, stays exposed, and references[] is empty. Fix: target the current release, at least 2026.3.1.14 (HF4), in action and immediate_action, and add the 09-07 entry to references[].'
- code: F11
  category: editorial-advisory
  entry: 2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited
  url_or_quote: 'Build 2026.3.1.7 does not close this flaw for good: N-able requires Hotfix 2, build 2026.3.1.10. Sophos does not say that the new domain account was created on the N-central server.'
  summary: 'The record summary still omits the section''s other correction, the PhantomKiller description from Sophos (partial remediation of iteration 1 finding 66). Fix: add one sentence.'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass
  claim_id: cb553e2f42
  url_or_quote: treat any site that updated to 14.0.0, 14.0.1 or 15.0.0 between 17 and 26 August as having been exploitable the entire window
  summary: 'The compromise check is bound to sites that updated to 14.x or 15.0.0 in that window only. https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/ says ''Because this one was exploited before a working fix existed, updating is not the whole job. Check the site for administrator accounts you did not create, and audit for files that changed when you were not deploying'', which covers every site that ran an affected build, including 13.x sites never updated or updated late. Fix: apply the check to every site that ran a version below 16.0.0, and keep the 17 to 26 August sentence as a note that a ''clean'' report from that window is not evidence.'
- code: F11
  category: editorial-advisory
  entry: 2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass
  url_or_quote: 'two later flaws run PHP that companion extensions insert: CVE-2026-102802 with Articles Anywhere, and CVE-2026-129425'
  summary: 'This run added both CVE ids to the body, but cves[] lists neither, so the CVE index does not resolve them to this entry (coverage_lookup prints ''names it in its text without listing it''). Fix: add both rows or say why they are left out.'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  claim_id: 3c0635ab34
  url_or_quote: 'disable those that show the reported pattern: a quick Okta Verify enrollment, then single sign-on attempts'
  summary: 'https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/: the attacker created five accounts, enrolled Okta Verify on three of them and signed in with one. The criterion as written disables at most the accounts that enrolled and then signed in, and leaves the other attacker accounts live. Fix: ''and disable those that show that pattern or were created from the Storm-0940 addresses Expel lists'' (no address quoted).'
- code: F11
  category: editorial-advisory
  entry: 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  url_or_quote: Self-registered Okta accounts are not suspect in themselves where an organisation offers self-registration.
  summary: 'The change repairs an instruction that was wrong (removing self-created accounts nobody provisioned would delete legitimate self-registrations): that is a correction, not an ''improvement''. Fix: file the record and heading as a correction.'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical
  url_or_quote: It asks them to limit direct internet access to the controller, and to take DMZ appliances and agent addresses off the internet or put an inspecting proxy in front of them
  summary: 'https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/ also lists ''Restrict WebUI and SSH access to trusted IP ranges''. The correction replaced the takeaway ''shut the console off from networks that untrusted hosts reach'' with the narrower ''limit direct internet access to the controller'', and neither takeaway, section nor action now asks to restrict WebUI and SSH, so a reader can leave the admin interface open to untrusted networks. The page also conditions the DMZ advice on ''Where agents must connect from the internet''. Fix: add ''restrict WebUI and SSH access to trusted IP ranges'' to the takeaway and action.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical
  url_or_quote: Trellix does not ask customers to cut the console off from every untrusted network.
  summary: 'The record summary gives only the denial, not what Trellix does ask, so the brief''s changelog line tells a reader what not to do and nothing to do instead. Fix: add the limit-internet-access and restrict-WebUI/SSH sentence.'
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code
  url_or_quote: 'Two more need the later 17.10.10 or 18.4.1 on the newer branches: CVE-2026-148717'
  summary: 'https://security-hub.ncsc.admin.ch/#/posts/13402 lists a fourth guest RCE, ''CVE-2026-151563 CVSS4.0: 9.3 (CRITICAL) - Guest RCE via unescaped width parameter in ConfluenceFloat macro'', which the entry omits. It is in the XWiki Pro Macros extension (not bundled, affected from 1.23.2, fixed 1.31.3: https://github.com/xwikisas/xwiki-pro-macros/security/advisories/GHSA-2m38-cvpc-75xg), so the platform upgrade the action asks for leaves it open. Fix: add one sentence ''Sites with XWiki Pro Macros also need 1.31.3 (CVE-2026-151563)''.'
- code: F9
  category: surface-contradiction
  class: count
  entry: 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code
  url_or_quote: By default, unauthenticated visitors can run code on XWiki through WikiManager.CreateWiki and two further flaws
  summary: 'This run''s section adds CVE-2026-152679, another flaw that lets guests run code ''in a standard setup'' (NCSC: the WikiManager application is ''included by default''), so the summary''s count of two further default flaws is superseded. Fix: ''and three further flaws''.'
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code
  url_or_quote: A proof of concept exists for another flaw that lets guests run code in a standard setup, CVE-2026-152679 (CVSS 9.3).
  summary: 'The record summary states only the first paragraph of its section. The second raises the fix floor for CVE-2026-148717 and CVE-2026-149710 to 17.10.10 or 18.4.1, while the update record of the same day told readers 17.10.9 and 18.4.0, so a team that applied those is not told it is still exposed. Fix: add ''Two more conditional guest flaws need 17.10.10 or 18.4.1.'' to the summary.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code
  claim_id: 0f6176d85e
  url_or_quote: CVE-2026-148717, where the Extension Repository Application is installed
  summary: '(low confidence) https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-r68m-9j4f-xcvp: affected ''When the Extension Repository Application and Extension Repository Server are installed (they are not by default)''. The section drops the Server condition that the cves[] row keeps; I cannot confirm the two can be installed separately. Fix: add ''and Server''.'
- code: F8
  category: needs-more-research
  entry: 2026-07-10/helix-data-extortion-devicecode-vishing-sharepoint-exfil
  url_or_quote: Not every Helix case has a confirmed phone call.
  summary: '(pre-existing) ReliaQuest''s page carries an ''Updated July 10, 2026'' note: a second, separately compromised account is used solely to post the extortion message in Teams and email, with no exfiltration activity, so defenders must hunt exfiltration across all accounts, widen the window by one to two months and review non-interactive sign-in logs. The entry has none of this, which changes the scope of a response.'
- code: F11
  category: editorial-advisory
  entry: 2026-07-10/helix-data-extortion-devicecode-vishing-sharepoint-exfil
  url_or_quote: was covered earlier today in the Huntress Railway/LSHIY analysis (see references)
  summary: '(pre-existing) Relative date and composition pointer in reader-facing text. Fix: name the analysis without ''earlier today'' and ''see references''.'
```

## Retro

The scope rows for cves[] carried only the first matching window, so affected-range rows needed a second grep of the version table.
The brief listed nine updated entries but claims of three more (authentik, ARTEX, Trellix) were in scope, so their diffs had to be run by hand; listing them would save calls.
none other

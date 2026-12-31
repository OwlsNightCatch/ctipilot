import yaml, re
p='verification.iter2.s2.claims.yaml'
s=open(p).read()
s=s.replace('  - {claim_id: "8f6cf780c6", verdict: F4,','  - {claim_id: "8f6cf780c6", verdict: F3,')
open(p,'w').write(s)

H='2026-07-10/helix-data-extortion-devicecode-vishing-sharepoint-exfil'
SP='2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay'
NC='2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited'
SR='2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass'
AR='2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse'
TR='2026-12-16/trellix-hx-console-10-0-5-three-unauthenticated-critical'
XW='2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code'

def f(code,cat,entry,quote,summary,claim=None,cls=None):
    d={'code':code,'category':cat}
    if cls: d['class']=cls
    d['entry']=entry
    if claim: d['claim_id']=claim
    d['url_or_quote']=quote
    d['summary']=summary
    return d

F=[
 f('F3','claim-not-supported',NC,
   "while the latest update of Huntress's own post says almost all cloud-hosted servers are patched",
   "https://www.huntress.com/blog/n-able-vulnerability-exploitation: 'almost all of the cloud-hosted servers are now patched' stands in the 'Update: 8/3/26 @ 2:15 PM ET' block, not in the latest one; the page carries later updates of 8/6, 9/5 and 9/6 (the 9/6 one opens on a new zero-day, CVE-2026-86218, and Hotfix 4). 'patched' on 3 August also meant Hotfix 1 (2026.3.1.7), which this entry says does not close the flaw. Fix: 'Huntress's update of 3 August said almost all cloud-hosted servers had applied the first hotfix', or cut the clause.",
   claim='1e17f918b4', cls='date'),
 f('F3','claim-not-supported',SP,
   "long or syntactically complex query-string values on that endpoint",
   "https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/ says the Dynamic Content sort direction is taken 'raw from the request body', and that the loadMoreArticles endpoint takes its parameters 'straight out of the raw request body'. Nothing is in the query string, and access logs do not record POST bodies, so the sort-direction and catid discriminators cannot be run from the access logs the Triage line names. Fix: say the parameters are in the request body and need body logging or a WAF log, drop 'query-string', and keep the request-burst sign as the access-log one.",
   claim='8f6cf780c6'),
 f('F8','needs-more-research',SP,
   "Update every SP Page Builder instance to 6.9.1",
   "https://mysites.guru/blog/sp-page-builder-sql-injection-captcha-bypass-disclosure/: Joomla 3 sites 'cannot install it and need the separate patch'; the Joomla 3 Security Patch (1.0.3, 30 September) 'will not run on anything except SP Page Builder 5.6.1 exactly', and 'For the other 97%, this patch will not install, and neither will 6.9.1'. The action cannot be carried out on Joomla 3 and the section only says 'Joomla 3 sites cannot install it'. Fix (section sentence): 'Joomla 3 sites need the separate Joomla 3 patch, which installs only over 5.6.1; on any other version there is no fix, so migrate or remove the extension', citing the same page.",
   cls='actions'),
 f('F8','needs-more-research',NC,
   "Upgrade every self-hosted N-able N-central server to 2026.3.1.10 (Hotfix 2) or later",
   "The entry is critical and its cited Huntress page (update of 9/6) says 'N-central On-Premises Environments: Upgrade to 2026.3 HF4 immediately' for the pre-authentication RCE CVE-2026-86218; entry 2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain asks for build 2026.3.1.14 even on HF3. A reader who stops at .10 as the title, action and immediate action allow stays exposed, and references[] is empty. Fix: target the current release, at least 2026.3.1.14 (HF4), in action and immediate_action, and add the 09-07 entry to references[].",
   cls='version'),
 f('F11','editorial-advisory',NC,
   "Build 2026.3.1.7 does not close this flaw for good: N-able requires Hotfix 2, build 2026.3.1.10. Sophos does not say that the new domain account was created on the N-central server.",
   "The record summary still omits the section's other correction, the PhantomKiller description from Sophos (partial remediation of iteration 1 finding 66). Fix: add one sentence."),
 f('F18','action-item-discipline',SR,
   "treat any site that updated to 14.0.0, 14.0.1 or 15.0.0 between 17 and 26 August as having been exploitable the entire window",
   "The compromise check is bound to sites that updated to 14.x or 15.0.0 in that window only. https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/ says 'Because this one was exploited before a working fix existed, updating is not the whole job. Check the site for administrator accounts you did not create, and audit for files that changed when you were not deploying', which covers every site that ran an affected build, including 13.x sites never updated or updated late. Fix: apply the check to every site that ran a version below 16.0.0, and keep the 17 to 26 August sentence as a note that a 'clean' report from that window is not evidence.",
   claim='cb553e2f42', cls='actions'),
 f('F11','editorial-advisory',SR,
   "two later flaws run PHP that companion extensions insert: CVE-2026-102802 with Articles Anywhere, and CVE-2026-129425",
   "This run added both CVE ids to headline text, body and action, but cves[] lists neither, so the CVE index does not resolve them to this entry (coverage_lookup prints 'names it in its text without listing it'). Fix: add both rows or say why they are left out."),
 f('F18','action-item-discipline',AR,
   "disable those that show the reported pattern: a quick Okta Verify enrollment, then single sign-on attempts",
   "https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/: the attacker created five accounts, enrolled Okta Verify on three of them and signed in with one. The criterion as written disables at most the accounts that enrolled and then signed in, and leaves the other attacker accounts live. Fix: 'and disable those that show that pattern or were created from the Storm-0940 addresses Expel lists' (no address quoted).",
   claim='3c0635ab34', cls='actions'),
 f('F11','editorial-advisory',AR,
   "Self-registered Okta accounts are not suspect in themselves where an organisation offers self-registration.",
   "The change repairs an instruction that was wrong (removing self-created accounts nobody provisioned would delete legitimate self-registrations): that is a correction, not an 'improvement'. Fix: file the record and heading as a correction."),
 f('F8','needs-more-research',TR,
   "It asks them to limit direct internet access to the controller, and to take DMZ appliances and agent addresses off the internet or put an inspecting proxy in front of them",
   "https://www.trellix.com/trust/security-update-for-trellix-hx-appliances/ also lists 'Restrict WebUI and SSH access to trusted IP ranges'. The correction replaced the takeaway 'shut the console off from networks that untrusted hosts reach' with the narrower 'limit direct internet access to the controller', and neither takeaway, section nor action now asks to restrict WebUI and SSH, so a reader can leave the admin interface open to untrusted networks. The page also conditions the DMZ advice on 'Where agents must connect from the internet'. Fix: add 'restrict WebUI and SSH access to trusted IP ranges' to the takeaway and action.",
   cls='scope'),
 f('F11','editorial-advisory',TR,
   "Trellix does not ask customers to cut the console off from every untrusted network.",
   "The record summary gives only the denial, not what Trellix does ask, so the brief's changelog line tells a reader what not to do and nothing to do instead. Fix: add the limit-internet-access and restrict-WebUI/SSH sentence."),
 f('F8','needs-more-research',XW,
   "Two more need the later 17.10.10 or 18.4.1 on the newer branches: CVE-2026-148717",
   "https://security-hub.ncsc.admin.ch/#/posts/13402 lists a fourth guest RCE, 'CVE-2026-151563 CVSS4.0: 9.3 (CRITICAL) - Guest RCE via unescaped width parameter in ConfluenceFloat macro', which the entry omits. It is in the XWiki Pro Macros extension (not bundled, affected from 1.23.2, fixed 1.31.3: https://github.com/xwikisas/xwiki-pro-macros/security/advisories/GHSA-2m38-cvpc-75xg), so the platform upgrade the action asks for leaves it open. Fix: add one sentence 'Sites with XWiki Pro Macros also need 1.31.3 (CVE-2026-151563)'.",
   cls='version'),
 f('F9','surface-contradiction',XW,
   "By default, unauthenticated visitors can run code on XWiki through WikiManager.CreateWiki and two further flaws",
   "This run's section adds CVE-2026-152679, another flaw that lets guests run code 'in a standard setup' (NCSC: the WikiManager application is 'included by default'), so the summary's count of two further default flaws is superseded. Fix: 'and three further flaws'.",
   cls='count'),
 f('F8','needs-more-research',XW,
   "A proof of concept exists for another flaw that lets guests run code in a standard setup, CVE-2026-152679 (CVSS 9.3).",
   "The record summary states only the first paragraph of its section. The second raises the fix floor for CVE-2026-148717 and CVE-2026-149710 to 17.10.10 or 18.4.1, while the update record of the same day told readers 17.10.9 and 18.4.0, so a team that applied those is not told it is still exposed. Fix: add 'Two more conditional guest flaws need 17.10.10 or 18.4.1.' to the summary.",
   cls='version'),
 f('F3','claim-not-supported',XW,
   "CVE-2026-148717, where the Extension Repository Application is installed",
   "(low confidence) https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-r68m-9j4f-xcvp: affected 'When the Extension Repository Application and Extension Repository Server are installed (they are not by default)'. The section drops the Server condition that the cves[] row keeps; I cannot confirm the two can be installed separately. Fix: add 'and Server'.",
   claim='0f6176d85e', cls='scope'),
 f('F8','needs-more-research',H,
   "Not every Helix case has a confirmed phone call.",
   "(pre-existing) ReliaQuest's page carries an 'Updated July 10, 2026' note: a second, separately compromised account is used solely to post the extortion message in Teams and email, with no exfiltration activity, so defenders must hunt exfiltration across all accounts, widen the window by one to two months and review non-interactive sign-in logs. The entry has none of this, which changes the scope of a response."),
 f('F11','editorial-advisory',H,
   "was covered earlier today in the Huntress Railway/LSHIY analysis (see references)",
   "(pre-existing) Relative date and composition pointer in reader-facing text. Fix: name the analysis without 'earlier today' and 'see references'."),
]
yaml.safe_dump(F, open('verification.iter2.s2.findings.yaml','w'), allow_unicode=True, sort_keys=False, width=1000)

claims=yaml.safe_load(open(p))['claims']
urls={c.get('source_url') for c in claims if c.get('source_url')}
notes={
 'model':'Sonnet 5.6 (`claude-sonnet-5-6`)',
 'deltas':[
  '51 confirmed fixed (action now hunts managed endpoints and domain).',
  '52 not fixed: the clause now says the latest Huntress update reports almost all cloud servers patched; that sentence is the 3 August update, not the latest (finding F3).',
  '53, 54, 55 confirmed fixed (Censys wording restored for CVE-2025-41450, sentences rewritten as facts).',
  '66 partly fixed: the summary covers the domain account but still omits the PhantomKiller correction (F11).',
  '67 declined as pre-existing; unchanged.',
  '69 confirmed fixed.',
  '115 confirmed fixed (date restored).',
  '118, 119, 120 confirmed fixed (one confirmed case, relay sentence removed, caller-ID spoofing separated).',
  '176, 177, 178 confirmed fixed.',
  '179 applied but the sign it added sits beside a query-string discriminator the cited page contradicts (F3).',
  '180 partly fixed: the Joomla 3 limit is stated but the separate 5.6.1-only patch and the lack of a fix for other versions are not (F8).',
  '184, 185, 186 confirmed fixed.',
  '187 applied but the compromise check is bound to the wrong set of sites (F18).'],
 'coverage':'no missed angle found (the unlisted XWiki Pro Macros flaw is filed as F8)',
 'retro':[
  'The scope rows for cves[] carried only the first matching window, so affected-range rows needed a second grep of the version table.',
  'The brief listed nine updated entries but claims of three more (authentik, ARTEX, Trellix) were in scope, so their diffs had to be run by hand; listing them would save calls.',
  'none other'],
 'telemetry':'webfetch_calls=1 websearch_calls=0 urls_checked=%d' % len(urls),
}
yaml.safe_dump(notes, open('verification.iter2.s2.notes.yaml','w'), allow_unicode=True, sort_keys=False, width=1000)
print('findings',len(F))

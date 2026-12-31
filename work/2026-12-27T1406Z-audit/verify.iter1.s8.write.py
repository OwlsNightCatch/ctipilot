import yaml
D='/home/user/ctipilot/work/2026-12-27T1406Z-audit/'
SP='https://mysites.guru/blog/sp-page-builder-sql-injection-mail-relay-disclosure/'
CAP='https://mysites.guru/blog/sp-page-builder-sql-injection-captcha-bypass-disclosure/'
EX='https://expel.com/blog/synkloader-when-you-throw-in-everything-but-the-kitchen-sink/'
WI='https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/'
CP='https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/'
MS='https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-68820'
CE='https://cert.pl/en/posts/2026/06/UNC1151-gmail-campaign/'
SC='https://mysites.guru/blog/sourcerer-14-unverified-content-php-execution/'
AK='https://github.com/goauthentik/authentik/security/advisories/GHSA-hp5v-fgcf-jhrh'
NZ='https://www.nzz.ch/wirtschaft/immer-mehr-betroffene-pensionskassen-die-daten-von-ueber-100-000-versicherten-koennten-nun-bei-cyberkriminellen-sein-ld.10035090'
BP='https://bpk.ch/hauptnavigation/cybervorfall/cybervorfall-bei-pk-softech-ag'
NW='https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff'
AB='https://www.abacus.ch/cyberangriff'
CS='https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/'
R=[
# SP Page Builder
('ccd7de7f01','ok',SP,"CVE-2026-65876), the fifth issue, is the exception. It affects 6.7.1 as well, and is fixed in 6.8.0."),
('9246198986','ok',SP,"Since then we have reported five more issues, fixed in 6.9.1, which is the version to be on today."),
('e97dd557e8','ok',SP,"All four have now published with full descriptions, three of them with CNA scores"),
('6feb4e6a4d','ok',SP,"mySites.guru found four further vulnerabilities, and reported them to JoomShaper before disclosing anything publicly."),
('d057f74c9c','ok',SP,"If a vulnerable version was ever live, treat the database as potentially copied, rotate the Joomla secret and any stored API keys"),
('9bd871f4cb','ok',SP,"is still unpatched in 6.7.1, and is reported to be under active exploitation. It is an unauthenticated SQL injection through the catid parameter"),
('8700bd0614','ok',SP,"the CVE record's original statement that 6.7.1 fixed it was wrong; the record now lists 6.8.0 as the fix."),
('5ded9cc686','ok',SP,"The root cause here is a design decision rather than a slip."),
('63f51c1eff','ok',SP,"The contact-form addons protected the recipient address with a secret that was hardcoded identically into every copy of the extension."),
('c2b482fa85','ok',SP,"send email to any recipient, with a spoofed sender, from the site's own domain and mail server. That is a spam and phishing platform"),
('4eb89d36aa','ok',SP,"Authenticated SQL injection in the media manager | 8.2 High | ... Authenticated arbitrary file delete | 8.3 High"),
('2f79e0d222','ok',SP,"The endpoint takes its parameters straight out of the raw request body with no login, no permission check and no CSRF token of any kind"),
('fd68ef0252','ok',SP,"JoomShaper downloads - the vendor's download page, currently offering 6.9.1."),
('79c40dcf48','ok',SP,"A database read leaves your site looking untouched: no file changes, no new admin user, nothing for an integrity scanner to catch."),
('02995e6904','ok',SP,"Fixed in 6.8.0, released 12 August 2026"),
('9f7175968d','F4',CAP,"In the opt-in form, that check read [the question captcha] ... 6.9.1 closes both routes in all three addons at once. (a CAPTCHA bypass, no recipient check)"),
('6b8bc21046','F3',SP,"the CVE record's original statement that 6.7.1 fixed it was wrong"),
('50677c4b12','ok',SP,"We have now, and the flaw is still in the released 6.7.1 package."),
('4cd6d89fe5','ok',SP,"an anonymous visitor can read the whole database, password hashes included."),
('e5ccbedc24','ok',SP,"was still live in 6.7.1 despite the CVE record saying otherwise, and was reported to be exploited in the wild."),
# SynkLoader
('cb403662b6','ok',EX,"The MSI installer presented itself as a \u201cPowerShell Cleaner\u201d with the name PowershellCleaner"),
('2a8698064f','ok',EX,"It can enable the threat actors to connect to internet services using the infected machine IP address"),
('cd547a38c7','ok',EX,"we'd assess with low-medium confidence that this toolkit may belong to a ransomware group or an initial access broker"),
('fab7431a0e','ok',EX,"threat actors can use the infected user's username and password to log into both internal and external company systems"),
('55580ef3e2','ok',EX,"Someone using a <username>@<company>.onmicrosoft.com email ... reached out to the target using the name IT Service Desk"),
('b2d1d09790','ok',EX,"The loader ships a long chain of attack tools, which bridge multiple separate programming languages, with some modules using as many as three"),
('7755e9991b','ok',EX,"The clearest giveaway is the lack of background blur when the password prompt is focused."),
('c7415f2889','ok',EX,"all without triggering alerts based on logins from unknown IPs or geolocations."),
('5fdf2fb619','F4',EX,"the malware doesn't perform this check. Therefore, the screen can be bypassed by entering anything you want (no statement about Windows re-authentication)"),
('14366350f1','ok',EX,"a list of running processes and installed services, the name of the active directory (AD) domain, and how many systems are part of the active directory."),
('84c5789cd7','ok',EX,"the malware bypasses the need for invoking the Task Scheduler via the command line."),
('5df3fb4a5f','ok',EX,"sidestepping behavioral detections which monitor command line arguments for artifacts related to scheduling tasks or look for processes which execute schtasks.exe"),
('336755ca8e','ok',EX,"When combined with the system password phishing model, threat actors can use the infected user's username and password"),
('7ac73a8096','ok',EX,"Since many corporations use Single Sign-On (SSO), having the user's system password grants many more opportunities for lateral movement"),
('dc49c5c792','ok',EX,"The IT service desk convinced the user to download and install an MSI installer from a Microsoft Azure file storage endpoint"),
('3d82a74b22','ok',EX,"which gave the file the appearance of having come from Microsoft."),
('1928879656','ok',EX,"msvcp150.dll isn't a runtime library at all; it's a malicious, custom-built C# Module which runs PowerShell commands in memory."),
('99d3e32cad','ok',EX,"The rest of the hints appear because the code was designed to simulate the Windows 11 lock screen, but our analysis system runs Windows 10."),
('79cbebc3d4','ok',EX,"we weren't able to figure out the threat actor's end goal."),
('45c0c411b1','F4',EX,"Almost immediately, we got sent two more payloads: a persistence module and an interesting phishing module (persistence is the second module)"),
# Contagious Interview
('4481b64c89','ok',WI,"he has found evidence that 1,640 companies across 57 countries have been impacted by the country's hacking operations."),
('f3ecb4aff7','ok',WI,"Since Greece-based cybersecurity researcher Vangelis Stykas gained access to North Korean systems 22 months ago"),
('91aeef5eac','ok',WI,"Japan's Computer Emergency Response Team says it confirmed the security researcher's findings"),
('3071399bd1','ok',WI,"we were notified of this incident on March 3, 2026 by the Centre for Cybersecurity Belgium (CCB)"),
('699781534a','ok',WI,"I have seen a couple of contractors that had access to up to 30 companies"),
('efe420b1bc','ok',WI,"the hackers used a simple and well-documented tactic of luring software developers with fake job offers"),
('67f6fee3fd','ok',WI,"seemingly compromised external contractors, who often held developer keys or had system access to multiple systems"),
('73052ee61c','ok',WI,"and worked with AEON Smart Technology on \u201cremediation.\u201d"),
('17f53633d8','ok',WI,"our security controls identified potential risks in their technology setup, suggesting they may have outsourced their work"),
('309af1be6b','ok',WI,"Italy's Supreme Judicial Council, a subsidiary of Saudi Arabian bank Al Rajhi Bank, and Digitaal Vlaanderen"),
('d16bd73118','ok',WI,"Multiple companies and organizations named in this article did not respond to WIRED's request for comment"),
('e12d163130','ok',WI,"the affected workstation was isolated and the potentially exposed credentials and access were revoked and rotated."),
('f686792cc7','ok',WI,"notified of this incident on March 3, 2026 ... following the researcher's disclosure (article dated 2026-08-05)"),
('e61f28611f','ok',WI,"vastly increased the potential blast radius of a successful attack."),
('1c097d1481','ok',WI,"As part of that response, the affected workstation was isolated"),
('21e6aec732','ok',WI,"Based on our investigation, the incident has been contained and remediated."),
('eb37e475a8','ok',WI,"the incident \u201cinvolved a former independent contractor's personal device\u201d and not the hospital's systems."),
('9599103b80','ok',WI,"\u201cI have seen a couple of contractors that had access to up to 30 companies,\u201d he explains."),
# Lazarus
('e97aaf744b','ok',CP,"successful targeting observed in Western Europe, including France and Germany."),
('adf992a31c','ok',CP,"the threat actor exploited CVE-2026-68820, a zero-day vulnerability in the Microsoft AFD.sys driver, to deploy a new version of FudModule"),
('be3ac83397','ok',CP,"Exploitation of this vulnerability requires authentication with valid Roundcube credentials."),
('0600e49d8f','ok',CP,"After persistence is established, MISTPEN loads an in-memory local privilege escalation (LPE) module"),
('e8cda48062','ok',CP,"Microsoft assigned the vulnerability CVE-2026-68820 and released a patch on August 11, 2026"),
('4f58b19c53','ok',CP,"uses the Microsoft Graph API to communicate through attacker-controlled files hosted on OneDrive"),
('e62d735d1b','ok',CP,"a lightweight in-memory downloader that uses Microsoft Graph API to access OneDrive in order to retrieve additional modules"),
('b05ec56841','ok',CP,"compromised Roundcube and WordPress servers hosting RelayShell, a new PHP webshell that repurposes compromised web servers as relay nodes."),
('5381696b09','ok',MS,"Windows 10 Version 1607 ... Windows 11 version 26H1 ... Windows Server 2012 | KB5120386 ... Windows Server 2025 | KB5120233 (Security Updates table)"),
('5e9c18ac3e','ok',CP,"a compromised organization headquartered in France was later leveraged by the threat actor"),
('058fa700a8','ok',CP,"an explicit minimum-version check for Windows 11 build 26100 (24H2), with explicit support also for build 26200 (25H2)"),
('d385b08a59','ok',CP,"communicate through attacker-controlled files hosted on OneDrive and retrieve additional payloads"),
('9f6aa4517f','ok',CP,"forwarded by MISTPEN to the attacker through its existing Microsoft Graph API communication channel"),
# UNC1151
('ec34113f1f','ok',CE,"The UNC1151/Ghostwriter group remains one of the most active APT groups monitored by the CERT Polska team."),
('63658f6402','ok',CE,"those in prominent positions, researchers, journalists, employees of public administration and law enforcement"),
('0bbaeabfa6','ok',CE,"allows attackers to capture both SMS-based codes and those generated by applications such as Google Authenticator."),
('112a6ac157','F18',CE,"Since March 2026, however, the group has been running phishing campaigns targeting Gmail users."),
('4f7821680d','ok',CE,"If a second factor is required, the phishing page displays an additional form requesting the code."),
('b6838157c7','ok',CE,"In recent weeks, our team has observed the use of new domains serving phishing pages almost daily."),
('ddfa668c61','ok',CE,"written in Polish, generally without obvious language errors, and typically claim suspicious activity"),
('c9db043c94','ok',CE,"The fake website is displayed in Polish and has undergone minor changes over time."),
('b39c174ab5','ok',CE,"usually sent from Gmail accounts created specifically for this purpose, though occasionally compromised email accounts are used"),
('15819a8610','ok',CE,"2026-06-12: UNC1151/Ghostwriter phishing campaign targeting Gmail accoun \u203a 12 June 2026"),
# Sourcerer
('a9c2e5973a','ok',SC,"Sourcerer 16.0.0 closes CVE-2026-74253 but is affected by the later CVE-2026-129425."),
('99095bfc30','ok',SC,"David Jardin of the Joomla Security Strike Team tells us the flaw has been exploited since roughly 19 August."),
('3ae9b3d2b4','ok',SC,"since roughly 19 August per the Joomla Security Strike Team, which is two days after the first fix was released"),
('5f49418252','ok',SC,"Update to Sourcerer 18.0.0, and to ReReplacer 16.4.0, Snippets 11.2.0 and Users Anywhere 3.1.0 if any of them is installed."),
('6fc87552d8','ok',SC,"HTML-escaping is not a mitigation. Sourcerer decodes HTML entities inside its own tags on purpose"),
('20c63f3aa3','ok',SC,"between 17 and 26 August a site that had updated to 14.x or 15.0.0 was reported clean by us while it was affected"),
('ace8a17b6e','F3',SC,"Update, 23 November 2026: Sourcerer 16.0.0 is no longer enough (page published 2026-08-17)"),
('b60d05d7ff','ok',SC,"16.0.0 is no longer enough. A new issue, CVE-2026-102802"),
('555370acad','F3',SC,"lets PHP in an article pulled in by Articles Anywhere run under the including article's trust."),
# authentik
('b629fc189a','ok',AK,"Published: 2026-11-25T14:53:04Z - Severity: Critical ... An attacker with network access to the server could take over the sessions"),
('8d3356b227','ok',AK,"All deployments are affected. ... Workarounds None. A reverse proxy in front of the server does not reliably prevent this issue."),
('a6348036c9','ok',AK,"- Severity: Critical"),
('c3a6c8109d','F3',AK,"An attacker with network access to the server could take over the sessions of other active users."),
('3dcff59908','ok',AK,"authentik 2026.5.9 and 2026.8.7 fix this issue."),
('f01b6b9e03','F3',AK,"could take over the sessions of other active users. Where certificate login is used, they could also log in as any user"),
# Publica
('2be8d323ae','F3',NZ,"Ende dieser Woche best\u00e4tigte zudem die Bernische Pensionskasse (BPK) gegen\u00fcber der NZZ (no notice of 15 October named)"),
('2b6f7666dc','ok',BP,"Deshalb k\u00f6nnen wir derzeit weder best\u00e4tigen noch ausschliessen, dass Personendaten von versicherten Personen der BPK abgeflossen sind."),
('8a2c49310f','ok',BP,"dass entgegen vorheriger Information der PKS davon ausgegangen werden muss, dass Personendaten abgeflossen sind."),
('17cc936bc3','ok',NZ,"\u00abdass entgegen vorherigen Informationen der PKS davon ausgegangen werden muss, dass Personendaten abgeflossen sind\u00bb"),
# Abacus
('80521675af','ok',NW,"beim Angriff auf den Mailserver einige E-Mails sowie Kontaktinformationen von Mitarbeitenden und Vertriebspartnern abgeflossen seien."),
('6235616477','unreadable',AB,"Informationen zum aktuellen Cyberangriff ... Anmelden Passwort: (login form); Netzwoche carries no night alarm and no evening"),
('6a6796847c','ok',NW,"ging der Angriff mit einer Ransomware-Attacke einher. Dank der schnellen internen Reaktion habe das Unternehmen jedoch eine Verschl\u00fcsselung"),
('daf186e6fe','F4',AB,"Informationen zum aktuellen Cyberangriff auf die Abacus Research AG Anmelden Passwort:"),
# WordPress
('861d1d415d','ok',CS,"On site 1, the operator placed a second copy in /wp-content/, labeled \u201cstable copy outside auto-clean dir\u201d."),
('1282cfb193','ok',CS,"/wp-content/cache/podlove/<2 hex>/<30 hex>/2mg<5 letters>_original.php | Podlove Podcast Publisher"),
]
rows=[{'claim_id':c,'verdict':v,'source_url':u,'passage':p[:200]} for c,v,u,p in R]
yaml.safe_dump({'claims':rows},open(D+'verification.iter1.s8.claims.yaml','w'),sort_keys=False,allow_unicode=True,width=4000)
print(len(rows),len(set(r['claim_id'] for r in rows)))

E1='2026-08-02/sp-page-builder-cve-2026-65766-preauth-sqli-mail-relay'
E2='2026-08-24/synkloader-teams-helpdesk-impersonation-six-module-loader'
E3='2026-08-08/dprk-contagious-interview-blast-radius-flemish-government'
E4='2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule'
E5='2026-07-09/unc1151-ghostwriter-gmail-realtime-2fa-phishing'
E6='2026-08-28/sourcerer-joomla-unauth-rce-patch-bypass-of-patch-bypass'
E7='2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow'
E8='2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities'
E9='2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication'
def F(code,cat,entry,q,summary,cls=None,cid=None):
    d={'code':code,'category':cat}
    if cls: d['class']=cls
    d['entry']=entry
    if cid: d['claim_id']=cid
    d['url_or_quote']=q; d['summary']=summary
    return d
fs=[
F('F4','hallucinated-fact',E1,'A further hole in the opt-in form\'s mail recipient check is fixed in 6.9.1, so that is the version to run',
 "The cited page says the opt-in form kept the broken CAPTCHA line ('That captcha pattern had a longer life ... the opt-in form kept the same line until we reported it again in September, fixed in 6.9.1'); it is no recipient check. "+CAP+" (fetched now) calls it a captcha bypass (CVE-2026-79700). Fix: 'A CAPTCHA bypass in the opt-in form, left in place by 6.7.1, is fixed in 6.9.1' (that page also lists an Author-level SQL injection fixed in 6.9.1, the stronger reason to run it).",'fix','9f7175968d'),
F('F3','claim-not-supported',E1,'SP Page Builder 6.7.1 did not fix CVE-2026-65876, as its CVE record first said.',
 "Reads as 'the CVE record first said 6.7.1 did not fix it', the reverse of the page: 'the CVE record's original statement that 6.7.1 fixed it was wrong'. The same sentence is the updates[] record summary. Fix in both: 'SP Page Builder 6.7.1 did not fix CVE-2026-65876, although its CVE record first said it did.'",'fix','6b8bc21046'),
F('F8','needs-more-research',E1,'SP Page Builder 6.7.1 left an unauthenticated SQL injection open, reported as exploited; update to 6.9.1',
 "The cited page's own 12 August box says 6.8.0 'also fixes a pre-authentication remote code execution flaw we reported on 27 July' and that 6.7.1 is affected; the entry never says so. The linked write-up https://mysites.guru/blog/sp-page-builder-pre-auth-rce-file-inclusion-disclosure/ (fetched now; CVE-2026-67285 9.2 and CVE-2026-67286, in no store entry, not in KEV) says to treat a site that ran a vulnerable version as potentially compromised and check for unexpected files and admin users. That changes the compromise check: actions[0] and the takeaway only reset passwords and rotate the secret. Name the RCE in the section and add the file and admin-user check to the action; the opt-in-form sentence can make room.",'fix'),
F('F8','needs-more-research',E1,'**Triage:** the SQL injection produces web-server access-log entries that look entirely legitimate — a valid CSRF token, an ordinary Dynamic Content endpoint path',
 "This fire made CVE-2026-65876 the exploited flaw, but the only Triage sign is for CVE-2026-65766 (Dynamic Content sort direction, with a token). The cited page says 65876 is the catid parameter of loadMoreArticles, read from the raw request body with no token, so the reader hunts the wrong endpoint. Add to the Triage line: requests to loadMoreArticles whose catid is not a list of integers, visible only where request bodies are logged.",'exploitation'),
F('F11','editorial-advisory',E1,'Update every SP Page Builder instance to 6.9.1',
 "(low confidence) Joomla 3 sites cannot install 6.9.1 per the September write-up ("+CAP+": 'Sites still on Joomla 3 cannot install it'), which the entry does not cite; say what a Joomla 3 site does (migrate, or the vendor's 5.6.1-only patch).",'fix'),
F('F4','hallucinated-fact',E2,'The sixth module installs persistence.',
 "Expel sends persistence second ('two more payloads: a persistence module and an interesting phishing module' right after the profiler) and the entry's own body lists it second; the sixth in both is the screen-streaming VNC module. Fix: delete the sentence.",'count','45c0c411b1'),
F('F4','hallucinated-fact',E2,'For the lock-screen module, the honest discriminator is that Windows never asks a user to re-authenticate through a newly launched application',
 "This fire attached the Expel citation to the Triage paragraph; the page says nothing about how Windows asks for re-authentication or about the owning process. Fix: cut that clause and keep the missing blur, or use the page's own sign: the fake does not check the password, so 'the screen can be bypassed by entering anything'.",'scope','5fdf2fb619'),
F('F11','editorial-advisory',E2,'techniques: [..., T1059.001, ...]',
 "(pre-existing) The page's main loader is Python that runs 'arbitrary Python code' from the C2; T1059.006 is unmapped.",'scope'),
F('F3','claim-not-supported',E6,'It closes CVE-2026-74253 but is affected by CVE-2026-102802, published on 2 November, and the later CVE-2026-129425.',
 "Drops who is affected. The page says CVE-2026-102802 'lets PHP in an article pulled in by Articles Anywhere run under the including article's trust' (CNA record: 'when used with Articles Anywhere extension < 20.1.1'); CVE-2026-129425 needs PHP inserted by another extension. Fix: 'is affected by two later flaws that run PHP inserted by companion extensions (CVE-2026-102802 with Articles Anywhere, CVE-2026-129425 with ReReplacer, Snippets or Users Anywhere)'.",'scope','555370acad'),
F('F3','claim-not-supported',E6,'The discloser now says to run Sourcerer 18.0.0, and ReReplacer 16.4.0, Snippets 11.2.0 and Users Anywhere 3.1.0 where they are installed ([mySites.guru, 2026-08-17]',
 "The advice is from the page's update of 23 November 2026, cited under its 17 August publication date with no revision named; a reader takes it for August advice. Fix: 'The page's update of 23 November 2026 says to run ...'.",'revision','ace8a17b6e'),
F('F8','needs-more-research',E6,'Upgrade Sourcerer to 18.0.0 on every Joomla site, with ReReplacer 16.4.0, Snippets 11.2.0 and Users Anywhere 3.1.0 where installed',
 "Omits Articles Anywhere 20.1.1. The cited page's 31 October update gives the safe floor as Sourcerer 17.0.1 'together with Articles Anywhere 20.1.1 if that is installed' (CVE-2026-102802). A site that updates the four named products can keep an old Articles Anywhere. Add 'Articles Anywhere 20.1.1 or later' to the action and the section.",'fix','5f49418252'),
F('F8','needs-more-research',E6,'treat any site that updated to 14.0.0, 14.0.1 or 15.0.0 between 17 and 26 August as having been exploitable',
 "(pre-existing) No compromise check for an exploited flaw. The cited page says: 'Check the site for administrator accounts you did not create, and audit for files that changed when you were not deploying.' The action says to treat sites as exposed but not what to check.",'actions'),
F('F3','claim-not-supported',E9,'An attacker who reaches an unpatched authentik server over the network can take over other users\' active sessions.',
 "The advisory says 'could take over the sessions of other active users' (CVSS AC:H); the hedge is dropped to 'can'. Fix: 'could take over'.",'modality','c3a6c8109d'),
F('F3','claim-not-supported',E9,'Anyone who reaches an unpatched authentik server can take over active sessions, with no workaround. Upgrade within days.',
 "Same escalation on the change line, the most read sentence: the advisory says 'could take over'. Fix: 'could take over'.",'modality','f01b6b9e03'),
F('F11','editorial-advisory',E9,'The priority is now high. ... authentik signs people in to other systems, so plan the upgrade for this week.',
 "Record-keeping narration in a reader section ('The priority is now high', also the whole record summary) and a relative date ('this week'). Fix: drop the first sentence, write 'upgrade within days', and give the record summary the section's content.",'date'),
F('F3','claim-not-supported',E7,'Its notice of 2026-10-15 passes on the supplier\'s finding that personal data must be assumed to have left, as the NZZ quoted it ([NZZ, 2026-10-17]',
 "The NZZ says the BPK 'bestätigte ... gegenüber der NZZ' and names no notice of 15 October; that fact is on the BPK page. Fix: add the [BPK, 2026-10-30] citation beside the NZZ one.",'attribution','2be8d323ae'),
F('F11','editorial-advisory',E7,'The NZZ quoted that correctly.',
 "Comments on the entry's own earlier wording, changes nothing a reader does, and cites only the BPK page. Fix: delete.",'attribution'),
F('F4','hallucinated-fact',E8,'Abacus\'s incident page now answers with a bot check.',
 "The page redirects to a password login ('Informationen zum aktuellen Cyberangriff auf die Abacus Research AG / Anmelden / Passwort:'); a verification interstitial showed on one of my fetches only. No cited page carries 'bot check'. It is also the record summary. Fix: 'is now behind a password login', or make the whole record internal.",'revision','daf186e6fe'),
F('F1','broken-url',E8,'https://www.abacus.ch/cyberangriff',
 "Lands on a password login form, not the notices. In the changed closing-notice sentence, Netzwoche (16 December) carries the ransomware, prevention and no-ransom facts but neither 'the same evening' nor 'the alarm in the night of Wednesday 2026-12-09'; both are unverifiable now. Fix: cut the two details (or date them as read on Abacus's page on 20 December) and move the other abacus.ch citations to Netzwoche where it carries the fact.",'date','6235616477'),
F('F11','editorial-advisory',E8,'## Improvement — 2026-12-27T15:10:03Z',
 "The section only narrates a re-citation and repeats the closing notice already in the body; per the changelog contract it should be an internal record.",'revision'),
F('F18','action-item-discipline',E5,'Search Google sign-in logs for a login from an unfamiliar network shortly after the user opened a page that imitates the Gmail login.',
 "An open-ended hunt that restates the takeaway's detection ('login from an unfamiliar ASN immediately after a user touches a flagged phishing URL'), with no baseline, and on logs an organisation does not hold for the personal Gmail accounts CERT Polska describes. Fix: drop the action; keep 'do not hunt by sender domain' in the section.",'actions','112a6ac157'),
F('F11','editorial-advisory',E5,'for any staff whose Google/Gmail identity intersects public-administration, law-enforcement status',
 "This fire's edit left a broken phrase. Fix: 'for any public-administration or law-enforcement staff who use Gmail or Google identities'.",'actions'),
F('F11','editorial-advisory',E5,'entities: ["campaign:frostyneighbor-2026-05-campaign"]',
 "(pre-existing) The registry record is ESET's campaign against Ukrainian government bodies with PicassoLoader, not the Gmail phishing of Polish users; the entry belongs on actor:frostyneighbor.",'attribution'),
F('F11','editorial-advisory',E3,'The advice to scope contractor access rests on the researcher\'s own remark about a couple of contractors ..., and an agency should count its employees\' developer machines in the same review.',
 "Narrates the entry's own reasoning, and actions[0] does not carry the employee machines the sentence adds. Fix: cut the sentence and add 'and your own developers' machines' to the action.",'actions'),
F('F11','editorial-advisory',E4,'a process that has no business calling Graph connecting to it, not the destination',
 "The edited Detection sentence is garbled ('the anchor is ... a process ... connecting to it'). Fix: 'look for a process with no reason to use Microsoft Graph connecting to it; the destination itself is legitimate'. The new section's MSRC citation also lacks its date (2026-08-11).",'actions'),
]
yaml.safe_dump(fs,open(D+'verification.iter1.s8.findings.yaml','w'),sort_keys=False,allow_unicode=True,width=4000)
notes={'model':'Sonnet 5.6 (`claude-sonnet-5-6`)','deltas':[],
'coverage':'no missed angle found in shard s8 (checks 19 and 20 belong to s1); the SP Page Builder pre-auth RCE CVE-2026-67285 is uncovered store-wide and is reported as F8 on the SP entry',
'retro':['The costly reads were the follow-up posts that living vendor pages link from their dated update boxes (SP Page Builder, Sourcerer); they held the RCE, the captcha and the companion-extension facts.',
 'The Abacus page is now login-gated; reading an archived copy was denied by the auto mode permission check, so claim 6235616477 stays unreadable and was not retried.',
 'Cheaper next time: have the scope list each cited page\'s dated update boxes with the claims on that page.'],
'telemetry':'webfetch_calls=1 websearch_calls=0 bridge_fetches=18 urls_checked=21'}
yaml.safe_dump(notes,open(D+'verification.iter1.s8.notes.yaml','w'),sort_keys=False,allow_unicode=True,width=4000)
print(len(fs))

import yaml
W='/home/user/ctipilot/work/2026-12-31T0355Z-intel/'
AI='https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118'
PC='https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s'
THN='https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html'
DEB='https://security-tracker.debian.org/tracker/CVE-2026-149118'
A112='https://activemq.apache.org/security-advisories.data/CVE-2026-149112-announcement.txt'
A292='https://activemq.apache.org/security-advisories.data/CVE-2026-154292-announcement.txt'
YR='https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/'
YT='https://mysites.guru/blog/yootheme-hack-check-templates-folder-again/'
X1='https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-4q5f-cqm8-gc83'
XW='https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-wf4j-mqqr-3jm2'
XR='https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-rjhx-rfp9-55j5'
XO='https://github.com/xwiki-contrib/oidc/security/advisories/GHSA-89rh-j7g3-3hrm'
CISA='https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog'
BC='https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937'
HP='https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903'
CAREL='https://cmslr.carel.com/documents/d/global/202673_security_advisory'
ACN='https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-prodotti-carel'
KEV='https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json'
R=[
('57b2556db1','ok',AI,'check the console password, because the older route still works and is still being used.'),
('255a131ea5','F3',AI,"We obtained the operator's working files from that server on 27 December: its exploit, its payloads, its listener and every command it sent into the shells."),
('56b5858c8a','F3',PC,'We do not know which of the two bugs the crew used against each broker; the payload works with both.'),
('27f30274cd','ok',AI,'Remove the WS and WSS transport connectors from `activemq.xml` if nothing uses them.'),
('a5f7b9c616','ok',AI,'network connectors in `activemq.log` with `vm://` and `brokerConfig=xbean:`; outbound HTTP from the broker JVM fetching an XML file'),
('feffccfab3','ok',AI,'It needs a login, but ActiveMQ ships with `admin:admin`. Fixed in 5.19.4 and 6.2.3'),
('e1d9585079','ok',A112,'when a broker uses LDAPLoginModule or EncryptableLDAPLoginModule with a missing or empty userSearchMatching setting.'),
('cdac3cc02f','ok',A292,'allows connections without client certificate to establish connection.'),
('c7ddf32cd0','F4',PC,'the broker sends its callback, downloads and unpacks the miner and renames two files, then quits before it writes the cron job or starts the wrapper.'),
('db5e73ac30','ok',PC,'got 19 ActiveMQ brokers to run its payload in 22 minutes on the afternoon of 29 December.'),
('abdd89ec38','ok',THN,'define the connector as active and listening on port 61614 across all interfaces.'),
('8956adc174','ok',AI,"Jolokia POSTs whose body contains `addNetworkConnector` or `removeNetworkConnector`"),
('ac59f08087','ok',DEB,'trixie (security) | 5.17.6+dfsg-2+deb13u1 | vulnerable'),
('e3809af7f0','ok',THN,'An administrator who kept a configuration file from those releases through later upgrades can still have the connector enabled'),
('80185bc61f','ok',THN,'disabling an unneeded WS or WSS connector, or restricting which clients can reach it, closes that path until the update is in place.'),
('a974054f3e','F5',AI,"the broker's Java process starting `bash`."),
('8123c2b804','ok',AI,'walked from the broker to the database of an Alfresco document management system, overwrote user password hashes'),
('19b2267898','ok',A112,'The login module ignores a failed authentication result and accepts the client-supplied username without verifying'),
('c160d32540','ok',A292,'Incorrect configuration of blocking transports (ie configured via ssl://, mqtt+ssl://, etc) in ActiveMQ server transports'),
('e3ce9fdc07','F3',PC,'We do not know which of the two bugs the crew used against each broker; the payload works with both.'),
('54ae065260','ok',YT,'This is still very much an active situation. We keep finding and investigating new waves of this attack'),
('bb8b9ccf5d','ok',YR,'Since 24 December 2026 we have seen Joomla sites that ran an affected YOOtheme Pro version compromised.'),
('904c290edb','ok',YR,"Update every site running YOOtheme Pro to the fixed version on its line: 5.0.60, 4.5.39 or 5.1.0 Beta 4."),
('130ac28d23','F18',YR,"The order matters because the kit restores itself, and removing its parts in the wrong order can take the site's PHP pages down."),
('5cb5e50255','ok',YR,'The Joomla CNA scores CVE-2026-154967 9.3 Critical, for 5.0.0 to 5.0.59 and for 4.5.0 to 4.5.36.'),
('d697fbfaab','ok',YR,'These shells could read `configuration.php`, and `rx09_pwn.php` and the `custom-*.txt` copies showed it to anyone.'),
('f5475663c7','ok',YR,'From 24 December we are finding web shells on Joomla sites that ran an affected version, and a hidden kit that puts its own files back.'),
('a1b14dbc9c','ok',YT,'Attackers have been leaving a text file there, named `custom-`, then random letters and digits, then `.txt`. It is a copy of the site'),
('82751ccd93','ok',YT,'This applies to Joomla sites that ran YOOtheme Pro 5.0.0 to 5.0.59, 4.5.0 to 4.5.36 or 5.1.0 Beta 1 to Beta 3 at any time since the attacks began'),
('309f8c8408','ok',YR,'Updating does not remove them.'),
('961203af3e','ok',YT,'mySites.guru adds a check for readable copies of configuration.php Text files in /templates/ named custom-'),
('bc9f520fd3','F5',YT,'If a web shell is still on the site when you change the passwords, the attacker can read the new ones.'),
('2825eea238','ok',YT,'Delete the file, check the site for the attackers’ other files, then change the passwords, in that order.'),
('8f1f3e1426','ok',XR,'It\'s possible for an attacker to exploit the XWikiUserNotificationsSheet to inject a script executed with privileged user'),
('366ff3fe46','ok',XO,'The authenticator can accept an ID token received in the authentication response without verifying its signature.'),
('139cb12f6c','ok',X1,"If you don't need to create wikis, the simplest workaround is to delete the page WikiManager.CreateWiki."),
('ba75d02fa3','ok',XW,'This vulnerability could be exploited by a guest user and impacts all XWiki Standard since 3.0-milestone-1.'),
('18c765af42','ok',XR,'This vulnerability impact any instance of XWiki since 13.2-rc-1 and can be exploited without an account on the wiki.'),
('d7343836f2','ok',X1,'xwiki-platform-wiki-ui-mainwiki · affected >= 5.4, < 16.10.18 · patched 16.10.18'),
('c91a18335d','ok',XW,'impacts all XWiki Standard since 3.0-milestone-1.'),
('bb1bae8b2e','ok',XR,'xwiki-platform-notifications-ui · affected >= 13.2-rc-1 · patched 17.10.9,18.4.0,16.10.18'),
('31746ef49a','ok',XW,'There is no known workaround except upgrading.'),
('8430fce39b','ok',CISA,'Broadcom VMware vCenter OS Command Injection Vulnerability'),
('326f084382','ok',HP,'An unattributed, AI-assisted threat actor weaponized CVE-2026-123903, a critical authentication bypass'),
('e71f415821','ok',BC,'To remediate CVE-2026-149566 apply the updates listed in the \'Fixed Version\' column of the \'Response Matrix\' below to affected deployments.'),
('989fd26b9a','ok',HP,'Block external access to vCenter LDAP (TCP 389/636), the vmdir RPC ports (2012, 2014, 2020), VAMI (5480), SSH (22) and the web interface (443).'),
('a48b18bf49','ok',BC,'A malicious actor with network access and administrative privileges may exploit this issue to run arbitrary commands on vCenter.'),
('e4fe78ad34','ok',CISA,'CISA has added eight new vulnerabilities to its Known Exploited Vulnerabilities (KEV) Catalog, based on evidence of active exploitation.'),
('d384a3dced','ok',BC,'## 3l. VMware vCenter sendmail authenticated command-injection vulnerability (CVE-2026-149566) ... **Workarounds:**None.'),
('34869a4cb1','ok',BC,'Updated advisory to add vCenter 9.0.2.0400 (fixed version) in the Response Matrix.'),
('7a698da264','ok',CAREL,'boss mini: all versions before Service Pack 1.15.0 hotfix 20260501 Software release 2.x of the boss products is not affected'),
('13263eb2e8','ok',KEV,'"cveID": "CVE-2026-149358", "vendorProject": "CAREL", "product": "boss Supervisors"'),
]
assert len(R)==52, len(R)
rows=[dict(claim_id=c,verdict=v,source_url=u,passage=p[:200]) for c,v,u,p in R]
with open(W+'verification.iter1.s1.claims.yaml','w') as f:
    yaml.safe_dump({'claims':rows},f,sort_keys=False,allow_unicode=True,width=1000)
print(len(rows))

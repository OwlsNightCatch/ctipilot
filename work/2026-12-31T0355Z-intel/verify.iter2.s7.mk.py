import yaml
W='/home/user/ctipilot/work/2026-12-31T0355Z-intel'
CERT='https://cert.pl/en/posts/2026/12/CVE-2026-113586/'
CCB='https://ccb.belgium.be/advisories/warning-critical-vulnerability-redcap-patch-immediately'
RI='https://ransom-isac.org/blog/hyflock-behind-the-mask/'
KEV='https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json'
ZBX='https://support.zabbix.com/browse/ZBX-28543'
WID='https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5599'
WN='https://www.zabbix.com/documentation/7.4/en/manual/introduction/whatsnew'
CISA='https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog'
HP='https://www.hivepro.com/threat-advisory/ai-driven-actor-hijacks-vcenter-sso-via-cve-2026-123903'
BC='https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937'
QNA='https://brcm.tech/vmsa-2026-0012-qna'
SMB='https://www.samba.org/samba/security/CVE-2026-126983.html'
THN='https://thehackernews.com/2026/12/microsoft-warns-of-unpatched-smb-flaw.html'
DEB='https://security-tracker.debian.org/tracker/CVE-2026-126983'
DLA='https://security-tracker.debian.org/tracker/DLA-5016-1'
MS='https://msrc.microsoft.com/update-guide/vulnerability/ADV260003'
rows=[
('6d121f9c9e','ok',CCB,'CVE-2026-113588: 9.2 (CVSS:4.0/AV:N/AC:H/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N)'),
('80d54f24f0','ok',CCB,'Outsiders can gain administrator rights through survey pages.'),
('17b0da473d','ok',CERT,'CERT Polska has received a report about vulnerabilities in REDCap software and participated in coordination of their disclosure.'),
('d61569b11d','ok',CERT,'Critically, due to CVE-2026-113588 these actions can be performed by an unauthenticated attacker.'),
('b33d5d267d','ok',CERT,'These issues were fixed in version 17.5.1.'),
('1e17918400','ok',CCB,'REDCap before version 17.5.1 **Type:** CWE-636: Not Failing Securely (\'Failing Open\')'),
('0bfe1d3291','ok',CERT,'An authenticated low-privileged project user can exploit this by sending a POST request allowing them to read sensitive data from and modify data in the database.'),
('e5ac16e36d','ok',CERT,'In a project with an EHR (Electronic Health Record) configured, an authenticated user without the relevant privileges can retrieve the full list of protected patients'),
('3950e32c4a','ok',CERT,'An authenticated user holding only Control Center configuration access (`access_system_config`), without superuser privileges, can write arbitrary `redcap_config` keys'),
('d234ba060a','ok',CERT,'| **Publication date** | 29 December 2026 |'),
('281a7d7bf7','ok',CERT,'any project context bootstrapped via the `no-auth/survey` path never defines `SUPER_USER`, so the check fails open.'),
('7cb2398c86','ok',CERT,'can retrieve the full list of protected patients, including MRNs and patient IDs, and can delete entries from that list.'),
('0a86b2fd8a','ok',CCB,'**CVE/CVSS:** CVE-2026-113588: 9.2'),
('9992cf0c1e','ok',CERT,'| **Product** | REDCap | | **Vulnerable versions** | All before 17.5.1 |'),
('4f1e3880cb','ok',CCB,'While patching appliances or software to the newest version may protect against future exploitation, it does not remediate historic compromise.'),
('524f58fcfb','ok',CERT,'administrator-level rights, including project design, user rights management, data export, record deletion, API import/export'),
('83611f9ff7','ok',CERT,'An unauthenticated survey respondent can submit free text containing a `<style>` payload'),
('63d6acea0e','ok',RI,'Get in, take passwords, steal data, destroy storage, then encrypt: six days in all.'),
('040280482f','ok',RI,'This operator moved from VPN access to encryption in six days.'),
('96bd3790f5','ok',RI,'It went from a VPN login to stolen data, deleted storage and an encryptor on a domain controller in six days.'),
('7f7a3a8a5d','ok',RI,'two FortiOS SSL-VPN flaws that need no login: CVE-2024-21762, an out-of-bounds write in `sslvpnd`'),
('313f7baad5','ok',RI,'CVE-2023-27997, a heap buffer overflow before login (FG-IR-23-097, June 2023). Both are critical.'),
('92c0a08afa','ok',RI,'date_published: "2026-12-30"  # JSON-LD datePublished'),
('51d68875ab','ok',RI,'A vulnerable K7 driver used to stop Microsoft Defender. Afterwards 29 hosts showed no Defender process.'),
('4919bfc06b','ok',RI,'The kit was run against one company firewall. Nothing shows that it worked.'),
('31399867f0','ok',KEV,'CVE-2023-27997, added 2023-06-13, Fortinet FortiOS and FortiProxy SSL-VPN Heap-Based Buffer Overflow Vulnerability'),
('cbb3058144','ok',RI,'used by an account that is not a domain controller | DCSync. The operator copied domain passwords this way'),
('723c24a6f1','ok',RI,'For defenders, that means multi-factor authentication on the VPN, no test accounts, current FortiOS patches'),
('1538729b79','ok',RI,'The server was the working folder of an AI attack platform, [CyberStrikeAI](https://cyberstrike.io/).'),
('cabbff80e8','ok',RI,'A sign-in through Tor with a valid VPN account, then a copy of the domain passwords on the same day'),
('d34d5b10e4','ok',RI,'Credentials from the backup server (Veeam) and a DCSync copy of the GOV-2 domain.'),
('6544b6e84a','F3',RI,'It does not prove that Hyflock wrote it, and it does not by itself confirm a breach of MFG-1.'),
('c8318cbb4d','ok',RI,'The site lists 36 posts from 9 September to 28 December 2026: 33 organizations in 24 countries'),
('29028b5383','ok',RI,'It held an encryptor for the threat group **Hyflock** that was custom built for the victim, with scripts for every stage of the attack'),
('e1ed395600','ok',ZBX,'Zabbix server and Zabbix proxy skip the PSK and certificate checks for a host when its connection type is different from the last time it connected.'),
('1d0ad1e76b','ok',ZBX,'Anyone can read the active checks and secret macros of a PSK-only host over an unencrypted connection'),
('699cc979ac','ok',ZBX,'Please attribute Anthropic and Ada Logics. This issue was found by Anthropic by using agents to study security of open source projects'),
('d47f471dff','ok',ZBX,'On Zabbix server, the attack requires that an autoregistration action is enabled and that the real agent has connected before.'),
('32834de0f1','F18',WN,'This feature is controlled by new parameters in the [server configuration] (TLSListen, TLSFrontendAccept, ...)'),
('c962240057','ok',ZBX,'- **Type:** Defect (Security) - **Resolution:** Unresolved - **Priority:** Trivial'),
('8e6ca48141','ok',ZBX,'The reply contains the active checks of the host, with the values of secret macros, such as database passwords, in clear text.'),
('af9e417b6a','ok',WID,'[NEU] [UNGEPATCHT] [mittel] Zabbix: Schwachstelle ermöglicht Umgehen von Sicherheitsvorkehrungen und Offenlegung von Informationen (WID-SEC-2026-5599)'),
('901f0e3a25','ok',ZBX,'Setting \\`TLSListen=required\\` blocks unencrypted requests, but it is not set by default.'),
('27761c25f7','ok',ZBX,'The check is skipped if the connection type has changed since the host last connected.'),
('b1c05128e7','ok',ZBX,'The vulnerable line is in 7.0.19 to 7.0.33, 7.4.3 to 7.4.17, 8.0.0 to 8.0.1 and the current master branch.'),
('3f704bf707','ok',ZBX,'the attack requires that an autoregistration action is enabled and that the real agent has connected before'),
('5c7450245d','ok',ZBX,'An attacker who can reach the trapper port (10051) can therefore pretend to be a host that only allows PSK connections.'),
('56a0b32fb6','ok',ZBX,'the code does not look at the direction of the change, so moving from PSK to no encryption also skips the check.'),
('8430fce39b','ok',CISA,'CVE-2026-149566 Broadcom VMware vCenter OS Command Injection Vulnerability'),
('326f084382','ok',HP,'An unattributed, AI-assisted threat actor weaponized CVE-2026-123903, a critical authentication bypass'),
('e71f415821','ok',BC,'vCenter | 9.1.x.x | Any | CVE-2026-149565, CVE-2026-149566, CVE-2026-149567 | ... [9.1.2.0100]'),
('989fd26b9a','ok',HP,'Block external access to vCenter LDAP (TCP 389/636), the vmdir RPC ports (2012, 2014, 2020), VAMI (5480), SSH (22) and the web interface (443).'),
('a48b18bf49','ok',BC,'A malicious actor with network access and administrative privileges may exploit this issue to run arbitrary commands on vCenter.'),
('e4fe78ad34','ok',CISA,'CISA has added eight new vulnerabilities to its Known Exploited Vulnerabilities (KEV) Catalog, based on evidence of active exploitation.'),
('d384a3dced','ok',BC,'To remediate CVE-2026-149566 apply the updates listed in the \'Fixed Version\' column of the \'Response Matrix\' below to affected deployments.'),
('34869a4cb1','ok',QNA,'The vCenter fixed version for 9.1.x in this advisory is also numbered 9.1.2.0100, and that vCenter update is required.'),
('c3104b23e4','ok',SMB,'server smb3 signing algorithms = -AES-128-GMAC'),
('3eb1ff4a53','ok',THN,'is rated 7.4 on the CVSS scale and classed as spoofing'),
('f7b3f1510f','ok',DEB,'| samba | source | trixie | 2:4.22.11+dfsg-0+deb13u2 | DSA-6701-1 |'),
('0537ecca60','ok',MS,'Microsoft is developing a security update. Until it is released, administrators can apply one of the three mitigations'),
('66319eaae9','ok',DLA,'bookworm (security) | 2:4.17.12+dfsg-0+deb12u5 | fixed'),
]
with open(W+'/verification.iter2.s7.claims.yaml','w') as f:
    yaml.safe_dump({'claims':[dict(claim_id=a,verdict=b,source_url=c,passage=d[:200]) for a,b,c,d in rows]},f,allow_unicode=True,sort_keys=False,width=1000)
findings=[
{'code':'F3','category':'claim-not-supported','class':'modality','entry':'2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account','claim_id':'6544b6e84a',
 'url_or_quote':"The operator's own case manual records a second intrusion, at a manufacturer, through a VPN test account with a trivial password, then ZeroLogon and DCSync.",
 'summary':'The cited Ransom-ISAC page hedges this: MFG-1 is "(Probable)" ("Confirmed for GOV-1. Probable for MFG-1.") and, of the manual, "It does not prove that Hyflock wrote it, and it does not by itself confirm a breach of MFG-1." The entry states a second intrusion as fact. Fix: "A case manual in the operator\'s storage describes a probable second intrusion, at a manufacturer, ...; Ransom-ISAC says the manual alone does not confirm a breach."'},
{'code':'F18','category':'action-item-discipline','class':'actions','entry':'2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped','claim_id':'32834de0f1',
 'url_or_quote':'or set TLSListen=required where all clients use TLS, until a fixed release is out.',
 'summary':'TLSListen does not exist on the 7.0 branch, so half of the action cannot be run on 7.0.19 to 7.0.33, the first range in the entry\'s Exposure. Zabbix 7.4 "What\'s new" (https://www.zabbix.com/documentation/7.4/en/manual/introduction/whatsnew) calls TLSListen one of the "new parameters in the server configuration"; the 7.0 server and proxy parameter pages (https://www.zabbix.com/documentation/7.0/en/manual/appendix/config/zabbix_server , .../zabbix_proxy) and the release/7.0 server.c and proxy.c do not have it, while release/7.4 does. The ticket names no version for the setting. Fix: "... or, on 7.4 and later, set TLSListen=required where all clients use TLS" and add "(7.4 and later)" to the body\'s TLSListen sentence, citing the 7.4 page. In the same action, let proxies and the web frontend keep reaching the server on 10051, not only "known agent networks".'},
{'code':'F10','category':'missed-angle','class':'actions','entry':'2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce',
 'url_or_quote':'[immediate_action, cut by this fire] "Hive Pro reports an intruder who used it to create an SSO administrator and extract the SAML signing key." and "rotate the STS signing certificate and key if vCenter was reachable before the update."',
 'summary':'This fire\'s rewrite of immediate_action (and of the summary: "created an administrator and extracted the SAML signing and Kerberos master keys") cut statements that are still true and that nothing newer replaces. A reader who acts on the banner alone now checks for planted accounts and leaves a possibly stolen signing key in place; actions[1] and the takeaway still say rotate. Fix: end the banner "check SSO administrators for planted accounts, and rotate the STS signing certificate and key if vCenter was reachable before the update" and keep the key theft in the summary\'s Hive Pro sentence.'},
{'code':'F11','category':'editorial-advisory','entry':'2026-12-31/hyflock-ransomware-intrusion-from-a-fortigate-vpn-account',
 'url_or_quote':'used a vulnerable K7 driver to stop Microsoft Defender ran the encryptor and had its scripts print the ransom note on a victim printer',
 'summary':'Garbled sentence introduced by the iteration 1 fix (missing comma and conjunction). The page also says of the print jobs "The logs do not show whether paper came out." Fix: "... to stop Microsoft Defender, ran the encryptor and had its scripts send the ransom note to a victim printer, although no log line shows an encrypted file".'},
]
with open(W+'/verification.iter2.s7.findings.yaml','w') as f:
    yaml.safe_dump(findings,f,allow_unicode=True,sort_keys=False,width=1000)
notes={'model':'Sonnet 5.6 (`claude-sonnet-5-6`)',
'deltas':[
'43 (Zabbix publisher and sourcing_note): confirmed fixed; the ticket is Open with 0 comments, reporter Adam Korczynski.',
'44 (Zabbix reliability): confirmed fixed (B).',
'45 (Zabbix summary conditions): confirmed fixed against the ticket.',
'63 (REDCap CCB score wording): confirmed fixed.',
'64 (Hyflock DCSync sign): confirmed fixed, matches the 4662 row.',
'65 (REDCap uncited product sentence): confirmed, sentence removed.',
'66 (REDCap CVE-2026-113591): confirmed fixed in body and cves[].',
'68 (Hyflock AI attack platform): confirmed fixed in body and summary.',
'69 (Hyflock FortiOS CVE ids): confirmed fixed; both ids on the page and in KEV.',
'73 (REDCap action): confirmed fixed.',
'76 (Hyflock ransom-note printing): applied, but the edit left a garbled sentence (F11).',
'96 (Samba trixie build): confirmed fixed in action, cves[].fixed, section and record summary.'],
'coverage':'1 F10 (a cut by this fire on the vCenter entry); run-wide missed-angle checks belong to shard s1.',
'retro':[
'The CERT-Bund "unpatched" clause costs a hunt: the cached CSAF has no patch field, only the feed title ([UNGEPATCHT]) carries it; a passage from the feed item in the scope row would settle it.',
'Version-dependent workaround names (TLSListen) need the vendor parameter reference, which no scope row points to; a composer check of each named setting against the oldest affected branch would have caught it.'],
'telemetry':'webfetch_calls=0 websearch_calls=3 bridge_fetches=28 urls_checked=34'}
with open(W+'/verification.iter2.s7.notes.yaml','w') as f:
    yaml.safe_dump(notes,f,allow_unicode=True,sort_keys=False,width=1000)

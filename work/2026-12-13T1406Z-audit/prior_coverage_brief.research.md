# Coverage for research — 2026-12-13T1406Z-audit — 89 entries active in the last 14 days. Format: headline | CVEs | entity keys.
# Anything close to a line here: `python3 tools/coverage_lookup.py check 2026-12-13T1406Z-audit <CVE|name|URL>` prints the full record and its id. A match is an update-of or a drop.

France's Treasury directorate breached via a recent critical Microsoft flaw; product and CVE not named, servi… | incident:france-dg-tresor-intrusion-2026-12
Booba ransomware hit a water plant, then the local government behind it, from a segment outside MDR coverage | actor:booba,incident:booba-water-plant-local-government-2026-11 +2
Czech Interior Ministry shuts its network after a cyberattack; vector unconfirmed, register services returning | incident:czech-interior-ministry-cyberattack-2026-12
Microsoft IIS CVE-2026-105519 exploited: out-of-band Windows update, separate from NemesIIS | CVE-2026-105519 | product:microsoft-iis
NemesIIS: one unauthenticated request runs code on IIS with ASP.NET on .NET Framework; exploited, ransomware… | CVE-2026-142748,CVE-2026-145705 | product:microsoft-iis,product:microsoft-net-framework +4
HashiCorp CI compromise: secret-stealing workflows in 12 repositories; HCP Terraform suspended after unauthor… | incident:hashicorp-ci-compromise-2026-12
FortiManager CVE-2026-147577 exploited, may allow unauthenticated code execution; fixed in 8.0.3 and 7.6.9 | CVE-2026-147577,CVE-2026-149137 | product:fortinet-fortimanager,product:fortinet-fortianalyzer
Six countries' immigration systems exposed visa, passport and migration data; Federal Councillor Cassis's pub… | incident:immigration-systems-god-mode-at-the-border-2026-12
Bedag, the Canton of Bern's IT provider, reports an AI-supported cyberattack and disconnects specialist appli… | incident:bedag-informatik-cyberattack-2026-12
Microsoft details Secret Blizzard's ShadowWraith and FrostyStash .NET implants and GUID-keyed FrostyMorph obf… | actor:secretblizzard,campaign:turla-stockstay +3
Jira Data Center 10.3.26 and 11.3.12: unauthenticated file read has a public PoC and reported probing | CVE-2026-21606,CVE-2026-21607 | product:atlassian-jira-software-data-center
NetScaler CTX697390 fixes twelve flaws; update ADC and Gateway to 14.1-73.64 or 13.1-64.43 | CVE-2026-141110,CVE-2026-141111,CVE-2026-141112 +3 | product:citrix-netscaler,product:citrix-netscaler-svm +1
Apache httpd 2.4.72 fixes the critical mod_http2 race CVE-2026-137827; a crash reproducer and RCE write-up ar… | CVE-2026-137827,CVE-2026-130807 | product:apache-http-server,product:apache-mod-h2 +1
Magnolia CMS CVE-2026-141170: unauthenticated code execution through public forms; apply the service packs | CVE-2026-141170 | product:magnolia-cms,product:magnolia-dx-core
CISA lists the Vite dev-server flaw CVE-2026-140097 as exploited; update and keep dev servers off routable ad… | CVE-2026-140097 | product:vite
FortiWeb CVE-2026-142383: pre-auth admin bypass, patched; Fortinet and NCSC-CH disagree on exploitation | CVE-2026-142383 | product:fortinet-fortiweb
PAN-OS CVE-2026-0342: exploit attempts on SAML-enabled firewalls; hotfixes out, some branches pending | CVE-2026-0342 | product:palo-alto-networks-pan-os
PHP2Shell: Xerox fixes AltaLink 82xx/81xx, EC81xx and VersaLink; WorkCentre gets an interim patch, Fiery due… | CVE-2026-109618,CVE-2026-109619 | tool:php2shell,product:php +6
Nestlé is investigating an incident two extortion groups claim; leaked samples hold Entra ID directory records | actor:emperador,actor:the-cabal +1
CrowdStrike: VAPOR PANDA runs ARTEX against about 290 organisations, European foreign ministries among them | actor:vapor-panda,malware:bloodalchemy +1
Danfoss AK-SM 800A: six unpatched pre-auth RCE flaws, Strict mode does not remove them; France blames IRGC | CVE-2026-129713,CVE-2026-127057,CVE-2025-41450 +2 | incident:danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack-2026-10,actor:shahid-kaveh +6
DGFiP stolen-credential intrusion: CNIL formal notice finds no MFA on two portals, personal PCs, no bulk-quer… | incident:france-dgfip-tax-breach-2026-08,actor:zerobytes +7
N-central: servers to Hotfix 5, Agents and Probes to Hotfix 4; 4EverAble2Shell exploited, PoCs public | CVE-2026-125883,CVE-2026-125881,CVE-2026-125878 +31 | incident:n-able-n-central-able2shell-disclosure-2026-11
SOCRadar: affiliate server holds FortiGate admin sessions; a daily stitch recreates a hidden super_admin | campaign:contracon-ransomware-affiliate-2026-12,product:fortinet-fortigate +2
Mitel MiCollab and MiVB SVI flaws exploited, no update as of 2026-12-10; apply the service-impacting hardening | product:mitel-micollab,product:mitel-mivoice-business-solution-virtual-instance-mivb-svi
NFS2ROOT: Linux nfsd pre-auth heap overflow, root shell claimed; no generic Ubuntu 24.04 or 22.04 kernel yet;… | CVE-2026-99362 | trend:nfs2root-linux-nfsd-cve-2026-99362,product:linux-kernel +3
Exchange OWA flaw CVE-2026-145693 exploited, no update yet; confirm the May emergency mitigation is in place | CVE-2026-145693 | product:microsoft-exchange-server
PLUME CASTLE: NetScaler bootkit survives upgrades; stolen ASP.NET keys and a SharePoint zero-day reopen patch… | CVE-2026-56164 | actor:plume-castle,malware:flashhill +4
Infomaniak: backup download concerning a few hundred customer accounts; encryption key reached, data treated… | incident:infomaniak-webhosting-database-backup-download-2026-12,product:infomaniak-web-hosting
CODESYS Control: unauthenticated RCE (9.8), two public PoCs, Linux fix due December; restrict the online serv… | CVE-2026-127148,CVE-2026-127071,CVE-2026-79626 +1 | product:schneider-electric-modicon-m241,product:schneider-electric-modicon-m251 +4
FBI: various actors run ARTEX against many sectors, government included; Microsoft now names six users | actor:storm-0940,actor:unc7228 +11
Apereo CAS RCE likely used in three SSO compromises, about 9,000 TOTP seeds taken; no CVE, update to 7.3.9 or… | product:apereo-cas
PK Softech apparently kept Publica data it had promised in writing to delete; Tamedia says Akira holds about… | incident:pk-softech-publica-cyberattack-2026-09,actor:akira
Java4Shell: OpenJDK Base64 heap overflow chained to pre-auth RCE in Jira and Keycloak; update Java, attempts… | CVE-2026-114938 | product:openjdk,product:oracle-java-se +20
Synology DSM OAuth flaw: one owner reports a NAS taken over a day after the fix; update or deactivate OAuth S… | CVE-2026-120382 | product:synology-diskstation-manager-dsm
Shibboleth SP: unauthenticated forged-session flaw in the default ECP endpoint; update OpenSAML-C or disable… | CVE-2026-145755 | product:shibboleth-service-provider
Dragos: STRUVITE ran TURNTAG against about 300 internet-exposed Rockwell PLCs with no exploit or credentials | malware:turntag,actor:struvite
Linux kernel CVE-2026-52910 (BPF reuseport race) now on CISA KEV; EUVD record dates from 2026-06-19 | CVE-2026-52910 | product:linux-kernel
TeamViewer CVE-2026-125690: code-execution chain fixed (15.84.7 on desktop); no exploitation known, details w… | CVE-2026-125690 | product:teamviewer-full-client,product:teamviewer-host +2
Cisco Secure Email Gateway CVE-2026-131530 exploited: a crafted email could run code as root; update the engi… | CVE-2026-131530 | product:cisco-secure-email-gateway,product:cisco-asyncos
F5 BIG-IP APM CVE-2026-145717 exploited: unauthenticated code execution when a VDI profile is configured | CVE-2026-145717 | product:f5-big-ip-access-policy-manager-apm,product:f5-big-ip
Three off-the-shelf AI agents ran almost the entire card-theft campaign, from discovery to checkout-page skim… | tool:hermes-ai-agent,tool:strix-ai-pentest +3
Poisoned ExtendThemes feeds make Kubio create hidden WordPress administrators; plugins closed, no fix to down… | incident:extendthemes-poisoned-notification-feeds-2026-12
BACS counts twelve AI-agent attack reports, six on cantonal authorities; critical updates within 24 hours
Fixed on 20 July, identified on 13 August, probed from 28 July: a CVE-keyed patch process never saw this one… | CVE-2026-73570 | product:zimbra-collaboration,malware:elock
PHP 8.5.13, 8.4.28, 8.3.37, 8.2.36: FPM request smuggling to code execution; the open session flaw is fixed | CVE-2026-129289,CVE-2026-115560,CVE-2026-126714 +5 | product:php,product:cisco-expressway-series +4
Cacti 1.2.31 4HTTP2ROOT exploited per watchTowr: apply the 1.2.31 branch fix, disable guest, restrict the UI | product:cacti,tool:4http2root
Cisco SD-WAN Manager admin bypass: exploited, now a public Metasploit module; no workaround, fixes per train | CVE-2026-76504 | product:cisco-catalyst-sd-wan-manager
CyberAv3ngers staged multi-vendor PLC access from rented VPS hosts, one in Switzerland; remove PLCs from the… | actor:cyberav3ngers
vBulletin: one unauthenticated POST gives RCE, PoC public; install Patch Level 1 or block the route | CVE-2026-137330 | product:vbulletin,trend:vbulletin2shell-cve-2026-137330
DeadTag: expired tag domains send visitors to iPhone exploit kits; opening the page is enough on vulnerable i… | campaign:deadtag,tool:coruna +1
Azure APIM Classic CVE-2026-139934 exploited, secrets exposed; NSM: rotate every secret, Microsoft: on expose… | CVE-2026-139934 | incident:azure-api-management-classic-secrets-exposure-2026-11
Mitel MiCollab AWV flaws exploited; CERT-FR knows of compromises, NCSC-NL says patched servers may be hit too | CVE-2026-133323,CVE-2026-133303,CVE-2026-133275 +2 | product:mitel-micollab
Brotli flaw on CISA KEV: Siemens now fixes UMC, TIA Administrator, WinCC OA 3.21; WinCC V7/V8, Teamcenter unf… | CVE-2026-111497 | product:siemens-desigo-cc,product:siemens-industrial-edge +24
nginx2root: five unauthenticated flaws reach worker RCE, Rapid7 PoC public; update to 1.31.10, 1.30.8, Plus 3… | CVE-2026-123007,CVE-2026-123633,CVE-2026-123634 +8 | product:f5-nginx-open-source,product:f5-nginx-plus +14
GL.iNet GoodCloud exploited: the cloud fix leaves routers and KVMs infected; install the model's security fir… | incident:glinet-goodcloud-device-compromise-2026-11,product:gl-inet-goodcloud +5
AEM Forms on JEE: KEV-listed pre-auth code execution now has a Metasploit module; update to 6.5.0-0108 | CVE-2025-54253,CVE-2025-54254 | product:adobe-experience-manager-forms-on-jee
PingIDM: script execution and a privilege bypass both added to CISA KEV, with no source detailing the exploit… | CVE-2026-80325,CVE-2026-80326 | product:ping-identity-pingidm
Confluence Data Center: Axis RCE (Remote API on) exploited in the wild, Metasploit module public; update to 9… | CVE-2026-90436 | product:atlassian-confluence-data-center
Zimbra: 26 of 32 Rapid7-disclosed flaws unfixed in ZCS 10.1.22; hunt loginAs grants after upgrading | CVE-2026-93627,CVE-2026-93628,CVE-2026-93629 +29 | product:zimbra-collaboration
Device-code phishing against Microsoft 365 in Switzerland: Vaud and BACS report cases; one lure sent to 1,000+ | campaign:m365-device-code-phishing-romandie-2026-11,product:microsoft-365
Zimbra OnlyOffice flaws reach command execution; Rapid7 lists no complete fix for CVE-2026-93643 in ZCS 10.1.… | CVE-2026-93643,CVE-2026-93646 | product:zimbra-collaboration
TeamCity On-Premises CVE-2026-136858: build-agent takeover, exploitation attempts seen; update or patch | CVE-2026-136858 | product:jetbrains-teamcity-on-premises
Acronis Backup plugin for cPanel & WHM is exploited and on CISA KEV; update the Plesk extension too | CVE-2026-87887 | product:acronis-backup-plugin-for-cpanel-whm-linux,product:acronis-backup-extension-for-plesk-linux
Q-Dir and DesktopOK tampered: Python RAT, then a native backdoor on some hosts; reinstalling removes neither | incident:softwareok-q-dir-desktopok-tampered-installers-2026-11,malware:devicesync +2
Unit 42: AI agents behind web shells in 10+ campaigns; hunt 1.4 s command gaps and ===[Title]=== headers | tool:cyberstrikeai,tool:artex +2
Veeam fixes eleven flaws in the backup console and its monitoring platform, CCCS says two console flaws are e… | CVE-2026-64633,CVE-2026-58073,CVE-2026-58072 +8
ARTEX operator server exposed: SQL injection, xp_cmdshell, linked-server abuse seen; alert in the database ti… | tool:artex,tool:adaptixc2
Zammad: exploited session-leak RCE and root escalation; 7.2.4 and 7.3.1 of 2026-12-02 supersede 7.2.3 | CVE-2026-102489,CVE-2026-102490 | product:zammad,tool:artex +1
Xen Orchestra: unauthenticated updater route gives root RCE; LDAP sign-in bypass has a public PoC; update | product:xen-orchestra-appliance
Accenture: ARTEX-style intrusion abused password reset, MFA enrolment and an APIM key; alert on the sequence | tool:artex,tool:scopeweaver +1
SAP Portal CVE-2025-42884: unauthenticated request can reach RCE, exploited; apply Notes 3660969 and 3660659 | CVE-2025-42884 | product:sap-netweaver-enterprise-portal
BabidiGhost AI agent took over 1,093 Metabase servers and swept Swiss hosts to 2026-11-25; check Metabase adm… | actor:babidighost,actor:blackhatsect0r +1
pCloud Pass: attackers gained access to an encrypted vault copy on 2026-11-27; the flaw is unnamed | incident:pcloud-pass-intrusion-2026-11,product:pcloud-pass
Entra access packages: eligibility and ID Governance roles chain into Global Administrator; audit both role p… | product:microsoft-entra-id-governance
WP Rocket CVE-2026-125812: unauthenticated PHP file write exploited; 3.15 to 3.24.1 affected, update to 3.24.2 | CVE-2026-125812 | product:wp-media-wp-rocket
PXECUTE: EDK II PXE overflow gives pre-boot code execution past Secure Boot; fixes expected to take months, l… | CVE-2026-97631 | product:tianocore-edk-ii
Microsoft: AI-assisted Linux intrusion at an ISP through PHP shells, plus seven similar cases; hunt command b… | tool:cyberstrikeai,tool:artex
PPLhost: public PoC turns local admin into PPL code to kill protected EDR processes or dump LSASS; no fix sta… | tool:pplhost,product:microsoft-windows
HPE Central On-Premises: hard-coded SSH login (10.0) among 12 flaws at 9.0 or above; update to 2.5.8.13 | CVE-2026-137285,CVE-2026-137286,CVE-2026-137287 +18 | product:hpe-networking-central-on-premises
React2Keys: automated React2Shell campaign steals cloud, AI and database secrets; patching does not evict, ro… | CVE-2025-55182 | campaign:react2keys
Crew staged a Swiss tax office's AD database; CloudSEK ties it to a Rhysida affiliate, Hunt.io names no group | product:microsoft-active-directory,actor:rhysida
TPG Geneva: webshop incident may have exposed customer data now used in phishing; evomoov platforms offline | incident:tpg-geneva-webshop-data-leak-phishing-2026-11
NoMachine Personal Edition 10.2.3 Windows installer trojanised for about 20 hours on 19 and 20 November | incident:nomachine-personal-edition-windows-installer-compromise-2026-11,product:nomachine-personal-edition
PolinRider: forged backdated commits, npm hijacks and a fake recruiter run a loader at build or folder open | campaign:polinrider
OptimJack: Optimizely names the exploited signup-flow flaw; Report URI counts 178 organisations, Zscaler 450+… | CVE-2026-132224 | campaign:optimjack-poisoned-vendor-scripts-2026-11,tool:coruna +1
Joomla Events Booking SQL injection CVE-2026-133342 exploited before the fix: update to 5.12.0 or 4.9.7 | CVE-2026-133342 | product:joomla-events-booking
Broadcom VMSA-2026-0011: second vCenter auth bypass and ESX I/O filter RCE, all 9.8; the earlier fix does not… | CVE-2026-123903,CVE-2026-123910,CVE-2026-123911 +1 | product:vmware-vcenter-server,product:vmware-esxi +3
CSIRT Italia: AI-agent mass compromise seen in Italy with four tools; patch exposed systems now, detect by se… | tool:artex,tool:cyberstrikeai +2

## Borderline drops of the last 3 days' intel fires (subject only: `check <CVE|name>` prints the reason and the reopen condition. Do not re-research unless the stated reason no longer holds)
2026-12-13T0356Z-intel: Australia AI-enabled attack wave and the Tasmanian government incident
2026-12-13T0356Z-intel: South Tyrol SIAG cyberattack (S4)
2026-12-13T0356Z-intel: UK Atomic Energy Authority cyberattack
2026-12-13T0356Z-intel: Dronetag breach (S3)
2026-12-13T0356Z-intel: US state-government portal outages (Maryland and others)
2026-12-13T0356Z-intel: Nestlé third claimant (Onslaught)
2026-12-13T0356Z-intel: French Health and Labour ministries hosting-platform attack (6 December)
2026-12-13T0356Z-intel: SolarWinds Web Help Desk, Unbound 1.26.3, Cisco Finesse CVE-2026-20362, MediaTek mt_wifi and the window's EUVD 9.0+ records
2026-12-13T0356Z-intel: Klinikum Chemnitz (communal hospital) and the Nightmare Eclipse claim
2026-12-12T0356Z-intel: Fortinet FortiMail FG-IR-26-281 CVE-2026-142384
2026-12-12T0356Z-intel: PaperCut December bulletin CVE-2026-94182
2026-12-12T0356Z-intel: Samba 4.25.3, 4.24.10 and 4.23.14 (CVE-2026-120972, CVE-2026-110538)
2026-12-12T0356Z-intel: Craft CMS CVE-2026-149920
2026-12-12T0356Z-intel: Drupal 10 end of life
2026-12-12T0356Z-intel: Federal Council Army support policy and the E-CSC founding (NCSC-CH, 2026-12-11)
2026-12-12T0356Z-intel: Alsbach-Haehnlein ransomware (hessenschau)
2026-12-12T0356Z-intel: iVerify DarkSword and Coruna
2026-12-12T0356Z-intel: CGI Advantage and US state systems
2026-12-12T0356Z-intel: GitLab hidden AI block
2026-12-12T0356Z-intel: ARTEX Cyber Command breach reports
2026-12-12T0356Z-intel: Mobiliar (private insurer)
2026-12-12T0356Z-intel: Fenaco (private cooperative, single BauernZeitung relay)
2026-12-12T0356Z-intel: Greek ministry cyber wave
2026-12-12T0356Z-intel: Nestlé third claimant (Onslaught)
2026-12-12T0356Z-intel: Publica
2026-12-12T0356Z-intel: Abacus Research and the SRF energy-sector cybersecurity centre
2026-12-11T0355Z-intel: Citrix NetScaler CTX697390 (four critical flaws)
2026-12-11T0355Z-intel: GitHub final report on the May incident
2026-12-11T0355Z-intel: AD FS CVE-2026-96222
2026-12-11T0355Z-intel: Java4Shell in Broadcom Data Center Security Manager
2026-12-11T0355Z-intel: Webmin CVE-2026-149213
2026-12-11T0355Z-intel: Orange Cyberdefense Security Navigator 2027
2026-12-11T0355Z-intel: Ivanti ITSM CVE-2026-126124 honeypot hits
2026-12-11T0355Z-intel: Citizen Lab Paragon spyware on a Thai opposition leader
2026-12-11T0355Z-intel: Group-IB CyberSuperman
2026-12-11T0355Z-intel: Sophos ARTEX experiment
2026-12-11T0355Z-intel: orjson disclosure (Trail of Bits)
2026-12-11T0355Z-intel: Chaos ransomware takedown
2026-12-11T0355Z-intel: QuartzLine
2026-12-11T0355Z-intel: Rhätische Bahn booking-platform breach
2026-12-11T0355Z-intel: AIM Consulting SA (S4)
2026-12-11T0355Z-intel: Abacus Research AG, tagesschau passport data case, Swiss Post and Wiz, ITDZ Berlin, Mailjet in Clermont-Ferrand, CSIRT Italia bulletins, Kimi and Mythos (S2)
2026-12-11T0355Z-intel: cyderes NemesIIS blog
2026-12-10T0355Z-intel: F5 AI Guardrails CVE-2026-144435 (KEV) [CVE-2026-23871]
2026-12-10T0355Z-intel: Microsoft December Patch Tuesday bundle [CVE-2026-118158, CVE-2026-132575, CVE-2026-130196, CVE-2026-136562]
2026-12-10T0355Z-intel: Entra Connect Syncjacking CVE-2026-20961
2026-12-10T0355Z-intel: Apache httpd 2.4.72 CVE-2026-137827
2026-12-10T0355Z-intel: WatchGuard CVE-2026-93887 and CVE-2026-129093
2026-12-10T0355Z-intel: Ivanti ITSM and vTM CVE-2026-126124 and CVE-2026-141275
2026-12-10T0355Z-intel: Adobe ColdFusion APSB26-192 CVE-2026-130526
2026-12-10T0355Z-intel: Exim 4.100.3 CVE-2026-141382
2026-12-10T0355Z-intel: VirtueMart 4.8.11 backdoor
2026-12-10T0355Z-intel: FortiWeb CVE-2026-142383
2026-12-10T0355Z-intel: Abacus Research AG attack (S4)
2026-12-10T0355Z-intel: IONOS, InterNetX, SchlundTech and Strato intrusion
2026-12-10T0355Z-intel: Post-quantum lattice statements (Federal Council answer 26.8231, ANSSI, ENISA, CERT-AGID)
2026-12-10T0355Z-intel: UNHCR iRHIS incident
2026-12-10T0355Z-intel: JPCERT AI-resource hijacking
2026-12-10T0355Z-intel: ARTEX host-artifact detail (S3)
2026-12-10T0355Z-intel: Fortra incident behind the Cobalt Strike licence revocation
2026-12-10T0355Z-intel: Emperador BYOVD tooling (S3)
2026-12-10T0355Z-intel: Zscaler Cairn report
2026-12-10T0355Z-intel: NHN Cloud hypervisor and GPU container escape
2026-12-10T0355Z-intel: Accenture UNC6671 Work Panel
2026-12-10T0355Z-intel: AhnLab annual threat report
2026-12-10T0355Z-intel: Huntress Drupal module web shell (S3)
2026-12-10T0355Z-intel: US state unemployment portal wave (S4)
2026-12-10T0355Z-intel: INC Ransom claims on Maerki Baumann and Selvi (S4)
2026-12-10T0355Z-intel: Helsana portal takeover (S4)
2026-12-10T0355Z-intel: Chrome distrust of P-256 CA keys and the OpenAI and Anthropic cryptography statement
2026-12-10T0355Z-intel: AWS MadPot 12-month review and Nokia Threat Intelligence Report 2026
2026-12-10T0355Z-intel: Linux kernel CVE-2026-98432 and the Netlogon entry
2026-12-10T0355Z-intel: LG Energy Solution and LG CNS

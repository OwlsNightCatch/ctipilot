# Coverage for research — 2026-12-06T1406Z-audit — 85 entries active in the last 14 days. Format: headline | CVEs | entity keys.
# Anything close to a line here: `python3 tools/coverage_lookup.py check 2026-12-06T1406Z-audit <CVE|name|URL>` prints the full record and its id. A match is an update-of or a drop.

Infomaniak: fewer than 0.2 % of customers potentially hit by a hosted-site database backup download, detected… | incident:infomaniak-webhosting-database-backup-download-2026-12,product:infomaniak-web-hosting
GL.iNet GoodCloud exploited: the cloud fix leaves routers and KVMs infected; install the model's security fir… | incident:glinet-goodcloud-device-compromise-2026-11,product:gl-inet-goodcloud +5
AEM Forms on JEE: KEV-listed pre-auth code execution now has a Metasploit module; update to 6.5.0-0108 | CVE-2025-54253,CVE-2025-54254 | product:adobe-experience-manager-forms-on-jee
PingIDM: script execution and a privilege bypass both added to CISA KEV, with no source detailing the exploit… | CVE-2026-80325,CVE-2026-80326 | product:ping-identity-pingidm
Confluence Data Center: Axis RCE (Remote API on) exploited in the wild, Metasploit module public; update to 9… | CVE-2026-90436 | product:atlassian-confluence-data-center
Cisco SD-WAN Manager admin bypass: exploited, now a public Metasploit module; no workaround, fixes per train | CVE-2026-76504 | product:cisco-catalyst-sd-wan-manager
CODESYS Control: unauthenticated RCE (9.8), Linux fix due December; CSIRT Italia flags a public PoC | CVE-2026-127148,CVE-2026-127071,CVE-2026-79626 +1
Zimbra: 26 of 32 Rapid7-disclosed flaws unfixed in ZCS 10.1.22; hunt loginAs grants after upgrading | CVE-2026-93627,CVE-2026-93628,CVE-2026-93629 +29 | product:zimbra-collaboration
Device-code phishing against Microsoft 365 in Switzerland: Vaud and BACS report cases; one lure sent to 1,000+ | campaign:m365-device-code-phishing-romandie-2026-11,product:microsoft-365
Zimbra OnlyOffice flaws reach command execution; Rapid7 lists no complete fix for CVE-2026-93643 in ZCS 10.1.… | CVE-2026-93643,CVE-2026-93646 | product:zimbra-collaboration
Azure APIM Classic CVE-2026-139934 exploited, secrets exposed; NSM: rotate every secret, Microsoft: on expose… | CVE-2026-139934 | incident:azure-api-management-classic-secrets-exposure-2026-11
Mitel MiCollab and MiVB SVI flaws exploited, no update as of 2026-12-04; apply the service-impacting hardening | product:mitel-micollab,product:mitel-mivoice-business-solution-virtual-instance-mivb-svi
TeamCity On-Premises CVE-2026-136858: build-agent takeover, exploitation attempts seen; update or patch | CVE-2026-136858 | product:jetbrains-teamcity-on-premises
NFS2ROOT: Linux nfsd pre-auth heap overflow, root shell claimed; fixed in RHEL 9 and 10, not Ubuntu; limit TC… | CVE-2026-99362 | trend:nfs2root-linux-nfsd-cve-2026-99362,product:linux-kernel +3
Acronis Backup plugin for cPanel & WHM is exploited and on CISA KEV; update the Plesk extension too | CVE-2026-87887 | product:acronis-backup-plugin-for-cpanel-whm-linux,product:acronis-backup-extension-for-plesk-linux
Q-Dir and DesktopOK tampered: Python RAT, then a native backdoor on some hosts; reinstalling removes neither | incident:softwareok-q-dir-desktopok-tampered-installers-2026-11,malware:devicesync +2
Unit 42: AI agents behind web shells in 10+ campaigns; hunt 1.4 s command gaps and ===[Title]=== headers | tool:cyberstrikeai,tool:artex +2
Veeam fixes eleven flaws in the backup console and its monitoring platform, CCCS says two console flaws are e… | CVE-2026-64633,CVE-2026-58073,CVE-2026-58072 +8
Java4Shell: OpenJDK Base64 heap overflow chained to pre-auth RCE in Jira and Keycloak; update Java, attempts… | CVE-2026-114938 | product:openjdk,product:oracle-java-se +18
nginx2root: five unauthenticated flaws reach worker RCE, Rapid7 PoC public; update to 1.31.10, 1.30.8, Plus 3… | CVE-2026-123007,CVE-2026-123633,CVE-2026-123634 +8 | product:f5-nginx-open-source,product:f5-nginx-plus +15
Mitel MiCollab AWV flaws exploited; CERT-FR knows of compromises, NCSC-NL says patched servers may be hit too | CVE-2026-133323,CVE-2026-133303,CVE-2026-133275 +2 | product:mitel-micollab
vBulletin: one unauthenticated POST gives RCE, PoC public; install Patch Level 1 or block the route | CVE-2026-137330 | product:vbulletin,trend:vbulletin2shell-cve-2026-137330
ARTEX operator server exposed: SQL injection, xp_cmdshell, linked-server abuse seen; alert in the database ti… | tool:artex,tool:adaptixc2
Zammad: exploited session-leak RCE and root escalation; 7.2.4 and 7.3.1 of 2026-12-02 supersede 7.2.3 | CVE-2026-102489,CVE-2026-102490 | product:zammad,tool:artex +1
Xen Orchestra: unauthenticated updater route gives root RCE; LDAP sign-in bypass has a public PoC; update | product:xen-orchestra-appliance
Accenture: ARTEX-style intrusion abused password reset, MFA enrolment and an APIM key; alert on the sequence | tool:artex,tool:scopeweaver +1
SAP Portal CVE-2025-42884: unauthenticated request can reach RCE, exploited; apply Notes 3660969 and 3660659 | CVE-2025-42884 | product:sap-netweaver-enterprise-portal
BabidiGhost AI agent took over 1,093 Metabase servers and swept Swiss hosts to 2026-11-25; check Metabase adm… | actor:babidighost,actor:blackhatsect0r +1
Per SRF, BACS counts ten AI-agent attack reports, six on cantonal authorities; critical updates within 24 hou…
pCloud Pass: attackers gained access to an encrypted vault copy on 2026-11-27; the flaw is unnamed | incident:pcloud-pass-intrusion-2026-11,product:pcloud-pass
Shibboleth SP: unauthenticated forged-session flaw in the default ECP endpoint; update OpenSAML-C or disable… | product:shibboleth-service-provider
DeadTag: expired tag domains send visitors to iPhone exploit kits; opening the page is enough on vulnerable i… | campaign:deadtag,tool:coruna +1
Entra access packages: eligibility and ID Governance roles chain into Global Administrator; audit both role p… | product:microsoft-entra-id-governance
WP Rocket CVE-2026-125812: unauthenticated PHP file write exploited; 3.15 to 3.24.1 affected, update to 3.24.2 | CVE-2026-125812 | product:wp-media-wp-rocket
PXECUTE: EDK II PXE overflow gives pre-boot code execution past Secure Boot; fixes expected to take months, l… | CVE-2026-97631 | product:tianocore-edk-ii
Microsoft: AI-assisted Linux intrusion at an ISP through PHP shells, plus seven similar cases; hunt command b… | tool:cyberstrikeai,tool:artex
PPLhost: public PoC turns local admin into PPL code to kill protected EDR processes or dump LSASS; no fix sta… | tool:pplhost,product:microsoft-windows
HPE Central On-Premises: hard-coded SSH login (10.0) among 12 flaws at 9.0 or above; update to 2.5.8.13 | CVE-2026-137285,CVE-2026-137286,CVE-2026-137287 +18 | product:hpe-networking-central-on-premises
React2Keys: automated React2Shell campaign steals cloud, AI and database secrets; patching does not evict, ro… | CVE-2025-55182 | campaign:react2keys
CyberAv3ngers staged multi-vendor PLC access from rented VPS hosts, one in Switzerland; remove PLCs from the… | actor:cyberav3ngers
N-central: Hotfix 3 fixes 17 more CVEs and blocks the Legacy API; 4EverAble2Shell exploited; upgrade Agents t… | CVE-2026-125883,CVE-2026-125881,CVE-2026-125878 +23 | incident:n-able-n-central-able2shell-disclosure-2026-11
Crew staged a Swiss tax office's AD database; CloudSEK ties it to a Rhysida affiliate, Hunt.io names no group | product:microsoft-active-directory,actor:rhysida
TPG Geneva: webshop incident may have exposed customer data now used in phishing; evomoov platforms offline | incident:tpg-geneva-webshop-data-leak-phishing-2026-11
F5 BIG-IP: six unauth CVSS 9.8 TMM overflows, fixed only by engineering hotfixes; check iRule and APM use | CVE-2026-123637,CVE-2026-116953,CVE-2026-120285 +3 | product:f5-big-ip,product:f5-big-ip-access-policy-manager-apm +1
NoMachine Personal Edition 10.2.3 Windows installer trojanised for about 20 hours on 19 and 20 November | incident:nomachine-personal-edition-windows-installer-compromise-2026-11,product:nomachine-personal-edition
Splunk Enterprise: unauthenticated REST bypasses accept an empty pass4SymmKey (CVSS 9.4, 9.1); set the key, u… | CVE-2026-76536,CVE-2026-76535,CVE-2026-131192 +2 | product:splunk-enterprise
Brotli flaw on CISA KEV: Siemens now fixes UMC, TIA Administrator, WinCC OA 3.21; WinCC V7/V8, Teamcenter unf… | CVE-2026-111497 | product:siemens-desigo-cc,product:siemens-industrial-edge +24
PolinRider: forged backdated commits, npm hijacks and a fake recruiter run a loader at build or folder open | campaign:polinrider
OptimJack: Optimizely names the exploited signup-flow flaw; Report URI counts 178 organisations, Zscaler 450+… | CVE-2026-132224 | campaign:optimjack-poisoned-vendor-scripts-2026-11,tool:coruna +1
Danfoss AK-SM 800A hidden 'code-of-the-day' login is on CISA's exploited list; two post-auth flaws follow | CVE-2025-41450,CVE-2025-41451,CVE-2025-41452 | product:danfoss-ak-sm-800a
Danfoss AK-SM 800A: six unpatched pre-auth RCE flaws, Strict mode does not remove them; France blames IRGC | CVE-2026-129713,CVE-2026-127057,CVE-2025-41450 +2 | incident:danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack-2026-10,actor:shahid-kaveh +6
Joomla Events Booking SQL injection CVE-2026-133342 exploited before the fix: update to 5.12.0 or 4.9.7 | CVE-2026-133342 | product:joomla-events-booking
SEPPmail 15.1.2 fixes unauthenticated GINA account takeover (9.3) and ten more flaws; update the gateway | CVE-2026-130637,CVE-2026-124840,CVE-2026-124843 +8 | product:seppmail-secure-e-mail-gateway
Synology DSM OAuth API flaw lets anyone read or write NAS files; update to 7.4.1-90080-2 or 7.3.2-86009-6 | CVE-2026-120382 | product:synology-diskstation-manager-dsm
Broadcom VMSA-2026-0011: second vCenter auth bypass and ESX I/O filter RCE, all 9.8; the earlier fix does not… | CVE-2026-123903,CVE-2026-123910,CVE-2026-123911 +1 | product:vmware-vcenter-server,product:vmware-esxi +3
Cacti 1.2.31 4HTTP2ROOT exploited per watchTowr: apply the 1.2.31 branch fix, disable guest, restrict the UI | product:cacti,tool:4http2root
Drupal installer flaws SA-CORE-2026-017 and -019 exploited; update to 11.4.14, 11.3.23, 10.6.23 and run updat… | CVE-2026-132165,CVE-2026-132166,CVE-2026-136716
SAP confirms suspicious activity; GitHub, Project Granite and token theft reported; no customer-data access f… | incident:sap-github-project-granite-2026-11
CSIRT Italia: AI-agent mass compromise seen in Italy with four tools; patch exposed systems now, detect by se… | tool:artex,tool:cyberstrikeai +2
Booba ransomware hit a water plant, then the local government behind it, from a segment outside MDR coverage | actor:booba,incident:booba-water-plant-local-government-2026-11
Kudelski: assessed AI-driven insurer intrusion via onboarding and identity logic, no malware; alert on reques… | incident:kudelski-european-insurer-offensive-ai-intrusion-2026-11
RealVNC CVE-2026-137738: pre-auth UDP flaw can run code, as root on some platforms; update Server to 7.19.1 | CVE-2026-137738 | product:realvnc-server,product:realvnc-viewer
FreeRADIUS 3.2.11, 3.0.29: Critical unauthenticated use-after-free in default EAP-TTLS, TEAP bypasses; upgrade | product:freeradius
GeoServer RCE chain: public PoC, CISA lists two flaws as exploited; update to 3.0.2, 2.28.6 or 2.27.7 | CVE-2026-129244,CVE-2026-129243,CVE-2026-120705 +3 | product:geoserver
CVE-2026-46300 (Fragnesia): CISA lists the Linux kernel root flaw as exploited, chained with PHP2Shell | CVE-2026-46300 | trend:dirty-frag-linux-kernel-page-cache-lpe,tool:php2shell +1
Puppet Enterprise report-deserialization RCE is on CISA KEV; upgrade to 2023.8.13, 2025.12.1 or 2026.0.1 | CVE-2026-115731,CVE-2026-115732 | product:perforce-puppet-enterprise,product:puppet-core
Ruby 4.0.10, 3.4.13, 3.3.14 fix seven memory flaws; Veria's Rails exploit not found yet: update the interpret… | CVE-2026-132825 | product:ruby,product:gitlab +1
FBI: various actors run ARTEX against many sectors, government included; Microsoft now names six users | actor:storm-0940,actor:unc7228 +11
PAN-OS management interfaces rooted via PHP2Shell and a kernel flaw, both exploited per Palo Alto: hotfix, th… | CVE-2026-109618,CVE-2026-46300,CVE-2026-109619 | product:php,product:palo-alto-networks-pan-os +5
Juniper Session Smart Conductor: unauthenticated root command injection exploited; upgrade to 7.0.5, 7.1.7 or… | CVE-2026-103406,CVE-2026-103409 | product:juniper-session-smart-conductor,product:juniper-session-smart-router
1Password breach via an employee GitHub account exported customer records; vaults not affected | incident:1password-employee-github-account-backend-compromise-2026-11,product:1password
Okta: AI agents sign up with mail.tm; its rotating domain will very likely outdate blocklists within weeks | tool:artex,tool:cyberstrikeai +4
Rejetto HFS pre-auth session forgery reaches code execution and is exploited since 2026-10-02; update to 3.2.1 | CVE-2026-61500 | actor:gt13,product:rejetto-hfs
vCenter auth bypass exploited since September; Metasploit module in public review: patch to 9.1.2, 9.0.2.0300… | CVE-2026-123890,CVE-2026-123891,CVE-2026-123892 +2 | actor:verdantbamboo,product:vmware-vcenter-server +8
GT13 holds Check Point management servers at 22 organisations; patching does not evict it, check audit logs | CVE-2026-16232,CVE-2026-61500 | actor:gt13,product:check-point-security-management-server +2
Project Zero: one-bit change loads untrusted .NET assemblies past UMCI; fixed in October, PPL bypass expected… | CVE-2026-108398,CVE-2026-87268 | product:microsoft-net-framework,product:oracle-vm-virtualbox
Symantec: 41 likely AI-authored PowerShell modules ran under an IIS web shell and exfiltrated through DNS loo… | incident:african-stock-exchange-ai-authored-toolkit-2026-09,actor:witchetty
N-able Mail Assure SSRF CVE-2026-134624 is on CISA KEV after a hosted-cloud breach; revoked tokens need reiss… | CVE-2026-134624 | incident:n-able-mail-assure-spamexperts-hosted-cloud-breach-2026-11
Entra Connect Health API flaw exploited: admin email addresses read; Microsoft warns of targeted phishing | incident:microsoft-entra-connect-health-api-tenant-metadata-2026-11
Kaspersky: ShadowCloud's GitDoor and GraphDoor hide C2 in GitHub and Microsoft Graph, planted via a MeshCentr… | campaign:operation-shadowcloud,malware:gitdoor +3
Ghostscript CVE-2026-125396: print jobs, Roundcube attachments and upload forms reach the sandbox escape; upd… | CVE-2026-125396 | tool:upload2shell,product:ghostscript +2
Timeroasting leaves no logon event; Huntress shows the signal that holds is a host requesting another account…
Microsoft's agent-framework on PyPI carried a Python-startup stealer in 1.26.1 and 1.26.2; hash-lock the tree… | incident:microsoft-agent-framework-pypi-compromise-2026-11
RIKEN Fugaku: intruder entered via the public status dashboard, exfiltrated 430 SSH private keys, tried some… | incident:riken-fugaku-rikyu-unauthorized-access-2026-11
MONAI Label CVE-2026-133968 exploited since September: upgrade to 0.8.6; authentication is off by default | CVE-2026-133968 | product:monai-label,tool:cairn-exploitation-engine

## Borderline drops of the last 3 days' intel fires (subject only: `check <CVE|name>` prints the reason and the reopen condition. Do not re-research unless the stated reason no longer holds)
2026-12-06T0355Z-intel: FBI PSA I-120526-PSA (2026-12-05) as an update of the ARTEX entry
2026-12-06T0355Z-intel: InfoGuard Labs Lenovo ThinkPad Hybrid USB-C dock firmware (S1)
2026-12-06T0355Z-intel: Greece GGPS and myAADE intrusion (S2)
2026-12-06T0355Z-intel: Planet IC Schwerin AI statement, regulator inspection and customer checklist (S2, S4)
2026-12-06T0355Z-intel: MIOU malicious Python MCP servers (S3, Apiiro, StepSecurity, CSA)
2026-12-06T0355Z-intel: Alibaba Cloud API gateway prompt injection against the aliyun CLI (S3)
2026-12-06T0355Z-intel: IONOS Public Cloud unauthorised access (S4)
2026-12-06T0355Z-intel: Gironde Numerique intrusion claimed by BlackHatSect0r (S4)
2026-12-06T0355Z-intel: Mixpanel intrusion (BleepingComputer, 2026-12-05)
2026-12-05T0355Z-intel: Chrome distrust of ECDSA P-256 CA keys from 2027-03-15 (S3, S2)
2026-12-05T0355Z-intel: ZKTeco BioTime PRO CVE-2026-118323 and siblings (S1, Mandiant)
2026-12-05T0355Z-intel: ManageEngine Applications Manager CVE-2026-121827 (S1)
2026-12-05T0355Z-intel: Federal Council key parameters of the critical-infrastructure protection act (S2)
2026-12-05T0355Z-intel: AI-cryptanalysis scare, ANSSI 2030 post-quantum dates (S2)
2026-12-05T0355Z-intel: CHU de Bordeaux data of nearly four million people (S2, S4)
2026-12-05T0355Z-intel: Gironde Numérique (S4)
2026-12-05T0355Z-intel: VulnCheck OpenEMR attacks within 24 hours of 100+ CVEs (S3)
2026-12-05T0355Z-intel: Cato AI Labs ReLeak, three Microsoft 365 Copilot exfiltration chains (S3)
2026-12-05T0355Z-intel: JPCERT/CC CJDoor backdoor on UAT-7810 distribution servers (S3)
2026-12-05T0355Z-intel: Inception listing Roche, AbbVie and AstraZeneca (S4)
2026-12-05T0355Z-intel: G.SKILL download pages serving a backdoored installer (S4)
2026-12-04T0355Z-intel: Roche, Inception extortion claim (S2 and S4, watson, 20 Minuten, heute.at)
2026-12-04T0355Z-intel: Ticino clinics Moncucco and Santa Chiara ransomware-type attack (S4, RSI, laRegione, blue News)
2026-12-04T0355Z-intel: Veeam KB4948 now lists 24 Backup & Replication CVEs (S1) [CVE-2026-108144]
2026-12-04T0355Z-intel: Linux kernel Netfilter conntrack CVE-2026-139281 (S3, Red Hat, Hacker News)
2026-12-04T0355Z-intel: Unit 42 Olympic RAT German-language ClickFix campaign (S3)
2026-12-04T0355Z-intel: Shibboleth Identity Provider 5.3.0 and OIDC OP plugin 4.4.0 advisories (S1)
2026-12-04T0355Z-intel: TeamViewer 15.84 and ITbrain Backup 26.11.1 (S1)
2026-12-04T0355Z-intel: Jira Software Data Center CVE-2026-21606 (S1, Horizon3)
2026-12-04T0355Z-intel: vBulletin2Shell delta (S1) [CVE-2026-137330]
2026-12-04T0355Z-intel: BSI quantum-safe cryptography release of 2026-12-03 (S2)
2026-12-04T0355Z-intel: BACS CSRM and CyRA methods (S2, news.admin.ch)
2026-12-04T0355Z-intel: UK ransom-payment ban for the public sector and mandatory reporting (S2, GOV.UK)
2026-12-04T0355Z-intel: Dobrindt statement on more than one actor behind the supermarket refrigeration attacks (S2, heise/dpa)
2026-12-04T0355Z-intel: Unit 42 Resent-* mail redirect finding, Bito VS Code extension flaw, Talos UAT-10147 ArcGIS chain, Sophos State of Ransomware in Healthcare, Acquia Cloud Platf…
2026-12-04T0355Z-intel: BCV geo-restriction of e-banking logins after the BACS warning (S4)
2026-12-03T0356Z-intel: Joomla core 6.2.1 and 5.4.11 (58 fixes, four Critical-impact core advisories, CVE-2026-123214 and others) and 6.2.2, 5.4.12 (S1)
2026-12-03T0356Z-intel: Swiss wastewater plant office-network intrusion, 20 Minuten 2026-12-03 (S4, single victim-sourced account)
2026-12-03T0356Z-intel: n0n extortion brand and the Italian Ministry of Culture notice (S4, LeMagIT 2026-12-02, SOCRadar)
2026-12-03T0356Z-intel: Flemish recycling-park supplier TWS delta on the BabidiGhost entry (S2, IVBO and Oostende statements)
2026-12-03T0356Z-intel: PolinRider OpenSourceMalware repository finding (S3, update-of the PolinRider entry)
2026-12-03T0356Z-intel: NoName057(16) and the OSCE ministerial council in Lugano (S2 re-check)

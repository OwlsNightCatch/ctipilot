# Coverage for research — 2026-12-02T2329Z-intel — 100 entries active in the last 14 days. Format: headline | CVEs | entity keys.
# Anything close to a line here: `python3 tools/coverage_lookup.py check 2026-12-02T2329Z-intel <CVE|name|URL>` prints the full record and its id. A match is an update-of or a drop.

Unit 42: AI agents behind web shells in 10+ campaigns; hunt 1.4 s command gaps and ===[Title]=== headers | tool:cyberstrikeai,tool:artex +2
Veeam fixes eleven flaws in the backup console and its monitoring platform, CCCS says two console flaws are e… | CVE-2026-64633,CVE-2026-58073,CVE-2026-58072 +8
Java4Shell: OpenJDK Base64 heap overflow chained to pre-auth RCE in Jira and Keycloak; update Java, attempts… | CVE-2026-114938 | product:openjdk,product:oracle-java-se +18
nginx2root: five unauthenticated flaws reach worker RCE, Rapid7 PoC public; update to 1.31.10, 1.30.8, Plus 3… | CVE-2026-123007,CVE-2026-123633,CVE-2026-123634 +8 | product:f5-nginx-open-source,product:f5-nginx-plus +15
Mitel MiCollab AWV flaws exploited; CERT-FR knows of compromises, NCSC-NL says patched servers may be hit too | CVE-2026-133323,CVE-2026-133303,CVE-2026-133275 +2 | product:mitel-micollab
Zimbra: public PoCs for nine flaws, five unfixed in ZCS 10.1.22; hunt loginAs grants after upgrading | CVE-2026-93627,CVE-2026-93628,CVE-2026-93629 +6 | product:zimbra-collaboration
vBulletin: one unauthenticated POST gives RCE, PoC public; install Patch Level 1 or block the route | CVE-2026-137330 | product:vbulletin,trend:vbulletin2shell-cve-2026-137330
ARTEX operator server exposed: SQL injection, xp_cmdshell, linked-server abuse seen; alert in the database ti… | tool:artex,tool:adaptixc2
Zammad: exploited session-leak RCE and root escalation; 7.2.4 and 7.3.1 of 2026-12-02 supersede 7.2.3 | CVE-2026-102489,CVE-2026-102490 | product:zammad,tool:artex +1
NFS2ROOT: Linux nfsd pre-auth heap overflow, root shell claimed; fixed in RHEL 9 and 10, not Ubuntu; limit TC… | CVE-2026-99362 | trend:nfs2root-linux-nfsd-cve-2026-99362,product:linux-kernel +3
Xen Orchestra: unauthenticated updater route gives root RCE; LDAP sign-in bypass has a public PoC; update | product:xen-orchestra-appliance
Accenture: ARTEX-style intrusion abused password reset, MFA enrolment and an APIM key; alert on the sequence | tool:artex,tool:scopeweaver +1
SAP Portal CVE-2025-42884: unauthenticated request can reach RCE, exploited; apply Notes 3660969 and 3660659 | CVE-2025-42884 | product:sap-netweaver-enterprise-portal
BabidiGhost AI agent took over 1,093 Metabase servers and swept Swiss hosts to 2026-11-25; check Metabase adm… | actor:babidighost,actor:blackhatsect0r +1
Per SRF, BACS counts ten AI-agent attack reports, six on cantonal authorities; critical updates within 24 hou…
pCloud Pass: attackers gained access to an encrypted vault copy on 2026-11-27; the flaw is unnamed | incident:pcloud-pass-intrusion-2026-11,product:pcloud-pass
Shibboleth SP: unauthenticated forged-session flaw in the default ECP endpoint; update OpenSAML-C or disable… | product:shibboleth-service-provider
DeadTag: expired tag domains send visitors to iPhone exploit kits; opening the page is enough on vulnerable i… | campaign:deadtag,tool:coruna +1
Device-code phishing against Microsoft 365 in Switzerland: Vaud and BACS report cases; one lure sent to 1,000+ | campaign:m365-device-code-phishing-romandie-2026-11,product:microsoft-365
CODESYS Control: unauthenticated RCE through the online protocol (9.8); Linux runtimes not fixed until Decemb… | CVE-2026-127148,CVE-2026-127071,CVE-2026-79626 +1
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
SoftwareOK Q-Dir and DesktopOK installers carried a Python RAT; check hashes, reinstalling may not remove it | incident:softwareok-q-dir-desktopok-tampered-installers-2026-11
Brotli flaw on CISA KEV: Siemens now fixes UMC, TIA Administrator, WinCC OA 3.21; WinCC V7/V8, Teamcenter unf… | CVE-2026-111497 | product:siemens-desigo-cc,product:siemens-industrial-edge +24
PolinRider: forged backdated commits, npm hijacks and a fake recruiter run a loader at build or folder open | campaign:polinrider
OptimJack: Optimizely names the exploited signup-flow flaw; Report URI counts 178 organisations, Zscaler 450+… | CVE-2026-132224 | campaign:optimjack-poisoned-vendor-scripts-2026-11,tool:coruna +1
Danfoss AK-SM 800A hidden 'code-of-the-day' login is on CISA's exploited list; two post-auth flaws follow | CVE-2025-41450,CVE-2025-41451,CVE-2025-41452 | product:danfoss-ak-sm-800a
Danfoss AK-SM 800A: six unpatched pre-auth RCE flaws, Strict mode does not remove them; France blames IRGC | CVE-2026-129713,CVE-2026-127057,CVE-2025-41450 +2 | incident:danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack-2026-10,actor:shahid-kaveh +6
Joomla Events Booking SQL injection CVE-2026-133342 exploited before the fix: update to 5.12.0 or 4.9.7 | CVE-2026-133342 | product:joomla-events-booking
SEPPmail 15.1.2 fixes unauthenticated GINA account takeover (9.3) and ten more flaws; update the gateway | CVE-2026-130637,CVE-2026-124840,CVE-2026-124843 +8 | product:seppmail-secure-e-mail-gateway
Synology DSM OAuth API flaw lets anyone read or write NAS files; update to 7.4.1-90080-2 or 7.3.2-86009-6 | CVE-2026-120382 | product:synology-diskstation-manager-dsm
Broadcom VMSA-2026-0011: second vCenter auth bypass and ESX I/O filter RCE, all 9.8; the earlier fix does not… | CVE-2026-123903,CVE-2026-123910,CVE-2026-123911 +1 | product:vmware-vcenter-server,product:vmware-esxi +3
GL.iNet GoodCloud exploited: the cloud fix leaves routers and KVMs infected; install the model's security fir… | incident:glinet-goodcloud-device-compromise-2026-11,product:gl-inet-goodcloud +5
Cacti 1.2.31 4HTTP2ROOT exploited per watchTowr: apply the 1.2.31 branch fix, disable guest, restrict the UI | product:cacti,tool:4http2root
Drupal installer flaws SA-CORE-2026-017 and -019 exploited; update to 11.4.14, 11.3.23, 10.6.23 and run updat… | CVE-2026-132165,CVE-2026-132166,CVE-2026-136716
SAP confirms suspicious activity; GitHub, Project Granite and token theft reported; no customer-data access f… | incident:sap-github-project-granite-2026-11
Cisco Expressway root RCE is exploited (CISA KEV, F6 incident): upgrade clustered units to X15.5.20 and check… | CVE-2026-76466,CVE-2026-76473,CVE-2026-76474 +2 | product:cisco-expressway-series,product:cisco-unified-communications-manager +3
CSIRT Italia: AI-agent mass compromise seen in Italy with four tools; patch exposed systems now, detect by se… | tool:artex,tool:cyberstrikeai +2
Booba ransomware hit a water plant, then the local government behind it, from a segment outside MDR coverage | actor:booba,incident:booba-water-plant-local-government-2026-11
Kudelski: assessed AI-driven insurer intrusion via onboarding and identity logic, no malware; alert on reques… | incident:kudelski-european-insurer-offensive-ai-intrusion-2026-11
RealVNC CVE-2026-137738: pre-auth UDP flaw can run code, as root on some platforms; update Server to 7.19.1 | CVE-2026-137738 | product:realvnc-server,product:realvnc-viewer
FreeRADIUS 3.2.11, 3.0.29: Critical unauthenticated use-after-free in default EAP-TTLS, TEAP bypasses; upgrade | product:freeradius
GeoServer RCE chain: public PoC, CISA lists two flaws as exploited; update to 3.0.2, 2.28.6 or 2.27.7 | CVE-2026-129244,CVE-2026-129243,CVE-2026-120705 +3 | product:geoserver
Mitel OpenScape 4000: two unauthenticated CVSS 10.0 Platform flaws; upgrade to V11 R2.14 or restrict access | CVE-2026-137724,CVE-2026-137721,CVE-2026-137723 | product:mitel-openscape-4000,product:mitel-openscape-4000-manager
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
Azure APIM Classic secrets exposed and exploited; NSM: assume compromise, rotate every token and secret | incident:azure-api-management-classic-secrets-exposure-2026-11
Entra Connect Health API flaw exploited: admin email addresses read; Microsoft warns of targeted phishing | incident:microsoft-entra-connect-health-api-tenant-metadata-2026-11
Kaspersky: ShadowCloud's GitDoor and GraphDoor hide C2 in GitHub and Microsoft Graph, planted via a MeshCentr… | campaign:operation-shadowcloud,malware:gitdoor +3
Ghostscript CVE-2026-125396: print jobs, Roundcube attachments and upload forms reach the sandbox escape; upd… | CVE-2026-125396 | tool:upload2shell,product:ghostscript +2
Timeroasting leaves no logon event; Huntress shows the signal that holds is a host requesting another account…
LiteLLM: CISA lists the guardrail sandbox escape CVE-2026-40217 as exploited; the chain gives root on the AI… | CVE-2026-47101,CVE-2026-47102,CVE-2026-40217 | product:litellm
PHP 8.5.13, 8.4.28, 8.3.37, 8.2.36: FPM request smuggling to code execution; the open session flaw is fixed | CVE-2026-129289,CVE-2026-115560,CVE-2026-126714 +5 | product:php
Oracle CSPU: 56 unauthenticated rows at CVSS 9.0+, six at 10.0 in Access Manager, WebLogic, BI; Brotli rows o… | CVE-2026-114835,CVE-2026-91500,CVE-2026-91510 +15
Microsoft's agent-framework on PyPI carried a Python-startup stealer in 1.26.1 and 1.26.2; hash-lock the tree… | incident:microsoft-agent-framework-pypi-compromise-2026-11
RIKEN Fugaku: intruder entered via the public status dashboard, exfiltrated 430 SSH private keys, tried some… | incident:riken-fugaku-rikyu-unauthorized-access-2026-11
MONAI Label CVE-2026-133968 exploited since September: upgrade to 0.8.6; authentication is off by default | CVE-2026-133968 | product:monai-label,tool:cairn-exploitation-engine
Basel-Landschaft: attackers took about 97,000 cross-border work-permit records; no entry point or actor named | incident:basel-landschaft-cantonal-administration-cyberattack-2026-11
Arctic Wolf: a cleared Windows event log keeps earlier records in its first EVTX chunk; carve it
Rapid7: Webworm hides SoftEther VPN Bridge behind NtMonitor branding, new endpoints and an encrypted config | actor:webworm-fishmonger-aquatic-panda-eset-echocreep-graphworm-eu,malware:ntmonitor
Hokkaido: municipal data on a subcontractor's PC hit by K2F stealer via a game launcher; Rumoi's contract had… | incident:hokkaido-municipal-data-subcontractor-k2f-infostealer-2026-11,malware:k2f-infostealer
Apache Roller XML-RPC deserialization RCE is exploited and on CISA KEV; upgrade to 6.1.6 or later | CVE-2026-129448,CVE-2026-82384 | product:apache-roller
USI Lugano: forms system exploited 9 to 17 November; mainly contact data, 8,000+ warning e-mails sent
Cyderes: 'tcherber' VPN toolkit for FortiGate and SonicWall, credential file mixing default and real logins,… | actor:tcherber,malware:enigma-locker
Symantec: attacker ran SYSTEM commands on a domain controller through CyberPower PowerPanel Business, then to… | incident:cyberpower-powerpanel-dc-intrusion-2026-11,product:cyberpower-powerpanel-business
Airlock Gateway: Smart Form Protection buffer overflow can crash or take over the gateway; update to 8.5.3 or… | CVE-2026-19707 | product:airlock-gateway
Idunno.AntiCsrf (ASP.NET WebForms) unauthenticated deserialization RCE exploited, no patch: remove the module | CVE-2026-131914 | product:idunno-anticsrf
REDCap unauthenticated survey-to-RCE chain exploited and on CISA KEV; upgrade to 16.0.49, 17.3.10 or 17.4.4 | CVE-2026-90817 | product:redcap
HPE's Aruba wireless bulletin fixes 19 unauthenticated network flaws at CVSS 9.0+; HPE knows of no public exp… | CVE-2026-79844,CVE-2026-95787,CVE-2026-79846 +16 | product:hpe-networking-aos-10,product:hpe-networking-aos-8
PHP2Shell: Trend Micro Apex, Mobile Security and Analyzer patches out, Analyzer 7.5 gets none; Quest KACE, Ne… | CVE-2026-109618,CVE-2026-109619 | tool:php2shell,product:php +7
Confluence Data Center: Axis RCE (Remote API on) now exploited in N-able N-central; update to 9.2.28 or disab… | CVE-2026-90436 | product:atlassian-confluence-data-center
C3RB3R hits Synology NAS; CISA lists CVE-2024-10441 as exploited, 360 names the September pair; update DSM | CVE-2026-13684,CVE-2026-13639,CVE-2026-13673 +2 | malware:c3rb3r-ransomware
Apache httpd mod_http2 RCE: update to 2.4.71 or drop h2/h2c; Axis OS affected, no fix; Debian, Ubuntu, Red Ha… | CVE-2026-119618 | product:apache-http-server
TYPO3: backend user to installer to admin and RCE (SA-027 Critical); Form Framework flaw SA-029 exploited; up… | CVE-2026-119623,CVE-2026-119622,CVE-2026-125160 +7
Barracuda: an unretired vendor cloud key led an ARTEX-consistent intruder across ten accounts in 44 hours | incident:barracuda-cloud-intrusion-third-party-key-2026-11,tool:artex
Mandiant: COLD RELIC turns one cloud compromise into the pretext for the next; enrolled passkeys outlive pass… | actor:star-blizzard

## Borderline drops of the last 3 days' intel fires (subject only: `check <CVE|name>` prints the reason and the reopen condition. Do not re-research unless the stated reason no longer holds)
2026-12-02T2049Z-intel: Fortra GoAnywhere MFT CVE-2026-18543 (S1): stored XSS in an administrator-console gadget that needs an administrator to view it, CVSS 3.1 9.3 with UI:R, no exp…
2026-12-02T2049Z-intel: Semtech AirLink OS bulletin SEM-PSA-2026-003 (S1, update-of the eMudhra entry): the eMudhra trust needs an adversary-in-the-middle and update packages are sign…
2026-12-02T2049Z-intel: scheduled-release heads-ups of Arista (bulk advisories on 2026-12-08), Node.js (on or after 2026-12-09, highest severity High) and Samba (4.23 to 4.25 on 2026-…
2026-12-02T2049Z-intel: NSA advisory PP-26-4956 on the post-quantum move (S2): written for US National Security Systems, states no deadline for the constituency and no practical break…
2026-12-02T2049Z-intel: Région Sud COM Network school-tablet supplier breach (S2): the record count is a seller's claim and the single-factor access path rests on FrenchBreaches alone…
2026-12-02T2049Z-intel: SANS ISC diary on SSH password bots for agent-named accounts (S3): honeypot measurement with no vulnerability, victim or constituency deployment. Reopen on a r…
2026-12-02T2049Z-intel: Endor Labs ARTEX prompt-injection RCE GHSA-9fqx-7xv3-gj58 (S3): a flaw in the attacker's tool whose only defender decision concerns red-team instances, with a…
2026-12-02T2049Z-intel: netkit telnetd CVE-2026-141380 (S1, oss-security): needs an attacker-writable file, no fix or exploitation reported. Reopen on exploitation or an upstream fix.
2026-12-02T1823Z-intel: WatchGuard Endpoint Security for Windows 8.00.26.00013 (29 advisories, kernel-driver parser flaws, CVSS 4.0 9.5 and 9.0)
2026-12-02T1823Z-intel: Drupal contrib authentication advisories SA-CONTRIB-2026-340 to -379 (SAML Authentication, OpenID Connect, CAS, E-mail OTP Login, DiBa, ID4me, TFA)
2026-12-02T1823Z-intel: SimpleSAMLphp saml2 CVE-2026-142239
2026-12-02T1823Z-intel: GPGME CVE-2026-129975
2026-12-02T1823Z-intel: ZITADEL Login V2 zero-factor session CVE-2026-140412 (S1 near-miss)
2026-12-02T1823Z-intel: Gemini CLI CVE-2026-85259, OmniOS illumos NFS CVE-2026-113880, HHVM, phpMyFAQ and Ghost EUVD rows (S1 near-misses)
2026-12-02T1823Z-intel: NoName057(16) rebuilding its Telegram, Tor and DDoSia payout infrastructure while Lugano hosts the OSCE ministerial council on 3 and 4 December (S2)
2026-12-02T1823Z-intel: Unit 42 XiSe RAT with an attacker-enrolled ManageEngine Endpoint Central agent (S3)
2026-12-02T1823Z-intel: Apiiro's Go trojan that ships ignore files for AI review tools (S3)
2026-12-02T1823Z-intel: FINMA Risikomonitor 2026 (S4)
2026-12-02T1823Z-intel: Android 17 QPR2 December notes (CVE-2026-59024, CVE-2026-59039; the page states no reports of active exploitation) and MailStore 26.5 (unnamed OIDC flaw, no CV…
2026-12-02T1823Z-intel: Graubünden's ePortal move to AGOV login (routine migration, the canton's own release not found) and the Kanton Aargau CyRA pilot and cantonal coordination offi…
2026-12-02T1611Z-intel: Greek Foreign and Justice Ministry breaches (S2, update-of the VAPOR PANDA entry): the authority head's statement reaches us only through three English-languag…
2026-12-02T1611Z-intel: BACS technology note on AI-assisted cryptanalysis with the US ONCD, NSA and CISA joint statement of 2026-12-02 (S2): no exploitation, no deadline and no decisi…
2026-12-02T1611Z-intel: UK AISI Zero Energy range result and the NCSC UK response (S3): a capability measurement on a range with no technique, victim or attack path published, and NCS…
2026-12-02T1611Z-intel: Island's DevGating PyPI campaign (S3): at most a few hundred downloads per package, single vendor with an endpoint product, no sector or Swiss nexus, and the o…
2026-12-02T1611Z-intel: Sophos State of Ransomware in Enterprise 2026 (S3): vendor survey statistics from a private-sector size band with no technique and no public-sector cut.
2026-12-02T1611Z-intel: SaltStack Salt 3006.31, 3007.18 and 3008.6 (22 CVEs, highest CVSS 8.8, authenticated or minion-origin paths), Django 6.1.4, 6.0.11 and 5.2.20 (needs staff logi…
2026-12-02T1611Z-intel: Foxconn statement, init and HanseCom Deutschlandticket platform, Olching and WEMAG (German public bodies with no technique, vector or Swiss customer), Numérian…
2026-12-02T1507Z-intel: Xen XSA-535 (CVE-2026-119781, -119782, -119783) and Citrix CTX697381 (S1 bundled them with the Vates item): a guest keeps access to freed memory on x86 HVM and…
2026-12-02T1507Z-intel: Vates VSA-2026-070 (xoa SSH password readable by an unprivileged user) and VSA-2026-075 (no sameSite attribute on the session cookie): VSA-2026-070 needs an au…
2026-12-02T1507Z-intel: Czech Citizen Portal defacement (S4 and S2). The reopen condition of the 11:35Z and 13:25Z drops is met in the narrow sense that the DIA director now states a…
2026-12-02T1507Z-intel: Ionos Public Cloud (S4). Ionos now confirms unauthorised access to its Public Cloud (heise, 2026-12-02), but no Swiss location, Swiss or public-body customer,…
2026-12-02T1507Z-intel: Apiiro's GitDoor decode (S3, update-of 2026-11-23/operation-shadowcloud-gitdoor-graphdoor-meshagent-gov-c2). Single source with no independent pickup, victims…
2026-12-02T1507Z-intel: Unit 42 note on four trojanized Microsoft Store authenticator apps (S3, lookback item, analysis dated 2026-11-25, single repo note, no sector or Swiss nexus) a…
2026-12-02T1507Z-intel: Canada NEXCOL breach (S2, update-of the ARTEX entry): the minister confirms about 125,000 documents taken and attributes it to AI-enabled tools, but no vector,…
2026-12-02T1325Z-intel: USB2SHELL CVE-2026-98232 (S1 and S2 both found it): Linux kernel root through the automatic SCSI scan of a crafted USB device, physical access required, no exp…
2026-12-02T1325Z-intel: CISA alert of 2026-11-30 on agentic offensive frameworks (restates the FBI flash and the vendor reports already on the ARTEX entry, CISA says tactics are uncha…
2026-12-02T1325Z-intel: Ionos Public Cloud unauthorised access (single trade-press source, VPN tunnels offline since 2026-11-29, no Swiss customer, vector or technique named). Reopen…
2026-12-02T1325Z-intel: DeadTag iOS baseline (S3: Apple's index lists iOS 27.2.1 and 18.7.12 as current, SecurityWeek's DarkSword fixed builds conflict with Apple's wording and no App…
2026-12-02T1325Z-intel: OpenSSL 4.1.1 and 4.0.4 (16 fixes released 2026-12-01, the advisory page ranks CVE-2026-120665 (ECH certificate validation) and CVE-2026-123780 (unbounded Clie…
2026-12-02T1325Z-intel: Wren:AM CVE-2026-142005 (niche OpenAM fork, one EUVD record, no exploitation), JetBooking CVE-2026-3496 (EUVD flag only, no exploitation source, not on KEV), S…
2026-12-02T1325Z-intel: Smile (French IT services group) credential intrusion (one relayed source, no Swiss or public-body client), peer-government AI-enabled intrusions at the Europe…
2026-12-02T1135Z-intel: Movable Type CVE-2026-125615 (vendor reports observed attacks on an installation-wizard command injection, but no source ties the product to Swiss or European…
2026-12-02T1135Z-intel: EDocman 4.3 for Joomla CVE-2026-133349 and three SQL injections (exploitation rests on one researcher's server logs and the CNA flag, the vendor is silent, no…
2026-12-02T1135Z-intel: Apache Struts 7.5.0 and 6.13.0 bulletins S2-079 to S2-088 (headline Important, no exploitation, regular patch cycle).
2026-12-02T1135Z-intel: Exim EXIM-Security-2026-11-19.1, CVE-2026-141382 (the vendor says only 4.100 and 4.100.1 are affected and fixed in 4.100.3, no mitigation, no exploitation or P…
2026-12-02T1135Z-intel: Czech DIA citizen-portal defacement (no product, CVE or technique, no data taken, no Swiss nexus; reopen on a stated access technique or a Swiss analogue). Acc…
2026-12-02T0355Z-intel: Joomla core 5.4.12 and 6.2.2 CVE-2026-133347 (Moderate severity and probability, needs a usable gadget, no exploitation); Mirth Connect, Open Integration Engin…
2026-12-02T0355Z-intel: Basel-Stadt data protection commissioner directive on cloud VPN and proxy (one canton, under appeal, also dropped 2026-12-01); BACS technology note on AI-assis…
2026-12-02T0355Z-intel: Turnitin (supplier intrusion 2026-10-01 to 2026-11-23, Kroll notices by 14 December: the only Swiss tie is an undated University of Zurich page saying Turnitin…
2026-12-01T0356Z-intel: RabbitMQ management OAuth2 token proxy GHSA-cfvg-5q96-8mhm (needs a configured client secret, management plane not normally internet-facing, no exploitation or…
2026-12-01T0356Z-intel: pCloud Pass (mechanism and vault status undisclosed, also dropped 2026-11-30); Basel-Stadt data-protection commissioner order on cloud VPN and proxy (binding o…
2026-12-01T0356Z-intel: Check Point's Volant Manticore (single source, no Swiss or Central-European victim, also dropped 2026-11-30), Okta and ReversingLabs INCEPTION, AIR Security Tr…
2026-11-30T0355Z-intel: ChronoForms 8 CVE-2026-133336 (critical unauthenticated upload conditional on the Filename Provider option, niche Joomla extension, no exploitation, KEV listin…
2026-11-30T0355Z-intel: Basel-Stadt data-protection commissioner's directive stopping the cloud outsourcing of the canton's VPN and web proxy (binding on one cantonal administration,…
2026-11-30T0355Z-intel: Apache Tomcat CVE-2026-133325 (TLS-PSK cluster precondition, no exploitation, fixes 11.0.30, 10.1.63 and 9.0.125 still unreleased; also dropped on 2026-11-28).…
2026-11-30T0355Z-intel: UK DWP cyber-attack (out-of-nexus peer-government incident, no vector, actor or behavior), UK NCSC blog on agentic attacks (restates the ARTEX thread, no new t…
2026-11-29T0355Z-intel: SonicWall SNWLID-2026-0022 nginx2root impact table, published 2026-11-27, a negative-status table (Gen7 and Gen8 firewalls and SMA 1000 not affected; Analytics…
2026-11-29T0355Z-intel: Inception (Okta O-UNC-053) SSO vishing and the ShinyHunters-linked rebrand, no public-sector or Swiss victim named, tradecraft already covered by the 2026-10-3…
2026-11-29T0355Z-intel: MIOU malicious MCP servers (Apiiro), single vendor source, crypto-trader victim class. borderline-drop: coding-agent guardrail files (Apiiro, Sysdig), research…
2026-11-29T0355Z-intel: PolinRider StepSecurity update of 2026-11-27 (Jaeger as a fourth project, earliest injection 2026-07-12), published about 14 h before the window, no merged cod…

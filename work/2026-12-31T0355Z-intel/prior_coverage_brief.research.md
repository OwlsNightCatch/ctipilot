# Coverage for research — 2026-12-31T0355Z-intel — 124 entries active in the last 15 days. Format: headline | CVEs | entity keys.
# Anything close to a line here: `python3 tools/coverage_lookup.py check 2026-12-31T0355Z-intel <CVE|name|URL>` prints the full record and its id. A match is an update-of or a drop.

CleverReach breach reached DKIM keys, API tokens and password hashes: change passwords and keys | incident:cleverreach-data-theft-2026-12
W3C: an attacker entered through its HTML validator; self-hosted checker services need 26.12.22 | CVE-2026-161211 | incident:w3c-infrastructure-intrusion-2026-12
F5 BIG-IP APM CVE-2026-145717 exploited: unauthenticated code execution when a VDI profile is configured | CVE-2026-145717 | product:f5-big-ip-access-policy-manager-apm,product:f5-big-ip
authentik releases of 25 November fix session takeover and sign-in bypasses: upgrade every deployment | CVE-2026-160086,CVE-2026-160087 | product:authentik
Evidian Web Access Manager: exploited flaw lets a remote attacker register a FIDO2 key on any account | CVE-2026-146670
HaloPSA Halo2Shell is now exploited: upgrade self-hosted servers and run Halo's compromise checks | CVE-2026-160777,CVE-2026-160778 | product:halopsa
PaperCut NG/MF: exploitation attempts reported on an unauthenticated token flaw; install 26.0.8 or 25.0.15 | CVE-2026-94182 | product:papercut-ng,product:papercut-mf
PaperCut NG/MF: fixes 26.0.8 and 25.0.15 are out; upgrade and check every server for compromise | CVE-2026-160619,CVE-2026-160620,CVE-2026-160621 +4 | product:papercut-ng,product:papercut-mf
SonicWall SMA 1000 12.4.x management API bypass now in CISA KEV; fixed in 12.4.3-04052 | CVE-2026-152654 | product:sonicwall-sma-1000
Unit 42: how to hunt rogue ScreenConnect and AnyDesk installs on Windows | actor:cl-cri-1313,actor:cl-unk-1332 +3
Hitachi Content Platform: unauthenticated code execution; disable the metadata query API now | CVE-2026-160357 | product:hitachi-content-platform
Berikon utility: customer data taken from an external service provider | incident:ew-berikon-service-provider-attack-2026-12
Datasport: about 100,000 registrations and over 1M athlete entries copied | incident:datasport-cyberattack-2026-12
Claude Desktop carried a remotely unlocked device-check module, removed in 20.3155.2 | product:claude-desktop
Lausanne: cyberattack detected, website and Velobox lockers out, Wasp claim unconfirmed | incident:lausanne-ville-cyberattack-2026-12,actor:wasp
XWiki: guest code execution and an OIDC login bypass; upgrade platform and authenticator | CVE-2026-160819,CVE-2026-160938 | product:xwiki,product:xwiki-openid-connect-authenticator
Cacti: login bypass creates admin accounts behind nginx without a file check; no patch as of 29 December | product:cacti
ActiveMQ Classic: unauthenticated flaw on enabled WebSocket connectors may allow code execution | CVE-2026-149118 | product:apache-activemq
Ansible Galaxy compromised: verify collections downloaded since 7 December | incident:ansible-galaxy-compromise-2026-12,product:ansible-galaxy
mailcow: SOGo file read, reported exploited, reaches every mailbox; update to 2026-12b | product:mailcow,product:sogo
SOGo: unauthenticated SQL injection lets attackers sign in as users; fixed in 5.12.13 | CVE-2026-160954 | product:sogo
Systancia CyberElements: unauthenticated command execution to root, reported exploited; patch now | CVE-2026-145722,CVE-2026-145723 | product:systancia-cyberelements-gate,product:systancia-cyberelements-cleanroom
Citrix: Endpoint Management cloud data copied; rotate stored secrets and patch self-hosted XenMobile | CVE-2026-90436 | product:citrix-endpoint-management,product:apache-axis +1
Danfoss AK-SM 800A hidden 'code-of-the-day' login is on CISA's exploited list; two post-auth flaws follow | CVE-2025-41450,CVE-2025-41451,CVE-2025-41452 +1 | product:danfoss-ak-sm-800a
NemesIIS: one unauthenticated request runs code on IIS with ASP.NET on .NET Framework; exploited, ransomware… | CVE-2026-142748,CVE-2026-145705 | product:microsoft-iis,product:microsoft-net-framework +11
MSPbots breach: attackers used its Microsoft 365 apps; revoke every key, consent and secret | incident:mspbots-breach-2026-12,product:mspbots
Blackboard took its learning platform offline after unauthorised access through an SSO configuration issue | incident:blackboard-lms-sso-unauthorised-access-2026-12,product:blackboard-lms
Basware breach: supplier and invoice records taken or exposed; verify bank-detail changes by known contact | incident:basware-data-breach-2026-12
adesso, an IT supplier with a Swiss federal portal contract, reports an intrusion into project tools | incident:adesso-project-tools-cyberattack-2026-12
imperia CMS: attempts seen against the unauthenticated template injection; update to 11.8.0 or later | CVE-2026-110355 | product:imperia-cms
Pexip: three flaws could let attackers without a login run code on Conferencing Nodes; upgrade to 42.2 or 41.3 | CVE-2026-156884,CVE-2026-138599,CVE-2026-138585 | product:pexip-infinity
ZeroTier breach: create new networks, move all devices and re-enrol MFA | incident:zerotier-unauthorized-access-2026-12,product:zerotier
SMB signing flaw reported exploited; Windows has no update, so apply the mitigations now | CVE-2026-126983 | product:microsoft-windows,product:samba
Freshworks: Freshdesk databases accessed; treat ticket content and auth data as potentially exfiltrated | incident:freshworks-freshdesk-2026-12,product:freshworks-freshdesk
konfipay: intruders had access from 17 December and submitted some unauthorised payments, report says | incident:konfipay-cisbox-2026-12,product:cisbox-konfipay
Atos: a Rhysida affiliate runs intrusions through an OpenCode-based agent framework with safety-stripped mode… | actor:rhysida,product:opencode +1
Proxmox VE: update now; one flaw may issue PAM login tickets; no VE 8 console fix in no-subscription repo | CVE-2026-157312,CVE-2026-157313,CVE-2026-157866 +3 | product:proxmox-ve
Forminator upload flaw now exploited: update to 1.56.2 and check upload folders for PHP files | CVE-2026-15748
Elementor Pro upload flaw exploited since August: upgrade to 4.2.2 and check the upload folder for PHP | CVE-2026-32475
NCSC-NL expects attacks on IBM Verify Identity Access flaws: upgrade ahead of the regular cycle | CVE-2026-125351,CVE-2026-17205,CVE-2026-16820 +3 | product:ibm-verify-identity-access
Java4Shell: OpenJDK Base64 heap overflow chained to pre-auth RCE in Jira and Keycloak; update Java, attempts… | CVE-2026-114938 | product:openjdk,product:oracle-java-se +21
anacron backdoor fixed in Debian testing, Kali and Ubuntu 26.10: update, and check hosts that ran it | CVE-2026-159651 | product:debian-gnu-linux,product:kali-linux +1
SEPPmail GINA flaw under attack: install hotfix 15.1.2.2, check its scan, then re-enable GINA | product:seppmail-secure-e-mail-gateway,incident:seppmail-gina-targeted-attacks-2026-12
Scripted attacks on WordPress plugins, one unpatched: check /wp-content/ for webshells | CVE-2026-0740,CVE-2026-5718,CVE-2026-13001 +1 | product:wordpress,product:ninja-forms-file-uploads +2
Adminer flaw with public proof of concept runs code without login where PDO PostgreSQL is installed: update t… | product:adminer
Docusnap Server flaw with public proof of concept lets attackers run commands without login: patch, restrict… | CVE-2026-108172 | product:docusnap
MongoDB Ops Manager: with self-registration on, outsiders can set a local Global Owner password; upgrade | CVE-2026-155101,CVE-2026-159120 | product:mongodb-ops-manager
Rocket Terminal Emulator Web Edition flaws reported exploited: upgrade RTE Web and WDM to 10.3.1.5 | CVE-2026-155261 | product:rocket-terminal-emulator-web-edition,product:rocket-web-deployment-manager
RSA Authentication Manager flaw could let unauthenticated attackers run code: patch every instance | CVE-2026-103052,CVE-2026-90436 | product:rsa-authentication-manager
NFS2ROOT: Linux nfsd pre-auth heap overflow, root shell claimed; generic Ubuntu 24.04 and 22.04 kernels now f… | CVE-2026-99362 | trend:nfs2root-linux-nfsd-cve-2026-99362,product:linux-kernel +3
Oberentfelden utility customer data copied at its software provider: watch for payment fraud | incident:oberentfelden-tbo-software-provider-attack-2026-12
RailAway web shop breach: names, e-mail addresses and birth dates of about 31,000 customers downloaded | incident:railaway-webshop-data-theft-2026-12
Attackers reached Switzerland's milk database dbmilch: data outflow cannot be ruled out | incident:dbmilch-tsm-database-intrusion-2026-12
Mitel MiCollab and MiVB SVI: 15 CVEs, eight confirmed exploited, fixed in MiCollab 10.3 HF1 and MiVB SVI R2.1… | CVE-2026-146868,CVE-2026-155121,CVE-2026-155120 +12 | product:mitel-micollab,product:mitel-mivoice-business-solution-virtual-instance-mivb-svi
Attackers are exploiting three Movable Type flaws; two may let unauthenticated attackers run code or commands | CVE-2026-125615,CVE-2026-144980,CVE-2026-139968 +2 | product:movable-type
BACS counts 29 confirmed AI-agent attacks in Switzerland since November; critical updates within 24 hours
Apple TLS certificate flaw drives a zero-click AirDrop chain: get every device on the 21 December fixes | CVE-2026-114015 | product:apple-ios,product:apple-ipados +1
Adoptium CI compromise exposed Temurin release secrets: pause apt installs from packages.adoptium.net | incident:adoptium-ci-compromise-2026-12,product:eclipse-temurin
Cloud distributor breach: Temporary Access Passes beat MFA, delegated admin hit partner tenants | incident:dicker-data-csp-compromise-2026-12
Apple iOS and iPadOS 27.3.1 fixes CVE-2026-145459, possibly exploited against targeted individuals before iOS… | CVE-2026-145459
Click (ClickDimensions): app secrets abused, connector credentials may be involved; delete and revoke both | incident:clickdimensions-application-secret-abuse-2026-12,product:microsoft-dynamics-365
Quantum CatDV Server 10.8.1 fixes two exploited flaws: rogue administrator accounts and SQL injection | CVE-2026-156441,CVE-2026-156442 | product:quantum-catdv-server
Samba fixes anonymous SMB hash leak (PoC reported) and pre-auth AD DC LDAP overflow | CVE-2026-125632,CVE-2026-135113,CVE-2026-142149 +8 | product:samba
SyncPress runs fake plugins on about 1,000 WordPress sites for ClickFix lures; skimmers elsewhere appear link… | campaign:syncpress
Matrix42 attack reached user data of a customer; the vendor advises changing passwords and keys | incident:matrix42-cyberattack-2026-12
Kansas says an AI agent took unemployment claimants' personal data, possibly including banking details | incident:us-state-unemployment-portals-ai-attacks-2026-12
STARFACE phone systems are being taken over without login; patching does not remove the attacker | product:starface
YOOtheme Pro fixes a flaw that let visitors with no account run PHP functions on Joomla sites | CVE-2026-154967 | product:yootheme-pro-for-joomla
Forgejo fixes a flaw that lets a signed-in user run workflows with repository secrets | CVE-2026-159194 | product:forgejo
A QEMU flaw could give guest root host root on Proxmox VE, which has a fix; Red Hat and Debian list none | CVE-2026-137688 | product:qemu,product:proxmox-ve
Ivanti cloud ITSM suspended: stolen integration credentials used against Microsoft 365; rotate what you gave… | incident:ivanti-itsm-cloud-credential-database-incident-2026-12,actor:storm-3429 +1
Axpo confirms theft of Polish customer data and group staff names and e-mail addresses | incident:axpo-cyberattack-2026-12
Czech Interior Ministry attack came through a trade union's internet-connected application, deputy minister s… | incident:czech-interior-ministry-cyberattack-2026-12
Lausanne insurer Vaudoise: personal data taken by attackers using AI agents | incident:vaudoise-assurances-cyberattack-2026-12
PHP2Shell: Xerox firmware and Fiery patches are out; some WorkCentre and AltaLink models are only mitigated | CVE-2026-109618,CVE-2026-109619 | tool:php2shell,product:php +6
CAREL boss supervisors: built-in service account can give unauthenticated admin access; exploited, update now | CVE-2026-149358
Danfoss says AK-SM 800A 5.5.2 fixes CVE-2026-129713; legacy controllers still have no fix; France blames IRGC | CVE-2026-129713,CVE-2026-127057,CVE-2025-41450 +2 | incident:danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack-2026-10,actor:shahid-kaveh +6
Webmin: login bypass to root with full PAM conversations on; switch that option off | CVE-2026-156569
Grafana: a Viewer or anonymous user could crash the server, possibly run code; update | CVE-2026-142621
Integration engines used in healthcare exploited through the default admin password | CVE-2026-128050
FBI: various actors run ARTEX against many sectors, government included; Microsoft now names six users | actor:storm-0940,actor:unc7228 +13
Drupal says CVE-2026-154269 in core JSON:API is exploited; update to 12.0.1, 11.5.1, 11.4.15 or 10.6.24 | CVE-2026-154269 | product:drupal-core
LeaderboardCoup: malicious skills topped skills.sh's Hot list; 4,164 confirmed to carry a Windows infostealer… | campaign:leaderboardcoup-skills-sh-2026-12
Valais IT-provider attack hits staff federation and Liddes commune; Ven0m claims nearly 20,000 addresses | incident:btee-awhm-developer-hosting-intrusion-2026-12,actor:ven0m
Keycloak 26.8.3 fixes a realm-takeover flaw with a public PoC; BleepingComputer reports suspected exploitation | CVE-2026-127227,CVE-2026-114461 | product:keycloak,product:red-hat-build-of-keycloak
Abacus says a ransomware attack it stopped before encryption accompanied its 2026-12-09 intrusion; no ransom… | incident:abacus-research-cyberattack-2026-12
ServiceNow saw limited exploitation of CVE-2026-138442; hosted instances are patched, self-hosted ones need t… | CVE-2026-138442,CVE-2026-129922,CVE-2026-133518 | product:servicenow-ai-platform
Trellix confirms exploited HX zero-day that could hand over internet-facing appliances; check Security Conten… | CVE-2026-13403,CVE-2026-107105,CVE-2026-107101 | product:trellix-hx-console
FileMaker Server CVE-2026-86934: a request header bypasses the disabled XML publishing setting, exploited, in… | CVE-2026-86934 | product:claris-filemaker-server
Barracuda ESG CVE-2026-151754 exploited: patch deployed automatically, confirm it; patching does not evict | CVE-2026-151754 | product:barracuda-email-security-gateway
Cisco ASA and FTD VPN flaw CVE-2026-131524 is exploited and in KEV; update now, no workaround | CVE-2026-131524,CVE-2026-131525,CVE-2026-131527 +2 | product:cisco-secure-firewall-adaptive-security-appliance-asa,product:cisco-secure-firewall-threat-defense-ftd
TYPO3 fixes unauthenticated Form Framework disclosure and StaticFileCache PHP injection | CVE-2026-138254,CVE-2026-149821,CVE-2026-149849 +1 | product:typo3-cms,product:typo3-staticfilecache
DrayTek Vigor2962, 3910, 3912: remotely triggered DNS response handler overflow with public exploit, fixed in… | CVE-2026-151937 | product:draytek-vigor2962,product:draytek-vigor3910 +1
vCenter CVE-2026-123903 auth bypass is on CISA KEV and exploited; ESX I/O filter flaws may allow code executi… | CVE-2026-123903,CVE-2026-123910,CVE-2026-123911 +4 | product:vmware-vcenter-server,product:vmware-esxi +3
MONAI Label CVE-2026-133968 exploited since September: upgrade to 0.8.10; authentication is off by default | CVE-2026-133968 | product:monai-label,tool:cairn-exploitation-engine
nginx2root: five unauthenticated flaws reach worker RCE, Rapid7 PoC public; update to 1.31.11, 1.30.9, Plus 3… | CVE-2026-123007,CVE-2026-123633,CVE-2026-123634 +8 | product:f5-nginx-open-source,product:f5-nginx-plus +14
Brotli flaw on CISA KEV: Siemens now fixes UMC, TIA Administrator, WinCC OA 3.21; WinCC V7/V8, Teamcenter unf… | CVE-2026-111497 | product:siemens-desigo-cc,product:schneider-electric-ecosui-webhmi +26
N-central: servers via Hotfix 5 to 2026.4.2, Agents and Probes to 2026.4.2.8; 4EverAble2Shell exploited, PoCs… | CVE-2026-125883,CVE-2026-125881,CVE-2026-125878 +31 | incident:n-able-n-central-able2shell-disclosure-2026-11
F5 BIG-IP: iControl REST flaw may let a Manager-role account run commands and escape Appliance mode (CVE-2026… | CVE-2026-41225
Cisco replaced the hot fixes for its CVSS 10.0 Secure FMC authentication bypass with the September hardening… | CVE-2026-20079,CVE-2026-20324,CVE-2026-20242 | actor:sandworm,actor:qilin +4
CODESYS Control: unauthenticated RCE (9.8), two public PoCs, honeypot exploit attempt seen; restrict online s… | CVE-2026-127148,CVE-2026-127071,CVE-2026-79626 +1 | product:schneider-electric-modicon-m241,product:schneider-electric-modicon-m251 +4
Dirty Wrap: public Linux kTLS exploit gives local root on major distributions; stable kernels fixed, no attac… | CVE-2026-145930 | product:linux-kernel
SIG, Geneva's public utility, reports theft of customer data; phishing is the stated risk | incident:sig-geneve-customer-data-theft-2026-12
Red Hat Quay: anonymous signing-key takeover and cross-tenant token theft; update to your branch's fixed rele… | CVE-2026-123710,CVE-2026-110697 | product:red-hat-quay,product:mirror-registry-for-red-hat-openshift
1Password breach: fake-recruiter lure, stolen GitHub token, malicious release took user records; vaults untou… | incident:1password-employee-github-account-backend-compromise-2026-11,product:1password
tl (Lausanne transport) confirms customer data stolen in cyberattack; no bank data or passwords taken | incident:transports-publics-lausannois-cyberattack-2026-12
Oracle CSPU: 27 CVEs at CVSS 9.0+ need no login; XML DB flaw has a public exploit and is being scanned; Brotl… | CVE-2026-127507,CVE-2026-127448,CVE-2026-127451 +9 | product:oracle-database-server,product:oracle-internet-directory +6
FortiWeb CVE-2026-142383: pre-auth admin bypass, exploited per Fortinet and CISA; upgrade now | CVE-2026-142383 | product:fortinet-fortiweb
Acronis Backup plugin for cPanel & WHM is exploited and on CISA KEV; update the Plesk extension too | CVE-2026-87887,CVE-2026-152070,CVE-2026-152079 | product:acronis-backup-plugin-for-cpanel-whm-linux,product:acronis-backup-extension-for-plesk-linux
University of Basel: about 54,000 personal records stolen from the UNIverse research portal; actor unknown | incident:university-of-basel-universe-portal-data-theft-2026-12
HashiCorp CI compromise: no customer-data access through a platform compromise found, but API tokens possibly… | incident:hashicorp-ci-compromise-2026-12
Bedag reports an AI-supported cyberattack; six cantons take the shared eFJ2 fishing and hunting system offline | incident:bedag-informatik-cyberattack-2026-12,incident:efj2-six-canton-fishing-hunting-system-cyberattack-2026-12 +1
Redis breach: no Redis software was modified, but remove the old packages.redis.io key before your next insta… | incident:redis-development-systems-compromise-2026-12
Zimbra OnlyOffice flaws reach command execution; Rapid7 lists no complete fix for CVE-2026-93643 in ZCS 10.1.… | CVE-2026-93643,CVE-2026-93646,CVE-2026-50057 +3 | product:zimbra-collaboration
Swiss IT supplier Ti&m reports a contained AI-based attack and says productive customer systems were not hit | incident:ti-m-cyberattack-2026-12,incident:efj2-six-canton-fishing-hunting-system-cyberattack-2026-12
Regular Labs Library for Joomla 3: file include exploited in two webshell campaigns, no fix on the end-of-lif… | CVE-2026-149344 | product:regular-labs-library,product:joomla
PingAM CVE-2026-133146: a colliding username can give elevated access via self-service registration; in CISA… | CVE-2026-133146 | product:ping-identity-pingam
NetScaler CTX697390 fixes twelve flaws; update ADC and Gateway to 14.1-73.64 or 13.1-64.43 | CVE-2026-141110,CVE-2026-141111,CVE-2026-141112 +3 | product:citrix-netscaler,product:citrix-netscaler-svm +1
Veeam fixes eleven flaws in its backup console and monitoring platform; CISA lists two console flaws as explo… | CVE-2026-64633,CVE-2026-58073,CVE-2026-58072 +8
SAP: CISA lists SAML2 bypass CVE-2026-120017 as exploited; three more unauthenticated CVSS 10.0 flaws | CVE-2026-120017,CVE-2026-89126,CVE-2026-76964 +1 | product:sap-netweaver-as-abap,product:sap-abap-platform +3
Attacks on a Swiss wastewater plant's office network began months before a police warning from a seizure in G… | incident:swiss-wastewater-plant-office-network-compromise-2026
TeamViewer CVE-2026-125690: knowing a TeamViewer ID and connecting could run code; fixed in 15.84.7 on desktop | CVE-2026-125690 | product:teamviewer-full-client,product:teamviewer-host +2
CISA lists ONLYOFFICE Workspace CVE-2026-142119 as exploited; fixed in 12.9.0 | CVE-2026-142119 | product:onlyoffice-workspace
BACS: two CEO-fraud attempts through Teams chat invitations, in Swiss German, probably AI-written | product:microsoft-teams

## Borderline drops of the last 4 days' intel fires (subject only: `check <CVE|name>` prints the reason and the reopen condition. Do not re-research unless the stated reason no longer holds)
2026-12-29T0355Z-intel: CVE-2026-132820 CVE-2026-132811 strongSwan
2026-12-29T0355Z-intel: d-you wallet relay flaw
2026-12-29T0355Z-intel: CaravanCrawler AI-agent campaign against Uzbek targets
2026-12-29T0355Z-intel: City of Krakow cyberattack
2026-12-29T0355Z-intel: Apache Software Foundation intrusion through CVE-2026-149407
2026-12-29T0355Z-intel: Federation Wallonie-Bruxelles intrusion
2026-12-29T0355Z-intel: Le Temps content scraping
2026-12-29T0355Z-intel: Kelag website access
2026-12-29T0355Z-intel: Unifyr partner portal
2026-12-29T0355Z-intel: Blackboard service restoration
2026-12-29T0355Z-intel: Basware and Alstom aggregator relay
2026-12-29T0355Z-intel: Rogers second breach of 2026
2026-12-29T0355Z-intel: French cadastre site data theft
2026-12-29T0355Z-intel: Frappe Cloud intrusion
2026-12-29T0355Z-intel: Rewst Classic unauthorised access
2026-12-28T0355Z-intel: CVE-2026-160651 sshpiper
2026-12-28T0355Z-intel: CVE-2026-99362 NFS2ROOT linux-gcp
2026-12-28T0355Z-intel: Rewst Classic unauthorised access
2026-12-28T0355Z-intel: Mistral Vibe sandbox intrusion
2026-12-28T0355Z-intel: Frappe Cloud intrusion
2026-12-28T0355Z-intel: dbmilch
2026-12-28T0355Z-intel: Ville de Lausanne claim by Wasp
2026-12-27T0355Z-intel: Apinizer API gateway CVE-2026-160189, CVE-2026-160190 and CVE-2026-160191
2026-12-27T0355Z-intel: xmlseclibs CVE-2026-160417
2026-12-27T0355Z-intel: Singapore police and CSA statement on ARTEX
2026-12-27T0355Z-intel: CVE-2019-10639 Linux TCP stack public exploit
2026-12-27T0355Z-intel: Coupler.io intrusion
2026-12-27T0355Z-intel: Blackboard precautionary outage
2026-12-27T0355Z-intel: Springer Nature incident
2026-12-27T0355Z-intel: La Ciotat commune website intrusion
2026-12-27T0355Z-intel: Federal Parliament website restriction over the holidays
2026-12-27T0355Z-intel: BENU.ch and McDrogerie.ch data breach

import yaml, sys
P="/home/user/ctipilot/work/2026-12-27T1406Z-audit/verification.iter1.s5.claims.yaml"
PDF="https://media.defense.gov/2026/Jul/09/2003959498/-1/-1/1/CSA_IMPROVE_ROUTER_HYGIENE.PDF"
TAL="https://blog.talosintelligence.com/static-tundra/"
KEV="https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
NCUK="https://www.ncsc.gov.uk/news/uk-and-allies-urge-critical-sectors-to-improve-defences-against-russian-intelligence-targeting"
BCSW="https://www.bleepingcomputer.com/news/security/sandworm-hackers-linked-to-failed-wiper-attack-on-polands-energy-systems/"
BCSAN="https://www.bleepingcomputer.com/news/security/eu-and-uk-hit-russia-with-first-joint-cyber-sanctions-package/"
CF="https://www.cert.ssi.gouv.fr/cti/CERTFR-2026-CTI-005/"
CPL="https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/"
NC="https://security-hub.ncsc.admin.ch/#/posts/12880"
HE="https://www.heise.de/news/Ubiquiti-schliesst-mehrere-kritische-Sicherheitsluecken-11431726.html"
UBI="https://community.ui.com/releases/Security-Advisory-Bulletin-067/fc4a3488-7c43-4628-8bab-f715e96dbfc9"
MS="https://www.microsoft.com/en-us/security/blog/2026/07/31/captivecrunch-midnight-blizzard-targets-travelers-worldwide-for-malware-delivery-and-credential-theft/"
RQ="https://reliaquest.com/blog/threat-spotlight-dns-poisoning-tactics-expand-to-hospitality/"
EX="https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/"
ACU="https://security-advisory.acronis.com/updates/UPD-2612-c862-3fbe"
ACA="https://security-advisory.acronis.com/advisories/SEC-12645"
AC65="https://security-advisory.acronis.com/advisories/SEC-12765"
HN="https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/"
ASA="https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV"
R=[
# FSB
("cbe13e331d","ok",NCUK,"The UK together with EU member states has also today formally attributed the December 2025 attack on Poland's energy grid to Russia's FSB Centre 16"),
("edd278cdd8","F13",CPL,"shows a high degree of overlap with the infrastructure used by the activity cluster publicly known as Static Tundra (Cisco), Berserk Bear (CrowdStrike); no FSB or Centre 16 on the page"),
("fab2b6079f","ok",PDF,"The actors scan for Internet IP ranges with active Simple Network Management Protocol (SNMP) agents that accept common or default community strings"),
("2e7be64ee2","ok",PDF,"Example OIDs include: 1.3.6.1.4.1.9.9.96.1.1 (Cisco Config Copy) 1.3.6.1.4.1.9.9.96.1.1.1.1.5 (Config Copy Server Address"),
("662485eccc","ok",PDF,"CVE-2008-4128 only affects end-of-life Cisco devices."),
("209f52c31f","ok",PDF,"related to this activity: Berserk Bear, Energetic Bear, Crouching Yeti, Dragonfly, Ghost Blizzard, Static Tundra"),
("f22238eb33","ok",TAL,"Since 2015, Cisco Talos has observed the compromise of unpatched and often end-of-life Cisco networking devices by a highly sophisticated threat actor."),
("d41c3d6c3c","ok",PDF,"These scans, run via proxies, consist of SNMP Set-Requests from a spoofed IP address containing Object Identifiers (OIDs) that instruct the SNMP agent"),
("4ce4f93f4a","ok",PDF,"The actors previously exploited at least the following CVEs: CVE-2018-0171, CVE-2008-4128"),
("5b9e907564","ok",KEV,"CVE-2018-0171 dateAdded 2021-11-03; CVE-2008-4128 Cisco IOS Cross-Site Request Forgery Vulnerability dateAdded 2026-07-13"),
("36c058babc","ok",NCUK,"has also today formally attributed the December 2025 attack on Poland's energy grid to Russia's FSB Centre 16"),
("6dbda0466e","ok",BCSW,"The group is believed to be part of Russia's Military Unit 74455 of the Main Intelligence Directorate (GRU)"),
("517965c4a4","ok",PDF,"Service Announcement of the decade-plus FSB Center 16 cyber activity by providing additional tactics, techniques, and procedures (TTPs)"),
("393bb7c908","F3",TAL,"Talos page lacks OID 1.3.6.1.4.1.9.9.96.*; the two example OIDs are only in the joint advisory PDF"),
("8682cf8d15","ok",TAL,"The extracted configuration may reveal credentials and/or Simple Network Management Protocol (SNMP) community strings"),
("8a416b8687","ok",PDF,"If they are necessary, change all community strings from defaults and only allow read-only community strings rather than read-write access."),
("0091d93ec2","ok",CF,"today (13 July 2026) of two formal attribution statements by the French Minister for Europe and Foreign Affairs"),
("ccff9001f9","F3",CF,"page gives only sector list: ministries, entities in the diplomatic, defence, justice, and technology sectors; no 2017, 2018, 2019 or 2025 victim cases"),
("2dd7dd8b99","ok",CF,"The malicious cyber activities of the 16th Centre of the FSB against France and its European partners are the subject today (13 July 2026) of two formal attribution statements"),
("62b0676e7e","ok",PDF,"While SNMP scanning is the primary method the actors use to discover and exploit poorly configured networking devices, they occasionally exploit common vulnerabilities"),
("5387c9a717","ok",BCSW,"According to ESET, Sandworm is behind the attack"),
("7ee678c085","ok",CPL,"shows a high degree of overlap with the infrastructure used by the activity cluster publicly known as Static Tundra"),
("b74690f1ac","F3",CF,"HTML summary page does not carry the 2025 case or 'potentially linked'; only the linked PDF CERTFR-2026-CTI-005.pdf does"),
# Ubiquiti
("3645d776ee","ok",NC,"Timestamp of the Information: 27.08.2026; Advisory: community.ui.com Security-Advisory-Bulletin-067; Supporting: News Coverage: heise.de"),
("966c6907c5","ok",NC,"Successful exploitation could allow network-adjacent attackers to completely compromise affected devices"),
("854138eeb0","ok",HE,"Network Attached Storage vor Version 5.1.32 und Express vor Version 4.0.17 (CVE-2026-77550, CVSS 10.0"),
("17a4310dd1","ok",HE,"Umgehung der Authentifizierung in UniFi OS-Geraeten oder -Instanzen vor UniFi OS Server 5.1.37"),
("dfbfe5ca71","ok",NC,"[Advisory] Ubiquiti: Multiple Critical Vulnerabilities created 2026-08-27, Published 2026-08-27"),
("7e071ac8ba","F3",UBI,"community.ui.com serves a 'Loading Ubiquiti Community' JS shell; a vendor bulletin cannot carry that NCSC relays it"),
("5ce0d034e3","ok",NC,"Network access to UniFi OS management interfaces or applications; some attacks require low or high privileges."),
("6f69202a36","ok",HE,"Befehlsschmuggel in UniFi Talk Application vor Version 5.3.2 (CVE-2026-77554, CVSS 10.0"),
("73921a5cd4","ok",NC,"Current exploitation status: UNKNOWN"),
("4a5ef63dbe","ok",HE,"So haben Kriminelle Ende Juni dieses Jahres Schwachstellen in Unifi OS attackiert, die Ubiquiti Ende Mai mit Softwareflicken ausgebessert hat."),
("d3246d4d30","ok",NC,"A critical security update has been released by Ubiquiti to address 22 vulnerabilities affecting numerous UniFi ecosystem products."),
("1617d47aa8","ok",NC,"CVE-2026-77554 CVSS3.1: 10.0 (CRITICAL) - Unauthenticated command injection in UniFi Talk"),
("41fda5b866","ok",NC,"CVE-2026-77552 CVSS3.1: 9.8 (CRITICAL) - Unauthenticated command injection in UniFi Enterprise Audio/Video Bridge"),
("11ed682ad3","ok",NC,"Vendor patches are available."),
("6c72adae40","ok",NC,"UniFi Enterprise Audio/Video Bridge - UniFi Protect AI Key - UID Enterprise Agent"),
("a7432b96f6","ok",NC,"Current exploitation status: UNKNOWN; AFFECTED PRODUCTS: UniFi OS Server, UniFi Protect Application, UniFi Talk Application"),
("3cc94d50c3","ok",HE,"Befehlsschmuggel in UniFi OS Server vor Version 5.1.37 (CVE-2026-77539, CVSS 9.9"),
("69eea23127","ok",HE,"Dream Routers, Enterprise Fortress Gateway, Cloud Gateways, Dream Wall und Express 7 vor Version 5.1.31"),
("2a8a77f814","ok",HE,"Dream Machines, Enterprise Firewall Core, Dream Routers, Enterprise Fortress Gateway, Cloud Gateways, Dream Wall und Express 7 vor Version 5.1.31, Network Attached Storage vor Version 5.1.32"),
("1f6d5bf1f1","ok",NC,"Many of these flaws carry maximum severity ratings, enabling network-based attackers to bypass authentication"),
# CaptiveCrunch
("60cafc4e9f","ok",RQ,"ReliaQuest assesses that this tradecraft is similar to that of APT28 (also known as Fancy Bear and Forest Blizzard)"),
("ed9c3e90b1","ok",MS,"On September 29, 2026, Microsoft Threat Intelligence observed Storm-2945, a sub-cluster of Midnight Blizzard, resuming their CaptiveCrunch campaign"),
("4503a477d1","ok",RQ,"Organizations that enforce always-on, full-tunnel VPN on corporate devices are effectively protected from this technique"),
("46e46f83ee","F3",MS,"reporting from Black Lotus Labs suggesting that multiple hospitality managed service providers are implicated"),
("7674c01eff","ok",RQ,"ReliaQuest assesses that this tradecraft is similar to that of APT28"),
("bb4eb636cd","ok",RQ,"This campaign isn't currently assessed to be FrostArmada itself, but it shares enough tactics, techniques, and procedures (TTPs) to suggest tradecraft reuse at a minimum"),
("4fa6986378","ok",MS,"that we publicly disclosed in April 2026, we attribute this campaign, which we call CaptiveCrunch, to Storm-2945"),
("cb6340615f","ok",MS,"Microsoft recommends blocking device code flow"),
("fdb6618ae3","ok",MS,"Microsoft has identified widespread compromise of Wi-Fi networks at hospitality-related organizations and other networks serviced by captive portal equipment in several countries"),
("281525c754","ok",MS,"threat actors could replay SSO sessions without browser cookies"),
("a7022c5e05","ok",RQ,"The compromised devices we investigated were appliances primarily used at hotels and other organizations running captive Wi-Fi services."),
("df52af4007","ok",MS,"After extraction, the browser is stopped and relaunched with --restore-last-session to avoid alerting the user"),
("8fae29a2c9","ok",MS,"has also delivered malware purporting to be browser or operating system updates in response to automated connectivity checks issued by users' browsers"),
("d24e07e3d3","ok",MS,"Storm-2945's continued access to these upstream providers has likely enabled this rapid re-deployment."),
("ebed0485da","ok",MS,"resuming their CaptiveCrunch campaign, using manipulated network traffic and captive portals in the hospitality sector to gain access to targets"),
("b32e461e29","ok",MS,"we have observed a Rust variant of CornFlake, with characteristics consistent with continued AI"),
("4f9604a9a5","ok",MS,"This threat actor is known to primarily target governments, diplomatic entities, non-governmental organizations (NGOs), and information technology (IT) service providers"),
# ARTEX
("adbef3ab6c","F18",EX,"If you use Okta self-service registration, review accounts created since October 13, 2026, and any Okta Verify enrollments on them."),
("2fbf5ce8c8","ok",EX,"review accounts created since October 13, 2026, and any Okta Verify enrollments on them"),
("87187d4894","ok",EX,"New self-registered accounts that quickly enroll Okta Verify and start SSO sign-ins match what we saw."),
("2d1e0d3864","ok",EX,"3. If you use Okta self-service registration, review accounts created since October 13, 2026"),
# Acronis
("a5cd0ea5dd","ok",ACU,"Acronis Backup extension for Plesk 1.8.13.666; Acronis Backup plugin for cPanel & WHM 1.9.3.1040"),
("b0b88d3d87","ok",HN,"until it ships, it tells them to downgrade to 1.9.3 by running an rpm command with root privileges. After updating, admins should look for unexpected changes to protection plans"),
("e9b8d78fa4","ok",ACU,"SEC-12777 | CVE-2026-152080 | high 8.8 | ... | Acronis Backup extension for Plesk 1.8.13.666; Acronis Backup plugin for cPanel & WHM 1.9.3.1040"),
("7b18e7751d","ok",ACU,"This update contains fixes for 2 high and 1 low severity security vulnerabilities ... We see no signs of active exploitation of the vulnerabilities listed on this page."),
("c13797dc80","ok",ACU,"Product: Acronis Backup plugin for cPanel & WHM (Linux)"),
("ed38d93a19","ok",AC65,"Acronis Backup plugin for cPanel & WHM: fixed in build 1.9.3.1039 (Linux)"),
# ASA
("7f7ad4cbfa","ok",ASA,"However, those releases do not include the fixes for the vulnerabilities that are described in the security advisory [Cisco Secure Firewall Adaptive Security Appl"),
("ce26ee8b7c","ok",ASA,"is fixed in the first fixed releases that are listed in the security hardening advisory"),
]
rows=[]
for c,v,u,p in R:
    assert len(p)<=200, (c,len(p))
    rows.append({"claim_id":c,"verdict":v,"source_url":u,"passage":p})
open(P,"w").write("claims:\n"+"".join("- "+yaml.safe_dump(r,default_flow_style=True,width=10000,allow_unicode=True,sort_keys=False).strip()+"\n" for r in rows))
print(len(rows))

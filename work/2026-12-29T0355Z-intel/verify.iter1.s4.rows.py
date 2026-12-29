import yaml
U='https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/'
H='https://security.hitachivantara.com/api/v1/security-advisories/29294'
O='https://advisories.orangecyberdefense.com/api/advisories/170/'
E='https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033'
C='https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch'
F='https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/'
R=[
('eb67b7daf9','ok',U,'attackers compromised a government web server in Southeast Asia and installed an RMM client as a fallback channel into the network.'),
('2926505649','ok',U,'We provide practical hunting guidance for each layer, describing the artifacts that indicate misuse rather than routine administration.'),
('8c7f973dad','ok',U,'we examined two intrusion sets from our 2026 telemetry that exemplify how different attackers exploit RMM tools.'),
('e2978ad087','ok',U,'From an automated criminal operation targeting hundreds globally (CL-CRI-1313) to a precision hands-on-keyboard intrusion against a government entity (CL-UNK-1332)'),
('add847de7e','ok',U,'date_published: "2026-12-28"  # JSON-LD datePublished'),
('3df15a8045','ok',U,'the attackers ran AnyDesk’s uninstall command (--remove) and deleted their web shells. The AnyDesk service, however, kept running and stayed connected to AnyDesk relays'),
('0930f284bb','ok',U,'Chained RMMs: an RMM installed from within another RMM’s session, or several remote access tools staged in the same session as backup channels.'),
('2e07a639d8','ok',U,'RMM sessions outside the organization’s support hours or outside the host’s normal activity window also add weight — particularly on servers.'),
('9e66e0782b','ok',U,'Maintaining an inventory of approved tools, and enforcing it through application control where possible, makes this layer far more effective.'),
('8f8653a0d8','ok',U,'The RMM client binary also carries the operator’s configuration inside its Authenticode signature block.'),
('a2e6915e2f','ok',U,'The first step weakens the host’s defenses and adds persistence through a Run key and a scheduled task.'),
('261bd4a2c8','ok',U,'the attackers downloaded the genuine AnyDesk installer from the vendor’s website along with curl.exe. They installed it silently as a service and set an unattended-access password'),
('179517ed0a','ok',U,'Figure 8 shows the four layers of the RMM-abuse detection framework with examples of suspicious artifacts for each layer.'),
('5e3cbc5f8a','ok',U,'installers fetched or run by built-in Windows utilities such as curl.exe, bitsadmin.exe or certutil.exe, or silently invoked via msiexec.exe with /qn or /quiet outside known deployment tooling.'),
('ba36748cdf','ok',U,'Rogue script host: installers launched by a process that should never install software, such as the w3wp.exe IIS worker process.'),
('6b7ebd68d2','ok',U,'For self-hosted products such as ScreenConnect, the relay address appears in the client’s command line and can be compared with the organization’s own instance.'),
('dda2eb06a1','ok',U,'An RMM tool is legitimate for authorized use. It is signed by a reputable vendor, its traffic is typically allowed by organizations'),
('4d17dd17f7','ok',U,'The attackers behind this cluster of activity distribute trojanized downloads of popular software that silently install a rogue RMM client.'),
('55887ff3e3','ok',U,'The attackers used a rogue RMM client to deploy Digger, a previously unknown RAT'),
('e4e24741c6','ok',U,'we identified an activity cluster tracked as CL-UNK-1332 where attackers compromised a government web server in Southeast Asia'),
('ccd0339400','ok',U,'Digger, a previously unknown RAT that manages cryptominers and steals credentials.'),
('69547ed94d','ok',H,'(Technical Alert) CVE-2026-160357: “Unauthenticated Remote Code Execution in Hitachi Content Platform'),
('07bf94b291','ok',H,'Until a fixed version can be applied, disable the HCP metadata query API (MQE Search) using one of the following options.'),
('f579f257d4','ok',H,'A critical security vulnerability affecting Hitachi Content Platform (HCP) has been identified and assigned CVE-2026-160357.'),
('856d64cf8d','ok',H,'could allow an unauthenticated remote attacker with network access to an affected HCP system to execute arbitrary code on the underlying node.'),
('d69e6c5e97','ok',H,'Stopping only the MQE indexer does not block the vulnerable path and is not a sufficient mitigation.'),
('55cc73adb1','ok',H,'· CVE-2026-160357: Affected (versions <=10.1.1.14)'),
('6319ff18ef','ok',H,'"publication_date":"2026-12-28","cvss_score":9.3,"severity":"critical"'),
('05312f6065','ok',H,'Important: Disabling the metadata query API affects applications that rely on the HCP Search API.'),
('faf29b4ded','ok',H,'Systems that have the metadata query API (MQE Search) enabled and are reachable over the network should be considered at risk'),
('13dc3c1d4c','ok',H,'Review the HCP gateway access logs for suspicious requests to the query endpoint (/query), Apache Solr administrative activity, and unexpected JSP files in the gateway web root'),
('d92b711dd1','ok',H,'combined exploitation of an authentication bypass and the Apache Solr CoreAdmin functionality, which may allow an unauthorized party to place and execute malicious files'),
('43267ece69','ok',H,'The mitigations above block new exploitation attempts. They do not remove files an attacker may already have placed on the system'),
('c268ddae1a','F4',E,'This vulnerability has been exploited in the wild.'),
('b90e002cf7','ok',E,'Affected products: Evidian Web Access Manager 9.0.7.5 ≤9.0.9.10; Evidian Web Access Manager (SaaS) ≤2026-12-14.'),
('7379701922','F18',F,'propose des mesures de contournements provisoires permettant de réduire la surface d\'exposition si l\'installation du correctif n\'est pas envisageable'),
('bedf787274','ok',O,'"fixed_versions": "[\\"9.0.10.8 Evolution 10 HotFix 2\\",\\"9.0.10.9 Evolution 10 PL1 HotFix 4\\",\\"9.0.10.14 Evolution 10 PL3 HotFix 6\\"'),
('1d886cdae3','F3',O,'"ocd_published_date": "2026-12-08", "criticity": "critical", "cve": "CVE-2026-146670"'),
('311ab6cd72','ok',C,'While patching appliances or software to the newest version may protect against future exploitation, it does not remediate historic compromise.'),
('a0c52a9462','ok',O,'"change_message": "Advisory updated. Changes : Affected Product Fields, Impact Fields, Source Fields"'),
('d71e660f13','ok',E,'Evidian Web Access Manager 9.0.7.5 ≤9.0.9.10'),
('822d9afa29','F3',C,'Evidian also recommends auditing the WebAuthn credential store and revoking any illegitimate FIDO2 credentials.'),
]
open('verification.iter1.s4.claims.yaml','w').write(yaml.safe_dump({'claims':[{'claim_id':a,'verdict':b,'source_url':c,'passage':d} for a,b,c,d in R]},allow_unicode=True,sort_keys=False,width=1000))
print(len(R))

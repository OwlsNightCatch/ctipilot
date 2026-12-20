import yaml
R = []
def row(i, v, u, p): R.append({"claim_id": i, "verdict": v, "source_url": u, "passage": p[:200]})
GH="https://github.com/advisories/GHSA-c5pf-6p5j-gj87"
JD="https://docs.jfrog.com/releases/docs/jfrog-security-advisories"
SW="https://www.securityweek.com/critical-jfrog-artifactory-vulnerability-reportedly-exploited-in-the-wild/"
THN="https://thehackernews.com/2026/09/attackers-exploit-critical-jfrog.html"
WZ="https://www.wiz.io/blog/artifactory-under-attack-in-the-wild-exploitation-of-cve-2026-42016-cve-2026-4201"
IO="https://www.ionix.io/threat-center/cve-2026-82329/"
HC="https://www.huntress.com/blog/citrixbleed-2-dragonforce-ransomware"
CX="https://support.citrix.com/external/article/CTX693420/netscaler-adc-and-netscaler-gateway-secu.html"
EU="https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-156454"
NI="https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf"
AP="https://support.apple.com/en-us/148170"
SY="https://www.synology.com/en-global/support/security/Synology_SA_26_20"
# JFrog
row("29daa7ba80","ok",GH,"JFrog Artifactory contains an authentication weakness that, under default configuration, may allow an unauthenticated attacker with network access to obtain administrative privileges.")
row("3f153490b4","ok",SW,"WatchTowr reported on Tuesday that it has already seen in-the-wild exploitation of CVE-2026-82329, \"with attackers minting themselves admin tokens\".")
row("5e378aa184","ok",JD,"Cloud Environment: Affected Cloud environments have already been fortified. No action is required for cloud instances. (six branch rows 7.111/7.117/7.125/7.133/7.146/7.161 in the affected table)")
row("2552309351","ok",SW,"Data from watchTowr’s global Attacker Eye honeypot network shows attackers minting administrator tokens and enumerating users, groups, credential sets and federated access topologies")
row("4af77d453b","ok",WZ,"Any instance found with these plugins therefore needs its token certificate reset, not merely an upgrade.")
row("3b6a4c41a2","ok",GH,"Published Aug 28, 2026 ... JFrog Artifactory contains an authentication weakness that, under default configuration, may allow an unauthenticated attacker with network access to obtain administrative privileges.")
row("827f4efc00","ok",IO,"Trigger conditions: the vulnerable behavior is present in default, out-of-the-box configurations of self-hosted Artifactory instances.")
row("3bb54b755a","ok",THN,"Instances without an additional join key configured receive a 'phantom' join key that attackers can abuse to forge access and mint administrator-level credentials")
row("e8778424e0","ok",JD,"| Artifactory | 7.146.0 > 7.146.36 | 7.146.38 | ... | Artifactory | 7.111.4 > 7.111.21 | 7.111.21 |")
row("6ffdeb4064","ok",JD,"Medium | CVE-2026-66384 | An authenticated user may write data outside the intended Docker cache path ... | <7.146.35; 7.161.0 -> 7.161.16 | 12 Aug 2026 | 12 Aug 2026")
row("f71ccaf64b","ok",JD,"Containerized / Helm deployments can set the equivalent environment variable instead: JF_SHARED_SECURITY_ADDITIONALJOINKEYS. 2. Restart the Access service (or the JPD)")
row("c02a49ae9f","F13",WZ,"Since admin access is granted to the actor, post-exploitation varies. Across compromised Artifactory instances, we observed: ... Groovy plugin deployment (the CVE-2026-82329 section's own list omits plugins)")
row("8d631f89a6","ok",WZ,"date_published: 2026-09-10 ... Wiz Research has identified active, in-the-wild exploitation of three critical and high-severity vulnerabilities; JFrog description gives no request path")
row("65e2c7250d","ok",SW,"A critical vulnerability in JFrog Artifactory is reportedly being exploited in the wild just days after its public disclosure.")
row("37e506724d","ok",IO,"Immediate: self-hosted Artifactory instances should be upgraded to the patched version for their branch — 7.111.21, 7.117.28, 7.125.20, 7.133.29, 7.146.38, or 7.161.20")
row("ddd8310ac4","ok",THN,"In limited cases, threat actors created backdoor users and enumerated existing Artifactory users, their groups, tokens, and the system's federated access topologies.")
row("79362a3352","ok",JD,"Edit your system.yaml and add the generated additionalJoinKeys value under shared > security ... 2. Restart the Access service (or the JPD) for the change to take effect.")
row("93befade1c","F13",WZ,"Across compromised Artifactory instances, we observed: ... Groovy plugin deployment — listed under 'Since admin access is granted', not in the CVE-2026-82329 exploitation list")
row("22689ae358","ok",JD,"JFrog Artifactory contains an authentication weakness that, under default configuration, may allow an unauthenticated attacker with network access to obtain administrative privileges.")
row("dfcabf0cfe","F13",WZ,"Wiz: plugin list sits under 'Since admin access is granted to the actor ... Across compromised Artifactory instances', after chains of CVE-2026-42018/42016/82329, not CVE-2026-82329 alone")
# Citrix
row("cc7fceb141","ok",HC,"we responded to a half-dozen incidents at unrelated organizations—different industries ... so mechanically similar that by the latest case we could predict the next artifact")
row("b290d59c54","ok",CX,"we recommend running the following commands to terminate all active ICA and PCoIP sessions after all NetScaler appliances in the HA pair or cluster have been upgraded to the fixed builds")
row("aace419365","ok",CX,"NetScaler ADC 13.1-FIPS and NDcPP BEFORE 13.1-37.235-FIPS and NDcPP - NetScaler ADC 12.1-FIPS BEFORE 12.1-55.328-FIPS; CVSS v4.0 Base Score: 9.3; KEV added 2025-07-10")
row("3409dfcec5","ok",HC,"date_published: 2026-07-09 (Huntress JSON-LD); itsecurityguru published 2026-07-09; Sophos corroborates STAC3725")
row("9e9ed261fb","ok",HC,"The affected appliance build was outside that CVE's vulnerable range, and the race condition requires the attacker to hold an authenticated session to race against, which never existed in our logs.")
row("25ee6b1f55","ok",HC,"Terminate outstanding sessions for appliances vulnerable to CVE-2025-5777. Session tokens harvested may be durable in nature and provide adversarial access even after patching.")
row("3a9b84bd0c","ok",HC,"When the appliance receives a POST request to the login endpoint (/p/u/doAuthentication.do and equivalents) in which the login form variable is present but empty ... roughly 127 bytes per request")
row("92144d62c4","ok",HC,"The tool itself is a small unsigned executable, dropped to a working directory such as C:\\temp ... renamed frequently per victim ... frequently delivered inside a password-protected archive")
row("1880bd465c","ok",HC,"Session tokens harvested may be durable in nature and provide adversarial access even after patching. (page says 'different industries' and names none)")
row("9ed7a44530","ok",CX,"NetScaler ADC and NetScaler Gateway versions 12.1 and 13.0 are now End Of Life (EOL) and are vulnerable. Customers are recommended to upgrade their appliances to one of the supported versions")
row("3142e2de59","ok",None,"tools/attack_data.py --lookup: T1550.004 active · Web Session Cookie · lateral-movement; T1550.001 active · Application Access Token")
row("44f2dc2af9","ok",CX,"CVE-2025-5777 ... CVSS v4.0 Base Score: 9.3 (CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:L/SI:L/SA:L); 12.1 and 13.0 End Of Life (EOL) and are vulnerable")
# DrayTek
row("1b4812166d","ok",EU,"The attack may be launched remotely. The exploit has been released to the public and may be used for attacks. Upgrading to version 4.4.6.4 addresses this issue.")
row("6270b1e2bb","ok",EU,"The manipulation results in stack-based buffer overflow. The attack may be launched remotely. The exploit has been released to the public and may be used for attacks.")
row("a962fee28d","ok",EU,"Assigner: VulDB. Published Dec 15, 2026 ... CVSS 4.0 base score 10.0 ... up to 4.4.6.3 ... Upgrading to version 4.4.6.4 (repo fresh read 2026-12-20: 404, commit-date label not re-readable)")
row("13399a1a52","unreadable",NI,"NCSC Ireland/EUVD carry 'may be launched remotely', public exploit, 4.4.6.4; the repo-attributed clauses (code execution via DNS response to WAN, PoC target 4.4.6.3) rest on a repository now 404")
row("985ccc13f3","ok",EU,"CVSS 4.0 base score 10.0, vector CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H/E:P ... Vigor3912S up to 4.4.6.3 ... Upgrading to version 4.4.6.4")
row("3717eea5cd","ok",NI,"Published: 15th December 2026 ... The exploit has been released to the public and may be used for attacks; EUVD Published Dec 15, 2026")
row("4098d52b7b","ok",NI,"A security flaw has been discovered in DrayTek Vigor2962, Vigor2962P, Vigor3910, Vigor3912 and Vigor3912S up to 4.4.6.3.")
row("28cc1c7d9c","unreadable","https://github.com/yikesoftware/draytek_drayos_dns_cname_stack_overflow","Fresh read 2026-12-20: 'Target URL returned error 404: Not Found'; the demonstrated administrator-account action cannot be re-read (web.archive.org snapshot not reachable)")
row("8021728d58","ok",EU,"CVSS 4.0 base score 10.0 ... The attack may be launched remotely ... Upgrading to version 4.4.6.4 addresses this issue; NCSC PDF: 'up to 4.4.6.3'")
row("ac5b4540c0","ok",EU,"EUVD and NCSC Ireland PDF carry only 'up to 4.4.6.3'; grep for 3.9.3 and 4.3.5.1 on both pages: no match; repo URL fresh read: 404")
row("858c8c4615","ok",EU,"CVSS 4.0 base score 10.0 ... Vigor3912S up to 4.4.6.3 ... Upgrading to version 4.4.6.4 addresses this issue.")
# macOS
row("2356689d92","ok",AP,"Impact: An attacker on the network may be able to authenticate to Screen Sharing without valid credentials")
row("01c255f08e","ok","https://advisories.ncsc.nl/2026/ncsc-2026-0280.html","In al deze gevallen was root toegang verkregen op het getroffen systeem en een Monero crypto miner geplaatst. (fixed 26.6.1/15.7.9/14.8.9 per Apple pages)")
row("693575fa9a","ok",AP,"Impact: An attacker on the network may be able to authenticate to Screen Sharing without valid credentials")
row("3814b7ec30","ok","https://www.huntress.com/blog/macos-screen-sharing-rce-patched","the session username `root` is a suspicious indicator ... If a threat actor attempts to guess a valid account, the Screen Sharing events will include the attribute `session_username: null`")
row("46f4228808","ok","https://advisories.ncsc.nl/2026/ncsc-2026-0280.html","Update: ... actief misbruik ... poort 5900 ... In al deze gevallen was root toegang verkregen ... Monero crypto miner (rev 1.0.1, Publicatie 12-08-2026)")
row("61bfaada62","F3","https://blog.calif.io/p/no-country-for-old-passwords","The researcher who started all this found around 40,000 Macs with Screen Sharing reachable from the Internet. (the scan is the researcher's, linked from x.com; Calif relays it)")
row("b5ec0b036c","F3","https://blog.calif.io/p/no-country-for-old-passwords","The researcher who started all this found around 40,000 Macs with Screen Sharing reachable from the Internet.")
# nginx
row("25b0bb1dab","ok","https://cert.europa.eu/publications/security-advisories/2026-022/","All five vulnerabilities can lead to unauthenticated code execution with the privileges of the NGINX worker process; CSA: CVE-2026-123007 is reportedly being actively exploited; CERT.at: R33 bis R36 keine Updates")
row("9298d44e78","ok",SY,"DSM Enterprise 1.0 | Critical | Upgrade to 1.0.1-101205-1 or 1.0.1-101795-1 or above. ... CVE-2026-123007 allows remote attackers to read or write arbitrary files")
row("148d87a838","ok",SY,"| 6 | 2026-12-09 | Update fix status for DSM 6.2. | | 7 | 2026-12-11 | Update fix status for DSM Enterprise 1.0. |")
row("d7f5da9dad","F4",SY,"Entry text: 'two days before the previous update described that fix as still ongoing' ; the 2026-12-13 section (rewritten this fire) now says DSM Enterprise 1.0 fixed; Synology rev 7 = 2026-12-11")
row("b7c08b5514","F4",SY,"Record summary: 'which the 2026-12-13 update described as still pending' ; current 2026-12-13 section reads 'on 2026-12-11 to list DSM Enterprise 1.0 as fixed in 1.0.1-101205-1 or 1.0.1-101795-1'")
# F5
row("999cc43010","ok","https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986","EUVD-2026-29986 (CVE-2026-41225) ... updated Dec 17, 2026 ... Exploited since Dec 16, 2026, 12:00:00 AM.")
row("1357400cd5","F3","https://euvd.enisa.europa.eu/enisa/eu_vulnerability_database/EUVD-2026-29986","Exploited since Dec 16, 2026, 12:00:00 AM. (page says nothing of CISA; the CISA listing date is on the CISA alert cited elsewhere in the entry)")
row("bafb02ad02","ok","https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog","CVE-2026-41225 F5 BIG-IP Incorrect Use of Privileged APIs Vulnerability (CISA alert, Release Date December 16, 2026); EUVD: Exploited since Dec 16, 2026")
with open("work/2026-12-20T1406Z-audit/verification.iter3.s3.claims.yaml","w") as f:
    f.write("claims:\n")
    for r in R:
        f.write("  - " + yaml.safe_dump(r, default_flow_style=True, width=10000, allow_unicode=True).strip() + "\n")
print(len(R))

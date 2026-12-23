import yaml

RUN = "2026-12-23T0355Z-intel"

def S(url, publisher, date, role):
    return {"url": url, "publisher": publisher, "date": date, "role": role}

def C(text, kind, owner, url, passage):
    return {"text": text, "kind": kind, "owner": owner, "source_url": url, "passage": passage}

def E(quote, attribution, url):
    return {"quote": quote, "attribution": attribution, "source_url": url}

items = []

# 1 Danfoss
DF = "https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/"
DFI = "https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/"
MB = "https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a"
items.append({
 "title": "Danfoss now states CVE-2026-129713 in AK-SM 800A is fixed in software 5.5.2 (DSA-2026-12-01 revised 2026-12-22)",
 "sources": [S(DF, "Danfoss (DSA-2026-12-01, update of 22 December 2026)", "2026-12-22", "primary"),
             S(MB, "Midnight Blue (page prints November 2026; day as the entry records it)", "2026-11-11", "corroborating"),
             S(DFI, "Danfoss (security advisories index)", "2026-11-20", "corroborating")],
 "discovery_trace": "first seen at: revision-watch (slice.S1), URL " + DF + " -> primary (no pivot needed); Midnight Blue re-read for the CVE mapping, index re-read with --fresh",
 "summary": "Danfoss revised DSA-2026-12-01 on 22 December 2026: the advisory for the unauthenticated stack-based buffer overflow in a CGI handler of AK-SM 8xxA controllers (CVE-2026-129713, CVSS 9.3, version 5.4.0 and earlier) now states it is fixed in software version 5.5.2, and says Danfoss will further remove the option to disable Strict mode. Midnight Blue registered its six pre-authentication overflows under this same CVE id, so Danfoss's statement is made for that id; the advisory itself describes one overflow and does not enumerate six. Danfoss's advisory index, read the same day, still shows the older 'upcoming software version 5.5.x' wording with a 2026-11-20 last-update date. This changes the covered entry's 'no confirmed fix' statement: owners of internet-reachable AK-SM 800A units can now move to 5.5.2, keeping the units off the internet as before. DSA-2026-12-02 (weak passwords on legacy AK-SC 355 and AK-SM 800, exploited per Danfoss) is unchanged.",
 "claims": [
   C("Danfoss states the vulnerability is fixed in AK-SM 8xxA software 5.5.2", "fact", "Danfoss", DF, "This vulnerability bas been fixed in Danfoss AK-SM 8xxA Series software version 5.5.2."),
   C("The advisory was updated on 22 December 2026", "fact", "Danfoss", DF, "22 December,2026: Update"),
   C("Affected: 5.4.0 and earlier", "fact", "Danfoss", DF, "Danfoss AK-SM 8xxA - version 5.4.0 and earlier"),
   C("Danfoss will remove the option to disable Strict mode", "claim", "Danfoss", DF, "Further, we will remove the option that customers can disable the product Strict mode."),
   C("Midnight Blue's findings are collectively registered as CVE-2026-129713", "claim", "Midnight Blue", MB, "These vulnerabilities have been collectively registered as"),
   C("Midnight Blue counts six stack-based buffer overflows", "claim", "Midnight Blue", MB, "Multiple (6) stack-based buffer overflows"),
   C("Danfoss's advisory index still says an upcoming 5.5.x version will address it", "fact", "Danfoss", DFI, "This vulnerability will be addressed in Danfoss AK-SM 8xxA Series upcoming software version 5.5.x."),
 ],
 "evidence": [E("This vulnerability bas been fixed in Danfoss AK-SM 8xxA Series software version 5.5.2.", "Danfoss", DF)],
 "region_nexus": "Europe including Switzerland (the covered refrigeration-attack campaign)",
 "primary_sector_nexus": "indirect", "sector": "public-sector",
 "cves": ["CVE-2026-129713"], "techniques": ["T1190"],
 "affected_products": ["Danfoss AK-SM 800A"],
 "entity_keys": ["incident:danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack-2026-10", "product:danfoss-ak-sm-800a"],
 "new_entities": [], "relation_suggestions": [],
 "verification": "SINGLE-SOURCE-VICTIM" if False else "SINGLE-SOURCE-OTHER",
 "confidence": "HIGH",
 "novelty": "update-of:2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack",
 "extended_notes": "Vendor's own fix statement (single source for the fix). The entry's title, headline, summary and cves[].fixed all say no fix is confirmed. CISA ICSA-26-328-03 CSAF (revision 1, 2026-11-24) read this run still says the fix will come in 5.5.x. The CVE's CVSS differs by source: Danfoss 9.3, Midnight Blue prints 9.8.",
 "cve_table": [{"cve": "CVE-2026-129713", "product": "Danfoss AK-SM 8xxA", "cvss": "9.3", "epss": None, "kev": False, "exploited": "not reported for this CVE", "affected": "5.4.0 and earlier", "fixed": "5.5.2 (Danfoss DSA-2026-12-01, update of 2026-12-22)", "type": "stack-based buffer overflow (RCE)", "vector": "network", "auth": "pre-auth", "source": DF}],
})

# 2 CAREL
CA = "https://cmslr.carel.com/documents/d/global/202673_security_advisory"
CF = "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1750/"
items.append({
 "title": "CAREL publishes its own advisory for exploited boss supervisor flaw CVE-2026-149358: exploitation observed in November 2026, compromise check and factory reset",
 "sources": [S(CA, "CAREL PSIRT (advisory 26073, v1.1)", "2026-12-21", "primary"),
             S(CF, "CERT-FR (CERTFR-2026-AVI-1750)", "2026-12-22", "corroborating")],
 "discovery_trace": "first seen at: anssi-fr probe, URL " + CF + " -> primary: CAREL advisory linked in its Documentation section, URL " + CA,
 "summary": "CAREL's own advisory for CVE-2026-149358 (26073, published 2026-12-21, last updated 2026-12-22 as v1.1) is now readable, which the covered entry said was not available. CAREL says exploitation of the built-in privileged service account with predictable credentials was observed in November 2026, that software release 2.x of the boss products is not affected, and that the fixed releases had shipped months earlier (Service Pack 1.15.0 on 2026-04-10 for boss, boss one and boss micro; hotfix 20260501 on 2026-05-26 for boss mini), so an updated site may already be covered. It adds a check the entry lacks: preserve and review device logs for unexpected privileged logins before and after updating (a clean log cannot rule out compromise), and where signs are found factory-reset the supervisor, change all passwords and update. If updating must wait, it says to keep the supervisor off the internet and, on boss 1.x, restrict the web administration service on TCP 8443 to authorised addresses. CERT-FR's CERTFR-2026-AVI-1750 restates the affected versions and dates exploitation from November 2026.",
 "claims": [
   C("Exploitation was observed in November 2026", "claim", "CAREL", CA, "Exploitation of this vulnerability was observed in November 2026."),
   C("Software release 2.x of the boss products is not affected", "fact", "CAREL", CA, "Software release 2.x of the boss products is not affected"),
   C("Service Pack 1.15.0 released 2026-04-10", "fact", "CAREL", CA, "Service Pack 1.15.0 for boss, boss one and boss micro (released on 2026-04-10)"),
   C("boss mini hotfix released 2026-05-26", "fact", "CAREL", CA, "Service Pack 1.15.0 hotfix 20260501 for boss mini (released on 2026-05-26)"),
   C("Review device logs before updating", "fact", "CAREL", CA, "Before updating, review and preserve the device logs and look for unexpected privileged logins"),
   C("A clean log review cannot rule out compromise", "fact", "CAREL", CA, "A clean log review cannot rule out a compromise."),
   C("Compromised devices: factory reset", "fact", "CAREL", CA, "Execute a factory reset following the guide"),
   C("boss 1.x: restrict TCP 8443", "fact", "CAREL", CA, "restrict the web administration service (TCP port 8443) to authorised addresses with an external firewall"),
   C("CERT-FR dates exploitation since November 2026", "claim", "CERT-FR", CF, "Depuis novembre 2026"),
 ],
 "evidence": [E("Exploitation of this vulnerability was observed in November 2026.", "CAREL", CA),
              E("CAREL is aware that in some cases this vulnerability has been exploited.", "CAREL", CA)],
 "region_nexus": "Europe including Switzerland", "primary_sector_nexus": "indirect", "sector": "public-sector",
 "cves": ["CVE-2026-149358"], "techniques": ["T1190", "T1078.001"],
 "affected_products": ["CAREL boss", "CAREL boss one", "CAREL boss micro", "CAREL boss mini"],
 "entity_keys": [], "new_entities": [], "relation_suggestions": [],
 "verification": "MULTI-SOURCE", "confidence": "HIGH",
 "novelty": "update-of:2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable",
 "extended_notes": "The entry's sourcing_note says no vendor bulletin or CVE record was available; the bulletin now is. cve.org had no record for the id when looked up this run (HTTP 404).",
 "cve_table": [{"cve": "CVE-2026-149358", "product": "CAREL boss / boss one / boss micro / boss mini", "cvss": "9.3", "epss": None, "kev": False, "exploited": "yes (CAREL: observed November 2026)", "affected": "all versions before Service Pack 1.15.0 (boss mini before 1.15.0 hotfix 20260501); release 2.x not affected", "fixed": "Service Pack 1.15.0; boss mini: Service Pack 1.15.0 hotfix 20260501", "type": "auth-bypass (weak built-in credentials)", "vector": "network", "auth": "pre-auth", "source": CA}],
})

# 3 Webmin
VC = "https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection"
GH = "https://github.com/advisories/GHSA-jm36-574g-7jfh"
CM = "https://github.com/webmin/webmin/commit/c65f8296891ad2b2fa740810a78359edcff68d40"
WS = "https://webmin.com/security/"
PL = "https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md"
BW = "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5487"
CW = "https://cyber.gc.ca/en/alerts-advisories/webmin-security-advisory-av26-1296"
items.append({
 "title": "Webmin through 2.680: unauthenticated login bypass to root when full PAM conversations are enabled, no fixed release yet (CVE-2026-156569)",
 "sources": [S(VC, "VulnCheck (CNA advisory)", "2026-12-21", "primary"),
             S(GH, "GitHub Advisory Database (GHSA-jm36-574g-7jfh)", "2026-12-21", "corroborating"),
             S(CM, "Webmin project (fix commit)", "2026-11-29", "primary"),
             S(PL, "Planck Defense and Aerospace (analysis and check script)", "2026-12-21", "corroborating"),
             S(WS, "Webmin (security page)", "2026-11-16", "corroborating"),
             S(BW, "BSI CERT-Bund (WID-SEC-2026-5487)", "2026-12-21", "corroborating"),
             S(CW, "Canadian Centre for Cyber Security (AV26-1296)", "2026-12-22", "corroborating")],
 "discovery_trace": "first seen at: bsi-de probe, URL " + BW + " -> pivot: GitHub advisory, URL " + GH + " -> primary: VulnCheck CNA advisory, URL " + VC + " and Webmin fix commit, URL " + CM,
 "summary": "VulnCheck published CVE-2026-156569 on 2026-12-21 (CVSS 4.0 9.3): in miniserv's full PAM conversation login, whitespace injected into the login name or the Host header shifts the fields of the reply the login process parses, so a failed login reads as success and yields a root session with OS command execution. The upstream fix commit narrows the precondition to PAM conversation logins and PAM-only users both enabled, and Webmin's security page says full PAM conversations are not on by default. The fixes are upstream commits of 2026-11-29 and 2026-12-20, after the 2.680 release, and Planck's analysis states 2.680 was still the latest and affected release on 2026-12-21. Webmin's security page lists a remote root via full PAM conversations under 'Webmin prior to 2.680', which conflicts with the CVE record's 'through 2.680' and leaves open whether that is the same flaw; the Canadian Cyber Centre's AV26-1296 (2026-12-22) also lists Usermin up to 2.580 as affected, which the CVE record does not name. Planck built a working proof of concept and withholds it until a fixed release ships; the flaw is not in KEV (checked 2026-12-23) and no exploitation is reported. Mitigation: turn off 'Support full PAM conversations?' or PAM-only logins and limit port 10000 to trusted addresses; hunt requests to /pam_login.cgi in miniserv.log and review the Webmin Actions Log, new accounts, SSH keys and cron jobs.",
 "claims": [
   C("Webmin through 2.680 has a pre-auth bypass in full PAM conversation login", "claim", "VulnCheck", VC, "Webmin through 2.680 contains an authentication bypass vulnerability in miniserv's full PAM conversation login that allows unauthenticated attackers to forge successful logins via whitespace field injection."),
   C("Root sessions and OS command execution", "claim", "VulnCheck", VC, "Attackers can insert spaces and extra fields into the Host header or username so a failed PAM login is parsed as success, gaining root sessions and executing OS commands."),
   C("CVSS 3.1 vector: network, no privileges", "fact", "GitHub Advisory Database", GH, "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"),
   C("Needs PAM conversation logins and PAM-only users", "fact", "Webmin", CM, "This could happen only when PAM conversation logins and PAM-only users were both enabled."),
   C("Full PAM conversations are not on by default", "fact", "Webmin", WS, "If the option to use full PAM conversions is active (which it is not by default), an attacker can send a login request that grants remote root access!"),
   C("2.680 was the latest release and affected on 2026-12-21", "claim", "Planck", PL, "The latest release on 2026-12-21 was still 2.680, which is affected"),
   C("PoC withheld until a patched release", "claim", "Planck", PL, "THE FULL PROOF OF CONCEPT WILL BE RELEASED IN THIS REPOSITORY AS SOON AS A PATCHED WEBMIN RELEASE IS PUBLISHED."),
   C("Mitigation: turn off full PAM conversations", "claim", "Planck", PL, "Turn off \"Support full PAM conversations?\" in Webmin Configuration, under Authentication."),
   C("CCCS also lists Usermin up to 2.580", "claim", "Canadian Centre for Cyber Security", CW, "Prior to or equal to 2.580"),
   C("Hunt pam_login.cgi requests", "claim", "Planck", PL, "Review requests to `/pam_login.cgi` in the miniserv log"),
 ],
 "evidence": [E("Webmin through 2.680 contains an authentication bypass vulnerability in miniserv's full PAM conversation login that allows unauthenticated attackers to forge successful logins via whitespace field injection.", "VulnCheck", VC),
              E("If the option to use full PAM conversions is active (which it is not by default), an attacker can send a login request that grants remote root access!", "Webmin", WS)],
 "region_nexus": "global", "primary_sector_nexus": "indirect", "sector": "public-sector",
 "cves": ["CVE-2026-156569"], "techniques": ["T1190", "T1059.004"],
 "affected_products": ["Webmin"], "entity_keys": [],
 "new_entities": [{"key": "product:webmin", "type": "product", "name": "Webmin", "aliases": [], "summary": "Web-based administration interface for Unix-like servers (BSI WID-SEC-2026-5487, 2026-12-21)."}],
 "relation_suggestions": [],
 "verification": "MULTI-SOURCE", "confidence": "HIGH", "novelty": "new",
 "extended_notes": "CISA-ADP SSVC on the CVE record: exploitation none, automatable yes, impact total. BSI lists the Planck repository as a PoC, but the repository withholds the exploit. Check script reads local miniserv.conf (pam_conv=1 and pamany set). Planck says a fourth upstream commit, 7136c01b, corrects the Host-header check and is not listed in the CVE record, so hand backports need it too. Priority driver is the missing fixed release plus a public analysis and fix commits; the non-default configuration lowers it.",
 "cve_table": [{"cve": "CVE-2026-156569", "product": "Webmin", "cvss": "9.3 (CVSS 4.0); 9.8 (CVSS 3.1)", "epss": None, "kev": False, "exploited": "no report", "affected": "through 2.680 (CVE record); requires full PAM conversations and PAM-only users", "fixed": "no fixed release at 2026-12-21 (latest 2.680); upstream commits 722aaa74, c65f8296, 6c450ef9", "type": "auth-bypass to RCE", "vector": "network", "auth": "pre-auth", "source": VC}],
})

# 4 Proxmox
PF = "https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-878811"
JJ = "https://johnjean.io/advisories/proxmox-ve-hypervisor-takeover-from-console/"
E1 = "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164548"
E2 = "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165072"
items.append({
 "title": "Proxmox VE: console access to one container or VM can lead to root on the hypervisor; update spiceterm 3.4.3 and vncterm 1.9.3 (PSA-2026-00144-1)",
 "sources": [S(PF, "Proxmox (PSA-2026-00144-1 and PSA-2026-00136-1)", "2026-12-22", "primary"),
             S(JJ, "John JEAN (discoverer's advisory)", "2026-12-22", "primary"),
             S(E1, "ENISA EUVD (CVE-2026-157312)", "2026-12-22", "corroborating"),
             S(E2, "ENISA EUVD (CVE-2026-158251)", "2026-12-22", "corroborating")],
 "discovery_trace": "first seen at: enisa-euvd window (slice.S1), CVE-2026-157312 / CVE-2026-158251 -> primary: Proxmox advisories thread, URL " + PF + " -> discoverer's advisory, URL " + JJ,
 "summary": "Proxmox advisory PSA-2026-00144-1 (2026-12-22) fixes flaws in spiceterm and vncterm, the root processes that serve SPICE and noVNC consoles, which let an authenticated user with console access run code as root on the host. John JEAN, who reported them, says an account holding only VM.Console on one container (the built-in PVEVMUser role) is enough in a default configuration, through two independent paths: an out-of-bounds write and memory disclosure in spiceterm from unchecked console size and clipboard length (CVE-2026-157312 and CVE-2026-157313; also needs the SPICE proxy) or an out-of-bounds write in the Tight encoder of the LibVNCServer embedded in vncterm (CVE-2026-157866; needs only the API on port 8006). Changing the viewer in the web interface does not help because the account calls the API itself, and a VM console is reachable where its display is a serial terminal, which a PVEVMAdmin can set on its own VM; Proxmox says xterm.js consoles are not affected. Fixes: spiceterm 3.4.3 and vncterm 1.9.3; LibVNCServer fixed its main branch but has no fixed release. The discoverer does not publish the exploit code, no exploitation is reported and none of these ids is in KEV. In the same wave, PSA-2026-00136-1 fixes a command injection through SDN subnet identifiers (CVE-2026-158251) that gives a PVESDNAdmin holder command execution, in libpve-network-api-perl 1.6.16.",
 "claims": [
   C("Authenticated console users could run code as root on the host", "claim", "Proxmox", PF, "The issues allowed an authenticated attacker with access to such consoles to run arbitrary code as root user on the host."),
   C("xterm.js consoles not affected", "fact", "Proxmox", PF, "xterm.js-based consoles were not affected."),
   C("Fixed spiceterm 3.4.3", "fact", "Proxmox", PF, "spiceterm >= 3.4.3"),
   C("Fixed vncterm 1.9.3", "fact", "Proxmox", PF, "vncterm >= 1.9.3"),
   C("SDN command injection needs PVESDNAdmin", "fact", "Proxmox", PF, "A privilege level of PVESDNAdmin or equivalent is needed to execute such an attack."),
   C("SDN fix version", "fact", "Proxmox", PF, "libpve-network-api-perl >= 1.6.16"),
   C("Console right on one container is enough, two ways", "claim", "John JEAN", JJ, "an account that only holds the console right on one container runs commands as root on the hypervisor, in two independent ways"),
   C("PVEVMUser holds VM.Console", "claim", "John JEAN", JJ, "The built-in role `PVEVMUser` holds this right"),
   C("Path II needs only the API port and nothing inside the container", "claim", "John JEAN", JJ, "the API port alone, and nothing inside the container."),
   C("Viewer selection does not matter", "claim", "John JEAN", JJ, "the viewer selected in the web interface does not matter, since the account calls the API itself."),
   C("LibVNCServer has no fixed release", "claim", "John JEAN", JJ, "without a fixed release so far"),
   C("PoC not published", "claim", "John JEAN", JJ, "We do not publish it. The Proxmox security team can have it on request."),
   C("CVSS 4.0 9.4 for CVE-2026-157312", "fact", "ENISA EUVD", E1, "CVSS 4.0 base score 9.4"),
   C("CVSS 4.0 9.4 for CVE-2026-158251", "fact", "ENISA EUVD", E2, "CVSS 4.0 base score 9.4"),
 ],
 "evidence": [E("The issues allowed an authenticated attacker with access to such consoles to run arbitrary code as root user on the host.", "Proxmox", PF),
              E("an account that only holds the console right on one container runs commands as root on the hypervisor, in two independent ways", "John JEAN", JJ)],
 "region_nexus": "global", "primary_sector_nexus": "indirect", "sector": "public-sector",
 "cves": ["CVE-2026-157312", "CVE-2026-157313", "CVE-2026-157866", "CVE-2026-158251"], "techniques": ["T1611", "T1068"],
 "affected_products": ["Proxmox VE", "LibVNCServer"], "entity_keys": ["product:proxmox-ve"],
 "new_entities": [], "relation_suggestions": [],
 "verification": "MULTI-SOURCE", "confidence": "HIGH", "novelty": "new",
 "extended_notes": "Exposure: any node where non-administrators hold console rights (tenants, hosting customers, delegated VM owners, students). On an admin-only host the discoverer says nobody is in that position. Post-patch check: the advisory's D sections show what a failed attempt leaves (task ends with signal 11 for vncterm/spiceterm). CISA-ADP SSVC on CVE-2026-157312: exploitation poc. CVE-2026-157310/157311 (vncterm/spiceterm terminal emulator OOB writes) are part of the same fix.",
 "cve_table": [
   {"cve": "CVE-2026-157312", "product": "Proxmox VE spiceterm", "cvss": "9.4", "epss": None, "kev": False, "exploited": "no report", "affected": "spiceterm before 3.4.3", "fixed": "spiceterm 3.4.3", "type": "heap overflow (hypervisor escape from console)", "vector": "network", "auth": "low-privilege (VM.Console)", "source": PF},
   {"cve": "CVE-2026-157313", "product": "Proxmox VE spiceterm", "cvss": None, "epss": None, "kev": False, "exploited": "no report", "affected": "spiceterm before 3.4.3", "fixed": "spiceterm 3.4.3", "type": "memory disclosure / out-of-bounds write", "vector": "network", "auth": "low-privilege (VM.Console)", "source": JJ},
   {"cve": "CVE-2026-157866", "product": "LibVNCServer (embedded in vncterm)", "cvss": "9.3", "epss": None, "kev": False, "exploited": "no report", "affected": "LibVNCServer 0.9.9 through 0.9.15; vncterm before 1.9.3", "fixed": "vncterm 1.9.3; LibVNCServer main branch only", "type": "heap out-of-bounds write", "vector": "network", "auth": "low-privilege (VM.Console)", "source": JJ},
   {"cve": "CVE-2026-158251", "product": "Proxmox VE libpve-network-api-perl", "cvss": "9.4", "epss": None, "kev": False, "exploited": "no report", "affected": "before 1.6.16", "fixed": "1.6.16", "type": "OS command injection", "vector": "network", "auth": "high-privilege (PVESDNAdmin)", "source": PF},
 ],
})

# 5 Grafana
GA = "https://grafana.com/security/security-advisories/cve-2026-142621"
R1 = "https://github.com/grafana/grafana/releases/tag/v13.4.1"
R2 = "https://github.com/grafana/grafana/releases/tag/v13.1.13"
R3 = "https://github.com/grafana/grafana/releases/tag/v13.2.9"
R4 = "https://github.com/grafana/grafana/releases/tag/v13.3.4"
E3 = "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-164945"
items.append({
 "title": "Grafana SQL expressions memory corruption lets a Viewer, or an anonymous visitor, crash the server and possibly run code (CVE-2026-142621)",
 "sources": [S(GA, "Grafana Labs (security advisory)", "2026-12-22", "primary"),
             S(R1, "Grafana (13.4.1 release notes)", "2026-12-22", "corroborating"),
             S(R2, "Grafana (13.1.13 release notes)", "2026-12-22", "corroborating"),
             S(R3, "Grafana (13.2.9 release notes)", "2026-12-22", "corroborating"),
             S(R4, "Grafana (13.3.4 release notes)", "2026-12-22", "corroborating"),
             S(E3, "ENISA EUVD", "2026-12-22", "corroborating")],
 "discovery_trace": "first seen at: enisa-euvd window (slice.S1), CVE-2026-142621 -> primary: Grafana security advisory, URL " + GA + " -> fix builds: Grafana releases, URL " + R1,
 "summary": "Grafana published CVE-2026-142621 (CVSS 4.0 9.2) on 2026-12-22: a race condition in the SQL expressions feature can corrupt server memory when a crafted SQL expression using a recursive common table expression in a grouped query is submitted, which can crash Grafana and, per Grafana, could be used to execute code as the Grafana process. The Viewer role is enough, including anonymous visitors where anonymous Viewer access is enabled. SQL expressions are enabled by default from Grafana 13.1.0; earlier affected versions are exposed only with the sqlExpressions feature toggle on, and disabling that toggle prevents the issue. The release notes of 13.1.13, 13.2.9, 13.3.4 and 13.4.1 list the fix; the CVE's EUVD record also lists 12.1.10, 12.2.8, 12.3.6, 12.4.2 and 13.0.0, for which no fixed build appears in what was read. OpenAI is credited with the report; the flaw is not in KEV (checked 2026-12-23) and no exploitation is reported.",
 "claims": [
   C("Viewer or anonymous Viewer can crash and possibly execute code", "claim", "Grafana", GA, "A user with the Viewer role, or an anonymous visitor where anonymous access with the Viewer role is enabled, could submit a crafted SQL expression using a recursive common table expression in a grouped query, which could crash the Grafana server and could be used to execute arbitrary code as the Grafana process."),
   C("Enabled by default from 13.1.0", "fact", "Grafana", GA, "SQL expressions are enabled by default from Grafana 13.1.0."),
   C("Disabling the toggle prevents the issue", "fact", "Grafana", GA, "Disabling the sqlExpressions feature toggle prevents the issue."),
   C("13.4.1 fixes it", "fact", "Grafana", R1, "Security: Fix [CVE-2026-142621]"),
   C("13.1.13 fixes it", "fact", "Grafana", R2, "Security: Fix CVE-2026-142621"),
   C("13.2.9 fixes it", "fact", "Grafana", R3, "Security: Fix [CVE-2026-142621]"),
   C("13.3.4 fixes it", "fact", "Grafana", R4, "Security: Fix [CVE-2026-142621]"),
   C("EUVD lists 12.x and 13.0.0 versions", "fact", "ENISA EUVD", E3, "Grafana OSS 13.0.0"),
   C("OpenAI reported it", "fact", "Grafana", GA, "Thanks to `OpenAI` for reporting this vulnerability to us."),
 ],
 "evidence": [E("A user with the Viewer role, or an anonymous visitor where anonymous access with the Viewer role is enabled, could submit a crafted SQL expression using a recursive common table expression in a grouped query, which could crash the Grafana server and could be used to execute arbitrary code as the Grafana process.", "Grafana Labs", GA)],
 "region_nexus": "global", "primary_sector_nexus": "indirect", "sector": "public-sector",
 "cves": ["CVE-2026-142621"], "techniques": ["T1190"],
 "affected_products": ["Grafana OSS", "Grafana Enterprise"], "entity_keys": [],
 "new_entities": [{"key": "product:grafana", "type": "product", "name": "Grafana", "aliases": ["Grafana OSS", "Grafana Enterprise"], "summary": "Open-source and enterprise dashboard and observability platform (Grafana Labs advisory CVE-2026-142621, 2026-12-22)."}],
 "relation_suggestions": [],
 "verification": "MULTI-SOURCE", "confidence": "HIGH", "novelty": "new",
 "extended_notes": "Same release fixes CVE-2026-130388 (editor to dashboard admin, 7.1), CVE-2026-130389 (XSS 7.6) and several medium flaws. Exposure check: grafana version below the fixed build, SQL expressions default on from 13.1.0, anonymous access setting.",
 "cve_table": [{"cve": "CVE-2026-142621", "product": "Grafana OSS / Enterprise", "cvss": "9.2", "epss": None, "kev": False, "exploited": "no report", "affected": "13.1.0+ by default; 12.1.10/12.2.8/12.3.6/12.4.2/13.0.0 per EUVD when sqlExpressions toggle on", "fixed": "13.1.13, 13.2.9, 13.3.4, 13.4.1 (release notes); 12.x / 13.0 build not stated", "type": "memory corruption (possible RCE)", "vector": "network", "auth": "Viewer role or anonymous Viewer", "source": GA}],
})

# 6 Evidian
EV = "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033"
EC = "https://customercare.evidian.com/page/q009697"
items.append({
 "title": "Evidian Web Access Manager: unauthenticated WebAuthn API lets an attacker enrol their own FIDO2 key on any account (CVE-2026-146670)",
 "sources": [S(EV, "ENISA EUVD (assigner OCD)", "2026-12-22", "primary")],
 "discovery_trace": "first seen at: enisa-euvd window (slice.S1), CVE-2026-146670 -> primary: EUVD record, URL " + EV + " -> vendor page " + EC + " (login required)",
 "summary": "ENISA's EUVD record (2026-12-22, assigner OCD) describes missing authentication in the WebAuthn/FIDO2 REST API of Evidian Web Access Manager, on-premise and SaaS: a remote attacker can register an authenticator they control on any existing account and then sign in as that user (account takeover, CVSS 4.0 9.3). Affected: on-premise 9.0.7.5 through 9.0.9.10 and SaaS up to 2026-12-14. Evidian's advisory q009697 sits behind a customer login, so no fixed on-premise version or workaround is public. Assessment (from the mechanism, not stated by a source): after updating, review WebAuthn registrations since exposure for authenticators no user enrolled, especially on privileged accounts, and remove them, since a registered key would survive a patch. Not in KEV (checked 2026-12-23); no exploitation reported.",
 "claims": [
   C("Missing authentication in the WebAuthn/FIDO2 REST API allows account takeover", "claim", "ENISA EUVD / OCD", EV, "Missing authentication in the WebAuthn/FIDO2 REST API of Evidian Web Access Manager (WAM) in both on-premise and SaaS deployments. A remote attacker could register an attacker-controlled FIDO2 authenticator on an arbitrary existing account and then successfully authenticate as that user, leading to account takeover."),
   C("CVSS 4.0 9.3", "fact", "ENISA EUVD", EV, "CVSS 4.0 base score 9.3"),
   C("Affected versions", "fact", "ENISA EUVD", EV, "Affected products: Evidian Web Access Manager 9.0.7.5 ≤9.0.9.10; Evidian Web Access Manager (SaaS) ≤2026-12-14."),
   C("The vendor page requires login", "fact", "Evidian Customer Care", EC, "This page is only available to logged-in users."),
 ],
 "evidence": [E("A remote attacker could register an attacker-controlled FIDO2 authenticator on an arbitrary existing account and then successfully authenticate as that user, leading to account takeover.", "ENISA EUVD (assigner OCD)", EV)],
 "region_nexus": "Europe", "primary_sector_nexus": "indirect", "sector": "public-sector",
 "cves": ["CVE-2026-146670"], "techniques": ["T1190", "T1098.005"],
 "affected_products": ["Evidian Web Access Manager"], "entity_keys": [],
 "new_entities": [{"key": "product:evidian-web-access-manager", "type": "product", "name": "Evidian Web Access Manager", "aliases": ["Evidian WAM"], "summary": "Eviden's Evidian web access management and single sign-on product, on-premise and SaaS (EUVD-2026-165033, 2026-12-22)."}],
 "relation_suggestions": [],
 "verification": "SINGLE-SOURCE-OTHER", "confidence": "MEDIUM", "novelty": "new",
 "extended_notes": "Single source: the EUVD record relays the CNA (OCD) text; the vendor page is login-gated, so it is cited only for that fact.",
 "cve_table": [{"cve": "CVE-2026-146670", "product": "Evidian Web Access Manager", "cvss": "9.3", "epss": None, "kev": False, "exploited": "no report", "affected": "9.0.7.5 to 9.0.9.10; SaaS to 2026-12-14", "fixed": "no public fixed on-premise version (vendor advisory login-only)", "type": "missing authentication (account takeover)", "vector": "network", "auth": "pre-auth", "source": EV}],
})

# 7 Movable Type
JP = "https://www.jpcert.or.jp/english/at/2026/at260042.html"
MT = "https://movabletype.org/news/2026/12/mt-933-released.html"
items.append({
 "title": "Movable Type: Six Apart reports attacks on CVE-2026-144980 and fixes a code-execution flaw in the same release (9.3.3, 9.0.13, 8.8.9)",
 "sources": [S(JP, "JPCERT/CC (alert AT260042)", "2026-12-22", "primary"), S(MT, "Six Apart (release notice)", "2026-12-22", "primary")],
 "discovery_trace": "first seen at: jpcert probe, URL " + JP + " -> primary: Six Apart release notice linked from it, URL " + MT,
 "summary": "Six Apart released Movable Type 9.3.3, 9.0.13 and 8.8.9 on 2026-12-22 for flaws in the Listing Framework used by the admin panel (mt.cgi) and Data API (mt-data-api.cgi): code execution (CVE-2026-139968), SQL injection (CVE-2026-154040), information disclosure through Data API list endpoints (CVE-2026-144980) and string injection into password-reset mail (CVE-2026-150519). JPCERT/CC reports that, according to Six Apart, attacks exploiting CVE-2026-144980 have been observed. All versions from 5.1, including end-of-life Premium 1.x and 2.x, are affected where the admin panel or Data API is reachable from the internet. The stopgap is to disable mt-data-api.cgi and restrict mt.cgi and the Data API to trusted addresses; Six Apart published compromise-investigation guidance.",
 "claims": [
   C("Attacks exploiting CVE-2026-144980 observed", "claim", "Six Apart via JPCERT/CC", JP, "According to Six Apart Ltd., attacks exploiting CVE-2026-144980 have been observed."),
   C("Affects 5.1 and later", "fact", "JPCERT/CC", JP, "these vulnerabilities affect versions of Movable Type 5.1 and later"),
   C("RCE in Listing Framework", "fact", "Six Apart", MT, "A vulnerability was found in the Listing Framework that could allow the execution of arbitrary code (MTC-32015 / CVE-2026-139968)."),
   C("Fixed versions", "fact", "Six Apart", MT, "Movable Type 9.3.3"),
   C("Fixed 8.8.9", "fact", "Six Apart", MT, "Movable Type 8.8.9"),
   C("Disable the Data API as workaround", "fact", "Six Apart", MT, "If you are not using the Data API, disable mt-data-api.cgi"),
 ],
 "evidence": [E("According to Six Apart Ltd., attacks exploiting CVE-2026-144980 have been observed.", "JPCERT/CC", JP)],
 "region_nexus": "global, mainly Japan", "primary_sector_nexus": "indirect", "sector": "public-sector",
 "cves": ["CVE-2026-144980", "CVE-2026-139968", "CVE-2026-154040", "CVE-2026-150519"], "techniques": ["T1190"],
 "affected_products": ["Movable Type"], "entity_keys": [],
 "new_entities": [{"key": "product:movable-type", "type": "product", "name": "Movable Type", "aliases": [], "summary": "Six Apart's content management system (JPCERT/CC alert AT260042, 2026-12-22)."}],
 "relation_suggestions": [],
 "verification": "MULTI-SOURCE", "confidence": "HIGH", "novelty": "new",
 "borderline": True,
 "borderline_reason": "Exploitation is reported (information disclosure flaw), but Movable Type is rare in Swiss public-sector estates and no Swiss nexus is known. Reopen on a Swiss public-sector deployment or exploitation of the code-execution flaw.",
 "cve_table": [
   {"cve": "CVE-2026-144980", "product": "Movable Type", "cvss": None, "epss": None, "kev": False, "exploited": "yes (Six Apart, per JPCERT/CC)", "affected": "5.1 and later", "fixed": "9.3.3, 9.0.13, 8.8.9", "type": "information disclosure", "vector": "network", "auth": "unknown", "source": JP},
   {"cve": "CVE-2026-139968", "product": "Movable Type", "cvss": None, "epss": None, "kev": False, "exploited": "no report", "affected": "5.1 and later", "fixed": "9.3.3, 9.0.13, 8.8.9", "type": "code execution", "vector": "network", "auth": "unknown", "source": MT},
 ],
})

# 8 Xerox
XR = "https://security.business.xerox.com/wp-content/uploads/2026/11/Xerox_Security_Bulletin_XRX26-016_PHP2Shell_CVE-2026-109618_CVE-2026-109619_v8.pdf"
items.append({
 "title": "Xerox XRX26-016 v8: Fiery PHP2Shell patches released; AltaLink and VersaLink fixed firmware now listed as 123.PPP.006.34400",
 "sources": [S(XR, "Xerox (XRX26-016 version 8.0)", "2026-12-21", "primary")],
 "discovery_trace": "first seen at: xerox-security-bulletins probe, URL " + XR + " -> primary (no pivot needed)",
 "summary": "Xerox's XRX26-016, updated 2026-12-21 to version 8.0, marks Fiery Digital Front End patches as released (FS200 through FS800, including Pro releases, through Fiery System Update and Web Update); the covered entry still carries due dates of 2026-11-09 to 2026-11-23. The remediating release the table now names for AltaLink 82xx, 81xx and EC81xx and VersaLink C/B415, C/B625 and C/B620 is 123.PPP.006.34400, where the entry lists 123.xxx.006.29800 and 123.xxx.006.30100. WorkCentre 3655, EC7836 and EC7856 and AltaLink C80xx, B80xx, EC8036 and EC8056 remain Mitigated by the exposure-reducing system software patch. Xerox reports no known exploits of these flaws against its products, while both CVEs are exploited in the wild and in KEV.",
 "claims": [
   C("Bulletin updated 2026-12-21 with Fiery patches released", "fact", "Xerox", XR, "Status: Updates and patches available for affected Xerox products; Fiery patches have been released"),
   C("Remediating release 123.PPP.006.34400", "fact", "Xerox", XR, "Install Version 123.PPP.006.34400."),
   C("Fiery FS releases marked Released", "fact", "Xerox", XR, "FS800 Pro, FS700 Pro, FS600 Pro, FS500 Pro Released"),
   C("Version 8.0 changes", "fact", "Xerox", XR, "Updated link to new AltaLink and VersaLink firmware. Updated Fiery patch status to released."),
   C("No known exploits against Xerox products", "claim", "Xerox", XR, "There are no known exploits of these vulnerabilities against Xerox products and services."),
 ],
 "region_nexus": "global", "primary_sector_nexus": "indirect", "sector": "public-sector",
 "cves": ["CVE-2026-109618", "CVE-2026-109619"], "techniques": ["T1190"],
 "affected_products": ["Xerox AltaLink", "Xerox EC81xx", "Xerox VersaLink", "Fiery Digital Front End"],
 "entity_keys": ["tool:php2shell", "product:xerox-altalink", "product:xerox-versalink", "product:xerox-ec81xx", "product:fiery-digital-front-end"],
 "new_entities": [], "relation_suggestions": [],
 "verification": "SINGLE-SOURCE-OTHER", "confidence": "HIGH",
 "novelty": "update-of:2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november",
 "cve_table": [
   {"cve": "CVE-2026-109618", "product": "Xerox AltaLink / EC81xx / VersaLink / WorkCentre / Fiery DFE", "cvss": "9.8", "epss": None, "kev": True, "exploited": "yes in the wild (PHP); no known exploits against Xerox products", "affected": "per XRX26-016 product table", "fixed": "123.PPP.006.34400 (AltaLink 82xx/81xx, EC81xx, VersaLink); Fiery patches released; WorkCentre 3655/EC78xx and AltaLink C80xx/B80xx/EC80xx mitigated only", "type": "memory corruption (RCE)", "vector": "network", "auth": "pre-auth", "source": XR},
   {"cve": "CVE-2026-109619", "product": "Xerox AltaLink / EC81xx / VersaLink / WorkCentre / Fiery DFE", "cvss": "8.1", "epss": None, "kev": True, "exploited": "yes in the wild (PHP); no known exploits against Xerox products", "affected": "per XRX26-016 product table", "fixed": "as CVE-2026-109618", "type": "stale state reuse (RCE)", "vector": "network", "auth": "pre-auth", "source": XR},
 ],
})

# 9 Redis
RD = "https://redis.io/blog/security-incident-redis-development-systems-122026/"
items.append({
 "title": "Redis: attempts to use exposed credentials continue and access obtained with some was restricted; automated password guessing against Redis Cloud blocked",
 "sources": [S(RD, "Redis (incident post, update of 2026-12-22)", "2026-12-22", "primary")],
 "discovery_trace": "first seen at: revision-watch (slice.S1), URL " + RD + " -> primary (no pivot needed)",
 "summary": "Redis's update of 2026-12-22 20:33 UTC says it continues to see attempts to use credentials exposed in the incident, and that since its last update it identified and restricted access obtained using some of them, which it is still verifying as no longer usable. It also says that on 2026-12-21 it blocked automated password-guessing against Redis Cloud sign-in and found no evidence that any customer account was accessed, and recommends enabling MFA or SSO and not reusing the Redis Cloud password. No additional affected customers have been identified and the software-integrity finding is unchanged.",
 "claims": [
   C("Exposed credentials are being used", "claim", "Redis", RD, "We continue to see attempts to use credentials exposed in the incident"),
   C("Access obtained with some credentials was restricted", "claim", "Redis", RD, "we identified and restricted access obtained using some of those credentials"),
   C("Password guessing blocked on Redis Cloud sign-in on 21 December", "claim", "Redis", RD, "On December 21, we detected and blocked automated password-guessing attempts against Redis Cloud sign-in"),
   C("Recommendation: MFA or SSO and unique password", "fact", "Redis", RD, "we recommend enabling multi-factor authentication or SSO and making sure your Redis Cloud password isn't used anywhere else."),
 ],
 "region_nexus": "global", "primary_sector_nexus": "indirect", "sector": "public-sector",
 "cves": [], "techniques": ["T1078.004", "T1110.001"],
 "affected_products": ["Redis Cloud"], "entity_keys": ["incident:redis-development-systems-compromise-2026-12"],
 "new_entities": [], "relation_suggestions": [],
 "verification": "SINGLE-SOURCE-VICTIM", "confidence": "HIGH",
 "novelty": "update-of:2026-12-17/redis-development-systems-compromised-secret-dumping-github",
 "borderline": True,
 "borderline_reason": "Modest delta: the only new defender action is MFA/SSO and unique passwords for Redis Cloud accounts. Reopen weight if Redis confirms customer-account access.",
})

# 10 ModSecurity
M3 = "https://github.com/owasp-modsecurity/ModSecurity/releases/tag/v3.0.19"
M2 = "https://github.com/owasp-modsecurity/ModSecurity/releases/tag/v2.9.17"
BM = "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5477"
items.append({
 "title": "OWASP ModSecurity 2.9.17 and 3.0.19 fix about 50 flaws each, including request-parsing bypasses of WAF rules",
 "sources": [S(M3, "OWASP ModSecurity (v3.0.19 release)", "2026-12-21", "primary"),
             S(M2, "OWASP ModSecurity (v2.9.17 release)", "2026-12-21", "primary"),
             S(BM, "BSI CERT-Bund (WID-SEC-2026-5477)", "2026-12-21", "corroborating")],
 "discovery_trace": "first seen at: bsi-de probe, URL " + BM + " -> primary: ModSecurity releases, URL " + M3 + " and " + M2,
 "summary": "OWASP ModSecurity released v3.0.19 and v2.9.17 on 2026-12-21, fixing 53 and 57 security advisories respectively; the project says every user should upgrade. The fixes include rule bypasses, for example a multipart part with filename* but no filename being filed as an upload so its value skips every ARGS rule, and several High-rated memory-exhaustion flaws from small requests; the advisory list pages read show High, Moderate and Low ratings, none Critical. Many fixes make the request-body parsers stricter or refuse configurations that loaded before, so upgrades need testing against legitimate traffic. No exploitation is reported; the public release notes describe the bypass techniques, so anyone relying on ModSecurity virtual patches in front of exposed applications should upgrade.",
 "claims": [
   C("v3.0.19 fixes 53 advisories", "fact", "OWASP ModSecurity", M3, "libModSecurity v3.0.19 fixes 53 security advisories"),
   C("v2.9.17 fixes 57 advisories", "fact", "OWASP ModSecurity", M2, "ModSecurity v2.9.17 fixes 57 security advisories"),
   C("Every user should upgrade", "fact", "OWASP ModSecurity", M3, "Every user of libModSecurity v3 should upgrade."),
   C("Multipart bypass example", "fact", "OWASP ModSecurity", M3, "a multipart part with filename\\* but no filename is filed as an upload, so its value bypasses every ARGS rule"),
   C("Behaviour changes need care", "fact", "OWASP ModSecurity", M2, "Many of these fixes make the request body parsers stricter or change what rules see, so traffic that passed before can now be blocked."),
 ],
 "region_nexus": "global", "primary_sector_nexus": "direct", "sector": "public-sector",
 "cves": [], "techniques": ["T1190"],
 "affected_products": ["OWASP ModSecurity"], "entity_keys": [],
 "new_entities": [{"key": "product:owasp-modsecurity", "type": "product", "name": "OWASP ModSecurity", "aliases": ["libModSecurity", "mod_security2"], "summary": "Open-source web application firewall engine for web servers (BSI WID-SEC-2026-5477, 2026-12-21)."}],
 "relation_suggestions": [],
 "verification": "MULTI-SOURCE", "confidence": "HIGH", "novelty": "new",
 "borderline": True,
 "borderline_reason": "No exploitation and no CVE ids in the advisory list read; a WAF bypass batch is a control-layer exposure rather than a direct compromise. Relevant if the constituency relies on ModSecurity virtual patching for internet-facing portals. Reopen on exploitation or a public bypass tool.",
 "extended_notes": "My tally of GitHub advisories dated 2026-12-21 or later across all list pages: 16 High, 50 Moderate, 3 Low (the two release counts overlap). libModSecurity v3 behind nginx needs connector 1.0.6 or later for one of the changes.",
})

# 11 QuickFetch
SS = "https://sansec.io/research/quickfetch-supply-chain-attacks"
items.append({
 "title": "Sansec: QuickFetch skimmer reaches checkouts through third-party scripts (UserWay widget, OneLink) and uses WebRTC that CSP connect-src does not block",
 "sources": [S(SS, "Sansec Forensics Team", "2026-12-22", "primary")],
 "discovery_trace": "first seen at: sansec-research probe, URL " + SS + " -> primary (no pivot needed)",
 "summary": "Sansec reports that a card-skimming group it calls QuickFetch added code to vendor-hosted scripts, among them the UserWay accessibility widget (altered 2026-12-17, loaded by DigiCert's site among others) and the OneLink translation service's per-customer settings file, to reach checkouts of large sites; on 2026-12-22 Sansec found a skimmer on DigiCert's shopping cart, which gathers card and contact data. A loader checks for a targeted checkout page, then fetches the skimmer over a WebRTC connection and returns data the same way, which tools that watch only HTTP requests miss, and a Content Security Policy's connect-src rule does not block WebRTC. For public payment pages that load third-party widgets, the transferable controls are an inventory and integrity monitoring of every third-party script and blocking or monitoring WebRTC from checkout pages (assessment).",
 "claims": [
   C("QuickFetch attacked DigiCert and Barnes & Noble through vendor scripts", "claim", "Sansec", SS, "The group known as QuickFetch attacked DigiCert and Barnes & Noble in December through vendors whose scripts run on their sites."),
   C("UserWay altered version loaded on 17 December", "claim", "Sansec", SS, "DigiCert's site also runs the UserWay widget, and loaded the altered version on December 17."),
   C("WebRTC bypasses request-watching tools and CSP connect-src", "claim", "Sansec", SS, "WebRTC traffic isn't an HTTP request, so tools that only watch requests don't see the theft."),
   C("connect-src does not block WebRTC", "claim", "Sansec", SS, "A Content Security Policy tells the browser which servers a page may contact, but its `connect-src` rule doesn't block WebRTC."),
   C("OneLink settings file altered", "claim", "Sansec", SS, "The attacker added its code to the JavaScript in DigiCert's file, in every language version."),
 ],
 "region_nexus": "global (US retailers and vendors; earlier small stores in Italy and France)", "primary_sector_nexus": "indirect", "sector": "public-sector",
 "cves": [], "techniques": ["T1195.002", "T1056.003", "T1059.007"],
 "affected_products": ["UserWay widget", "OneLink"], "entity_keys": [],
 "new_entities": [{"key": "actor:quickfetch", "type": "actor", "name": "QuickFetch", "aliases": [], "summary": "Sansec's name for a card-skimming group active since at least June 2026 that uses supply-chain script injection and WebRTC exfiltration (Sansec, 2026-12-22)."}],
 "relation_suggestions": [],
 "verification": "SINGLE-SOURCE-OTHER", "confidence": "MEDIUM", "novelty": "new",
 "borderline": True,
 "borderline_reason": "Retail-focused skimmer with no Swiss or public-sector victim; included for the accessibility-widget and WebRTC lessons for public payment pages. Reopen on a public-sector or Swiss site loading an altered script.",
})

watchlist = {"duty": "products", "products_checked": 0, "suppliers_checked": 0, "hits": 0, "note": "no product watchlist configured (no-op)"}

coverage_gaps = [
 {"source_id": "field-effect", "reason": "claimed_by: S3 (CVE-2026-128050, Mirth Connect / BridgeLink / Open Integration Engine default admin credentials, exploited). URLs S3 may lack: https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-22-CVE-2026-128050-in-the-wild-exploitation.txt (Unit 42, first exploitation 2026-12-02; raw copy cached) and https://fieldeffect.com/blog/critical-mirth-connect-vulnerability-exploited. Not in KEV at 2026-12-23."},
 {"source_id": "socket-dev-blog", "reason": "claimed_by: S3 (pymilvus 3.0.6). URLs: https://socket.dev/blog/pymilvus-compromise , https://safedep.io/blog/pymilvus-pypi-compromise , https://research.jfrog.com/post/pymilvus-pypi-compromise/ , https://snyk.io/blog/pymilvus-pypi-compromise-credential-stealer/ , https://www.aikido.dev/blog/pymilvus-compromised"},
 {"source_id": "litellm-recheck", "reason": "Re-check of dropped LiteLLM December GHSAs: Sonatype (2026-12-21, https://www.sonatype.com/blog/litellm-proxy-vulnerabilities-put-ai-credentials-at-risk) says a proof of concept for the critical request-parsing flaw (GHSA-6g5v-v6mm-qqfv, needs any valid virtual key) was published, which meets the drop's 'public PoC' reopen condition on a vendor's claim; no KEV listing or exploitation report. Freshest source predates the 26 h window and nothing in-window moves it, so not returned."},
 {"source_id": "xen-orchestra-r1soft-recheck", "reason": "news-search for CVE-2026-91974 and CVE-2026-155756 (3 days) returned nothing: both drops stand."},
 {"source_id": "debian-security-tracker", "reason": "DSA-6730-1 (lemonldap-ng, SSO/federation, 17 CVEs incl. CVE-2026-129497..129499, 135672) has unpublished CVE records and no readable upstream notes or severity (lists.debian.org answers with a proof-of-work challenge). Not returned; reopen when the records or LemonLDAP::NG release notes publish."},
 {"source_id": "broadcom-vmware-security-advisories", "reason": "PHP 8.2.37/8.3.38/8.4.29/8.5.14 (2026-12-17) with five PHP-CNA 9.2-9.3 CVEs (CVE-2026-151070, -150630, -151113, -150691, -128988) is not in the store: dropped as regular patch cycle (no exploitation, four are high-complexity, the SQL-escaping one needs the gb18030 charset). For the composer's awareness, not a late item."},
 {"source_id": "proxmox-forum", "reason": "recipe: extract of the Proxmox security-advisories thread returns only the first post; `url --direct <thread post URL>` then --grep on the cached HTML reads every PSA."},
 {"source_id": "owasp-modsecurity", "reason": "recipe: github.com/<repo>/security/advisories?page=N&sort=published&state=published with url --direct lists titles and severities; extract page 1 alone shows only ten."},
]

retro = {
 "friction": "The claim for pymilvus and Mirth was taken by S3 after I had already read the pages; the Proxmox forum thread and ModSecurity advisory list needed raw-HTML parsing because extract returns only the first post or page.",
 "cost": "Most calls went to the revision watch and the EUVD window drill; both paid off (Danfoss fix and CAREL vendor bulletin, Proxmox, Grafana, Evidian, Webmin).",
 "suggestion": "Let the planner flag CERT-FR avis that cite a vendor bulletin for a covered CVE whose entry has no vendor source (CERTFR-2026-AVI-1750 was how the CAREL bulletin surfaced).",
}

ledger = []
def L(id_, tier, attempted=True, transport="probe", horizon=26, in_h=0, returned=0, note=None):
    d = {"id": id_, "tier": tier, "attempted": attempted, "transport": transport, "horizon_hours": horizon, "in_horizon_items": in_h, "returned": returned}
    if note: d["note"] = note
    ledger.append(d)

q = "probe: quiet, the planner's read is the sweep"
L("advisories-ncsc-nl", "essential", note=q)
L("anssi-fr", "essential", transport="probe+extract", in_h=4, returned=1, note="AVI-1750 led to the CAREL item; AVI-1747 (PingAM) and AVI-1749 (Vite) and AVI-1748 (Apple) restate covered ground; Ping SECADV202609 still unreadable (extract and jina empty)")
L("bsi-de", "essential", transport="probe+bsi-csaf+extract", in_h=24, returned=2, note="Webmin and ModSecurity returned; drops: nginx-ui authenticated, Nexus regular patch (9.1 token-revocation, needs a prior token), Atlassian/MS Developer Tools/Redis updates are distro additions, OpenShift, HCL, kernel, BlueSpice, WP addon, UniFi, Flowise, OpenWrt, hostapd, criu, MinIO, SSSD, NetworkManager, Devolutions, Apple (covered)")
L("cert-eu", "essential", note=q)
L("cert-pl", "essential", in_h=2, note="Sylius and yii2-grid: niche products, off-scope on titles")
L("cisa-advisories", "essential", transport="probe+extract", in_h=1, note="2026-12-22 KEV alert: both CVEs already covered")
L("cisa-kev", "essential", transport="bridge:cisa-kev", in_h=2, note="only CVE-2026-138442 and CVE-2026-145459 added 2026-12-22, both covered, no material new fact")
L("enisa-euvd", "essential", transport="slice window+extract+cve-record", in_h=96, returned=3, note="Proxmox, Grafana, Evidian returned; drops: AEM Forms CVE-2026-119015/119016 and AEM CVE-2026-121278 need low privilege, Hitachi Replication Manager internal management (unexploited), MongoDB Ops Manager CVE-2026-155101 (unauth Global Owner password set, internal console, no exploitation or PoC; reopen on either), Camunda cluster-port deserialization, Axigen AC:H, OpenShift AI/Agent Sandbox tenant-authenticated, consumer routers, embedded and niche open-source packages, VulDB records")
L("ncsc-ch-security-hub", "essential", note=q)
L("ncsc-uk", "essential", note=q)
L("watchtowr", "essential", note=q)
L("fortinet-psirt", "essential", note=q)
L("msrc-update-guide", "essential", note=q)
L("paloalto-psirt", "essential", note=q)
L("adobe-psirt", "standard", transport="probe+extract", in_h=4, note="APSB26-240 (43 CVEs, only SSRF 8.6 pre-auth, two 9.9 need low privilege) and APSB26-199 (CVE-2026-121278, PR:L) not exploited, priority 2: regular patch; APSB26-200/193 client, priority 3")
L("aikido-security", "standard", in_h=2, note="eve RCE niche AI framework; pymilvus claimed_by: S3")
L("depthfirst", "standard", in_h=3, note="model announcement and CISO guide: marketing")
L("github-advisory", "standard", transport="probe+extract", in_h=6, note="OpenAM CVE-2026-63468/62261 authenticated (regular patch); vm2 sandbox escapes and pnpm traversal library/dev-tool, unexploited; AbstractIntegratedModule niche")
L("jpcert", "standard", transport="probe+url", in_h=1, returned=1)
L("keycloak", "standard", in_h=1, note="feature blog")
L("mysites-guru", "standard", transport="probe+extract", in_h=4, note="GDPR, JRealtime SQLi, iCagenda and AcyMailing fixes: no exploitation reported, third-party Joomla extensions, regular patch")
L("onapsis", "standard", in_h=1, note="marketing brief")
L("pwn-ai", "standard", in_h=6, note="all re-dated old pages (lastmod moved)")
L("rapid7-research", "standard", in_h=1, note="ScanWorkX unauthenticated RCE: niche warehouse product, unexploited")
L("sansec-research", "standard", transport="probe+extract", in_h=1, returned=1)
L("snyk-research", "standard", in_h=3, note="NemesIIS and LeaderboardCoup covered; pymilvus claimed_by: S3")
L("socket-dev-blog", "standard", in_h=1, note="claimed_by: S3 (pymilvus)")
L("sonatype", "standard", transport="probe+extract", in_h=1, note="year-in-review dropped; 12-21 LiteLLM post read for the re-check (see coverage_gaps)")
L("trail-of-bits", "standard", in_h=1, note="Lean web editor sandbox: off-scope")
L("trustwave-spiderlabs", "standard", in_h=1, note="ValleyRAT campaign analysis: research, S3 scope")
L("vulncheck", "standard", in_h=1, note="canary product post")
L("wordfence", "standard", in_h=1, note="quarterly report: recap, S3 scope")
L("cccs-alerts", "standard", transport="probe+extract", in_h=5, note="Webmin corroborates BSI item; ServiceNow/Apple updates are the KEV additions; Samba covered; Trellix AV26-1293 restates the exploited HX flaw (its 'prior to 10.0.5 / 5.3.3' wording was not checked against the entry's build list)")
L("jfrog-security-research", "standard", in_h=1, note="claimed_by: S3 (pymilvus)")
L("veeam-kb-security", "standard", in_h=2, note="how-to and release information")
L("safedep", "standard", in_h=2, note="pymilvus claimed_by: S3; Open Interpreter CI attack: supply-chain research, S3 scope")
L("xerox-security-bulletins", "standard", transport="probe+pdf", in_h=2, returned=1, note="XRX26-026 FreeFlow Solaris patch cluster: regular patch")
L("aws-security-bulletins", "standard", in_h=1, note="DJL model-loading code execution: developer library, unexploited")
L("oss-security", "standard", transport="probe+extract", in_h=30, note="read the 2026-12-22 openwall day index for the feed gap: CouchDB authenticated flaws, Apache Syncope 24 CVEs (ASF important/moderate, Entra JWT bypass and reset-token oracle, unexploited, niche), Mynewt/NimBLE embedded, OpenSSL lows, Emacs, hashcat, Perl modules: all drops")
L("picus-security-blog", "standard", in_h=3, note="marketing/explainers")
L("balbooa-blog", "standard", transport="probe+extract", in_h=1, note="Gridbox 3.0.1 is a feature release, no security fix stated")
L("github-blog-git", "standard", in_h=1, note="analytics agent post")
L("cis-msisac-advisories", "standard", in_h=2, note="ServiceNow and Samba covered")
L("broadcom-vmware-security-advisories", "standard", transport="probe+extract", in_h=3, note="VMSA-2026-0013.1 (CVE-2026-126533, needs object-create rights, adds VKr fixed versions, unexploited): regular patch; PHP notice see coverage_gaps; Dirty Wrap covered")
L("ubuntu-usn", "standard", in_h=4, note="regular distribution updates")
L("debian-security-tracker", "standard", transport="probe+extract", in_h=2, note="lemonldap-ng DSA-6730-1 see coverage_gaps; mediawiki regular")
L("anthropic-research", "standard", in_h=5, note="research pages, S3 scope")
L("euvd-exploited-vendor-watch", "standard", transport="probe+cve-record", in_h=1, note="Sitefinity: RCE needs authentication (8.8), pre-auth part 5.3: regular patch")
L("teamviewer-security-bulletins", "standard", transport="probe+extract", in_h=1, note="TV-2026-1020 local privilege escalation 7.0/7.8, no exploitation")
L("field-effect", "standard", transport="probe+extract", in_h=1, note="Mirth Connect exploitation claimed_by: S3")
L("calif-codex", "standard", transport="extract", note="listing newest 2026-11-26")
L("ccb-belgium", "standard", transport="url", in_h=2, note="newest warnings all covered (Ivanti, Samba); Apache Traffic Server warning dated 2026-12-21, outside window")
L("hivepro-threat-advisories", "standard", transport="extract", in_h=1, note="IIS CVE-2026-105519 covered")
L("horizon3-ai", "standard", transport="webfetch", note="newest item 2026-12-21 Drupal CVE-2026-154269, covered")
L("lupovis-blog", "standard", transport="sitemap+extract", note="the two 2026-12-22 sitemap posts opened date from October and November: identical lastmods point to a re-save")
L("msrc-blog", "standard", transport="extract", note="latest post is the IIS out-of-band guidance, covered")
L("samba-security", "standard", transport="extract", note="newest release 2026-12-17, covered")
L("vulncheck-advisories", "standard", transport="extract", in_h=2, note="llama.cpp RPC memory corruption and MailEnable authenticated file write: drops")
L("wiz-blog", "standard", transport="feed+extract", note="feed stale (newest 2026-10-21); listing newest 2026-12-17")
ledger.append({"id": "revision-watch", "attempted": True, "in_horizon_items": 11, "returned": 2, "note": "danfoss.com: returned (fix statement); redis.io: returned (credential use); quantum.com: re-render; euvd ServiceNow: KEV line already covered; hol.org: date field only; mysites.guru: added lines re-word the SEF /component/ajax/ route and stopgaps the entry already carries; previdian.com: telemetry counts only; security-tracker.debian.org Samba: trixie fix listed, bookworm still vulnerable as the entry says; ubuntu.com NFS2ROOT: WIP builds only, generic 24.04/22.04 still unfixed; esentire.com: navigation churn, guidance intact; wid.cert-bund.de Samba: EUVD reference added"})

doc = {
 "domain": "S1", "run_id": RUN, "model": "Sonnet 5.6", "model_id": "claude-sonnet-5-6",
 "started_at": "2026-12-23T03:58:05Z", "ended_at": None, "duration_seconds": None,
 "self_telemetry": {"webfetch_calls": 1, "websearch_calls": 4, "bridge_fetches": "unknown"},
 "items": items, "watchlist_sweep": watchlist, "candidate_sources": [
   {"id": "johnjean", "publisher": "John JEAN (independent researcher advisories)", "url": "https://johnjean.io/advisories/", "category": "research", "why": "primary for the Proxmox console-to-root flaws of 2026-12-22"},
 ],
 "coverage_gaps": coverage_gaps, "fetch_failures": [], "source_ledger": ledger, "retro": retro,
}
with open("/home/user/ctipilot/work/%s/findings.S1.yaml" % RUN, "w") as f:
    yaml.safe_dump(doc, f, sort_keys=False, allow_unicode=True, width=1000)
print("written", len(items), "items,", len(ledger), "ledger rows")

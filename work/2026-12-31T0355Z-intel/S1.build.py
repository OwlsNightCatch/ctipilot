import yaml

RUN = "2026-12-31T0355Z-intel"
OUT = "/home/user/ctipilot/work/%s/findings.S1.yaml" % RUN


def src(url, pub, date, role="primary"):
    return {"url": url, "publisher": pub, "date": date, "role": role}


def cl(text, kind, owner, url, passage):
    return {"text": text, "kind": kind, "owner": owner, "source_url": url, "passage": passage}


def ev(quote, attribution, url):
    return {"quote": quote, "attribution": attribution, "source_url": url}


def cv(cve, product, cvss, ver, kev, exploited, affected, fixed, typ, vector, auth, source):
    return {"cve": cve, "product": product, "cvss": cvss, "cvss_version": ver, "kev": kev,
            "exploited": exploited, "affected": affected, "fixed": fixed, "type": typ,
            "vector": vector, "auth": auth, "source": source}


GHSA_SOGO = "https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v"
SOGO15 = "https://www.sogo.nu/news/2026/sogo-v51215-released.html"
SOGOREL = "https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15"
DEB_SOGO = "https://security-tracker.debian.org/tracker/CVE-2026-160795"
OSS_SOGO = "https://seclists.org/oss-sec/2026/q4/1401"
SOGO13 = "https://www.sogo.nu/news/2026/sogo-v51213-released.html"
WEBREL = "https://github.com/webmin/webmin/releases/tag/2.690"
WEBSEC = "https://webmin.com/security/"
VCWEB = "https://www.vulncheck.com/advisories/webmin-through-2.680-authentication-bypass-via-pam-conversation-login-field-injection"
LMON = "https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s"
LAMQ = "https://www.lupovis.io/blog/activemq-ai-agent-alfresco-before-cve-2026-149118"
PCB = "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"
DEB_AMQ = "https://security-tracker.debian.org/tracker/CVE-2026-149118"
DEB_AMQ2 = "https://security-tracker.debian.org/tracker/CVE-2026-34197"
NCSC_SYS = "https://security-hub.ncsc.admin.ch/#/posts/13426"
OCD_SYS = "https://advisories.orangecyberdefense.com/api/advisories/171/"
CF_SYS = "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1757/"
STARF = "https://starface.com/sicherheitsvorfall-bei-starface-telefonanlagen/"
RHQ = "https://access.redhat.com/security/cve/CVE-2026-137688"
DLA = "https://security-tracker.debian.org/tracker/DLA-5016-1"
DEB_SMB = "https://security-tracker.debian.org/tracker/CVE-2026-126983"
BSI_SMB = "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5387"
LW = "https://github.com/livewire/livewire/security/advisories/GHSA-cj62-77f8-5j8p"
BSI_LW = "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5568"
ZBX = "https://support.zabbix.com/browse/ZBX-28543"
BSI_ZBX = "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5599"
OMADA = "https://www.tp-link.com/us/support/faq/5454/"
EUVD_OM = "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-170176"
CCB_OM = "https://ccb.belgium.be/advisories/warning-critical-remote-code-execution-vulnerability-found-tp-link-omada-controller"
VELO = "https://www.velociraptor-docs.org/announcements/advisories/v0.77/cve-2026-156984/"
BSI_VELO = "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5579"
YOO1 = "https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/"
YOO2 = "https://mysites.guru/blog/yootheme-hack-check-templates-folder-again/"
RC_PL = "https://cert.pl/en/posts/2026/12/CVE-2026-113586/"
RC_CCB = "https://ccb.belgium.be/advisories/warning-critical-vulnerability-redcap-patch-immediately"
RAV_OCD = "https://advisories.orangecyberdefense.com/api/advisories/182/"
RAV_ISS = "https://github.com/UPC/ravada/issues/2378"
SAML = "https://www.openwall.com/lists/oss-security/2026/12/29/2"

items = []

# A. SOGo file read
items.append({
    "title": "SOGo file read now has a CVE (CVE-2026-160795), is called actively exploited by the project, and is fixed in SOGo 5.12.15",
    "sources": [src(GHSA_SOGO, "Alinto (SOGo project advisory)", "2026-12-29"),
                src(SOGO15, "SOGo / Alinto release notes", "2026-12-30"),
                src(OSS_SOGO, "oss-security (A. Bochmann)", "2026-12-30", "corroborating")],
    "discovery_trace": "first seen at: revision-watch (SOGo news page changed) -> primary: Alinto release notes, URL " + SOGO15 + " -> primary: project advisory, URL " + GHSA_SOGO + " -> Debian tracker, URL " + DEB_SOGO,
    "summary": (
        "Alinto released SOGo 5.12.15 on 2026-12-30 and assigned CVE-2026-160795 to the unauthenticated file read that the store carries as unfixed for standalone SOGo; the project advisory calls it actively exploited (mailcow has received reports of attacks). "
        "The flaw is in SOPE's static resource handler: SOPE splits URL paths on the forward slash only while GNUstep also treats the backslash as a separator, so affected deployments are those whose web server passes a raw backslash through (nginx plain proxy_pass, Apache with the nocanon option used by the default configuration); any file the service can read, including sogo.conf with database, LDAP and other passwords, is exposed (T1190, T1005). "
        "The interim measure is to keep the sogod port (20000 by default) unreachable from outside and add the published web-server rewrite rules; a 200 response to such a request means a file was very probably read, and every password and secret in sogo.conf and the mail master password then need changing. "
        "5.12.15 also fixes several SQL injections (some without authentication), memory corruption reachable by an unauthenticated request or a received mail, OpenID/SAML2/CAS/LDAP authentication issues and SSRF. "
        "Debian's tracker lists SOPE in bookworm and trixie as still vulnerable (sid fixed)."),
    "claims": [
        cl("SOGo 5.12.14 and earlier let anyone read server files without logging in; fixed in 5.12.15", "fact", "Alinto", GHSA_SOGO, "SOGo 5.12.14 and earlier let anyone read files on the server without logging in."),
        cl("affected <= 5.12.14, patched 5.12.15", "fact", "Alinto", GHSA_SOGO, "affected <= 5.12.14 · patched 5.12.15"),
        cl("mailcow has received reports of attacks", "claim", "Alinto (relaying mailcow)", GHSA_SOGO, "mailcow has received reports of attacks"),
        cl("the release calls one flaw actively exploited", "claim", "Alinto", SOGO15, "This is a major release as it fixes many security vulnerabilities, one of which is being actively exploited"),
        cl("affected only if the web server passes a raw backslash to SOGo (nginx plain proxy_pass, Apache with nocanon)", "exposure", "Alinto", GHSA_SOGO, "You are affected if your web server passes a raw backslash to SOGo"),
        cl("interim: sogod port not reachable from outside plus web-server rewrite rules", "interim-mitigation", "Alinto", GHSA_SOGO, "Make sure the sogod port (20000 by default) is not reachable from outside, then add these rules and reload the web server."),
        cl("search web server and SOGo logs; a 200 status means a file was very probably read", "detection", "Alinto", GHSA_SOGO, "a file was very probably read. The request shows which one."),
        cl("if a 200 is found, change every password and secret in sogo.conf and the mail master password", "post-compromise-check", "Alinto", GHSA_SOGO, "Change every password and secret in `sogo.conf` (database, LDAP, OpenID...) and any mail server master password SOGo can read."),
        cl("5.12.15 also fixes several SQL injections, some without authentication", "fact", "Alinto", SOGO15, "Several SQL injections, some without authentication -> fixed"),
        cl("both SOGo and SOPE must be updated, then SOGo restarted", "fact", "Alinto", SOGOREL, "Please update both SOGo and SOPE as soon as possible, then restart SOGo."),
        cl("Debian bookworm and trixie SOPE packages are still vulnerable", "fact", "Debian Security Tracker", DEB_SOGO, "bookworm, bookworm (security) | 5.8.0-1+deb12u1 | vulnerable"),
    ],
    "evidence": [ev("SOGo 5.12.14 and earlier let anyone read files on the server without logging in.", "Alinto", GHSA_SOGO),
                 ev("mailcow has received reports of attacks", "Alinto", GHSA_SOGO)],
    "region_nexus": "SOGo is an open-source groupware used as a webmail front end in European public-sector and academic deployments; no Swiss victim is named",
    "primary_sector_nexus": "direct (mail/groupware)", "sector": "public-sector",
    "cves": ["CVE-2026-160795"], "techniques": ["T1190", "T1005"], "affected_products": ["SOGo", "SOPE"],
    "entity_keys": [], "new_entities": [], "relation_suggestions": [],
    "verification": "MULTI-SOURCE", "confidence": "HIGH",
    "novelty": "update-of:2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported",
    "cve_table": [cv("CVE-2026-160795", "SOGo/SOPE", "not stated (GHSA severity Critical, CVSS 4.0 vector published)", "4.0", "no", "yes (vendor: actively exploited)", "SOGo <= 5.12.14", "5.12.15 (SOGo and SOPE)", "path traversal file read", "network", "pre-auth", GHSA_SOGO)],
    "extended_notes": "A second update item covers the SQL-injection entry, whose advice 'fixed in 5.12.13' is superseded by 5.12.15.",
})

# B. SOGo SQLi entry superseded
items.append({
    "title": "SOGo 5.12.15 supersedes 5.12.13 as the minimum: it fixes further SQL injections, some without authentication",
    "sources": [src(SOGO15, "SOGo / Alinto release notes", "2026-12-30"),
                src(SOGO13, "SOGo / Alinto release notes (5.12.13)", "2026-11-04", "corroborating")],
    "discovery_trace": "first seen at: revision-watch (SOGo news pages changed) -> primary: Alinto release notes, URL " + SOGO15,
    "summary": (
        "The store's entry on CVE-2026-160954 names 5.12.13 as the fix; SOGo 5.12.15 of 2026-12-30 now fixes several further SQL injections, some reachable without authentication, plus memory corruption by an unauthenticated request or a received mail, so upgrading to 5.12.15 is required. "
        "The 5.12.13 release page now names CVE-2026-160954 (session cookie SQL injection), CVE-2026-160956 (buffer overflow), CVE-2026-160957 (LDAP filter injection) and CVE-2026-160955 (path traversal)."),
    "claims": [
        cl("5.12.15 fixes several SQL injections, some without authentication", "fact", "Alinto", SOGO15, "Several SQL injections, some without authentication -> fixed"),
        cl("5.12.15 fixes memory corruption reachable by an unauthenticated request or a received mail", "fact", "Alinto", SOGO15, "Memory leaks and memory corruption, by a request without authentication or by a received mail -> fixed"),
        cl("the 5.12.13 page names CVE-2026-160954 as a session-cookie SQL injection", "fact", "Alinto", SOGO13, "Two SQL injections -> fixed. CVE-2026-160954 (session cookie)"),
    ],
    "region_nexus": "as the file-read item", "primary_sector_nexus": "direct (mail/groupware)", "sector": "public-sector",
    "cves": ["CVE-2026-160954"], "techniques": ["T1190"], "affected_products": ["SOGo"],
    "entity_keys": [], "new_entities": [], "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER", "confidence": "HIGH",
    "novelty": "update-of:2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through",
    "cve_table": [cv("CVE-2026-160954", "SOGo", "not restated", "", "no", "no", "before 5.12.13", "5.12.13; 5.12.15 for later SQL injections", "SQL injection", "network", "pre-auth", SOGO13)],
    "extended_notes": "Vendor on its own product (single source). Merge into one update with the file-read item if preferred.",
})

# C. Webmin
items.append({
    "title": "Webmin 2.690 ships the fix for the PAM conversation login bypass (CVE-2026-156569), which VulnCheck now lists in its exploited-vulnerability database",
    "sources": [src(WEBREL, "Webmin project (release 2.690)", "2026-12-26"),
                src(VCWEB, "VulnCheck", "2026-12-21", "corroborating"),
                src(WEBSEC, "Webmin (security page)", "2026-11-16", "corroborating")],
    "discovery_trace": "first seen at: revision-watch (VulnCheck advisory changed) -> primary: Webmin release 2.690, URL " + WEBREL + " and Webmin security page, URL " + WEBSEC,
    "summary": (
        "The store's entry carries CVE-2026-156569 as unfixed (upstream commits only). Webmin 2.690 (published 2026-12-26) now includes the fix, 'failed PAM logins being accepted as another user' when PAM conversation mode and PAM-only users were both enabled. "
        "VulnCheck's advisory now says the flaw is in the VulnCheck KEV database (a VulnCheck claim; CISA KEV does not list it, checked 2026-12-31). "
        "Webmin's security page lists further flaws fixed in 2.690 and Usermin 2.590: a sudo check bypass with full PAM conversations (CVE-2026-158983), root command execution by a MySQL-limited Webmin user, and a login-page XSS that runs commands as root when a logged-in user opens a malicious link; the page lists the remote-root case with full PAM conversations under releases before 2.680, so 2.680 alone is not the floor to rely on. "
        "Upgrade to 2.690 or later (Usermin 2.590); keeping full PAM conversations off and the Webmin port restricted remains the interim control."),
    "claims": [
        cl("2.690 fixes failed PAM logins being accepted as another user when PAM conversation mode and PAM-only users are enabled", "fact", "Webmin project", WEBREL, "Fix failed PAM logins being accepted as another user when PAM conversation mode and PAM-only users were both enabled"),
        cl("VulnCheck lists CVE-2026-156569 in its KEV database", "claim", "VulnCheck", VCWEB, "This advisory is in the VulnCheck KEV database"),
        cl("a section for releases before 2.690 and Usermin before 2.590 lists a sudo check bypass with full PAM conversations", "fact", "Webmin", WEBSEC, "If Webmin’s sudo login feature is enabled at the same time as full PAM conversations or local authentication, all users are incorrectly treated as sudo-capable!"),
        cl("login-page XSS lets attacker-controlled commands run as root", "fact", "Webmin", WEBSEC, "Webmin users who open a malicious link or web page while logged in can have attacker-controlled commands run as root."),
        cl("section for releases before 2.680: option off by default; with it on, a login request grants remote root", "exposure", "Webmin", WEBSEC, "If the option to use full PAM conversions is active (which it is not by default), an attacker can send a login request that grants remote root access!"),
    ],
    "evidence": [ev("This advisory is in the VulnCheck KEV database", "VulnCheck", VCWEB)],
    "region_nexus": "global; Webmin is a common Linux server administration interface", "primary_sector_nexus": "indirect (management interface)", "sector": "public-sector",
    "cves": ["CVE-2026-156569", "CVE-2026-158983"], "techniques": ["T1190", "T1059.004"], "affected_products": ["Webmin", "Usermin"],
    "entity_keys": [], "new_entities": [], "relation_suggestions": [],
    "verification": "MULTI-SOURCE", "confidence": "HIGH",
    "novelty": "update-of:2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root",
    "cve_table": [cv("CVE-2026-156569", "Webmin", "9.3", "4.0", "no (CISA); VulnCheck KEV", "claimed (VulnCheck KEV)", "through 2.680 with full PAM conversations and PAM-only users", "2.690", "authentication bypass to root", "network", "pre-auth", VCWEB)],
})

# D. PaperCut Monero crew
items.append({
    "title": "PaperCut NG/MF: a Monero mining crew had a working route from 25 December, before the fix; vendor bulletin adds a device-based early indicator",
    "sources": [src(LMON, "Lupovis", "2026-12-29"),
                src(PCB, "PaperCut (security bulletin, revised through 2026-12-30)", "2026-12-29", "corroborating")],
    "discovery_trace": "first seen at: lupovis-blog, URL " + LMON + " -> primary (Lupovis own sensor and the crew's server log) -> vendor bulletin, URL " + PCB,
    "summary": (
        "Lupovis reports that a Monero mining crew had a PaperCut NG/MF route running from 25 December 18:09 UTC, one day after PaperCut's notice and three days before the fix, and that one of its sensors received on 29 December an unauthenticated XML-RPC request on port 9191 registering a printer with a JavaScript convert() function that reaches into Java to fetch and start a stager; this has the shape of the card-number conversion scripts behind CVE-2026-160621, although PaperCut has not said which CVEs were used (T1190, T1059.007, T1059.001, T1059.003, T1059.004, T1053.005, T1053.003, T1496). "
        "This conflicts with the limited, targeted picture: the vendor says on 30 December it is aware of a small number of attacks before the release and has not confirmed a subsequent wave. "
        "After upgrading, review approved card-number scripts and printers registered since 24 December; a host that ran the stager is compromised beyond the miner. The revised bulletin adds an early indicator still being verified: unrecognized devices shown as 'Development/Beta Generic Device' and a device-limit warning."),
    "claims": [
        cl("the crew had a PaperCut route running from 25 December", "claim", "Lupovis", LMON, "a Monero mining crew had a PaperCut route running from 25 December"),
        cl("the exploit is an XML-RPC registerPrinter4 call carrying a JavaScript convert function, the shape of PaperCut card-number conversion scripts", "claim", "Lupovis", LMON, "The exploit is an XML-RPC `print-provider.registerPrinter4` call carrying a JavaScript `convert()` function, the shape of PaperCut's card-number conversion scripts."),
        cl("PaperCut has not said which of its CVEs were used", "fact", "Lupovis", LMON, "PaperCut has not said which of its CVEs were used in the attacks it saw"),
        cl("review card-number scripts and printers registered since 24 December", "post-compromise-check", "Lupovis", LMON, "after upgrading, review the card-number conversion scripts on the approved list and any printers registered since 24 December that you do not recognise"),
        cl("a host that ran the stager is compromised beyond the miner", "assessment", "Lupovis", LMON, "A machine that ran this crew's stager is compromised beyond the miner: the same script could have run anything."),
        cl("vendor: small number of attacks before the release, no confirmed subsequent wave", "claim", "PaperCut", PCB, "We’re aware of a small number of attacks on internet-facing servers before the release, and we haven’t confirmed a subsequent wave since."),
        cl("new early indicator: unrecognised devices shown as Development/Beta Generic Device and a device-limit warning (still being verified)", "detection", "PaperCut", PCB, "shown as “Development/Beta Generic Device”. You may also see a message that you’ve exceeded your device limit (early indicator - this is still being verified)."),
        cl("installations upgraded from before 22.1.1 may retain a legacy configuration allowing non-allowlisted card number conversion scripts", "exposure", "PaperCut", PCB, "Installations upgraded from versions earlier than 22.1.1 may retain a legacy configuration that allows card number conversion scripts to run that have not been explicitly allowlisted."),
    ],
    "evidence": [ev("a Monero mining crew had a PaperCut route running from 25 December", "Lupovis", LMON),
                 ev("We’re aware of a small number of attacks on internet-facing servers before the release, and we haven’t confirmed a subsequent wave since.", "PaperCut", PCB)],
    "region_nexus": "PaperCut runs in public-sector and university print estates; no victim named", "primary_sector_nexus": "direct (print management)", "sector": "public-sector",
    "cves": ["CVE-2026-160621"], "techniques": ["T1190", "T1059.007", "T1059.001", "T1059.003", "T1059.004", "T1053.005", "T1053.003", "T1496"],
    "affected_products": ["PaperCut NG", "PaperCut MF"],
    "entity_keys": [], "new_entities": [], "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER", "confidence": "MEDIUM",
    "novelty": "update-of:2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing",
    "cve_table": [cv("CVE-2026-160621", "PaperCut MF card number conversion scripts", "not restated", "", "no", "possibly (shape of request only)", "legacy configuration on upgrades from before 22.1.1", "26.0.8 / 25.0.15", "code execution", "network", "pre-auth per observed request", LMON)],
    "extended_notes": "S8 holds CVE-2026-94182 and the KEV listings of the other PaperCut CVEs; this item only carries the Lupovis campaign observation and the bulletin revision. Single first-hand source for the campaign.",
})

# E. HaloPSA miners
items.append({
    "title": "HaloPSA Halo2Shell: a commodity Monero crew joined the day after the proof of concept, tunnelling out over SSH where the pool is blocked",
    "sources": [src(LMON, "Lupovis", "2026-12-29")],
    "discovery_trace": "first seen at: lupovis-blog, URL " + LMON,
    "summary": (
        "Lupovis reports that the same Monero crew fetched Windows miner configurations for HaloPSA from 28 December 15:13 UTC, the day after the Halo2Shell proof of concept, so exploitation is no longer confined to targeted actors. "
        "Where a victim cannot reach the mining pool directly, the crew opens an SSH tunnel from the server to its own host using the built-in Windows OpenSSH client with a private key dropped on the server: an ssh.exe process with port forwarding from an IIS or HaloPSA host is a hunting hook (T1572, T1496)."),
    "claims": [
        cl("the crew added a HaloPSA route the day after the Halo2Shell proof of concept", "claim", "Lupovis", LMON, "added a HaloPSA route the day after the Halo2Shell proof of concept"),
        cl("victims that cannot reach the pool get an SSH tunnel through the Windows OpenSSH client with a dropped private key", "detection", "Lupovis", LMON, "opens an SSH tunnel from the victim to the crew's server with the Windows OpenSSH client and a private key dropped in"),
    ],
    "region_nexus": "HaloPSA is MSP software; no Swiss victim named", "primary_sector_nexus": "indirect (MSP supplier software)", "sector": "public-sector",
    "cves": ["CVE-2026-160777"], "techniques": ["T1190", "T1572", "T1496"], "affected_products": ["HaloPSA"],
    "entity_keys": [], "new_entities": [], "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER", "confidence": "MEDIUM",
    "novelty": "update-of:2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated",
    "borderline": True,
    "borderline_reason": "adds commodity actor and one hunting hook to an already exploited entry; reopen on a named victim or a second source",
    "cve_table": [cv("CVE-2026-160777", "HaloPSA", "not restated", "", "no", "yes (entry)", "self-hosted before 2.250.115 / 2.264.9", "2.250.115 / 2.264.9", "unauthenticated SQL to code execution", "network", "pre-auth", LMON)],
})

# F. ActiveMQ
items.append({
    "title": "ActiveMQ brokers hit by an AI-operated intrusion (CVE-2026-34197) and a mining crew; Debian's security update leaves both Jolokia and WebSocket RCE unfixed",
    "sources": [src(LAMQ, "Lupovis", "2026-12-29"), src(LMON, "Lupovis", "2026-12-29", "corroborating")],
    "discovery_trace": "first seen at: lupovis-blog, URL " + LAMQ + " -> second Lupovis post, URL " + LMON + " -> Debian tracker, URL " + DEB_AMQ,
    "summary": (
        "Lupovis watched a 26 December intrusion in which an operator it assesses to be an AI agent used the older Jolokia flaw CVE-2026-34197 (addNetworkConnector with a vm:// brokerConfig=xbean URI, reachable with the shipped default login) to make a broker load Spring XML, then moved from the broker to the Alfresco database, overwrote password hashes and worked around the two-factor add-on by editing its token table. "
        "Separately, a mining crew ran its payload on 19 brokers on 29 December (8 as root) through the same loader; Lupovis does not know whether it used CVE-2026-34197 or CVE-2026-149118, and a bug in its script means the miner most likely never started (T1190, T1059.004, T1078.001, T1053.003, T1496). "
        "Hunt for Jolokia POSTs with addNetworkConnector/removeNetworkConnector, vm:// brokerConfig=xbean entries in activemq.log, the broker JVM fetching XML or starting a shell; change the default login, keep /admin and /api/jolokia/ off the internet and remove unused WS/WSS connectors; patch to 5.19.13 or 6.4.1. "
        "Debian's DSA-6742-1 update for trixie (5.17.6+dfsg-2+deb13u1) still leaves CVE-2026-34197 and CVE-2026-149118 marked vulnerable."),
    "claims": [
        cl("the operator overwrote Alfresco password hashes and fought through the two-factor login after getting the broker", "claim", "Lupovis", LAMQ, "walked from the broker to the database of an Alfresco document management system, overwrote user password hashes"),
        cl("19 brokers ran the crew's payload on 29 December, 8 as root; miner likely never started", "claim", "Lupovis", LMON, "19 different brokers ran between 16:24 and 16:46 UTC on 29 December, 8 of them as root. A bug in the crew's script means the miner most likely never started on them."),
        cl("Lupovis does not know which of the two bugs the crew used", "fact", "Lupovis", LMON, "We do not know which of the two bugs the crew used against each broker; the payload works with both."),
        cl("the older route needs a login but the default works, and is still being used", "assessment", "Lupovis", LAMQ, "If you run it without one, check the console password, because the older route still works and is still being used."),
        cl("hunt: Jolokia POSTs with addNetworkConnector/removeNetworkConnector, vm:// brokerConfig=xbean connectors, XML fetch and bash from the broker JVM", "detection", "Lupovis", LAMQ, "Jolokia POSTs whose body contains `addNetworkConnector` or `removeNetworkConnector`; network connectors in `activemq.log` with `vm://` and `brokerConfig=xbean:`; outbound HTTP from the broker JVM fetching an XML file; the broker's Java process starting `bash`."),
        cl("check for password property changes not made through Alfresco and COPY TO PROGRAM in PostgreSQL logs", "post-compromise-check", "Lupovis", LAMQ, "`COPY ... TO PROGRAM` in PostgreSQL logs (log statements for superusers), new logins from the broker's container address, and any change to password properties in `alf_node_properties` that did not come through Alfresco."),
        cl("change the console login and keep admin and Jolokia off the internet; remove WS/WSS connectors if unused", "interim-mitigation", "Lupovis", LAMQ, "Remove the WS and WSS transport connectors from `activemq.xml` if nothing uses them."),
        cl("Debian trixie's security build is still marked vulnerable to CVE-2026-149118", "fact", "Debian Security Tracker", DEB_AMQ, "trixie (security) | 5.17.6+dfsg-2+deb13u1 | vulnerable"),
        cl("Debian trixie's security build is still marked vulnerable to CVE-2026-34197", "fact", "Debian Security Tracker", DEB_AMQ2, "trixie (security) | 5.17.6+dfsg-2+deb13u1 | vulnerable"),
    ],
    "evidence": [ev("We do not know which of the two bugs the crew used against each broker; the payload works with both.", "Lupovis", LMON),
                 ev("the older route still works and is still being used", "Lupovis", LAMQ)],
    "region_nexus": "global; ActiveMQ is common integration middleware", "primary_sector_nexus": "indirect (middleware)", "sector": "public-sector",
    "cves": ["CVE-2026-149118", "CVE-2026-34197"], "techniques": ["T1190", "T1059.004", "T1078.001", "T1053.003", "T1496"],
    "affected_products": ["Apache ActiveMQ Classic"],
    "entity_keys": [], "new_entities": [], "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER", "confidence": "MEDIUM",
    "novelty": "update-of:2026-12-29/cve-2026-149118-apache-activemq-classic-websocket",
    "cve_table": [cv("CVE-2026-34197", "Apache ActiveMQ Classic", "not restated", "", "yes (2026-04-16)", "yes", "before 5.19.4 / 6.2.3", "5.19.4 / 6.2.3 (later bypass CVE-2026-45505)", "code execution via Jolokia", "network", "authenticated (default credential)", LAMQ),
                  cv("CVE-2026-149118", "Apache ActiveMQ Classic", "not restated", "", "no", "not established (payload works with either bug)", "brokers with WS/WSS connector", "5.19.13 / 6.4.1", "unauthenticated code execution", "network", "pre-auth", LAMQ)],
    "extended_notes": "S8 holds the other ActiveMQ CVE ids of the same week. The AI-agent reading is Lupovis's assessment.",
})

# G. Systancia
items.append({
    "title": "Systancia cyberelements exploitation: NCSC-CH advises reviewing gateway logs and changes since early December",
    "sources": [src(NCSC_SYS, "NCSC Switzerland Cyber Security Hub", "2026-12-29"),
                src(CF_SYS, "CERT-FR", "2026-12-30", "corroborating"),
                src(OCD_SYS, "Orange Cyberdefense", "2026-12-28", "corroborating")],
    "discovery_trace": "first seen at: ncsc-ch-security-hub, URL " + NCSC_SYS + " -> CERT-FR avis, URL " + CF_SYS + " -> Orange record, URL " + OCD_SYS,
    "summary": (
        "NCSC-CH's post on the exploited pre-authentication chain in Systancia CyberElements Gate and Cleanroom (CVE-2026-145722 with CVE-2026-145723) advises reviewing gateway logs and changes since early December 2026 and checking the zope-owned, root-executed systemd script; the Orange record dates the discovery to 2026-12-05. "
        "CERT-FR marks exploitation as validated on 2026-12-28. The store entry does not state the look-back window."),
    "claims": [
        cl("review gateway logs and changes since early December 2026", "post-compromise-check", "NCSC-CH", NCSC_SYS, "Review gateway logs and changes since early December 2026."),
        cl("check the zope-owned root-executed systemd script for unauthorised changes", "post-compromise-check", "NCSC-CH", NCSC_SYS, "Check the zope-owned, root-executed systemd script for unauthorized modifications."),
        cl("CERT-FR validates knowledge of exploitation", "fact", "CERT-FR", CF_SYS, "Le CERT-FR a connaissance d'exploitation"),
        cl("discovered 2026-12-05", "fact", "Orange Cyberdefense", OCD_SYS, "\"discovered_date\": \"2026-12-05\""),
    ],
    "evidence": [ev("Review gateway logs and changes since early December 2026.", "NCSC-CH", NCSC_SYS)],
    "region_nexus": "Switzerland (NCSC-CH advisory); French vendor", "primary_sector_nexus": "direct (remote access gateway)", "sector": "public-sector",
    "cves": ["CVE-2026-145722", "CVE-2026-145723"], "techniques": ["T1190", "T1068"], "affected_products": ["Systancia CyberElements Gate", "Systancia CyberElements Cleanroom"],
    "entity_keys": [], "new_entities": [], "relation_suggestions": [],
    "verification": "MULTI-SOURCE", "confidence": "HIGH",
    "novelty": "update-of:2026-12-29/cve-2026-145722-and-cve-2026-145723-systancia-cyberelements",
    "borderline": True,
    "borderline_reason": "adds a look-back window to an entry that already states active exploitation",
    "cve_table": [cv("CVE-2026-145722", "Systancia CyberElements Gate/Cleanroom", "10 (CERT-FR, CISA ADP)", "4.0", "no", "yes", "Gate <= 8.9.1, Cleanroom <= 4.6.1", "see entry", "local file inclusion to RCE", "network", "pre-auth", CF_SYS),
                  cv("CVE-2026-145723", "Systancia CyberElements Gate/Cleanroom", "8.5 (CERT-FR, CISA ADP)", "4.0", "no", "yes (chain)", "Gate <= 8.9.1, Cleanroom <= 4.6.1", "see entry", "privilege escalation to root", "local", "low", CF_SYS)],
})

# H. STARFACE
items.append({
    "title": "STARFACE provides partners with clean-up modules that remove the known malware from compromised phone systems",
    "sources": [src(STARF, "STARFACE (vendor incident page, updated 2026-12-30)", "2026-12-23")],
    "discovery_trace": "first seen at: revision-watch, URL " + STARF,
    "summary": (
        "STARFACE's incident page, updated 2026-12-30, says the vendor has given partners clean-up modules that remove the malware known so far, has reported the incident to the authorities, and asks customers to have their partner check the update level and a possible compromise. "
        "The word 'known' limits the guarantee: the store entry's advice that updating does not evict an attacker still applies."),
    "claims": [
        cl("vendor provided partners clean-up modules that remove the malware known so far", "claim", "STARFACE", STARF, "Bereinigungsmodule zur Verfügung gestellt, die eine Entfernung der bislang bekannten Schadsoftware ermöglichen."),
        cl("customers should ask their partner to check the update level and a possible compromise", "post-compromise-check", "STARFACE", STARF, "Bitte wenden Sie sich an Ihren zuständigen STARFACE-Partner, um den Update-Stand Ihrer Telefonanlage zu überprüfen, eine mögliche Kompromittierung abzuklären"),
        cl("the incident was reported to the authorities", "fact", "STARFACE", STARF, "Wir haben den Sicherheitsvorfall unverzüglich den zuständigen Behörden gemeldet"),
    ],
    "region_nexus": "DACH, including Swiss PBX customers", "primary_sector_nexus": "indirect (telephony)", "sector": "public-sector",
    "cves": [], "techniques": ["T1190"], "affected_products": ["STARFACE phone systems"],
    "entity_keys": [], "new_entities": [], "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-VICTIM", "confidence": "HIGH",
    "novelty": "update-of:2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do",
    "borderline": True,
    "borderline_reason": "vendor remediation aid only; no new flaw or indicator stated on the public page",
})

# I. QEMU
items.append({
    "title": "Red Hat now publishes a mitigation for the QEMU vhost-net use-after-free (CVE-2026-137688): take vhost-net off untrusted guests",
    "sources": [src(RHQ, "Red Hat", "2026-12-22")],
    "discovery_trace": "first seen at: revision-watch, URL " + RHQ,
    "summary": (
        "The store entry says no usable mitigation exists. Red Hat's CVE page now advises disabling vhost-net on untrusted or multi-tenant guest VMs by setting the virtio interface backend to qemu and restarting the guest, then verifying that the QEMU process shows vhost=off; RHEL 8, 9, 10 and OpenShift packages are still marked Affected. "
        "The mitigation costs some host CPU and network throughput (T1611)."),
    "claims": [
        cl("disable vhost-net on untrusted or multi-tenant guest VMs", "interim-mitigation", "Red Hat", RHQ, "Disable vhost-net on untrusted or multi-tenant guest VMs"),
        cl("verify with the QEMU process command line: vhost=off or nothing", "detection", "Red Hat", RHQ, "it should show vhost=off or nothing."),
        cl("RHEL 10 qemu-kvm still marked Affected", "fact", "Red Hat", RHQ, "Red Hat Enterprise Linux 10 | qemu-kvm | Affected"),
        cl("code execution in the QEMU process has been demonstrated", "claim", "Red Hat", RHQ, "Exploitation resulting in code execution in the QEMU process has been demonstrated"),
    ],
    "region_nexus": "global; affects KVM virtualisation estates", "primary_sector_nexus": "indirect (virtualisation)", "sector": "public-sector",
    "cves": ["CVE-2026-137688"], "techniques": ["T1611"], "affected_products": ["QEMU", "Red Hat Enterprise Linux", "OpenShift"],
    "entity_keys": [], "new_entities": [], "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER", "confidence": "HIGH",
    "novelty": "update-of:2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest",
    "cve_table": [cv("CVE-2026-137688", "QEMU vhost-net", "not restated", "", "no", "no (demonstrated code execution)", "RHEL 8/9/10 qemu-kvm, OpenShift", "no fixed package as of 2026-12-31", "use-after-free guest escape", "local (guest)", "guest privileged", RHQ)],
})

# J. Samba Debian
items.append({
    "title": "Debian bookworm now has a fix for the Samba svcctl and SMB signing flaws (DLA-5016-1, samba 4.17.12+dfsg-0+deb12u5)",
    "sources": [src(DLA, "Debian LTS (DLA-5016-1)", "2026-12-29"),
                src(BSI_SMB, "BSI CERT-Bund", "2026-12-29", "corroborating")],
    "discovery_trace": "first seen at: revision-watch (Debian tracker and BSI WID-SEC-2026-5387), URL " + DLA,
    "summary": (
        "Debian shipped samba 2:4.17.12+dfsg-0+deb12u5 for bookworm on 2026-12-29 (DLA-5016-1). The store entries on CVE-2026-125632 and CVE-2026-126983 tell bookworm users there is no fix and to restrict ports: they can now upgrade."),
    "claims": [
        cl("bookworm security version 2:4.17.12+dfsg-0+deb12u5 is marked fixed", "fact", "Debian", DLA, "2:4.17.12+dfsg-0+deb12u5 | fixed"),
        cl("the DLA references CVE-2026-125632", "fact", "Debian", DLA, "CVE-2026-125632"),
        cl("bookworm fix for CVE-2026-126983 is in DLA-5016-1", "fact", "Debian", DEB_SMB, "2:4.17.12+dfsg-0+deb12u5 | DLA-5016-1"),
        cl("BSI records DLA-5016 of 2026-12-29", "fact", "BSI", BSI_SMB, "Debian Security Advisory DLA-5016 vom 2026-12-29"),
    ],
    "region_nexus": "global", "primary_sector_nexus": "indirect (file and domain services)", "sector": "public-sector",
    "cves": ["CVE-2026-125632", "CVE-2026-126983"], "techniques": ["T1190"], "affected_products": ["Samba on Debian bookworm"],
    "entity_keys": [], "new_entities": [], "relation_suggestions": [],
    "verification": "MULTI-SOURCE", "confidence": "HIGH",
    "novelty": "update-of:2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure",
    "extended_notes": "The same upload also bears on 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no.",
})

# K. Livewire
items.append({
    "title": "Livewire 4.3.2 to 4.4.13: unauthenticated remote code execution through any reachable paginated component, fixed in 4.4.14",
    "sources": [src(LW, "Livewire (GitHub advisory GHSA-cj62-77f8-5j8p)", "2026-12-29"),
                src(BSI_LW, "BSI CERT-Bund", "2026-12-28", "corroborating")],
    "discovery_trace": "first seen at: bsi-de, URL " + BSI_LW + " -> primary: project advisory, URL " + LW,
    "summary": (
        "Livewire, the Laravel full-stack component framework, fixed an unauthenticated flaw in 4.3.2 to 4.4.13 that lets an attacker have the server sign crafted data later trusted as type information and so instantiate arbitrary classes; with classes shipped with Laravel this exposes APP_KEY and configuration, reads database records and runs PHP code. "
        "An application is affected if an attacker can reach any component using the WithPagination trait, including behind open registration; no special configuration is needed, 3.x and 4.0.0 to 4.3.1 are not affected, and there is no workaround. Upgrade to 4.4.14; if targeted, rotate APP_KEY and stored credentials (T1190). "
        "The advisory does not mention exploitation; the earlier Livewire flaw CVE-2025-54068 has been in CISA KEV since 2026-03-20."),
    "claims": [
        cl("unauthenticated attacker can get the server to sign crafted data later trusted as type information and instantiate arbitrary classes", "fact", "Livewire", LW, "allowed an unauthenticated attacker to get the server to sign crafted data that Livewire later trusted as type information during a component update"),
        cl("affected if any reachable component uses the WithPagination trait", "exposure", "Livewire", LW, "An application is affected if an attacker can reach any Livewire component that uses the `WithPagination` trait, including components behind open registration."),
        cl("3.x and 4.0.0 through 4.3.1 are not affected", "fact", "Livewire", LW, "Livewire 3.x and 4.0.0 through 4.3.1 are not affected."),
        cl("no workaround; if targeted rotate APP_KEY and credentials", "post-compromise-check", "Livewire", LW, "If you believe your application was targeted before upgrading, rotate your `APP_KEY` and any credentials stored in your configuration"),
        cl("no workaround other than upgrading", "interim-mitigation", "Livewire", LW, "There is no workaround other than upgrading."),
        cl("BSI: remote anonymous attacker can execute arbitrary code", "fact", "BSI", BSI_LW, "Ein entfernter, anonymer Angreifer kann eine Schwachstelle in Livewire ausnutzen, um beliebigen Programmcode auszuführen."),
    ],
    "evidence": [ev("allowed an unauthenticated attacker to get the server to sign crafted data", "Livewire", LW)],
    "region_nexus": "global; Laravel applications", "primary_sector_nexus": "indirect (web application framework)", "sector": "public-sector",
    "cves": [], "techniques": ["T1190"], "affected_products": ["Laravel Livewire"],
    "entity_keys": [], "new_entities": [], "relation_suggestions": [],
    "verification": "MULTI-SOURCE", "confidence": "HIGH", "novelty": "new",
})

# L. Zabbix
items.append({
    "title": "Zabbix server and proxy skip PSK and certificate checks: an unencrypted client can read a PSK-only host's checks and secret macros",
    "sources": [src(ZBX, "Zabbix (ZBX-28543)", "2026-12-29"), src(BSI_ZBX, "BSI CERT-Bund", "2026-12-29", "corroborating")],
    "discovery_trace": "first seen at: bsi-de, URL " + BSI_ZBX + " -> primary: vendor ticket, URL " + ZBX,
    "summary": (
        "Zabbix server and proxy skip the PSK and certificate checks when a host's connection type differs from its last connection, so an attacker who can reach the trapper port 10051 and knows a host name can connect unencrypted and receive that host's active checks with secret macro values (such as database passwords) in clear; reported by Anthropic using its models. "
        "On a server it needs an enabled autoregistration action and a real agent that has connected before; the attack works again after the real agent reconnects, and TLSListen=required blocks unencrypted requests but is not the default. Affected: 7.0.19 to 7.0.33, 7.4.3 to 7.4.17, 8.0.0 to 8.0.1 and master; the ticket is unresolved and BSI marks it unpatched (T1190, T1552)."),
    "claims": [
        cl("server and proxy skip PSK and certificate checks when the connection type differs from the last connection", "fact", "Zabbix", ZBX, "Zabbix server and Zabbix proxy skip the PSK and certificate checks for a host when its connection type is different from the last time it connected."),
        cl("needs only the host name and an unencrypted connection to the trapper port", "exposure", "Zabbix", ZBX, "An attacker who can reach the trapper port (10051) can therefore pretend to be a host that only allows PSK connections."),
        cl("on a server, needs an enabled autoregistration action and a previous real agent connection", "exposure", "Zabbix", ZBX, "On Zabbix server, the attack requires that an autoregistration action is enabled and that the real agent has connected before."),
        cl("TLSListen=required blocks unencrypted requests but is not default", "interim-mitigation", "Zabbix", ZBX, "Setting `TLSListen=required` blocks unencrypted requests, but it is not set by default."),
        cl("affected 7.0.19-7.0.33, 7.4.3-7.4.17, 8.0.0-8.0.1, master", "fact", "Zabbix", ZBX, "7.0.19 to 7.0.33, 7.4.3 to 7.4.17, 8.0.0 to 8.0.1 and the current master branch."),
        cl("found by Anthropic using models and agents", "fact", "Zabbix", ZBX, "found by Anthropic using their models and agents"),
        cl("BSI: anonymous attacker can bypass security measures and disclose confidential information", "fact", "BSI", BSI_ZBX, "Ein entfernter, anonymer Angreifer kann eine Schwachstelle in Zabbix ausnutzen, um Sicherheitsvorkehrungen zu umgehen und vertrauliche Informationen offenzulegen."),
    ],
    "evidence": [ev("Zabbix server and Zabbix proxy skip the PSK and certificate checks for a host when its connection type is different from the last time it connected.", "Zabbix", ZBX)],
    "region_nexus": "global; Zabbix is widely deployed for monitoring in public administration", "primary_sector_nexus": "direct (monitoring/management)", "sector": "public-sector",
    "cves": [], "techniques": ["T1190", "T1552"], "affected_products": ["Zabbix server", "Zabbix proxy"],
    "entity_keys": [], "new_entities": [], "relation_suggestions": [],
    "verification": "MULTI-SOURCE", "confidence": "HIGH", "novelty": "new",
})

# M. Omada
items.append({
    "title": "TP-Link Omada Controller: six cluster-service flaws including unsafe-reflection remote code execution (CVE-2026-126502, CVSS 9.3)",
    "sources": [src(EUVD_OM, "ENISA EUVD (TP-Link CNA record)", "2026-12-29"),
                src(OMADA, "TP-Link (security advisory 5454, undated page)", None, "primary"),
                src(CCB_OM, "CCB Belgium", "2026-12-30", "corroborating")],
    "discovery_trace": "first seen at: tp-link-omada-psirt probe (EUVD listing), URL " + EUVD_OM + " -> vendor advisory, URL " + OMADA + " -> CCB warning, URL " + CCB_OM,
    "summary": (
        "TP-Link published six Omada Controller flaws in the internal cluster services: unsafe reflection giving code execution (CVE-2026-126502, 9.3), missing authentication on the inter-node gRPC service (CVE-2026-126504), a hardcoded gRPC key in cluster mode (CVE-2026-126501), unsalted admin password hashes (CVE-2026-126503), plaintext session data in logs (CVE-2026-126505) and cluster crypto without integrity (CVE-2026-126506). "
        "Fixed in Software Controller 6.3.0.111 (126501, 126504, 126505, and 126502 on Windows) and 6.4.0.53 (126502 on Linux, 126503, 126506), with matching builds for OC220, OC300 and OC400 hardware controllers. "
        "The advisory does not mention exploitation, describes no workaround and does not say whether the cluster service listens outside cluster mode (T1190)."),
    "claims": [
        cl("unsafe reflection in the internal cluster-coordination service allows code execution by an attacker with access to it", "fact", "TP-Link", OMADA, "contains an arbitrary code execution vulnerability in its internal cluster-coordination service due to insufficient validation of class and method names during reflective method invocation."),
        cl("inter-node cluster functions can be invoked without verifying the caller", "fact", "TP-Link", OMADA, "The affected service allows inter-node coordination functions to be invoked without verifying the caller's identity or authorization."),
        cl("CVSS 4.0 9.3 with PR:N", "fact", "TP-Link (CNA) via ENISA EUVD", EUVD_OM, "CVSS 4.0 base score 9.3, vector CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:L/SI:L/SA:L."),
        cl("Linux Software Controller fix for CVE-2026-126502 is 6.4.0.53", "fact", "TP-Link", OMADA, "Omada Software Controller | Linux | CVE-2026-126502 | 6.4.0.53"),
        cl("Windows Software Controller fix for CVE-2026-126502 is 6.3.0.111", "fact", "TP-Link", OMADA, "Omada Software Controller | Windows | CVE-2026-126502 | 6.3.0.111"),
        cl("OC300 fix builds for 126502/126503/126506", "fact", "TP-Link", OMADA, "OC300 | CVE-2026-126502 CVE-2026-126503 CVE-2026-126506 | 1.37.12 Build 20261212"),
        cl("key derived from hardcoded constants, identical across deployments, cluster mode", "exposure", "TP-Link", OMADA, "The encryption key is derived from hardcoded constants, resulting in the same key being used across deployments."),
    ],
    "evidence": [ev("contains an arbitrary code execution vulnerability in its internal cluster-coordination service", "TP-Link", OMADA)],
    "region_nexus": "global; Omada controllers manage SMB and small-office networks, including communal sites", "primary_sector_nexus": "direct (network management)", "sector": "public-sector",
    "cves": ["CVE-2026-126501", "CVE-2026-126502", "CVE-2026-126503", "CVE-2026-126504", "CVE-2026-126505", "CVE-2026-126506"], "techniques": ["T1190"], "affected_products": ["TP-Link Omada Software Controller", "TP-Link Omada Hardware Controller"],
    "entity_keys": [], "new_entities": [], "relation_suggestions": [],
    "verification": "MULTI-SOURCE", "confidence": "HIGH", "novelty": "new",
    "cve_table": [cv("CVE-2026-126502", "Omada Controller", "9.3", "4.0", "no", "no statement", "Software before 6.3.0.111 (Windows) / 6.4.0.53 (Linux); hardware per table", "6.3.0.111 / 6.4.0.53", "unsafe reflection RCE", "network (cluster service)", "none per vector", EUVD_OM),
                  cv("CVE-2026-126504", "Omada Controller", "8.8", "4.0", "no", "no statement", "before 6.3.0.111", "6.3.0.111", "missing authentication", "network", "none", OMADA),
                  cv("CVE-2026-126505", "Omada Controller", "8.3", "4.0", "no", "no statement", "before 6.3.0.111", "6.3.0.111", "information disclosure (logs)", "local log access", "", OMADA),
                  cv("CVE-2026-126506", "Omada Controller", "8.3", "4.0", "no", "no statement", "before 6.4.0.53", "6.4.0.53", "weak cluster cryptography", "network", "", OMADA),
                  cv("CVE-2026-126501", "Omada Controller", "6.9", "4.0", "no", "no statement", "before 6.3.0.111", "6.3.0.111", "hardcoded key", "network", "", OMADA),
                  cv("CVE-2026-126503", "Omada Controller", "5.9", "4.0", "no", "no statement", "before 6.4.0.53", "6.4.0.53", "unsalted password hashes", "database access", "", OMADA)],
})

# N. Velociraptor
items.append({
    "title": "Velociraptor 0.77.6 fixes an unauthenticated stored XSS in the server log viewer (CVE-2026-156984, 9.6) that fires when a root-org admin opens it",
    "sources": [src(VELO, "Velociraptor (vendor advisory)", "2026-12-25"), src(BSI_VELO, "BSI CERT-Bund", "2026-12-28", "corroborating")],
    "discovery_trace": "first seen at: bsi-de, URL " + BSI_VELO + " -> primary: vendor advisory, URL " + VELO,
    "summary": (
        "An unauthenticated party can inject HTML into the Velociraptor server log, which runs as script when a root-organisation SERVER_ADMIN views the logs profile of the /debug/ server (injection must be within the last 1000 messages); fixed in 0.77.6, with downloading all profiles (everything.zip) for offline viewing as the workaround (T1190, T1185). "
        "BSI's summary for the same release batch describes the attacker as authenticated, which conflicts with the vendor's description of this flaw. The vendor advisory does not mention exploitation."),
    "claims": [
        cl("unsanitised HTML can be injected into the log without authentication and runs when viewed", "fact", "Velociraptor", VELO, "It is possible to inject unsanitized html into the server's log without authenticating, such that when viewed by the user XSS occurs."),
        cl("admin must view the logs profile and injection must be within the last 1000 messages", "exposure", "Velociraptor", VELO, "The admin user needs to view the debug server's logs profile, and the inject XSS should occur within the last 1000 log messages"),
        cl("downloading everything.zip for offline viewing prevents the script running in the browser context", "interim-mitigation", "Velociraptor", VELO, "Download all the profiles for offline viewing (Select the everything.zip) link prevents the XSS from running within the same user browser context."),
        cl("fixed before 0.77.6", "fact", "Velociraptor", VELO, "before 0.77.6"),
        cl("BSI: authenticated attacker", "claim", "BSI", BSI_VELO, "Ein entfernter, authentisierter Angreifer kann mehrere Schwachstellen in Rapid7 Velociraptor ausnutzen"),
    ],
    "region_nexus": "global; a DFIR tool used by SOC and IR teams", "primary_sector_nexus": "direct (defender tooling)", "sector": "public-sector",
    "cves": ["CVE-2026-156984"], "techniques": ["T1190"], "affected_products": ["Velociraptor"],
    "entity_keys": ["tool:velociraptor"], "new_entities": [], "relation_suggestions": [],
    "verification": "MULTI-SOURCE", "confidence": "HIGH", "novelty": "new",
    "borderline": True,
    "borderline_reason": "needs an admin to open the debug log view; no exploitation; vendor advisory predates the window (BSI 28 December 23:00 UTC). Reopen on a public proof of concept",
    "cve_table": [cv("CVE-2026-156984", "Velociraptor", "9.6", "3.1", "no", "no", "before 0.77.6", "0.77.6", "stored XSS via server log", "network", "none (victim interaction)", VELO)],
})

# O. YOOtheme
items.append({
    "title": "YOOtheme Pro sites are now being compromised through CVE-2026-154967; web shells, a self-restoring kit and readable copies of configuration.php",
    "sources": [src(YOO2, "mySites.guru", "2026-12-29"), src(YOO1, "mySites.guru", "2026-12-23", "corroborating")],
    "discovery_trace": "first seen at: mysites-guru, URL " + YOO2 + " -> the full attack post, URL " + YOO1,
    "summary": (
        "The store entry knew of no exploitation as of 23 December. mySites.guru now reports that from 24 December it has seen Joomla sites that ran an affected YOOtheme Pro version compromised, with web shells and a hidden kit that restores deleted files, and on 29 December added that attackers leave a readable text copy of configuration.php (database password, Joomla secret, SMTP password) under /templates/ (T1190, T1505.003, T1552.001). "
        "It has no access log showing the exploit request itself and calls the situation active. Updating removes none of this: on every site that ran 5.0.0 to 5.0.59, 4.5.0 to 4.5.36 or 5.1.0 Beta 1 to 3 since the attacks began, keep files and access logs, check /templates/ and the other sites in the hosting account, then delete and change database, secret, SMTP, administrator, FTP and hosting passwords, in that order. CISA KEV does not list the CVE (checked 2026-12-31)."),
    "claims": [
        cl("since 24 December mySites.guru has seen affected sites compromised", "claim", "mySites.guru", YOO1, "Since 24 December 2026 we have seen Joomla sites that ran an affected YOOtheme Pro version compromised."),
        cl("web shells and a hidden kit that restores its own files, not removed by updating", "claim", "mySites.guru", YOO1, "From 24 December we are finding web shells on Joomla sites that ran an affected version, and a hidden kit that puts its own files back. Updating does not remove them."),
        cl("readable copy of configuration.php shows database credentials, Joomla secret and SMTP password", "claim", "mySites.guru", YOO2, "The custom text file shows your database name, user and password, the Joomla secret (the key Joomla uses for security functions) and the SMTP password if Joomla has one."),
        cl("no access log shows the exploit request itself", "fact", "mySites.guru", YOO1, "We do not have an access log showing the exploit request itself."),
        cl("delete the file, check the site for other attacker files, then change passwords, in that order", "post-compromise-check", "mySites.guru", YOO2, "Delete the file, check the site for the attackers’ other files, then change the passwords, in that order."),
        cl("keep files and access logs before deleting; the order matters because the kit restores itself", "post-compromise-check", "mySites.guru", YOO1, "Keep a copy of the files and the access logs before you delete anything."),
        cl("applies to 5.0.0-5.0.59, 4.5.0-4.5.36 and 5.1.0 betas at any time since the attacks began", "exposure", "mySites.guru", YOO2, "at any time since the attacks began, whatever version they run now"),
        cl("situation still active with new waves", "claim", "mySites.guru", YOO2, "This is still very much an active situation."),
    ],
    "evidence": [ev("Since 24 December 2026 we have seen Joomla sites that ran an affected YOOtheme Pro version compromised.", "mySites.guru", YOO1),
                 ev("This is still very much an active situation.", "mySites.guru", YOO2)],
    "region_nexus": "Joomla is used on communal and association websites in Switzerland; no Swiss victim named", "primary_sector_nexus": "indirect (public web presence)", "sector": "public-sector",
    "cves": ["CVE-2026-154967"], "techniques": ["T1190", "T1505.003", "T1552.001"], "affected_products": ["YOOtheme Pro for Joomla", "YOOtheme Pro for WordPress"],
    "entity_keys": ["product:yootheme-pro-for-joomla"], "new_entities": [], "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER", "confidence": "MEDIUM",
    "novelty": "update-of:2026-12-24/cve-2026-154967-yootheme-pro-unauthenticated-php-function",
    "cve_table": [cv("CVE-2026-154967", "YOOtheme Pro", "9.3", "4.0", "no", "yes (mySites.guru: web shells since 24 December)", "4.5.0-4.5.36, 5.0.0-5.0.59, 5.1.0 Beta 1-3", "5.0.60, 4.5.39, 5.1.0 Beta 4", "unauthenticated PHP function execution", "network", "pre-auth", YOO1)],
})

# P. REDCap
items.append({
    "title": "REDCap before 17.5.1: unauthenticated visitors can be treated as super users through survey contexts (CVE-2026-113588, 9.2)",
    "sources": [src(RC_PL, "CERT Polska", "2026-12-29"), src(RC_CCB, "CCB Belgium", "2026-12-30", "corroborating")],
    "discovery_trace": "first seen at: cert-pl, URL " + RC_PL + " -> CCB warning, URL " + RC_CCB,
    "summary": (
        "CERT Polska disclosed seven REDCap flaws fixed in 17.5.1. CVE-2026-113588 is a fail-open super-user check: project contexts bootstrapped through the no-auth survey path never define SUPER_USER, so an unauthenticated remote attacker who reaches one gets administrator-level rights (project design, user rights, data export, record deletion, API), and three further flaws (arbitrary configuration writes, SQL injection, GlassBreaker patient list access) become unauthenticated through it (T1190, T1078). "
        "Neither advisory mentions exploitation; the CVSS 4.0 score is 9.2 with high attack complexity (CCB). The advisory does not say whether the 16.0 or 17.3 LTS lines receive a fix; REDCap had an exploited unauthenticated RCE (CVE-2026-90817) in November."),
    "claims": [
        cl("undefined SUPER_USER constant treated as super user; an unauthenticated attacker reaching a NOAUTH context is administrator", "fact", "CERT Polska", RC_PL, "An unauthenticated remote attacker who can reach a `NOAUTH`-bootstrapped context is treated as an administrator"),
        cl("all versions before 17.5.1 affected", "fact", "CERT Polska", RC_PL, "These issues were fixed in version 17.5.1."),
        cl("further flaws become unauthenticated through 113588", "fact", "CERT Polska", RC_PL, "Critically, due to CVE-2026-113588 these actions can be performed by an unauthenticated attacker."),
        cl("CCB: outsiders can gain administrator rights through survey pages", "claim", "CCB Belgium", RC_CCB, "Outsiders can gain administrator rights through survey pages."),
        cl("CVSS 4.0 9.2 for CVE-2026-113588", "fact", "CCB Belgium", RC_CCB, "CVE-2026-113588: 9.2"),
    ],
    "evidence": [ev("An unauthenticated remote attacker who can reach a `NOAUTH`-bootstrapped context is treated as an administrator", "CERT Polska", RC_PL)],
    "region_nexus": "REDCap is used by university hospitals and research institutes, including in Switzerland", "primary_sector_nexus": "direct (public hospitals and universities)", "sector": "healthcare",
    "cves": ["CVE-2026-113588", "CVE-2026-113586", "CVE-2026-113590"], "techniques": ["T1190", "T1078"], "affected_products": ["REDCap"],
    "entity_keys": ["product:redcap"], "new_entities": [], "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-NATIONAL-CERT", "confidence": "HIGH", "novelty": "new",
    "borderline": True,
    "borderline_reason": "no exploitation yet and AC:H, but an unauthenticated super-user bypass on internet-facing clinical research data with a recently exploited product; reopen/raise on exploitation or a public proof of concept",
    "cve_table": [cv("CVE-2026-113588", "REDCap", "9.2", "4.0", "no", "not mentioned", "before 17.5.1", "17.5.1", "authentication bypass to super user", "network", "pre-auth", RC_PL),
                  cv("CVE-2026-113590", "REDCap", "8.7", "4.0", "no", "no", "before 17.5.1", "17.5.1", "SQL injection (MyCap)", "network", "low privilege; unauthenticated via 113588", RC_PL),
                  cv("CVE-2026-113586", "REDCap", "7.1", "4.0", "no", "no", "before 17.5.1", "17.5.1", "mass assignment of configuration", "network", "Control Center access; unauthenticated via 113588", RC_PL)],
})

# Q. Ravada
items.append({
    "title": "UPC Ravada VDI: unauthenticated remote code execution through trusted OIDC headers (CVE-2026-162564), public reproduction since November, fixed in 2.4.8",
    "sources": [src(RAV_OCD, "Orange Cyberdefense", "2026-12-30"), src(RAV_ISS, "UPC Ravada issue 2378", "2026-11-24", "corroborating")],
    "discovery_trace": "first seen at: orange-cyberdefense-advisories, URL " + RAV_OCD + " -> project issue, URL " + RAV_ISS,
    "summary": (
        "Ravada's web frontend /login_openid trusts client-supplied OIDC claim headers without validating a token, so an unauthenticated attacker gets a session for any user (or a new one, automatic user creation being the default) and then reaches a Perl string eval through the language setting to run operating system commands; Ravada 2.4.7 and earlier are affected and 2.4.8 (30 December) fixes it (T1190, T1059). "
        "The project issue with reproduction steps has been public since 24 November; no exploitation is reported."),
    "claims": [
        cl("login_openid trusts OIDC headers without validating a token", "fact", "Orange Cyberdefense", RAV_OCD, "The /login_openid endpoint trusts client-supplied OIDC_CLAIM_preferred_username and OIDC_CLAIM_at_hash HTTP request headers without validating an OpenID Connect token"),
        cl("affected <= 2.4.7, fixed 2.4.8", "fact", "Orange Cyberdefense", RAV_OCD, "\"affected_versions\": \"[\\\"<= 2.4.7\\\"]\""),
        cl("project issue describes unauthenticated RCE with reproduction", "fact", "Ravada project issue", RAV_ISS, "Unauthenticated RCE on current master."),
        cl("no exploit known to be used in the wild per Orange", "fact", "Orange Cyberdefense", RAV_OCD, "\"is_exploited_in_the_wild\": false"),
    ],
    "region_nexus": "used by universities; no Swiss user identified", "primary_sector_nexus": "indirect (virtual desktop management)", "sector": "public-sector",
    "cves": ["CVE-2026-162564"], "techniques": ["T1190", "T1059"], "affected_products": ["UPC Ravada"],
    "entity_keys": [], "new_entities": [], "relation_suggestions": [],
    "verification": "MULTI-SOURCE", "confidence": "HIGH", "novelty": "new",
    "borderline": True,
    "borderline_reason": "niche VDI broker with no known constituency user; unauthenticated RCE of a management product with public reproduction. Reopen on exploitation or a Swiss user",
    "cve_table": [cv("CVE-2026-162564", "UPC Ravada", "9.8", "3.1", "no", "no", "<= 2.4.7", "2.4.8", "header spoofing and eval injection", "network", "pre-auth", RAV_OCD)],
})

# R. Net::SAML2
items.append({
    "title": "Net::SAML2 for Perl (0.86 to 0.90): SAML authentication bypass with any IdP-signed element when responses are partly encrypted (CVE-2026-160917)",
    "sources": [src(SAML, "oss-security (CPAN Security Group)", "2026-12-29")],
    "discovery_trace": "first seen at: oss-security, URL " + SAML,
    "summary": (
        "A forged assertion that carries an IdP-signed element is accepted because a signature anywhere in the response that references its ID, and any valid signature inside it, is enough; an attacker holding any IdP-signed element, such as their own assertion or signed metadata, can authenticate as any user. "
        "It needs the service provider to pass a decryption key (key_file); versions 0.86 to 0.90 are affected, 0.91 fixes it (T1190, T1606.002). Applications that use this library for SAML login are not named."),
    "claims": [
        cl("attacker holding any IdP-signed element can authenticate as any user", "fact", "CPAN Security Group", SAML, "An attacker holding any element signed by the IdP, such as their own Assertion or the IdP's signed metadata, can authenticate as any user."),
        cl("only calls with key_file are affected", "exposure", "CPAN Security Group", SAML, "Decryption requires key_file, so calls without key_file are not affected."),
        cl("upgrade to 0.91 or later", "fact", "CPAN Security Group", SAML, "Upgrade to Net-SAML2 0.91 or later."),
    ],
    "region_nexus": "global", "primary_sector_nexus": "indirect (SAML service provider library)", "sector": "public-sector",
    "cves": ["CVE-2026-160917"], "techniques": ["T1606.002"], "affected_products": ["Net::SAML2 (Perl)"],
    "entity_keys": [], "new_entities": [], "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER", "confidence": "HIGH", "novelty": "new",
    "borderline": True,
    "borderline_reason": "identity library, no deployed product named; reopen when a product used here states it uses Net::SAML2",
    "cve_table": [cv("CVE-2026-160917", "Net::SAML2", "9.8 (CISA ADP)", "3.1", "no", "no", "0.86 to before 0.91", "0.91", "SAML signature wrapping", "network", "pre-auth with any IdP-signed element", SAML)],
})


def lr(i, tier, attempted, transport, horizon, inh, ret, note):
    return {"id": i, "tier": tier, "attempted": attempted, "transport": transport,
            "horizon_hours": horizon, "in_horizon_items": inh, "returned": ret, "note": note}


ledger = [
    lr("advisories-ncsc-nl", "essential", True, "probe+extract", 50, 3, 0, "0603 UniFi: 10 CVEs, 162355-7 are S8's, the rest are low-privilege or local; 0602 HaloPSA and 0601 PaperCut add nothing to the entries (gate)"),
    lr("anssi-fr", "essential", True, "probe+extract", 50, 3, 1, "AVI-1757 Systancia in item; AVI-1758 Meteor: framework library, no product named (gate; reopen if Rocket.Chat or another deployed product states exposure); AVI-1759 mod_perl is S8's L29"),
    lr("bsi-de", "essential", True, "probe+bsi-csaf", 51, 42, 2, "Livewire and Zabbix items; Velociraptor used as source. Drops: XWiki 5587/5603 (entry's advised releases cover the extra CVEs, S8 has the dashboard ones); Keycloak 5583, LiteLLM 5580, nginx-ui 5582, Snipe-IT 5594, OpenSSH 5572 all need auth or non-default setups (gate); 7-Zip 26.07 unspecified; PJSIP DoS; Ruby 4416 Metasploit module on an already KEV-listed CVE-2026-97229; remaining rows routine (gate)"),
    lr("cert-eu", "essential", True, "probe", 50, 0, 0, "probe: quiet (newest 2026-12-21)"),
    lr("cisa-advisories", "essential", True, "probe", 50, 2, 0, "KEV addition alerts of 12-29/30: ids assigned to S8/S9"),
    lr("cisa-kev", "essential", True, "bridge:cisa-kev", 50, 12, 0, "12 additions assigned to S8/S9 or covered; CVE-2026-156569 and CVE-2026-154967 checked: not in KEV; CVE-2025-54068 in KEV since 2026-03-20"),
    lr("ncsc-ch-security-hub", "essential", True, "probe+ncsc-csh", 50, 4, 1, "13426 Systancia in item; 13434 BunkerBuster claimed_by: S3; 13435 HaloPSA and 13427 Citrix covered"),
    lr("ncsc-uk", "essential", True, "probe", 50, 1, 0, "PQC migration statement left to S2 (claimed policy:usg-pqc-ai-crypto-statement)"),
    lr("fortinet-psirt", "essential", True, "probe", 50, 0, 0, "probe: quiet (newest 2026-12-14)"),
    lr("msrc-update-guide", "essential", True, "bridge:msrc", 50, 5, 0, "145337, 122560, 122505, 119856, 119872: informational-only revisions, not exploited (gate)"),
    lr("paloalto-psirt", "essential", True, "probe", 50, 0, 0, "probe: quiet (newest 2026-12-24)"),
    lr("watchtowr-intelligence", "essential", True, "probe", 50, 0, 0, "probe: quiet (newest 2026-12-17)"),
    lr("aikido-security", "standard", True, "probe", 50, 1, 0, "opinion piece (marketing)"),
    lr("cert-pl", "standard", True, "probe+extract", 50, 4, 1, "REDCap item; PKP/OJS needs editor rights (gate); ZKTeco camera and Windu CMS (gate)"),
    lr("chrome-releases", "standard", True, "probe", 50, 2, 0, "ChromeOS dev and beta channels (gate)"),
    lr("esentire", "standard", True, "extract", 50, 1, 0, "PaperCut update adds nothing over entry, which already cites eSentire"),
    lr("hadrian-labs", "standard", True, "probe", 50, 3, 0, "re-saved marketing pages"),
    lr("mysites-guru", "standard", True, "feed+extract", 50, 12, 1, "YOOtheme exploitation item; Fabrik 2 unauth SQLi and Komento: no exploitation, third-party Joomla extensions (gate); RO SSO MFA bypass needs a valid SSO login (gate); VirtueMart, Phoca, JoomVideos, Astroid, BwPostman, others routine (gate)"),
    lr("pwn-ai", "standard", True, "probe", 50, 3, 0, "lastmod moves on old posts"),
    lr("snyk-research", "standard", True, "probe", 50, 1, 0, "year recap (marketing)"),
    lr("tp-link-omada-psirt", "standard", True, "enisa-euvd+extract", 50, 3, 1, "Omada item"),
    lr("siemens-productcert", "standard", True, "probe+extract", 50, 4, 0, "SSA-096728 ROS max CVSS 7.4 (gate); SSA-166980 V1.7 adds one firmware fix version; SSA-723487 and 995096 routine (gate)"),
    lr("bishopfox-blog", "standard", True, "probe", 50, 1, 0, "marketing"),
    lr("cccs-alerts", "standard", True, "probe", 50, 9, 0, "VMware and Trellix updates are KEV additions (S8/main agent); SonicWall already in entry; Ubiquiti S8; Halo and PaperCut covered; Dell, IBM, Hitachi routine (gate)"),
    lr("arista-security-advisories", "standard", True, "probe+extract", 50, 1, 0, "advisory 0244 is BunkerBuster: claimed_by: S3 (URL handed over)"),
    lr("safedep", "standard", True, "probe", 50, 1, 0, "IronWallet MCP server release hijack: niche wallet tooling, no nexus (gate)"),
    lr("aws-security-bulletins", "standard", True, "probe", 50, 3, 0, "OpenSearch DLS bypass needs auth, Amazon Q extension, FreeRTOS MPU (gate)"),
    lr("oss-security", "standard", True, "probe+extract (openwall day indexes 29/30)", 50, 15, 1, "Net::SAML2 item; SOGo used as source; ConfusedTCP is S8's carried lead; rsyslog moderate, IO-Socket-SSL DoS, Modoboa needs auth, musl needs CAP_NET_ADMIN, Perl module batches, Vvveb, rustypaste, Nightingale, CordysCRM (gate)"),
    lr("picus-security-blog", "standard", True, "probe", 50, 1, 0, "marketing case study"),
    lr("github-blog-git", "standard", True, "probe", 50, 2, 0, "recaps and interview (no security change)"),
    lr("cis-msisac-advisories", "standard", True, "probe", 50, 1, 0, "PaperCut recap, older than the entry"),
    lr("broadcom-vmware-security-advisories", "standard", True, "probe+cve-record", 50, 1, 0, "CVE-2026-126533 Kubernetes GC token needs auth; dropped 2026-12-15, no change"),
    lr("ubuntu-usn", "standard", True, "probe+url notices.json", 50, 13, 0, "kernel real-time and library USNs, rsyslog 9930 and libjxl 9931 in the pre-feed gap (gate); BunkerBuster kernel fixes belong to S3"),
    lr("debian-security-tracker", "standard", True, "probe+extract", 50, 7, 0, "DSA-6742-1 ActiveMQ recorded in the ActiveMQ item; DSA-6738-1 exim4 (CVE-2026-161324 DoS only) and 6736/6737/6739/6740/6741 routine (gate)"),
    lr("euvd-exploited-vendor-watch", "standard", True, "probe", 50, 2, 0, "UniFi CVE set is S8's; Play Store app row irrelevant"),
    lr("lupovis-blog", "standard", True, "probe+extract", 50, 3, 3, "three items from the two posts (PaperCut, HaloPSA, ActiveMQ); criminals' AI prompt history: research, no defender step (left to S3)"),
    lr("field-effect", "standard", True, "probe", 50, 2, 0, "UniFi (S8) and Citrix (covered) recaps"),
    lr("vulncheck-advisories", "rotation", True, "extract", 73, 1, 0, "listing page shows only the newest ARTEX row in the server-rendered body (gate)"),
    lr("zdi", "rotation", True, "feed", 73, 0, 0, "feed read this run: newest 2026-12-15, nothing in horizon"),
    lr("orange-cyberdefense-advisories", "rotation", True, "extract+url --direct", 53, 11, 1, "Ravada item; Systancia record used; Convertigo needs auth, Phraseanet DAM path traversal described as authenticated (gate)"),
    lr("calif-codex", "rotation", True, "extract", 50, 0, 0, "newest 2026-12-24, outside horizon"),
    lr("ccb-belgium", "rotation", True, "url (reader fallback)", 50, 10, 0, "used as corroboration for Omada and REDCap; Forgejo warning is covered and older"),
    lr("ellio-threat-research", "rotation", True, "extract", 50, 0, 0, "newest 2026-10-25"),
    lr("halo-status", "rotation", True, "extract", 50, 3, 0, "monitoring updates add nothing over the entry"),
    lr("hivepro-threat-advisories", "rotation", True, "extract+url+WebFetch", 50, 0, 0, "listing is a JS shell with no items on any transport"),
    lr("horizon3-ai", "rotation", True, "webfetch", 50, 1, 0, "CVE-2026-127507 write-up adds nothing over 2026-12-16 Oracle entry"),
    lr("karimi-honeypot-data", "rotation", True, "url --direct (commits API)", 50, 0, 0, "newest commit 2026-10-26"),
    {"id": "revision-watch", "attempted": True, "in_horizon_items": 49, "returned": 8,
     "note": "items: SOGo x2, Webmin, PaperCut bulletin (in campaign item), STARFACE, QEMU, Samba, Systancia; drops: EUVD Rocket (fix already in entry), Previdian count updates, Trellix vulnrichment (main agent PD-13), NCSC-CH 13424, Debian NFS2ROOT and Ubuntu linux-realtime fixes (no action change), SOCRadar, Halo status, Freshdesk, CERT-FR ALE-025, Lupovis vCenter date, VulnCheck FMC/NemesIIS boilerplate, Evidian, Xerox removed lines, MongoDB older than fixed, NCSC-IE, usehalo review date, Dixell/Flowise/HaloPSA/SOGo VulnCheck heading lines; unreadable slice pages not re-read"},
]

doc = {
    "domain": "S1", "run_id": RUN, "model": "Sonnet 5.6", "model_id": "claude-sonnet-5-6",
    "started_at": "2026-12-31T03:59:00Z", "ended_at": None, "duration_seconds": None,
    "self_telemetry": {"webfetch_calls": 3, "websearch_calls": 4, "bridge_fetches": 165},
    "items": items,
    "candidate_sources": [],
    "coverage_gaps": [
        {"source_id": "webmin.com/security", "reason": "page carries a section addressed to AI agents (fetch_source mark addresses_ai: yes) telling them how to verify and report security findings by email; not followed, page read as data only"},
        {"source_id": "claimed-by-S3", "reason": "BunkerBuster CVE-2026-157642 URLs for S3: https://security-hub.ncsc.admin.ch/#/posts/13434 , https://ikotaslabs.com/en/news/2026-12-28 (not fetched by S1), https://www.arista.com/en/support/advisories-notices/security-advisory/25464-security-advisory-0244"},
        {"source_id": "claimed-by-S8", "reason": "PaperCut CVE-2026-94182 is S8's; Lupovis campaign post https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s is carried in S1 item"},
        {"source_id": "claimed-by-S2", "reason": "NCSC-UK PQC migration statement https://www.ncsc.gov.uk/news/statement-on-algorithms-requiring-post-quantum-cryptography-migration"},
        {"source_id": "ubuntu-usn", "reason": "recipe: url --direct 'https://ubuntu.com/security/notices.json?limit=20' gives each notice's publication time and fills the gap when the RSS feed reaches back too little"},
        {"source_id": "orange-cyberdefense-advisories", "reason": "recipe: per record use url <URL> --direct (extract reports no readable body); the list at /api/advisories/ reads with extract"},
        {"source_id": "hivepro-threat-advisories", "reason": "recipe missing: the listing is a JavaScript shell on extract, url --direct and WebFetch"},
    ],
    "fetch_failures": [],
    "source_ledger": ledger,
    "retro": {
        "friction": "The oss-security and ubuntu feeds reach back less than the lookback; openwall day indexes and notices.json filled it. Orange per-record pages fail on extract but read with url --direct. The reader pool is out of credit.",
        "cost": "Revision watch (49 pages) and the 42-item BSI probe took most calls; they paid off in updates (SOGo, Webmin, Samba, QEMU) and two new items (Livewire, Zabbix).",
        "suggestion": "Have the BSI probe line carry the CSAF max CVSS and whether the attacker is anonymous or authenticated: most drops needed a csaf read only to learn that.",
    },
}

with open(OUT, "w", encoding="utf-8") as f:
    yaml.safe_dump(doc, f, sort_keys=False, allow_unicode=True, width=1000)
print(len(items), "items")

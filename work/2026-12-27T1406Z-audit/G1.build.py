import yaml

RUN = "2026-12-27T1406Z-audit"
OUT = f"/home/user/ctipilot/work/{RUN}/findings.G1.yaml"


def c(text, kind, owner, url, passage):
    return {"text": text, "kind": kind, "owner": owner, "source_url": url, "passage": passage}


def s(url, publisher, date, role):
    return {"url": url, "publisher": publisher, "date": date, "role": role}


def ev(quote, who, url):
    return {"quote": quote, "attribution": who, "source_url": url}


items = []

# ---------------- 1 Webmin update ----------------
WM_CL = "https://webmin.com/changelog/webmin-2.690-and-usermin-2.590-released/"
WM_SEC = "https://webmin.com/security/"
WM_PL = "https://raw.githubusercontent.com/0x45dd/CVE-2026-156569/main/README.md"
WM_TAG = "https://github.com/webmin/webmin/releases/tag/2.690"
WM_CMP = "https://api.github.com/repos/webmin/webmin/compare/c65f8296891ad2b2fa740810a78359edcff68d40...2.690"
items.append({
    "title": "Webmin 2.690 ships a fix for the full-PAM-conversation login bypass (CVE-2026-156569); a lab had withheld its proof of concept until a fixed release",
    "sources": [
        s(WM_CL, "Webmin", "2026-12-25", "primary"),
        s(WM_TAG, "Webmin project (GitHub release)", "2026-12-26", "corroborating"),
        s(WM_SEC, "Webmin", "2026-11-16", "corroborating"),
        s(WM_PL, "Planck Defense and Aerospace", "2026-12-21", "corroborating"),
    ],
    "discovery_trace": "first seen at: spawn-brief drop re-check of Webmin CVE-2026-158983/159154 (reopen on a fix), URL https://webmin.com/security/ -> pivot: https://webmin.com/changelog/ and feed https://github.com/webmin/webmin/releases.atom -> primary: Webmin, URL " + WM_CL,
    "summary": "Webmin 2.690 and Usermin 2.590, dated 2026-12-25, fix failed PAM logins being accepted as another user when PAM conversation mode and PAM-only users were both enabled, the conditions of the unauthenticated bypass to root that the 2026-12-23 entry records as having no fixed release (T1190). The first patch commit named by the CVE-2026-156569 record is contained in the 2.690 tag (GitHub compare); Webmin's release note does not name the CVE. Planck Defense and Aerospace wrote that it would publish its working proof of concept as soon as a patched release existed; its README had not been updated when read on 2026-12-27, which makes publication likely (assessment). The same release fixes CVE-2026-158983 (sudo login combined with full PAM conversations or local authentication treats every user as sudo-capable, non-default), crafted links and forms running scripts on the login page so that a logged-in user who opens a link has attacker commands run as root, also in Usermin (T1189, T1204.001), and a root command path through SQL file execution for restricted users on MySQL clients without the sandbox flag. Neither CVE is in CISA KEV.",
    "claims": [
        c("Webmin 2.690 fixes failed PAM logins being accepted as another user when PAM conversation mode and PAM-only users are both enabled", "fact", "Webmin", WM_CL,
          "Fix failed PAM logins being accepted as another user when PAM conversation mode and PAM-only users were both enabled"),
        c("The upstream fix commit c65f8296 named by the CVE-2026-156569 record is contained in the 2.690 tag (GitHub compare: ahead, nothing behind)", "fact", "GitHub (webmin/webmin)", WM_CMP,
          '"status":"ahead","ahead_by":259,"behind_by":0'),
        c("Planck said it would release the full proof of concept as soon as a patched Webmin release is published", "claim", "Planck Defense and Aerospace", WM_PL,
          "THE FULL PROOF OF CONCEPT WILL BE RELEASED IN THIS REPOSITORY AS SOON AS A PATCHED WEBMIN RELEASE IS PUBLISHED."),
        c("Webmin before 2.690 treats all users as sudo-capable when sudo login is combined with full PAM conversations or local authentication (CVE-2026-158983)", "fact", "Webmin", WM_SEC,
          "If Webmin’s sudo login feature is enabled at the same time as full PAM conversations or local authentication, all users are incorrectly treated as sudo-capable!"),
        c("A logged-in Webmin user who opens a malicious link or page can have commands run as root; Usermin is affected too", "fact", "Webmin", WM_SEC,
          "Webmin users who open a malicious link or web page while logged in can have attacker-controlled commands run as root. Usermin is also affected."),
        c("A restricted user able to execute SQL files can run commands as root on MySQL clients without the sandbox flag", "fact", "Webmin", WM_SEC,
          "a restricted Webmin user who can execute SQL files and is not configured to run commands as a non-root user can use ! escapes in the SQL to run commands as root"),
    ],
    "evidence": [
        ev("Fix failed PAM logins being accepted as another user when PAM conversation mode and PAM-only users were both enabled", "Webmin", WM_CL),
        ev("THE FULL PROOF OF CONCEPT WILL BE RELEASED IN THIS REPOSITORY AS SOON AS A PATCHED WEBMIN RELEASE IS PUBLISHED.", "Planck Defense and Aerospace", WM_PL),
    ],
    "region_nexus": "global; Webmin administers Linux servers in the constituency's sector",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-156569", "CVE-2026-158983"],
    "techniques": ["T1190", "T1189", "T1204.001"],
    "affected_products": ["Webmin", "Usermin"],
    "entity_keys": ["product:webmin"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "HIGH",
    "novelty": "update-of:2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root",
    "extended_notes": "Entry change: the no-patch / no fixed release state and the Planck 'release withheld' sentence are now outdated; title, headline, action ('a release above 2.680') and cve_table fixed field need updating. The security page's 'prior to 2.690' block does not list CVE-2026-156569, so the fix rests on the release note plus the commit ancestry.",
    "cve_table": [
        {"cve": "CVE-2026-156569", "product": "Webmin", "cvss": "9.3", "cvss_version": "4.0", "kev": False, "exploited": "none reported (CISA SSVC none, 2026-12-21)", "affected": "through 2.680 with full PAM conversations and PAM-only users enabled", "fixed": "2.690 (release note describes the same condition; fix commit is in the tag)", "type": "auth-bypass", "vector": "network", "auth": "pre-auth", "source": "Webmin changelog; CNA VulnCheck"},
        {"cve": "CVE-2026-158983", "product": "Webmin", "cvss": "8.7", "cvss_version": "4.0", "kev": False, "exploited": "none reported (CISA SSVC none, 2026-12-24)", "affected": "through 2.680 with sudo login plus full PAM conversations or local authentication", "fixed": "2.690", "type": "authorization bypass to root", "vector": "network/local", "auth": "local user", "source": "Webmin security page; CNA VulnCheck"},
    ],
})

# ---------------- 2 Pexip ----------------
PX = "https://docs.pexip.com/admin/security_bulletins.htm"
PXB = "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5503"
items.append({
    "title": "Pexip Infinity: unauthenticated input-validation flaws may allow remote code execution on Conferencing Nodes (CVE-2026-156884, CVSS 9.8); fixed in 41.3 and 42.2",
    "sources": [s(PX, "Pexip", "2026-12-22", "primary"), s(PXB, "BSI CERT-Bund", "2026-12-22", "corroborating")],
    "discovery_trace": "first seen at: bsi-de, URL " + PXB + " -> primary: Pexip security bulletins, URL " + PX,
    "summary": "Pexip's December security bulletin lists CVE-2026-156884 (CVSS 3.1 9.8, AV:N/AC:L/PR:N/UI:N) and CVE-2026-138585 (9.0, AC:H, credited to Tom Van de Wiele): improper input validation lets a remote attacker cause a software abort and potentially execute code as an unprivileged user on a Conferencing Node (T1190). CVE-2026-138584 (8.6) is a denial of service in the signalling implementation. Pexip states no mitigation: upgrade to 42.2 or 41.3 (the two code-execution flaws affect all releases before 41.3, plus 42.0 and 42.1); the signalling denial of service is fixed only in 42.2. BSI published WID-SEC-2026-5503 (high) on 2026-12-22. Neither page reports exploitation, the CVE records were not yet published when checked, and none of the CVEs is in CISA KEV.",
    "claims": [
        c("Improper input validation may allow remote code execution as an unprivileged user on a Conferencing Node", "claim", "Pexip", PX,
          "potentially execute code remotely as an unprivileged user on a Pexip Infinity Conferencing Node"),
        c("CVE-2026-156884 is scored 9.8, network, no privileges, no user interaction", "fact", "Pexip", PX,
          "CVSS3.1 base score : 9.8 (AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H)"),
        c("The code-execution flaws affect all releases before 41.3 plus 42.0 and 42.1", "fact", "Pexip", PX, "All before 41.3, plus 42.0 and 42.1"),
        c("Fix: upgrade to 42.2 or 41.3", "fact", "Pexip", PX, "Resolution : Upgrade to Pexip Infinity v42.2 or v41.3"),
        c("Pexip lists no mitigation", "interim-mitigation", "Pexip", PX, "Mitigation : None"),
        c("CVE-2026-138584 is a signalling denial of service", "fact", "Pexip", PX,
          "Improper input validation in the signalling implementation allows a remote attacker to cause a denial of service through excessive resource consumption."),
        c("BSI rates the advisory high and says the flaws can be used for denial of service and potentially arbitrary code execution", "claim", "BSI", PXB,
          "Ein Angreifer kann mehrere Schwachstellen in Pexip Infinity ausnutzen, um einen Denial of Service Angriff durchzuführen und potenziell um beliebigen Programmcode auszuführen."),
    ],
    "evidence": [ev("potentially execute code remotely as an unprivileged user on a Pexip Infinity Conferencing Node", "Pexip", PX)],
    "region_nexus": "global; self-hosted video conferencing platform, no Swiss operator named in the sources",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-156884", "CVE-2026-138585", "CVE-2026-138584"],
    "techniques": ["T1190"],
    "affected_products": ["Pexip Infinity"],
    "entity_keys": [],
    "new_entities": [{"key": "product:pexip-infinity", "type": "product", "name": "Pexip Infinity", "aliases": ["Pexip"],
                      "summary": "Self-hosted video conferencing platform whose Conferencing Nodes Pexip's December 2026 bulletin covers (Pexip, 2026-12-22)."}],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "HIGH",
    "novelty": "new",
    "extended_notes": "Exposure read: Conferencing Nodes that accept signalling from untrusted networks; the bulletin does not name the signalling protocols for the code-execution flaws. BSI dates the bulletin 2026-12-22 (the Pexip table prints only 'December 2026'). The same bulletin's CVE-2026-145753 (8.3, legacy Webapp2 chat, low privileges) is not included here.",
    "cve_table": [
        {"cve": "CVE-2026-156884", "product": "Pexip Infinity", "cvss": "9.8", "cvss_version": "3.1", "kev": False, "exploited": "not reported by the pages read", "affected": "all before 41.3, plus 42.0 and 42.1", "fixed": "41.3; 42.2", "type": "input validation, DoS, potential RCE", "vector": "network", "auth": "pre-auth", "source": "Pexip security bulletin"},
        {"cve": "CVE-2026-138585", "product": "Pexip Infinity", "cvss": "9.0", "cvss_version": "3.1", "kev": False, "exploited": "not reported by the pages read", "affected": "all before 41.3, plus 42.0 and 42.1", "fixed": "41.3; 42.2", "type": "input validation, DoS, potential RCE", "vector": "network", "auth": "pre-auth", "source": "Pexip security bulletin"},
        {"cve": "CVE-2026-138584", "product": "Pexip Infinity", "cvss": "8.6", "cvss_version": "3.1", "kev": False, "exploited": "not reported by the pages read", "affected": "all before 42.2", "fixed": "42.2", "type": "denial of service", "vector": "network", "auth": "pre-auth", "source": "Pexip security bulletin"},
    ],
})

# ---------------- 3 Hitachi ----------------
HI = "https://www.hitachi.com/products/it/software/security/info/vuls/hitachi-sec-2026-1151/index.html"
items.append({
    "title": "Hitachi Replication Manager: nine flaws reachable without a login, six of them CVSS 9.8 including OS command injection and missing authentication; 9.0.3-00 named as fix",
    "sources": [s(HI, "Hitachi", "2026-12-22", "primary")],
    "discovery_trace": "first seen at: enisa-euvd window (slice), Hitachi batch of 8 rows -> primary: Hitachi security information hitachi-sec-2026-1151, URL " + HI,
    "summary": "Hitachi's hitachi-sec-2026-1151 (2026-12-22) lists nine flaws in Replication Manager, the storage replication management product, all scored with no privileges required: path traversal (CVE-2026-140449 7.5, CVE-2026-140450 9.8), external control of file name (CVE-2026-140451 9.1, CVE-2026-140452 9.4, CVE-2026-140453 9.8), OS command injection (CVE-2026-140454), stack and heap overflows (CVE-2026-140455, CVE-2026-140456) and missing authentication for a critical function (CVE-2026-140457), the last four at 9.8 (T1190). Affected are the listed 7.x, 8.x and 9.0.0-00 to 9.0.2-00 releases on Windows. Hitachi gives 9.0.3-00 under a table section labelled 'Scheduled version', while the CVE records say fixed in 9.0.3-00, so confirm availability with Hitachi support. The page reports no exploitation and none of the nine is in CISA KEV.",
    "claims": [
        c("Replication Manager has an OS command injection flaw (CVE-2026-140454)", "fact", "Hitachi", HI,
          "CVE-2026-140454: Improper Neutralization of Special Elements used in an OS Command Vulnerability in Hitachi Replication Manager"),
        c("It has a missing-authentication flaw for a critical function (CVE-2026-140457)", "fact", "Hitachi", HI,
          "CVE-2026-140457: Missing Authentication for Critical Functionality Vulnerability in Hitachi Replication Manager"),
        c("The critical flaws are scored 9.8 with no privileges and no user interaction", "fact", "Hitachi", HI,
          "Base Score: 9.8 (Critical) (CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H)"),
        c("Hitachi labels the fixed version column 'Scheduled version'", "fact", "Hitachi", HI, "Gives the fixed version scheduled to be released."),
        c("The version Hitachi names is 9.0.3-00 (Windows)", "fact", "Hitachi", HI, "9.0.3-00"),
    ],
    "evidence": [ev("CVE-2026-140454: Improper Neutralization of Special Elements used in an OS Command Vulnerability in Hitachi Replication Manager", "Hitachi", HI)],
    "region_nexus": "global; storage replication management on Windows, no Swiss operator named",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": [f"CVE-2026-1404{n}" for n in (49, 50, 51, 52, 53, 54, 55, 56, 57)],
    "techniques": ["T1190"],
    "affected_products": ["Hitachi Replication Manager"],
    "entity_keys": [],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "HIGH",
    "novelty": "new",
    "borderline": True,
    "borderline_reason": "management product with unauthenticated code execution, no exploitation and no known public PoC; deployment in the constituency not established. Reopen on exploitation or a PoC if not published.",
    "cve_table": [
        {"cve": f"CVE-2026-{n}", "product": "Hitachi Replication Manager", "cvss": sc, "cvss_version": "3.1", "kev": False, "exploited": "none reported (CISA SSVC none, 2026-12-22)", "affected": "before 9.0.3-00 (7.x to 9.0.2-00, Windows)", "fixed": "9.0.3-00", "type": t, "vector": "network", "auth": "pre-auth", "source": "Hitachi hitachi-sec-2026-1151"}
        for n, sc, t in [
            (140449, "7.5", "path traversal"), (140450, "9.8", "path traversal"), (140451, "9.1", "external control of file name"),
            (140452, "9.4", "external control of file name"), (140453, "9.8", "external control of file name"), (140454, "9.8", "OS command injection"),
            (140455, "9.8", "stack buffer overflow"), (140456, "9.8", "heap buffer overflow"), (140457, "9.8", "missing authentication")]
    ],
})

# ---------------- 4 Axigen ----------------
AX = "https://www.axigen.com/knowledgebase/Axigen-Mail-Server-Weak-Random-Number-Generator-Vulnerability-in-Security-Tokens-CVE-2026-157298-_422.html"
AXV = "https://www.vulncheck.com/advisories/axigen-mail-server-before-10.6.43-and-10.7.6-predictable-security-tokens-via-weak-prng"
items.append({
    "title": "Axigen Mail Server: predictable password recovery tokens allow unauthenticated account takeover (CVE-2026-157298), fixed in 10.6.43 and 10.7.6",
    "sources": [s(AX, "Axigen", "2026-12-16", "primary"), s(AXV, "VulnCheck", "2026-12-22", "corroborating")],
    "discovery_trace": "first seen at: enisa-euvd window (slice), EUVD-2026-164562 -> pivot: CVE record reference https://www.axigen.com/kb/show/422 -> primary: Axigen knowledge base, URL " + AX + " -> VulnCheck, URL " + AXV,
    "summary": "Axigen says some security tokens, including the account password recovery token, came from a weak pseudo-random generator whose output was exposed to unauthenticated clients, so a remote attacker may predict future tokens and take over accounts that have a password recovery method configured (T1190). Affected are 10.4.x and 10.5.x (move to a fixed 10.6 or 10.7), 10.6.x up to 10.6.42 and 10.7.0 to 10.7.5; fixed in 10.6.43 and 10.7.6. CVSS 4.0 9.1 (AC:H, AT:P), 3.1 7.4; CISA rates exploitation none and the CVE is not in CISA KEV. Axigen's page was updated on 2026-12-22.",
    "claims": [
        c("A remote unauthenticated attacker may predict security tokens", "claim", "Axigen", AX,
          "A vulnerability in Axigen Mail Server may allow a remote, unauthenticated attacker to predict security tokens"),
        c("The tokens include the password recovery token, leading to takeover of accounts with a recovery method configured", "fact", "Axigen", AX,
          "These tokens include the account password recovery token, which can lead to the takeover of an account that has a password recovery method configured."),
        c("10.4.x and 10.5.x need an update to a fixed 10.6 or 10.7 release", "fact", "Axigen", AX, "Axigen 10.4.x and 10.5.x; update to a fixed 10.6 or 10.7 version"),
        c("Account takeover requires a configured password recovery method", "exposure", "Axigen", AX,
          "Account takeover requires the target account to have a password recovery method configured."),
        c("Attackers observe exposed generator output to predict future recovery tokens", "claim", "VulnCheck", AXV,
          "Remote unauthenticated attackers can observe the exposed output to predict future password recovery tokens and take over accounts with a recovery method configured."),
    ],
    "evidence": [ev("A vulnerability in Axigen Mail Server may allow a remote, unauthenticated attacker to predict security tokens", "Axigen", AX)],
    "region_nexus": "global; self-hosted mail server, no Swiss operator named",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-157298"],
    "techniques": ["T1190"],
    "affected_products": ["Axigen Mail Server"],
    "entity_keys": [],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "MULTI-SOURCE",
    "confidence": "HIGH",
    "novelty": "new",
    "borderline": True,
    "borderline_reason": "unauthenticated takeover of mail accounts but high attack complexity and a required recovery method; no exploitation; product not known in the constituency. Reopen on exploitation or a public PoC.",
    "cve_table": [
        {"cve": "CVE-2026-157298", "product": "Axigen Mail Server", "cvss": "9.1", "cvss_version": "4.0", "kev": False, "exploited": "none reported (CISA SSVC none)", "affected": "10.4.x, 10.5.x, 10.6.x up to 10.6.42, 10.7.0 to 10.7.5", "fixed": "10.6.43; 10.7.6 (10.4.x/10.5.x: move to fixed 10.6 or 10.7)", "type": "weak PRNG, account takeover", "vector": "network", "auth": "pre-auth", "source": "Axigen knowledge base; CNA VulnCheck"},
    ],
})

# ---------------- 5 HPE iLO ----------------
H7 = "https://support.hpe.com/hpesc/public/api/document/hpesbhf05210en_us"
H6 = "https://support.hpe.com/hpesc/public/api/document/hpesbhf05205en_us"
HB = "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5453"
items.append({
    "title": "HPE iLO authentication bypass CVE-2026-155706 (CVSS 9.0): iLO 7 fixed in 1.27, iLO 6 1.80 and iLO 5 3.23 (older generations only with IPMI over LAN enabled)",
    "sources": [s(H7, "Hewlett Packard Enterprise", "2026-12-18", "primary"), s(H6, "Hewlett Packard Enterprise", "2026-12-18", "primary"), s(HB, "BSI CERT-Bund", "2026-12-20", "corroborating")],
    "discovery_trace": "first seen at: bsi-de, URL " + HB + " -> primary: HPE bulletins HPESBHF05210 and HPESBHF05205 through the HPE document API, URLs " + H7 + " and " + H6,
    "summary": "HPE's bulletins HPESBHF05210 (iLO 7) and HPESBHF05205 (iLO 5 and iLO 6, using IPMI), dated 2026-12-18, fix CVE-2026-155706, an authentication bypass in the server management controller scored 9.0 (AV:N/AC:H/PR:N/UI:N/S:C). On iLO 7 it affects versions 1.19.00 to 1.25.02 and is fixed in 1.27; the iLO 7 bulletin also lists further authentication bypass, code execution and denial of service flaws (several local or requiring high privileges) and says some can be chained. On iLO 5 and 6 the flaw is in the IPMI path: fixed in iLO 6 1.80 and iLO 5 3.23, and IPMI is disabled by default (T1190 where the interface is reachable). HPE credits Dominique Bongard of Google Cloud and says it is not aware of exploitation of the iLO 7 flaws; the CVE is not in CISA KEV.",
    "claims": [
        c("CVE-2026-155706 is an authentication bypass in iLO 7", "fact", "HPE", H7, "CVE-2026-155706 - Authentication bypass - iLO 7 v1.19.00 - v1.25.02 and earlier"),
        c("CVE-2026-155706 is scored 9.0 with network vector and no privileges", "fact", "HPE", H7, "CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:C/C:H/I:H/A:H 9.0"),
        c("iLO 7 is fixed in version 1.27 or later", "fact", "HPE", H7, "HPE Integrated Lights-Out 7 (iLO 7) Version 1.27 or later"),
        c("HPE is not aware of exploitation of the iLO 7 flaws", "claim", "HPE", H7, "HPE is not aware of any known exploitation of these vulnerabilities in the wild at the time of publication."),
        c("iLO 6 is fixed in 1.80 or later", "fact", "HPE", H6, "HPE Integrated Lights-Out 6 (iLO 6) Version 1.80 or later"),
        c("iLO 5 is fixed in 3.23 or later", "fact", "HPE", H6, "HPE Integrated Lights-Out 5 (iLO 5) Version 3.23 or later"),
        c("On iLO 5 and 6 IPMI is disabled by default", "exposure", "HPE", H6, "Note that IPMI is disabled by default in iLO"),
        c("BSI published a high-severity advisory for the iLO flaws", "claim", "BSI", HB,
          "Ein Angreifer kann mehrere Schwachstellen in HPE Integrated Lights-Out ausnutzen, um beliebigen Programmcode auszuführen"),
    ],
    "evidence": [ev("HPE is not aware of any known exploitation of these vulnerabilities in the wild at the time of publication.", "HPE", H7)],
    "region_nexus": "global; HPE server management controllers are data-centre equipment, no Swiss operator named",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-155706"],
    "techniques": ["T1190"],
    "affected_products": ["HPE iLO 5", "HPE iLO 6", "HPE iLO 7"],
    "entity_keys": ["product:hpe-ilo"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "HIGH",
    "novelty": "new",
    "borderline": True,
    "borderline_reason": "BMC authentication bypass is a high-value target, but AC:H, no exploitation reported, vendor release 2026-12-18 predates the window (BSI published 12-20). Reopen on exploitation or a public PoC.",
    "extended_notes": "Cite pages: the human-facing docDisplay pages for these bulletins are JavaScript shells; the document API URLs are what was read. Hardening: keep iLO on a management network, leave IPMI over LAN disabled.",
    "cve_table": [
        {"cve": "CVE-2026-155706", "product": "HPE iLO 7", "cvss": "9.0", "cvss_version": "3.1", "kev": False, "exploited": "HPE not aware (iLO 7 bulletin)", "affected": "1.19.00 to 1.25.02", "fixed": "1.27", "type": "auth-bypass", "vector": "network", "auth": "pre-auth", "source": "HPE HPESBHF05210"},
        {"cve": "CVE-2026-155706", "product": "HPE iLO 5 / iLO 6 (IPMI)", "cvss": "9.0", "cvss_version": "3.1", "kev": False, "exploited": "not stated", "affected": "iLO 6 before 1.80, iLO 5 before 3.23, IPMI enabled", "fixed": "iLO 6 1.80; iLO 5 3.23", "type": "auth-bypass", "vector": "network", "auth": "pre-auth", "source": "HPE HPESBHF05205"},
    ],
})

# ---------------- 6 OpenWrt uhttpd ----------------
OW = "https://github.com/openwrt/uhttpd/security/advisories/GHSA-788h-w5m4-j5xv"
OWA = "https://openwall.com/lists/oss-security/2026/12/21/1"
items.append({
    "title": "OpenWrt uhttpd: unauthenticated heap corruption in the ubus list method can give root on any reachable LuCI interface (no CVE, fixed in 25.12.7)",
    "sources": [s(OW, "OpenWrt project (GitHub advisory)", "2026-12-13", "primary"), s(OWA, "OpenWrt announcement via oss-security", "2026-12-21", "corroborating")],
    "discovery_trace": "first seen at: spawn-brief drop re-check (OpenWrt uhttpd release of 2026-12-22/23), pivot: oss-security, URL " + OWA + " -> primary: OpenWrt advisory, URL " + OW,
    "summary": "OpenWrt's advisory GHSA-788h-w5m4-j5xv (critical 9.8, no CVE assigned) says the ubus JSON-RPC endpoint /ubus of uhttpd, which LuCI uses, answers its list method without authentication and a crafted request corrupts the heap (T1190); the reporter demonstrated commands as root on OpenWrt 25.12.6 (armsr/armv8). All releases shipping uhttpd-mod-ubus are affected; the fix is in 25.12.7 (released 2026-12-21) and snapshots since 2026-11-06. The default firewall blocks access from the WAN, so an attacker needs the LAN or another network allowed to reach the web interface. Interim measures the project names: restrict the listener or firewall it, disable uhttpd, or remove ubus_prefix (which breaks LuCI).",
    "claims": [
        c("The ubus list method answers without authentication and a crafted request corrupts the heap", "fact", "OpenWrt", OW,
          "answers the `list` method without authentication"),
        c("The reporter demonstrated commands as root on OpenWrt 25.12.6 (armsr/armv8)", "claim", "OpenWrt (reporter's demonstration)", OW,
          "The reporter demonstrated running arbitrary commands as root on OpenWrt 25.12.6 (armsr/armv8)."),
        c("Default firewall configuration blocks WAN access, so LAN or an allowed network is needed", "exposure", "OpenWrt", OW,
          "The default OpenWrt firewall configuration blocks access to uhttpd from the WAN, so with default settings the attacker needs access to the LAN or to another network that is allowed to reach the web interface."),
        c("All releases shipping uhttpd-mod-ubus are affected", "fact", "OpenWrt", OW, "so all OpenWrt releases that ship uhttpd-mod-ubus are affected."),
        c("Fixed in OpenWrt 25.12.7 and later and in snapshots since 2026-11-06", "fact", "OpenWrt", OW,
          "It is fixed in OpenWrt 25.12.7 and later, and in snapshot builds since November 6th 2026."),
        c("Removing ubus_prefix disables /ubus but LuCI stops working", "interim-mitigation", "OpenWrt", OW,
          "Removing the `ubus_prefix` option from `/etc/config/uhttpd` disables the `/ubus` endpoint, but LuCI does not work without it."),
        c("OpenWrt's 25.12.7 announcement says anyone who can reach the web interface can run commands as root without authentication", "fact", "OpenWrt", OWA,
          "allows anyone who can reach the web interface to run commands as root without"),
    ],
    "evidence": [ev("The reporter demonstrated running arbitrary commands as root on OpenWrt 25.12.6 (armsr/armv8).", "OpenWrt", OW)],
    "region_nexus": "global; OpenWrt runs on routers and gateway appliances, no Swiss operator named",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": [],
    "techniques": ["T1190"],
    "affected_products": ["OpenWrt", "uhttpd"],
    "entity_keys": ["product:openwrt"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "MULTI-SOURCE",
    "confidence": "HIGH",
    "novelty": "new",
    "borderline": True,
    "borderline_reason": "single flaw gives an unauthenticated network attacker root on a gateway product but only from the LAN by default, no exploitation. Reopen on exploitation or a public exploit.",
    "extended_notes": "The 2026-12-23T0355Z fire dropped this release in a group drop with four unrelated ones; it named no reason specific to this flaw.",
})

# ---------------- 7 LemonLDAP ----------------
LL = "https://www.openwall.com/lists/oss-security/2026/12/24/5"
items.append({
    "title": "LemonLDAP::NG (SSO portal): unsigned SAML responses accepted from federation-metadata IdPs and predictable one-time tokens in default storage (14 portal CVEs, fixed 2.16.11, 2.21.7, 2.24.0)",
    "sources": [s(LL, "CPAN Security Group (oss-security)", "2026-12-23", "primary")],
    "discovery_trace": "first seen at: spawn-brief drop re-check (LemonLDAP::NG, reopen on a default-configuration path), pivot: oss-security day index https://www.openwall.com/lists/oss-security/2026/12/24/ -> primary: CPAN Security Group announcement, URL " + LL,
    "summary": "The CPAN Security Group (2026-12-23) announces 14 CVEs in Lemonldap::NG::Portal. CVE-2026-156971: identity providers loaded from federation metadata without a matching template, or declared without the option outside the Manager, have no message signature check, so an unauthenticated attacker can post a forged unsigned SAML response and log in as any user (from 2.0.16; T1190). CVE-2026-156975, in the default token storage setting (tokenUseGlobalStorage=0): one-time tokens are a timestamp plus 16 random bits and hold in-progress logins, so where a second factor is mandatory an attacker who guesses the token of a registering user enrols their own device (T1098.005); workaround is tokenUseGlobalStorage=1. Other flaws are option-dependent (password change only with portalRequireOldPassword disabled, Slave-module secret regex bypass). Fixed in 2.16.11, 2.21.7 and 2.24.0. No exploitation is reported.",
    "claims": [
        c("Unsigned SAML responses from federation-metadata IdPs without a matching template are accepted", "fact", "CPAN Security Group", LL,
          "before 2.21.7, from 2.22.0 before 2.24.0 for Perl accept unsigned SAML\nresponses from Identity Providers loaded from federation metadata\nwithout a matching template."),
        c("An unauthenticated attacker can log in as any user by posting a forged unsigned response", "fact", "CPAN Security Group", LL,
          "An unauthenticated attacker can post a forged, unsigned response and\nlog in as any user."),
        c("The CVE-2026-156971 workaround is a federation template with 'Check SSO message signature' enabled", "interim-mitigation", "CPAN Security Group", LL,
          "For deployments that cannot upgrade, declare a federation template with\n\"Check SSO message signature\" enabled."),
        c("In the default storage setting a token is a timestamp followed by a 16-bit random number", "fact", "CPAN Security Group", LL,
          "With tokenUseGlobalStorage at its default of 0, a token identifier is a\ntimestamp in seconds followed by a number between 0 and 65535."),
        c("With a mandatory second factor, a guessed registration token lets the attacker register their own device", "fact", "CPAN Security Group", LL,
          "When a\nsecond factor is mandatory, guessing the token of a user who is\nregistering one lets the attacker register their own device for that\nuser."),
        c("Workaround for the token flaw: tokenUseGlobalStorage=1", "interim-mitigation", "CPAN Security Group", LL,
          "For deployments that cannot upgrade, set tokenUseGlobalStorage to 1."),
        c("Fixed releases are 2.16.11, 2.21.7 and 2.24.0", "fact", "CPAN Security Group", LL,
          "Upgrade to Lemonldap-NG-Portal 2.16.11, 2.21.7 or 2.24.0 or later."),
    ],
    "evidence": [ev("An unauthenticated attacker can post a forged, unsigned response and\nlog in as any user.", "CPAN Security Group", LL)],
    "region_nexus": "global; LemonLDAP::NG is an SSO portal used by public-sector organisations, no Swiss operator named",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-156971", "CVE-2026-156975", "CVE-2026-135672"],
    "techniques": ["T1190", "T1606.002", "T1098.005"],
    "affected_products": ["LemonLDAP::NG"],
    "entity_keys": [],
    "new_entities": [{"key": "product:lemonldap-ng", "type": "product", "name": "LemonLDAP::NG", "aliases": ["Lemonldap-NG-Portal"],
                      "summary": "Open-source web SSO and access management portal with SAML, OpenID Connect and second-factor support (CPAN Security Group, 2026-12-23)."}],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "HIGH",
    "novelty": "new",
    "borderline": True,
    "borderline_reason": "identity provider with an unauthenticated any-user login path (configuration dependent) and a default-configuration token weakness; no exploitation; the 2026-12-24 drop's reopen condition 'a default-configuration path' is met by CVE-2026-156975.",
    "cve_table": [
        {"cve": "CVE-2026-156971", "product": "Lemonldap::NG::Portal", "cvss": "none assigned", "cvss_version": "", "kev": False, "exploited": "none reported", "affected": "2.0.16 before 2.16.11; 2.17.0 before 2.21.7; 2.22.0 before 2.24.0", "fixed": "2.16.11; 2.21.7; 2.24.0", "type": "signature verification", "vector": "network", "auth": "pre-auth", "source": "CPAN Security Group"},
        {"cve": "CVE-2026-156975", "product": "Lemonldap::NG::Portal", "cvss": "none assigned", "cvss_version": "", "kev": False, "exploited": "none reported", "affected": "2.0.0 before 2.16.11; 2.17.0 before 2.21.7; 2.22.0 before 2.24.0", "fixed": "2.16.11; 2.21.7; 2.24.0", "type": "predictable token", "vector": "network", "auth": "pre-auth", "source": "CPAN Security Group"},
        {"cve": "CVE-2026-135672", "product": "Lemonldap::NG::Portal", "cvss": "none assigned", "cvss_version": "", "kev": False, "exploited": "none reported", "affected": "2.0.0 before 2.16.11; 2.17.0 before 2.21.7; 2.22.0 before 2.24.0", "fixed": "2.16.11; 2.21.7; 2.24.0", "type": "2FA bypass by token replay (non-default register level)", "vector": "network", "auth": "authenticated first factor", "source": "CPAN Security Group"},
    ],
})

# ---------------- 8 facileManager ----------------
FM1 = "https://github.com/facileManager/facileManager/security/advisories/GHSA-5v84-fh5m-7446"
FM2 = "https://github.com/facileManager/facileManager/security/advisories/GHSA-5qxh-hgqp-268p"
items.append({
    "title": "facileManager (DNS/firewall management): unauthenticated SSH private key disclosure giving root on managed servers and unauthenticated SQL injection (CVE-2026-159152, CVE-2026-159443), fixed in 6.0.11",
    "sources": [s(FM1, "facileManager project", "2026-12-20", "primary"), s(FM2, "facileManager project", "2026-12-20", "primary")],
    "discovery_trace": "first seen at: enisa-euvd window (slice), EUVD-2026-166421/166696 -> primary: project advisories, URLs " + FM1 + " and " + FM2,
    "summary": "facileManager's advisories of 2026-12-20 say a client-installer branch of admin-servers.php runs before any session check and relies on an installation-wide constant account key, so an anonymous attacker can download the SSH private key and log in as the fm user on every SSH-managed server and become root (T1552.004, T1210); the same entry point accepts SQL in parameter names (T1190). Versions up to 6.0.10 are affected; fixed in 6.0.11. Exposure: a reachable web UI, and for the key disclosure the documented SSH update method. CVE ids (CNA VulnCheck, 10.0) were published on 2026-12-23 and 2026-12-24; no exploitation is reported and neither is in CISA KEV.",
    "claims": [
        c("A client-installer branch runs before any session check", "fact", "facileManager project", FM1,
          "runs before any session check"),
        c("An anonymous attacker can download the private key, log in over SSH on every SSH-managed server and become root", "claim", "facileManager project", FM1,
          "An anonymous attacker can therefore download the private key, log in over SSH as fm\\_user on every SSH-managed server, and become root."),
        c("admin-servers.php is reachable without a session (SQL injection entry point)", "fact", "facileManager project", FM2,
          "is reachable without a session"),
        c("facileManager 6.0.11 patches the flaw; versions up to 6.0.10 are affected", "fact", "facileManager project", FM1,
          "affected <= 6.0.10 · patched 6.0.11"),
    ],
    "evidence": [ev("An anonymous attacker can therefore download the private key, log in over SSH as fm\\_user on every SSH-managed server, and become root.", "facileManager project", FM1)],
    "region_nexus": "global; open-source DNS, firewall and DHCP management, no Swiss operator named",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-159152", "CVE-2026-159443"],
    "techniques": ["T1190", "T1552.004", "T1210"],
    "affected_products": ["facileManager"],
    "entity_keys": [],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "MEDIUM",
    "novelty": "new",
    "borderline": True,
    "borderline_reason": "management product with unauthenticated root on managed servers, but niche and no exploitation; relevance to the constituency doubtful. Reopen on exploitation or a Swiss operator.",
    "cve_table": [
        {"cve": "CVE-2026-159152", "product": "facileManager", "cvss": "10.0", "cvss_version": "4.0", "kev": False, "exploited": "none reported", "affected": "before 6.0.11", "fixed": "6.0.11", "type": "missing authentication, SSH key disclosure", "vector": "network", "auth": "pre-auth", "source": "facileManager advisory; CNA VulnCheck"},
        {"cve": "CVE-2026-159443", "product": "facileManager", "cvss": "10.0", "cvss_version": "4.0", "kev": False, "exploited": "none reported", "affected": "before 6.0.11", "fixed": "6.0.11", "type": "SQL injection", "vector": "network", "auth": "pre-auth", "source": "facileManager advisory; CNA VulnCheck"},
    ],
})

# ---------------- 9 Perforce ----------------
PF = "https://raw.githubusercontent.com/perforce/helix-authentication-service/master/RELNOTES.txt"
PFC = "https://www.cve.org/CVERecord?id=CVE-2026-149110"
items.append({
    "title": "Perforce Helix Authentication Service (SAML identity provider): public sample signing key in the default configuration, CVE-2026-149110 (CVSS 9.3), fixed in 2026.2",
    "sources": [s(PF, "Perforce (P4AS release notes)", "2026-12-17", "primary"), s(PFC, "CVE record (fix data)", "2026-12-22", "corroborating")],
    "discovery_trace": "first seen at: enisa-euvd window (slice), EUVD-2026-164903 -> vendor portal page unreadable (JavaScript shell) -> primary: Perforce release notes in the project repository, URL " + PF,
    "summary": "Perforce's release notes for Helix Authentication Service (now P4 Authentication Service) 2026.2 say the sample certificates and keys shipped in certs/ are public, that the service now logs an error at startup when a configured certificate or key is a sample and will not act as a SAML identity provider with a sample key, and that existing installations should replace the samples. CVE-2026-149110 (CVSS 4.0 9.3, published 2026-12-22) is scored against this; the CVE record states fixed in 2026.2 for releases 2021.2 to 2026.1. Assessment: a deployment that still signs SAML with a shipped sample key lets anyone holding that public key forge assertions accepted by every relying application (T1606.002). No exploitation is reported and the CVE is not in CISA KEV.",
    "claims": [
        c("The shipped sample keys are public", "fact", "Perforce", PF, "The sample certificates and keys in the certs/ directory are for\n    development only; their private keys are public."),
        c("2026.2 refuses to act as a SAML identity provider with a sample key", "fact", "Perforce", PF,
          "and will not act as a SAML\n    identity provider with a sample key (HAS-754)"),
        c("Existing installations should replace the sample certificates", "post-compromise-check", "Perforce", PF, "existing installations\n    should replace the samples, for example with bin/certgen.js."),
    ],
    "evidence": [ev("The sample certificates and keys in the certs/ directory are for\n    development only; their private keys are public.", "Perforce", PF)],
    "region_nexus": "global; used with Perforce version control, no Swiss operator named",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-149110"],
    "techniques": ["T1606.002"],
    "affected_products": ["Perforce Helix Authentication Service"],
    "entity_keys": [],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "MEDIUM",
    "novelty": "new",
    "borderline": True,
    "borderline_reason": "identity product with forgeable SAML assertions, but only deployments that kept the sample key, a niche developer product, and the vendor advisory page could not be read (release notes and CVE fix data only). Reopen on a readable Perforce advisory or exploitation.",
    "cve_table": [
        {"cve": "CVE-2026-149110", "product": "Perforce Helix Authentication Service", "cvss": "9.3", "cvss_version": "4.0", "kev": False, "exploited": "none reported (CISA SSVC none, 2026-12-22)", "affected": "2021.2 to 2026.1 (CVE record)", "fixed": "2026.2", "type": "default signing key, SAML forgery", "vector": "network", "auth": "pre-auth", "source": "CNA Perforce CVE record; Perforce release notes"},
    ],
})


def ledger(rid, tier, attempted, transport, horizon, n, returned, note=None):
    row = {"id": rid, "tier": tier, "attempted": attempted, "transport": transport, "horizon_hours": horizon,
           "in_horizon_items": n, "returned": returned}
    if note:
        row["note"] = note
    return row


ledger_rows = [
    ledger("advisories-ncsc-nl", "essential", True, "probe", 168, 6, 0, "probe quiet; all cited or triaged"),
    ledger("anssi-fr", "essential", True, "probe", 168, 9, 0, "probe quiet"),
    ledger("bsi-de", "essential", True, "probe+bsi-csaf", 168, 113, 2, "Pexip, HPE iLO returned; ModSecurity 3.0.19 held at the 12-23 drop (claim released: no exploitation, no bypass tool); 7-Zip, Dell DPA, Kubernetes, OpenShift ESO, DrayTek, ILIAS drops: authenticated, local or old"),
    ledger("cert-eu", "essential", True, "probe", 168, 1, 0, "probe quiet"),
    ledger("cisa-advisories", "essential", True, "probe+cisa csaf-recent", 168, 2, 0, "ICS newest 2026-12-23 revision only"),
    ledger("cisa-kev", "essential", True, "bridge:cisa-kev", 168, 6, 0, "six additions since 2026-12-19, all covered; none of the returned CVEs is in KEV"),
    ledger("enisa-euvd", "essential", True, "slice window+cve-record", 168, 272, 2, "Hitachi RM, Axigen, facileManager, Perforce HAS returned (facileManager and Perforce counted here); scheduled releases: Adobe 2026-12-22 (APSB26-240 43 CVEs, APSB26-199/200/193): the three 9.9 CVEs are PR:L, only unauthenticated one is SSRF CVE-2026-71358 8.6, Adobe not aware of exploitation -> drop; Apple covered. Drops: Lucee (2023 fix), Roller (advisory 12-02), Syncope (admin/authenticated), Argo CD (auth), Gravitee, Komodo, Nexus, Camunda, NVIDIA Dynamo, Milvus, Open WebUI, Sitejet (vendor fix upstream, 12-17), XONA (needs WireGuard foothold), Dell DSU (pre-window), NPMplus (July advisory), WGDashboard (race, AC:H), Bricksforge (plugin, no exploitation seen), convex-auth and similar libraries"),
    ledger("ncsc-ch-security-hub", "essential", True, "probe", 168, 5, 0, "probe quiet"),
    ledger("ncsc-uk", "essential", True, "probe", 168, 0, 0, "newest item 2026-12-16"),
    ledger("fortinet-psirt", "essential", True, "probe", 168, 0, 0, "newest item 2026-12-14"),
    ledger("msrc-update-guide", "essential", True, "probe", 168, 1, 0, "probe quiet"),
    ledger("paloalto-psirt", "essential", True, "probe", 168, 3, 0, "probe quiet"),
    ledger("watchtowr-intelligence", "essential", True, "probe", 168, 0, 0, "newest item 2026-12-17"),
    ledger("hadrian-labs", "standard", True, "probe", 168, 1, 0, "lastmod re-save only"),
    ledger("socket-dev-blog", "standard", True, "probe", 168, 4, 0, "AI-agent exploitation study: research, no action"),
    ledger("ibm-support-security-bulletins", "standard", True, "probe+cve-record", 168, 25, 0, "ContextForge MCP Gateway and API Connect: max 8.5, unauthenticated ones AC:H or UI; regular patch cycle"),
    ledger("bishopfox-blog", "standard", True, "probe", 168, 1, 0, "prompt-injection opinion piece"),
    ledger("veeam-kb-security", "standard", True, "probe", 168, 8, 0, "KB4372 build numbers"),
    ledger("oss-security", "standard", True, "probe+openwall day indexes 12-20..12-27", 168, 15, 2, "OpenWrt, LemonLDAP returned (Webmin update found through its own site). Drops: Apache Traffic Server 9.2.17/10.2.2 (smuggling and ACL fail-open, 10.0 only on a non-default 10.2.x setting; no exploitation; no constituency use), APISIX Ingress CVE-2026-156462 (needs cluster network, AV:A), CVE-2026-156463 (authenticated), Artemis (DoS class), rsyslog TLS peer match, CouchDB (mostly authenticated), Syncope, wolfSSL (held at 12-26 drop), Samba 12-17 releases carried by 2026-12-20 entry, anacron thread covered"),
    ledger("ubuntu-usn", "standard", True, "probe+listing", 168, 10, 0, "older days swept by earlier fires; kernel rows carried by store entries"),
    ledger("debian-security-tracker", "standard", True, "probe+extract", 168, 11, 0, "DSA-6724 symfony (upstream advisories about 2026-12-16, pre-window), DSA-6725 fastnetmon (DoS-class, no fix), DSA-6726 davical: regular patch cycle"),
    ledger("proxmox-psa", "standard", True, "extract", 168, 4, 0, "12-22 PSAs: PSA-2026-00140 carried by 2026-12-23 entry; PSA-2026-00143 (PBS unauthenticated DoS) regular patch cycle"),
    {"id": "revision-watch", "attempted": True, "in_horizon_items": 9, "returned": 0, "note": "hol.org (CVE-2026-126124): aggregator FAQ, no new fact; previdian (PaperCut): attempts 56->366 and IPs 4->15 plus IOCs, entry already says attempts since 12-18 with no proof of success; ubuntu (CVE-2026-99362): adds linux-gcp-5.15 20.04 Pro fix 5.15.0-1128.138~20.04.1 and linux-nvidia WIP rows, entry action 'install your distribution kernel; some flavours still vulnerable' and 'other distribution kernels per vendor' holds; evidian: csrf token; Xerox (3 PDFs) and NCSC-IE DrayTek: identical -11-line removal, no added lines, reads as text-extraction artefact (inference); Grafana re-render and unreadable n-able, Drupal, upwind, w3 pages: entries already carry their exploitation and fix state"},
]

doc = {
    "domain": "G1",
    "run_id": RUN,
    "model": "Sonnet 5.6",
    "model_id": "claude-sonnet-5-6",
    "started_at": "2026-12-27T14:22:47Z",
    "ended_at": "",
    "duration_seconds": 0,
    "self_telemetry": {"webfetch_calls": 4, "websearch_calls": 15, "bridge_fetches": 130},
    "items": items,
    "watchlist_sweep": {"duty": "products", "products_checked": 0, "suppliers_checked": 0, "hits": 0, "note": "product watchlist is empty"},
    "candidate_sources": [],
    "coverage_gaps": [
        {"source_id": "drop-recheck", "reason": "no new fact this run, drops hold: LiteLLM December GHSAs (no KEV, no exploitation found), ConnectWise R1Soft CVE-2026-155756, Xen Orchestra CVE-2026-91974..91976, XWiki CVE-2026-152679, Node.js CVE-2026-143945 (crash reproduction only), Apinizer CVE-2026-160189..160191 (no PoC or exploitation found), ModSecurity 3.0.19, Trend Micro Apex One (local flaws; only CVE-2026-147596 is network-adjacent and needs an enabled support feature), Ubiquiti (authenticated), Nextcloud 2FA (needs credentials), Axios (library). OpenWrt uhttpd and LemonLDAP are returned as items, Webmin as an update"},
        {"source_id": "unswept-stretch", "reason": "2026-12-27T03:55Z to 14:06Z: nothing clears critical/high on its own; PaperCut previdian counts and the Ubuntu CVE-2026-99362 'Last updated 27 December' rows are in revision-watch, oss-security 12-27 anacron reply is covered"},
        {"source_id": "hpe-document-api", "reason": "recipe: HPE bulletin docDisplay pages are JavaScript shells; fetch_source.py url 'https://support.hpe.com/hpesc/public/api/document/<docId>' --direct returns the full bulletin HTML (tested hpesbhf05205en_us, hpesbhf05210en_us)"},
        {"source_id": "docs-pexip", "reason": "extract gets a connection reset on docs.pexip.com security bulletins; working recipe: url https://docs.pexip.com/admin/security_bulletins.htm --direct"},
        {"source_id": "perforce-has", "reason": "portal.perforce.com CVE pages are JavaScript shells; the vendor's release notes are readable at raw.githubusercontent.com/perforce/helix-authentication-service/master/RELNOTES.txt"},
        {"source_id": "openwrt", "reason": "openwrt.org advisory pages are bot-walled; uhttpd advisories live at github.com/openwrt/uhttpd/security/advisories/"},
        {"source_id": "jina", "reason": "reader credit exhausted on every credential (HTTP 402/401) during this run; gitlab.ow2.org (403) and siberguvenlik.gov.tr (client-rendered) stayed unreadable"},
        {"source_id": "dell-kbdoc", "reason": "Dell DSA pages 403 on all transports (CVE-2026-128955, dropped anyway as pre-window)"},
    ],
    "fetch_failures": [],
    "source_ledger": ledger_rows,
    "retro": {
        "friction": "the audit brief's 'one or two calls' drop list hid the biggest miss: Webmin's fixed release (12-25) was found only because the brief asked about CVE-2026-158983; the revision watch did not see it because webmin.com/security is cited by the entry but did not register as changed",
        "cost": "drop re-checks and oss-security day indexes paid off (two items and one update); IBM, Debian and Ubuntu drill-downs returned nothing",
        "suggestion": "have the planner watch vendor release feeds (Webmin releases.atom, GitHub releases of products with a no-patch entry) for every entry marked no fixed release",
    },
}

with open(OUT, "w", encoding="utf-8") as fh:
    yaml.safe_dump(doc, fh, sort_keys=False, allow_unicode=True, width=1000)
print("written", OUT, len(items), "items")

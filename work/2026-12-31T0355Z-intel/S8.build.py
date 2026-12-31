"""Builds findings.S8.yaml for fire 2026-12-31T0355Z-intel (scratch helper of sub-agent S8)."""
import yaml

RUN = "2026-12-31T0355Z-intel"
OUT = "/home/user/ctipilot/work/%s/findings.S8.yaml" % RUN

KEV = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
CISA30 = "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"
PC29 = "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"
PC10 = "https://www.papercut.com/kb/Main/security-bulletin-dec-2026/"
PREV = "https://previdian.com/CVE-2026-94182"
BC = "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937"
ITC = "https://www.it-connect.fr/vmware-vcenter-cve-2026-149566-faille-exploitee/"
GO6 = "https://github.com/pluginsGLPI/genericobject/security/advisories/GHSA-6r3j-74pf-v7q5"
GO5 = "https://github.com/pluginsGLPI/genericobject/security/advisories/GHSA-5wjf-f35v-r98r"
GOQ = "https://github.com/pluginsGLPI/genericobject/security/advisories/GHSA-q5rg-ghpp-92cp"
GOCL = "https://raw.githubusercontent.com/pluginsGLPI/genericobject/2.14.16/CHANGELOG.md"
GLPI = "https://github.com/glpi-project/glpi/security/advisories/GHSA-rm52-jx9h-rwcp"
SW = "https://www.securityweek.com/cisa-urges-immediate-patching-of-seven-exploited-vulnerabilities/"
GLPIP = "https://www.glpi-project.org/en/security-advisory-glpi-plugins-update/"
EUVD1 = "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-158386"
CLKB = "https://cloudlinux.zendesk.com/hc/en-us/articles/32647222344732-CVE-2026-145930-Dirty-Wrap-CloudLinux-and-KernelCare-status"
CLST = "https://cloudlinux.statuspage.io/incidents/zdvpwb9r7qz3"
OTRS = "https://otrs.com/release-notes/otrs-security-advisory-2026-19/"
XW1 = "https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-wf4j-mqqr-3jm2"
XW2 = "https://github.com/xwiki/xwiki-platform/security/advisories/GHSA-rjhx-rfp9-55j5"
NCSC = "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0603"
AW = "https://arcticwolf.com/resources/blog/multiple-critical-and-high-severity-vulnerabilities-in-ubiquiti-unifi-os/"
SQ = "https://sqmagazine.co.uk/ubiquiti-unifi-os-authentication-bypass/"
ITF = "https://github.com/ITfoxtec/ITfoxtec.Identity.Saml2/releases/tag/4.23.1"
EUVD2 = "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-168534"


def src(url, publisher, date, role):
    return {"url": url, "publisher": publisher, "date": date, "role": role}


def cl(text, kind, owner, url, passage):
    return {"text": text, "kind": kind, "owner": owner, "source_url": url, "passage": passage}


def ev(quote, attribution, url):
    return {"quote": quote, "attribution": attribution, "source_url": url}


def cve(cve_id, product, cvss, ver, kev, exploited, affected, fixed, typ, vector, auth, source):
    return {"cve": cve_id, "product": product, "cvss": cvss, "cvss_version": ver, "kev": kev,
            "exploited": exploited, "affected": affected, "fixed": fixed, "type": typ,
            "vector": vector, "auth": auth, "source": source}


items = []

# ---------------------------------------------------------------- PaperCut
items.append({
    "title": "due-8a36f7bd: PaperCut NG/MF CVE-2026-94182, -160616, -160618 and -160619 are in CISA KEV; vendor revises its 29 December bulletin",
    "sources": [
        src(PC29, "PaperCut", "2026-12-31", "primary"),
        src(KEV, "CISA", "2026-12-30", "primary"),
        src(CISA30, "CISA", "2026-12-30", "corroborating"),
        src(PC10, "PaperCut", "2026-12-17", "corroborating"),
        src(PREV, "Previdian", "2026-12-31", "corroborating"),
    ],
    "discovery_trace": ("first seen at: cve-stream slice.S8 (due-8a36f7bd), CISA KEV JSON, URL " + KEV
                        + " → primary: PaperCut bulletins of 29 and 10 December, URL " + PC29 + " and " + PC10
                        + " → corroboration: Previdian, URL " + PREV),
    "summary": (
        "CISA added four PaperCut NG/MF flaws to KEV on 30 December: the Release Station XML-RPC weak-authentication "
        "flaw CVE-2026-94182 (CVSS 4.0 9.3, no login), missing permission checks in an external API (CVE-2026-160616, "
        "7.1), a scan-destination file write (CVE-2026-160618, 5.9, privileged) and a Java deserialization flaw "
        "(CVE-2026-160619, 9.2, no login, needs a crafted file in a sensitive location). "
        "New against both entries: CISA now lists CVE-2026-94182 as exploited although PaperCut's 10 December "
        "bulletin, last updated 17 December, still says it is not aware of exploitation, and the 29 December bulletin says "
        "PaperCut has not established that every issue it lists was used. "
        "PaperCut's revision of 30 December says no subsequent wave is confirmed and adds an early, still unverified "
        "indicator of compromise (unrecognised devices with random-looking names and device-limit warnings), so check "
        "the device list even where the server was already reviewed. "
        "Its 31 December revision says version-24 sites that cannot move to 26.x may use 25.0.15, and lists interim "
        "measures, led by blocking inbound internet access to the Application Server, which it calls temporary. "
        "Previdian reports exploitation attempts against CVE-2026-94182 from 18 to 31 December, attempts and not "
        "confirmed successes. CVE-2026-94182 alone was fixed in 26.0.7/25.0.14, but PaperCut says the observed attacks "
        "chained up to four flaws, so the target is 26.0.8 or 25.0.15."),
    "claims": [
        cl("CISA KEV lists CVE-2026-94182, added 2026-12-30", "fact", "CISA", KEV,
           '"cveID": "CVE-2026-94182",             "vendorProject": "PaperCut",             "product": "PaperCut NG/MF",             "vulnerabilityName": "PaperCut NG/MF Weak Authentication Vulnerability",             "dateAdded": "2026-12-30"'),
        cl("CISA describes CVE-2026-94182 as letting an unauthenticated remote attacker obtain a valid authentication token", "fact", "CISA", KEV,
           "PaperCut NG/MF contains a weak authentication vulnerability in its Release Station XML-RPC functionality that can allow an unauthenticated remote attacker to obtain a valid authentication token and access protected application functionality."),
        cl("CISA KEV entry for CVE-2026-160619, added 2026-12-30", "fact", "CISA", KEV,
           "PaperCut MF contains a deserialization of untrusted data vulnerability that can allow an attacker able to place a crafted file in a sensitive location to execute arbitrary code with Application Server privileges."),
        cl("PaperCut's 10 December bulletin still says it is not aware of active exploitation", "claim", "PaperCut", PC10,
           "Fixes for all of them are available now, and we are not aware of any of them being actively exploited."),
        cl("PaperCut has not established that every issue in the 29 December bulletin was used in an attack", "claim", "PaperCut", PC29,
           "We haven’t established that every issue listed here was used in an attack."),
        cl("PaperCut reports a small number of attacks on internet-facing servers before the release and no confirmed wave since (revision of 30 December)", "claim", "PaperCut", PC29,
           "We’re aware of a small number of attacks on internet-facing servers before the release, and we haven’t confirmed a subsequent wave since."),
        cl("The attacks chained up to four vulnerabilities to reach remote code execution", "claim", "PaperCut", PC29,
           "Attacks chained up to 4 vulnerabilities and multiple steps to obtain remote code execution."),
        cl("Unrecognised devices with random-looking names are an early, unverified indicator of compromise", "post-compromise-check", "PaperCut", PC29,
           "Devices you didn’t add, with a random-looking name"),
        cl("A device-limit warning can accompany the unrecognised devices; PaperCut is still verifying", "post-compromise-check", "PaperCut", PC29,
           "You may also see a message that you’ve exceeded your device limit (early indicator - this is still being verified)."),
        cl("Version 24 and earlier: upgrade to 26.0.8, or 25.0.15 if version 26 is not possible", "fact", "PaperCut", PC29,
           "Upgrade to 26.0.8. If something prevents you moving to version 26, 25.0.15 also contains the fixes in this bulletin."),
        cl("Interim measure for version 24: block inbound internet access to the Application Server, reverse proxies included", "interim-mitigation", "PaperCut", PC29,
           "Block inbound access to the Application Server from the internet, including through reverse proxies."),
        cl("The interim measures do not fix the flaws", "interim-mitigation", "PaperCut", PC29,
           "These steps reduce your exposure. They don’t fix the vulnerabilities, so please treat them as temporary."),
        cl("macOS or Linux Print Providers need 26.0.8 or later", "fact", "PaperCut", PC29,
           "If you are on macOS or Linux the recommendation is to install 26.0.8 or later."),
        cl("CVE-2026-94182 exposure: earlier than 26.0.7 / 25.0.14, server reachable and default allowed-addresses", "exposure", "PaperCut", PC10,
           "You are affected if you are running PaperCut NG/MF earlier than 26.0.7 (or 25.0.14 on the 25.x branch), the Application Server is reachable over the network,"),
        cl("Release Station usage is not needed for CVE-2026-94182 to apply", "exposure", "PaperCut", PC10,
           "You don’t have to use Release Stations to be affected."),
        cl("A token from CVE-2026-94182 allows user enumeration, card PIN reset, internal user creation and print job control", "fact", "PaperCut", PC10,
           "With it, they could enumerate users and read user details, reset card PINs, create internal users, control print jobs, and attempt credential-guessing attacks against connected directory services."),
        cl("CVE-2026-160616 lets a non-privileged authenticated user change configuration and remove security controls", "fact", "PaperCut", PC29,
           "This allows an attacker to remove security controls."),
        cl("Previdian sensors observed CVE-2026-94182 exploitation attempts from 18 to 31 December", "claim", "Previdian", PREV,
           "First observed Dec 18, 2026; last observed Dec 31, 2026. Listed in CISA KEV."),
        cl("Previdian's observations do not show a vulnerable target or a successful attempt", "claim", "Previdian", PREV,
           "Exploitation attempts observed by Previdian sensors. They do not show that the target was vulnerable or that the attempt succeeded."),
    ],
    "evidence": [
        ev("We’re aware of a small number of attacks on internet-facing servers before the release, and we haven’t confirmed a subsequent wave since.", "PaperCut", PC29),
        ev("First observed Dec 18, 2026; last observed Dec 31, 2026. Listed in CISA KEV.", "Previdian", PREV),
    ],
    "region_nexus": "global; PaperCut NG/MF is print-management software of the kind public administrations run, no Swiss victim named",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-94182", "CVE-2026-160616", "CVE-2026-160618", "CVE-2026-160619"],
    "techniques": ["T1190", "T1136"],
    "affected_products": ["PaperCut NG", "PaperCut MF"],
    "entity_keys": ["product:papercut-ng", "product:papercut-mf"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "MULTI-SOURCE",
    "confidence": "HIGH",
    "novelty": "update-of:2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing",
    "extended_notes": (
        "CVE-2026-94182 lives in 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication; 160616/160618/160619 in the "
        "2026-12-25 entry. Both need status exploited. The entry's action text '26.0.8 ... from 24.x or earlier' is now "
        "wider (25.0.15 allowed for 24.x sites). Looked for and not found: public exploit code (news search), attribution, "
        "and which of the other CVEs of the 29 December bulletin were used. The 10 December bulletin also carries the "
        "Release Station configuration changes that are required beside the upgrade."),
    "cve_table": [
        cve("CVE-2026-94182", "PaperCut NG/MF", 9.3, "4.0", True, "CISA KEV 2026-12-30; Previdian observed attempts 18-31 Dec",
            "before 26.0.7 (25.x before 25.0.14)", "26.0.7; 25.0.14 (observed chain needs 26.0.8 or 25.0.15)",
            "weak authentication (CWE-1390), Release Station XML-RPC", "network", "none", PC10),
        cve("CVE-2026-160616", "PaperCut NG/MF", 7.1, "4.0", True, "CISA KEV 2026-12-30",
            "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier (no fix on 24.x)", "26.0.8; 25.0.15",
            "insufficient access control, external API (CWE-1220)", "network", "authenticated non-privileged", PC29),
        cve("CVE-2026-160618", "PaperCut MF", 5.9, "4.0", True, "CISA KEV 2026-12-30",
            "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier (no fix on 24.x)", "26.0.8; 25.0.15",
            "external control of file name or path, scan jobs (CWE-73)", "network", "privileged; scan-to-folder action configured", PC29),
        cve("CVE-2026-160619", "PaperCut MF", 9.2, "4.0", True, "CISA KEV 2026-12-30",
            "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier (no fix on 24.x)", "26.0.8; 25.0.15",
            "Java deserialization in a device integration (CWE-502)", "network", "none; needs ability to write a crafted file", PC29),
    ],
})

# ---------------------------------------------------------------- vCenter
items.append({
    "title": "due-dfe17f9e: VMware vCenter sendmail command injection CVE-2026-149566 added to CISA KEV as exploited; Broadcom advisory unrevised",
    "sources": [
        src(BC, "Broadcom", "2026-12-18", "primary"),
        src(KEV, "CISA", "2026-12-30", "primary"),
        src(CISA30, "CISA", "2026-12-30", "corroborating"),
        src(ITC, "IT-Connect", "2026-12-30", "corroborating"),
    ],
    "discovery_trace": ("first seen at: cve-stream slice.S8 (due-dfe17f9e), CISA KEV JSON, URL " + KEV
                        + " → primary: Broadcom VMSA-2026-0012.1, URL " + BC + " → context: IT-Connect, URL " + ITC),
    "summary": (
        "CISA added CVE-2026-149566 to KEV on 30 December: an OS command injection in the vCenter sendmail workflow that "
        "gives command execution on the appliance to an attacker who already has administrator privileges and network "
        "access (CVSS 3.1 7.2). "
        "Broadcom's VMSA-2026-0012.1, last updated 18 December and re-read today, mentions no exploitation and names no "
        "workaround. "
        "Fixed versions are vCenter 9.1.2.0100, 9.0.2.0400 and 8.0 U3n; vCenter on the November builds is still "
        "vulnerable to this flaw. "
        "No source gives details of the attacks or of an attacker. "
        "IT-Connect notes that the two November vCenter authentication bypasses would give the needed administrator "
        "access, and says nothing shows the flaws are being chained."),
    "claims": [
        cl("CISA KEV lists CVE-2026-149566, added 2026-12-30", "fact", "CISA", KEV,
           '"cveID": "CVE-2026-149566",             "vendorProject": "Broadcom",             "product": "VMware vCenter",             "vulnerabilityName": "Broadcom VMware vCenter OS Command Injection Vulnerability",             "dateAdded": "2026-12-30"'),
        cl("The flaw needs administrative privileges and network access", "fact", "CISA", KEV,
           "allows an authenticated attacker with administrative privileges and network access to execute arbitrary commands on vCenter."),
        cl("Broadcom: administrative privileges and network access are needed", "fact", "Broadcom", BC,
           "A malicious actor with network access and administrative privileges may exploit this issue to run arbitrary commands on vCenter."),
        cl("Broadcom lists no workaround", "interim-mitigation", "Broadcom", BC, "Workarounds: None."),
        cl("vCenter 9.1 fixed in 9.1.2.0100", "fact", "Broadcom", BC, "Important | [9.1.2.0100]"),
        cl("vCenter 9.0 fixed in 9.0.2.0400", "fact", "Broadcom", BC, "Important | [9.0.2.0400]"),
        cl("vCenter 8.0 fixed in 8.0 U3n", "fact", "Broadcom", BC, "Important | [8.0 U3n]"),
        cl("The December bulletin reported no exploitation", "claim", "IT-Connect", ITC, "Ce bulletin ne faisait état d'aucune exploitation."),
        cl("A vCenter still on the November builds is vulnerable", "fact", "IT-Connect", ITC,
           "si votre vCenter est toujours sur une version de novembre (8.0 U3m, 9.0.2.0300 ou 9.1.2) ou sur une version plus ancienne, il est vulnérable."),
        cl("No sign the flaws are being chained and CISA gives no attack details", "assessment", "IT-Connect", ITC,
           "Pour le moment, rien n'indique que ces failles sont utilisées ensemble, et la CISA ne donne aucun détail sur les attaques."),
        cl("The November bypasses give administrator access without a password", "assessment", "IT-Connect", ITC,
           "les deux failles corrigées en novembre permettent justement d'obtenir un accès administrateur sans connaître le moindre mot de passe."),
    ],
    "evidence": [
        ev("allows an authenticated attacker with administrative privileges and network access to execute arbitrary commands on vCenter.", "CISA KEV", KEV),
        ev("A malicious actor with network access and administrative privileges may exploit this issue to run arbitrary commands on vCenter.", "Broadcom", BC),
    ],
    "region_nexus": "global; vCenter is core virtualisation for public administrations",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-149566"],
    "techniques": ["T1078", "T1059.004"],
    "affected_products": ["VMware vCenter Server", "VMware Cloud Foundation", "VMware vSphere Foundation"],
    "entity_keys": ["product:vmware-vcenter-server"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "MULTI-SOURCE",
    "confidence": "HIGH",
    "novelty": "update-of:2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce",
    "extended_notes": (
        "The entry already holds the CVE (patch-available, admin-required, the same fixed versions); what is new is the "
        "exploited status and the KEV listing. Looked for and not found: public exploit, attacker detail, a Broadcom "
        "revision stating exploitation, and Broadcom's FAQ for the advisory (brcm.tech/vmsa-2026-0012-qna) does not mention exploitation "
        "or detection. VCF 5.x gets an async patch to 8.0 U3n (Broadcom KB344935)."),
    "cve_table": [
        cve("CVE-2026-149566", "VMware vCenter Server", 7.2, "3.1", True, "CISA KEV 2026-12-30",
            "vCenter 9.1.x, 9.0.x, 8.0 before the fixed builds; VCF 5.x; Telco Cloud Platform/Infrastructure",
            "9.1.2.0100; 9.0.2.0400; 8.0 U3n", "OS command injection, sendmail workflow", "network",
            "administrator privileges", BC),
    ],
})

# ---------------------------------------------------------------- GLPI
items.append({
    "title": "GLPI CVE-2020-15175 and GenericObject CVE-2026-52728 are in CISA KEV; 2.14.15 leaves the plugin open to unauthenticated flaws fixed in 2.14.16",
    "sources": [
        src(KEV, "CISA", "2026-12-29", "primary"),
        src(GO6, "pluginsGLPI (GenericObject)", "2026-07-24", "primary"),
        src(GO5, "pluginsGLPI (GenericObject)", "2026-11-16", "primary"),
        src(GOQ, "pluginsGLPI (GenericObject)", "2026-11-16", "corroborating"),
        src(GOCL, "pluginsGLPI (GenericObject)", "2026-09-28", "corroborating"),
        src(GLPI, "glpi-project (GLPI)", "2020-10-07", "primary"),
        src(SW, "SecurityWeek", "2026-12-30", "corroborating"),
        src(GLPIP, "GLPI project", "2026-06-29", "corroborating"),
    ],
    "discovery_trace": ("first seen at: cve-stream slice.S8 (L01, L02), CISA KEV JSON, URL " + KEV
                        + " → primary: project advisories on GitHub, URL " + GO6 + " and " + GLPI
                        + " → pivot: the plugin repository's later advisories, URL " + GO5 + " and " + GOQ
                        + " → fix date: changelog, URL " + GOCL + " → context: SecurityWeek, URL " + SW),
    "summary": (
        "CISA added two GLPI flaws to KEV on 29 December: CVE-2020-15175 in GLPI core (0.70 up to before 9.5.2), where "
        "an unauthenticated request to pluginimage.send.php removes the .htaccess guarding the files directory and exposes "
        "logs and user sessions, administrator tokens included, and CVE-2026-52728 in the GenericObject plugin "
        "(before 2.14.15, GLPI 10), PHP code injection into generated locale files by a user who may update object types. "
        "CISA says CVE-2026-52728 has been seen chained with a separate, unnamed authorization weakness to reach "
        "unauthenticated code execution. "
        "The plugin's own later advisories of 16 November, without CVE ids, state an unauthenticated SQL injection and an "
        "unauthenticated path to code execution in 2.14.15 itself, fixed in 2.14.16 (released 28 September), so upgrading "
        "only to the version the CVE records name leaves an unauthenticated RCE: take 2.14.16. "
        "None of the sources identifies which weakness CISA saw chained. "
        "Check web logs for requests to pluginimage.send.php, that .htaccess is present in files/, and whether files "
        "under /files/ are served over HTTP."),
    "claims": [
        cl("CISA KEV lists CVE-2026-52728: authenticated PHP code injection into generated locale files", "fact", "CISA", KEV,
           "An authenticated user with permission to update GenericObject object types can inject PHP code into generated locale files, leading to arbitrary code execution in the web-server context."),
        cl("CISA: CVE-2026-52728 observed chained with a separate authorization weakness for unauthenticated RCE", "claim", "CISA", KEV,
           "The vulnerability has been observed chained with a separate authorization weakness to achieve unauthenticated remote code execution."),
        cl("CISA KEV lists CVE-2020-15175: unauthenticated removal of the .htaccess protecting files/", "fact", "CISA", KEV,
           "An unauthenticated remote attacker can submit crafted parameters that remove the .htaccess file protecting GLPI's files directory, potentially exposing sensitive files including logs and user sessions and enabling theft of administrator session credentials."),
        cl("GenericObject CVE-2026-52728 needs UPDATE permission on object types", "fact", "pluginsGLPI", GO6,
           "Any authenticated user with `UPDATE` permissions on GenericObject object `types` can inject arbitrary code."),
        cl("CVE-2026-52728 affects only GLPI 10 compatible versions", "exposure", "pluginsGLPI", GO6,
           "This issue only affects versions compatible with GLPI 10."),
        cl("CVE-2026-52728 patched in 2.14.15", "fact", "pluginsGLPI", GO6, "affected 2.14.14 · patched 2.14.15"),
        cl("GenericObject 2.14.15 has an unauthenticated path to code execution, fixed in 2.14.16", "fact", "pluginsGLPI", GO5,
           "This allowed unauthenticated users to modify object type records and influence generated files, potentially leading to arbitrary code execution in the web server context."),
        cl("Affected 2.14.15, patched 2.14.16", "fact", "pluginsGLPI", GO5, "affected 2.14.15 · patched 2.14.16"),
        cl("GenericObject 2.14.15 has an unauthenticated SQL injection, blind and error-based", "fact", "pluginsGLPI", GOQ,
           "An unauthenticated SQL injection was identified in the `GenericObject` plugin."),
        cl("2.14.16 was released 2026-09-28", "fact", "pluginsGLPI", GOCL, "## [2.14.16] - 2026-09-28"),
        cl("2.14.16 adds rights checks on object type actions", "fact", "pluginsGLPI", GOCL, "Check rights before handling object type actions"),
        cl("CVE-2020-15175 exposes everything under /files/, including sessions", "fact", "GLPI project", GLPI,
           "Any user becomes able to read all the files and folders contained in “/files/”."),
        cl("An attacker can obtain an administrator session token", "fact", "GLPI project", GLPI,
           "An attacker would be able to get the Administrators session token and use that to authenticate."),
        cl("CVE-2020-15175 patched in 9.5.2", "fact", "GLPI project", GLPI, "affected >= 0.70 · patched 9.5.2"),
        cl("CISA does not identify the second flaw", "claim", "SecurityWeek", SW,
           "without identifying the second flaw"),
        cl("A researcher says CVE-2026-52728 could also be chained with a Formcreator plugin XSS (CVE-2026-46422)", "claim", "SecurityWeek", SW,
           "it could also be chained with CVE-2026-46422, an XSS in the Formcreator plugin for GLPI."),
        cl("GLPI urges priority for GenericObject", "fact", "GLPI project", GLPIP,
           "Priority should be given to **GenericObject** (CVSS 8.9 – Critical), as it exposes instances to remote code execution."),
    ],
    "evidence": [
        ev("The vulnerability has been observed chained with a separate authorization weakness to achieve unauthenticated remote code execution.", "CISA KEV", KEV),
        ev("This allowed unauthenticated users to modify object type records and influence generated files, potentially leading to arbitrary code execution in the web server context.", "pluginsGLPI", GO5),
    ],
    "region_nexus": "global; IT service-management software of the kind public administrations and schools run, no Swiss victim named",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-52728", "CVE-2020-15175"],
    "techniques": ["T1190", "T1539"],
    "affected_products": ["GLPI", "GLPI GenericObject plugin"],
    "entity_keys": ["product:glpi"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "MULTI-SOURCE",
    "confidence": "HIGH",
    "novelty": "new",
    "extended_notes": (
        "Exposure: GLPI before 9.5.2; GenericObject installed on GLPI 10 below 2.14.16. The 2.14.16 finding is mine from the "
        "plugin's advisory list; the CVE records, KEV and the GLPI June advisory only name 2.14.15. Do not say the unnamed "
        "chain weakness is GHSA-5wjf-f35v-r98r: no source says so. GenericObject 3.x is for GLPI 11 migration only "
        "(not affected per the July advisory's GLPI 10 scope). Core GHSA prints 'Patches TODO'; 9.5.2 is from GitHub's "
        "advisory record. SecurityWeek prints 9.1 for CVE-2020-15175 against the record's 7.4."),
    "cve_table": [
        cve("CVE-2026-52728", "GLPI GenericObject plugin", 8.9, "4.0", True, "CISA KEV 2026-12-29: exploited, observed chained",
            "2.12.0 up to before 2.14.15 (GLPI 10)", "2.14.15 (take 2.14.16 for the later CVE-less flaws)",
            "PHP code injection into generated locale files (CWE-94)", "network", "authenticated with UPDATE on object types", GO6),
        cve("CVE-2020-15175", "GLPI", 7.4, "3.1", True, "CISA KEV 2026-12-29",
            "0.70 up to before 9.5.2", "9.5.2", "unauthenticated deletion of the .htaccess protecting files/", "network", "none", GLPI),
    ],
})

# ---------------------------------------------------------------- Dirty Wrap
items.append({
    "title": "ENISA EUVD flags Dirty Wrap (CVE-2026-145930) as exploited since 30 December; no source describes a successful attack",
    "sources": [
        src(EUVD1, "ENISA EUVD", "2026-12-30", "primary"),
        src(CLKB, "CloudLinux", "2026-12-25", "corroborating"),
        src(CLST, "CloudLinux", "2026-12-30", "corroborating"),
    ],
    "discovery_trace": ("first seen at: cve-stream slice.S8 (L03, ENISA exploited flag), ENISA EUVD record, URL " + EUVD1
                        + " → vendor status: CloudLinux KB, URL " + CLKB + " and status page, URL " + CLST),
    "summary": (
        "ENISA's vulnerability database now marks Dirty Wrap, the Linux kernel kTLS local root flaw CVE-2026-145930, as "
        "exploited since 30 December, without naming its source; CISA KEV does not list it and no public report of an "
        "attack in the wild was found. "
        "New since the entry: CloudLinux says public exploit code exists and the exploit file has been found on shared "
        "hosting servers since 17 December, which shows staging and not success, and that CageFS and LVE do not protect. "
        "KernelCare livepatches now cover CloudLinux, AlmaLinux and several Ubuntu kernels but not Ubuntu 22.04's "
        "5.15.0-217.227, 5.4 on 20.04 or 7.0.0-56 on 26.04. "
        "Blocking the tls module is an interim measure with limits (it also stops bonding and some network drivers that "
        "depend on tls), and a livepatch does not undo cached-file changes already made, so reboot a suspected host."),
    "claims": [
        cl("ENISA EUVD states the flaw is exploited since 2026-12-30", "claim", "ENISA", EUVD1, "Exploited since Dec 30, 2026, 12:00:00 AM."),
        cl("CloudLinux: public exploit exists and the file was found on shared hosting servers since 17 December", "claim", "CloudLinux", CLKB,
           "Public exploit code exists, and the exploit file has been found on shared hosting servers since December 17, 2026."),
        cl("CageFS and LVE do not protect", "claim", "CloudLinux", CLKB, "CageFS and LVE don't protect against this bug."),
        cl("Ubuntu kernels without a livepatch", "fact", "CloudLinux", CLKB,
           "These Ubuntu kernels don't have the livepatch yet: 7.0.0-56 on Ubuntu 26.04, the 5.15 kernels on Ubuntu 22.04, and the 5.4 kernels on Ubuntu 20.04."),
        cl("Ubuntu 22.04 kernel 5.15.0-217.227 still has no livepatch", "fact", "CloudLinux", CLST, "Kernel 5.15.0-217.227 still has no livepatch."),
        cl("A livepatch does not undo changes already made to cached files", "post-compromise-check", "CloudLinux", CLKB,
           "A livepatch stops new attacks but doesn't undo changes already made to cached files. If you suspect a server was attacked before it was protected, reboot it."),
        cl("The tls module block also stops the bonding module", "interim-mitigation", "CloudLinux", CLKB,
           "It also stops the `bonding` module from loading, which takes the network down."),
        cl("The tls block can be used until a livepatch or fixed kernel is in place", "interim-mitigation", "CloudLinux", CLKB,
           "If you can't use either option yet, you can block the `tls` module."),
    ],
    "evidence": [
        ev("Exploited since Dec 30, 2026, 12:00:00 AM.", "ENISA EUVD", EUVD1),
        ev("Public exploit code exists, and the exploit file has been found on shared hosting servers since December 17, 2026.", "CloudLinux", CLKB),
    ],
    "region_nexus": "global; Linux servers in every constituency",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-145930"],
    "techniques": ["T1068"],
    "affected_products": ["Linux kernel"],
    "entity_keys": ["product:linux-kernel"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "MEDIUM",
    "novelty": "update-of:2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives",
    "extended_notes": (
        "The entry's headline says 'no attacks reported'. ENISA's flag is the only public statement of exploitation found; "
        "it names no source. CISA's ADP SSVC call was 'poc'. The entry's note that CloudLinux ships no livepatch for older "
        "Debian 12/13 kernels was not re-checked; current CloudLinux pages list Debian 12 and 13 livepatch ids."),
    "cve_table": [
        cve("CVE-2026-145930", "Linux kernel (kTLS)", 7.8, "3.1", False, "ENISA EUVD: exploited since 2026-12-30, no source named",
            "kernels since 4.20 with kTLS", "stable 6.6.165, 6.18.68, 7.4 per EUVD patch list; distribution kernels vary",
            "page-cache write through kTLS splice (LPE)", "local", "unprivileged local user", EUVD1),
    ],
})

# ---------------------------------------------------------------- OTRS
items.append({
    "title": "OTRS unauthenticated SQL injection CVE-2026-93584: the vendor's advisory now states it is exploited",
    "sources": [src(OTRS, "OTRS (EasyVista-OTRS)", "2026-12-30", "primary")],
    "discovery_trace": ("first seen at: cve-stream slice.S8 (L04, severe-over-the-network-without-a-login) → primary: "
                        "OTRS security advisory 2026-19, URL " + OTRS + " (datePublished 2026-11-23, dateModified 2026-12-30)"),
    "summary": (
        "OTRS's advisory 2026-19, revised on 30 December, states that CVE-2026-93584 is currently exploited. "
        "The flaw is a SQL injection in the PublicSurveyKey parameter of the external frontend endpoint "
        "/api/frontend/external/survey/{key}; it needs no authentication, survey key or existing survey request, only "
        "network access to the external frontend, and allows reading and changing data the OTRS database account can reach, "
        "including ticket contents and customer and user records (CVSS 4.0 9.9, CVSS 3.1 9.1). "
        "Affected are 2024.3.1 through 2026.8.1, and 8.0.x and 2024.1.x to 2024.2.x where the Survey module is installed; "
        "the fix is 2026.8.2 and the page names no fix for the older branches. "
        "The product table lists 2024.3.1 and later under the Survey component, so whether such a system without Survey "
        "is exposed is not clear from the page. "
        "Hunt for requests to that endpoint with unusual key values in web access logs."),
    "claims": [
        cl("The vendor states the vulnerability is currently exploited", "claim", "OTRS", OTRS, "The vulnernability is currently exploited."),
        cl("SQL injection through the PublicSurveyKey parameter in versions 2024.3.1 through 2026.8.1", "fact", "OTRS", OTRS,
           "An SQL injection vulnerability in OTRS versions 2024.3.1 through 2026.8.1 allows unauthenticated remote attackers to execute malicious SQL expressions through the `PublicSurveyKey` parameter of the `/api/frontend/external/survey/{key}` endpoint."),
        cl("8.0.x and 2024.1.x-2024.2.x are affected with the Survey module installed", "exposure", "OTRS", OTRS,
           "The vulnerability also affects OTRS instances using OTRS 8.0.x or 2024.1.x – 2024.2.x  with Survey module installed"),
        cl("No authentication, key or survey request is needed, only network access to the external frontend", "exposure", "OTRS", OTRS,
           "The vulnerability can be exploited without authentication, a valid survey key, or an existing survey request. The only prerequisite is network access to the external frontend."),
        cl("The vulnerable method is Kernel::System::Survey::Request::RequestGet()", "fact", "OTRS", OTRS,
           "`Kernel::System::Survey::Request::RequestGet()`"),
        cl("Successful exploitation reads and modifies database data", "fact", "OTRS", OTRS,
           "Successful exploitation allows attackers to read and modify data within the permissions of the OTRS database account."),
        cl("Fixed in OTRS 2026.8.2", "fact", "OTRS", OTRS, "Fixed in: OTRS 2026.8.2"),
        cl("CVSS 4.0 9.9", "fact", "OTRS", OTRS, "Severity CVSS v4.0: 9.9 Critical"),
    ],
    "evidence": [ev("The vulnernability is currently exploited.", "OTRS advisory 2026-19", OTRS)],
    "region_nexus": "global; service-desk software of the kind public administrations run, no Swiss victim named",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-93584"],
    "techniques": ["T1190"],
    "affected_products": ["OTRS"],
    "entity_keys": [],
    "new_entities": [{
        "key": "product:otrs", "type": "product", "name": "OTRS", "aliases": [],
        "summary": "Ticketing and service-desk software of EasyVista-OTRS GmbH (former OTRS AG), per the vendor's security advisory 2026-19."}],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "HIGH",
    "novelty": "new",
    "late": True,
    "extended_notes": (
        "Removes the reason of the 2026-11-27 and 2026-11-28 borderline drops ('no exploitation stated, Survey not "
        "installed by default'). The exploited line could not be dated (web.archive.org unreachable); the 11-28 fire read "
        "no exploitation statement and the page was modified 12-30. Note the contradiction on the page: the CVSS 3.1 "
        "vector carries E:U (exploit unproven) while the CVSS 4.0 vector carries E:A (attacked). Not in CISA KEV, not "
        "flagged exploited by EUVD, no press coverage found. The 'vulnernability' typo is the vendor's and is quoted "
        "verbatim."),
    "cve_table": [
        cve("CVE-2026-93584", "OTRS", 9.9, "4.0", False, "vendor states currently exploited (revised 2026-12-30)",
            "2024.3.1 to 2026.8.1; 8.0.x and 2024.1.x-2024.2.x with Survey module", "2026.8.2 (no fix stated for the older branches)",
            "SQL injection (CWE-89), external survey endpoint", "network", "none", OTRS),
    ],
})

# ---------------------------------------------------------------- XWiki
items.append({
    "title": "XWiki: two more guest-reachable remote code execution flaws (CVE-2026-161903, CVE-2026-161908) published 29 December",
    "sources": [
        src(XW1, "XWiki project", "2026-12-29", "primary"),
        src(XW2, "XWiki project", "2026-12-29", "primary"),
    ],
    "discovery_trace": ("first seen at: cve-stream slice.S8 (L06), GitHub advisories, URL " + XW1 + " and " + XW2),
    "summary": (
        "The XWiki project published two critical advisories on 29 December (CVSS 4.0 9.3 each), both reachable without an "
        "account. CVE-2026-161903 lets a guest run code through dashboard gadget titles that accept XWiki syntax "
        "(all XWiki Standard since 3.0-milestone-1), and CVE-2026-161908 runs a script as a privileged user through bad "
        "escaping of a document reference in the notification preferences sheet (since 13.2-rc-1). "
        "Both are fixed in 16.10.18, 17.10.9 and 18.4.0; only the second has a workaround (escape every use of "
        "$doc.documentReference in XWiki.Notifications.Code.XWikiUserNotificationsSheet). "
        "No exploitation is reported and CISA KEV lists neither. "
        "Instances on the releases the 29 December XWiki entry already advises (17.10.11, 18.4.3 or later) are covered."),
    "claims": [
        cl("CVE-2026-161903 is exploitable by a guest user on all XWiki Standard since 3.0-milestone-1", "fact", "XWiki", XW1,
           "This vulnerability could be exploited by a guest user and impacts all XWiki Standard since 3.0-milestone-1."),
        cl("Patched in 17.10.9, 18.4.0 and 16.10.18", "fact", "XWiki", XW1, "affected >= 3.3-milestone-2 · patched 17.10.9,18.4.0,16.10.18"),
        cl("The fix disables XWiki syntax in dashboard gadget titles", "fact", "XWiki", XW1,
           "The vulnerability has been patched in XWiki 18.4.0 and 17.10.9 by disabling support of XWiki Syntax in dashboard gadget titles."),
        cl("No workaround for CVE-2026-161903 except upgrading", "fact", "XWiki", XW1, "There is no known workaround except upgrading."),
        cl("CVE-2026-161908 can be exploited without an account since 13.2-rc-1", "fact", "XWiki", XW2,
           "This vulnerability impact any instance of XWiki since 13.2-rc-1 and can be exploited without an account on the wiki."),
        cl("Patched in 17.10.9, 18.4.0 and 16.10.18", "fact", "XWiki", XW2, "affected >= 13.2-rc-1 · patched 17.10.9,18.4.0,16.10.18"),
        cl("Workaround: escape $doc.documentReference in the notification sheet", "interim-mitigation", "XWiki", XW2,
           "ensure to properly escape every usage of `$doc.documentReference` by `$services.rendering.escape($doc.documentReference, 'xwiki/2.1')`"),
    ],
    "evidence": [
        ev("This vulnerability could be exploited by a guest user and impacts all XWiki Standard since 3.0-milestone-1.", "XWiki advisory GHSA-wf4j-mqqr-3jm2", XW1),
        ev("can be exploited without an account on the wiki.", "XWiki advisory GHSA-rjhx-rfp9-55j5", XW2),
    ],
    "region_nexus": "global; wiki and intranet platform of the kind public bodies run, no Swiss victim named",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-161903", "CVE-2026-161908"],
    "techniques": ["T1190"],
    "affected_products": ["XWiki Platform"],
    "entity_keys": ["product:xwiki"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "HIGH",
    "novelty": "update-of:2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code",
    "extended_notes": (
        "Same day, login-required flaws in the same advisory list (not in this item): CVE-2026-161483 (RCE from edit right, "
        "patched 17.10.10/18.4.2), CVE-2026-161577 (RCE via SSX/JSX, edit right), CVE-2026-161905 (CSRF). Single source "
        "because the project is the discloser. No exploitation found and CISA ADP records no SSVC call."),
    "cve_table": [
        cve("CVE-2026-161903", "XWiki Platform", 9.3, "4.0", False, "none reported",
            "since 3.0-milestone-1 (dashboard macro >= 3.3-milestone-2)", "16.10.18; 17.10.9; 18.4.0",
            "guest RCE via dashboard gadget titles", "network", "none", XW1),
        cve("CVE-2026-161908", "XWiki Platform", 9.3, "4.0", False, "none reported",
            "since 13.2-rc-1 (notifications UI)", "16.10.18; 17.10.9; 18.4.0",
            "guest RCE via notification preferences sheet escaping", "network", "none", XW2),
    ],
})

# ---------------------------------------------------------------- UniFi OS
items.append({
    "title": "Ubiquiti bulletin 075: UniFi OS authentication bypass CVE-2026-162357 and two 9.6 low-privilege flaws",
    "sources": [
        src(NCSC, "NCSC-NL", "2026-12-30", "primary"),
        src(AW, "Arctic Wolf", "2026-12-30", "corroborating"),
        src(SQ, "SQ Magazine", "2026-12-30", "corroborating"),
    ],
    "discovery_trace": ("first seen at: cve-stream slice.S8 (L08, L09) → pivot: NCSC-NL advisory NCSC-2026-0603, URL " + NCSC
                        + " → Arctic Wolf, URL " + AW + " → SQ Magazine, URL " + SQ
                        + "; Ubiquiti's own bulletin page returned only a loading shell and is not cited"),
    "summary": (
        "Ubiquiti fixed ten flaws in UniFi OS on 30 December (bulletin 075). "
        "CVE-2026-162357 (CVSS 3.1 9.0, high attack complexity) lets a network attacker bypass authentication and reach "
        "the host device under conditions the bulletin does not state, and CVE-2026-162355 and CVE-2026-162356 (9.6) let a "
        "low-privileged network user read sensitive data and potentially alter external user accounts or an external "
        "directory. "
        "Fixes: UniFi OS 6.1.13 for Cloud Keys, gateways, recorders and storage, 5.2.18 for Express 7 and 6.0.27 for UniFi "
        "OS Server; no workaround is given. "
        "Arctic Wolf says Ubiquiti reports no active exploitation and it found no public proof of concept. "
        "After patching, review external directory and account changes, since the two 9.6 flaws can alter them."),
    "claims": [
        cl("Ubiquiti fixed ten vulnerabilities in UniFi OS", "fact", "NCSC-NL", NCSC, "Ubiquiti heeft tien kwetsbaarheden verholpen in UniFi OS"),
        cl("CVE-2026-162357 is a session isolation flaw that bypasses authentication", "fact", "NCSC-NL", NCSC,
           "A Session Isolation vulnerability in UniFi OS allows a malicious actor with network access to bypass authentication and gain unauthorized access to the host device."),
        cl("CVE-2026-162355 is a file path flaw usable by a low-privilege network user", "fact", "NCSC-NL", NCSC,
           "A file path vulnerability in UniFi OS allows a low-privilege network attacker to access sensitive data and potentially alter external user accounts without authorization."),
        cl("CVE-2026-162356 is a missing authorization flaw", "fact", "NCSC-NL", NCSC,
           "A Missing Authorization vulnerability in UniFi OS allows a low-privilege network attacker to access sensitive information and potentially alter user accounts in an external directory."),
        cl("UniFi OS Server 6.0.24 and earlier fixed in 6.0.27", "fact", "Arctic Wolf", AW, "UniFi OS Server | 6.0.24 and earlier | 6.0.27 or later"),
        cl("Express 7 5.2.17 and earlier fixed in 5.2.18", "fact", "Arctic Wolf", AW, "UniFi OS (Express 7) | 5.2.17 and earlier | 5.2.18 or later"),
        cl("Other UniFi OS devices 6.1.12 and earlier fixed in 6.1.13", "fact", "Arctic Wolf", AW, "6.1.12 and earlier | 6.1.13 or later"),
        cl("No active exploitation reported by Ubiquiti", "claim", "Arctic Wolf", AW,
           "Ubiquiti has not reported active exploitation of these vulnerabilities in the wild."),
        cl("No public proof of concept identified", "claim", "Arctic Wolf", AW,
           "no publicly available proof-of-concept (PoC) exploits have been identified for these vulnerabilities"),
        cl("The bulletin does not say what triggers the bypass", "claim", "SQ Magazine", SQ,
           "The bulletin does not say what conditions trigger the authentication bypass or how many devices are exposed."),
        cl("Updating is the only mitigation", "claim", "SQ Magazine", SQ, "Ubiquiti gives no workaround, and updating is the only mitigation it lists."),
    ],
    "evidence": [
        ev("A Session Isolation vulnerability in UniFi OS allows a malicious actor with network access to bypass authentication and gain unauthorized access to the host device.", "NCSC-NL", NCSC),
    ],
    "region_nexus": "global; network gateways, recorders and controllers of the kind smaller public bodies run",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-162357", "CVE-2026-162355", "CVE-2026-162356"],
    "techniques": ["T1190"],
    "affected_products": ["Ubiquiti UniFi OS", "Ubiquiti UniFi OS Server"],
    "entity_keys": ["product:ubiquiti-unifi-os-server"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-NATIONAL-CERT",
    "confidence": "HIGH",
    "novelty": "new",
    "extended_notes": (
        "All three publishers relay one vendor bulletin, so the independent origin is one. The other seven CVEs "
        "(162358-162364) are local or authenticated: 162362 is retention after factory reset (not UniFi OS Server). "
        "Related: the May 2026 UniFi OS trio was added to KEV (SQ Magazine). The 2026-12-23 borderline drop was a "
        "different Ubiquiti bulletin."),
    "cve_table": [
        cve("CVE-2026-162357", "UniFi OS", 9.0, "3.1", False, "none reported",
            "UniFi OS 6.1.12 and earlier; Express 7 5.2.17 and earlier; OS Server 6.0.24 and earlier", "6.1.13; 5.2.18; 6.0.27",
            "session isolation, authentication bypass", "network", "none (high complexity)", NCSC),
        cve("CVE-2026-162355", "UniFi OS", 9.6, "3.1", False, "none reported",
            "as above", "6.1.13; 5.2.18; 6.0.27", "external control of file name or path", "network", "low privileges", NCSC),
        cve("CVE-2026-162356", "UniFi OS", 9.6, "3.1", False, "none reported",
            "as above", "6.1.13; 5.2.18; 6.0.27", "missing authorization", "network", "low privileges", NCSC),
    ],
})

# ---------------------------------------------------------------- ITfoxtec
items.append({
    "title": "ITfoxtec.Identity.Saml2 before 4.23.1: forged SAMLResponse accepted over HTTP-Redirect (CVE-2026-160694)",
    "sources": [
        src(EUVD2, "ENISA EUVD", "2026-12-28", "primary"),
        src(ITF, "ITfoxtec", "2026-12-08", "primary"),
    ],
    "discovery_trace": ("first seen at: cve-stream slice.S8 (L11) → vendor release, URL " + ITF
                        + " → flaw description: ENISA EUVD record, URL " + EUVD2),
    "summary": (
        "The .NET SAML library ITfoxtec.Identity.Saml2 (with its Mvc and MvcCore packages) before 4.23.1 verifies an "
        "HTTP-Redirect signature over a query string it rebuilds itself but reads the message from the web framework's "
        "parsed collection, so an attacker holding any validly signed HTTP-Redirect SAMLResponse from a trusted IdP can "
        "have a forged, unsigned one processed (CVE-2026-160694, CVSS 3.1 9.1). "
        "That allows authentication as any user at a service provider whose assertion consumer service accepts GET "
        "requests, as the project's sample application does. "
        "The vendor's release of 8 December says it fixes SAML parameter parsing and recommends 4.23.1. "
        "No exploitation or public proof of concept was found. "
        "Service providers built on the library should check whether their assertion consumer service accepts GET and "
        "review GET requests to it that carry duplicated SAML parameters."),
    "claims": [
        cl("The vendor release fixes parsing of incoming SAML parameters", "fact", "ITfoxtec", ITF,
           "This release includes security fixes for parsing of incoming SAML parameters."),
        cl("Upgrade to 4.23.1 is recommended", "fact", "ITfoxtec", ITF, "We recommend upgrading to 4.23.1."),
        cl("A holder of any signed HTTP-Redirect SAMLResponse can place a forged unsigned one in front of it", "claim", "ENISA EUVD record", EUVD2,
           "A remote attacker who holds any HTTP-Redirect SAMLResponse signed by a trusted identity provider, for example a signed LogoutResponse, can place a forged, unsigned SAMLResponse in front of it"),
        cl("It allows authentication as any user where the ACS accepts GET", "claim", "ENISA EUVD record", EUVD2,
           "allows authentication as any user at a service provider whose assertion consumer service accepts GET requests, as in the project's sample application."),
        cl("The MvcCore and Mvc packages are affected", "fact", "ENISA EUVD record", EUVD2,
           "The ASP.NET Core (MvcCore) and .NET Framework (Mvc) packages are affected."),
    ],
    "evidence": [
        ev("allows authentication as any user at a service provider whose assertion consumer service accepts GET requests", "ENISA EUVD record for CVE-2026-160694", EUVD2),
    ],
    "region_nexus": "global; SAML service providers in .NET applications, including public-sector portals",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-160694"],
    "techniques": ["T1606.002", "T1190"],
    "affected_products": ["ITfoxtec.Identity.Saml2"],
    "entity_keys": [],
    "new_entities": [{
        "key": "product:itfoxtec-identity-saml2", "type": "product", "name": "ITfoxtec.Identity.Saml2", "aliases": [],
        "summary": "Open-source .NET library for SAML 2.0 service providers and identity providers, per the project's GitHub releases."}],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "MEDIUM",
    "novelty": "new",
    "borderline": True,
    "borderline_reason": ("severe unauthenticated identity bypass, but a library used in custom service providers, with no "
                          "exploitation or public PoC. Reopen on exploitation, a PoC, or a named product that embeds it."),
    "extended_notes": (
        "Flaw detail comes from the CVE record as EUVD mirrors it; the vendor release confirms only a parsing fix. "
        "A second, moderate advisory (GHSA-29g5-c2vv-v2pg, RSA-1.5 padding oracle) was published by the project on "
        "30 December."),
    "cve_table": [
        cve("CVE-2026-160694", "ITfoxtec.Identity.Saml2", 9.1, "3.1", False, "none reported",
            "before 4.23.1 (Saml2, Saml2.Mvc, Saml2.MvcCore)", "4.23.1", "signature verification over a rebuilt query string",
            "network", "none (holds one signed HTTP-Redirect SAMLResponse)", EUVD2),
    ],
})

ledger = [
    {"id": "enisa-euvd", "tier": "essential", "attempted": True, "transport": "probe", "horizon_hours": 50,
     "in_horizon_items": 137, "returned": 1,
     "note": ("stream read it; I also read enisa-euvd window --hours 50 (137 critical records) and the EUVD record "
              "pages for CVE-2026-145930 (exploited flag, item) and CVE-2026-160694 (item)")},
    {"id": "github-advisory", "tier": "standard", "attempted": False,
     "note": "not reachable from this place, the watch reads it (slice read state); single project advisories read with extract for the leads"},
    {"id": "cve-stream", "tier": "standard", "attempted": True, "transport": "cve-record", "horizon_hours": 50,
     "in_horizon_items": 15, "returned": 6,
     "note": (
         "L01+L02 item (GLPI), L03 item (Dirty Wrap update), L04 item (OTRS), L06 item (XWiki), L08+L09 item (UniFi), "
         "L11 item (ITfoxtec, borderline); both due findings are items. "
         "L05 CVE-2026-161269 ArangoDB: gate, needs the opt-in ES256 --server.jwt-secret-folder mode (3.12.8-3.12.10.1, "
         "fixed 3.12.11), no exploitation, CISA ADP 'poc' only, repro already in the vendor advisory since 2026-09-06; "
         "old reason stands. "
         "L07 CVE-2026-158212 and CVE-2026-97684 ActiveMQ: gate, Apache rates them low and moderate (158212 closes other "
         "clients' connections and needs known connection ids; 97684 needs an authenticated user with queue-create "
         "rights), no exploitation; CISA ADP's 9.1 PR:N contradicts Apache. S9's ActiveMQ item covers the 5.19.13/6.4.1 "
         "release. "
         "L10 CVE-2018-8550: gate, local Windows COM EoP patched November 2018, MSRC 'Exploited: No', only a public-exploit "
         "flag. "
         "L12 CVE-2026-115737: gate, niche WooCommerce courier plugin (Bigship REST API), fixed 1.0.11, no exploitation. "
         "L13 CVE-2026-128529: gate, niche Pingvin Share file-sharing app (through 1.13.0), no exploitation.")},
]

doc = {
    "domain": "S8",
    "run_id": RUN,
    "model": "Sonnet 5.6",
    "model_id": "claude-sonnet-5-6",
    "started_at": "2026-12-31T03:59:00Z",
    "ended_at": "2026-12-31T03:59:00Z",
    "duration_seconds": 0,
    "self_telemetry": {"webfetch_calls": 5, "websearch_calls": 12, "bridge_fetches": 90},
    "items": items,
    "candidate_sources": [],
    "coverage_gaps": [
        {"source_id": "unregistered", "reason": "community.ui.com release bulletins are a JS shell on extract and WebFetch; cite NCSC-NL instead"},
        {"source_id": "unregistered", "reason": "lists.apache.org threads are a SPA; the projects' own announcement .txt files read with `url`"},
        {"source_id": "unregistered", "reason": "web.archive.org unreachable (connection reset, WebFetch refuses): could not date the exploitation line on the OTRS advisory"},
        {"source_id": "unregistered", "reason": "jina reader balance exhausted (HTTP 402/401) for the whole run"},
    ],
    "fetch_failures": [],
    "source_ledger": ledger,
    "retro": {
        "friction": ("GenericObject's CVE record and KEV name 2.14.15 as the fix while the project's later CVE-less GHSAs "
                     "show unauthenticated flaws in 2.14.15: the stream cannot see that. Ubiquiti and Apache pages are "
                     "script shells; jina was out of credit."),
        "cost": ("Most calls went into the GLPI plugin's advisory list, the two PaperCut bulletins and the OTRS dating "
                 "question; the first paid off (a fix-version correction), the dating attempt did not."),
        "suggestion": ("For a KEV-listed plugin or library, have the stream brief ask to read the project's own advisory "
                       "list for later CVE-less entries: it changed the advised version here."),
    },
}

with open(OUT, "w", encoding="utf-8") as fh:
    yaml.safe_dump(doc, fh, allow_unicode=True, sort_keys=False, width=110)
print("written", OUT, len(items), "items")

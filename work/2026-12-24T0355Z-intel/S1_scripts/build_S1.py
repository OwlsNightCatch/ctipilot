import yaml

RUN = "2026-12-24T0355Z-intel"
items = []


def src(url, publisher, date, role="primary"):
    return {"url": url, "publisher": publisher, "date": date, "role": role}


def cl(text, kind, owner, url, passage):
    return {"text": text, "kind": kind, "owner": owner, "source_url": url, "passage": passage}


def ev(quote, attribution, url):
    return {"quote": quote, "attribution": attribution, "source_url": url}


def cve(c, product, cvss, epss, kev, exploited, affected, fixed, type_, vector, auth, source):
    return {"cve": c, "product": product, "cvss": cvss, "epss": epss, "kev": kev, "exploited": exploited,
            "affected": affected, "fixed": fixed, "type": type_, "vector": vector, "auth": auth, "source": source}


# ---------------- 1 Movable Type ----------------
MT933 = "https://movabletype.org/news/2026/12/mt-933-released.html"
MT932 = "https://movabletype.org/news/2026/12/mt-932-released.html"
SA22 = "https://www.sixapart.jp/movabletype/news/2026/12/22-1100.html"
SA01 = "https://www.sixapart.jp/movabletype/news/2026/12/01-1100.html"
JVN87 = "https://jvn.jp/en/jp/JVN87281170/"
JVN73 = "https://jvn.jp/en/jp/JVN73624238/"
JVN47 = "https://jvn.jp/en/jp/JVN47533099/"
JPC42 = "https://www.jpcert.or.jp/english/at/2026/at260042.html"
JPC36 = "https://www.jpcert.or.jp/english/at/2026/at260036.html"
CISA = "https://www.cisa.gov/news-events/alerts/2026/12/23/cisa-adds-four-known-exploited-vulnerabilities-catalog"
MT_FIX1 = "Movable Type 9.3.2 / 9.0.12 / 8.8.8; Premium 9.3.2 / 9.0.12 / 2.20 (affected 9.3.1, 9.0.11, 8.8.7, Premium MT8 2.19 and earlier; EOL 3.3+ affected)"
MT_FIX2 = "Movable Type 9.3.3 / 9.0.13 / 8.8.9; Premium 9.3.3 / 9.0.13 / 2.21 (affected 9.3.2, 9.0.12, 8.8.8, Premium MT8 2.20 and earlier; EOL 5.1+ affected)"

items.append({
    "title": "Movable Type: pre-auth OS command injection CVE-2026-125615 and Data API exposure CVE-2026-144980 exploited and in CISA KEV; 2026-12-22 releases also fix a pre-auth code injection",
    "sources": [
        src(MT933, "Six Apart (Movable Type)", "2026-12-22"),
        src(MT932, "Six Apart (Movable Type)", "2026-12-01"),
        src(SA22, "Six Apart Japan", "2026-12-22", "corroborating"),
        src(SA01, "Six Apart Japan", "2026-12-01", "corroborating"),
        src(JVN87, "JVN", "2026-12-22", "corroborating"),
        src(JVN73, "JVN", "2026-12-01", "corroborating"),
        src(JVN47, "JVN", "2026-12-09", "corroborating"),
        src(JPC42, "JPCERT/CC", "2026-12-22", "corroborating"),
        src(JPC36, "JPCERT/CC", "2026-12-01", "corroborating"),
        src(CISA, "CISA", "2026-12-23", "corroborating"),
    ],
    "discovery_trace": "first seen at: cisa-kev (--since 2026-12-23; also the spawn brief and the CISA alert in cisa-advisories probe) -> primary: Six Apart " + MT933 + " and " + MT932 + " (EUVD-2026-139969 / 165387 reference them) -> JPCERT/CC and JVN, then Six Apart Japan advisories",
    "summary": (
        "CISA added CVE-2026-125615 and CVE-2026-144980 to KEV on 2026-12-23. CVE-2026-125615 is an OS command injection in the installation wizard mt-wizard.cgi: a remote unauthenticated request can run arbitrary OS commands (CVSS 3.0 9.8 / 4.0 9.3); "
        "Six Apart says it has already observed attacks (2026-12-01). CVE-2026-144980 lets an unauthenticated party retrieve hidden information through Data API list endpoints (CVSS 4.0 8.7); Six Apart says it has observed attacks (2026-12-22). "
        "The 2026-12-22 releases also fix CVE-2026-139968, arbitrary Perl code execution through the Listing Framework (unauthenticated per the CNA score, CVSS 3.0 9.8; no exploitation stated by the vendor), CVE-2026-154040 (SQL injection) and CVE-2026-150519 (password-reset e-mail string injection). "
        "Fixed: 9.3.2/9.0.12/8.8.8 (Premium 2.20) for 125615 and 9.3.3/9.0.13/8.8.9 (Premium 2.21) for the second set; the first set covers 3.3 and later, the second 5.1 and later, including end-of-life releases that get no fix. "
        "Workarounds: delete mt-wizard.cgi; disable the Data API (mt-data-api.cgi) or restrict mt.cgi and mt-data-api.cgi to trusted IP addresses. JPCERT/CC warns that disabling the Data API in the admin UI still leaves it reachable to authenticated system administrators. "
        "PowerCMS (Alfasado) is also affected by CVE-2026-125615. Six Apart advises checking access logs for suspicious requests to mt-wizard.cgi and mt-data-api.cgi. No Swiss public-sector deployment is known from any source read."
    ),
    "claims": [
        cl("CISA added four CVEs to KEV on 2026-12-23 on evidence of active exploitation", "fact", "CISA", CISA, "based on evidence of active exploitation."),
        cl("The KEV additions include Movable Type OS command injection CVE-2026-125615", "fact", "CISA", CISA, "Six Apart Movable Type OS Command Injection Vulnerability"),
        cl("The KEV additions include Movable Type observable discrepancy CVE-2026-144980", "fact", "CISA", CISA, "Six Apart Movable Type Observable Discrepancy Vulnerability"),
        cl("Six Apart says it has observed attacks on CVE-2026-125615", "claim", "Six Apart", SA01, "今回修正を行なった脆弱性（CVE-2026-125615）は深刻な脆弱性であり、当社ではすでに攻撃を観測しています。"),
        cl("Six Apart says it has observed attacks on CVE-2026-144980", "claim", "Six Apart", SA22, "CVE-2026-144980 については当社ですでに攻撃を観測しています"),
        cl("JVN reports the developer's statement that attacks on CVE-2026-125615 have been observed", "claim", "JVN", JVN73, "The developer states that attacks exploiting this vulnerability have been observed."),
        cl("JVN reports the developer's statement that attacks on CVE-2026-144980 have been observed", "claim", "JVN", JVN87, "The developer states that attacks exploiting CVE-2026-144980 have been observed."),
        cl("The flaw is in mt-wizard.cgi and allows arbitrary OS commands from a crafted request", "fact", "Six Apart", MT932, "A vulnerability was found in the installation wizard (mt-wizard.cgi) that could allow arbitrary OS commands to be executed by sending a malicious or malformed request"),
        cl("Workaround for CVE-2026-125615 is to delete mt-wizard.cgi", "fact", "Six Apart", MT932, "Remove mt-wizard.cgi from your server."),
        cl("The Listing Framework flaw CVE-2026-139968 could allow execution of arbitrary code", "fact", "Six Apart", MT933, "A vulnerability was found in the Listing Framework that could allow the execution of arbitrary code"),
        cl("The vulnerabilities of 2026-12-22 matter where the admin panel or Data API is internet-reachable", "fact", "Six Apart", MT933, "These issues may occur when the Admin Panel or Data API can be accessed from the Internet."),
        cl("Workaround: disable mt-data-api.cgi", "fact", "Six Apart", MT933, "If you are not using the Data API, disable mt-data-api.cgi by removing its execution permissions or deleting the file."),
        cl("Affected versions for CVE-2026-125615 include 9.3.1 and earlier", "fact", "JVN", JVN73, "9.3.1 and earlier (9.3.x series, including Advanced)"),
        cl("Affected versions for the 2026-12-22 set include 9.3.2 and earlier", "fact", "JVN", JVN87, "9.3.2 and earlier (9.3.x series, including Advanced)"),
        cl("Fixed Premium MT8 release for the 2026-12-22 set is 2.21", "fact", "JVN", JVN87, "2.21 (MT8 series, including Advanced Edition)"),
        cl("PowerCMS 7.2 and earlier is affected by CVE-2026-125615", "fact", "JVN", JVN47, "PowerCMS 7.2 and earlier (PowerCMS 7 Series)"),
        cl("Disabling the Data API in the admin UI still leaves it usable by authenticated system administrators", "fact", "JPCERT/CC", JPC42, "even if the Data API is disabled through the administration interface, authenticated system administrators can still access the Data API"),
        cl("Six Apart advises checking access logs for suspicious requests to mt-data-api.cgi", "fact", "Six Apart", SA22, "アクセスログ等で mt-data-api.cgi への不審なリクエストの有無をご確認ください"),
        cl("Six Apart advises checking access logs for suspicious requests to mt-wizard.cgi", "fact", "Six Apart", SA01, "アクセスログ等で mt-wizard.cgi への不審なリクエストの有無をご確認ください"),
    ],
    "evidence": [
        ev("The developer states that attacks exploiting this vulnerability have been observed.", "JVN (CVE-2026-125615)", JVN73),
        ev("The developer states that attacks exploiting CVE-2026-144980 have been observed.", "JVN", JVN87),
        ev("based on evidence of active exploitation.", "CISA", CISA),
    ],
    "region_nexus": "global; JPCERT/CC-coordinated; no Swiss deployment known",
    "primary_sector_nexus": "indirect (web CMS; public-sector use not established)",
    "sector": "public-sector",
    "cves": ["CVE-2026-125615", "CVE-2026-144980", "CVE-2026-139968", "CVE-2026-154040", "CVE-2026-150519"],
    "techniques": ["T1190", "T1059"],
    "affected_products": ["Six Apart Movable Type", "Movable Type Premium", "Alfasado PowerCMS"],
    "entity_keys": [],
    "new_entities": [{"key": "product:movable-type", "type": "product", "name": "Movable Type", "aliases": ["Movable Type Premium", "Movable Type Advanced"],
                      "summary": "Six Apart's web content management system; its installation wizard and Data API flaws of December 2026 were exploited (Six Apart, 2026-12-22)."}],
    "relation_suggestions": [],
    "verification": "MULTI-SOURCE",
    "confidence": "HIGH",
    "novelty": "new",
    "extended_notes": "Last fire's drop of CVE-2026-144980 had the reopen condition 'exploitation of the code-execution flaw': CVE-2026-125615 (command execution, 2026-12-01) is exploited and in KEV, so the condition is met. CISA-ADP SSVC: active for 125615 and 144980, none for 139968/154040/150519. Cloud Edition was fixed by the vendor on 2026-12-01 and 2026-12-22; JVN does not list the MovableType.net SaaS as affected.",
    "cve_table": [
        cve("CVE-2026-125615", "Movable Type (mt-wizard.cgi), PowerCMS", "9.8 (CVSS 3.0) / 9.3 (4.0), CNA JPCERT", None, "added 2026-12-23", "yes: vendor observed attacks; KEV", "MT 9.3.1-, 9.0.11-, 8.8.7-, Premium MT8 2.19-, EOL 3.3+; PowerCMS 7.2-, 6.84-, 5.44-", MT_FIX1 + "; PowerCMS: delete mt-wizard.cgi (vendor notice)", "OS command injection", "network", "none", JVN73),
        cve("CVE-2026-144980", "Movable Type (Data API list endpoints)", "7.5 (CVSS 3.0) / 8.7 (4.0), CNA JPCERT", None, "added 2026-12-23", "yes: vendor observed attacks; KEV", "MT 9.3.2-, 9.0.12-, 8.8.8-, Premium MT8 2.20-, EOL 5.1+", MT_FIX2, "observable discrepancy / information disclosure", "network", "none", JVN87),
        cve("CVE-2026-139968", "Movable Type (Listing Framework)", "9.8 (CVSS 3.0) / 9.3 (4.0), CNA JPCERT", None, "no", "no statement of exploitation", "as CVE-2026-144980", MT_FIX2, "code injection (Perl)", "network", "none", JVN87),
        cve("CVE-2026-154040", "Movable Type (content field listing framework)", "7.3 (CVSS 3.0) / 6.9 (4.0)", None, "no", "no statement of exploitation", "as CVE-2026-144980", MT_FIX2, "SQL injection", "network", "none", JVN87),
        cve("CVE-2026-150519", "Movable Type (Data API password reset)", "5.3 (CVSS 3.0) / 6.9 (4.0)", None, "no", "no statement of exploitation", "as CVE-2026-144980", MT_FIX2, "e-mail content injection", "network", "none", JVN87),
    ],
})

# ---------------- 2 CatDV ----------------
EU441 = "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503"
EU442 = "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494"
NOTES = "https://www.squarebox.com/download/ServerReleaseNotes.html"
items.append({
    "title": "Quantum CatDV Server: CISA adds both CVE-2026-156441 and the authenticated SQL injection CVE-2026-156442 to KEV",
    "sources": [
        src(CISA, "CISA", "2026-12-23"),
        src(EU442, "ENISA EUVD", "2026-12-21", "corroborating"),
        src(EU441, "ENISA EUVD", "2026-12-21", "corroborating"),
        src(NOTES, "Quantum (Square Box) CatDV Server release notes", "2026-12-04", "corroborating"),
    ],
    "discovery_trace": "first seen at: cisa-kev and the CISA alert -> ENISA EUVD-2026-162494 (and -162503, also in the revision watch) -> vendor release notes (the vendor's security-bulletin page names no CVE)",
    "summary": (
        "CISA added both CatDV Server flaws to KEV on 2026-12-23 on evidence of active exploitation, and EUVD now flags both as exploited since that date. The new one, CVE-2026-156442 (CNA CVSS 3.1 7.7), lets an authenticated user degrade confidentiality and integrity; CISA's KEV name is SQL command injection, and the record says it was exploited in December 2026. "
        "Affected: CatDV Server before 10.8.1; the vendor's 10.8.1 release notes call it a mandatory critical security fix. Because CVE-2026-156441 lets an unauthenticated attacker create accounts, including administrators, the authentication prerequisite of 156442 is not a real barrier on an unpatched server (assessment). "
        "What to do: upgrade to 10.8.1, audit accounts, and treat accounts created before the upgrade as potentially attacker-controlled when reviewing database activity."
    ),
    "claims": [
        cl("CISA added CatDV CVE-2026-156441 to KEV on 2026-12-23", "fact", "CISA", CISA, "Quantum CatDV Server Missing Authentication for Critical Function Vulnerability"),
        cl("CISA added CatDV CVE-2026-156442 (SQL injection) to KEV on 2026-12-23", "fact", "CISA", CISA, "Quantum CatDV Server Improper Neutralization of Special Elements used in an SQL Command Vulnerability"),
        cl("CVE-2026-156442 lets authenticated users degrade confidentiality and integrity and was exploited in December 2026", "claim", "CNA record via ENISA EUVD", EU442, "Quantum CatDV Server before 10.8.1 allows authenticated users to degrade confidentiality and integrity via the network, as exploited in the wild in December 2026."),
        cl("EUVD marks CVE-2026-156442 exploited since 2026-12-23", "claim", "ENISA EUVD", EU442, "Exploited since Dec 23, 2026"),
        cl("CVE-2026-156441 lets a remote attacker create an administrator account", "claim", "CNA record via ENISA EUVD", EU441, "A remote attacker can create an account (e.g., an administrator user account) and use it to obtain authenticated access to the application, as exploited in the wild in December 2026."),
        cl("10.8.1 is a mandatory critical security fix release", "fact", "Quantum", NOTES, "Mandatory critical security fix release. All users should upgrade to this version ASAP."),
    ],
    "evidence": [
        ev("as exploited in the wild in December 2026.", "CNA record via ENISA EUVD", EU442),
        ev("based on evidence of active exploitation.", "CISA", CISA),
    ],
    "region_nexus": "global; media-asset management, used in broadcast and public communications departments",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-156442", "CVE-2026-156441"],
    "techniques": ["T1190"],
    "affected_products": ["Quantum CatDV Server"],
    "entity_keys": ["product:quantum-catdv-server"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "MULTI-SOURCE",
    "confidence": "HIGH",
    "novelty": "update-of:2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited",
    "cve_table": [
        cve("CVE-2026-156442", "Quantum CatDV Server", "7.7 (CVSS 3.1, CNA MITRE)", "0.46 (EUVD display)", "added 2026-12-23", "yes (KEV; CNA record)", "before 10.8.1", "10.8.1", "SQL injection", "network", "high privileges (CVSS PR:H)", EU442),
        cve("CVE-2026-156441", "Quantum CatDV Server", "9.1 (CVSS 3.1, CNA)", "0.82 (EUVD display)", "added 2026-12-23", "yes (KEV; CNA record)", "before 10.8.1", "10.8.1", "missing authentication (account creation)", "network", "none", EU441),
    ],
})

# ---------------- 3 NFS2ROOT ----------------
UCVE = "https://ubuntu.com/security/CVE-2026-99362"
U9900 = "https://ubuntu.com/security/notices/USN-9900-1"
U9907 = "https://ubuntu.com/security/notices/USN-9907-1"
items.append({
    "title": "Ubuntu ships fixed generic kernels for NFS2ROOT (CVE-2026-99362) on 24.04 LTS and 22.04 LTS",
    "sources": [
        src(UCVE, "Ubuntu", "2026-12-23"),
        src(U9900, "Ubuntu", "2026-12-23", "corroborating"),
        src(U9907, "Ubuntu", "2026-12-23", "corroborating"),
    ],
    "discovery_trace": "first seen at: revision watch (ubuntu.com/security/CVE-2026-99362 changed since 2026-12-23T0355Z-intel) -> Ubuntu USN-9900-1 and USN-9907-1",
    "summary": (
        "The entry's advice that generic Ubuntu 24.04 LTS and 22.04 LTS kernels list no fix is out of date. Ubuntu's CVE page, updated 2026-12-23, lists 24.04 LTS noble fixed in 6.8.0-163.163 and 22.04 LTS jammy fixed in 5.15.0-217.227; USN-9900-1 and USN-9907-1 of the same day ship these generic kernels. "
        "The page also shows fixes for 20.04, 18.04 and 16.04 kernels. Action change: install the fixed kernel and reboot on NFS servers running generic Ubuntu kernels; the TCP 2049 restriction remains the fallback until then."
    ),
    "claims": [
        cl("Ubuntu CVE page was last updated 23 December 2026", "fact", "Ubuntu", UCVE, "Last updated 23 December 2026"),
        cl("24.04 LTS noble generic kernel fixed in 6.8.0-163.163", "fact", "Ubuntu", UCVE, "24.04 LTS noble | Fixed in 6.8.0-163.163"),
        cl("22.04 LTS jammy generic kernel fixed in 5.15.0-217.227", "fact", "Ubuntu", UCVE, "22.04 LTS jammy | Fixed in 5.15.0-217.227"),
        cl("USN-9900-1 ships linux-image-6.8.0-163-generic", "fact", "Ubuntu", U9900, "linux-image-6.8.0-163-generic"),
        cl("USN-9907-1 ships linux-image-5.15.0-217-generic", "fact", "Ubuntu", U9907, "linux-image-5.15.0-217-generic"),
    ],
    "evidence": [],
    "region_nexus": "global",
    "primary_sector_nexus": "indirect (Linux NFS servers)",
    "sector": "public-sector",
    "cves": ["CVE-2026-99362"],
    "techniques": ["T1210"],
    "affected_products": ["Linux kernel (nfsd)", "Ubuntu"],
    "entity_keys": ["product:linux-kernel", "product:ubuntu"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "HIGH",
    "novelty": "update-of:2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root",
    "cve_table": [
        cve("CVE-2026-99362", "Ubuntu linux kernel (nfsd)", "see entry", None, "see entry", "see entry", "generic kernels before 6.8.0-163.163 (24.04) and 5.15.0-217.227 (22.04)", "24.04: 6.8.0-163.163; 22.04: 5.15.0-217.227; 20.04: 5.4.0-259.279; 18.04: 4.15.0-275.287", "heap overflow", "network", "none", UCVE),
    ],
})

# ---------------- 4 NemesIIS Hyper-V ----------------
MSRC = "https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748"
items.append({
    "title": "Microsoft: the December .NET Framework update for NemesIIS (CVE-2026-142748) was not offered to Hyper-V systems until 2026-12-23",
    "sources": [src(MSRC, "Microsoft (MSRC)", "2026-12-23")],
    "discovery_trace": "first seen at: revision watch (MSRC record revised 2026-12-23, version 2.2) -> primary, same page",
    "summary": (
        "Microsoft revised CVE-2026-142748 on 2026-12-23: the December 2026 security updates that fix it were not being offered to Hyper-V systems, and the update offering metadata has been corrected. Hosts that already installed the December update need nothing further; those that have not should install it. "
        "Action: confirm that Hyper-V systems running an affected .NET Framework actually received the December update rather than relying on an 'up to date' status from before the metadata fix."
    ),
    "claims": [
        cl("The December 2026 updates for CVE-2026-142748 were not offered to Hyper-V systems", "fact", "Microsoft", MSRC, "The December 2026 security updates that address this vulnerability were not being offered to Hyper-V systems."),
        cl("Microsoft corrected the update offering metadata", "fact", "Microsoft", MSRC, "Microsoft has updated the update offering metadata to correct this issue."),
        cl("Systems without the December update should install it", "fact", "Microsoft", MSRC, "If you have not yet installed the December 2026 security updates, install them as part of your regular security update process."),
    ],
    "evidence": [ev("The December 2026 security updates that address this vulnerability were not being offered to Hyper-V systems.", "Microsoft MSRC", MSRC)],
    "region_nexus": "global",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-142748"],
    "techniques": ["T1190"],
    "affected_products": ["Microsoft .NET Framework", "Hyper-V systems"],
    "entity_keys": ["product:microsoft-net-framework"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "HIGH",
    "novelty": "update-of:2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net",
    "cve_table": [
        cve("CVE-2026-142748", ".NET Framework", "see entry", None, "see entry", "yes (already in entry)", "see entry", "December 2026 security updates (now offered to Hyper-V)", "code injection", "network", "none", MSRC),
    ],
})

# ---------------- 5 QEMU vhost-net ----------------
PVE = "https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/post-879002"
QEMU = "https://gitlab.com/qemu-project/qemu/-/work_items/4940"
RH = "https://access.redhat.com/security/cve/CVE-2026-137688"
DEB = "https://security-tracker.debian.org/tracker/CVE-2026-137688"
UB = "https://ubuntu.com/security/CVE-2026-137688"
BSI = "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5512"
items.append({
    "title": "QEMU vhost-net use-after-free (CVE-2026-137688): root in a KVM guest can reach host root; Proxmox fix out, Red Hat and Debian packages not yet fixed",
    "sources": [
        src(PVE, "Proxmox", "2026-12-23"),
        src(QEMU, "QEMU issue tracker (reporter, ozgun kultekin / wakefield.co)", "2026-12-22"),
        src(RH, "Red Hat", "2026-12-22", "corroborating"),
        src(DEB, "Debian Security Tracker", "2026-12-22", "corroborating"),
        src(UB, "Ubuntu", "2026-12-22", "corroborating"),
        src(BSI, "BSI CERT-Bund", "2026-12-22", "corroborating"),
    ],
    "discovery_trace": "first seen at: proxmox-psa (thread posts of 2026-12-23) and bsi-de WID-SEC-2026-5512 -> primary: Proxmox PSA-2026-00148-1 and the reporter's QEMU work item 4940 -> Red Hat, Debian and Ubuntu CVE pages",
    "summary": (
        "Root inside a KVM guest with a virtio-net NIC on vhost-net, the libvirt and Proxmox VE default, can make the host's vhost worker write into a vring QEMU has freed and so corrupt QEMU memory (CWE-416; Red Hat CNA CVSS 3.1 8.2, Important). "
        "The reporter states they turned this into code execution in QEMU and host root on stock Proxmox VE 9.2 (QEMU runs as root without seccomp), Debian 13, Ubuntu 26.04 and AlmaLinux 10.2 (with a libvirt bug); trigger programs are attached to the issue, the code-execution and host-root exploits are not. "
        "Proxmox fixed it in pve-qemu-kvm 11.1.3-5 (PSA-2026-00148-1, 2026-12-23). Red Hat lists RHEL 8, 9 and 10 qemu-kvm and OpenShift CoreOS as affected with no fix and no usable mitigation, says code execution has been demonstrated, and notes that libvirt sVirt confinement limits an escape to the QEMU context; RHEL 6, 7 and 8.4 are unaffected (introduced in QEMU 5.1.0). "
        "Debian lists bookworm, trixie and sid vulnerable and unfixed; Ubuntu shows 'needs evaluation'. CISA-ADP SSVC records no exploitation."
    ),
    "claims": [
        cl("A QEMU vhost-net bug can modify arbitrary QEMU memory and yield code execution as root on the host (Proxmox)", "claim", "Proxmox", PVE, "A bug in QEMU's handling of vhost-net buffers shared between the guest and host could be exploited to modify arbitrary memory of the QEMU process, resulting in code execution as root on the host."),
        cl("Proxmox fix is pve-qemu-kvm 11.1.3-5 or later", "fact", "Proxmox", PVE, "pve-qemu-kvm >= 11.1.3-5"),
        cl("The issue was reported privately by ozgun kultekin, wakefield", "fact", "Proxmox", PVE, "The issue was privately reported by ozgun kultekin, wakefield (wakefield.co)."),
        cl("Root in a guest with virtio-net on vhost-net (default) can drive writes into a freed vring", "claim", "reporter (QEMU work item)", QEMU, "Root in a KVM guest with a virtio-net NIC on vhost-net (the libvirt and Proxmox VE default) can make the host kernel's vhost worker keep writing into a vring that QEMU has freed."),
        cl("Code-execution and host-root programs are not attached to the issue", "fact", "reporter (QEMU work item)", QEMU, "The guest programs for code execution and host root are not attached because this issue will become public."),
        cl("Red Hat: code execution in the QEMU process has been demonstrated, including on SELinux-enabled builds", "claim", "Red Hat", RH, "Exploitation resulting in code execution in the QEMU process has been demonstrated, including on distributions that ship SELinux-enabled builds."),
        cl("Red Hat lists no usable mitigation", "fact", "Red Hat", RH, "Mitigation for this issue is either not available or the currently available options do not meet the Red Hat Product Security criteria"),
        cl("Under libvirt sVirt confinement an escape gains only the confined context", "assessment", "Red Hat", RH, "A guest that escapes into the QEMU process therefore gains only the privileges of this confined context"),
        cl("RHEL 6, 7 and 8.4 are not affected (introduced in QEMU 5.1.0)", "fact", "Red Hat", RH, "Red Hat Enterprise Linux 6, 7, and 8.4 are not affected because the affected behavior was introduced in QEMU 5.1.0."),
        cl("Debian's unstable qemu source is unfixed", "fact", "Debian", DEB, "qemu | source | (unstable) | (unfixed)"),
        cl("Ubuntu 24.04 LTS qemu status is needs evaluation", "fact", "Ubuntu", UB, "24.04 LTS noble | Needs evaluation"),
    ],
    "evidence": [
        ev("resulting in code execution as root on the host.", "Proxmox", PVE),
        ev("Exploitation resulting in code execution in the QEMU process has been demonstrated", "Red Hat", RH),
    ],
    "region_nexus": "global; KVM/Proxmox virtualisation is common in cantonal and communal IT",
    "primary_sector_nexus": "indirect (virtualisation platform)",
    "sector": "public-sector",
    "cves": ["CVE-2026-137688"],
    "techniques": ["T1611"],
    "affected_products": ["QEMU", "Proxmox VE", "Red Hat Enterprise Linux", "Debian", "Ubuntu"],
    "entity_keys": ["product:proxmox-ve"],
    "new_entities": [{"key": "product:qemu", "type": "product", "name": "QEMU", "aliases": [], "summary": "Open-source machine emulator used as the device-model process of KVM and Proxmox VE virtual machines."}],
    "relation_suggestions": [],
    "verification": "MULTI-SOURCE",
    "confidence": "HIGH",
    "novelty": "new",
    "extended_notes": "Exposure: any KVM host running virtio-net on vhost-net with untrusted or multi-tenant guests. Agent inference, stated by no source: switching a guest's netdev to userspace virtio (vhost=off) avoids the vhost-net path; the reporter's patch also falls back to userspace when a ring is not in guest RAM. The same BSI advisory lists five further QEMU device-emulation CVEs (xHCI, e1000, virtio-pci, virtio-gpu, rtl8139) with issue links, not triaged further. Proxmox Mail Gateway posted PSA-2026-00146-1 (pmg-api below 9.1.12, local privilege escalation) and PSA-2026-00147-1 (SpamAssassin 4.0.3) the same day: patch cycle (no code execution from a mail message in SpamAssassin's list).",
    "cve_table": [
        cve("CVE-2026-137688", "QEMU vhost-net", "8.2 (CVSS 3.1, CNA Red Hat) AV:L/PR:H/S:C", None, "no", "no (SSVC none); PoC triggers public, exploits withheld", "QEMU 5.1.0 and later (Red Hat); PVE pve-qemu-kvm before 11.1.3-5", "pve-qemu-kvm 11.1.3-5; none yet for RHEL, Debian", "use-after-free, guest-to-host escape", "local (from guest)", "guest root", PVE),
    ],
})

# ---------------- 6 Evidian ----------------
CERTFR = "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1751/"
CCB = "https://ccb.belgium.be/advisories/warning-critical-authentication-bypass-vulnerability-evidian-web-access-manager-patch"
items.append({
    "title": "Evidian Web Access Manager FIDO2 registration flaw: CERT-FR says it knows of exploitation dating to 5 December 2026",
    "sources": [
        src(CERTFR, "CERT-FR", "2026-12-23"),
        src(CCB, "Centre for Cybersecurity Belgium", "2026-12-23", "corroborating"),
    ],
    "discovery_trace": "first seen at: anssi-fr feed (CERTFR-2026-AVI-1751) -> primary, same advisory; ccb-belgium listing -> CCB warning of 2026-12-23",
    "summary": (
        "CERT-FR's advisory of 2026-12-23 carries an exploitation table: it has knowledge of exploitation dated 5 December 2026, marked validated, for CVE-2026-146670 in Evidian Web Access Manager 9.0.7.5 to 9.0.9.10. The store entry says no exploitation was reported; that is now superseded. "
        "The flaw lets an unauthenticated party register a FIDO2 authenticator on any existing account and sign in as that user. CCB relays Evidian's recommendation to audit the WebAuthn credential store and revoke illegitimate FIDO2 credentials, lists SaaS as affected up to 14/12/2026 and recommends patching and monitoring. "
        "Raise priority and hunt FIDO2 registrations since at least 5 December 2026 on affected deployments, including SaaS tenants (assessment: patching does not remove attacker-registered authenticators)."
    ),
    "claims": [
        cl("CERT-FR has knowledge of exploitation dated 5 December 2026, validated", "claim", "CERT-FR", CERTFR, "Exploitation | 5 décembre 2026 | Le CERT-FR à connaissance d'exploitation | Validé"),
        cl("Affects WAM 9.0.7.5 to 9.0.9.10", "fact", "CERT-FR", CERTFR, "Web access manager versions 9.0.7.5 antérieures ou égales à 9.0.9.10"),
        cl("An attacker can register a FIDO2 authenticator under their control on any existing account", "fact", "CCB", CCB, "CVE-2026-146670 allows a remote attacker to register a FIDO2 authenticator under their control on any existing account and then log in as that user"),
        cl("Evidian recommends auditing the WebAuthn credential store and revoking illegitimate credentials", "fact", "CCB relaying Evidian", CCB, "Evidian also recommends auditing the WebAuthn credential store and revoking any illegitimate FIDO2 credentials."),
    ],
    "evidence": [
        ev("Le CERT-FR à connaissance d'exploitation", "CERT-FR (exploitation row dated 5 December 2026)", CERTFR),
    ],
    "region_nexus": "France-based vendor; French and Belgian authority advisories; web access management in public administrations",
    "primary_sector_nexus": "indirect (identity front end)",
    "sector": "public-sector",
    "cves": ["CVE-2026-146670"],
    "techniques": ["T1190", "T1098.005"],
    "affected_products": ["Evidian Web Access Manager"],
    "entity_keys": ["product:evidian-web-access-manager"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-NATIONAL-CERT",
    "confidence": "HIGH",
    "novelty": "update-of:2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated",
    "extended_notes": "Not citable (CVE per-CVE record, CNA OCD; CERT-FR points readers to it for workarounds): the record lists a temporary workaround (rewrite rule blocking requests matching .*xpadmin/webauthn/api/.* on each WAM Authentication Server, lock the 'WebAuthn registration' service, audit WebAuthn credentials; this disables WebAuthn) and on-premise fixed builds 9.0.10.8 E10 HotFix 2, 9.0.10.9 PL1 HF4, 9.0.10.12 PL2 HF8, 9.0.10.14 PL3 HF6, 9.0.10.15 PL4 HF2 (the entry says no public on-premise fix). CISA-ADP SSVC still says exploitation none as of 2026-12-23 (contradiction with CERT-FR).",
    "cve_table": [
        cve("CVE-2026-146670", "Evidian Web Access Manager", "9.8 (3.1) / 9.3 (4.0), CNA OCD", None, "no", "yes per CERT-FR (5 December 2026)", "on-prem 9.0.7.5 to 9.0.9.10; SaaS up to 2026-12-14", "vendor advisory needs login", "missing authentication / authorization bypass", "network", "none", CERTFR),
    ],
})

# ---------------- 7 Forgejo ----------------
EUF = "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-166430"
FNOTES = "https://codeberg.org/forgejo/forgejo/src/branch/forgejo/release-notes-published/17.0.5.md"
FPOST = "https://floss.social/@forgejo/117831604053194879"
items.append({
    "title": "Forgejo pull_request_target flaw (CVE-2026-159194, CVSS 9.9) exploited in the wild; 17.0.5 and 15.0.15 released 2026-12-23",
    "sources": [
        src(FNOTES, "Forgejo", "2026-12-23"),
        src(FPOST, "Forgejo (official account)", "2026-12-22", "corroborating"),
        src(EUF, "ENISA EUVD", "2026-12-24", "corroborating"),
    ],
    "discovery_trace": "first seen at: enisa-euvd window (EUVD-2026-166430) -> primary: Forgejo 17.0.5 release notes, URL " + FNOTES + " -> Forgejo post, URL " + FPOST,
    "summary": (
        "Forgejo before 15.0.15 and 16.x before 17.0.5 let a pull request use an unintended Git reference as its base branch, so that an attacker-supplied workflow ran under the pull_request_target event with access to repository secrets (CVE-2026-159194, CNA CVSS 3.1 9.9, low privileges). "
        "Forgejo warned on 2026-12-22 that a sign-in is required and that Forgejo Actions was the path; the CVE record says it was exploited in the wild in December 2026, and Codeberg said a Forgejo contributor used an exploit against the Forgejo organisation there (no other users or organisations affected on Codeberg). "
        "Fixed in 17.0.5 and 15.0.15 (released 2026-12-23). Until upgraded, set ENABLED=false in the [actions] section. The same release notes say issue-index search also needs a rebuild for bleve, elasticsearch and meilisearch indexers, and fix an SSH principal filtering flaw. "
        "Response: rotate secrets exposed to Actions workflows and review pull requests with unusual base references (assessment)."
    ),
    "claims": [
        cl("An attacker-supplied workflow with pull_request_target could run with access to repository secrets", "fact", "Forgejo", FNOTES, "it was possible to execute an attacker-supplied workflow with a `pull_request_target` event, which provided an arbitrary workflow with access to repository secrets"),
        cl("Forgejo warned of an unpatched vulnerability requiring sign-in through Actions", "claim", "Forgejo", FPOST, "There's an unpatched vulnerability affecting Forgejo instances (the malicious actor must sign-in to exploit) through Forgejo Actions."),
        cl("Temporary mitigation: disable Forgejo Actions with ENABLED=false", "fact", "Forgejo", FPOST, "disable Forgejo Actions until a fix is available by setting configuration option `ENABLED=false` in the `[actions]` section"),
        cl("Codeberg: a contributor used an exploit against the Forgejo organisation; no others affected on Codeberg", "claim", "Codeberg", FPOST, "A Forgejo contributor found and used a security exploit against the Forgejo organisation on Codeberg. No other organisations or users on Codeberg have been affected."),
        cl("Exploited in the wild in December 2026", "claim", "CNA record via ENISA EUVD", EUF, "as exploited in the wild in December 2026."),
        cl("Affected before 15.0.15 and 16.x before 17.0.5", "fact", "ENISA EUVD", EUF, "Forgejo before 15.0.15 and 16.x before 17.0.5 allows execution of an attacker-supplied workflow with a pull_request_target event"),
    ],
    "evidence": [
        ev("as exploited in the wild in December 2026.", "CNA record via ENISA EUVD", EUF),
        ev("A Forgejo contributor found and used a security exploit against the Forgejo organisation on Codeberg.", "Codeberg (quoted in Forgejo's post)", FPOST),
    ],
    "region_nexus": "global; self-hosted Git forge used by public-sector and research teams in Europe (not established for Switzerland)",
    "primary_sector_nexus": "indirect",
    "sector": "public-sector",
    "cves": ["CVE-2026-159194"],
    "techniques": ["T1677", "T1190"],
    "affected_products": ["Forgejo"],
    "entity_keys": [],
    "new_entities": [{"key": "product:forgejo", "type": "product", "name": "Forgejo", "aliases": [], "summary": "Self-hosted Git forge with Forgejo Actions CI (fork of Gitea)."}],
    "relation_suggestions": [],
    "verification": "MULTI-SOURCE",
    "confidence": "HIGH",
    "novelty": "new",
    "extended_notes": "The one use of an exploit any source read describes is by a Forgejo contributor against the Forgejo organisation on Codeberg (Codeberg states no other organisations or users there were affected); 'exploited in the wild' is the CNA's wording and no source read reports a criminal campaign. Forgejo 17.0.4 and 15.0.14 (2026-12-17) fixed a separate RCE, with a continuing repository-init write-path fix in this release.",
    "cve_table": [
        cve("CVE-2026-159194", "Forgejo (Actions)", "9.9 (CVSS 3.1, CNA MITRE)", "0.0 (EUVD display)", "no", "yes per CNA record", "before 15.0.15; 16.0.0 before 17.0.5", "15.0.15, 17.0.5", "workflow injection via PR base reference", "network", "low privileges (sign-in)", EUF),
    ],
})

# ---------------- 8 YOOtheme ----------------
CL = "https://yootheme.com/support/yootheme-pro/changelog"
MS = "https://mysites.guru/blog/yootheme-pro-5-0-60-security-release/"
items.append({
    "title": "YOOtheme Pro: unauthenticated PHP function execution on Joomla (CVE-2026-154967, CVSS 4.0 9.3) fixed in 5.0.60 and 4.5.38",
    "sources": [
        src(CL, "YOOtheme", "2026-12-23"),
        src(MS, "mySites.guru", "2026-12-23", "corroborating"),
    ],
    "discovery_trace": "first seen at: mysites-guru feed and enisa-euvd window (EUVD-2026-165940) -> primary: YOOtheme changelog, URL " + CL + " -> mySites.guru analysis, URL " + MS,
    "summary": (
        "A guest could make a Joomla site with YOOtheme Pro run a PHP function of the guest's choosing: in 5.0.59 the customizer route handed a preview session token to anyone, and the layout submitted with it could name a PHP function in a GraphQL 'call' directive (CVE-2026-154967, Joomla CNA CVSS 4.0 9.3). "
        "mySites.guru confirmed it on default installs of 5.0.36 and 5.0.59; 5.0.60 failed the same test. Affected 4.5.0-4.5.36 and 5.0.0-5.0.59; fixed 5.0.60, 4.5.38 (4.5.37 has a fatal error) and 5.1.0 Beta 4; WordPress sites need 5.0.60 too. Joomla 3 sites on 4.5.x get no update prompt and need the zip installed by hand. No setting protects an unpatched site. "
        "mySites.guru knows of no exploitation as of 2026-12-23 and advises checking each site for files that should not be there, because no login was needed. A test on 4.5.35 found no way for a guest to obtain a token, but the CVE record scores both lines the same. The release also fixes three medium flaws."
    ),
    "claims": [
        cl("5.0.60 released 23 December 2026", "fact", "YOOtheme", CL, "5.0.60 – December 23, 2026"),
        cl("5.0.60 fixes CVE-2026-154967, insufficient validation of directives in GraphQL queries", "fact", "YOOtheme", CL, "CVE-2026-154967: Fix insufficient validation of directives in GraphQL queries"),
        cl("A visitor with no account could make the site run a chosen PHP function", "claim", "mySites.guru", MS, "a visitor with no account could make the site run a PHP function of the visitor's choosing"),
        cl("In 5.0.59 the customizer route signed a session token for whoever asked", "claim", "mySites.guru", MS, "In 5.0.59 the customizer’s own route signed a session token for whoever asked, guests included"),
        cl("Joomla CNA scores it 9.3 for 5.0.0-5.0.59 and 4.5.0-4.5.36", "fact", "mySites.guru", MS, "9.3 Critical, for 5.0.0 to 5.0.59 and for 4.5.0 to 4.5.36."),
        cl("4.5.x line: install 4.5.38", "fact", "mySites.guru", MS, "On the 4.5.x line, install 4.5.38."),
        cl("WordPress sites need 5.0.60", "fact", "mySites.guru", MS, "WordPress sites running YOOtheme Pro need 5.0.60 too."),
        cl("No exploitation known as of 23 December 2026", "claim", "mySites.guru", MS, "We know of no reports of exploitation as of 23 December 2026."),
        cl("Check sites for files that should not be there", "fact", "mySites.guru", MS, "Because no login was needed, check each site afterwards for files that should not be there."),
    ],
    "evidence": [
        ev("a visitor with no account could make the site run a PHP function of the visitor's choosing", "mySites.guru", MS),
        ev("We know of no reports of exploitation as of 23 December 2026.", "mySites.guru", MS),
    ],
    "region_nexus": "global; Joomla is widely used by communal and association websites in Europe",
    "primary_sector_nexus": "indirect (public-facing websites)",
    "sector": "public-sector",
    "cves": ["CVE-2026-154967"],
    "techniques": ["T1190", "T1059"],
    "affected_products": ["YOOtheme Pro for Joomla", "YOOtheme Pro for WordPress"],
    "entity_keys": ["product:yootheme-pro-for-joomla"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "MULTI-SOURCE",
    "confidence": "HIGH",
    "novelty": "new",
    "extended_notes": "Pre-auth code execution on public websites with a public technique description: meets PD-11(b) mechanics, no scanning seen. The same mySites.guru page notes that sites below 5.0.53 are also open to October's CVE-2026-102785 (unauthenticated remote code execution, CVSS 10.0); the store has no entry for it.",
    "cve_table": [
        cve("CVE-2026-154967", "YOOtheme Pro", "9.3 (CVSS 4.0, CNA Joomla)", None, "no", "no reports as of 2026-12-23", "4.5.0-4.5.36; 5.0.0-5.0.59", "5.0.60; 4.5.38; 5.1.0 Beta 4", "PHP function execution via GraphQL directive", "network", "none", CL),
    ],
})

# ---------------- 9 LemonLDAP ----------------
P = "https://seclists.org/oss-sec/2026/q4/1305"
C = "https://seclists.org/oss-sec/2026/q4/1304"
DL = "https://lemonldap-ng.org/download.html"
L_AFF = "2.0.x-2.16.10, 2.17.0-2.21.6, 2.22.0-2.23.x (ranges vary by CVE)"
L_FIX = "2.16.11, 2.21.7, 2.24.0"


def lc(c, what, auth, affected=L_AFF):
    return cve(c, "LemonLDAP::NG", None, None, "no", "no statement of exploitation", affected, L_FIX, what, "network", auth, P)


items.append({
    "title": "LemonLDAP::NG SSO: 16 flaws fixed, including unsigned SAML response acceptance and an unauthenticated LDAP/AD password reset under non-default settings",
    "sources": [
        src(P, "CPAN Security Group (oss-security)", "2026-12-23"),
        src(C, "CPAN Security Group (oss-security)", "2026-12-23", "corroborating"),
        src(DL, "LemonLDAP::NG", "2026-12-23", "corroborating"),
    ],
    "discovery_trace": "first seen at: oss-security (seclists 1305 and 1304) -> primary: CPAN Security Group (CNA) advisories, project download page for release numbers",
    "summary": (
        "The CPAN Security Group published 14 Portal and 2 Common CVEs for the LemonLDAP::NG single sign-on server. The serious ones: the portal accepts unsigned SAML responses from identity providers loaded from federation metadata with no matching template, so an unauthenticated attacker can post a forged response and log in as any user (CVE-2026-156971); "
        "with portalRequireOldPassword disabled (default is 1) an unauthenticated POST sets the LDAP or AD password of any user (CVE-2026-156972); a mandatory second factor can be bypassed by replaying a login token when self-registration is on (CVE-2026-135672); a CAS service ticket can be exchanged for one valid at any other CAS service (CVE-2026-135680); "
        "one-time tokens are predictable at the default tokenUseGlobalStorage=0 (CVE-2026-156975); and the Slave module's shared secret is treated as a regular expression (CVE-2026-156976). Fixed in 2.16.11, 2.21.7 and 2.24.0. No CVSS score and no exploitation statement are given."
    ),
    "claims": [
        cl("Portal accepts unsigned SAML responses from federation-loaded IdPs without a matching template", "fact", "CPAN Security Group", P, "accept unsigned SAML responses from Identity Providers loaded from federation metadata without a matching template."),
        cl("An unauthenticated attacker can log in as any user with a forged unsigned response", "claim", "CPAN Security Group", P, "An unauthenticated attacker can post a forged, unsigned response and log in as any user."),
        cl("Workaround: federation template with Check SSO message signature enabled", "fact", "CPAN Security Group", P, "declare a federation template with \"Check SSO message signature\" enabled"),
        cl("Unauthenticated attacker can set any user's password with one POST when portalRequireOldPassword is disabled", "claim", "CPAN Security Group", P, "An unauthenticated attacker can set the password of any user with a single POST request. portalRequireOldPassword defaults to 1."),
        cl("Mandatory second factor bypass needs password, self-registration", "fact", "CPAN Security Group", P, "Only deployments that require a second factor and enable second factor self-registration are affected."),
        cl("A CAS service ticket can be exchanged for one valid at any other CAS service", "fact", "CPAN Security Group", P, "allow a CAS service ticket to be exchanged for a ticket valid for any other CAS service via /cas/proxy"),
        cl("One-time tokens are predictable at the default setting", "fact", "CPAN Security Group", P, "With tokenUseGlobalStorage at its default of 0, a token identifier is a timestamp in seconds followed by a number between 0 and 65535."),
        cl("Slave shared secret is used as a regular expression", "fact", "CPAN Security Group", P, "The received header value is used as a regular expression matched against the secret, so a value such as `.*` is accepted."),
        cl("Fixed versions for the Portal", "fact", "CPAN Security Group", P, "Upgrade to Lemonldap-NG-Portal 2.16.11, 2.21.7 or 2.24.0 or later."),
        cl("Common package also has a varIsInUri rule bypass, fixed in the same releases", "fact", "CPAN Security Group", C, "access rules that use varIsInUri because the expected path is matched"),
        cl("Current stable release is 2.24.0", "fact", "LemonLDAP::NG", DL, "Version 2.24.0"),
    ],
    "evidence": [ev("An unauthenticated attacker can post a forged, unsigned response and log in as any user.", "CPAN Security Group", P)],
    "region_nexus": "global; open-source SSO used by public administrations and universities, particularly French-speaking (not sourced this run)",
    "primary_sector_nexus": "indirect (identity)",
    "sector": "public-sector",
    "cves": ["CVE-2026-156971", "CVE-2026-156972", "CVE-2026-135672", "CVE-2026-135680", "CVE-2026-156975", "CVE-2026-156976", "CVE-2026-156973", "CVE-2026-129497", "CVE-2026-129498", "CVE-2026-129499", "CVE-2026-156974", "CVE-2026-156977", "CVE-2026-156978", "CVE-2026-156981", "CVE-2026-156982", "CVE-2026-156983"],
    "techniques": ["T1190", "T1606.002", "T1098.005"],
    "affected_products": ["LemonLDAP::NG"],
    "entity_keys": [],
    "new_entities": [{"key": "product:lemonldap-ng", "type": "product", "name": "LemonLDAP::NG", "aliases": ["Lemonldap-NG"], "summary": "Open-source web single sign-on and access management server (OW2)."}],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "HIGH",
    "novelty": "new",
    "extended_notes": "Exposure is configuration-dependent: SAML federation metadata without a matching template, portalRequireOldPassword=0, second-factor self-registration, CAS issuer, tokenUseGlobalStorage=0 (default), Slave module without slaveMasterIP. The advisories are from the CNA and no independent exploitation or scoring exists.",
    "cve_table": [
        lc("CVE-2026-156971", "unsigned SAML response accepted", "none"),
        lc("CVE-2026-156972", "unauthenticated LDAP/AD password change", "none"),
        lc("CVE-2026-135672", "mandatory 2FA bypass via token replay", "password"),
        lc("CVE-2026-135680", "CAS ticket reuse across services", "logged-in user's ticket"),
        lc("CVE-2026-156975", "predictable one-time tokens", "none"),
        lc("CVE-2026-156976", "Slave secret regex bypass", "none (direct access)"),
        lc("CVE-2026-156973", "varIsInUri access rule bypass (Common)", "authenticated"),
    ],
})

# ---------------- 10 IBM Verify Identity Access ----------------
I1 = "https://www.ibm.com/support/pages/node/7301976"
I2 = "https://www.ibm.com/support/pages/node/7301977"
items.append({
    "title": "IBM Verify Identity Access / Security Verify Access: unauthenticated command execution (CVE-2026-125351, CVSS 9.8) and authentication bypasses, fixed in 11.0.4 and 10.0.9.5",
    "sources": [
        src(I1, "IBM", "2026-12-21"),
        src(I2, "IBM", "2026-12-21"),
    ],
    "discovery_trace": "first seen at: ibm-support-security-bulletins probe (EUVD records published 2026-12-23) and enisa-euvd window -> primary: IBM bulletins node/7301976 and node/7301977",
    "summary": (
        "IBM's access management and reverse-proxy product has an unauthenticated command execution flaw: improper neutralisation of special elements in a template engine lets a remote unauthenticated attacker run system commands (CVE-2026-125351, CVSS 3.1 9.8). "
        "A second bulletin of 27 CVEs includes authentication bypass through improper certificate validation (CVE-2026-17205, 9.8), impersonation via user-controlled attributes (CVE-2026-16820, 9.1), security token forging (CVE-2026-19495, 9.1), weak cryptographic validation of user data (CVE-2026-13261, 9.1) and Java deserialization code execution (CVE-2026-16995, 9.0). "
        "Affected: Security Verify Access 10.0 to 10.0.9.4 IF1 and Verify Identity Access 11.0 to 11.0.3.2 IF1; fixed in 10.0.9.5 and 11.0.4; IBM lists no workaround. Neither bulletin states exploitation, and CISA-ADP SSVC records none. The product normally sits at the internet edge in front of authenticated applications (assessment), so patch ahead of the regular cycle."
    ),
    "claims": [
        cl("CVE-2026-125351 lets an unauthenticated attacker execute system commands via a template engine", "fact", "IBM", I1, "could allow a remote unauthenticated attacker to execute arbitrary systems commands due to an improper neutralization of special elements used in a template engine."),
        cl("Affected 10.0 - 10.0.9.4 IF1", "fact", "IBM", I1, "IBM Security Verify Access | 10.0 - 10.0.9.4 IF1"),
        cl("Affected 11.0 - 11.0.3.2 IF1", "fact", "IBM", I1, "IBM Verify Identity Access | 11.0 - 11.0.3.2 IF1"),
        cl("Fixed in 11.0.4", "fact", "IBM", I1, "Download IBM Verify Identity Access v11.0.4"),
        cl("Fixed in 10.0.9.5", "fact", "IBM", I1, "Download IBM Security Verify Access v10.0.9.5"),
        cl("No workaround listed", "fact", "IBM", I1, "Workarounds and Mitigations None"),
        cl("Authentication bypass through improper authentication and certificate validation", "fact", "IBM", I2, "could allow a remote attacker to bypass authentication due to improper authentication and certificate validation."),
        cl("Impersonation through user-controlled attributes", "fact", "IBM", I2, "bypass authentication and impersonate other users due to improper validation of user-controlled attributes."),
        cl("Security tokens can be forged", "fact", "IBM", I2, "could allow a remote attacker to forge security tokens due to improper authentication."),
        cl("Java deserialization code execution", "fact", "IBM", I2, "could allow a remote attacker to execute arbitrary code due to unsafe deserialization of Java objects."),
    ],
    "evidence": [ev("could allow a remote unauthenticated attacker to execute arbitrary systems commands", "IBM", I1)],
    "region_nexus": "global; IBM access management is used by public administrations and banks (Swiss deployments not sourced)",
    "primary_sector_nexus": "indirect (identity front end)",
    "sector": "public-sector",
    "cves": ["CVE-2026-125351", "CVE-2026-17205", "CVE-2026-16820", "CVE-2026-19495", "CVE-2026-13261", "CVE-2026-16995"],
    "techniques": ["T1190", "T1059"],
    "affected_products": ["IBM Verify Identity Access", "IBM Security Verify Access"],
    "entity_keys": [],
    "new_entities": [{"key": "product:ibm-verify-identity-access", "type": "product", "name": "IBM Verify Identity Access", "aliases": ["IBM Security Verify Access"], "summary": "IBM web access management and authentication reverse proxy (formerly IBM Security Verify Access)."}],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "HIGH",
    "novelty": "new",
    "extended_notes": "IBM published the bulletins 2026-12-21 (inside the 72 h developing window); the CVE records and EUVD entries are dated 2026-12-23. Severity is the thing to weigh: pre-auth RCE on an identity edge with no exploitation or PoC yet. The appliance bulletin also carries many third-party component fixes (node/7301976 is large).",
    "cve_table": [
        cve("CVE-2026-125351", "IBM Verify Identity Access / Security Verify Access", "9.8 (CVSS 3.1, CNA IBM)", None, "no", "no statement; SSVC none", "10.0-10.0.9.4 IF1; 11.0-11.0.3.2 IF1", "10.0.9.5; 11.0.4", "template injection to command execution", "network", "none", I1),
        cve("CVE-2026-17205", "same (appliance)", "9.8", None, "no", "no statement", "same", "10.0.9.5; 11.0.4", "authentication bypass", "network", "none", I2),
        cve("CVE-2026-16820", "same (appliance)", "9.1", None, "no", "no statement", "same", "10.0.9.5; 11.0.4", "authentication bypass / impersonation", "network", "none", I2),
        cve("CVE-2026-19495", "same (appliance)", "9.1", None, "no", "no statement", "same", "10.0.9.5; 11.0.4", "token forging", "network", "none", I2),
        cve("CVE-2026-13261", "same", "9.1", None, "no", "no statement", "same", "10.0.9.5; 11.0.4", "weak cryptographic validation (certain configurations)", "network", "none", I2),
        cve("CVE-2026-16995", "same (appliance)", "9.0", None, "no", "no statement", "same", "10.0.9.5; 11.0.4", "deserialization code execution", "network", "none (AC:H)", I2),
    ],
})


def row(i, tier, transport, n, ret, note, att=True, h=26):
    r = {"id": i, "tier": tier, "attempted": att, "transport": transport, "horizon_hours": h, "in_horizon_items": n, "returned": ret}
    if note:
        r["note"] = note
    return r


ledger = [
    row("advisories-ncsc-nl", "essential", "probe", 2, 0, "Adobe Photoshop: patch cycle; AEM/AEM Forms: authenticated or no pre-auth 9+, Adobe reports no exploits"),
    row("anssi-fr", "essential", "probe+extract", 2, 1, "Evidian: update item; MongoDB Ops Manager CVE-2026-155101 (pre-auth Global Owner takeover, default self-registration, vendor fix 2026-12-03, SSVC none, internal console) and CVE-2026-159120: dropped, patch cycle, reopen on exploitation or PoC; note CERT-FR lists 8.0.29/9.0.3 as affected while the vendor lists them as fixed"),
    row("bsi-de", "essential", "probe+extract", 31, 1, "QEMU item; Camunda, TeamViewer (local priv-esc), Proxmox (covered), Kibana, OpenProject, SOS JobScheduler, n8n, OpenJPEG, HAProxy, Emacs, OpenShift GitOps, libarchive, OpenTofu, Adobe, Pexip, Snipe-IT, dbus, Semeru, OpenSSL, DB2, SPSS, RHEL Camel, VMware/Apache/Node/kernel updates: patch cycle (authenticated, DoS or no exploitation); Grafana: covered releases"),
    row("cert-eu", "essential", "probe", 0, 0, "probe: quiet (newest 2026-12-21)"),
    row("cert-pl", "essential", "probe", 1, 0, "DRIMO CMS: niche"),
    row("cisa-advisories", "essential", "probe+extract+cisa-csaf", 1, 2, "KEV alert used by items 1 and 2; ICS icsa-26-349-02 (GX Works3 local bypass): dropped"),
    row("cisa-kev", "essential", "bridge:cisa-kev", 4, 2, "4 additions of 2026-12-23 (2 Movable Type, 2 CatDV) all returned"),
    row("enisa-euvd", "essential", "planner window + extract", 55, 4, "Forgejo, CatDV, YOOtheme, IBM items; Mitel CVE-2026-158912/21/23/24 are June MISA-2026-0005 fixes with new ids (no exploitation): dropped; Totolink, Tenda, D-Link, Efence, Gravitee, goshs, XONA, Keras, InsForge and other niche or consumer records: dropped"),
    row("ncsc-ch-security-hub", "essential", "probe", 0, 0, "probe: quiet (newest 2026-12-21)"),
    row("ncsc-uk", "essential", "probe", 0, 0, "probe: quiet (newest 2026-12-16)"),
    row("watchtowr", "essential", "probe", 0, 0, "probe: quiet (newest 2026-11-05)"),
    row("fortinet-psirt", "essential", "probe", 0, 0, "probe: quiet (newest 2026-12-14)"),
    row("msrc-update-guide", "essential", "probe", 0, 0, "probe: quiet, one already cited; NemesIIS revision returned via revision-watch"),
    row("paloalto-psirt", "essential", "probe", 0, 0, "probe: quiet, two already cited"),
    row("aikido-security", "standard", "probe+extract", 1, 0, "ARTEX defence guide: vendor product piece"),
    row("mysites-guru", "standard", "probe+extract", 4, 1, "YOOtheme returned; HikaShop, EasyDiscuss, Quix 6.5.2 (CVE-2026-154968, not exploitable): patch cycle"),
    row("pwn-ai", "standard", "probe", 3, 0, "lastmod-only re-saves"),
    row("searchlight-cyber", "standard", "probe", 1, 0, "covered NemesIIS writeup, listed before"),
    row("shadowserver", "standard", "probe+extract", 1, 0, "NemesIIS honeypot attempt counts only, no new defender fact"),
    row("snyk-research", "standard", "probe", 1, 0, "marketing"),
    row("socket-dev-blog", "standard", "probe+extract", 2, 0, "pyxcp: automotive calibration package, generic loader, no nexus (Part 2 analysis pending); Steam extensions: gaming"),
    row("tenable-research", "standard", "probe+extract", 1, 0, "Apigee chain fixed by Google server-side, no customer action"),
    row("trail-of-bits", "standard", "probe", 1, 0, "crypto inventory piece"),
    row("wiz-blog", "standard", "probe", 2, 0, "AI trend posts"),
    row("tp-link-omada-psirt", "standard", "probe", 1, 0, "consumer robot vacuum"),
    row("ibm-support-security-bulletins", "standard", "probe+extract", 26, 1, "IBM Verify Identity Access returned; Cloud Pak CVE-2026-155723, ContextForge, PowerVM, DB2, CPDS: patch cycle"),
    row("atlassian-security-advisories", "standard", "probe", 1, 0, "Confluence dependency DoS"),
    row("cccs-alerts", "standard", "probe+extract", 5, 0, "MongoDB, Adobe, PHP (releases of 2026-12-17, memory flaws and gb18030 SQLi, no exploitation), HPE (iLO IPMI auth bypass CVE-2026-155706, published 2026-12-18 and IPMI off by default), TeamViewer: relays, patch cycle"),
    row("jfrog-security-research", "standard", "probe+extract", 1, 0, "Hugging Face testing campaign against a commercial AI service, no nexus"),
    row("veeam-kb-security", "standard", "probe", 1, 0, "non-security KB"),
    row("oss-security", "standard", "probe+openwall index+extract", 15, 1, "LemonLDAP returned; Artemis, Perl modules, rsyslog, Beam, librelp, APISIX Ingress, BenchProctor, CryptX, CHI, Mail-Make, Dirty Wrap follow-up (covered), Emacs reply: patch cycle or niche"),
    row("picus-security-blog", "standard", "probe", 1, 0, "AI guardrail testing method"),
    row("ubuntu-usn", "standard", "probe+listing+extract", 10, 1, "NFS2ROOT kernels returned via revision-watch; glibc USN-9923-1 and other kernel notices: patch cycle; libheif regression: dropped"),
    row("eye-research", "standard", "probe+extract", 1, 0, "tarpits.ai product launch"),
    row("debian-security-tracker", "standard", "probe+feed", 2, 0, "SPIP DSA-6731-1 (4.4.34, 2026-12-16, install-page access) and sudo regression: patch cycle"),
    row("anthropic-research", "standard", "probe", 1, 0, "not a security item"),
    row("acronis-advisory-db", "standard", "probe+extract", 1, 0, "C26.12 agent update, details pending, no exploitation: patch cycle"),
    row("field-effect", "standard", "probe+extract", 1, 0, "Trellix HX rewrite of covered entry; Trellix still names no exploited CVE"),
    row("proxmox-psa", "standard", "probe+extract", 2, 1, "QEMU escape returned (post-879002); PMG PSA-2026-00146-1 and -00147-1: patch cycle; PVE Dec 22 posts covered", h=29),
    row("calif-codex", "standard", "extract listing", 0, 0, "newest 2026-11-26"),
    row("ccb-belgium", "standard", "url listing", 2, 0, "23/12: Evidian (corroborating source of item 6) and Apple iOS (covered)"),
    row("hivepro-threat-advisories", "standard", "extract listing", 4, 0, "ServiceNow, IIS, Barracuda, Oracle: covered"),
    row("horizon3-ai", "standard", "webfetch listing", 0, 0, "newest 2026-12-21"),
    row("lupovis-blog", "standard", "sitemap", 0, 0, "newest lastmod 2026-12-22T16:45Z, before the window"),
    row("msrc-blog", "standard", "extract listing", 0, 0, "newest post is the IIS out-of-band guidance (covered)"),
    row("samba-security", "standard", "extract listing", 0, 0, "newest 2026-12-17 (covered)"),
    row("vulncheck-advisories", "standard", "jina listing", 9, 0, "n8n, llama.cpp, valkey-search, Magic, SeaweedFS, D-Link, CryptoLib, Smart Meter Gateway: niche or patch cycle"),
    row("revision-watch", "standard", "cached reads", 20, 3, "NemesIIS MSRC (Hyper-V), EUVD-2026-162503 (CatDV), Ubuntu CVE-2026-99362: returned; ccb.belgium ServiceNow: exploitation already in entry headline; EUVD-2026-151540: already exploited in entry; Proxmox posts 878881/878885/878886: re-rendered; Grafana page: metadata only; hol.org Ivanti: date_modified only; previdian 145705: honeypot counts; Debian CVE-2026-99362: sid fixed only; Tenable Oracle24Shell: mitigations already in entry; SOCRadar: unattributed minor note; BSI Samba 5387: references only; Xerox x4 and ncsc.gov.ie DrayTek: removed lines only"),
]

doc = {
    "domain": "S1",
    "run_id": RUN,
    "model": "Sonnet 5.6",
    "model_id": "claude-sonnet-5-6",
    "started_at": "2026-12-24T03:58:27Z",
    "ended_at": "2026-12-24T03:58:27Z",
    "duration_seconds": 0,
    "self_telemetry": {"webfetch_calls": 2, "websearch_calls": 2, "bridge_fetches": 214},
    "items": items,
    "watchlist_sweep": {"duty": "products", "products_checked": 0, "suppliers_checked": 0, "hits": 0, "note": "no product watchlist configured; no-op"},
    "candidate_sources": [
        {"id": "forgejo-releases", "publisher": "Forgejo releases feed", "url": "https://forgejo.org/releases/rss.xml", "category": "vendor-advisory",
         "why": "primary for exploited Forgejo flaws (CVE-2026-159194); self-hosted forge"},
    ],
    "coverage_gaps": [
        {"source_id": "vulncheck-advisories", "reason": "extract returns only the page header (JS listing); working recipe: fetch_source.py jina https://www.vulncheck.com/advisories"},
        {"source_id": "lupovis-blog", "reason": "extract of /blog lists no posts; working recipe: fetch_source.py sitemap https://www.lupovis.io/sitemap.xml 10 --prefix https://www.lupovis.io/blog/ (dates are lastmod)"},
        {"source_id": "cccs-alerts", "reason": "HPE support docDisplay pages are JS shells; fetch_source.py jina reads them"},
        {"source_id": "debian-security-tracker", "reason": "lists.debian.org DSA pages return a bot check to extract; use the security-tracker pages"},
        {"source_id": "ubuntu-usn", "reason": "RSS reaches back only hours; listing paging works: extract https://ubuntu.com/security/notices?order=newest&offset=10"},
        {"source_id": "oss-security", "reason": "seclists feed reaches back only to the last hour of the day; day index https://www.openwall.com/lists/oss-security/2026/12/23/ lists the rest"},
        {"source_id": "unregistered", "reason": "floss.social status API answers 403; fetch_source.py jina on the status page works"},
        {"source_id": "enisa-euvd", "reason": "Mitel CVE-2026-158912/158921/158923/158924 were assigned 2026-12-23 to the June MISA-2026-0005 fixes; entry 2026-07-24/mitel-micollab-awv-unauth-command-injection carries 'CVE pending' for MTLVULN-1694, which is CVE-2026-158924 (advisory https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0005); no exploitation, not returned as an item"},
    ],
    "fetch_failures": [],
    "source_ledger": ledger,
    "retro": {
        "friction": "Several listing records (vulncheck, lupovis, horizon3, debian lists) needed a second transport; feed-limited records (oss-security, ubuntu-usn) needed a second listing read; context compaction once mid-sweep, recovered from the progress file and transcript summary.",
        "cost": "About 170 Bash calls; the revision watch and three KEV/EUVD items paid off; the rotation listings (calif, horizon3, msrc-blog, samba, lupovis) returned nothing.",
        "suggestion": "Give the slice for rotation listing records the newest item date the last sweep saw, so a quiet listing is skipped without a read; add the vulncheck and lupovis recipes to their source records.",
    },
}

with open("/home/user/ctipilot/work/2026-12-24T0355Z-intel/findings.S1.yaml", "w", encoding="utf-8") as fh:
    yaml.safe_dump(doc, fh, allow_unicode=True, sort_keys=False, width=100000)
print("ok", len(items), len(ledger))

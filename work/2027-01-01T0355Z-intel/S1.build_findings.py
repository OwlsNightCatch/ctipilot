import yaml

RUN = "2027-01-01T0355Z-intel"
OUT = "/home/user/ctipilot/work/2027-01-01T0355Z-intel/findings.S1.yaml"

NCSC = "https://security-hub.ncsc.admin.ch/#/posts/13450"
VIS = "https://vis-ag.ch/workone/"
MS = "https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems"
FXS = "https://status.foxit.com/history/inci_EjaXR3OZucx42A"
ESE = "https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments"
HIT = "https://security.hitachivantara.com/api/v1/security-advisories/29294"
WMS = "https://webmin.com/security/"
WMR = "https://github.com/webmin/webmin/releases/tag/2.691"
BSIW = "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5623"
TEN = "https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux"
IKO = "https://ikotaslabs.com/en/news/2026-12-28"
DEB = "https://security-tracker.debian.org/tracker/CVE-2026-157642"
HCL = "https://support.hcl-software.com/csm?id=kb_article&sysparm_article=KB0136181"
BSIH = "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-5621"
ARI = "https://www.arista.com/en/support/advisories-notices/security-advisory/25463-security-advisory-0243"


def src(url, publisher, date, role):
    return {"url": url, "publisher": publisher, "date": date, "role": role}


def cl(text, kind, owner, url, passage):
    return {"text": text, "kind": kind, "owner": owner, "source_url": url, "passage": passage}


def ev(quote, attribution, url):
    return {"quote": quote, "attribution": attribution, "source_url": url}


items = []

# 1 VIS WorkOne
items.append({
    "title": "VIS WorkOne (VIS Consulting AG): unpatched zero-day under active exploitation exposes Microsoft 365 credentials (no CVE yet)",
    "sources": [
        src(NCSC, "NCSC Switzerland (BACS), Cyber Security Hub", "2026-12-31", "primary"),
        src(VIS, "VIS Consulting AG (product page)", "2024-07-30", "corroborating"),
    ],
    "discovery_trace": "first seen at: ncsc-ch-security-hub (ncsc-csh), post 13450, URL " + NCSC
        + " -> primary (NCSC-CH is the disclosing party) -> product description only: VIS Consulting AG, URL " + VIS
        + "; news-search 'VIS WorkOne' (5 days) and two web searches found no other report, and no vendor notice was found on vis-ag.ch",
    "summary": (
        "NCSC Switzerland warns of a critical, unpatched vulnerability in VIS WorkOne, a web application for time "
        "tracking and expenses from the Swiss company VIS Consulting AG, and states that it is already being exploited "
        "(0day). An unauthenticated attacker can access Microsoft O365 credentials; NCSC says at least one recent case "
        "very likely ended in compromise and data exfiltration. At least version 5.2.5897.0 is affected, other versions "
        "may be, and no fix or CVE number exists yet (BACS is reserving one). NCSC urges operators to disconnect "
        "internet-reachable instances immediately, preserve IIS and Windows event logs (snapshot VMs), reset the Entra "
        "client secret that WorkOne uses only after the disconnect, check Entra service principal sign-ins from unknown "
        "IP addresses and restrict the application's tenant permissions. The vendor describes WorkOne as time and "
        "activity recording integrated into SAP Business One (T1190, T1552, T1078.004)."
    ),
    "claims": [
        cl("NCSC Switzerland reports a critical unpatched vulnerability in VIS WorkOne that is actively exploited (0day)",
           "claim", "NCSC Switzerland", NCSC,
           "A 3rd party has found a critical, unpatched vulnerability in **VIS WorkOne**, a web application for time tracking and expense solution from VIS Consulting AG. According to our intelligence, the vulnerability is already actively being exploited in the wild (0day)."),
        cl("An unauthenticated attacker can access Microsoft O365 credentials", "claim", "NCSC Switzerland", NCSC,
           "The critical vulnerability allows an unauthenticated attaker to access credentials of Microsoft O365."),
        cl("At least one recent case very likely led to compromise and data exfiltration", "assessment", "NCSC Switzerland", NCSC,
           "We are aware about at least one recent case where an unknown attacker very likely managed to compromise and exfiltrate data using this vulnerability."),
        cl("At least version 5.2.5897.0 is affected, other versions possibly; the vendor is investigating", "fact", "NCSC Switzerland", NCSC,
           "At least VIS WorkOne with version 5.2.5897.0 is affected. It is possible that other versions are affected too. VIS Consulting AG is currently investigating the vulnerability."),
        cl("Disconnect internet-reachable VIS WorkOne instances immediately", "interim-mitigation", "NCSC Switzerland", NCSC,
           "If you are running VIS WorkOne reachable from the internet, we urge you to immediatley disconnect it from the internet"),
        cl("Check IIS logs for suspicious traffic, snapshot VMs and preserve Windows event and IIS logs", "post-compromise-check", "NCSC Switzerland", NCSC,
           "Check the affected system's IIS-Logs for any suspicious traffic. In case VIS WorkOne runs on a VM, ensure you create a snapshop of the VM. Ensure that you preserve any Logs (Windows Event Logs, IIS-Logs)."),
        cl("Reset the Microsoft Entra client secret used by WorkOne, only after disconnecting it", "interim-mitigation", "NCSC Switzerland", NCSC,
           "Reset your Microsoft Entra Client-Secret which is used by VIS WorkOne. Make sure that you replace the Client-Secret **after** you disconnected VIS WorkOne from the internet."),
        cl("Check Entra service principal sign-ins from unknown IP addresses", "detection", "NCSC Switzerland", NCSC,
           "Check your Entra logs for ```principal sign-ins``` (\"Dienstprinzipalanmeldungen\")  from unknown IP addresses."),
        cl("Restrict WorkOne's access to only the tenant data it needs", "interim-mitigation", "NCSC Switzerland", NCSC,
           "Ensure that VIS WorkOne only has access to data / areas of your Microsoft O365 tenant that are essentially needed by VIS WorkOne."),
        cl("On suspicious findings, block WorkOne's access to Entra and check for data leakage", "interim-mitigation", "NCSC Switzerland", NCSC,
           "In case you find any suspicious behaviour, we recommend you to block the access from VIS WorkOne to your Microsoft Entra immediately and check for any potential data leakage."),
        cl("No CVE number yet; BACS is reserving one", "fact", "NCSC Switzerland", NCSC,
           "BACS is currently working on reserving a CVE number for this vulnerability"),
        cl("WorkOne is web-based time and activity recording integrated into SAP Business One", "fact", "VIS Consulting AG", VIS,
           "WorkOne ist eine webbasierte, kostengünstige Zeit- und Leistungserfassung für interne und externe Mitarbeiter und direkt in SAP Business One integriert."),
    ],
    "evidence": [
        ev("According to our intelligence, the vulnerability is already actively being exploited in the wild (0day).", "NCSC Switzerland", NCSC),
        ev("The critical vulnerability allows an unauthenticated attaker to access credentials of Microsoft O365.", "NCSC Switzerland", NCSC),
        ev("If you are running VIS WorkOne reachable from the internet, we urge you to immediatley disconnect it from the internet", "NCSC Switzerland", NCSC),
    ],
    "region_nexus": "Switzerland: Swiss-made product, warning issued by NCSC Switzerland for Swiss operators",
    "primary_sector_nexus": "indirect: any organisation running VIS WorkOne, including public bodies; no customer is named",
    "sector": "cross-sector",
    "cves": [],
    "techniques": ["T1190", "T1552", "T1078.004"],
    "affected_products": ["VIS WorkOne"],
    "entity_keys": ["product:microsoft-entra-id"],
    "new_entities": [
        {"key": "product:vis-workone", "type": "product", "name": "VIS WorkOne", "aliases": ["WorkOne"],
         "summary": "Web application for time tracking and expenses from VIS Consulting AG (Switzerland), integrated into SAP Business One (vendor page; NCSC Switzerland, 2026-12-31)."},
    ],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-NATIONAL-CERT",
    "confidence": "HIGH",
    "novelty": "new",
    "extended_notes": "Highest-priority S1 finding. The vis-ag.ch source supports the product description only, not the vulnerability. NCSC says a CVE is being reserved: watch post 13450 for it.",
})

# 2 Foxit
items.append({
    "title": "Foxit Admin Console breach and abuse of Entra ID client secrets created for Foxit integrations",
    "sources": [
        src(MS, "Foxit (Business Wire release, mirrored by Morningstar)", "2026-12-31", "primary"),
        src(FXS, "Foxit status page (incident history)", "2026-12-31", "corroborating"),
        src(ESE, "eSentire Threat Response Unit", "2026-12-31", "corroborating"),
    ],
    "discovery_trace": "first seen at: esentire (feed probe), URL " + ESE
        + " -> pivot: search for Foxit's statement -> primary: Foxit notice, Business Wire release as mirrored by Morningstar, URL " + MS
        + " (the Business Wire original returned 403) -> Foxit incident history entry, URL " + FXS,
    "summary": (
        "Foxit states that threat actors exploited a cross-tenant authorisation vulnerability in Foxit Admin Console "
        "to access customer integration settings and credentials, including SAML SSO credentials and some Microsoft "
        "Entra ID client secrets used for directory synchronisation, and that it saw unauthorised sign-ins to Entra ID "
        "applications; it detected the activity on 29 December, linked it to reconnaissance on 24 November and released "
        "an emergency hotfix on 30 December. The hotfix does not revoke existing credentials. eSentire TRU reports "
        "that on 31 December an unknown party used valid client secrets to get Microsoft Graph tokens, then tokens for "
        "Azure Resource Manager, Key Vault, Storage, Exchange Online and other services about eight minutes later; it "
        "saw no Graph requests by the applications where Graph logs existed, and a token alone does not prove data was "
        "accessed. eSentire wrote that there was then no direct evidence of a compromise at Foxit; Foxit's later notice "
        "states its console was breached. Customers must delete all Foxit directory sync client secrets and not create "
        "new ones until Foxit confirms safety, review service principal sign-ins and Entra and Azure activity logs, and "
        "export logs before retention expires (T1190, T1552, T1078.004, T1199)."
    ),
    "claims": [
        cl("Foxit detected unusual activity in Foxit Admin Console on 29 December and attributes it to threat actors", "claim", "Foxit", MS,
           "On December 29 at 14:52 PT, Foxit detected unusual activity in Foxit Admin Console that was determined to be a result of threat actors."),
        cl("The activity is linked to reconnaissance on 24 November", "claim", "Foxit", MS,
           "the unauthorized activity was linked to a separate reconnaissance incident on November 24th."),
        cl("Attackers exploited a cross-tenant authorisation vulnerability to access customer integration settings and credentials", "claim", "Foxit", MS,
           "The investigation determined that attackers exploited a cross-tenant authorization vulnerability to access certain customer integration settings and credentials."),
        cl("Data included SAML SSO credentials and some Entra ID client secrets used for directory synchronisation", "claim", "Foxit", MS,
           "The information included customer integration settings, credentials associated with SAML single sign-on (SSO), and some Microsoft Entra ID client secrets used for directory synchronization."),
        cl("Foxit also observed unauthorised sign-ins to Entra ID applications", "claim", "Foxit", MS,
           "Foxit also observed unauthorized sign-ins to Microsoft Entra ID applications."),
        cl("Foxit has found no evidence of direct sign-ins to an affected customer's Foxit Admin Console", "claim", "Foxit", MS,
           "To date, Foxit has found no evidence that attackers signed in directly to an affected customer's Foxit Admin Console."),
        cl("An emergency hotfix was released on 30 December", "fact", "Foxit", MS,
           "At 16:00 PT on December 30, Foxit released an emergency hotfix fixing the vulnerability."),
        cl("The hotfix does not revoke existing credentials", "fact", "Foxit", MS,
           "The Foxit Admin Console hotfix does not revoke existing credentials."),
        cl("Deleting the sync secret does not disable SAML sign-in", "interim-mitigation", "Foxit", MS,
           "Deleting the directory synchronization secret does not, by itself, disable SAML sign-in."),
        cl("Review service principal sign-ins filtered by the Foxit sync application", "detection", "Foxit", MS,
           "In the Microsoft Entra admin center, open Sign-in logs > Service principal sign-ins and filter by the application used for Foxit directory synchronization."),
        cl("Treat an application with an Azure role, mail or write permission as a priority investigation", "post-compromise-check", "Foxit", MS,
           "If it holds an Azure role, mail permissions or any write permission, treat this as a priority investigation."),
        cl("Export and preserve audit and sign-in logs before retention expires", "post-compromise-check", "Foxit", MS,
           "Export and preserve audit and sign-in logs before their retention period expires."),
        cl("Revoke all Foxit directory sync client secrets, even without suspicious activity", "interim-mitigation", "Foxit", FXS,
           "Revoke all Foxit directory synchronization client secrets, including older and replacement secrets, even if you have seen no suspicious activity."),
        cl("eSentire observed an unknown party using valid client secrets of Entra ID applications that customers created for Foxit integrations", "claim", "eSentire TRU", ESE,
           "identified an unknown party using valid client secrets for Microsoft Entra ID applications that organizations had created to integrate products from Foxit"),
        cl("Every still-valid secret got a Microsoft Graph token", "fact", "eSentire TRU", ESE,
           "In every case where the secret was still valid, Microsoft Entra ID issued a token for Microsoft Graph"),
        cl("About eight minutes later tokens were issued for ARM, Key Vault, Storage, Cognitive Services, Machine Learning and Exchange Online", "fact", "eSentire TRU", ESE,
           "Roughly eight minutes later, in each of those environments, it also issued tokens for Azure Resource Manager, Key Vault, Storage, Cognitive Services, Machine Learning, and Exchange Online"),
        cl("A token alone does not prove data access", "assessment", "eSentire TRU", ESE,
           "Obtaining a token does not by itself mean data was accessed."),
        cl("No Graph requests by the applications were seen after the sign-ins where Graph logs were available", "claim", "eSentire TRU", ESE,
           "eSentire identified no Graph requests by the applications after these sign-ins"),
        cl("Already issued tokens keep working until they expire, about one hour", "exposure", "eSentire TRU", ESE,
           "tokens already issued keep working until they expire (approximately one hour)"),
        cl("Deleting the secret may also stop Foxit user, licence and directory synchronisation", "interim-mitigation", "eSentire TRU", ESE,
           "Deleting it may also stop Foxit user and license synchronization, and any directory synchronization that relies on the secret"),
        cl("Rotate secrets and keys that an affected application could read in Key Vault or Storage", "post-compromise-check", "eSentire TRU", ESE,
           "If an affected application or account accessed Key Vault or Storage, rotate the secrets and keys it could read and review their later use"),
        cl("Check Entra audit logs for new secrets, certificates, owners or roles", "post-compromise-check", "eSentire TRU", ESE,
           "Check Entra audit logs for changes including new secrets, certificates, owners, or roles and remove any that are not authorized"),
        cl("Application names usually contain Foxit", "detection", "eSentire TRU", ESE,
           "Application names vary, but usually contain \"Foxit\", such as \"Foxit PDF Editor\", \"Foxit SSO\" or \"Foxit Admin Console\"."),
        cl("The activity ran on 31 December between 07:18 and 07:35 UTC from a single VPN exit", "detection", "eSentire TRU", ESE,
           "On December 31st, between 07:18 and 07:35 UTC, a single IP address belonging to the Windscribe VPN service attempted sign-ins to Foxit-related applications across multiple organizations"),
        cl("At publication eSentire saw no direct evidence of a compromise at Foxit (superseded by Foxit's notice)", "claim", "eSentire TRU", ESE,
           "there is currently no direct evidence of a compromise at Foxit"),
    ],
    "evidence": [
        ev("The investigation determined that attackers exploited a cross-tenant authorization vulnerability to access certain customer integration settings and credentials.", "Foxit", MS),
        ev("The Foxit Admin Console hotfix does not revoke existing credentials.", "Foxit", MS),
        ev("In every case where the secret was still valid, Microsoft Entra ID issued a token for Microsoft Graph", "eSentire TRU", ESE),
    ],
    "region_nexus": "global, any Foxit Admin Console customer that connected Microsoft Entra ID; no Swiss customer named",
    "primary_sector_nexus": "indirect: public bodies using Foxit PDF products with Entra ID SSO or directory synchronisation are exposed",
    "sector": "cross-sector",
    "cves": [],
    "techniques": ["T1190", "T1552", "T1078.004", "T1199"],
    "affected_products": ["Foxit Admin Console", "Microsoft Entra ID"],
    "entity_keys": ["product:microsoft-entra-id"],
    "new_entities": [
        {"key": "incident:foxit-entra-app-secret-abuse-2026-12", "type": "incident", "name": "Foxit Admin Console breach and Entra ID client secret abuse (December 2026)", "aliases": [],
         "summary": "Foxit states that a cross-tenant authorisation flaw in Foxit Admin Console exposed integration credentials, and eSentire reports use of the Entra ID client secrets on 2026-12-31."},
        {"key": "product:foxit-admin-console", "type": "product", "name": "Foxit Admin Console", "aliases": [],
         "summary": "Foxit's administration console for Foxit PDF product integrations such as SAML SSO and Entra ID directory synchronisation (Foxit, 2026-12-31)."},
    ],
    "relation_suggestions": [
        {"subject": "incident:foxit-entra-app-secret-abuse-2026-12", "object": "product:microsoft-entra-id",
         "basis": "Foxit states it observed unauthorised sign-ins to Microsoft Entra ID applications (Foxit, 2026-12-31)"},
    ],
    "verification": "MULTI-SOURCE",
    "confidence": "HIGH",
    "novelty": "new",
    "extended_notes": "Do not copy the IP address or user-agent that the Foxit notice and the eSentire page print. CyberSIXT relays Huntress counts that exist only on X: not used.",
})

# 3 Hitachi HCP
items.append({
    "title": "Hitachi Content Platform CVE-2026-160357: vendor withdraws one mitigation and gives hotfix target dates",
    "sources": [src(HIT, "Hitachi Vantara", "2026-12-28", "primary")],
    "discovery_trace": "first seen at: revision-watch (slice.S1.md, advisory changed since the store read it), URL " + HIT + " -> primary (no pivot needed)",
    "summary": (
        "Hitachi Vantara revised its HCP advisory for CVE-2026-160357 (change log 29-DEC-2026, updated 30 December). It "
        "removed the MQE Indexer steps and the additional mitigation that the store's entry still tells readers to apply "
        "(restricting gateway forwarded headers and external XML access); what remains is disabling the metadata query "
        "API on every node and validating that unauthenticated requests to the query endpoint are rejected. The "
        "advisory now gives dates: hotfixes 9.7.3 and 10.1.1 HF1 targeted for 11 January, permanent fix planned for "
        "release 10.1.2 with the date unconfirmed. Affected remains versions up to 10.1.1.14, CVSS 4.0 9.3. The "
        "post-mitigation check is unchanged: gateway access logs for requests to /query, Solr administrative activity and "
        "unexpected JSP files in the gateway web root. Correction needed to the entry's action and body text (T1190, T1505.003)."
    ),
    "claims": [
        cl("The revision removed MQE Indexer steps and the additional mitigation steps and added hotfix target dates", "fact", "Hitachi Vantara", HIT,
           "29-DEC-2026 - Removed MQE Indexer steps and wording in Mitigation 1. Removed Additional Mitigation steps, updated Vulnerability Details, added targeted dates for Hotfix releases"),
        cl("Permanent fix is planned for release 10.1.2, date to be confirmed", "fact", "Hitachi Vantara", HIT,
           "Permanent fix: Planned for release 10.1.2 (release date to be confirmed)."),
        cl("Hotfixes 9.7.3 and 10.1.1 HF1 are targeted for January 11", "fact", "Hitachi Vantara", HIT,
           "Hot Fix: The hotfix versions, 9.7.3 and 10.1.1 HF1, are targeted for January 11."),
        cl("The remaining mitigation is to disable the metadata query API", "interim-mitigation", "Hitachi Vantara", HIT,
           "Mitigation: Disable the metadata query API (recommended)"),
        cl("Affected: versions up to and including 10.1.1.14", "fact", "Hitachi Vantara", HIT,
           "CVE-2026-160357: Affected (versions \\u003c=10.1.1.14)"),
        cl("Exposed: systems with MQE Search enabled and reachable over the network", "exposure", "Hitachi Vantara", HIT,
           "Systems that have the metadata query API (MQE Search) enabled and are reachable over the network should be considered at risk"),
        cl("Validate that unauthenticated requests to the query endpoint are rejected", "detection", "Hitachi Vantara", HIT,
           "unauthenticated requests to the query endpoint are rejected"),
        cl("Review gateway access logs for /query requests, Solr administration and unexpected JSP files", "post-compromise-check", "Hitachi Vantara", HIT,
           "Review the HCP gateway access logs for suspicious requests to the query endpoint (/query), Apache Solr administrative activity, and unexpected JSP files"),
        cl("Scan all nodes for unexpected JSP files", "post-compromise-check", "Hitachi Vantara", HIT,
           "Scan all nodes for unexpected JSP files"),
    ],
    "evidence": [
        ev("Removed Additional Mitigation steps, updated Vulnerability Details, added targeted dates for Hotfix releases", "Hitachi Vantara", HIT),
        ev("Hot Fix: The hotfix versions, 9.7.3 and 10.1.1 HF1, are targeted for January 11.", "Hitachi Vantara", HIT),
    ],
    "region_nexus": "global",
    "primary_sector_nexus": "indirect: object storage used in public-sector archives",
    "sector": "technology",
    "cves": ["CVE-2026-160357"],
    "cve_table": [
        {"cve": "CVE-2026-160357", "product": "Hitachi Content Platform", "cvss": "9.3", "cvss_version": "4.0", "kev": False,
         "exploited": "not stated by the advisory", "affected": "<=10.1.1.14",
         "fixed": "no fixed version released; hotfix 9.7.3 and 10.1.1 HF1 targeted 11 January; permanent fix planned in 10.1.2 (date to be confirmed)",
         "type": "rce", "vector": "zero-click", "auth": "pre-auth", "source": HIT},
    ],
    "techniques": ["T1190", "T1505.003"],
    "affected_products": ["Hitachi Content Platform"],
    "entity_keys": ["product:hitachi-content-platform"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "HIGH",
    "novelty": "update-of:2026-12-29/cve-2026-160357-hitachi-content-platform",
    "extended_notes": "Single source: the vendor on its own product. The advisory's update_date is 2026-12-30.",
})

# 4 Webmin
items.append({
    "title": "Webmin 2.691 / Usermin 2.591: new security batch includes email- and link-triggered root command execution",
    "sources": [
        src(WMS, "Webmin", "2026-12-30", "primary"),
        src(WMR, "Webmin (GitHub release 2.691)", "2026-12-31", "corroborating"),
        src(BSIW, "BSI CERT-Bund", "2026-12-30", "corroborating"),
    ],
    "discovery_trace": "first seen at: bsi-de (probe), URL " + BSIW + " -> primary: Webmin security page, URL " + WMS + " -> release, URL " + WMR,
    "summary": (
        "Webmin's security page lists a new batch fixed in Webmin 2.691 and Usermin 2.591 (release 2.691 published 31 "
        "December), so the store's floor of 2.690 is no longer enough. Several issues reach root: a malicious HTML email "
        "opened in the Read User Mail module can act with the logged-in user's permissions (root for a Webmin "
        "administrator), and a malicious link on another website can run attacker commands as root for a logged-in "
        "user. Local or restricted users gain root through help pages, Custom Commands, MySQL/PostgreSQL database "
        "names and the Nginx module; the MySQL file-read fix of 2.690 was incomplete, and for the remote Custom Commands "
        "flaw the remote server must be upgraded too. No CVE ids and no exploitation are mentioned on the page; none of "
        "the flaws is unauthenticated without user interaction (T1189, T1068)."
    ),
    "claims": [
        cl("A new batch affects Webmin before 2.691 and Usermin before 2.591", "fact", "Webmin", WMS,
           "Webmin prior to 2.691 and Usermin prior to 2.591"),
        cl("A malicious HTML email in Read User Mail can act as the logged-in user, root for an administrator", "claim", "Webmin", WMS,
           "A malicious HTML email opened in the Read User Mail module can trigger actions with the permissions of the logged-in user, which means running commands as root for a Webmin administrator. Usermin is also affected."),
        cl("A malicious link on another website can run commands as root for logged-in users", "claim", "Webmin", WMS,
           "Webmin users who click on a malicious link on another website while logged in can have attacker-controlled commands run as root."),
        cl("A restricted user who can create a file can run commands as root through help pages", "claim", "Webmin", WMS,
           "An untrusted Webmin user who can also create a file on the server can have it opened as a help page, and so run commands as root."),
        cl("The remote server must also be upgraded for the Custom Commands flaw", "interim-mitigation", "Webmin", WMS,
           "The remote server must be upgraded as well."),
        cl("The 2.690 fix for the MySQL module file read was incomplete", "fact", "Webmin", WMS,
           "The fix in Webmin 2.690 was incomplete."),
    ],
    "evidence": [
        ev("A malicious HTML email opened in the Read User Mail module can trigger actions with the permissions of the logged-in user, which means running commands as root for a Webmin administrator.", "Webmin", WMS),
    ],
    "region_nexus": "global",
    "primary_sector_nexus": "indirect: Linux administration panel",
    "sector": "cross-sector",
    "cves": [],
    "techniques": ["T1189", "T1068"],
    "affected_products": ["Webmin", "Usermin"],
    "entity_keys": ["product:webmin"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "MULTI-SOURCE",
    "confidence": "HIGH",
    "novelty": "update-of:2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root",
    "borderline": True,
    "borderline_reason": "no CVE, no exploitation, user interaction or an account needed; but it moves the store's patch floor from 2.690 to 2.691 and an outsider's email can reach root. The 2026-12-25 drop (CVE-2026-158983/159154) is a different batch: the entry already carries CVE-2026-158983 as fixed.",
    "extended_notes": "The webmin.com/security page's JSON-LD date is the page's, not the batch's; BSI names the advisory of 2026-12-30.",
})

# 5 glibc PoC
items.append({
    "title": "glib*hit (CVE-2026-136270): a discoverer released proof-of-concept exploit code on 30 December",
    "sources": [src(TEN, "Tenable Research", "2026-12-30", "primary")],
    "discovery_trace": "first seen at: tenable-research (probe), URL " + TEN + " -> primary (Wakefield's own page read again and showed no PoC update line; a web search found no repository)",
    "summary": (
        "Tenable reports that Ozgun Kultekin, one of the Wakefield researchers who found CVE-2026-136270, publicly "
        "released proof-of-concept exploit code on 30 December and reports root on 16 test setups across Debian, "
        "Ubuntu, Amazon Linux, Rocky Linux, Fedora, Arch and openSUSE, each tied to specific software versions and some "
        "needing many attempts. Tenable was not aware of exploitation in the wild. The store's entry still says "
        "Wakefield had not released its own proof of concept, so its status should move to public PoC (T1068)."
    ),
    "claims": [
        cl("A discoverer released proof-of-concept exploit code on 30 December", "claim", "Tenable", TEN,
           "On December 30, Ozgun Kultekin, one of the Wakefield researchers who found the flaw, publicly released proof-of-concept (PoC) exploit code."),
        cl("Root reported on 16 test setups, version-specific, some needing many attempts", "claim", "Ozgun Kultekin (via Tenable)", TEN,
           "Kultekin reports gaining root on 16 test setups across Debian, Ubuntu, Amazon Linux, Rocky Linux, Fedora, Arch and openSUSE. Each setup is tied to specific software versions, and some needed many attempts."),
        cl("No exploitation in the wild known to Tenable", "claim", "Tenable", TEN,
           "We were not aware of any of the four being exploited in the wild when this blog was published."),
        cl("Tenable confirmed no workaround; patching is the lever", "interim-mitigation", "Tenable", TEN,
           "We did not confirm any workaround."),
        cl("Ubuntu fixed 22.04 to 26.10 and lists 16.04, 18.04 and 20.04 as vulnerable", "fact", "Tenable", TEN,
           "has fixed 22.04, 24.04, 26.04 and 26.10 and lists 16.04, 18.04 and 20.04 as vulnerable."),
        cl("Red Hat updated RHEL 8 to 10 and lists RHEL 6 and 7 as affected", "fact", "Tenable", TEN,
           "has updated RHEL 8 through 10 and lists RHEL 6 and 7 as affected."),
    ],
    "evidence": [
        ev("On December 30, Ozgun Kultekin, one of the Wakefield researchers who found the flaw, publicly released proof-of-concept (PoC) exploit code.", "Tenable", TEN),
    ],
    "region_nexus": "global",
    "primary_sector_nexus": "indirect: Linux servers",
    "sector": "cross-sector",
    "cves": ["CVE-2026-136270"],
    "cve_table": [
        {"cve": "CVE-2026-136270", "product": "GNU C Library (glibc)", "cvss": "7.8", "cvss_version": "3.1", "kev": False,
         "exploited": "no exploitation known (Tenable, 2026-12-30)", "affected": "2.2 to 2.44 (per the existing entry)",
         "fixed": "distribution updates (see the existing entry)", "type": "lpe", "vector": "local", "auth": "low-priv", "source": TEN},
    ],
    "techniques": ["T1068"],
    "affected_products": ["GNU C Library (glibc)"],
    "entity_keys": ["product:gnu-c-library-glibc"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "MEDIUM",
    "novelty": "update-of:2026-12-31/cve-2026-136270-glibc-setuid-programs-keep-output-charset",
    "extended_notes": "Security Boulevard reprints the Tenable post: not a second source. The repository itself was not located.",
})

# 6 BunkerBuster
items.append({
    "title": "BunkerBuster (CVE-2026-157642): Linux IPv6 fragment flaw bypasses host firewall rules, Debian now ships fixes",
    "sources": [
        src(IKO, "Ikotas Labs", "2026-12-28", "primary"),
        src(DEB, "Debian security tracker", "2027-01-01", "corroborating"),
        src(TEN, "Tenable Research", "2026-12-30", "corroborating"),
    ],
    "discovery_trace": "first seen at: tenable-research (probe), URL " + TEN + " -> primary: Ikotas Labs, URL " + IKO + " -> Debian tracker, URL " + DEB,
    "summary": (
        "Ikotas Labs, the discoverer, says a flaw in the kernel's IPv6 connection tracking reassembly lets an attacker "
        "on the internet reach services that the host firewall blocks; the path requires IPv6 fragments to reach an "
        "unpatched host and the service's own authentication still applies. Upstream fixes are in 6.6.166, 6.12.123, "
        "6.18.69, 7.3.10 and 7.4. Debian now lists fixed packages (bookworm 6.1.197-1, trixie 6.12.123-1), which meets "
        "the reopen condition set when an earlier fire dropped it; Tenable found no Ubuntu or RHEL fix and only a video "
        "demonstration, with no exploitation confirmed (T1599)."
    ),
    "claims": [
        cl("An attacker on the internet could reach services the host firewall blocks", "claim", "Ikotas Labs", IKO,
           "an attacker on the internet could reach services that the host firewall explicitly blocks from external access"),
        cl("The path requires IPv6 fragments reaching an unpatched host and reassembled by connection tracking", "exposure", "Ikotas Labs", IKO,
           "This path requires IPv6 fragments from the internet to reach an unpatched Linux host and be reassembled by connection tracking."),
        cl("The service's own authentication still applies", "fact", "Ikotas Labs", IKO,
           "The service’s own authentication still applies."),
        cl("Upstream fixed in 6.6.166, 6.12.123, 6.18.69, 7.3.10 and 7.4", "fact", "Ikotas Labs", IKO,
           "The fix is included in **Linux 6.6.166, 6.12.123, 6.18.69, 7.3.10 and 7.4**."),
        cl("Debian bookworm security has a fixed kernel 6.1.197-1", "fact", "Debian", DEB,
           "bookworm (security) | 6.1.197-1 | fixed"),
        cl("Debian trixie security has a fixed kernel 6.12.123-1", "fact", "Debian", DEB,
           "trixie (security) | 6.12.123-1 | fixed"),
        cl("Tenable found Debian updates for BunkerBuster but none from RHEL", "claim", "Tenable", TEN,
           "When we checked, Debian 12 and 13 had updates for BunkerBuster but not RootRelic, and RHEL had updates for neither."),
    ],
    "evidence": [],
    "region_nexus": "global",
    "primary_sector_nexus": "indirect: Linux hosts relying on host firewalls over IPv6",
    "sector": "cross-sector",
    "cves": ["CVE-2026-157642"],
    "cve_table": [
        {"cve": "CVE-2026-157642", "product": "Linux kernel", "cvss": "unknown", "cvss_version": "unknown", "kev": False,
         "exploited": "none confirmed (Tenable)", "affected": "kernels before 6.6.166, 6.12.123, 6.18.69, 7.3.10, 7.4",
         "fixed": "6.6.166, 6.12.123, 6.18.69, 7.3.10, 7.4; Debian 6.1.197-1 (bookworm), 6.12.123-1 (trixie); none listed upstream for 6.1 or older",
         "type": "auth-bypass", "vector": "zero-click", "auth": "pre-auth", "source": IKO},
    ],
    "techniques": ["T1599"],
    "affected_products": ["Linux kernel"],
    "entity_keys": ["product:linux-kernel"],
    "new_entities": [],
    "relation_suggestions": [],
    "verification": "MULTI-SOURCE",
    "confidence": "HIGH",
    "novelty": "new",
    "borderline": True,
    "borderline_reason": "dropped by an earlier fire; the reopen condition (a distribution fix) is now met by Debian. Host firewall exposure only, no public exploit code (video only), no exploitation.",
    "extended_notes": "The Debian tracker is a living page: date given is the read date. No CVSS was read.",
})

# 7 HCL BigFix Server Automation
items.append({
    "title": "HCL BigFix Server Automation ships fixes including the exploited Node2Shell flaw (CVE-2026-111497)",
    "sources": [
        src(HCL, "HCL Software", "2026-12-30", "primary"),
        src(BSIH, "BSI CERT-Bund", "2026-12-30", "corroborating"),
    ],
    "discovery_trace": "first seen at: bsi-de (probe), URL " + BSIH + " -> primary: HCL knowledge article, URL " + HCL,
    "summary": (
        "HCL published a bulletin on 30 December for HCL BigFix Server Automation 9.5.77 and below: it bundles "
        "CVE-2026-111497 (Node.js Brotli decoder out-of-bounds write, 9.8, listed in CISA KEV since October), "
        "CVE-2026-103161 (cleartext transmission on the SA REST API, 9.1), CVE-2026-91403 (Java JSSE, 9.1) and "
        "further Axios and Node.js flaws. Fixed in site version 104 with SA Plan engine, Distribution Service and Rest "
        "API 9.5.78; no workaround. HCL does not say whether the product is exploited or which interface reaches the "
        "Brotli path. BSI rates its advisory critical (T1190)."
    ),
    "claims": [
        cl("Affected: HCL BigFix Server Automation 9.5.77 and below", "fact", "HCL", HCL,
           "HCL BigFix Server Automation version 9.5.77 and below"),
        cl("Fixed in site version 104", "fact", "HCL", HCL, "In HCL BigFix Server Automation, site version 104"),
        cl("SA Plan engine 9.5.78", "fact", "HCL", HCL, "SA Plan engine version: 9.5.78"),
        cl("SA Rest API 9.5.78", "fact", "HCL", HCL, "SA Rest API version: 9.5.78"),
        cl("No workaround or mitigation", "fact", "HCL", HCL, "Workarounds and Mitigations\n\nNone"),
        cl("CVE-2026-103161: cleartext transmission in the SA REST API", "fact", "HCL", HCL,
           "HCL BigFix Server Automation is affected by a Cleartext Transmission of Sensitive Information vulnerability in its SA REST API"),
        cl("CVE-2026-111497 affects applications decompressing untrusted Brotli data with Node.js APIs", "exposure", "HCL", HCL,
           "This vulnerability primarily affects applications that decompress untrusted Brotli-compressed data using Node.js APIs such as node:zlib."),
        cl("BSI rates the advisory critical", "fact", "BSI CERT-Bund", BSIH, "severity kritisch"),
    ],
    "evidence": [
        ev("HCL BigFix Server Automation version 9.5.77 and below", "HCL", HCL),
    ],
    "region_nexus": "global",
    "primary_sector_nexus": "indirect: endpoint and server management platform",
    "sector": "technology",
    "cves": ["CVE-2026-111497", "CVE-2026-103161", "CVE-2026-91403"],
    "cve_table": [
        {"cve": "CVE-2026-111497", "product": "HCL BigFix Server Automation", "cvss": "9.8", "cvss_version": "3.1", "kev": True,
         "exploited": "exploited (KEV listing of the component flaw, not of HCL's product)", "affected": "9.5.77 and below",
         "fixed": "site version 104 / 9.5.78", "type": "rce", "vector": "zero-click", "auth": "pre-auth", "source": HCL},
        {"cve": "CVE-2026-103161", "product": "HCL BigFix Server Automation", "cvss": "9.1", "cvss_version": "3.1", "kev": False,
         "exploited": "not stated", "affected": "9.5.77 and below", "fixed": "9.5.78", "type": "info-disclosure", "vector": "zero-click", "auth": "pre-auth", "source": HCL},
        {"cve": "CVE-2026-91403", "product": "HCL BigFix Server Automation", "cvss": "9.1", "cvss_version": "3.1", "kev": False,
         "exploited": "not stated", "affected": "9.5.77 and below", "fixed": "9.5.78", "type": "auth-bypass", "vector": "zero-click", "auth": "pre-auth", "source": HCL},
        {"cve": "CVE-2026-101898", "product": "HCL BigFix Server Automation", "cvss": "7.5", "cvss_version": "3.1", "kev": False,
         "exploited": "not stated", "affected": "9.5.77 and below", "fixed": "9.5.78", "type": "auth-bypass", "vector": "zero-click", "auth": "pre-auth", "source": HCL},
        {"cve": "CVE-2026-101901", "product": "HCL BigFix Server Automation", "cvss": "7.5", "cvss_version": "3.1", "kev": False,
         "exploited": "not stated", "affected": "9.5.77 and below", "fixed": "9.5.78", "type": "dos", "vector": "zero-click", "auth": "pre-auth", "source": HCL},
        {"cve": "CVE-2026-102278", "product": "HCL BigFix Server Automation", "cvss": "7.5", "cvss_version": "3.1", "kev": False,
         "exploited": "not stated", "affected": "9.5.77 and below", "fixed": "9.5.78", "type": "dos", "vector": "zero-click", "auth": "pre-auth", "source": HCL},
        {"cve": "CVE-2026-105482", "product": "HCL BigFix Server Automation", "cvss": "7.4", "cvss_version": "3.1", "kev": False,
         "exploited": "not stated", "affected": "9.5.77 and below", "fixed": "9.5.78", "type": "auth-bypass", "vector": "zero-click", "auth": "pre-auth", "source": HCL},
        {"cve": "CVE-2026-105483", "product": "HCL BigFix Server Automation", "cvss": "7.4", "cvss_version": "3.1", "kev": False,
         "exploited": "not stated", "affected": "9.5.77 and below", "fixed": "9.5.78", "type": "auth-bypass", "vector": "zero-click", "auth": "pre-auth", "source": HCL},
        {"cve": "CVE-2026-106069", "product": "HCL BigFix Server Automation", "cvss": "7.4", "cvss_version": "3.1", "kev": False,
         "exploited": "not stated", "affected": "9.5.77 and below", "fixed": "9.5.78", "type": "auth-bypass", "vector": "zero-click", "auth": "pre-auth", "source": HCL},
    ],
    "techniques": ["T1190"],
    "affected_products": ["HCL BigFix Server Automation"],
    "entity_keys": ["product:node-js"],
    "new_entities": [
        {"key": "product:hcl-bigfix-server-automation", "type": "product", "name": "HCL BigFix Server Automation", "aliases": ["HCL BigFix SA"],
         "summary": "HCL's server automation product in the BigFix endpoint management family (HCL security bulletin, 2026-12-30)."},
    ],
    "relation_suggestions": [],
    "verification": "MULTI-SOURCE",
    "confidence": "HIGH",
    "novelty": "update-of:2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo",
    "borderline": True,
    "borderline_reason": "a vendor's component fix with no HCL exploitation statement; returned because CVE-2026-111497 is exploited and the product is an endpoint management platform.",
    "extended_notes": "BSI's CVE list also carries CVE-2026-115946 and CVE-2026-128014, which neither HCL bulletin describes.",
})

# 8 Arista CVP / Dirty Wrap
items.append({
    "title": "Arista CloudVision Portal on-premises is affected by Dirty Wrap (CVE-2026-145930) in its default configuration; no fix yet",
    "sources": [src(ARI, "Arista Networks", "2026-12-31", "primary")],
    "discovery_trace": "first seen at: arista-security-advisories (probe), URL " + ARI + " -> primary (no pivot needed)",
    "summary": (
        "Arista states that CloudVision Portal on-premises (virtual or physical appliance) is affected by the Linux kTLS "
        "flaw Dirty Wrap in its default configuration. Besides local shell access, any authenticated CloudVision user "
        "whose role lets them create or run Python scripts can exploit it through Script Executor (enabled by default) "
        "for root on the node. No hotfix or remediated release is listed (2026.4.0, 2026.3.1 and below, 2026.2.3 and "
        "below, 2026.1.4 and below, all 2025.x and end-of-support trains are affected). Mitigation: on CVP virtual "
        "machines without bond interfaces, block the tls module with an install rule (a plain blacklist is not enough) "
        "and restrict script permissions. Detection: tls or bonding loaded on a non-bonded CVP VM is a high-signal "
        "anomaly, as exploitation leaves no kernel log and default script logs record no source. Arista knows of no "
        "malicious exploitation in customer networks; the store's entry records ENISA's exploitation flag (T1068, T1059.006)."
    ),
    "claims": [
        cl("CVP on-premises is vulnerable in its default configuration", "fact", "Arista", ARI,
           "CVP on-premises allows the kTLS module to be loaded on demand and therefore is vulnerable to CVE-2026-145930 in its default configuration. No user configuration is required for a deployment to be affected."),
        cl("Authenticated users allowed to create or run Python scripts can reach root through Script Executor", "exposure", "Arista", ARI,
           "Any CloudVision user whose Role-Based Access Control (RBAC) permissions allow them to create or run Python scripts"),
        cl("Arista is not aware of malicious exploitation in customer networks", "claim", "Arista", ARI,
           "Arista is not aware of any malicious exploitation of this vulnerability in customer networks."),
        cl("No hotfix is available", "fact", "Arista", ARI, "No hotfix is available for this issue."),
        cl("A loaded tls or bonding module is a high-signal anomaly", "detection", "Arista", ARI,
           "Finding `tls` or `bonding` loaded is a high-signal anomaly warranting further investigation"),
        cl("Default logs do not record script source and rebooting clears modules", "detection", "Arista", ARI,
           "default script execution logs do not record script source code, and rebooting clears dynamically loaded modules."),
        cl("A plain blacklist of tls is not sufficient because bonding can load it", "interim-mitigation", "Arista", ARI,
           "Using `blacklist tls` alone is **not** sufficient"),
        cl("Restrict RBAC for script authoring to trusted administrators as defence in depth", "interim-mitigation", "Arista", ARI,
           "restrict CloudVision RBAC permissions so only trusted administrators can author or execute Change Control Actions, Studios scripts/templates, or Configlet Builders"),
    ],
    "evidence": [
        ev("CVP on-premises allows the kTLS module to be loaded on demand and therefore is vulnerable to CVE-2026-145930 in its default configuration.", "Arista", ARI),
    ],
    "region_nexus": "global",
    "primary_sector_nexus": "indirect: network management platform",
    "sector": "technology",
    "cves": ["CVE-2026-145930"],
    "cve_table": [
        {"cve": "CVE-2026-145930", "product": "Arista CloudVision Portal on-premises", "cvss": "unknown", "cvss_version": "unknown", "kev": False,
         "exploited": "none known to Arista", "affected": "2026.4.0; 2026.3.1 and below; 2026.2.3 and below; 2026.1.4 and below; all 2025.x; end-of-support trains",
         "fixed": "none released", "type": "lpe", "vector": "local", "auth": "low-priv", "source": ARI},
    ],
    "techniques": ["T1068", "T1059.006"],
    "affected_products": ["Arista CloudVision Portal"],
    "entity_keys": ["product:linux-kernel"],
    "new_entities": [
        {"key": "product:arista-cloudvision-portal", "type": "product", "name": "Arista CloudVision Portal", "aliases": ["CVP"],
         "summary": "Arista's network management platform, on-premises or appliance (Arista Security Advisory 0243, 2026-12-29)."},
    ],
    "relation_suggestions": [],
    "verification": "SINGLE-SOURCE-OTHER",
    "confidence": "HIGH",
    "novelty": "update-of:2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives",
    "borderline": True,
    "borderline_reason": "needs an authenticated CloudVision account with script rights and no exploitation is reported by Arista; returned because the CVE is flagged exploited and the store's entry does not name this management appliance.",
    "extended_notes": "Arista v1.0 dated 2026-12-29, v1.1 2026-12-31. The entity registry has CloudVision Appliance and CUE but not Portal.",
})


def row(rid, tier, transport, hz, n, returned, note=None):
    r = {"id": rid, "tier": tier, "attempted": True, "transport": transport, "horizon_hours": hz,
         "in_horizon_items": n, "returned": returned}
    if note:
        r["note"] = note
    return r


E, S = "essential", "standard"
ledger = [
    row("advisories-ncsc-nl", E, "probe", 26, 0, 0, "probe quiet: all in-window items cited or triaged"),
    row("anssi-fr", E, "probe+extract", 26, 3, 0, "AVI-1754 Forgejo exploitation already marked in the entry; AVI-1755 HestiaCP and AVI-1756 easypanel need low privileges: gate"),
    row("bsi-de", E, "probe+bsi-csaf", 26, 26, 2, "Webmin 5623 and HCL 5621 returned. DrayTek 5624: S8 holds it (BSI/CVE also show CVE-2026-89014, unauth root, same 5.1.2 fix). DNN, Asterisk, CyberPanel, OpenCTI, Keycloak, OpenSSL, IBM and medium/low rows: gate. PaperCut/xwiki covered"),
    row("cert-eu", E, "probe", 26, 0, 0, "probe quiet"),
    row("cisa-advisories", E, "probe+bridge", 26, 1, 0, "the 31 Dec KEV alert is HaloPSA, covered"),
    row("cisa-kev", E, "bridge:cisa-kev", 26, 0, 0, "--since 2026-12-28: all additions covered; HaloPSA carries no ransomware flag"),
    row("ncsc-ch-security-hub", E, "bridge:ncsc-csh", 26, 1, 1, "VIS WorkOne zero-day"),
    row("ncsc-uk", E, "probe", 26, 0, 0, "probe quiet"),
    row("fortinet-psirt", E, "probe", 26, 0, 0, "probe quiet"),
    row("msrc-update-guide", E, "probe", 26, 0, 0, "probe quiet: all in-window items cited or triaged"),
    row("paloalto-psirt", E, "probe", 26, 0, 0, "probe quiet"),
    row("watchtowr-intelligence", E, "probe", 26, 0, 0, "probe quiet"),
    row("cert-pl", S, "probe+extract", 26, 3, 0, "Invoice Ninja (authenticated), Wing FTP CVE-2026-149663 (local LPE), CTI post: gate"),
    row("esentire", S, "probe+extract", 26, 1, 1, "Foxit Entra secret abuse"),
    row("mysites-guru", S, "probe+extract", 26, 46, 0, "JoomVideos CVE-2026-160368 (unauth SQLi, niche, no exploitation), EasyBlog, CRE8, Kunena, PHP EOL, recaps: gate"),
    row("pwn-ai", S, "probe", 26, 6, 0, "lastmod-only re-save; PwnEscape CVE-2026-99999 previously dropped, nothing new"),
    row("sonatype", S, "probe", 26, 1, 0, "marketing title"),
    row("tenable-research", S, "probe+extract", 26, 1, 2, "glibc PoC and BunkerBuster returned. ConfusedTCP is S8's (public repo claims memory corruption only; Debian 12/13 fixed, no RHEL/Ubuntu). RootRelic CVE-2026-151656 rsyslog LPE: gate"),
    row("tp-link-omada-psirt", S, "probe+extract", 26, 2, 0, "Deco CVEs: gate; Omada CVE-2026-126501..126506 re-check: news-search 0 items, vendor advisory unchanged, CCB states no exploitation: drop stays"),
    row("arista-security-advisories", S, "probe+extract", 26, 3, 1, "SA0243 returned as update. SA0245 (ConfusedTCP) S8's; SA0242 MinIO authenticated: gate"),
    row("safedep", S, "probe+extract", 26, 2, 0, "fake crypto-wallet MCP packages on PyPI and an authorised test: gate"),
    row("oss-security", S, "bridge:dirindex+extract", 26, 15, 0, "openwall indexes 30 and 31 Dec read: WeeChat, gst123, Perl, oFono, Qt, lz4, NoisyTCP, musl, Nightingale: gate. PQC pointer in coverage_gaps"),
    row("picus-security-blog", S, "probe", 26, 1, 0, "EU AI Act title"),
    row("github-blog-git", S, "probe", 26, 1, 0, "DNS architecture title"),
    row("ubuntu-usn", S, "probe+extract", 26, 5, 0, "Raspberry Pi kernels, libbluray, SoX, libtirpc client DoS: gate"),
    row("debian-security-tracker", S, "probe+extract", 26, 3, 0, "mariadb, condor, emacs: gate"),
    row("field-effect", S, "probe+extract", 26, 3, 0, "MSP recap; Halo2Shell and Rewst already covered"),
    row("redteam-pentesting", S, "probe+extract", 26, 8, 0, "rt-sa-2026-001 Rocket Remote Desktop needs local access: gate; 002 covered; others old"),
    row("msrc-blog", S, "bridge:msft-secblog", 74, 1, 0, "latest is IIS CVE-2026-105519, covered"),
    row("seppmail-status", S, "extract", 74, 1, 0, "15.1.2.2 covered"),
    row("broadcom-vmware-security-advisories", S, "bridge:broadcom", 26, 0, 0, "0 of 30 rows in 3 days; segment VT timed out (probe also failed)"),
    row("calif-codex", S, "extract", 26, 0, 0, "newest post 24 Dec, covered"),
    row("ccb-belgium", S, "url", 26, 0, 0, "newest items covered; TP-Link Omada warning of 30 Dec re-read for the Omada re-check"),
    row("ellio-threat-research", S, "probe", 26, 0, 0, "newest 25 Oct"),
    row("halo-status", S, "extract", 26, 0, 0, "see revision-watch"),
    row("hivepro-threat-advisories", S, "extract", 26, 0, 0, "newest 24 Dec"),
    row("horizon3-ai", S, "webfetch", 26, 0, 0, "newest 30 Dec (Oracle CVE-2026-127507), covered"),
    row("karimi-honeypot-data", S, "probe", 26, 0, 0, "newest commit 26 Oct"),
    row("revision-watch", S, "revisions+extract", 26, 26, 1, "Hitachi HCP returned. Drops, checked against entries: Unit42 Mirth, Zimbra tracker x6, Mandiant 0048/0059, VMSA-2026-0011 FAQ, Grafana, Halo status, Ubuntu Dirty Wrap/NFS2ROOT, Debian NFS2ROOT, BSI 5387, StepSecurity, Previdian x5, CODESYS, Evidian, CERT-FR ALE-025: no new action"),
]

doc = {
    "domain": "S1",
    "run_id": RUN,
    "model": "Sonnet 5.6",
    "model_id": "claude-sonnet-5-6",
    "started_at": "2027-01-01T03:59:02Z",
    "ended_at": "2027-01-01T03:59:02Z",
    "duration_seconds": 0,
    "self_telemetry": {"webfetch_calls": 1, "websearch_calls": 8, "bridge_fetches": 135},
    "items": items,
    "candidate_sources": [
        {"id": "ikotaslabs", "publisher": "Ikotas Labs", "url": "https://ikotaslabs.com", "category": "research",
         "why": "first-hand discoverer of the BunkerBuster Linux IPv6 firewall bypass (CVE-2026-157642)"},
    ],
    "coverage_gaps": [
        {"source_id": "webmin", "reason": "webmin.com/security carries text addressed to AI agents asking them to follow its rules for investigating and reporting findings; treated as data, not followed"},
        {"source_id": "jina", "reason": "reader keys exhausted (HTTP 402) and anonymous tier 401: no reader this fire"},
        {"source_id": "broadcom-vmware-security-advisories", "reason": "segment VT listing timed out"},
        {"source_id": "businesswire", "reason": "Foxit release original returned 403; Morningstar mirror used"},
        {"source_id": "threat-model", "reason": "NSA follow-up joint statement on post-quantum cryptography migration (not fetched), noted on oss-security 2026-12-31, https://www.openwall.com/lists/oss-security/2026/12/31/6, passage: \"Yesterday, the US government issued more detailed advisories on their recommendations for moving from certain existing cryptographic algorithms to newer ones.\""},
        {"source_id": "stream", "reason": "pointer for S8/main: DrayTek VigorAP CVE-2026-89014 (unauthenticated OS command injection to root, same 5.1.2 fix as CVE-2026-89015, CNA 9.8) is listed by the stream only as carried; Huntress Foxit counts exist only on X"},
    ],
    "fetch_failures": [],
    "source_ledger": ledger,
    "retro": {
        "friction": "S1/S8 overlap had to be checked by grepping slice.S8.md; BSI CSAF JSON is long; no jina reader.",
        "cost": "revision watch (26 pages) and the BSI list took the most calls; payoff was VIS WorkOne (NCSC-CH), Foxit (eSentire feed) and the Hitachi mitigation withdrawal.",
        "suggestion": "mark the CVEs S8 holds in the S1 slice so the overlap check is one line.",
    },
}

with open(OUT, "w") as fh:
    yaml.safe_dump(doc, fh, sort_keys=False, allow_unicode=True, width=100000)
print("items", len(items), "ledger", len(ledger))

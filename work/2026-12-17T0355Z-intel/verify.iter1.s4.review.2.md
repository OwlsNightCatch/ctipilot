# review entries/2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve.md against 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95 for 2026-12-17T0355Z-intel: current state and every change whole; collapsed: sources 3/4, evidence 2/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-87887, Acronis Backup plugin for cPanel & WHM exploited and on CISA KEV, Plesk extension also affected (CVSS 3.0 7.5)"
    5  headline: "Acronis Backup plugin for cPanel & WHM is exploited and on CISA KEV; update the Plesk extension too"
    6  summary: >
    7    Acronis advisory SEC-12645 of 2026-12-03 covers CVE-2026-87887, an improper-authorization flaw in the Acronis Backup plugin for cPanel & WHM and the Acronis Backup extension for Plesk that discloses sensitive information to an unauthenticated network request. Acronis says it has detected exploitation in limited, targeted attacks against cPanel & WHM deployments and CISA listed the flaw on 2026-12-03. Help Net Security reported on 2026-12-16 that Acronis also sees two further bugs (SEC-12765 and SEC-12778, no CVEs) exploited and asks 1.9.3 users for hotfix 1.9.3.1036; 1.9.4 has no fixed build and the Plesk fix is 1.8.12-659.
    8  discovered_at: "2026-12-04T04:22:14Z"
    9  updated_at: "2026-12-17T04:44:39Z"
   10  event_date: "2026-12-03"
   11  run_id: 2026-12-04T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, actively-exploited, cisa-kev, pre-auth, info-disclosure, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:acronis-backup-plugin-for-cpanel-whm-linux", "product:acronis-backup-extension-for-plesk-linux"]
   18  techniques: [T1190]
   19  affected_products: ["Acronis Backup plugin for cPanel & WHM (Linux)", "Acronis Backup extension for Plesk (Linux)"]
   20  cves:
   21    - id: CVE-2026-87887
   22      cvss: "7.5"
   23      epss: null
   24      type: info-disclosure
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, cisa-kev, patch-available]
   28      affected: "cPanel & WHM plugin before build 1.9.3.1031 and version 1.9.4; Plesk extension before build 1.8.12.659"
   29      fixed: "cPanel & WHM plugin 1.9.3.1031 (1.9.4: no fixed build as of 2026-12-04, Acronis says downgrade to 1.9.3); Plesk extension 1.8.12-659"
   30  sources:
        … 3 sources record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 31-42
   43    - url: "https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/"
   44      publisher: "Help Net Security"
   45      date: "2026-12-16"
   46      role: corroborating
   47  closed_sources: []
   48  evidence:
        … 2 evidence record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 49-54
   55    - quote: "Exploitation of SEC-12765 and SEC-12778 has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments"
   56      publisher: "Help Net Security (quoting Acronis)"
   57      source_url: "https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/"
   58  verification: multi-source
   59  sourcing_note: "Acronis, the vendor and the CVE's assigner, is the primary source and states the exploitation, which CISA's catalogue listing confirms without describing the attacks; the CVSS 3.0 score of 7.5 is carried by the ENISA EUVD record, which Acronis assigned. The two further exploited bugs and the hotfix rest on Help Net Security quoting Acronis's update notice, whose own page could not be read."
   60  confidence: high
   61  references: []
   62  deep_dive: false
   63  deep_dive_category: null
   64  org_triage: null
   65  classification:
   66    reliability: A
   67    credibility: 1
   68  watchlist_hit: false
   69  actions:
   70    - "Update the Acronis Backup plugin to build 1.9.3.1036 (downgrade version 1.9.4 to 1.9.3 first) and the Plesk extension to build 1.8.12-659 on every cPanel & WHM and Plesk server that has it, then check protection plans and pre/post commands in Backup Options for changes nobody made and, where compromise is suspected, replace the hosting-panel API client credentials."
   71  updates:
   72    - at: "2026-12-17T04:44:39Z"
   73      run_id: 2026-12-17T0355Z-intel
   74      type: update
   75      summary: >
   76        Help Net Security reports that Acronis detected exploitation of two further bugs in the Acronis
   77        Backup plugin for cPanel & WHM, SEC-12765 and SEC-12778 (no CVE, CVSS or technical detail given),
   78        and asks 1.9.3 users to update to hotfix build 1.9.3.1036, which covers six vulnerabilities; whether
   79        the exploited bugs are among them is not stated.
   80      fields: [actions, body, evidence, sources, sourcing_note, summary]
   81  migrated_from: null
   82  ---
   83  
   84  Acronis advisory SEC-12645 describes a high-severity improper-authorization flaw (CWE-863) in the Acronis Backup plugin for cPanel & WHM and the Acronis Backup extension for Plesk that allows sensitive information disclosure; the CVSS 3.0 vector is network, no privileges, no user interaction, high confidentiality impact only ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)). Acronis states that exploitation has been detected in the wild in limited, targeted attacks against cPanel & WHM deployments of the plugin, and names no actor, victim count or technique ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)). CISA added CVE-2026-87887 to its Known Exploited Vulnerabilities catalogue on 2026-12-03 ([CISA, 2026-12-03](https://www.cisa.gov/news-events/alerts/2026/12/03/cisa-adds-one-known-exploited-vulnerability-catalog)). ENISA's EUVD record, assigned by Acronis, lists the Plesk extension before build 1.8.12.659 and the cPanel & WHM plugin before build 1.9.3.1031, plus version 1.9.4, as affected ([ENISA EUVD, 2026-12-03](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143373)).
   85  
   86  Fixes: on the 1.9.3 plugin Acronis asked on 2026-12-03 for an update to build 1.9.3.1031 ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)) and now asks for build 1.9.3.1036 ([Help Net Security, 2026-12-16](https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/)); for 1.9.4 it has, as of 2026-12-04, no fixed build and says to downgrade to 1.9.3, for which a hotfix is published; the Plesk extension is fixed in build 1.8.12-659, with command-line installation documented where the Plesk catalogue lags ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)). The advisory does not say what data the flaw discloses, how the attackers used it, which interface must be reachable, or whether the Plesk extension is exploited.
   87  
   88  **Exposure:** every cPanel & WHM or Plesk server that has the Acronis Backup plugin or extension installed; read the installed build in the hosting panel and compare it with 1.9.3.1036, 1.9.4 and 1.8.12-659.
   89  
   90  **Detection:** audit the backup product's configuration on each such server. Acronis lists unexpected changes to protection plans and unknown pre/post commands configured in Backup Options as the signs to check ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)); it names no log source.
   91  
   92  **Defender takeaway:** update or downgrade as above on every affected hosting server now, because exploitation is confirmed by the vendor and the catalogue, and run the plan and pre/post-command check afterwards, since the advisory does not say an update reverses changes already made.
   93  
   94  ## Update — 2026-12-17T04:44:39Z
   95  
   96  Help Net Security reports that Acronis has detected exploitation of two further bugs in the Acronis Backup plugin for cPanel & WHM, SEC-12765 and SEC-12778, quoting the vendor's advisory: "Exploitation of SEC-12765 and SEC-12778 has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments" ([Help Net Security, 2026-12-16](https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/)). The advisory gives only Acronis's internal IDs, with no CVE, CVSS score or technical detail, and says hotfix build 1.9.3.1036, released on Tuesday 2026-12-15, addresses six vulnerabilities, one high and five medium; Help Net notes it leaves open whether either exploited bug is the high-severity one. Acronis asks 1.9.3 users to update to 1.9.3.1036 as soon as possible; for 1.9.4 a fixed build is being prepared and until it ships the advice is to downgrade to 1.9.3. After updating, the same signs apply (unexpected changes to protection plans, unknown pre/post commands in Backup Options), and where compromise is suspected Help Net says the advisory has admins delete the local API client and register a new hosting-panel API client with a new client ID and secret ([Help Net Security, 2026-12-16](https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/)). The report does not tie these bugs to CVE-2026-87887, and Acronis's own update page could not be read, so these details are as Help Net relays them.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… cPanel & WHM deployments and CISA listed the flaw on [-2026-12-03; fixed builds are 1.9.3.1031 for the cPanel & WHM plugin-]{+2026-12-03. Help Net Security reported+} on [-1.9.3-]{+2026-12-16 that Acronis also sees two further bugs (SEC-12765 and SEC-12778, no CVEs) exploited+} and [-1.8.12-659-]{+asks 1.9.3 users+} for [-Plesk, while, as of 2026-12-04, plugin-]{+hotfix 1.9.3.1036;+} 1.9.4 has no fixed build [-yet.-]{+and the Plesk fix is 1.8.12-659.+}
@@ -9 +9 @@ discovered_at: "2026-12-04T04:22:14Z"
updated_at: [-null-]{+"2026-12-17T04:44:39Z"+}
@@ -42,0 +43,4 @@ sources:
  {+- url: "https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/"+}
{+    publisher: "Help Net Security"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
@@ -50,0 +55,3 @@ evidence:
  {+- quote: "Exploitation of SEC-12765 and SEC-12778 has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments"+}
{+    publisher: "Help Net Security (quoting Acronis)"+}
{+    source_url: "https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/"+}
@@ -52,2 +59 @@ verification: multi-source
sourcing_note: [->-]
[-  Acronis,-]{+"Acronis,+} the vendor and the CVE's assigner, is the primary source and states the [-exploitation;-]{+exploitation, which+} CISA's catalogue listing confirms[-it-] without describing the [-attacks. The-]{+attacks; the+} CVSS 3.0[-base-] score of 7.5 is carried by the ENISA EUVD record, which Acronis [-assigned,-]{+assigned. The two further exploited bugs+} and[-matches-] the [-vector-]{+hotfix rest+} on [-the advisory.-]{+Help Net Security quoting Acronis's update notice, whose own page could not be read."+}
@@ -64,2 +70,11 @@ actions:
  - "Update the Acronis Backup plugin to build [-1.9.3.1031-]{+1.9.3.1036+} (downgrade version 1.9.4 to [-1.9.3)-]{+1.9.3 first)+} and the Plesk extension to build 1.8.12-659 on every cPanel … plans and pre/post commands in Backup Options for changes nobody [-made."-]{+made and, where compromise is suspected, replace the hosting-panel API client credentials."+}
updates:
  [-[]-]{+- at: "2026-12-17T04:44:39Z"+}
{+    run_id: 2026-12-17T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Help Net Security reports that Acronis detected exploitation of two further bugs in the Acronis+}
{+      Backup plugin for cPanel & WHM, SEC-12765 and SEC-12778 (no CVE, CVSS or technical detail given),+}
{+      and asks 1.9.3 users to update to hotfix build 1.9.3.1036, which covers six vulnerabilities; whether+}
{+      the exploited bugs are among them is not stated.+}
{+    fields: [actions, body, evidence, sources, sourcing_note, summary]+}
@@ -71 +86 @@ Acronis advisory SEC-12645 describes a high-severity improper-authorization flaw
Fixes: on the 1.9.3 plugin Acronis [-asks-]{+asked on 2026-12-03+} for an update to build [-1.9.3.1031;-]{+1.9.3.1031 ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)) and now asks for build 1.9.3.1036 ([Help Net Security, 2026-12-16](https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/));+} for 1.9.4 it has, as of 2026-12-04, no fixed build …
@@ -73 +88 @@ Fixes: on the 1.9.3 plugin Acronis asks for an update to build 1.9.3.1031; for 1
… installed build in the hosting panel and compare it with [-1.9.3.1031,-]{+1.9.3.1036,+} 1.9.4 and 1.8.12-659.
@@ -77,0 +93,4 @@ Fixes: on the 1.9.3 plugin Acronis asks for an update to build 1.9.3.1031; for 1

{+## Update — 2026-12-17T04:44:39Z+}

{+Help Net Security reports that Acronis has detected exploitation of two further … (213 words, whole in the current state above) … not be read, so these details are as Help Net relays them.+}

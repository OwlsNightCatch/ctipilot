# review entries/2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve.md against 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95 for 2026-12-17T0355Z-intel: current state and every change whole; collapsed: sources 3/5, evidence 2/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-87887, Acronis Backup plugin for cPanel & WHM exploited and on CISA KEV, Plesk extension also affected (CVSS 3.0 7.5)"
    5  headline: "Acronis Backup plugin for cPanel & WHM is exploited and on CISA KEV; update the Plesk extension too"
    6  summary: >
    7    Acronis advisory SEC-12645 of 2026-12-03 covers CVE-2026-87887, an improper-authorization flaw in the Acronis Backup plugin for cPanel & WHM and the Acronis Backup extension for Plesk that discloses sensitive information to an unauthenticated network request. Acronis says it has detected exploitation in limited, targeted attacks against cPanel & WHM deployments and CISA listed the flaw on 2026-12-03. Acronis's update notice of 2026-12-15 says it also sees two further bugs (SEC-12765 and SEC-12778, no CVEs) exploited and asks 1.9.3 users for hotfix 1.9.3.1036; as of 2026-12-15 1.9.4 has no fixed build and the Plesk fix is 1.8.12-659.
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
   43    - url: "https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc"
   44      publisher: "Acronis (update notice, cPanel & WHM plugin 1.9.3 HF5)"
   45      date: "2026-12-15"
   46      role: primary
   47    - url: "https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/"
   48      publisher: "Help Net Security"
   49      date: "2026-12-16"
   50      role: corroborating
   51  closed_sources: []
   52  evidence:
        … 2 evidence record(s) unchanged since 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95, lines 53-58
   59    - quote: "Exploitation of SEC-12765 and SEC-12778 has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments"
   60      publisher: "Acronis"
   61      source_url: "https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc"
   62  verification: multi-source
   63  sourcing_note: "Acronis, the vendor and the CVE's assigner, is the primary source and states the exploitation, which CISA's catalogue listing confirms without describing the attacks; the CVSS 3.0 score of 7.5 is carried by the ENISA EUVD record, which Acronis assigned. The two further exploited bugs and the hotfix come from Acronis's update notice of 2026-12-15, which Help Net Security reported a day later."
   64  confidence: high
   65  references: []
   66  deep_dive: false
   67  deep_dive_category: null
   68  org_triage: null
   69  classification:
   70    reliability: A
   71    credibility: 1
   72  watchlist_hit: false
   73  actions:
   74    - "Update the Acronis Backup plugin to build 1.9.3.1036 (downgrade version 1.9.4 to 1.9.3 first) and the Plesk extension to build 1.8.12-659 on every cPanel & WHM and Plesk server that has it, then check protection plans and pre/post commands in Backup Options for changes nobody made and, where compromise is suspected, replace the hosting-panel API client credentials."
   75  updates:
   76    - at: "2026-12-17T04:44:39Z"
   77      run_id: 2026-12-17T0355Z-intel
   78      type: update
   79      summary: >
   80        Acronis's update notice of 2026-12-15 reports exploitation of two further bugs in the Acronis Backup
   81        plugin for cPanel & WHM, SEC-12765 and SEC-12778 (no CVE, CVSS or technical detail given), and asks
   82        1.9.3 users to update to hotfix build 1.9.3.1036, which covers six vulnerabilities; Help Net
   83        Security notes it leaves open whether either exploited bug is the high-severity one.
   84      fields: [actions, body, evidence, sources, sourcing_note, summary]
   85  migrated_from: null
   86  ---
   87  
   88  Acronis advisory SEC-12645 describes a high-severity improper-authorization flaw (CWE-863) in the Acronis Backup plugin for cPanel & WHM and the Acronis Backup extension for Plesk that allows sensitive information disclosure; the CVSS 3.0 vector is network, no privileges, no user interaction, high confidentiality impact only ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)). Acronis states that exploitation has been detected in the wild in limited, targeted attacks against cPanel & WHM deployments of the plugin, and names no actor, victim count or technique ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)). CISA added CVE-2026-87887 to its Known Exploited Vulnerabilities catalogue on 2026-12-03 ([CISA, 2026-12-03](https://www.cisa.gov/news-events/alerts/2026/12/03/cisa-adds-one-known-exploited-vulnerability-catalog)). ENISA's EUVD record, assigned by Acronis, lists the Plesk extension before build 1.8.12.659 and the cPanel & WHM plugin before build 1.9.3.1031, plus version 1.9.4, as affected ([ENISA EUVD, 2026-12-03](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143373)).
   89  
   90  Fixes: on the 1.9.3 plugin the advisory asks for an update to build 1.9.3.1031 ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)) and the update notice asks for build 1.9.3.1036 ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)); for 1.9.4 it has, as of 2026-12-04, no fixed build and says to downgrade to 1.9.3, for which a hotfix is published; the Plesk extension is fixed in build 1.8.12-659, with command-line installation documented where the Plesk catalogue lags ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)). The advisory does not say what data the flaw discloses, how the attackers used it, which interface must be reachable, or whether the Plesk extension is exploited.
   91  
   92  **Exposure:** every cPanel & WHM or Plesk server that has the Acronis Backup plugin or extension installed; read the installed build in the hosting panel and compare it with 1.9.3.1036, 1.9.4 and 1.8.12-659.
   93  
   94  **Detection:** audit the backup product's configuration on each such server. Acronis lists unexpected changes to protection plans and unknown pre/post commands configured in Backup Options as the signs to check ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)); it names no log source.
   95  
   96  **Defender takeaway:** update or downgrade as above on every affected hosting server now, because exploitation is confirmed by the vendor and the catalogue, and run the plan and pre/post-command check afterwards, since the advisory does not say an update reverses changes already made.
   97  
   98  ## Update — 2026-12-17T04:44:39Z
   99  
  100  Acronis's update notice for the cPanel & WHM plugin version 1.9.3 HF5 reports exploitation of two further bugs, SEC-12765 and SEC-12778: "Exploitation of SEC-12765 and SEC-12778 has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments" ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)). The notice gives only Acronis's internal IDs, with no CVE, CVSS score or technical detail, and says build 1.9.3.1036 (HF5) fixes six vulnerabilities, one high and five medium ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)); Help Net Security, which reported the notice on 2026-12-16, notes it leaves open whether either exploited bug is the high-severity one ([Help Net Security, 2026-12-16](https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/)). Acronis asks 1.9.3 users to update to 1.9.3.1036 as soon as possible; for 1.9.4 a fixed build is being prepared and until it ships the advice is to downgrade to 1.9.3 ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)). After updating, the same signs apply (unexpected changes to protection plans, unknown pre/post commands in Backup Options), and where compromise is suspected the notice has admins delete the local API client and register a new hosting-panel API client with a new client ID and secret ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)). The notice names no CVE and does not tie these bugs to CVE-2026-87887.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e6553b57105a0f4a10dc939fc1e11dc6e61ec95: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… cPanel & WHM deployments and CISA listed the flaw on [-2026-12-03; fixed builds are 1.9.3.1031 for the cPanel & WHM plugin on 1.9.3-]{+2026-12-03. Acronis's update notice of 2026-12-15 says it also sees two further bugs (SEC-12765+} and [-1.8.12-659-]{+SEC-12778, no CVEs) exploited and asks 1.9.3 users+} for [-Plesk, while,-]{+hotfix 1.9.3.1036;+} as of [-2026-12-04, plugin-]{+2026-12-15+} 1.9.4 has no fixed build [-yet.-]{+and the Plesk fix is 1.8.12-659.+}
@@ -9 +9 @@ discovered_at: "2026-12-04T04:22:14Z"
updated_at: [-null-]{+"2026-12-17T04:44:39Z"+}
@@ -42,0 +43,8 @@ sources:
  {+- url: "https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc"+}
{+    publisher: "Acronis (update notice, cPanel & WHM plugin 1.9.3 HF5)"+}
{+    date: "2026-12-15"+}
{+    role: primary+}
{+  - url: "https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/"+}
{+    publisher: "Help Net Security"+}
{+    date: "2026-12-16"+}
{+    role: corroborating+}
@@ -50,0 +59,3 @@ evidence:
  {+- quote: "Exploitation of SEC-12765 and SEC-12778 has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments"+}
{+    publisher: "Acronis"+}
{+    source_url: "https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc"+}
@@ -52,2 +63 @@ verification: multi-source
sourcing_note: [->-]
[-  Acronis,-]{+"Acronis,+} the vendor and the CVE's assigner, is the primary source and states the [-exploitation;-]{+exploitation, which+} CISA's catalogue listing confirms[-it-] without describing the [-attacks. The-]{+attacks; the+} CVSS 3.0[-base-] score of 7.5 is carried by the ENISA EUVD record, which Acronis [-assigned,-]{+assigned. The two further exploited bugs+} and[-matches-] the [-vector on the advisory.-]{+hotfix come from Acronis's update notice of 2026-12-15, which Help Net Security reported a day later."+}
@@ -64,2 +74,11 @@ actions:
  - "Update the Acronis Backup plugin to build [-1.9.3.1031-]{+1.9.3.1036+} (downgrade version 1.9.4 to [-1.9.3)-]{+1.9.3 first)+} and the Plesk extension to build 1.8.12-659 on every cPanel … plans and pre/post commands in Backup Options for changes nobody [-made."-]{+made and, where compromise is suspected, replace the hosting-panel API client credentials."+}
updates:
  [-[]-]{+- at: "2026-12-17T04:44:39Z"+}
{+    run_id: 2026-12-17T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Acronis's update notice of 2026-12-15 reports exploitation of two further bugs in the Acronis Backup+}
{+      plugin for cPanel & WHM, SEC-12765 and SEC-12778 (no CVE, CVSS or technical detail given), and asks+}
{+      1.9.3 users to update to hotfix build 1.9.3.1036, which covers six vulnerabilities; Help Net+}
{+      Security notes it leaves open whether either exploited bug is the high-severity one.+}
{+    fields: [actions, body, evidence, sources, sourcing_note, summary]+}
@@ -71 +90 @@ Acronis advisory SEC-12645 describes a high-severity improper-authorization flaw
Fixes: on the 1.9.3 plugin [-Acronis-]{+the advisory+} asks for an update to build [-1.9.3.1031;-]{+1.9.3.1031 ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)) and the update notice asks for build 1.9.3.1036 ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc));+} for 1.9.4 it has, as of 2026-12-04, no fixed build …
@@ -73 +92 @@ Fixes: on the 1.9.3 plugin Acronis asks for an update to build 1.9.3.1031; for 1
… installed build in the hosting panel and compare it with [-1.9.3.1031,-]{+1.9.3.1036,+} 1.9.4 and 1.8.12-659.
@@ -77,0 +97,4 @@ Fixes: on the 1.9.3 plugin Acronis asks for an update to build 1.9.3.1031; for 1

{+## Update — 2026-12-17T04:44:39Z+}

{+Acronis's update notice for the cPanel & WHM plugin version 1.9.3 HF5 … (195 words, whole in the current state above) … notice names no CVE and does not tie these bugs to CVE-2026-87887.+}

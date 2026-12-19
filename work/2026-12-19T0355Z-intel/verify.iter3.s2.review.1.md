# review entries/2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve.md against 79e1a7e5c7b683551466e0f3895a0b61c0917cce for 2026-12-19T0355Z-intel: current state and every change whole; collapsed: sources 5/10, evidence 3/5, updates 1/2, sections 0/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-87887, Acronis Backup plugin for cPanel & WHM exploited and on CISA KEV, Plesk extension also affected (CVSS 3.0 7.5)"
    5  headline: "Acronis Backup plugin for cPanel & WHM is exploited and on CISA KEV; update the Plesk extension too"
    6  summary: >
    7    Acronis advisory SEC-12645 of 2026-12-03 covers CVE-2026-87887, an improper-authorization flaw in the Acronis Backup plugin for cPanel & WHM and the extension for Plesk that discloses sensitive information to an unauthenticated network request; Acronis detected exploitation in limited, targeted attacks and CISA listed it on 2026-12-03. Acronis also reports exploitation of two local privilege escalations in the cPanel & WHM plugin, CVE-2026-152070 and CVE-2026-152079, which CISA listed on 2026-12-18. The 1.9.3 fix is build 1.9.3.1039; 1.9.4 has no fixed build as of 2026-12-15, so Acronis says to downgrade; the Plesk fix is 1.8.12-659, and Acronis now asks for build 1.8.13.666.
    8  discovered_at: "2026-12-04T04:22:14Z"
    9  updated_at: "2026-12-19T04:47:40Z"
   10  event_date: "2026-12-03"
   11  run_id: 2026-12-04T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, actively-exploited, cisa-kev, pre-auth, info-disclosure, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:acronis-backup-plugin-for-cpanel-whm-linux", "product:acronis-backup-extension-for-plesk-linux"]
   18  techniques: [T1190, T1068]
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
   29      fixed: "cPanel & WHM plugin 1.9.3.1031 (1.9.4: no fixed build as of 2026-12-04, Acronis says downgrade to 1.9.3); Plesk extension 1.8.12-659 (1.8.13.666 requested later)"
   30    - id: CVE-2026-152070
   31      cvss: "8.8"
   32      epss: null
   33      type: priv-esc
   34      vector: local
   35      auth: post-auth
   36      status: [exploited, cisa-kev, patch-available]
   37      affected: "Acronis Backup plugin for cPanel & WHM (Linux) before build 1.9.3.1039"
   38      fixed: "cPanel & WHM plugin 1.9.3.1039 (HF5); 1.9.4: no fixed build as of 2026-12-15, Acronis says downgrade to 1.9.3"
   39    - id: CVE-2026-152079
   40      cvss: "8.8"
   41      epss: null
   42      type: priv-esc
   43      vector: local
   44      auth: post-auth
   45      status: [exploited, cisa-kev, patch-available]
   46      affected: "Acronis Backup plugin for cPanel & WHM (Linux) before build 1.9.3.1039"
   47      fixed: "cPanel & WHM plugin 1.9.3.1039 (HF5); 1.9.4: no fixed build as of 2026-12-15, Acronis says downgrade to 1.9.3"
   48  sources:
        … 5 sources record(s) unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, lines 49-68
   69    - url: "https://security-advisory.acronis.com/advisories/SEC-12765"
   70      publisher: "Acronis Security Advisory Database (SEC-12765)"
   71      date: "2026-12-17"
   72      role: primary
   73    - url: "https://security-advisory.acronis.com/advisories/SEC-12778"
   74      publisher: "Acronis Security Advisory Database (SEC-12778)"
   75      date: "2026-12-17"
   76      role: primary
   77    - url: "https://security-advisory.acronis.com/updates/UPD-2612-c862-3fbe"
   78      publisher: "Acronis (update notice, cPanel & WHM plugin 1.9.3 HF6)"
   79      date: "2026-12-18"
   80      role: corroborating
   81    - url: "https://security-advisory.acronis.com/updates/UPD-2612-2b75-effa"
   82      publisher: "Acronis (update notice, Plesk extension 1.8.13)"
   83      date: "2026-12-17"
   84      role: corroborating
   85    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   86      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   87      date: "2026-12-18"
   88      role: corroborating
   89  closed_sources: []
   90  evidence:
        … 3 evidence record(s) unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, lines 91-99
  100    - quote: "Acronis Backup Improper Authorization Vulnerability"
  101      publisher: "CISA Known Exploited Vulnerabilities catalogue"
  102      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  103    - quote: "Acronis Backup OS Command Injection Vulnerability"
  104      publisher: "CISA Known Exploited Vulnerabilities catalogue"
  105      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  106  verification: multi-source
  107  sourcing_note: "Acronis, the vendor and the CVE's assigner, is the primary source and states the exploitation, which CISA's catalogue listing confirms without describing the attacks; the CVSS 3.0 score of 7.5 is carried by the ENISA EUVD record, which Acronis assigned. The two further exploited bugs, the hotfix build and the post-update checks come from Acronis's update notice of 2026-12-15, which Help Net Security reported a day later; their CVE ids, scores and weakness classes come from advisories SEC-12765 and SEC-12778, and their catalogue listing from CISA's feed."
  108  confidence: high
  109  references: []
  110  deep_dive: false
  111  deep_dive_category: null
  112  org_triage: null
  113  classification:
  114    reliability: A
  115    credibility: 1
  116  watchlist_hit: false
  117  actions:
  118    - "Update the Acronis Backup plugin to build 1.9.3.1039 (downgrade version 1.9.4 to 1.9.3 first) and the Plesk extension to build 1.8.13.666 (1.8.12-659 fixes CVE-2026-87887) on every cPanel & WHM and Plesk server that has it, then check protection plans and pre/post commands in Backup Options for changes nobody made and, where compromise is suspected, replace the hosting-panel API client credentials."
  119  updates:
  120  … 2026-12-17T04:44:39Z update: Acronis's update notice of 2026-12-15 reports exploitation of two further bugs in the Acronis Backup plugin for cPanel & WHM, SEC-12765 and SEC-12778 (no CVE, CVSS or technical detail given), and asks 1.9.3 users to update to hotfix build 1.9.3.1036, which covers six vulnerabilities; Help Net Security notes it leaves open whether either exploited bug is the high-severity one.
  129    - at: "2026-12-19T04:47:40Z"
  130      run_id: 2026-12-19T0355Z-intel
  131      type: update
  132      summary: >
  133        CISA listed two Acronis Backup plugin for cPanel & WHM local privilege escalations, CVE-2026-152070
  134        and CVE-2026-152079, on 2026-12-18; they are the SEC-12765 and SEC-12778 bugs Acronis reports
  135        exploited in limited, targeted attacks. Acronis's update notice gives build 1.9.3.1039 (HF5) as the
  136        fixed build, replacing 1.9.3.1036; a later notice (HF6) fixes three further local flaws with no
  137        signs of exploitation, and the Plesk extension notice asks for build 1.8.13.666.
  138      fields: [actions, body, cves, evidence, sources, sourcing_note, summary, techniques]
  139  migrated_from: null
  140  ---
  141  
  142  Acronis advisory SEC-12645 describes a high-severity improper-authorization flaw (CWE-863) in the Acronis Backup plugin for cPanel & WHM and the Acronis Backup extension for Plesk that allows sensitive information disclosure; the CVSS 3.0 vector is network, no privileges, no user interaction, high confidentiality impact only ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)). Acronis states that exploitation has been detected in the wild in limited, targeted attacks against cPanel & WHM deployments of the plugin, and names no actor, victim count or technique ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)). CISA added CVE-2026-87887 to its Known Exploited Vulnerabilities catalogue on 2026-12-03 ([CISA, 2026-12-03](https://www.cisa.gov/news-events/alerts/2026/12/03/cisa-adds-one-known-exploited-vulnerability-catalog)). ENISA's EUVD record, assigned by Acronis, lists the Plesk extension before build 1.8.12.659 and the cPanel & WHM plugin before build 1.9.3.1031, plus version 1.9.4, as affected ([ENISA EUVD, 2026-12-03](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143373)).
  143  
  144  Fixes: on the 1.9.3 plugin the advisory asks for an update to build 1.9.3.1031 ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)) and the update notice asks for build 1.9.3.1039 ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)); for 1.9.4 it has, as of 2026-12-04, no fixed build and says to downgrade to 1.9.3, for which a hotfix is published; the Plesk extension is fixed in build 1.8.12-659, with command-line installation documented where the Plesk catalogue lags ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)); a later notice asks for build 1.8.13.666, which fixes four further high flaws ([Acronis, 2026-12-17](https://security-advisory.acronis.com/updates/UPD-2612-2b75-effa)). The advisory does not say what data the flaw discloses, how the attackers used it, which interface must be reachable, or whether the Plesk extension is exploited.
  145  
  146  **Exposure:** every cPanel & WHM or Plesk server that has the Acronis Backup plugin or extension installed; read the installed build in the hosting panel and compare it with 1.9.3.1039, 1.9.4 and 1.8.13.666.
  147  
  148  **Detection:** audit the backup product's configuration on each such server. Acronis lists unexpected changes to protection plans and unknown pre/post commands configured in Backup Options as the signs to check ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)); it names no log source.
  149  
  150  **Defender takeaway:** update or downgrade as above on every affected hosting server now, because exploitation is confirmed by the vendor and the catalogue, and run the plan and pre/post-command check afterwards, since the advisory does not say an update reverses changes already made.
  151  
  152  ## Update — 2026-12-17T04:44:39Z
  153  
  154  Acronis's update notice for the cPanel & WHM plugin version 1.9.3 HF5 reports exploitation of two further bugs, SEC-12765 and SEC-12778: "Exploitation of SEC-12765 and SEC-12778 has been detected in the wild in limited, targeted attacks against Acronis Backup plugin for cPanel & WHM deployments" ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)). The notice's description names the bugs only by Acronis's internal IDs and gives no technical detail ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)). Help Net Security, reporting the notice on 2026-12-16, gave hotfix build 1.9.3.1036 (HF5) as fixing six vulnerabilities, one high and five medium, and noted it left open whether either exploited bug was the high-severity one ([Help Net Security, 2026-12-16](https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/)); the notice has since been revised to build 1.9.3.1039, as the 2026-12-19 update records. Acronis asks 1.9.3 users to update as soon as possible; for 1.9.4 a fixed build is being prepared and until it ships the advice is to downgrade to 1.9.3 ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)). After updating, the same signs apply (unexpected changes to protection plans, unknown pre/post commands in Backup Options), and where compromise is suspected the notice has admins delete the local API client and register a new hosting-panel API client with a new client ID and secret ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)).
  155  
  156  ## Update — 2026-12-19T04:47:40Z
  157  
  158  CISA added CVE-2026-152070 and CVE-2026-152079 to its Known Exploited Vulnerabilities catalogue on 2026-12-18 ([CISA, 2026-12-18](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). They are the bugs Acronis tracks as SEC-12765, an improper authorization in system log collection (CWE-863), and SEC-12778, an OS command injection (CWE-78): Acronis published both on 2026-12-17 as local privilege escalation, rates each high at CVSS 3.0 8.8 (local vector, low privileges, changed scope) and lists the Acronis Backup plugin for cPanel & WHM (Linux) before build 1.9.3.1039 as affected ([Acronis SEC-12765, 2026-12-17](https://security-advisory.acronis.com/advisories/SEC-12765); [Acronis SEC-12778, 2026-12-17](https://security-advisory.acronis.com/advisories/SEC-12778)). Acronis's update notice for the 1.9.3 hotfix HF5 states that exploitation of both was detected in the wild in limited, targeted attacks against plugin deployments ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)).
  159  
  160  Help Net Security's report of 2026-12-16 gave the fixed build as 1.9.3.1036 with one high and five medium fixes ([Help Net Security, 2026-12-16](https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/)); the notice, as read on 2026-12-19, gives 1.9.3.1039 (HF5), with five high and one medium fix ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)). Acronis's Plesk notice asks for extension build 1.8.13.666, which fixes four further high flaws, with no signs of exploitation ([Acronis, 2026-12-17](https://security-advisory.acronis.com/updates/UPD-2612-2b75-effa)). A notice for version 1.9.3 HF6 fixes two further high local issues and one low, and Acronis says it sees no signs of active exploitation of them ([Acronis, 2026-12-18](https://security-advisory.acronis.com/updates/UPD-2612-c862-3fbe)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 79e1a7e5c7b683551466e0f3895a0b61c0917cce: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… the Acronis Backup plugin for cPanel & WHM and the[-Acronis Backup-] extension for Plesk that discloses sensitive information to an unauthenticated network [-request.-]{+request;+} Acronis[-says it has-] detected exploitation in limited, targeted attacks[-against cPanel & WHM deployments-] and CISA listed [-the flaw-]{+it+} on 2026-12-03. [-Acronis's update notice of 2026-12-15 says it-]{+Acronis+} also [-sees-]{+reports exploitation of+} two [-further bugs (SEC-12765 and SEC-12778, no CVEs) exploited-]{+local privilege escalations in the cPanel & WHM plugin, CVE-2026-152070+} and [-asks-]{+CVE-2026-152079, which CISA listed on 2026-12-18. The+} 1.9.3 [-users for hotfix 1.9.3.1036; as of 2026-12-15-]{+fix is build 1.9.3.1039;+} 1.9.4 has no fixed build [-and-]{+as of 2026-12-15, so Acronis says to downgrade;+} the Plesk fix is [-1.8.12-659.-]{+1.8.12-659, and Acronis now asks for build 1.8.13.666.+}
@@ -9 +9 @@ discovered_at: "2026-12-04T04:22:14Z"
updated_at: [-"2026-12-17T04:44:39Z"-]{+"2026-12-19T04:47:40Z"+}
@@ -18 +18 @@ entities: ["product:acronis-backup-plugin-for-cpanel-whm-linux", "product:acroni
techniques: [-[T1190]-]{+[T1190, T1068]+}
@@ -29 +29,19 @@ cves:
… as of 2026-12-04, Acronis says downgrade to 1.9.3); Plesk extension [-1.8.12-659"-]{+1.8.12-659 (1.8.13.666 requested later)"+}
{+  - id: CVE-2026-152070+}
{+    cvss: "8.8"+}
{+    epss: null+}
{+    type: priv-esc+}
{+    vector: local+}
{+    auth: post-auth+}
{+    status: [exploited, cisa-kev, patch-available]+}
{+    affected: "Acronis Backup plugin for cPanel & WHM (Linux) before build 1.9.3.1039"+}
{+    fixed: "cPanel & WHM plugin 1.9.3.1039 (HF5); 1.9.4: no fixed build as of 2026-12-15, Acronis says downgrade to 1.9.3"+}
{+  - id: CVE-2026-152079+}
{+    cvss: "8.8"+}
{+    epss: null+}
{+    type: priv-esc+}
{+    vector: local+}
{+    auth: post-auth+}
{+    status: [exploited, cisa-kev, patch-available]+}
{+    affected: "Acronis Backup plugin for cPanel & WHM (Linux) before build 1.9.3.1039"+}
{+    fixed: "cPanel & WHM plugin 1.9.3.1039 (HF5); 1.9.4: no fixed build as of 2026-12-15, Acronis says downgrade to 1.9.3"+}
@@ -50,0 +69,20 @@ sources:
  {+- url: "https://security-advisory.acronis.com/advisories/SEC-12765"+}
{+    publisher: "Acronis Security Advisory Database (SEC-12765)"+}
{+    date: "2026-12-17"+}
{+    role: primary+}
{+  - url: "https://security-advisory.acronis.com/advisories/SEC-12778"+}
{+    publisher: "Acronis Security Advisory Database (SEC-12778)"+}
{+    date: "2026-12-17"+}
{+    role: primary+}
{+  - url: "https://security-advisory.acronis.com/updates/UPD-2612-c862-3fbe"+}
{+    publisher: "Acronis (update notice, cPanel & WHM plugin 1.9.3 HF6)"+}
{+    date: "2026-12-18"+}
{+    role: corroborating+}
{+  - url: "https://security-advisory.acronis.com/updates/UPD-2612-2b75-effa"+}
{+    publisher: "Acronis (update notice, Plesk extension 1.8.13)"+}
{+    date: "2026-12-17"+}
{+    role: corroborating+}
{+  - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-12-18"+}
{+    role: corroborating+}
@@ -61,0 +100,6 @@ evidence:
  {+- quote: "Acronis Backup Improper Authorization Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+  - quote: "Acronis Backup OS Command Injection Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -63 +107 @@ verification: multi-source
… ENISA EUVD record, which Acronis assigned. The two further exploited [-bugs and-]{+bugs,+} the hotfix {+build and the post-update checks+} come from Acronis's update notice of 2026-12-15, which Help Net Security reported a day [-later."-]{+later; their CVE ids, scores and weakness classes come from advisories SEC-12765 and SEC-12778, and their catalogue listing from CISA's feed."+}
@@ -74 +118 @@ actions:
  - "Update the Acronis Backup plugin to build [-1.9.3.1036-]{+1.9.3.1039+} (downgrade version 1.9.4 to 1.9.3 first) and the Plesk extension to build [-1.8.12-659-]{+1.8.13.666 (1.8.12-659 fixes CVE-2026-87887)+} on every cPanel & WHM and Plesk server that has …
@@ -84,0 +129,10 @@ updates:
  {+- at: "2026-12-19T04:47:40Z"+}
{+    run_id: 2026-12-19T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CISA listed two Acronis Backup plugin for cPanel & WHM local privilege escalations, CVE-2026-152070+}
{+      and CVE-2026-152079, on 2026-12-18; they are the SEC-12765 and SEC-12778 bugs Acronis reports+}
{+      exploited in limited, targeted attacks. Acronis's update notice gives build 1.9.3.1039 (HF5) as the+}
{+      fixed build, replacing 1.9.3.1036; a later notice (HF6) fixes three further local flaws with no+}
{+      signs of exploitation, and the Plesk extension notice asks for build 1.8.13.666.+}
{+    fields: [actions, body, cves, evidence, sources, sourcing_note, summary, techniques]+}
@@ -90 +144 @@ Acronis advisory SEC-12645 describes a high-severity improper-authorization flaw
… 1.9.3.1031 ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)) and the update notice asks for build [-1.9.3.1036-]{+1.9.3.1039+} ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)); for 1.9.4 it has, as of 2026-12-04, no … with command-line installation documented where the Plesk catalogue lags ([Acronis, [-2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)).-]{+2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)); a later notice asks for build 1.8.13.666, which fixes four further high flaws ([Acronis, 2026-12-17](https://security-advisory.acronis.com/updates/UPD-2612-2b75-effa)).+} The advisory does not say what data the flaw discloses, …
@@ -92 +146 @@ Fixes: on the 1.9.3 plugin the advisory asks for an update to build 1.9.3.1031 (
… installed build in the hosting panel and compare it with [-1.9.3.1036,-]{+1.9.3.1039,+} 1.9.4 and [-1.8.12-659.-]{+1.8.13.666.+}
@@ -100 +154,7 @@ Fixes: on the 1.9.3 plugin the advisory asks for an update to build 1.9.3.1031 (
… Backup plugin for cPanel & WHM deployments" ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)). The [-notice gives-]{+notice's description names the bugs+} only {+by+} Acronis's internal [-IDs, with-]{+IDs and gives+} no[-CVE, CVSS score or-] technical [-detail, and says-]{+detail ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)). Help Net Security, reporting the notice on 2026-12-16, gave hotfix+} build 1.9.3.1036 (HF5) [-fixes-]{+as fixing+} six vulnerabilities, one high and five [-medium ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)); Help Net Security, which reported the notice on 2026-12-16, notes-]{+medium, and noted+} it [-leaves-]{+left+} open whether either exploited bug [-is-]{+was+} the high-severity one ([Help Net Security, [-2026-12-16](https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/)).-]{+2026-12-16](https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/)); the notice has since been revised to build 1.9.3.1039, as the 2026-12-19 update records.+} Acronis asks 1.9.3 users to update[-to 1.9.3.1036-] as soon as possible; for 1.9.4 a fixed build is …

[-The-]{+## Update — 2026-12-19T04:47:40Z+}

{+CISA added CVE-2026-152070 and CVE-2026-152079 to its Known Exploited Vulnerabilities catalogue on … (84 words, whole in the current state above) … build 1.9.3.1039 as affected ([Acronis SEC-12765, 2026-12-17](https://security-advisory.acronis.com/advisories/SEC-12765); [Acronis SEC-12778, 2026-12-17](https://security-advisory.acronis.com/advisories/SEC-12778)). Acronis's update+} notice [-names-]{+for the 1.9.3 hotfix HF5 states that exploitation of both was detected in the wild in limited, targeted attacks against plugin deployments ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)).+}

{+Help Net Security's report of 2026-12-16 gave the fixed build as 1.9.3.1036 … (56 words, whole in the current state above) … asks for extension build 1.8.13.666, which fixes four further high flaws, with+} no [-CVE-]{+signs of exploitation ([Acronis, 2026-12-17](https://security-advisory.acronis.com/updates/UPD-2612-2b75-effa)). A notice for version 1.9.3 HF6 fixes two further high local issues+} and [-does not tie these bugs to CVE-2026-87887.-]{+one low, and Acronis says it sees no signs of active exploitation of them ([Acronis, 2026-12-18](https://security-advisory.acronis.com/updates/UPD-2612-c862-3fbe)).+}

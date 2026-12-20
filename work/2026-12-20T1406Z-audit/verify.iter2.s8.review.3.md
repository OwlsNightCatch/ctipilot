# review entries/2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 10/10, evidence 5/5, updates 2/3, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-87887, Acronis Backup plugin for cPanel & WHM exploited and on CISA KEV, Plesk extension also affected (CVSS 3.0 7.5)"
    5  headline: "Acronis Backup plugin for cPanel & WHM is exploited and on CISA KEV; update the Plesk extension too"
    6  summary: >
    7    Acronis advisory SEC-12645 of 2026-12-03 covers CVE-2026-87887, an improper-authorization flaw in the Acronis Backup plugin for cPanel & WHM and the extension for Plesk that discloses sensitive information to an unauthenticated network request; Acronis detected exploitation in limited, targeted attacks and CISA listed it on 2026-12-03. Acronis reports exploitation of two local privilege escalations in the cPanel & WHM plugin, CVE-2026-152070 and CVE-2026-152079, which CISA listed on 2026-12-18. The 1.9.3 fix is build 1.9.3.1039; 1.9.4 has no fixed build as of 2026-12-15, so Acronis says to downgrade; the Plesk fix is 1.8.12-659, and a 2026-12-17 notice asks for build 1.8.13.666.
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
        … 10 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 49-88
   89  closed_sources: []
   90  evidence:
        … 5 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 91-105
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
  118    - "Update the Acronis Backup plugin to build 1.9.3.1039 (downgrade version 1.9.4 to 1.9.3 first) and the Plesk extension to build 1.8.13.666 (1.8.12-659 fixes CVE-2026-87887) on every cPanel & WHM and Plesk server that has it, then check protection plans and pre/post commands in Backup Options for changes nobody made and, on a cPanel & WHM server where compromise is suspected, replace the hosting-panel API client credentials."
  119  updates:
  120  … 2026-12-17T04:44:39Z update: Acronis's update notice of 2026-12-15 reports exploitation of two further bugs in the Acronis Backup plugin for cPanel & WHM, SEC-12765 and SEC-12778 (no CVE, CVSS or technical detail given), and asks 1.9.3 users to update to hotfix build 1.9.3.1036, which covers six vulnerabilities; Help Net Security notes it leaves open whether either exploited bug is the high-severity one.
  129  … 2026-12-19T04:47:40Z update: CISA listed two Acronis Backup plugin for cPanel & WHM local privilege escalations, CVE-2026-152070 and CVE-2026-152079, on 2026-12-18; they are the SEC-12765 and SEC-12778 bugs Acronis reports exploited in limited, targeted attacks. Acronis's update notice gives build 1.9.3.1039 (HF5) as the fixed build, replacing 1.9.3.1036; a later notice (HF6) fixes three further local flaws with no signs of exploitation, and the Plesk extension notice asks for build 1.8.13.666.
  139    - at: "2026-12-20T15:44:06Z"
  140      run_id: 2026-12-20T1406Z-audit
  141      type: improvement
  142      internal: true
  143      summary: >
  144        The fixed-build clause names the notice's own revision date instead of the date it was read.
  145      fields: [body]
  146  migrated_from: null
  147  ---
  148  
  149  Acronis advisory SEC-12645 describes a high-severity improper-authorization flaw (CWE-863) in the Acronis Backup plugin for cPanel & WHM and the Acronis Backup extension for Plesk that allows sensitive information disclosure; the CVSS 3.0 vector is network, no privileges, no user interaction, high confidentiality impact only ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)). Acronis states that exploitation has been detected in the wild in limited, targeted attacks against cPanel & WHM deployments of the plugin, and names no actor, victim count or technique ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)). CISA added CVE-2026-87887 to its Known Exploited Vulnerabilities catalogue on 2026-12-03 ([CISA, 2026-12-03](https://www.cisa.gov/news-events/alerts/2026/12/03/cisa-adds-one-known-exploited-vulnerability-catalog)). ENISA's EUVD record, assigned by Acronis, lists the Plesk extension before build 1.8.12.659 and the cPanel & WHM plugin before build 1.9.3.1031, plus version 1.9.4, as affected ([ENISA EUVD, 2026-12-03](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-143373)).
  150  
  151  Fixes: on the 1.9.3 plugin the advisory asks for an update to build 1.9.3.1031 ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)) and the update notice asks for build 1.9.3.1039 ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)); for 1.9.4 it has, as of 2026-12-04, no fixed build and says to downgrade to 1.9.3, for which a hotfix is published; the Plesk extension is fixed in build 1.8.12-659, with command-line installation documented where the Plesk catalogue lags ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)); a later notice asks for build 1.8.13.666, which fixes four further high flaws ([Acronis, 2026-12-17](https://security-advisory.acronis.com/updates/UPD-2612-2b75-effa)). The advisory does not say what data the flaw discloses, how the attackers used it, which interface must be reachable, or whether the Plesk extension is exploited.
  152  
  153  **Exposure:** every cPanel & WHM or Plesk server that has the Acronis Backup plugin or extension installed; read the installed build in the hosting panel and compare it with 1.9.3.1039, 1.9.4 and 1.8.13.666.
  154  
  155  **Detection:** audit the backup product's configuration on each such server. Acronis lists unexpected changes to protection plans and unknown pre/post commands configured in Backup Options as the signs to check ([Acronis, 2026-12-03](https://security-advisory.acronis.com/advisories/SEC-12645)); it names no log source.
  156  
  157  **Defender takeaway:** update or downgrade as above on every affected hosting server now, because exploitation is confirmed by the vendor and the catalogue, and run the plan and pre/post-command check afterwards, since the advisory does not say an update reverses changes already made.
  158  
  159  ## Update — 2026-12-17T04:44:39Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 182 words, lines 159-162
  163  ## Update — 2026-12-19T04:47:40Z
  164  
  165  CISA added CVE-2026-152070 and CVE-2026-152079 to its Known Exploited Vulnerabilities catalogue on 2026-12-18 ([CISA, 2026-12-18](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). They are the bugs Acronis tracks as SEC-12765, an improper authorization in system log collection (CWE-863), and SEC-12778, an OS command injection (CWE-78): Acronis published both on 2026-12-17 as local privilege escalation, rates each high at CVSS 3.0 8.8 (local vector, low privileges, changed scope) and lists the Acronis Backup plugin for cPanel & WHM (Linux) before build 1.9.3.1039 as affected ([Acronis SEC-12765, 2026-12-17](https://security-advisory.acronis.com/advisories/SEC-12765); [Acronis SEC-12778, 2026-12-17](https://security-advisory.acronis.com/advisories/SEC-12778)). Acronis's update notice for the 1.9.3 hotfix HF5 states that exploitation of both was detected in the wild in limited, targeted attacks against plugin deployments ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)).
  166  
  167  Help Net Security's report of 2026-12-16 gave the fixed build as 1.9.3.1036 with one high and five medium fixes ([Help Net Security, 2026-12-16](https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/)); the notice, updated on 2026-12-17, gives 1.9.3.1039 (HF5), with five high and one medium fix ([Acronis, 2026-12-15](https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc)). Acronis's Plesk notice asks for extension build 1.8.13.666, which fixes four further high flaws, with no signs of exploitation ([Acronis, 2026-12-17](https://security-advisory.acronis.com/updates/UPD-2612-2b75-effa)). A notice for version 1.9.3 HF6 fixes two further high local issues and one low, and Acronis says it sees no signs of active exploitation of them ([Acronis, 2026-12-18](https://security-advisory.acronis.com/updates/UPD-2612-c862-3fbe)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -138,0 +139,7 @@ updates:
  {+- at: "2026-12-20T15:44:06Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      The fixed-build clause names the notice's own revision date instead of the date it was read.+}
{+    fields: [body]+}
@@ -160 +167 @@ CISA added CVE-2026-152070 and CVE-2026-152079 to its Known Exploited Vulnerabil
… and five medium fixes ([Help Net Security, 2026-12-16](https://www.helpnetsecurity.com/2026/12/16/acronis-backup-plugin-cpanel-vulnerabilities-exploited/)); the notice, [-as read-]{+updated+} on [-2026-12-19,-]{+2026-12-17,+} gives 1.9.3.1039 (HF5), with five high and one medium fix …

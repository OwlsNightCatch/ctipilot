# review entries/2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited.md against 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87 for 2026-12-24T0355Z-intel: current state and every change whole; collapsed: sources 3/6, evidence 1/4, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-156441 and CVE-2026-156442, Quantum CatDV Server: rogue administrator accounts and SQL injection, both exploited, fixed in 10.8.1"
    5  headline: "Quantum CatDV Server 10.8.1 fixes two exploited flaws: rogue administrator accounts and SQL injection"
    6  summary: >
    7    Quantum says previously unknown flaws in CatDV Server were exploited in a confirmed incident at a customer running 10.8.0, where its investigation indicates attackers created unauthorized administrator accounts and then used CatDV's reporting function to write files to the server. CISA added two flaws to its Known Exploited Vulnerabilities catalogue on 2026-12-23: CVE-2026-156441 (CVSS 3.1 9.1, no authentication) and CVE-2026-156442 (7.7, authenticated SQL injection). CatDV Server 10.8.1, which Quantum's release notes date 2026-12-04 and call a mandatory critical security fix, fixes both. The bulletin names no CVE or victim.
    8  discovered_at: "2026-12-21T04:16:43Z"
    9  updated_at: "2026-12-24T04:46:04Z"
   10  event_date: "2026-12-21"
   11  run_id: 2026-12-21T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, actively-exploited, zero-day, auth-bypass, patch-available, cisa-kev]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:quantum-catdv-server"]
   18  techniques: [T1190, T1136]
   19  affected_products: ["Quantum CatDV Server"]
   20  cves:
   21    - id: CVE-2026-156441
   22      cvss: "9.1"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, cisa-kev, patch-available]
   28      affected: "CatDV Server before 10.8.1 (the exploited incident ran 10.8.0)"
   29      fixed: "CatDV Server 10.8.1"
   30    - id: CVE-2026-156442
   31      cvss: "7.7"
   32      epss: null
   33      type: sqli
   34      vector: zero-click
   35      auth: admin-required
   36      status: [exploited, cisa-kev, patch-available]
   37      affected: "CatDV Server before 10.8.1"
   38      fixed: "CatDV Server 10.8.1"
   39  sources:
   40    - url: "https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability"
   41      publisher: "Quantum"
   42      date: "2026-12-24"
   43      role: primary
        … 3 sources record(s) unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, lines 44-55
   56    - url: "https://www.cisa.gov/news-events/alerts/2026/12/23/cisa-adds-four-known-exploited-vulnerabilities-catalog"
   57      publisher: "CISA"
   58      date: "2026-12-23"
   59      role: corroborating
   60    - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494"
   61      publisher: "ENISA EUVD"
   62      date: "2026-12-21"
   63      role: corroborating
   64  closed_sources: []
   65  evidence:
   66    - quote: "based on evidence of active exploitation."
   67      publisher: "CISA"
   68      source_url: "https://www.cisa.gov/news-events/alerts/2026/12/23/cisa-adds-four-known-exploited-vulnerabilities-catalog"
   69    - quote: "Quantum CatDV Server before 10.8.1 allows authenticated users to degrade confidentiality and integrity via the network, as exploited in the wild in December 2026."
   70      publisher: "ENISA EUVD"
   71      source_url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494"
   72    - quote: "Quantum identified previously unknown vulnerabilities affecting CatDV Server that were exploited during a confirmed security incident involving a customer running CatDV Server 10.8.0."
   73      publisher: "Quantum"
   74      source_url: "https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability"
        … 1 evidence record(s) unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, lines 75-77
   78  verification: multi-source
   79  sourcing_note: >
   80    Quantum speaks for its own product; its CatDV bulletin and downloads page print no publication day and are cited as read on 2026-12-24 and 2026-12-21. Both CVE records (MITRE as CNA, mirrored by ENISA's EUVD) repeat the exploitation statement and carry the CVSS scores; CISA listed both flaws as exploited on 2026-12-23; no independent telemetry and no victim name is published.
   81  confidence: medium
   82  references: []
   83  deep_dive: false
   84  deep_dive_category: null
   85  org_triage: null
   86  classification:
   87    reliability: A
   88    credibility: 2
   89  watchlist_hit: false
   90  actions:
   91    - "Upgrade every CatDV Server instance to 10.8.1, internet-facing ones first, taking any that cannot be upgraded offline, then audit its user list for administrator accounts nobody on the team created and the server for unexpected executable files: the update closes the creation path but does not remove what an attacker already made."
   92  updates:
   93    - at: "2026-12-24T04:46:04Z"
   94      run_id: 2026-12-24T0355Z-intel
   95      type: update
   96      summary: >
   97        CISA listed both Quantum CatDV Server flaws as exploited on 2026-12-23: the account-creation flaw
   98        CVE-2026-156441 and the authenticated SQL injection CVE-2026-156442, both fixed in 10.8.1; Quantum's
   99        bulletin also describes files written to the server after sign-in.
  100      fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title, verification]
  101  migrated_from: null
  102  ---
  103  
  104  Quantum's CatDV security bulletin says it identified previously unknown vulnerabilities affecting CatDV Server that were exploited during a confirmed security incident involving a customer running CatDV Server 10.8.0 ([Quantum, 2026-12-24](https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability)). Its investigation indicates that attackers exploited a vulnerability to create unauthorized administrator user accounts, used them to obtain authenticated access and then exploited the reporting functionality to write files to the underlying server; Quantum says successful exploitation could allow unauthorized commands on the server and access to credentials available to it ([Quantum, 2026-12-24](https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability)). The bulletin names no CVE, no victim and no indicators; both CVE records list Quantum's bulletin index as a reference ([ENISA EUVD, 2026-12-21](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503); [ENISA EUVD, 2026-12-21](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494)).
  105  
  106  The record for CVE-2026-156441, published 2026-12-21 with MITRE as CNA, says CatDV Server before 10.8.1 does not properly restrict creation of user accounts, so a remote attacker can create an account such as an administrator account and use it to obtain authenticated access, "as exploited in the wild in December 2026", and scores it CVSS 3.1 9.1 with no privileges and no user interaction required ([ENISA EUVD, 2026-12-21](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503)). Quantum's release notes list CatDV Server 10.8.1 as a "Mandatory critical security fix release" and tell all users to upgrade as soon as possible, without naming the flaws ([Square Box release notes, 2026-12-04](https://www.squarebox.com/download/ServerReleaseNotes.html)). Quantum's downloads page headlines 10.8.1 as zero-day vulnerability fixes, asks customers with public-facing CatDV Server instances to upgrade urgently and strongly recommends the update to the rest ([Quantum, 2026-12-21](https://www.quantum.com/en/service-support/downloads-and-firmware/catdv/)). The release notes for the earlier 10.8.0 also list three critical zero-day fixes, among them a factory-default empty administrator password ([Square Box release notes, 2026-12-04](https://www.squarebox.com/download/ServerReleaseNotes.html)).
  107  
  108  **Exposure:** CatDV Server builds before 10.8.1; Quantum lists all versions as affected ([Quantum, 2026-12-24](https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability)), and the CVE record states no lower bound ([ENISA EUVD, 2026-12-21](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503)); Quantum asks customers with public-facing instances to upgrade urgently ([Quantum, 2026-12-21](https://www.quantum.com/en/service-support/downloads-and-firmware/catdv/)). No source names a Swiss deployment or victim.
  109  
  110  **Detection:** application audit data and server and web access logs: administrator accounts nobody provisioned, account-creation requests from unfamiliar addresses followed by authenticated sessions of the new account (an inference from the mechanism Quantum describes, which publishes no indicators), and unexpected executable files on the server, which Quantum advises inspecting for along with the server logs ([Quantum, 2026-12-24](https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability)). Upgrading does not remove an account created before the update.
  111  
  112  **Defender takeaway:** if you run CatDV Server, upgrade to 10.8.1 outside the regular cycle, public-facing instances first, or take the server offline until you can, then check for administrator accounts and executable files you did not create ([Quantum, 2026-12-24](https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability)); no change for estates that do not run it.
  113  
  114  ## Update — 2026-12-24T04:46:04Z
  115  
  116  CISA added both CatDV flaws to its Known Exploited Vulnerabilities catalogue on 2026-12-23: CVE-2026-156441 and CVE-2026-156442, which it names an SQL command injection ([CISA, 2026-12-23](https://www.cisa.gov/news-events/alerts/2026/12/23/cisa-adds-four-known-exploited-vulnerabilities-catalog)). The record for CVE-2026-156442, scored CVSS 3.1 7.7 with high attack complexity and high privileges required, says authenticated users can degrade confidentiality and integrity on CatDV Server before 10.8.1, as exploited in the wild in December 2026 ([ENISA EUVD, 2026-12-21](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494)). The upgrade to 10.8.1 covers both. Quantum's CatDV bulletin also says that after authenticating, the attackers exploited CatDV's reporting functionality to write files to the server, that successful exploitation could allow unauthorized command execution and access to credentials, and advises reviewing server logs, inspecting for unexpected executable files and taking the server offline until 10.8.1 can be installed ([Quantum, 2026-12-24](https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: [-"CVE-2026-156441,-]{+"CVE-2026-156441 and CVE-2026-156442,+} Quantum CatDV Server: [-a remote attacker can create an-]{+rogue+} administrator [-account, exploited in the wild,-]{+accounts and SQL injection, both exploited,+} fixed in [-10.8.1 (CVSS 9.1)"-]{+10.8.1"+}
headline: "Quantum CatDV Server 10.8.1 fixes [-a zero-day that attackers used to create-]{+two exploited flaws: rogue+} administrator [-accounts"-]{+accounts and SQL injection"+}
@@ -7 +7 @@ summary: >
… in a confirmed incident at a customer running 10.8.0, where {+its investigation indicates+} attackers created unauthorized administrator [-accounts. The CVE record for-]{+accounts and then used CatDV's reporting function to write files to the server. CISA added two flaws to its Known Exploited Vulnerabilities catalogue on 2026-12-23:+} CVE-2026-156441 (CVSS 3.1 9.1, no authentication) [-covers-]{+and CVE-2026-156442 (7.7, authenticated SQL injection).+} CatDV Server[-before-] 10.8.1, which Quantum's release notes date 2026-12-04 and call a mandatory critical security [-fix.-]{+fix, fixes both.+} The bulletin names no CVE or victim.
@@ -9 +9 @@ discovered_at: "2026-12-21T04:16:43Z"
updated_at: [-null-]{+"2026-12-24T04:46:04Z"+}
@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, actively-exploited, zero-day, auth-bypass, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -27 +27 @@ cves:
    status: [exploited, {+cisa-kev,+} patch-available]
@@ -29,0 +30,9 @@ cves:
  {+- id: CVE-2026-156442+}
{+    cvss: "7.7"+}
{+    epss: null+}
{+    type: sqli+}
{+    vector: zero-click+}
{+    auth: admin-required+}
{+    status: [exploited, cisa-kev, patch-available]+}
{+    affected: "CatDV Server before 10.8.1"+}
{+    fixed: "CatDV Server 10.8.1"+}
@@ -31 +40 @@ sources:
  - url: [-"https://www.quantum.com/en/service-support/security-bulletins/"-]{+"https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability"+}
@@ -33 +42 @@ sources:
    date: [-"2026-12-21"-]{+"2026-12-24"+}
@@ -46,0 +56,8 @@ sources:
  {+- url: "https://www.cisa.gov/news-events/alerts/2026/12/23/cisa-adds-four-known-exploited-vulnerabilities-catalog"+}
{+    publisher: "CISA"+}
{+    date: "2026-12-23"+}
{+    role: corroborating+}
{+  - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494"+}
{+    publisher: "ENISA EUVD"+}
{+    date: "2026-12-21"+}
{+    role: corroborating+}
@@ -48,0 +66,6 @@ evidence:
  {+- quote: "based on evidence of active exploitation."+}
{+    publisher: "CISA"+}
{+    source_url: "https://www.cisa.gov/news-events/alerts/2026/12/23/cisa-adds-four-known-exploited-vulnerabilities-catalog"+}
{+  - quote: "Quantum CatDV Server before 10.8.1 allows authenticated users to degrade confidentiality and integrity via the network, as exploited in the wild in December 2026."+}
{+    publisher: "ENISA EUVD"+}
{+    source_url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494"+}
@@ -51 +74 @@ evidence:
    source_url: [-"https://www.quantum.com/en/service-support/security-bulletins/"-]{+"https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability"+}
@@ -55 +78 @@ evidence:
verification: [-single-source-]{+multi-source+}
@@ -57 +80 @@ sourcing_note: >
  Quantum speaks for its own [-product, and-]{+product;+} its {+CatDV+} bulletin and downloads page print no [-day, so they-]{+publication day and+} are cited as read on {+2026-12-24 and+} 2026-12-21. [-The-]{+Both+} CVE [-record-]{+records+} (MITRE as CNA, mirrored by ENISA's EUVD) [-repeats-]{+repeat+} the exploitation statement and [-carries-]{+carry+} the CVSS [-score;-]{+scores; CISA listed both flaws as exploited on 2026-12-23;+} no independent telemetry and no victim name is published.
@@ -68,2 +91,10 @@ actions:
… "Upgrade every CatDV Server instance to 10.8.1, internet-facing ones first, {+taking any that cannot be upgraded offline,+} then audit its user list for administrator accounts nobody on the team [-created:-]{+created and the server for unexpected executable files:+} the update closes the creation path but does not remove [-an account-]{+what+} an attacker already made."
updates:
  [-[]-]{+- at: "2026-12-24T04:46:04Z"+}
{+    run_id: 2026-12-24T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CISA listed both Quantum CatDV Server flaws as exploited on 2026-12-23: the account-creation flaw+}
{+      CVE-2026-156441 and the authenticated SQL injection CVE-2026-156442, both fixed in 10.8.1; Quantum's+}
{+      bulletin also describes files written to the server after sign-in.+}
{+    fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title, verification]+}
@@ -73 +104,5 @@ migrated_from: null
Quantum's {+CatDV+} security [-bulletin, headed December 2026,-]{+bulletin+} says it identified previously unknown vulnerabilities affecting CatDV Server that … security incident involving a customer running CatDV Server 10.8.0 ([Quantum, [-2026-12-21](https://www.quantum.com/en/service-support/security-bulletins/)).-]{+2026-12-24](https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability)).+} Its investigation indicates that attackers exploited a vulnerability to create unauthorized administrator user accounts,[-which they then-] used {+them+} to obtain authenticated access {+and then exploited the reporting functionality to write files+} to the [-application-]{+underlying server; Quantum says successful exploitation could allow unauthorized commands on the server and access to credentials available to it+} ([Quantum, [-2026-12-21](https://www.quantum.com/en/service-support/security-bulletins/)).-]{+2026-12-24](https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability)).+} The bulletin names no CVE, no victim and no indicators; [-the-]{+both+} CVE [-record lists it-]{+records list Quantum's bulletin index+} as a reference ([ENISA EUVD, {+2026-12-21](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503); [ENISA EUVD, 2026-12-21](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494)).+}

{+The record for CVE-2026-156441, published 2026-12-21 with MITRE as CNA, says CatDV … (67 words, whole in the current state above) … 3.1 9.1 with no privileges and no user interaction required ([ENISA EUVD,+} 2026-12-21](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503)). {+Quantum's release notes list CatDV Server 10.8.1 as a "Mandatory critical security … (87 words, whole in the current state above) … among them a factory-default empty administrator password ([Square Box release notes, 2026-12-04](https://www.squarebox.com/download/ServerReleaseNotes.html)).+}

{+**Exposure:** CatDV Server builds before 10.8.1; Quantum lists all versions as affected … (44 words, whole in the current state above) … upgrade urgently ([Quantum, 2026-12-21](https://www.quantum.com/en/service-support/downloads-and-firmware/catdv/)). No source names a Swiss deployment or victim.+}
@@ -75 +110 @@ Quantum's security bulletin, headed December 2026, says it identified previously
[-The CVE record, published 2026-12-21 with MITRE as CNA, says CatDV Server before 10.8.1 does not properly restrict creation of user accounts, so a remote attacker can create an account such as an administrator account-]{+**Detection:** application audit data+} and [-use it to obtain-]{+server and web access logs: administrator accounts nobody provisioned, account-creation requests from unfamiliar addresses followed by+} authenticated [-access, "as exploited in-]{+sessions of+} the [-wild in December 2026", and scores it CVSS 3.1 9.1 with no privileges and-]{+new account (an inference from the mechanism Quantum describes, which publishes+} no [-user interaction required ([ENISA EUVD, 2026-12-21](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503)). Quantum's release notes list CatDV Server 10.8.1 as a "Mandatory critical security fix release"-]{+indicators),+} and [-tell all users to upgrade as soon as possible, without naming-]{+unexpected executable files on+} the [-flaws ([Square Box release notes, 2026-12-04](https://www.squarebox.com/download/ServerReleaseNotes.html)). Quantum's downloads page headlines 10.8.1 as zero-day vulnerability fixes, asks customers-]{+server, which Quantum advises inspecting for along+} with[-public-facing CatDV Server instances to upgrade urgently and strongly recommends the update to-] the [-rest-]{+server logs+} ([Quantum, [-2026-12-21](https://www.quantum.com/en/service-support/downloads-and-firmware/catdv/)). The release notes for-]{+2026-12-24](https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability)). Upgrading does not remove an account created before+} the [-earlier 10.8.0 also list three critical zero-day fixes, among them a factory-default empty administrator password ([Square Box release notes, 2026-12-04](https://www.squarebox.com/download/ServerReleaseNotes.html)).-]{+update.+}
@@ -77 +112 @@ The CVE record, published 2026-12-21 with MITRE as CNA, says CatDV Server before
[-**Exposure:**-]{+**Defender takeaway:** if you run+} CatDV [-Server builds before 10.8.1, with no lower bound stated ([ENISA EUVD, 2026-12-21](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162503)); Quantum asks customers with-]{+Server, upgrade to 10.8.1 outside the regular cycle,+} public-facing instances [-to upgrade urgently ([Quantum, 2026-12-21](https://www.quantum.com/en/service-support/downloads-and-firmware/catdv/)). No source names a Swiss deployment-]{+first,+} or [-victim.-]{+take the server offline until you can, then check for administrator accounts and executable files you did not create ([Quantum, 2026-12-24](https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability)); no change for estates that do not run it.+}
@@ -79 +114 @@ The CVE record, published 2026-12-21 with MITRE as CNA, says CatDV Server before
[-**Detection:** application audit data and web access logs: administrator accounts nobody provisioned, and account-creation requests from unfamiliar addresses followed by authenticated sessions of the new account (an inference from the mechanism Quantum describes, which publishes no indicators). Upgrading does not remove an account created before the update.-]{+## Update — 2026-12-24T04:46:04Z+}
@@ -81 +116 @@ The CVE record, published 2026-12-21 with MITRE as CNA, says CatDV Server before
[-**Defender takeaway:** if you run-]{+CISA added both+} CatDV [-Server,-]{+flaws to its Known Exploited Vulnerabilities catalogue on 2026-12-23: CVE-2026-156441 and CVE-2026-156442, … (62 words, whole in the current state above) … as exploited in the wild in December 2026 ([ENISA EUVD, 2026-12-21](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-162494)). The+} upgrade to 10.8.1 [-outside-]{+covers both. Quantum's CatDV bulletin also says that after authenticating,+} the [-regular cycle, public-facing instances first, and audit-]{+attackers exploited CatDV's reporting functionality to write files to+} the [-administrator accounts for any you did not create; no change for estates-]{+server,+} that [-do not run it.-]{+successful exploitation could allow unauthorized command execution and access to credentials, and advises reviewing server logs, inspecting for unexpected executable files and taking the server offline until 10.8.1 can be installed ([Quantum, 2026-12-24](https://www.quantum.com/en/service-support/security-bulletins/december-2026-zero-day-catdv-vulnerability)).+}

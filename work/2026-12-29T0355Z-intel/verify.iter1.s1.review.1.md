# review entries/2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing.md against fb99efd39b7ee9df86dce8146a45b4ed06a10d97 for 2026-12-29T0355Z-intel: current state and every change whole; collapsed: sources 3/5, evidence 2/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "PaperCut NG and MF: chained vulnerabilities used in targeted attacks on internet-facing servers"
    5  headline: "PaperCut NG/MF: fixes 26.0.8 and 25.0.15 are out; upgrade and check every server for compromise"
    6  summary: >
    7    PaperCut released NG and MF 26.0.8 and 25.0.15 on 29 December 2026 against targeted attacks on internet-facing servers
    8    that chained up to four flaws. Versions 24 and earlier get no fix, and upgrading does not remove an attacker.
    9  discovered_at: "2026-12-25T04:22:00Z"
   10  updated_at: "2026-12-29T04:43:10Z"
   11  event_date: "2026-12-24"
   12  run_id: 2026-12-25T0355Z-intel
   13  priority: critical
   14  immediate_action:
   15    title: "Upgrade PaperCut NG and MF to 26.0.8 or 25.0.15 and check for compromise"
   16    action: >
   17      PaperCut reports targeted attacks on internet-facing NG and MF servers. Install 26.0.8 or 25.0.15 now, keeping inbound
   18      internet access blocked until then, and check every server for compromise even if already upgraded.
   19  tags: [vulnerabilities, zero-day, actively-exploited, patch-available, ai-abuse]
   20  regions: [global]
   21  sectors: [public-sector, education]
   22  entities: ["product:papercut-ng", "product:papercut-mf"]
   23  techniques: [T1190, T1136.001]
   24  affected_products: ["PaperCut NG", "PaperCut MF"]
   25  cves:
   26    - id: CVE-2026-160619
   27      cvss: "9.2"
   28      cvss_version: "4.0"
   29      type: deserialization
   30      vector: zero-click
   31      auth: pre-auth
   32      status: [patch-available]
   33      affected: "PaperCut MF 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier; needs the ability to write a crafted file to a sensitive location"
   34      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   35    - id: CVE-2026-160620
   36      cvss: "9.2"
   37      cvss_version: "4.0"
   38      type: priv-esc
   39      vector: zero-click
   40      auth: pre-auth
   41      status: [patch-available]
   42      affected: "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
   43      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   44    - id: CVE-2026-160621
   45      cvss: "7.5"
   46      cvss_version: "4.0"
   47      type: rce
   48      vector: zero-click
   49      auth: admin-required
   50      status: [patch-available]
   51      affected: "PaperCut MF installations upgraded from before 22.1.1 that kept the legacy setting"
   52      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   53    - id: CVE-2026-160616
   54      cvss: "7.1"
   55      cvss_version: "4.0"
   56      type: auth-bypass
   57      vector: zero-click
   58      auth: post-auth
   59      status: [patch-available]
   60      affected: "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
   61      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   62    - id: CVE-2026-160617
   63      cvss: "7.1"
   64      cvss_version: "4.0"
   65      type: info-disclosure
   66      vector: zero-click
   67      auth: post-auth
   68      status: [patch-available]
   69      affected: "PaperCut MF 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
   70      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   71    - id: CVE-2026-150054
   72      cvss: "6.3"
   73      cvss_version: "4.0"
   74      type: auth-bypass
   75      vector: zero-click
   76      auth: pre-auth
   77      status: [patch-available]
   78      affected: "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
   79      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   80    - id: CVE-2026-160618
   81      cvss: "5.9"
   82      cvss_version: "4.0"
   83      type: path-traversal
   84      vector: zero-click
   85      auth: admin-required
   86      status: [patch-available]
   87      affected: "PaperCut MF 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier, with a scan-to-folder action configured"
   88      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   89  sources:
        … 3 sources record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 90-101
  102    - url: "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"
  103      publisher: "PaperCut"
  104      date: "2026-12-29"
  105      role: primary
  106    - url: "https://security-hub.ncsc.admin.ch/#/posts/13424"
  107      publisher: "NCSC-CH (Cyber Security Hub)"
  108      date: "2026-12-28"
  109      role: corroborating
  110  closed_sources: []
  111  evidence:
        … 2 evidence record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 112-115
  116    - quote: "We’ve confirmed that combining several vulnerabilities can let an attacker run code remotely on the Application Server."
  117      publisher: "PaperCut"
  118      source_url: "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"
  119  verification: single-source
  120  sourcing_note: "PaperCut's bulletin and notice are the first-hand account; NCSC-CH, CERT-FR and eSentire report from them."
  121  confidence: high
  122  references: ["2026-08-29/papercut-ng-mf-tapestry-request-confusion-preauth-rce"]
  123  deep_dive: false
  124  deep_dive_category: null
  125  org_triage: null
  126  classification:
  127    reliability: A
  128    credibility: 2
  129  watchlist_hit: false
  130  actions:
  131    - "Upgrade every PaperCut NG and MF Application Server, Site Server and secondary print server to 26.0.8 or 25.0.15 (24.x and earlier move to 26.0.8), keeping inbound internet access, reverse proxies included, blocked until upgraded."
  132    - "Where Release Stations run on separate computers, complete the 10 December hardening before upgrading, or they stop connecting."
  133    - "Check every NG or MF installation, upgraded or not, for compromise; if suspected, secure current backups, wipe and rebuild the Application Server, restore a clean earlier backup and rotate associated credentials."
  134  updates:
  135    - at: "2026-12-29T04:43:10Z"
  136      run_id: 2026-12-29T0355Z-intel
  137      type: update
  138      change:
  139        kind: fix
  140        line: "PaperCut released 26.0.8 and 25.0.15. Upgrade every NG and MF server, then check each for compromise, upgraded or not."
  141      summary: >
  142        PaperCut released NG and MF 26.0.8 and 25.0.15 and published seven CVEs, two rated 9.2, confirming
  143        that attacks on internet-facing servers chained up to four flaws.
  144      fields: [actions, body, cves, evidence, headline, immediate_action, sources, sourcing_note, summary, tags, techniques, title]
  145  migrated_from: null
  146  ---
  147  
  148  PaperCut released NG and MF 26.0.8 and 25.0.15 and confirms that combining several vulnerabilities can let an attacker run code on the Application Server. Attacks on internet-facing servers chained up to four of them, and PaperCut has not established that every listed flaw was used ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).
  149  
  150  The seven CVEs include CVE-2026-160619 (9.2), an unauthenticated deserialisation in an MF device integration that needs a crafted file written to a sensitive location, and CVE-2026-160620 (9.2), where a registered look-alike username gains an administrator's rights ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)). NCSC-CH marks the chain actively exploited ([NCSC-CH, 2026-12-28](https://security-hub.ncsc.admin.ch/#/posts/13424)). CERT-FR issued an alert on the attacks on 24 December ([CERT-FR, 2026-12-24](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/)). PaperCut called it on 24 December the second significant AI-assisted attack on its products in a few months and does not know who the attackers are ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).
  151  
  152  **Exposure:** all NG and MF versions on Windows, Linux and macOS; 24.x and earlier get no fix. Some flaws can be used from inside the network. Hive, Pocket, Mobility Print and Print Deploy are not affected, and 25.0.15 lacks the 10 December Linux and macOS Print Provider fixes ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).
  153  
  154  **Detection:**
  155  
  156  - In the product: unfamiliar or administrator-mimicking accounts, accounts created and quickly deleted, unexpected administrator-rights changes, and scan actions, Site Servers or settings your team did not add.
  157  - On the server: plugin files under `[install dir]/server/lib-ext/`, a missing, shortened or altered `server.log`, unexplained service restarts.
  158  - Network: outbound connections from the Application Server to unfamiliar addresses, and security alerts involving it.
  159  - Application logs: an internal account created through card self-registration, among other strings the bulletin lists ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).
  160  
  161  **Triage:** where card self-registration is enabled, new internal accounts are normal; weigh those that mimic an administrator's name or are deleted soon after creation.
  162  
  163  **Defender takeaway:** upgrading does not remove an attacker: keep a server off the internet until its version is confirmed and the checks are done ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)), and treat associated credentials as exposed ([eSentire, 2026-12-24](https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks)).
  164  
  165  ## Update — 2026-12-29T04:43:10Z
  166  
  167  PaperCut released NG and MF 26.0.8 and 25.0.15 and published seven CVEs, two rated 9.2, confirming that attacks on internet-facing servers chained up to four flaws. Installing the update does not remediate an existing compromise, and 24.x and earlier get no fix ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain fb99efd39b7ee9df86dce8146a45b4ed06a10d97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "PaperCut NG and MF: {+chained vulnerabilities used in+} targeted [-zero-day exploitation of-]{+attacks on+} internet-facing [-servers, fixes due 29 December"-]{+servers"+}
headline: "PaperCut [-NG/MF under targeted zero-day attack: block internet access until the 29 December fixes"-]{+NG/MF: fixes 26.0.8 and 25.0.15 are out; upgrade and check every server for compromise"+}
@@ -7,4 +7,2 @@ summary: >
  PaperCut [-reports targeted exploitation of internet-reachable PaperCut-]{+released+} NG and MF[-servers through-]
[-  chains of multiple vulnerabilities whose CVE ids are not yet published. Fixes in-] 26.0.8 and 25.0.15 [-are due-]{+on+} 29 December 2026 [-at 10:00 AEDT; the 10 December releases do not include them all, and-]
[-  version-]{+against targeted attacks on internet-facing servers+}
{+  that chained up to four flaws. Versions+} 24 and earlier get no [-backport. Block internet access now-]{+fix,+} and [-check servers for compromise.-]{+upgrading does not remove an attacker.+}
@@ -12 +10 @@ discovered_at: "2026-12-25T04:22:00Z"
updated_at: [-null-]{+"2026-12-29T04:43:10Z"+}
@@ -17 +15 @@ immediate_action:
  title: [-"Take internet-facing-]{+"Upgrade+} PaperCut NG and MF [-off the internet now"-]{+to 26.0.8 or 25.0.15 and check for compromise"+}
@@ -19,5 +17,3 @@ immediate_action:
    PaperCut reports targeted [-exploitation of internet-reachable-]{+attacks on internet-facing+} NG and MF [-servers through-]
[-    multi-step chains whose details it has not published, and the fixes are due only on 29 December.-]
[-    Block all-]{+servers. Install 26.0.8 or 25.0.15 now, keeping+} inbound
    internet [-access, including through reverse proxies,-]{+access blocked until then,+} and [-run PaperCut's-]
[-    compromise checks on-]{+check+} every server [-that was reachable.-]{+for compromise even if already upgraded.+}
tags: [vulnerabilities, zero-day, actively-exploited, [-no-patch,-]{+patch-available,+} ai-abuse]
@@ -27 +23 @@ entities: ["product:papercut-ng", "product:papercut-mf"]
techniques: [-[T1190]-]{+[T1190, T1136.001]+}
@@ -29 +25,64 @@ affected_products: ["PaperCut NG", "PaperCut MF"]
cves:
  [-[]-]{+- id: CVE-2026-160619+}
{+    cvss: "9.2"+}
{+    cvss_version: "4.0"+}
{+    type: deserialization+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "PaperCut MF 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier; needs the ability to write a crafted file to a sensitive location"+}
{+    fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"+}
{+  - id: CVE-2026-160620+}
{+    cvss: "9.2"+}
{+    cvss_version: "4.0"+}
{+    type: priv-esc+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"+}
{+    fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"+}
{+  - id: CVE-2026-160621+}
{+    cvss: "7.5"+}
{+    cvss_version: "4.0"+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: admin-required+}
{+    status: [patch-available]+}
{+    affected: "PaperCut MF installations upgraded from before 22.1.1 that kept the legacy setting"+}
{+    fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"+}
{+  - id: CVE-2026-160616+}
{+    cvss: "7.1"+}
{+    cvss_version: "4.0"+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status: [patch-available]+}
{+    affected: "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"+}
{+    fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"+}
{+  - id: CVE-2026-160617+}
{+    cvss: "7.1"+}
{+    cvss_version: "4.0"+}
{+    type: info-disclosure+}
{+    vector: zero-click+}
{+    auth: post-auth+}
{+    status: [patch-available]+}
{+    affected: "PaperCut MF 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"+}
{+    fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"+}
{+  - id: CVE-2026-150054+}
{+    cvss: "6.3"+}
{+    cvss_version: "4.0"+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [patch-available]+}
{+    affected: "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"+}
{+    fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"+}
{+  - id: CVE-2026-160618+}
{+    cvss: "5.9"+}
{+    cvss_version: "4.0"+}
{+    type: path-traversal+}
{+    vector: zero-click+}
{+    auth: admin-required+}
{+    status: [patch-available]+}
{+    affected: "PaperCut MF 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier, with a scan-to-folder action configured"+}
{+    fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"+}
@@ -42,0 +102,8 @@ sources:
  {+- url: "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"+}
{+    publisher: "PaperCut"+}
{+    date: "2026-12-29"+}
{+    role: primary+}
{+  - url: "https://security-hub.ncsc.admin.ch/#/posts/13424"+}
{+    publisher: "NCSC-CH (Cyber Security Hub)"+}
{+    date: "2026-12-28"+}
{+    role: corroborating+}
@@ -48,0 +116,3 @@ evidence:
  {+- quote: "We’ve confirmed that combining several vulnerabilities can let an attacker run code remotely on the Application Server."+}
{+    publisher: "PaperCut"+}
{+    source_url: "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"+}
@@ -50 +120 @@ verification: single-source
sourcing_note: "PaperCut's {+bulletin and+} notice [-is-]{+are+} the[-only-] first-hand account; {+NCSC-CH,+} CERT-FR and eSentire report from [-it. No CVE identifiers or technical details are published as of 2026-12-25."-]{+them."+}
@@ -61,3 +131,14 @@ actions:
  - [-"Block all inbound internet access to-]{+"Upgrade every+} PaperCut NG and MF [-servers at the firewall, including through reverse proxies-]{+Application Server, Site Server+} and [-published services, until-]{+secondary print server to+} 26.0.8 or 25.0.15 [-is installed (version 24-]{+(24.x+} and earlier[-gets no fix and should-] move to [-26 first); give administrators a VPN for remote management."-]{+26.0.8), keeping inbound internet access, reverse proxies included, blocked until upgraded."+}
  - [-"Run PaperCut's compromise checks-]{+"Where Release Stations run+} on {+separate computers, complete the 10 December hardening before upgrading, or they stop connecting."+}
{+  - "Check+} every NG or MF [-server that was internet-reachable;-]{+installation, upgraded or not, for compromise;+} if[-compromise is-] suspected,[-start incident response,-] secure current backups, wipe and rebuild the Application Server, restore a clean {+earlier+} backup[-from before the suspicious behaviour-] and rotate associated credentials."
updates:
  [-[]-]{+- at: "2026-12-29T04:43:10Z"+}
{+    run_id: 2026-12-29T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: fix+}
{+      line: "PaperCut released 26.0.8 and 25.0.15. Upgrade every NG and MF server, then check each for compromise, upgraded or not."+}
{+    summary: >+}
{+      PaperCut released NG and MF 26.0.8 and 25.0.15 and published seven CVEs, two rated 9.2, confirming+}
{+      that attacks on internet-facing servers chained up to four flaws.+}
{+    fields: [actions, body, cves, evidence, headline, immediate_action, sources, sourcing_note, summary, tags, techniques, title]+}
@@ -67 +148,14 @@ migrated_from: null
PaperCut [-says it has been briefed in confidence by security intelligence groups and Anthropic's security research lab that complex AI-generated multi-step attacks are being developed and used against PaperCut-]{+released+} NG and [-MF,-]{+MF 26.0.8 and 25.0.15+} and {+confirms+} that [-it is aware of targeted exploitation of servers reachable from-]{+combining several vulnerabilities can let an attacker run code on+} the [-internet-]{+Application Server. Attacks on internet-facing servers chained up to four of them, and PaperCut has not established that every listed flaw was used+} ([PaperCut, [-2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).-]{+2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).+}

The [-attack chain combines multiple vulnerabilities; their CVE ids-]{+seven CVEs include CVE-2026-160619 (9.2), an unauthenticated deserialisation in an MF device integration that needs a crafted file written to a sensitive location,+} and [-details are due with-]{+CVE-2026-160620 (9.2), where a registered look-alike username gains an administrator's rights ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)). NCSC-CH marks+} the [-fixed releases 26.0.8 and 25.0.15, scheduled for 29 December at 10:00 AEDT (23:00 UTC-]{+chain actively exploited ([NCSC-CH, 2026-12-28](https://security-hub.ncsc.admin.ch/#/posts/13424)). CERT-FR issued an alert+} on [-28 December) ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).-]{+the attacks on 24 December ([CERT-FR, 2026-12-24](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/)).+} PaperCut [-calls-]{+called+} it {+on 24 December+} the second significant AI-assisted attack [-targeting-]{+on+} its products in a few months and [-says it has no knowledge of-]{+does not know+} who the attackers are ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).

[-CERT-FR issued-]{+**Exposure:** all NG and MF versions on Windows, Linux and macOS; 24.x … (50 words, whole in the current state above) … lacks the 10 December Linux and macOS Print Provider fixes ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).+}

{+**Detection:**+}

{+- In the product: unfamiliar or administrator-mimicking accounts, accounts created and quickly deleted, unexpected administrator-rights changes, and scan actions, Site Servers or settings your team did not add.+}
{+- On the server: plugin files under `[install dir]/server/lib-ext/`, a missing, shortened or altered `server.log`, unexplained service restarts.+}
{+- Network: outbound connections from the Application Server to unfamiliar addresses, and security alerts involving it.+}
{+- Application logs:+} an [-alert-]{+internal account created through card self-registration, among other strings+} the [-same day ([CERT-FR, 2026-12-24](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/)).-]{+bulletin lists ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).+}

{+**Triage:** where card self-registration is enabled, new internal accounts are normal; weigh those that mimic an administrator's name or are deleted soon after creation.+}
@@ -69 +163 @@ PaperCut says it has been briefed in confidence by security intelligence groups
[-**Exposure:** NG and MF servers reachable from the internet, including through a reverse proxy, are the ones under targeted exploitation; servers that are not carry a lower but not zero risk from someone inside the network, which PaperCut says to treat as a priority where students, guests or unmanaged devices share it. Not using a feature-]{+**Defender takeaway:** upgrading+} does not [-protect-]{+remove an attacker: keep+} a [-server, 26.0.7 and 25.0.14 do not include all-]{+server off+} the [-fixes, and PaperCut Hive, PaperCut Pocket, Mobility Print-]{+internet until its version is confirmed+} and [-Print Deploy-]{+the checks+} are [-not affected-]{+done+} ([PaperCut, [-2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)). CERT-FR lists versions 24 and earlier, 25.0.x before 25.0.15-]{+2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)),+} and [-26.0.x before 26.0.8 of NG and MF-]{+treat associated credentials+} as [-affected ([CERT-FR, 2026-12-24](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/)).-]{+exposed ([eSentire, 2026-12-24](https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks)).+}
@@ -71 +165 @@ PaperCut says it has been briefed in confidence by security intelligence groups
[-**Detection:** PaperCut's checks span several sources: in the product, administrator or user accounts you do not recognise and scan actions, Site Servers or configuration changes your team did not make; in app logs, accounts created and later deleted or unexpected changes to administrator rights; on the server's disk, plugin files you did not install under `[install dir]/server/lib-ext/` and a `server.log` that is missing, cut short or edited; unexplained service restarts; in network logs, outbound connections from the Application Server to unfamiliar addresses; and endpoint, WAF, SIEM or IDS/IPS alerts involving it ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).-]{+## Update — 2026-12-29T04:43:10Z+}
@@ -73 +167 @@ PaperCut says it has been briefed in confidence by security intelligence groups
[-**Defender takeaway:** Block internet access to every-]{+PaperCut released+} NG and MF [-server now and keep it blocked until the fixed release is installed, since hiding the address or changing-]{+26.0.8 and 25.0.15 and published seven CVEs, two rated 9.2, confirming that attacks on internet-facing servers chained up to four flaws. Installing+} the [-port-]{+update+} does not [-protect it; if compromise is suspected, secure current backups, wipe and rebuild the Application Server-]{+remediate an existing compromise,+} and [-restore a clean backup taken before the suspicious behaviour ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)), and treat associated credentials as exposed and rotate them ([eSentire, 2026-12-24](https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks)). Version 24-]{+24.x+} and earlier [-gets-]{+get+} no [-backport, so upgrade to 26 now and apply the fixed release when it is out-]{+fix+} ([PaperCut, [-2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).-]{+2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).+}

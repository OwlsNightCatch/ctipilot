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
   17      PaperCut reports targeted attacks on internet-facing NG and MF servers: keep internet access blocked until upgraded and
   18      checked. Send a suspected server to incident response before changing it; otherwise install 26.0.8 or 25.0.15 (26.0.8
   19      on macOS and Linux) and check every server.
   20  tags: [vulnerabilities, zero-day, actively-exploited, patch-available, ai-abuse]
   21  regions: [global]
   22  sectors: [public-sector, education]
   23  entities: ["product:papercut-ng", "product:papercut-mf"]
   24  techniques: [T1190, T1136.001]
   25  affected_products: ["PaperCut NG", "PaperCut MF"]
   26  cves:
   27    - id: CVE-2026-160619
   28      cvss: "9.2"
   29      cvss_version: "4.0"
   30      type: deserialization
   31      vector: zero-click
   32      auth: pre-auth
   33      status: [patch-available]
   34      affected: "PaperCut MF 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier; needs the ability to write a crafted file to a sensitive location"
   35      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   36    - id: CVE-2026-160620
   37      cvss: "9.2"
   38      cvss_version: "4.0"
   39      type: priv-esc
   40      vector: zero-click
   41      auth: pre-auth
   42      status: [patch-available]
   43      affected: "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
   44      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   45    - id: CVE-2026-160621
   46      cvss: "7.5"
   47      cvss_version: "4.0"
   48      type: rce
   49      vector: zero-click
   50      auth: admin-required
   51      status: [patch-available]
   52      affected: "PaperCut MF installations upgraded from before 22.1.1 that kept the legacy setting"
   53      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   54    - id: CVE-2026-160616
   55      cvss: "7.1"
   56      cvss_version: "4.0"
   57      type: auth-bypass
   58      vector: zero-click
   59      auth: post-auth
   60      status: [patch-available]
   61      affected: "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
   62      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   63    - id: CVE-2026-160617
   64      cvss: "7.1"
   65      cvss_version: "4.0"
   66      type: info-disclosure
   67      vector: zero-click
   68      auth: post-auth
   69      status: [patch-available]
   70      affected: "PaperCut MF 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
   71      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   72    - id: CVE-2026-150054
   73      cvss: "6.3"
   74      cvss_version: "4.0"
   75      type: auth-bypass
   76      vector: zero-click
   77      auth: pre-auth
   78      status: [patch-available]
   79      affected: "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
   80      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   81    - id: CVE-2026-160618
   82      cvss: "5.9"
   83      cvss_version: "4.0"
   84      type: path-traversal
   85      vector: zero-click
   86      auth: admin-required
   87      status: [patch-available]
   88      affected: "PaperCut MF 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier, with a scan-to-folder action configured"
   89      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   90  sources:
        … 3 sources record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 91-102
  103    - url: "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"
  104      publisher: "PaperCut"
  105      date: "2026-12-29"
  106      role: primary
  107    - url: "https://security-hub.ncsc.admin.ch/#/posts/13424"
  108      publisher: "NCSC-CH (Cyber Security Hub)"
  109      date: "2026-12-28"
  110      role: corroborating
  111  closed_sources: []
  112  evidence:
        … 2 evidence record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 113-116
  117    - quote: "We’ve confirmed that combining several vulnerabilities can let an attacker run code remotely on the Application Server."
  118      publisher: "PaperCut"
  119      source_url: "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"
  120  verification: single-source
  121  sourcing_note: "PaperCut's bulletin and notice are the first-hand account; NCSC-CH, CERT-FR and eSentire report from them."
  122  confidence: high
  123  references: ["2026-08-29/papercut-ng-mf-tapestry-request-confusion-preauth-rce"]
  124  deep_dive: false
  125  deep_dive_category: null
  126  org_triage: null
  127  classification:
  128    reliability: A
  129    credibility: 2
  130  watchlist_hit: false
  131  actions:
  132    - "Upgrade every PaperCut NG and MF Application Server, Site Server and secondary print server to 26.0.8 or 25.0.15 (26.0.8 on macOS and Linux, and from 24.x or earlier), Application Server and Site Servers together on one release branch, a suspected server going to incident response first; keep inbound internet access, reverse proxies included, blocked until upgraded, version-confirmed and checked for compromise."
  133    - "Where Release Stations run on separate computers, complete the 10 December hardening before upgrading, or they stop connecting."
  134    - "Check every NG or MF installation, upgraded or not, for the 29 December bulletin's signs (new or look-alike accounts, changed administrator rights, unknown or changed scan actions, Site Servers or settings, .jar files in server/lib-ext/, a missing or edited server.log); if compromise is suspected, secure current backups, wipe and rebuild the Application Server, restore a clean earlier backup and rotate associated credentials."
  135  updates:
  136    - at: "2026-12-29T04:43:10Z"
  137      run_id: 2026-12-29T0355Z-intel
  138      type: update
  139      change:
  140        kind: fix
  141        line: "PaperCut released 26.0.8 and 25.0.15. Suspect servers go to incident response first; upgrade the rest, reconnecting only once checked."
  142      summary: >
  143        PaperCut released NG and MF 26.0.8 and 25.0.15 and published seven CVEs, two rated 9.2, confirming
  144        that attacks on internet-facing servers chained up to four flaws.
  145      fields: [actions, body, cves, evidence, headline, immediate_action, sources, sourcing_note, summary, tags, techniques, title]
  146  migrated_from: null
  147  ---
  148  
  149  PaperCut released NG and MF 26.0.8 and 25.0.15 and confirms that combining several vulnerabilities can let an attacker run code on the Application Server. Attacks on internet-facing servers chained up to four of them, and PaperCut has not established that every listed flaw was used ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).
  150  
  151  The seven CVEs include CVE-2026-160619 (9.2), an unauthenticated deserialisation in an MF device integration that needs a crafted file written to a sensitive location, and CVE-2026-160620 (9.2), where a registered look-alike username gains an administrator's rights ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)). NCSC-CH marks the chain actively exploited ([NCSC-CH, 2026-12-28](https://security-hub.ncsc.admin.ch/#/posts/13424)). CERT-FR issued an alert on the attacks on 24 December ([CERT-FR, 2026-12-24](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/)). PaperCut called it on 24 December the second significant AI-assisted attack on its products in a few months and does not know who the attackers are ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).
  152  
  153  **Exposure:** all NG and MF versions on Windows, Linux and macOS; 24.x and earlier get no fix. Some flaws can be used from inside the network ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)), and PaperCut says to treat it as a priority where students, guests or unmanaged devices share it; not using a feature, hiding the address or changing the port does not protect a server ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)). Hive, Pocket, Mobility Print and Print Deploy are not affected, and 25.0.15 lacks the 10 December Linux and macOS Print Provider fixes ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).
  154  
  155  **Detection:**
  156  
  157  - In the product: unfamiliar or administrator-mimicking accounts, accounts created and quickly deleted, unexpected administrator-rights changes, and scan actions, Site Servers or settings your team did not add or change.
  158  - On the server: unexpected plug-ins under `[install dir]/server/lib-ext/`, which usually holds no `.jar` files, a missing, shortened or altered `server.log`, unexplained service restarts.
  159  - Network: outbound connections from the Application Server to unfamiliar addresses, and security alerts involving it.
  160  - Application logs: an internal account created through card self-registration, among other strings the bulletin lists ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).
  161  
  162  **Triage:** where card self-registration is enabled, new internal accounts are normal; weigh those that mimic an administrator's name or are deleted soon after creation.
  163  
  164  **Defender takeaway:** upgrading does not remove an attacker: keep a server off the internet until its version is confirmed and the checks are done ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)), and if compromise is suspected treat associated credentials as exposed ([eSentire, 2026-12-24](https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks)).
  165  
  166  ## Update — 2026-12-29T04:43:10Z
  167  
  168  PaperCut released NG and MF 26.0.8 and 25.0.15 and published seven CVEs, two rated 9.2, confirming that attacks on internet-facing servers chained up to four flaws. Installing the update does not remediate an existing compromise, and 24.x and earlier get no fix. A server suspected of compromise goes to incident response before it is changed, and no server goes back on the internet until it is upgraded, its version confirmed and checked for compromise ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).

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
@@ -19,5 +17,4 @@ immediate_action:
    PaperCut reports targeted [-exploitation of internet-reachable-]{+attacks on internet-facing+} NG and MF [-servers through-]
[-    multi-step chains whose details it has not published, and the fixes are due only on 29 December.-]
[-    Block all inbound-]{+servers: keep+} internet [-access, including through reverse proxies,-]{+access blocked until upgraded+} and
    [-run PaperCut's-]
[-    compromise checks-]{+checked. Send a suspected server to incident response before changing it; otherwise install 26.0.8 or 25.0.15 (26.0.8+}
    on {+macOS and Linux) and check+} every [-server that was reachable.-]{+server.+}
tags: [vulnerabilities, zero-day, actively-exploited, [-no-patch,-]{+patch-available,+} ai-abuse]
@@ -27 +24 @@ entities: ["product:papercut-ng", "product:papercut-mf"]
techniques: [-[T1190]-]{+[T1190, T1136.001]+}
@@ -29 +26,64 @@ affected_products: ["PaperCut NG", "PaperCut MF"]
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
@@ -42,0 +103,8 @@ sources:
  {+- url: "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"+}
{+    publisher: "PaperCut"+}
{+    date: "2026-12-29"+}
{+    role: primary+}
{+  - url: "https://security-hub.ncsc.admin.ch/#/posts/13424"+}
{+    publisher: "NCSC-CH (Cyber Security Hub)"+}
{+    date: "2026-12-28"+}
{+    role: corroborating+}
@@ -48,0 +117,3 @@ evidence:
  {+- quote: "We’ve confirmed that combining several vulnerabilities can let an attacker run code remotely on the Application Server."+}
{+    publisher: "PaperCut"+}
{+    source_url: "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"+}
@@ -50 +121 @@ verification: single-source
sourcing_note: "PaperCut's {+bulletin and+} notice [-is-]{+are+} the[-only-] first-hand account; {+NCSC-CH,+} CERT-FR and eSentire report from [-it. No CVE identifiers or technical details are published as of 2026-12-25."-]{+them."+}
@@ -61,3 +132,14 @@ actions:
  - [-"Block all inbound internet access to-]{+"Upgrade every+} PaperCut NG and MF [-servers at the firewall, including through reverse proxies-]{+Application Server, Site Server+} and [-published services, until-]{+secondary print server to+} 26.0.8 or 25.0.15 [-is installed (version 24-]{+(26.0.8 on macOS+} and [-earlier gets no fix-]{+Linux,+} and [-should move to 26 first); give administrators-]{+from 24.x or earlier), Application Server and Site Servers together on one release branch,+} a [-VPN-]{+suspected server going to incident response first; keep inbound internet access, reverse proxies included, blocked until upgraded, version-confirmed and checked+} for [-remote management."-]{+compromise."+}
  - [-"Run PaperCut's compromise checks-]{+"Where Release Stations run+} on {+separate computers, complete the 10 December hardening before upgrading, or they stop connecting."+}
{+  - "Check+} every NG or MF [-server that was internet-reachable;-]{+installation, upgraded or not, for the 29 December bulletin's signs (new or look-alike accounts, changed administrator rights, unknown or changed scan actions, Site Servers or settings, .jar files in server/lib-ext/, a missing or edited server.log);+} if compromise is suspected,[-start incident response,-] secure current backups, wipe and rebuild the Application Server, restore a clean {+earlier+} backup[-from before the suspicious behaviour-] and rotate associated credentials."
updates:
  [-[]-]{+- at: "2026-12-29T04:43:10Z"+}
{+    run_id: 2026-12-29T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: fix+}
{+      line: "PaperCut released 26.0.8 and 25.0.15. Suspect servers go to incident response first; upgrade the rest, reconnecting only once checked."+}
{+    summary: >+}
{+      PaperCut released NG and MF 26.0.8 and 25.0.15 and published seven CVEs, two rated 9.2, confirming+}
{+      that attacks on internet-facing servers chained up to four flaws.+}
{+    fields: [actions, body, cves, evidence, headline, immediate_action, sources, sourcing_note, summary, tags, techniques, title]+}
@@ -67 +149,14 @@ migrated_from: null
PaperCut [-says it has been briefed in confidence by security intelligence groups and Anthropic's security research lab that complex AI-generated multi-step attacks are being developed and used against PaperCut-]{+released+} NG and [-MF,-]{+MF 26.0.8 and 25.0.15+} and {+confirms+} that [-it is aware of targeted exploitation of servers reachable from-]{+combining several vulnerabilities can let an attacker run code on+} the [-internet-]{+Application Server. Attacks on internet-facing servers chained up to four of them, and PaperCut has not established that every listed flaw was used+} ([PaperCut, [-2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).-]{+2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).+}

The [-attack-]{+seven CVEs include CVE-2026-160619 (9.2), an unauthenticated deserialisation in an MF device integration that needs a crafted file written to a sensitive location, and CVE-2026-160620 (9.2), where a registered look-alike username gains an administrator's rights ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)). NCSC-CH marks the+} chain [-combines multiple vulnerabilities; their CVE ids and details are due with-]{+actively exploited ([NCSC-CH, 2026-12-28](https://security-hub.ncsc.admin.ch/#/posts/13424)). CERT-FR issued an alert on+} the [-fixed releases 26.0.8 and 25.0.15, scheduled for 29 December at 10:00 AEDT (23:00 UTC-]{+attacks+} on [-28 December) ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).-]{+24 December ([CERT-FR, 2026-12-24](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/)).+} PaperCut [-calls-]{+called+} it {+on 24 December+} the second significant AI-assisted attack [-targeting-]{+on+} its products in a few months and [-says it has no knowledge of-]{+does not know+} who the attackers are ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).

[-CERT-FR issued-]{+**Exposure:** all NG and MF versions on Windows, Linux and macOS; 24.x … (87 words, whole in the current state above) … lacks the 10 December Linux and macOS Print Provider fixes ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).+}

{+**Detection:**+}

{+- In the product: unfamiliar or administrator-mimicking accounts, accounts created and quickly deleted, unexpected administrator-rights changes, and scan actions, Site Servers or settings your team did not add or change.+}
{+- On the server: unexpected plug-ins under `[install dir]/server/lib-ext/`, which usually holds no `.jar` files, a missing, shortened or altered `server.log`, unexplained service restarts.+}
{+- Network: outbound connections from the Application Server to unfamiliar addresses, and security alerts involving it.+}
{+- Application logs:+} an [-alert-]{+internal account created through card self-registration, among other strings+} the [-same day ([CERT-FR, 2026-12-24](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/)).-]{+bulletin lists ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).+}

{+**Triage:** where card self-registration is enabled, new internal accounts are normal; weigh those that mimic an administrator's name or are deleted soon after creation.+}
@@ -69 +164 @@ PaperCut says it has been briefed in confidence by security intelligence groups
[-**Exposure:** NG and MF servers reachable from the internet, including through a reverse proxy, are the ones under targeted exploitation; servers that are not carry a lower but not zero risk from someone inside the network, which PaperCut says to treat as a priority where students, guests or unmanaged devices share it. Not using a feature-]{+**Defender takeaway:** upgrading+} does not [-protect-]{+remove an attacker: keep+} a [-server, 26.0.7 and 25.0.14 do not include all-]{+server off+} the [-fixes, and PaperCut Hive, PaperCut Pocket, Mobility Print-]{+internet until its version is confirmed+} and [-Print Deploy-]{+the checks+} are [-not affected-]{+done+} ([PaperCut, [-2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)). CERT-FR lists versions 24 and earlier, 25.0.x before 25.0.15-]{+2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)),+} and [-26.0.x before 26.0.8 of NG and MF-]{+if compromise is suspected treat associated credentials+} as [-affected ([CERT-FR, 2026-12-24](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/)).-]{+exposed ([eSentire, 2026-12-24](https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks)).+}
@@ -71 +166 @@ PaperCut says it has been briefed in confidence by security intelligence groups
[-**Detection:** PaperCut's checks span several sources: in the product, administrator or user accounts you do not recognise and scan actions, Site Servers or configuration changes your team did not make; in app logs, accounts created and later deleted or unexpected changes to administrator rights; on the server's disk, plugin files you did not install under `[install dir]/server/lib-ext/` and a `server.log` that is missing, cut short or edited; unexplained service restarts; in network logs, outbound connections from the Application Server to unfamiliar addresses; and endpoint, WAF, SIEM or IDS/IPS alerts involving it ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).-]{+## Update — 2026-12-29T04:43:10Z+}
@@ -73 +168 @@ PaperCut says it has been briefed in confidence by security intelligence groups
[-**Defender takeaway:** Block internet access to every-]{+PaperCut released+} NG and MF [-server now-]{+26.0.8+} and [-keep it blocked until the fixed release is installed, since hiding the address or changing-]{+25.0.15 and published seven CVEs, two rated 9.2, confirming that attacks on internet-facing servers chained up to four flaws. Installing+} the [-port-]{+update+} does not [-protect it; if compromise is suspected, secure current backups, wipe and rebuild the Application Server and restore a clean backup taken before the suspicious behaviour ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)), and treat associated credentials as exposed-]{+remediate an existing compromise,+} and [-rotate them ([eSentire, 2026-12-24](https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks)). Version 24-]{+24.x+} and earlier [-gets-]{+get+} no [-backport, so upgrade-]{+fix. A server suspected of compromise goes+} to [-26 now-]{+incident response before it is changed,+} and [-apply-]{+no server goes back on+} the [-fixed release when-]{+internet until+} it is [-out-]{+upgraded, its version confirmed and checked for compromise+} ([PaperCut, [-2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).-]{+2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).+}

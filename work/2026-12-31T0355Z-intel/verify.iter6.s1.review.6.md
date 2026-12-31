# review entries/2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 5/8, evidence 3/5, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "PaperCut NG and MF: chained vulnerabilities used in targeted attacks on internet-facing servers"
    5  headline: "PaperCut NG/MF: CISA lists four flaws as exploited; run 26.0.8 or 25.0.15 and check for compromise"
    6  summary: >
    7    Since 30 December 2026 CISA lists four PaperCut NG and MF flaws as exploited. Fixes are 26.0.8 and 25.0.15,
    8    version 24 gets none, and upgrading does not remove an attacker.
    9  discovered_at: "2026-12-25T04:22:00Z"
   10  updated_at: "2026-12-31T04:33:35Z"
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
   24  techniques: [T1190, T1136.001, T1059.007, T1496]
   25  affected_products: ["PaperCut NG", "PaperCut MF"]
   26  cves:
   27    - id: CVE-2026-94182
   28      cvss: "9.3"
   29      cvss_version: "4.0"
   30      type: auth-bypass
   31      vector: zero-click
   32      auth: pre-auth
   33      status: [exploited, cisa-kev, patch-available]
   34      affected: "earlier than 26.0.7 (25.0.14 on the 25.x branch), with auth.release-station.allowed-addresses at its default; 24.x and earlier"
   35      fixed: "26.0.7; 25.0.14, plus the 10 December Release Station settings; no 24.x fix"
   36    - id: CVE-2026-160619
   37      cvss: "9.2"
   38      cvss_version: "4.0"
   39      type: deserialization
   40      vector: zero-click
   41      auth: pre-auth
   42      status: [exploited, cisa-kev, patch-available]
   43      affected: "PaperCut MF 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier; needs the ability to write a crafted file to a sensitive location"
   44      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   45    - id: CVE-2026-160620
   46      cvss: "9.2"
   47      cvss_version: "4.0"
   48      type: priv-esc
   49      vector: zero-click
   50      auth: pre-auth
   51      status: [patch-available]
   52      affected: "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
   53      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   54    - id: CVE-2026-160621
   55      cvss: "7.5"
   56      cvss_version: "4.0"
   57      type: rce
   58      vector: zero-click
   59      auth: admin-required
   60      status: [patch-available]
   61      affected: "PaperCut MF installations upgraded from before 22.1.1 that kept the legacy setting"
   62      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   63    - id: CVE-2026-160616
   64      cvss: "7.1"
   65      cvss_version: "4.0"
   66      type: auth-bypass
   67      vector: zero-click
   68      auth: post-auth
   69      status: [exploited, cisa-kev, patch-available]
   70      affected: "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
   71      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   72    - id: CVE-2026-160617
   73      cvss: "7.1"
   74      cvss_version: "4.0"
   75      type: info-disclosure
   76      vector: zero-click
   77      auth: post-auth
   78      status: [patch-available]
   79      affected: "PaperCut MF 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
   80      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   81    - id: CVE-2026-150054
   82      cvss: "6.3"
   83      cvss_version: "4.0"
   84      type: auth-bypass
   85      vector: zero-click
   86      auth: pre-auth
   87      status: [patch-available]
   88      affected: "26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier"
   89      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   90    - id: CVE-2026-160618
   91      cvss: "5.9"
   92      cvss_version: "4.0"
   93      type: path-traversal
   94      vector: zero-click
   95      auth: admin-required
   96      status: [exploited, cisa-kev, patch-available]
   97      affected: "PaperCut MF 26.x up to 26.0.7, 25.x up to 25.0.14, 24.x and earlier, with a scan-to-folder action configured"
   98      fixed: "26.0.8; 25.0.15; no fix for 24.x or earlier"
   99  sources:
        … 5 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 100-119
  120    - url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"
  121      publisher: "CISA"
  122      date: "2026-12-30"
  123      role: corroborating
  124    - url: "https://www.papercut.com/kb/Main/security-bulletin-dec-2026/"
  125      publisher: "PaperCut"
  126      date: "2026-12-10"
  127      role: corroborating
  128    - url: "https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s"
  129      publisher: "Lupovis"
  130      date: "2026-12-29"
  131      role: corroborating
  132  closed_sources: []
  133  evidence:
        … 3 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 134-140
  141    - quote: "PaperCut NG/MF Weak Authentication Vulnerability"
  142      publisher: "CISA"
  143      source_url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"
  144    - quote: "You are affected if you are running PaperCut NG/MF earlier than 26.0.7"
  145      publisher: "PaperCut"
  146      source_url: "https://www.papercut.com/kb/Main/security-bulletin-dec-2026/"
  147  verification: multi-source
  148  sourcing_note: "PaperCut's bulletins are the first-hand account. CISA listed four of the flaws as exploited on 30 December, and Lupovis saw a PaperCut exploit request on its own sensor."
  149  confidence: high
  150  references: ["2026-08-29/papercut-ng-mf-tapestry-request-confusion-preauth-rce"]
  151  deep_dive: false
  152  deep_dive_category: null
  153  org_triage: null
  154  classification:
  155    reliability: A
  156    credibility: 1
  157  watchlist_hit: false
  158  rule_admission:
  159    ids: ["due-8a36f7bd"]
  160    rule: "exploited-in-a-well-known-product"
  161    family: "office"
  162    computed_at: "2026-12-31T03:56:06Z"
  163  actions:
  164    - "Upgrade every PaperCut NG and MF Application Server, Site Server and secondary print server to 26.0.8 or 25.0.15 (26.0.8 on macOS and Linux; from 24.x or earlier too, or 25.0.15 if version 26 is not possible), Application Server and Site Servers together on one release branch, a suspected server going to incident response first; keep inbound internet access, reverse proxies included, blocked until upgraded, version-confirmed and checked for compromise."
  165    - "Where Release Stations run on separate computers, complete the 10 December hardening before upgrading, or they stop connecting."
  166    - "Check every NG or MF installation, upgraded or not, for the 29 December bulletin's signs (unfamiliar or look-alike accounts, devices nobody added, changed administrator rights, unknown or changed scan actions, Site Servers or settings, unexpected .jar files in server/lib-ext/, a missing or edited server.log); if compromise is suspected, secure current backups, wipe and rebuild the Application Server, restore a clean backup from before the suspicious behaviour and rotate associated credentials."
  167  updates:
  168  … 2026-12-29T04:43:10Z update: PaperCut released NG and MF 26.0.8 and 25.0.15 and published seven CVEs, two rated 9.2, confirming that attacks on internet-facing servers chained up to four flaws.
  178    - at: "2026-12-31T04:33:35Z"
  179      run_id: 2026-12-31T0355Z-intel
  180      type: update
  181      change:
  182        kind: exploited
  183        line: "CISA lists four PaperCut flaws as exploited. Check every server for devices nobody added, even servers already checked."
  184      summary: >
  185        CISA added four of the flaws to its exploited catalogue on 30 December; PaperCut's revisions add an
  186        unverified device sign and let version 24 sites that cannot move to 26 use 25.0.15, and Lupovis
  187        reports a mining crew using a PaperCut route from 25 December; after upgrading, review approved card-number scripts and unrecognised printers registered since 24 December.
  188      fields: [actions, body, classification, cves, evidence, headline, rule_admission, sources, sourcing_note, summary, techniques, verification]
  189  migrated_from: null
  190  ---
  191  
  192  PaperCut released NG and MF 26.0.8 and 25.0.15 and confirms that combining several vulnerabilities can let an attacker run code on the Application Server. Attacks on internet-facing servers chained up to four of them, and PaperCut has not established that every listed flaw was used ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).
  193  
  194  The seven CVEs include CVE-2026-160619 (9.2), an unauthenticated deserialisation in an MF device integration that needs a crafted file written to a sensitive location, and CVE-2026-160620 (9.2), where a registered look-alike username gains an administrator's rights ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)). NCSC-CH marks the chain actively exploited ([NCSC-CH, 2026-12-28](https://security-hub.ncsc.admin.ch/#/posts/13424)). CERT-FR issued an alert on the attacks on 24 December ([CERT-FR, 2026-12-24](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-025/)). PaperCut called it on 24 December the second significant AI-assisted attack on its products in a few months and does not know who the attackers are ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).
  195  
  196  **Exposure:** all NG and MF versions on Windows, Linux and macOS; 24.x and earlier get no fix. Some flaws can be used from inside the network ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)), and PaperCut says to treat it as a priority where students, guests or unmanaged devices share it; not using a feature, hiding the address or changing the port does not protect a server ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)). Hive, Pocket, Mobility Print and Print Deploy are not affected, and 25.0.15 lacks the 10 December Linux and macOS Print Provider fixes ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).
  197  
  198  **Detection:**
  199  
  200  - In the product: unfamiliar or administrator-mimicking accounts, accounts created and quickly deleted, unexpected administrator-rights changes, and scan actions, Site Servers or settings your team did not add or change, devices you did not add with random-looking names shown as `Development/Beta Generic Device`, or a device-limit-exceeded message (an early, unverified sign).
  201  - On the server: unexpected plug-ins under `[install dir]/server/lib-ext/`, which usually holds no `.jar` files, a missing, shortened or altered `server.log`, unexplained service restarts.
  202  - Network: outbound connections from the Application Server to unfamiliar addresses, and security alerts involving it.
  203  - Application logs: an internal account created through card self-registration, among other strings the bulletin lists ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).
  204  - Requests: an XML-RPC `print-provider.registerPrinter4` call to `/rpc/providers/xmlrpc` carrying a JavaScript `convert` function, `java.lang` or `ProcessBuilder` ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s)).
  205  
  206  **Triage:** where card self-registration is enabled, new internal accounts are normal; weigh those that mimic an administrator's name or are deleted soon after creation.
  207  
  208  **Defender takeaway:** upgrading does not remove an attacker: keep a server off the internet until its version is confirmed and the checks are done ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)), and if compromise is suspected treat associated credentials as exposed ([eSentire, 2026-12-24](https://www.esentire.com/security-advisories/papercut-ng-mf-zero-day-vulnerabilities-exploited-in-ai-assisted-attacks)).
  209  
  210  ## Update — 2026-12-29T04:43:10Z   … unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, 74 words, lines 210-213
  214  ## Update — 2026-12-31T04:33:35Z
  215  
  216  CISA added CVE-2026-94182, CVE-2026-160616, CVE-2026-160618 and CVE-2026-160619 to its exploited catalogue on 30 December ([CISA, 2026-12-30](https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog)). PaperCut's revisions of 30 and 31 December report no confirmed new wave, add an early and still unverified sign (devices nobody added) and let version 24 sites that cannot reach 26 use 25.0.15 ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)). Lupovis says a mining crew had a PaperCut route running from 25 December, before the fix; after upgrading, review every approved card-number script and any unrecognised printers registered since 24 December ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "PaperCut NG and MF: chained vulnerabilities used in targeted attacks on
headline: "PaperCut NG/MF: [-fixes-]{+CISA lists four flaws as exploited; run+} 26.0.8 [-and-]{+or+} 25.0.15[-are out; upgrade-] and check[-every server-] for compromise"
@@ -7,2 +7,2 @@ summary: >
  {+Since 30 December 2026 CISA lists four+} PaperCut[-released-] NG and MF {+flaws as exploited. Fixes are+} 26.0.8 and [-25.0.15 on 29 December 2026 against targeted attacks on internet-facing servers-]
[-  that chained up to four flaws. Versions-]{+25.0.15,+}
{+  version+} 24 [-and earlier get no fix,-]{+gets none,+} and upgrading does not remove an attacker.
@@ -10 +10 @@ discovered_at: "2026-12-25T04:22:00Z"
updated_at: [-"2026-12-29T04:43:10Z"-]{+"2026-12-31T04:33:35Z"+}
@@ -24 +24 @@ entities: ["product:papercut-ng", "product:papercut-mf"]
techniques: [T1190, [-T1136.001]-]{+T1136.001, T1059.007, T1496]+}
@@ -26,0 +27,9 @@ cves:
  {+- id: CVE-2026-94182+}
{+    cvss: "9.3"+}
{+    cvss_version: "4.0"+}
{+    type: auth-bypass+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [exploited, cisa-kev, patch-available]+}
{+    affected: "earlier than 26.0.7 (25.0.14 on the 25.x branch), with auth.release-station.allowed-addresses at its default; 24.x and earlier"+}
{+    fixed: "26.0.7; 25.0.14, plus the 10 December Release Station settings; no 24.x fix"+}
@@ -33 +42 @@ cves:
    status: [-[patch-available]-]{+[exploited, cisa-kev, patch-available]+}
@@ -60 +69 @@ cves:
    status: [-[patch-available]-]{+[exploited, cisa-kev, patch-available]+}
@@ -87 +96 @@ cves:
    status: [-[patch-available]-]{+[exploited, cisa-kev, patch-available]+}
@@ -110,0 +120,12 @@ sources:
  {+- url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"+}
{+    publisher: "CISA"+}
{+    date: "2026-12-30"+}
{+    role: corroborating+}
{+  - url: "https://www.papercut.com/kb/Main/security-bulletin-dec-2026/"+}
{+    publisher: "PaperCut"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
{+  - url: "https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s"+}
{+    publisher: "Lupovis"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
@@ -120,2 +141,8 @@ evidence:
  {+- quote: "PaperCut NG/MF Weak Authentication Vulnerability"+}
{+    publisher: "CISA"+}
{+    source_url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"+}
{+  - quote: "You are affected if you are running PaperCut NG/MF earlier than 26.0.7"+}
{+    publisher: "PaperCut"+}
{+    source_url: "https://www.papercut.com/kb/Main/security-bulletin-dec-2026/"+}
verification: [-single-source-]{+multi-source+}
sourcing_note: "PaperCut's [-bulletin and notice-]{+bulletins+} are the first-hand [-account; NCSC-CH, CERT-FR-]{+account. CISA listed four of the flaws as exploited on 30 December,+} and [-eSentire report from them."-]{+Lupovis saw a PaperCut exploit request on its own sensor."+}
@@ -129 +156 @@ classification:
  credibility: [-2-]{+1+}
@@ -130,0 +158,5 @@ watchlist_hit: false
{+rule_admission:+}
{+  ids: ["due-8a36f7bd"]+}
{+  rule: "exploited-in-a-well-known-product"+}
{+  family: "office"+}
{+  computed_at: "2026-12-31T03:56:06Z"+}
@@ -132 +164 @@ actions:
… print server to 26.0.8 or 25.0.15 (26.0.8 on macOS and [-Linux, and-]{+Linux;+} from 24.x or [-earlier),-]{+earlier too, or 25.0.15 if version 26 is not possible),+} Application Server and Site Servers together on one release branch, …
@@ -134 +166 @@ actions:
… for the 29 December bulletin's signs (unfamiliar or look-alike accounts, {+devices nobody added,+} changed administrator rights, unknown or changed scan actions, Site Servers …
@@ -145,0 +178,11 @@ updates:
  {+- at: "2026-12-31T04:33:35Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: "CISA lists four PaperCut flaws as exploited. Check every server for devices nobody added, even servers already checked."+}
{+    summary: >+}
{+      CISA added four of the flaws to its exploited catalogue on 30 December; PaperCut's revisions add an+}
{+      unverified device sign and let version 24 sites that cannot move to 26 use 25.0.15, and Lupovis+}
{+      reports a mining crew using a PaperCut route from 25 December; after upgrading, review approved card-number scripts and unrecognised printers registered since 24 December.+}
{+    fields: [actions, body, classification, cves, evidence, headline, rule_admission, sources, sourcing_note, summary, techniques, verification]+}
@@ -157 +200 @@ The seven CVEs include CVE-2026-160619 (9.2), an unauthenticated deserialisation
… Site Servers or settings your team did not add or [-change.-]{+change, devices you did not add with random-looking names shown as `Development/Beta Generic Device`, or a device-limit-exceeded message (an early, unverified sign).+}
@@ -160,0 +204 @@ The seven CVEs include CVE-2026-160619 (9.2), an unauthenticated deserialisation
{+- Requests: an XML-RPC `print-provider.registerPrinter4` call to `/rpc/providers/xmlrpc` carrying a JavaScript `convert` function, `java.lang` or `ProcessBuilder` ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s)).+}
@@ -168,0 +213,4 @@ PaperCut released NG and MF 26.0.8 and 25.0.15 and published seven CVEs, two rat

{+## Update — 2026-12-31T04:33:35Z+}

{+CISA added CVE-2026-94182, CVE-2026-160616, CVE-2026-160618 and CVE-2026-160619 to its exploited catalogue on … (84 words, whole in the current state above) … card-number script and any unrecognised printers registered since 24 December ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s)).+}

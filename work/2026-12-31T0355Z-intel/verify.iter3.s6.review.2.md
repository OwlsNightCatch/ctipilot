# review entries/2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 4/5, evidence 4/5, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-94182, PaperCut NG/MF: weak authentication on the Release Station XML-RPC interface (CVSS 9.3)"
    5  headline: "PaperCut NG/MF: CISA lists an unauthenticated token flaw as exploited; install 26.0.8 or 25.0.15"
    6  summary: >
    7    CISA has listed CVE-2026-94182, a PaperCut NG/MF flaw that can give an unauthenticated attacker a Release Station token, as exploited since 30 December 2026. Run 26.0.8 or 25.0.15 and apply PaperCut's two Release Station settings.
    8  discovered_at: "2026-12-27T04:31:50Z"
    9  updated_at: "2026-12-31T04:33:35Z"
   10  event_date: "2026-12-18"
   11  run_id: 2026-12-27T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, auth-bypass, pre-auth, default-config, patch-available, actively-exploited, cisa-kev]
   15  regions: [global]
   16  sectors: [public-sector]
   17  entities: ["product:papercut-ng", "product:papercut-mf"]
   18  techniques: [T1190, T1087, T1136, T1110]
   19  affected_products: ["PaperCut NG", "PaperCut MF"]
   20  cves:
   21    - id: CVE-2026-94182
   22      cvss: "9.3"
   23      cvss_version: "4.0"
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, cisa-kev, patch-available]
   28      affected: "earlier than 26.0.7 (25.0.14 on the 25.x branch), with auth.release-station.allowed-addresses at its default; 24.x and earlier"
   29      fixed: "26.0.7; 25.0.14, plus the 10 December Release Station settings; no 24.x fix planned"
   30  sources:
        … 4 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 31-46
   47    - url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"
   48      publisher: "CISA"
   49      date: "2026-12-30"
   50      role: corroborating
   51  closed_sources: []
   52  evidence:
        … 4 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 53-64
   65    - quote: "PaperCut NG/MF Weak Authentication Vulnerability"
   66      publisher: "CISA"
   67      source_url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"
   68  verification: multi-source
   69  sourcing_note: >
   70    CISA's 30 December listing establishes exploitation and Previdian's sensors show attempts; the flaw, fix and settings rest on PaperCut's bulletin, the wider-attack warning on its 24 December notice.
   71  confidence: medium
   72  references: ["2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing"]
   73  deep_dive: false
   74  deep_dive_category: null
   75  org_triage: null
   76  classification:
   77    reliability: A
   78    credibility: 2
   79  watchlist_hit: false
   80  actions:
   81    - "Set auth.release-station.allowed-addresses to your Release Station IPs (127.0.0.1 if none) now; upgrade to 26.0.8 (25.0.15 on 25.x) or later and add security.release-station.legacy-authentication-enabled=N in server/security.properties, upgrading and reconfiguring Release Stations in the same task."
   82  updates:
   83  … 2026-12-29T04:43:10Z update: PaperCut released NG and MF 26.0.8 and 25.0.15 with seven CVEs, none of them this one, for flaws found through the attacks and further security work.
   93    - at: "2026-12-31T04:33:35Z"
   94      run_id: 2026-12-31T0355Z-intel
   95      type: update
   96      change:
   97        kind: exploited
   98        line: CVE-2026-94182 is now listed as exploited. Install 26.0.8 or 25.0.15 and apply both Release Station settings.
   99      summary: >
  100        CISA added CVE-2026-94182 to its exploited catalogue on 30 December; PaperCut's bulletin, last
  101        updated 17 December, had said it was not aware of exploitation.
  102      fields: [body, classification, cves, evidence, headline, sources, sourcing_note, summary, tags, verification]
  103  migrated_from: null
  104  ---
  105  
  106  Under some circumstances, an unauthenticated attacker with network access to the Application Server can obtain a valid token for the Release Station XML-RPC interface. With it they could enumerate users, reset card PINs, create internal users, control print jobs and try credential guessing against connected directory services. PaperCut rates it CVSS 9.3 and, in its bulletin last updated on 17 December, said it was not aware of active exploitation ([PaperCut, 2026-12-10](https://www.papercut.com/kb/Main/security-bulletin-dec-2026/)). CISA added the flaw to its exploited catalogue on 30 December ([CISA, 2026-12-30](https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog)). PaperCut's 24 December advance notice reported targeted exploitation of internet-reachable servers ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)), and its 29 December bulletin lists seven CVEs, none of them this one, and says the attacks chained up to four vulnerabilities ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)). As of 31 December, Previdian says its sensors observed attempts from 18 to 31 December; they do not show that a target was vulnerable or that an attempt succeeded ([Previdian, 2026-12-10](https://previdian.com/CVE-2026-94182)).
  107  
  108  **Exposure:** NG or MF earlier than 26.0.7 (25.0.14 on 25.x) with a network-reachable Application Server and `auth.release-station.allowed-addresses` still at `*`; using Release Stations is not required. 24.x and earlier get no fix for this flaw ([PaperCut, 2026-12-10](https://www.papercut.com/kb/Main/security-bulletin-dec-2026/)).
  109  
  110  **Detection:** as far back as the logs go, check PaperCut for internal users nobody created and card PIN resets nobody made, and directory logs for logon failures from the Application Server above its normal level, the actions the token allows.
  111  
  112  **Defender takeaway:** 26.0.7 and 25.0.14 do not cover the attacked chain: install 26.0.8 or 25.0.15, keep internet access blocked until the server is upgraded, its version confirmed and PaperCut's compromise checks done, even where it was already updated ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).
  113  
  114  ## Update — 2026-12-29T04:43:10Z   … unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, 39 words, lines 114-117
  118  ## Update — 2026-12-31T04:33:35Z
  119  
  120  CISA added CVE-2026-94182 to its exploited catalogue on 30 December ([CISA, 2026-12-30](https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog)). PaperCut's bulletin, last updated on 17 December, had said it was not aware of exploitation ([PaperCut, 2026-12-10](https://www.papercut.com/kb/Main/security-bulletin-dec-2026/)). Previdian saw attempts from 18 to 31 December, with no sign that any succeeded ([Previdian, 2026-12-10](https://previdian.com/CVE-2026-94182)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-94182, PaperCut NG/MF: weak authentication on the Release Stati
headline: "PaperCut NG/MF: [-exploitation attempts reported on-]{+CISA lists+} an unauthenticated token [-flaw;-]{+flaw as exploited;+} install 26.0.8 or 25.0.15"
@@ -7 +7 @@ summary: >
  [-Previdian reports exploitation attempts since 18 December against-]{+CISA has listed+} CVE-2026-94182, a PaperCut NG/MF flaw that can give an unauthenticated attacker a Release Station [-token. Move to-]{+token, as exploited since 30 December 2026. Run+} 26.0.8 or [-25.0.15, released 29 December against separately reported attacks,-]{+25.0.15+} and apply PaperCut's two Release Station settings.
@@ -9 +9 @@ discovered_at: "2026-12-27T04:31:50Z"
updated_at: [-"2026-12-29T04:43:10Z"-]{+"2026-12-31T04:33:35Z"+}
@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, auth-bypass, pre-auth, default-config, [-patch-available]-]{+patch-available, actively-exploited, cisa-kev]+}
@@ -27 +27 @@ cves:
    status: [-[patch-available]-]{+[exploited, cisa-kev, patch-available]+}
@@ -29 +29 @@ cves:
    fixed: "26.0.7; [-25.0.14;-]{+25.0.14, plus the 10 December Release Station settings;+} no 24.x fix planned"
@@ -46,0 +47,4 @@ sources:
  {+- url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"+}
{+    publisher: "CISA"+}
{+    date: "2026-12-30"+}
{+    role: corroborating+}
@@ -61 +65,4 @@ evidence:
  {+- quote: "PaperCut NG/MF Weak Authentication Vulnerability"+}
{+    publisher: "CISA"+}
{+    source_url: "https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog"+}
verification: [-single-source-]{+multi-source+}
@@ -63 +70 @@ sourcing_note: >
  [-Exploitation attempts rest on-]{+CISA's 30 December listing establishes exploitation and+} Previdian's sensors [-alone;-]{+show attempts;+} the flaw, fix and settings rest on PaperCut's bulletin, the …
@@ -70,2 +77,2 @@ classification:
  reliability: [-B-]{+A+}
  credibility: [-3-]{+2+}
@@ -85,0 +93,10 @@ updates:
  {+- at: "2026-12-31T04:33:35Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: CVE-2026-94182 is now listed as exploited. Install 26.0.8 or 25.0.15 and apply both Release Station settings.+}
{+    summary: >+}
{+      CISA added CVE-2026-94182 to its exploited catalogue on 30 December; PaperCut's bulletin, last+}
{+      updated 17 December, had said it was not aware of exploitation.+}
{+    fields: [body, classification, cves, evidence, headline, sources, sourcing_note, summary, tags, verification]+}
@@ -89 +106 @@ migrated_from: null
… said it was not aware of active exploitation ([PaperCut, 2026-12-10](https://www.papercut.com/kb/Main/security-bulletin-dec-2026/)). [-Its-]{+CISA added the flaw to its exploited catalogue on 30 December ([CISA, 2026-12-30](https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog)). PaperCut's+} 24 December advance notice reported targeted exploitation of internet-reachable servers … attacks chained up to four vulnerabilities ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)). As of [-its 26 December revision,-]{+31 December,+} Previdian says its sensors observed attempts [-first on-]{+from+} 18 {+to 31+} December; they do not show that a target was vulnerable …
@@ -99,0 +117,4 @@ PaperCut released NG and MF 26.0.8 and 25.0.15 with seven CVEs, none of them thi

{+## Update — 2026-12-31T04:33:35Z+}

{+CISA added CVE-2026-94182 to its exploited catalogue on 30 December ([CISA, 2026-12-30](https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog)). … (45 words, whole in the current state above) … 18 to 31 December, with no sign that any succeeded ([Previdian, 2026-12-10](https://previdian.com/CVE-2026-94182)).+}

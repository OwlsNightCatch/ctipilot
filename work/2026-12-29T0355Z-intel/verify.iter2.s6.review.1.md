# review entries/2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication.md against fb99efd39b7ee9df86dce8146a45b4ed06a10d97 for 2026-12-29T0355Z-intel: current state and every change whole; collapsed: sources 3/4, evidence 4/4, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-94182, PaperCut NG/MF: weak authentication on the Release Station XML-RPC interface (CVSS 9.3)"
    5  headline: "PaperCut NG/MF: exploitation attempts on an unauthenticated token flaw; install 26.0.8 or 25.0.15"
    6  summary: >
    7    Previdian reports exploitation attempts since 18 December against CVE-2026-94182, a PaperCut NG/MF flaw that can give an unauthenticated attacker a Release Station token. Move to 26.0.8 or 25.0.15, released 29 December against separately reported attacks, and apply PaperCut's two Release Station settings.
    8  discovered_at: "2026-12-27T04:31:50Z"
    9  updated_at: "2026-12-29T04:43:10Z"
   10  event_date: "2026-12-18"
   11  run_id: 2026-12-27T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, auth-bypass, pre-auth, default-config, patch-available]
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
   27      status: [patch-available]
   28      affected: "earlier than 26.0.7 (25.0.14 on the 25.x branch), with auth.release-station.allowed-addresses at its default; 24.x and earlier"
   29      fixed: "26.0.7; 25.0.14; no 24.x fix planned"
   30  sources:
        … 3 sources record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 31-42
   43    - url: "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"
   44      publisher: "PaperCut"
   45      date: "2026-12-29"
   46      role: corroborating
   47  closed_sources: []
   48  evidence:
        … 4 evidence record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 49-60
   61  verification: single-source
   62  sourcing_note: >
   63    Exploitation attempts rest on Previdian's sensors alone; the flaw, fix and settings rest on PaperCut's bulletin, the wider-attack warning on its 24 December notice.
   64  confidence: medium
   65  references: ["2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing"]
   66  deep_dive: false
   67  deep_dive_category: null
   68  org_triage: null
   69  classification:
   70    reliability: B
   71    credibility: 3
   72  watchlist_hit: false
   73  actions:
   74    - "Set auth.release-station.allowed-addresses to your Release Station IPs (127.0.0.1 if none) now; upgrade to 26.0.8 (25.0.15 on 25.x) or later and add security.release-station.legacy-authentication-enabled=N in server/security.properties, upgrading and reconfiguring Release Stations in the same task."
   75  updates:
   76    - at: "2026-12-29T04:43:10Z"
   77      run_id: 2026-12-29T0355Z-intel
   78      type: update
   79      change:
   80        kind: action
   81        line: "Install 26.0.8 or 25.0.15 instead of 26.0.7 or 25.0.14, which do not cover the attacked chain."
   82      summary: >
   83        PaperCut released NG and MF 26.0.8 and 25.0.15 with seven CVEs, none of them this one, for flaws
   84        found through the attacks and further security work.
   85      fields: [actions, body, headline, sources, summary]
   86  migrated_from: null
   87  ---
   88  
   89  Under some circumstances, an unauthenticated attacker with network access to the Application Server can obtain a valid token for the Release Station XML-RPC interface. With it they could enumerate users, reset card PINs, create internal users, control print jobs and try credential guessing against connected directory services. PaperCut rates it CVSS 9.3 and, in its bulletin last updated on 17 December, said it was not aware of active exploitation ([PaperCut, 2026-12-10](https://www.papercut.com/kb/Main/security-bulletin-dec-2026/)). Its 24 December advance notice reported targeted exploitation of internet-reachable servers ([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)), and its 29 December bulletin lists seven CVEs, none of them this one, and says the attacks chained up to four vulnerabilities ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)). As of its 26 December revision, Previdian says its sensors observed attempts first on 18 December; they do not show that a target was vulnerable or that an attempt succeeded ([Previdian, 2026-12-10](https://previdian.com/CVE-2026-94182)).
   90  
   91  **Exposure:** NG or MF earlier than 26.0.7 (25.0.14 on 25.x) with a network-reachable Application Server and `auth.release-station.allowed-addresses` still at `*`; using Release Stations is not required. 24.x and earlier get no fix for this flaw ([PaperCut, 2026-12-10](https://www.papercut.com/kb/Main/security-bulletin-dec-2026/)).
   92  
   93  **Detection:** as far back as the logs go, check PaperCut for internal users nobody created and card PIN resets nobody made, and directory logs for logon failures from the Application Server above its normal level, the actions the token allows.
   94  
   95  **Defender takeaway:** 26.0.7 and 25.0.14 do not cover the attacked chain: install 26.0.8 or 25.0.15, keep internet access blocked until the server is upgraded, its version confirmed and PaperCut's compromise checks done, even where it was already updated ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).
   96  
   97  ## Update — 2026-12-29T04:43:10Z
   98  
   99  PaperCut released NG and MF 26.0.8 and 25.0.15 with seven CVEs, none of them this one, for flaws found through the attacks and further security work. Servers on 26.0.7 or 25.0.14 need the newer release and a compromise check ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain fb99efd39b7ee9df86dce8146a45b4ed06a10d97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-94182, PaperCut NG/MF: weak authentication on the Release Stati
headline: "PaperCut NG/MF: exploitation attempts[-reported-] on an unauthenticated token flaw; [-the upgrade alone is not enough"-]{+install 26.0.8 or 25.0.15"+}
@@ -7 +7 @@ summary: >
… that can give an unauthenticated attacker a Release Station token. [-Upgrade,-]{+Move to 26.0.8 or 25.0.15, released 29 December against separately reported attacks, and+} apply PaperCut's two Release Station [-settings, and block internet access until 26.0.8/25.0.15 against separately reported attacks.-]{+settings.+}
@@ -9 +9 @@ discovered_at: "2026-12-27T04:31:50Z"
updated_at: [-null-]{+"2026-12-29T04:43:10Z"+}
@@ -42,0 +43,4 @@ sources:
  {+- url: "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/"+}
{+    publisher: "PaperCut"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
@@ -70,2 +74,12 @@ actions:
… your Release Station IPs (127.0.0.1 if none) now; upgrade to [-26.0.7 (25.0.14-]{+26.0.8 (25.0.15+} on 25.x) or later and add security.release-station.legacy-authentication-enabled=N in server/security.properties, upgrading …
updates:
  [-[]-]{+- at: "2026-12-29T04:43:10Z"+}
{+    run_id: 2026-12-29T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: action+}
{+      line: "Install 26.0.8 or 25.0.15 instead of 26.0.7 or 25.0.14, which do not cover the attacked chain."+}
{+    summary: >+}
{+      PaperCut released NG and MF 26.0.8 and 25.0.15 with seven CVEs, none of them this one, for flaws+}
{+      found through the attacks and further security work.+}
{+    fields: [actions, body, headline, sources, summary]+}
@@ -75 +89 @@ migrated_from: null
… of active exploitation ([PaperCut, 2026-12-10](https://www.papercut.com/kb/Main/security-bulletin-dec-2026/)). Its 24 December advance notice [-reports-]{+reported+} targeted exploitation of internet-reachable servers {+([PaperCut, 2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)),+} and [-names no CVE-]{+its 29 December bulletin lists seven CVEs, none of them this one, and says the attacks chained up to four vulnerabilities+} ([PaperCut, [-2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).-]{+2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).+} As of its 26 December revision, Previdian says its sensors …
@@ -81 +95,5 @@ Under some circumstances, an unauthenticated attacker with network access to the
**Defender takeaway:** 26.0.7 and 25.0.14 do not [-include everything in-]{+cover+} the [-release due 29 December: take internet-reachable servers off the internet until-]{+attacked chain: install+} 26.0.8 or [-25.0.15-]{+25.0.15, keep internet access blocked until the server+} is [-installed,-]{+upgraded, its version confirmed+} and[-run-] PaperCut's compromise checks {+done, even where it was already updated ([PaperCut, 2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).+}

{+## Update — 2026-12-29T04:43:10Z+}

{+PaperCut released NG and MF 26.0.8 and 25.0.15 with seven CVEs, none of them this one, for flaws found through the attacks and further security work. Servers on 26.0.7 or 25.0.14 need the newer release and a compromise check+} ([PaperCut, [-2026-12-24](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)).-]{+2026-12-29](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)).+}

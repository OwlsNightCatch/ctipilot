# review entries/2026-09-10/cve-2026-87491-chrome-v8-oob-write-seventh-2026-zero-day.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 7/7, evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-87491 — Google Chrome: V8 out-of-bounds write exploited in the wild, patched in Chrome 153 (seventh exploited Chrome zero-day of 2026)"
    5  headline: "Chrome 153 fixes the seventh Chrome zero-day exploited in the wild this year, an out-of-bounds write in V8"
    6  summary: >
    7    Google's Chrome 153 stable release (2026-09-08) fixes CVE-2026-87491, an
    8    out-of-bounds write in the V8 JavaScript engine that Google confirms is
    9    already being exploited. A crafted HTML page can trigger it. CERT-FR and NCSC-NL both
   10    flagged the CVE within a day of release; every Chromium-derived browser
   11    needs its own vendor's update.
   12  discovered_at: "2026-09-10T04:35:00Z"
   13  updated_at: null
   14  event_date: "2026-09-08"
   15  run_id: 2026-09-10T0410Z-intel
   16  priority: high
   17  immediate_action: null
   18  tags: [vulnerabilities, zero-day, actively-exploited, rce, cisa-kev]
   19  regions: [global]
   20  sectors: [public-sector]
   21  entities: ["product:google-chrome", "product:microsoft-edge"]
   22  techniques: [T1189, T1203]
   23  affected_products: ["Google Chrome", "Microsoft Edge"]
   24  cves:
   25    - id: CVE-2026-87491
   26      cvss: "8.8"
   27      epss: "0.0029"
   28      type: rce
   29      vector: user-interaction
   30      auth: pre-auth
   31      status: [exploited, cisa-kev, patch-available]
   32      affected: "< 153.0.8010.36 (Windows/Mac), < 153.0.8010.36 (Linux)"
   33      fixed: "153.0.8010.36/.37 (Windows/Mac), 153.0.8010.36 (Linux)"
   34  sources:
        … 7 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 35-63
   64  closed_sources: []
   65  evidence:
        … 3 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 66-72
   73  verification: multi-source
   74  sourcing_note: "Google is the only origin of the exploitation statement. The CERTs and the press relay it, and CISA lists the flaw as exploited."
   75  confidence: high
   76  references: []
   77  deep_dive: false
   78  deep_dive_category: null
   79  org_triage: null
   80  classification:
   81    reliability: A
   82    credibility: 2
   83  watchlist_hit: false
   84  actions:
   85    - "Update Chrome to 153.0.8010.36 or later now, and update Edge and every other Chromium-based browser to the build its own vendor names for CVE-2026-87491."
   86  updates:
   87    - at: "2026-12-31T07:44:21Z"
   88      run_id: 2026-12-27T1406Z-audit
   89      type: correction
   90      summary: >
   91        The version 153.0.8010.36 is Chrome's own: for other Chromium browsers, look for CVE-2026-87491 in
   92        each vendor's update. This is the seventh exploited zero-day in Chrome this year, not the seventh in
   93        V8.
   94      fields: [actions, body, headline, sources, sourcing_note, summary]
   95  migrated_from: null
   96  ---
   97  
   98  Google's Chrome 153 stable release brings versions 153.0.8010.36/.37 for Windows and Mac and 153.0.8010.36 for Linux ([Google Chrome Releases, 2026-09-08](https://chromereleases.googleblog.com/2026/09/stable-channel-update-for-desktop_0808145027.html)). It fixes 230 security bugs, including CVE-2026-87491, an out-of-bounds write in V8 that Google confirms is being exploited: "Google is aware that an exploit for CVE-2026-87491 exists in the wild" ([Google, via Help Net Security, 2026-09-09](https://www.helpnetsecurity.com/2026/09/09/google-chrome-cve-2026-87491-zero-day-flaw/)). NVD describes the mechanism as allowing "a remote attacker to execute arbitrary code inside the sandbox via a crafted HTML page" ([NVD, via The Hacker News, 2026-09-09](https://thehackernews.com/2026/09/chrome-v8-zero-day-exploited-in-wild.html)) — user interaction (visiting or being served the page) is required, but no authentication or special access. ENISA's EUVD records a CVSS 3.1 base score of 8.8 ([ENISA EUVD, 2026-09-09](https://euvdservices.enisa.europa.eu/api/search?text=CVE-2026-87491)); Google has not said how the flaw is used in attacks or by whom ([The Hacker News, 2026-09-09](https://thehackernews.com/2026/09/chrome-v8-zero-day-exploited-in-wild.html)). CERT-FR and NCSC-NL both independently issued advisories within a day of release ("Google reports that the vulnerability tracked as CVE-2026-87491 is being actively exploited," translated from Dutch — [NCSC-NL, advisory NCSC-2026-0354, 2026-09-09](https://advisories.ncsc.nl/2026/ncsc-2026-0354.html)), and CISA added the CVE to KEV the same day ([CISA, 2026-09-09](https://www.cisa.gov/news-events/alerts/2026/09/09/cisa-adds-four-known-exploited-vulnerabilities-catalog)). This is the seventh actively exploited Chrome zero-day Google has patched in 2026 ([Help Net Security, 2026-09-09](https://www.helpnetsecurity.com/2026/09/09/google-chrome-cve-2026-87491-zero-day-flaw/)). Every Chromium-derived browser (Edge, Brave, Opera, Vivaldi) inherits the same V8 engine and needs the equivalent update.
   99  
  100  **Defender takeaway:** treat this as a fleet-wide browser patch, not an isolated Chrome update — confirm Edge and any other Chromium-based browser in the estate reached the fixed build its own vendor names, since Google has published nothing to hunt for.
  101  
  102  ## Correction — 2026-12-31T07:44:21Z
  103  
  104  The version 153.0.8010.36 is Chrome's own ([Google Chrome Releases, 2026-09-08](https://chromereleases.googleblog.com/2026/09/stable-channel-update-for-desktop_0808145027.html)). For Edge, Brave, Opera and Vivaldi, look for CVE-2026-87491 in each vendor's update. This is the seventh exploited zero-day in Chrome this year, not the seventh in V8 ([Help Net Security, 2026-09-09](https://www.helpnetsecurity.com/2026/09/09/google-chrome-cve-2026-87491-zero-day-flaw/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-87491 — Google Chrome: V8 out-of-bounds write exploited in th
headline: [-"Google ships an emergency Chrome fix for a-]{+"Chrome 153 fixes the+} seventh [-actively exploited V8-]{+Chrome+} zero-day {+exploited in the wild+} this [-year"-]{+year, an out-of-bounds write in V8"+}
@@ -9 +9 @@ summary: >
  already being [-exploited via a-]{+exploited. A+} crafted HTML [-page.-]{+page can trigger it.+} CERT-FR and NCSC-NL both
@@ -11 +11 @@ summary: >
  needs [-the equivalent-]{+its own vendor's+} update.
@@ -63,4 +63 @@ sources:
[-- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"-]
[-    publisher: "CISA Known Exploited Vulnerabilities Catalog (JSON feed)"-]
[-    date: "2026-09-09"-]
[-    role: corroborating-]
@@ -77 +74 @@ verification: multi-source
sourcing_note: [-null-]{+"Google is the only origin of the exploitation statement. The CERTs and the press relay it, and CISA lists the flaw as exploited."+}
@@ -88,2 +85,10 @@ actions:
  - "Update [-Chrome,-]{+Chrome to 153.0.8010.36 or later now, and update+} Edge and every other Chromium-based browser[-in the fleet-] to [-≥153.0.8010.36 now — this-]{+the build its own vendor names for CVE-2026-87491."+}
{+updates:+}
{+  - at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      The version 153.0.8010.36 is Chrome's own: for other Chromium browsers, look for CVE-2026-87491 in+}
{+      each vendor's update. This+} is the seventh [-actively-exploited Chrome-]{+exploited+} zero-day[-patched-] in [-2026, and Google has disclosed no interim mitigation short of-]{+Chrome this year, not+} the [-update."-]
[-updates: []-]{+seventh in+}
{+      V8.+}
{+    fields: [actions, body, headline, sources, sourcing_note, summary]+}
@@ -93 +98,5 @@ migrated_from: null
Google's Chrome 153 stable release [-(2026-09-08,-]{+brings+} versions 153.0.8010.36/.37 [-Windows/Mac,-]{+for Windows and Mac and+} 153.0.8010.36 [-Linux)-]{+for Linux ([Google Chrome Releases, 2026-09-08](https://chromereleases.googleblog.com/2026/09/stable-channel-update-for-desktop_0808145027.html)). It+} fixes 230 security bugs, including CVE-2026-87491, an out-of-bounds write in … 3.1 base score of 8.8 ([ENISA EUVD, 2026-09-09](https://euvdservices.enisa.europa.eu/api/search?text=CVE-2026-87491)); Google has [-disclosed no detail on-]{+not said how+} the [-exploitation vector, victims,-]{+flaw is used in attacks+} or [-actor, consistent with its practice of withholding detail until most users have updated.-]{+by whom ([The Hacker News, 2026-09-09](https://thehackernews.com/2026/09/chrome-v8-zero-day-exploited-in-wild.html)).+} CERT-FR and NCSC-NL both independently issued advisories within a day … CISA added the CVE to KEV the same day ([CISA, [-2026-09-09](https://www.cisa.gov/news-events/alerts/2026/09/09/cisa-adds-four-known-exploited-vulnerabilities-catalog)), with a due date of 2026-09-23 ([CISA KEV catalog, 2026-09-09](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).-]{+2026-09-09](https://www.cisa.gov/news-events/alerts/2026/09/09/cisa-adds-four-known-exploited-vulnerabilities-catalog)).+} This is the seventh {+actively exploited+} Chrome zero-day Google has [-confirmed under active exploitation-]{+patched+} in [-2026; every-]{+2026 ([Help Net Security, 2026-09-09](https://www.helpnetsecurity.com/2026/09/09/google-chrome-cve-2026-87491-zero-day-flaw/)). Every+} Chromium-derived browser (Edge, Brave, Opera, Vivaldi) inherits the same V8 …

{+**Defender takeaway:** treat this as a fleet-wide browser patch, not an isolated … (41 words, whole in the current state above) … its own vendor names, since Google has published nothing to hunt for.+}

{+## Correction — 2026-12-31T07:44:21Z+}
@@ -95 +104 @@ Google's Chrome 153 stable release (2026-09-08, versions 153.0.8010.36/.37 Windo
[-**Defender takeaway:** treat this as a fleet-wide browser patch, not an isolated-]{+The version 153.0.8010.36 is Chrome's own ([Google+} Chrome [-update — confirm Edge-]{+Releases, 2026-09-08](https://chromereleases.googleblog.com/2026/09/stable-channel-update-for-desktop_0808145027.html)). For Edge, Brave, Opera+} and [-any other Chromium-based browser-]{+Vivaldi, look for CVE-2026-87491+} in [-the estate reached an equivalent fixed build, since Google's practice of withholding exploitation detail means there-]{+each vendor's update. This+} is [-no vendor-published indicator to hunt for.-]{+the seventh exploited zero-day in Chrome this year, not the seventh in V8 ([Help Net Security, 2026-09-09](https://www.helpnetsecurity.com/2026/09/09/google-chrome-cve-2026-87491-zero-day-flaw/)).+}

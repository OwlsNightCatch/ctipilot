# review entries/2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors.md against 4e010b28e2d99ffe84b37d56b59bb91a444a8f77 for 2027-01-02T0355Z-intel: current state and every change whole; collapsed: sources 4/9, evidence 2/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "d0wnp0ur: exploit kit on websites attacks unpatched iPhones through Safari flaws CVE-2026-132519 and CVE-2026-112615"
    5  headline: "d0wnp0ur exploit kit hits unpatched iPhones through websites, old iOS too; update iPhones and iPads now"
    6  summary: >
    7    The d0wnp0ur exploit kit attacks unpatched iPhones through websites. Ohey reports a second
    8    server using CVE-2026-112615, and the first routing older iOS to Coruna or DarkSword. Update to 27.3.1 or later; hardware that cannot run
    9    27 to its latest release (iPads: 26.7.4).
   10  discovered_at: "2027-01-01T04:34:00Z"
   11  updated_at: "2027-01-02T04:32:33Z"
   12  event_date: "2026-12-28"
   13  run_id: 2027-01-01T0355Z-intel
   14  priority: high
   15  immediate_action: null
   16  tags: [mobile, actively-exploited, poc-public, patch-available]
   17  regions: [global]
   18  sectors: []
   19  entities: ["tool:d0wnp0ur", "tool:darksword", "tool:coruna"]
   20  techniques: [T1189, T1203, T1068, T1539]
   21  affected_products: ["Apple iOS", "Apple iPadOS"]
   22  cves:
   23    - id: CVE-2026-132519
   24      cvss: null
   25      cvss_version: null
   26      type: memory-corruption
   27      vector: user-interaction
   28      auth: pre-auth
   29      status: [exploited, poc-public, patch-available]
   30      affected: "iOS and iPadOS before 27.3; iPadOS before 26.7.4"
   31      fixed: "iOS and iPadOS 27.3; iPadOS 26.7.4"
   32    - id: CVE-2026-113897
   33      cvss: null
   34      cvss_version: null
   35      type: priv-esc
   36      vector: user-interaction
   37      auth: pre-auth
   38      status: [exploited, patch-available]
   39      affected: "iOS and iPadOS before 27.2"
   40      fixed: "iOS and iPadOS 27.2"
   41    - id: CVE-2026-112615
   42      cvss: null
   43      cvss_version: null
   44      type: memory-corruption
   45      vector: user-interaction
   46      auth: pre-auth
   47      status: [exploited, patch-available]
   48      affected: "iOS and iPadOS before 26.7.2; iOS and iPadOS 27 before 27.2"
   49      fixed: "iOS and iPadOS 26.7.2 and 27.2"
   50    - id: CVE-2026-111497
   51      cvss: null
   52      cvss_version: null
   53      type: memory-corruption
   54      vector: user-interaction
   55      auth: pre-auth
   56      status: [exploited, patch-available]
   57      affected: "iOS and iPadOS before 26.7.3; iOS and iPadOS 27 before 27.2.1 (Brotli decoder)"
   58      fixed: "iOS and iPadOS 26.7.3 and 27.2.1"
   59  sources:
        … 4 sources record(s) unchanged since 4e010b28e2d99ffe84b37d56b59bb91a444a8f77, lines 60-75
   76    - url: "https://ohey.ca/research/ios-27-exploits-coming-for-2027/"
   77      publisher: "Ohey"
   78      date: "2026-12-31"
   79      role: corroborating
   80    - url: "https://support.apple.com/en-us/149715"
   81      publisher: "Apple"
   82      date: "2026-11-09"
   83      role: corroborating
   84    - url: "https://support.apple.com/en-us/149227"
   85      publisher: "Apple"
   86      date: "2026-10-26"
   87      role: corroborating
   88    - url: "https://support.apple.com/en-us/149230"
   89      publisher: "Apple"
   90      date: "2026-10-26"
   91      role: corroborating
   92    - url: "https://support.apple.com/en-us/149716"
   93      publisher: "Apple"
   94      date: "2026-11-09"
   95      role: corroborating
   96  
   97  closed_sources: []
   98  evidence:
        … 2 evidence record(s) unchanged since 4e010b28e2d99ffe84b37d56b59bb91a444a8f77, lines 99-104
  105    - quote: "a Chinese-language Server #2 reusing up to 100% of the same runtime over `CVE-2026-112615`"
  106      publisher: "Ohey"
  107      source_url: "https://ohey.ca/research/ios-27-exploits-coming-for-2027/"
  108  verification: multi-source
  109  sourcing_note: "iVerify and Report URI publish one joint investigation; the second server and the older-iOS routing rest on Ohey alone."
  110  confidence: high
  111  references: ["2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more", "2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits", "2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo", "2026-11-05/apt29-watering-hole-ios-android-n-day-chains-kev"]
  112  deep_dive: false
  113  deep_dive_category: null
  114  org_triage: null
  115  classification:
  116    reliability: B
  117    credibility: 2
  118  surface_hit: false
  119  actions:
  120    - "Run a forensic scan on any iPhone or iPad that was on iOS 13 to 18.7.2 or 27.0 to 27.2.1 when it may have opened an affected page since 23 December, updated since or not (if not yet, scan before updating or erasing), then end its active sessions."
  121    - "Update every iPhone and iPad below 27.3 to 27.3.1 or later, and devices that cannot run 27 to their latest release (iPads: 26.7.4 or later), possibly exposed ones after their scan, personal phones with company data included, restricting their access until updated."
  122  updates:
  123    - at: "2027-01-02T04:32:33Z"
  124      run_id: 2027-01-02T0355Z-intel
  125      type: update
  126      change:
  127        kind: exploited
  128        line: "A second server enters through another Safari flaw, CVE-2026-112615; the first server's infected pages also target iOS 13 to 18.7.2: scan those devices too."
  129      summary: >
  130        A second d0wnp0ur server enters through CVE-2026-112615, a WebKit use-after-free fixed in iOS 26.7.2
  131        and 27.2, chained with the Brotli flaw CVE-2026-111497, Ohey reports in a post updated on 1 January. The
  132        first server's pages also route iOS 13 to 18.7.2 to older exploit kits, so scan those devices.
  133      fields: [actions, body, cves, entities, evidence, headline, references, sources, sourcing_note, summary, title, verification]
  134  migrated_from: null
  135  ---
  136  
  137  Attackers put a public iOS 27 Safari exploit (CVE-2026-132519) on live websites about 14 hours after it was published on 27 December. A script on other sites pulls the kit, which picks a path by iOS version and runs the exploit and tries to read and upload files on 27.0, 27.0.1, 27.2 and 27.2.1. It relies on CVE-2026-113897 to read files outside Safari's sandbox ([iVerify, 2026-12-31](https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit)). Apple fixed CVE-2026-132519 in iOS and iPadOS 27.3 ([Apple, 2026-12-14](https://support.apple.com/en-us/150141)). It fixed CVE-2026-113897 in 27.2 ([CVE record, 2026-10-26](https://www.cve.org/CVERecord?id=CVE-2026-113897)).
  138  
  139  Versions of the code have tried to take Safari cookies and history, keychain items, clipboard content and screen recordings. It is unreliable (a harmless system file was uploaded in 3 of 21 attempts on a virtual iOS 27.0.1 device), and iVerify has seen no theft from any device, though a slightly modified version read Safari cookies in its tests ([iVerify, 2026-12-31](https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit)), with high reliability according to Report URI ([Report URI, 2026-12-31](https://blog.report-uri.com/discovering-d0wnp0ur-a-new-ios-27-exploit-kit-in-the-wild/)). The attackers had changed it at least 449 times by 30 December and reused a loader seen on a DarkSword site ([iVerify, 2026-12-31](https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit)).
  140  
  141  Ohey reports a second, separately run server that enters through CVE-2026-112615, a WebKit use-after-free chained with the Brotli flaw CVE-2026-111497, whose own bugs leave automated Keychain, photo and app-container theft inert. Pages infected with the first server's loader also send iOS 13 to 17.2.x to Coruna and iOS 18.0 to 18.7.2 to DarkSword or GhostWave ([Ohey, 2026-12-31](https://ohey.ca/research/ios-27-exploits-coming-for-2027/)).
  142  
  143  **Exposure:** iPhones and iPads below 27.3, iOS 26 included, except older iPads on iPadOS 26.7.4 or later ([Report URI, 2026-12-31](https://blog.report-uri.com/discovering-d0wnp0ur-a-new-ios-27-exploit-kit-in-the-wild/)). iVerify asks for 27.3.1 or later, while CVE-2026-132519, the first server's entry flaw, is fixed in 27.3. Kit pages were seen on a few sites, some possibly compromised ([iVerify, 2026-12-31](https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit)). Updating does not show whether a device was compromised before ([Report URI, 2026-12-31](https://blog.report-uri.com/discovering-d0wnp0ur-a-new-ios-27-exploit-kit-in-the-wild/)).
  144  
  145  **Detection:**
  146  
  147  - Your public websites: collect Content Security Policy violation reports and investigate any new script or frame you did not add; the first sign here was an unexpected JavaScript dependency ([iVerify, 2026-12-31](https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit); [Report URI, 2026-12-31](https://blog.report-uri.com/discovering-d0wnp0ur-a-new-ios-27-exploit-kit-in-the-wild/)).
  148  - Your users' web traffic: search stored web content for the file hashes and the CVE-2026-132519 detection rule iVerify publishes; the rule does not match encrypted code ([iVerify, 2026-12-31](https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit)).
  149  
  150  **Defender takeaway:** stolen session cookies survive a new password and 2FA, and iVerify advises Lockdown Mode for higher-risk users ([iVerify, 2026-12-31](https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit)).
  151  
  152  ## Update — 2027-01-02T04:32:33Z
  153  
  154  A second d0wnp0ur server enters through CVE-2026-112615, a WebKit use-after-free fixed in iOS 26.7.2 and 27.2, chained with the Brotli flaw CVE-2026-111497, Ohey reports in a post updated on 1 January ([Ohey, 2026-12-31](https://ohey.ca/research/ios-27-exploits-coming-for-2027/); [Apple, 2026-10-26](https://support.apple.com/en-us/149227); [Apple, 2026-10-26](https://support.apple.com/en-us/149230)). Apple fixed the Brotli flaw in iOS 26.7.3 and 27.2.1 ([Apple, 2026-11-09](https://support.apple.com/en-us/149716); [Apple, 2026-11-09](https://support.apple.com/en-us/149715)). The first server's infected pages also send iOS 13 to 17.2.x to Coruna and iOS 18.0 to 18.7.2 to DarkSword or GhostWave, so scan older iPhones that opened them ([Ohey, 2026-12-31](https://ohey.ca/research/ios-27-exploits-coming-for-2027/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 4e010b28e2d99ffe84b37d56b59bb91a444a8f77: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: threat
title: "d0wnp0ur: exploit kit on websites attacks unpatched [-iOS 27-]{+iPhones through+} Safari [-with CVE-2026-132519, within a day of the public exploit"-]{+flaws CVE-2026-132519 and CVE-2026-112615"+}
headline: "d0wnp0ur exploit kit hits unpatched [-iOS 27-]{+iPhones+} through [-websites; move-]{+websites, old iOS too; update+} iPhones and iPads [-to 27.3.1 or later"-]{+now"+}
@@ -7,2 +7,3 @@ summary: >
  [-An-]{+The d0wnp0ur+} exploit kit[-that iVerify and Report URI call d0wnp0ur-] attacks unpatched iPhones[-on iOS 27-] through [-websites,-]
[-  using-]{+websites. Ohey reports+} a [-public Safari exploit. Update iPhones-]{+second+}
{+  server using CVE-2026-112615,+} and [-iPads-]{+the first routing older iOS to Coruna or DarkSword. Update+} to 27.3.1 or [-later.-]{+later; hardware that cannot run+}
{+  27 to its latest release (iPads: 26.7.4).+}
@@ -10 +11 @@ discovered_at: "2027-01-01T04:34:00Z"
updated_at: [-null-]{+"2027-01-02T04:32:33Z"+}
@@ -18 +19 @@ sectors: []
entities: ["tool:d0wnp0ur", [-"tool:darksword"]-]{+"tool:darksword", "tool:coruna"]+}
@@ -39,0 +41,18 @@ cves:
  {+- id: CVE-2026-112615+}
{+    cvss: null+}
{+    cvss_version: null+}
{+    type: memory-corruption+}
{+    vector: user-interaction+}
{+    auth: pre-auth+}
{+    status: [exploited, patch-available]+}
{+    affected: "iOS and iPadOS before 26.7.2; iOS and iPadOS 27 before 27.2"+}
{+    fixed: "iOS and iPadOS 26.7.2 and 27.2"+}
{+  - id: CVE-2026-111497+}
{+    cvss: null+}
{+    cvss_version: null+}
{+    type: memory-corruption+}
{+    vector: user-interaction+}
{+    auth: pre-auth+}
{+    status: [exploited, patch-available]+}
{+    affected: "iOS and iPadOS before 26.7.3; iOS and iPadOS 27 before 27.2.1 (Brotli decoder)"+}
{+    fixed: "iOS and iPadOS 26.7.3 and 27.2.1"+}
@@ -56,0 +76,21 @@ sources:
  {+- url: "https://ohey.ca/research/ios-27-exploits-coming-for-2027/"+}
{+    publisher: "Ohey"+}
{+    date: "2026-12-31"+}
{+    role: corroborating+}
{+  - url: "https://support.apple.com/en-us/149715"+}
{+    publisher: "Apple"+}
{+    date: "2026-11-09"+}
{+    role: corroborating+}
{+  - url: "https://support.apple.com/en-us/149227"+}
{+    publisher: "Apple"+}
{+    date: "2026-10-26"+}
{+    role: corroborating+}
{+  - url: "https://support.apple.com/en-us/149230"+}
{+    publisher: "Apple"+}
{+    date: "2026-10-26"+}
{+    role: corroborating+}
{+  - url: "https://support.apple.com/en-us/149716"+}
{+    publisher: "Apple"+}
{+    date: "2026-11-09"+}
{+    role: corroborating+}

@@ -65,2 +105,5 @@ evidence:
  {+- quote: "a Chinese-language Server #2 reusing up to 100% of the same runtime over `CVE-2026-112615`"+}
{+    publisher: "Ohey"+}
{+    source_url: "https://ohey.ca/research/ios-27-exploits-coming-for-2027/"+}
verification: [-single-source-]{+multi-source+}
sourcing_note: "iVerify and Report URI publish one joint [-investigation."-]{+investigation; the second server and the older-iOS routing rest on Ohey alone."+}
@@ -68 +111 @@ confidence: high
references: ["2026-12-31/darksword-and-coruna-iphone-exploit-code-planted-on-more", [-"2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits"]-]{+"2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits", "2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo", "2026-11-05/apt29-watering-hole-ios-android-n-day-chains-kev"]+}
@@ -77,3 +120,14 @@ actions:
… scan on any iPhone or iPad that was on iOS {+13 to 18.7.2 or+} 27.0 to 27.2.1 when it may have opened an affected page since [-28-]{+23+} December, updated since or not (if not yet, scan before …
  - "Update [-all iPhones-]{+every iPhone+} and [-iPads on iOS or iPadOS 27-]{+iPad+} below 27.3 to 27.3.1 or [-later today,-]{+later, and devices that cannot run 27 to their latest release (iPads: 26.7.4 or later),+} possibly exposed ones after their scan, personal phones with company data included, [-and restrict-]{+restricting+} their access until updated."
updates:
  [-[]-]{+- at: "2027-01-02T04:32:33Z"+}
{+    run_id: 2027-01-02T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: "A second server enters through another Safari flaw, CVE-2026-112615; the first server's infected pages also target iOS 13 to 18.7.2: scan those devices too."+}
{+    summary: >+}
{+      A second d0wnp0ur server enters through CVE-2026-112615, a WebKit use-after-free fixed in iOS 26.7.2+}
{+      and 27.2, chained with the Brotli flaw CVE-2026-111497, Ohey reports in a post updated on 1 January. The+}
{+      first server's pages also route iOS 13 to 18.7.2 to older exploit kits, so scan those devices.+}
{+    fields: [actions, body, cves, entities, evidence, headline, references, sources, sourcing_note, summary, title, verification]+}
@@ -87 +141,3 @@ Versions of the code have tried to take Safari cookies and history, keychain ite
{+Ohey reports a second, separately run server that enters through CVE-2026-112615, a … (57 words, whole in the current state above) … Coruna and iOS 18.0 to 18.7.2 to DarkSword or GhostWave ([Ohey, 2026-12-31](https://ohey.ca/research/ios-27-exploits-coming-for-2027/)).+}

**Exposure:** iPhones and iPads[-on iOS or iPadOS 27-] below [-27.3; iPadOS-]{+27.3, iOS+} 26 [-needs 26.7.4.-]{+included, except older iPads on iPadOS 26.7.4 or later ([Report URI, 2026-12-31](https://blog.report-uri.com/discovering-d0wnp0ur-a-new-ios-27-exploit-kit-in-the-wild/)).+} iVerify asks for 27.3.1 or later, while {+CVE-2026-132519,+} the [-flaw the kit enters by-]{+first server's entry flaw,+} is fixed in 27.3. Kit pages were seen on a …
@@ -94,0 +151,4 @@ Versions of the code have tried to take Safari cookies and history, keychain ite

{+## Update — 2027-01-02T04:32:33Z+}

{+A second d0wnp0ur server enters through CVE-2026-112615, a WebKit use-after-free fixed in … (82 words, whole in the current state above) … DarkSword or GhostWave, so scan older iPhones that opened them ([Ohey, 2026-12-31](https://ohey.ca/research/ios-27-exploits-coming-for-2027/)).+}

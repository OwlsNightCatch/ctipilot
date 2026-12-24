# review entries/2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup.md against 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87 for 2026-12-24T0355Z-intel: current state and every change whole; collapsed: sources 3/5, evidence 2/3, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-145459, Apple iOS and iPadOS 27.3.1: MobileBackup SQLite flaw may have been exploited in an extremely sophisticated targeted attack"
    5  headline: "Apple iOS and iPadOS 27.3.1 fixes CVE-2026-145459, possibly exploited against targeted individuals before iOS 27.3"
    6  summary: >
    7    Apple's iOS 27.3.1 and iPadOS 27.3.1 release of 2026-12-21 fixes CVE-2026-145459 in MobileBackup, where processing a crafted SQLite database may lead to arbitrary code execution. Apple says it is aware of a report that the issue may have been exploited in an extremely sophisticated attack against specific targeted individuals on versions of iOS before iOS 27.3, and credits Maddie Stone of OpenAI and Bill Marczak of The Citizen Lab. heise reports no iOS 26 build carrying the fix for iPhones, and it is unclear whether iOS 26 is affected. Update high-risk staff's iPhones and iPads first.
    8  discovered_at: "2026-12-22T04:32:40Z"
    9  updated_at: "2026-12-24T04:46:04Z"
   10  event_date: "2026-12-21"
   11  run_id: 2026-12-22T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, mobile, actively-exploited, patch-available]
   15  regions: [global]
   16  sectors: [public-sector]
   17  entities: []
   18  techniques: [T1203]
   19  affected_products: ["Apple iOS", "Apple iPadOS"]
   20  cves:
   21    - id: CVE-2026-145459
   22      cvss: null
   23      epss: null
   24      type: rce
   25      vector: user-interaction
   26      auth: pre-auth
   27      status: [exploited, patch-available, cisa-kev]
   28      affected: "iOS and iPadOS before 27.3.1 on iPhone 11 and later and the iPad models Apple lists"
   29      fixed: "iOS 27.3.1 and iPadOS 27.3.1; no iOS 26 build for iPhone carries the fix (heise), and whether iOS 26 is affected is unclear"
   30  sources:
        … 3 sources record(s) unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, lines 31-42
   43    - url: "https://www.heise.de/news/iOS-26-Offenbar-Ende-der-Sicherheitsupdates-Umzug-auf-iOS-27-noetig-11570625.html"
   44      publisher: "heise online"
   45      date: "2026-12-23"
   46      role: corroborating
   47    - url: "https://support.apple.com/en-us/150282"
   48      publisher: "Apple Product Security"
   49      date: "2026-12-21"
   50      role: corroborating
   51  closed_sources: []
   52  evidence:
   53    - quote: "It is unclear whether iOS 26 was also affected by the flaw or only iOS 27. (translated from German)"
   54      original: "Allerdings ist unklar, ob von dem Fehler auch iOS 26 betroffen war oder nur iOS 27."
   55      publisher: "heise online"
   56      source_url: "https://www.heise.de/news/iOS-26-Offenbar-Ende-der-Sicherheitsupdates-Umzug-auf-iOS-27-noetig-11570625.html"
        … 2 evidence record(s) unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, lines 57-62
   63  verification: single-source
   64  sourcing_note: >
   65    Apple's exploitation statement is hedged ("may have been") and names no actor, victim or technique, and CISA has since listed the flaw as exploited; The Hacker News adds an inference of its own, marked as such below. That no iOS 26 update carries the fix rests on heise and on Apple's iPadOS 26.7.5 notes, with no Apple statement that iOS 26 support has ended.
   66  confidence: medium
   67  references: []
   68  deep_dive: false
   69  deep_dive_category: null
   70  org_triage: null
   71  classification:
   72    reliability: A
   73    credibility: 2
   74  watchlist_hit: false
   75  actions:
   76    - "Roll iOS 27.3.1 and iPadOS 27.3.1 out ahead of the normal cycle, starting with the devices of staff likely to be individually targeted (executives, security, diplomatic and legal roles), check the MDM inventory for devices still below 27.3.1, and move iPhones held on iOS 26 to iOS 27.3.1, because no iOS 26 build carries the fix."
   77  updates:
   78  … 2026-12-23T04:21:04Z update internal: CISA lists CVE-2026-145459 in its Known Exploited Vulnerabilities catalog, which the CVE status now records.
   86    - at: "2026-12-24T04:46:04Z"
   87      run_id: 2026-12-24T0355Z-intel
   88      type: update
   89      summary: >
   90        heise reports that no iOS 26 build for iPhone carries the MobileBackup fix and that every device
   91        able to run iOS 26 can run iOS 27; whether iOS 26 is affected at all is unclear.
   92      fields: [actions, body, cves, evidence, sources, sourcing_note, summary]
   93  migrated_from: null
   94  ---
   95  Apple's iOS 27.3.1 and iPadOS 27.3.1 security document, released 2026-12-21, lists CVE-2026-145459 in MobileBackup: processing a maliciously crafted SQLite database may lead to arbitrary code execution, and the fix restricts the folders where SQLite databases are processed during backup ([Apple Product Security, 2026-12-21](https://support.apple.com/en-us/150281)). Apple says it "is aware of a report that this issue may have been exploited in an extremely sophisticated attack against specific targeted individuals on versions of iOS before iOS 27.3" and credits Maddie Stone of OpenAI and Bill Marczak of The Citizen Lab at the University of Toronto's Munk School ([Apple Product Security, 2026-12-21](https://support.apple.com/en-us/150281)).
   96  
   97  Apple discloses no specifics about the attacks. The Hacker News infers, from the Citizen Lab credit, that the flaw may have been exploited in mercenary spyware attacks on civil society members, which is the outlet's reading, not Apple's ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/apple-patches-iphone-zero-day.html)). The statement covers iOS before 27.3, so a device already on 27.3 is outside what Apple describes as exploited, yet it still carries the flaw until 27.3.1.
   98  
   99  **Exposure:** an iPhone 11 or later, iPad Pro 12.9-inch (4th generation and later), iPad Pro 11-inch (2nd generation and later), iPad Air (4th generation and later), iPad (9th generation and later) or iPad mini (6th generation and later) on iOS or iPadOS below 27.3.1, read from Settings, General, About or from the MDM inventory by OS version; Apple's document lists no fix for hardware outside that list, and the targeted-individual wording puts staff likely to be singled out first ([Apple Product Security, 2026-12-21](https://support.apple.com/en-us/150281)).
  100  
  101  **Detection:** Apple's document and The Hacker News give no indicators or attack details, so there is nothing to match in telemetry; the check available is each device's OS version from MDM inventory, and patching does not show whether a device was already compromised, so a suspected targeted individual's device goes to mobile forensic review.
  102  
  103  **Defender takeaway:** update to 27.3.1 now and ahead of the normal cycle for high-risk users, and move iPhones held on iOS 26 to it too, since no iOS 26 build carries the fix ([heise online, 2026-12-23](https://www.heise.de/news/iOS-26-Offenbar-Ende-der-Sicherheitsupdates-Umzug-auf-iOS-27-noetig-11570625.html)).
  104  
  105  ## Update — 2026-12-24T04:46:04Z
  106  
  107  heise reports that no iOS 26 build for iPhone carries the fix: iPhones on iOS 26 stop at 26.7.3 of early November, and iPadOS 26.7.5 for older iPads does not include it. It says it is unclear whether iOS 26 is affected at all, that Apple has confirmed no end of iOS 26 security updates in any support document, and that every device able to run iOS 26 can run iOS 27 ([heise online, 2026-12-23](https://www.heise.de/news/iOS-26-Offenbar-Ende-der-Sicherheitsupdates-Umzug-auf-iOS-27-noetig-11570625.html)). Apple's iPadOS 26.7.5 notes list one certificate-validation fix in BoringSSL ([Apple Product Security, 2026-12-21](https://support.apple.com/en-us/150282)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… Stone of OpenAI and Bill Marczak of The Citizen Lab. [-Apple gives-]{+heise reports+} no [-specifics;-]{+iOS 26 build carrying+} the [-Hacker News's reading as mercenary spyware-]{+fix for iPhones, and it is unclear whether iOS 26+} is [-its own inference.-]{+affected.+} Update high-risk staff's iPhones and iPads first.
@@ -9 +9 @@ discovered_at: "2026-12-22T04:32:40Z"
updated_at: [-null-]{+"2026-12-24T04:46:04Z"+}
@@ -29 +29 @@ cves:
    fixed: "iOS 27.3.1 and iPadOS [-27.3.1"-]{+27.3.1; no iOS 26 build for iPhone carries the fix (heise), and whether iOS 26 is affected is unclear"+}
@@ -42,0 +43,8 @@ sources:
  {+- url: "https://www.heise.de/news/iOS-26-Offenbar-Ende-der-Sicherheitsupdates-Umzug-auf-iOS-27-noetig-11570625.html"+}
{+    publisher: "heise online"+}
{+    date: "2026-12-23"+}
{+    role: corroborating+}
{+  - url: "https://support.apple.com/en-us/150282"+}
{+    publisher: "Apple Product Security"+}
{+    date: "2026-12-21"+}
{+    role: corroborating+}
@@ -44,0 +53,4 @@ evidence:
  {+- quote: "It is unclear whether iOS 26 was also affected by the flaw or only iOS 27. (translated from German)"+}
{+    original: "Allerdings ist unklar, ob von dem Fehler auch iOS 26 betroffen war oder nur iOS 27."+}
{+    publisher: "heise online"+}
{+    source_url: "https://www.heise.de/news/iOS-26-Offenbar-Ende-der-Sicherheitsupdates-Umzug-auf-iOS-27-noetig-11570625.html"+}
@@ -53 +65 @@ sourcing_note: >
  Apple's exploitation statement is hedged ("may have been") and {+names no actor, victim or technique, and+} CISA has since listed the flaw [-in its Known Exploited Vulnerabilities catalogue; Apple names no actor, victim or technique.-]{+as exploited;+} The Hacker News[-relays Apple's document and-] adds an inference of its own,[-which is-] marked as such below. {+That no iOS 26 update carries the fix rests on heise and on Apple's iPadOS 26.7.5 notes, with no Apple statement that iOS 26 support has ended.+}
@@ -64 +76 @@ actions:
… to be individually targeted (executives, security, diplomatic and legal roles),[-and-] check the MDM inventory for devices still below [-27.3.1."-]{+27.3.1, and move iPhones held on iOS 26 to iOS 27.3.1, because no iOS 26 build carries the fix."+}
@@ -73,0 +86,7 @@ updates:
  {+- at: "2026-12-24T04:46:04Z"+}
{+    run_id: 2026-12-24T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      heise reports that no iOS 26 build for iPhone carries the MobileBackup fix and that every device+}
{+      able to run iOS 26 can run iOS 27; whether iOS 26 is affected at all is unclear.+}
{+    fields: [actions, body, cves, evidence, sources, sourcing_note, summary]+}
@@ -84 +103,5 @@ Apple discloses no specifics about the attacks. The Hacker News infers, from the
… 27.3.1 now and ahead of the normal cycle for high-risk [-users.-]{+users, and move iPhones held on iOS 26 to it too, since no iOS 26 build carries the fix ([heise online, 2026-12-23](https://www.heise.de/news/iOS-26-Offenbar-Ende-der-Sicherheitsupdates-Umzug-auf-iOS-27-noetig-11570625.html)).+}

{+## Update — 2026-12-24T04:46:04Z+}

{+heise reports that no iOS 26 build for iPhone carries the fix: … (89 words, whole in the current state above) … 26.7.5 notes list one certificate-validation fix in BoringSSL ([Apple Product Security, 2026-12-21](https://support.apple.com/en-us/150282)).+}

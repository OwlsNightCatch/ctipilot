# review entries/2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup.md against adcdeb6cef262eae102234c20298d2624c0c14fc for 2026-12-23T0355Z-intel: current state and every change whole; collapsed: sources 2/3, evidence 1/2, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-145459, Apple iOS and iPadOS 27.3.1: MobileBackup SQLite flaw may have been exploited in an extremely sophisticated targeted attack"
    5  headline: "Apple iOS and iPadOS 27.3.1 fixes CVE-2026-145459, possibly exploited against targeted individuals before iOS 27.3"
    6  summary: >
    7    Apple's iOS 27.3.1 and iPadOS 27.3.1 release of 2026-12-21 fixes CVE-2026-145459 in MobileBackup, where processing a crafted SQLite database may lead to arbitrary code execution. Apple says it is aware of a report that the issue may have been exploited in an extremely sophisticated attack against specific targeted individuals on versions of iOS before iOS 27.3, and credits Maddie Stone of OpenAI and Bill Marczak of The Citizen Lab. Apple gives no specifics; the Hacker News's reading as mercenary spyware is its own inference. Update high-risk staff's iPhones and iPads first.
    8  discovered_at: "2026-12-22T04:32:40Z"
    9  updated_at: null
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
   29      fixed: "iOS 27.3.1 and iPadOS 27.3.1"
   30  sources:
        … 2 sources record(s) unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, lines 31-38
   39    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   40      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   41      date: "2026-12-22"
   42      role: corroborating
   43  closed_sources: []
   44  evidence:
        … 1 evidence record(s) unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, lines 45-47
   48    - quote: "Apple iOS and iPadOS SQL Injection Vulnerability"
   49      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   50      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   51  verification: single-source
   52  sourcing_note: >
   53    Apple's exploitation statement is hedged ("may have been") and CISA has since listed the flaw in its Known Exploited Vulnerabilities catalogue; Apple names no actor, victim or technique. The Hacker News relays Apple's document and adds an inference of its own, which is marked as such below.
   54  confidence: medium
   55  references: []
   56  deep_dive: false
   57  deep_dive_category: null
   58  org_triage: null
   59  classification:
   60    reliability: A
   61    credibility: 2
   62  watchlist_hit: false
   63  actions:
   64    - "Roll iOS 27.3.1 and iPadOS 27.3.1 out ahead of the normal cycle, starting with the devices of staff likely to be individually targeted (executives, security, diplomatic and legal roles), and check the MDM inventory for devices still below 27.3.1."
   65  updates:
   66    - at: "2026-12-23T04:21:04Z"
   67      run_id: 2026-12-23T0355Z-intel
   68      type: update
   69      internal: true
   70      summary: >
   71        CISA lists CVE-2026-145459 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   72        records.
   73      fields: [cves, evidence, sources, sourcing_note]
   74  migrated_from: null
   75  ---
   76  Apple's iOS 27.3.1 and iPadOS 27.3.1 security document, released 2026-12-21, lists CVE-2026-145459 in MobileBackup: processing a maliciously crafted SQLite database may lead to arbitrary code execution, and the fix restricts the folders where SQLite databases are processed during backup ([Apple Product Security, 2026-12-21](https://support.apple.com/en-us/150281)). Apple says it "is aware of a report that this issue may have been exploited in an extremely sophisticated attack against specific targeted individuals on versions of iOS before iOS 27.3" and credits Maddie Stone of OpenAI and Bill Marczak of The Citizen Lab at the University of Toronto's Munk School ([Apple Product Security, 2026-12-21](https://support.apple.com/en-us/150281)).
   77  
   78  Apple discloses no specifics about the attacks. The Hacker News infers, from the Citizen Lab credit, that the flaw may have been exploited in mercenary spyware attacks on civil society members, which is the outlet's reading, not Apple's ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/apple-patches-iphone-zero-day.html)). The statement covers iOS before 27.3, so a device already on 27.3 is outside what Apple describes as exploited, yet it still carries the flaw until 27.3.1.
   79  
   80  **Exposure:** an iPhone 11 or later, iPad Pro 12.9-inch (4th generation and later), iPad Pro 11-inch (2nd generation and later), iPad Air (4th generation and later), iPad (9th generation and later) or iPad mini (6th generation and later) on iOS or iPadOS below 27.3.1, read from Settings, General, About or from the MDM inventory by OS version; Apple's document lists no fix for hardware outside that list, and the targeted-individual wording puts staff likely to be singled out first ([Apple Product Security, 2026-12-21](https://support.apple.com/en-us/150281)).
   81  
   82  **Detection:** Apple's document and The Hacker News give no indicators or attack details, so there is nothing to match in telemetry; the check available is each device's OS version from MDM inventory, and patching does not show whether a device was already compromised, so a suspected targeted individual's device goes to mobile forensic review.
   83  
   84  **Defender takeaway:** update to 27.3.1 now and ahead of the normal cycle for high-risk users.

## This fire's changes, word by word (git diff -U0 --word-diff=plain adcdeb6cef262eae102234c20298d2624c0c14fc: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -27 +27 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -38,0 +39,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-12-22"+}
{+    role: corroborating+}
@@ -43,0 +48,3 @@ evidence:
  {+- quote: "Apple iOS and iPadOS SQL Injection Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -46 +53 @@ sourcing_note: >
  [-The-]{+Apple's+} exploitation statement is[-Apple's alone and is-] hedged ("may have [-been");-]{+been") and CISA has since listed the flaw in its Known Exploited Vulnerabilities catalogue;+} Apple names no actor, victim or technique. The Hacker News …
@@ -58 +65,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-23T04:21:04Z"+}
{+    run_id: 2026-12-23T0355Z-intel+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-145459 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records.+}
{+    fields: [cves, evidence, sources, sourcing_note]+}

# review entries/2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 2/2, evidence 1/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-86934, Claris FileMaker Server: Web Publishing Engine authorization bypass, in CISA KEV, fixed in 26.0.3 (CVSS 3.1 9.1)"
    5  headline: "FileMaker Server CVE-2026-86934: a request header bypasses the disabled XML publishing setting, exploited, in CISA KEV"
    6  summary: >
    7    CISA added Claris FileMaker Server CVE-2026-86934 to its Known Exploited Vulnerabilities catalog on 2026-12-16, and ENISA's record marks it exploited. The CNA text says a request carrying an extended privilege header bypassed the disabled Custom Web Publishing with XML setting and reached the XML Web Publishing interface in the Web Publishing Engine (CVSS 3.1 9.1). FileMaker Server 26.0.3 addresses it.
    8  discovered_at: "2026-12-18T04:31:47Z"
    9  updated_at: "2026-12-20T15:50:14Z"
   10  event_date: "2026-12-16"
   11  run_id: 2026-12-18T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, auth-bypass, pre-auth, actively-exploited, cisa-kev, patch-available]
   15  regions: [global]
   16  sectors: []
   17  entities: ["product:claris-filemaker-server"]
   18  techniques: [T1190]
   19  affected_products: ["Claris FileMaker Server"]
   20  cves:
   21    - id: CVE-2026-86934
   22      cvss: "9.1"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, cisa-kev, patch-available]
   28      affected: "Claris FileMaker Server below 26.0.3, as the EUVD record lists it"
   29      fixed: "26.0.3"
   30  sources:
        … 2 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 31-38
   39  closed_sources: []
   40  evidence:
   41    - quote: "An authorization bypass vulnerability in the FileMaker Server Web Publishing Engine allowed requests containing an extended privilege header to bypass the disabled Custom Web Publishing with XML setting and access the XML Web Publishing interface."
   42      publisher: "ENISA EUVD"
   43      source_url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431"
        … 1 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 44-46
   47  verification: multi-source
   48  sourcing_note: >
   49    Both sources restate the CNA's description, and neither says who exploited the flaw, against whom or how; the exploited-since date is ENISA's (record updated 2026-12-17) and names no source. Claris's own answer page, which the KEV row links, could not be read, so any mitigation it gives besides the fixed release is unconfirmed.
   50  confidence: medium
   51  references: []
   52  deep_dive: false
   53  deep_dive_category: null
   54  org_triage: null
   55  classification:
   56    reliability: A
   57    credibility: 2
   58  watchlist_hit: false
   59  actions:
   60    - "Upgrade every FileMaker Server below 26.0.3 to 26.0.3 and review Web Publishing Engine access logs as far back as they go for requests to the XML Web Publishing interface, including on servers where Custom Web Publishing with XML is disabled."
   61  updates:
   62    - at: "2026-12-20T15:50:14Z"
   63      run_id: 2026-12-20T1406Z-audit
   64      type: update
   65      summary: >
   66        ENISA's record dates the exploitation from 2026-12-16 instead of the 2026-11-23 it gave two days
   67        earlier, and neither ENISA nor CISA gives a stable first-exploitation date, so the log review
   68        reaches as far back as the logs go.
   69      fields: [actions, body, evidence, summary]
   70  migrated_from: null
   71  ---
   72  
   73  CISA added Claris FileMaker Server CVE-2026-86934 to its Known Exploited Vulnerabilities catalogue on 2026-12-16 and describes an authorization bypass that could allow a request containing an extended privilege header to bypass the disabled Custom Web Publishing with XML setting and access the XML Web Publishing interface ([CISA KEV catalogue, 2026-12-16](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). ENISA's record for the flaw, assigned by Apple as CNA, scores it CVSS 3.1 9.1 and marks it exploited ([ENISA EUVD, 2026-09-23](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431)).
   74  
   75  The CNA text locates the flaw in the FileMaker Server Web Publishing Engine and says FileMaker Server 26.0.3 addresses it; the record lists Claris FileMaker Server below 26.0.3 as affected ([ENISA EUVD, 2026-09-23](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431)). Neither source names an actor, a victim or what the requests were used to do.
   76  
   77  **Exposure:** a FileMaker Server below 26.0.3 whose Web Publishing Engine an attacker can reach ([ENISA EUVD, 2026-09-23](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431)); CISA says a request containing an extended privilege header could bypass the disabled Custom Web Publishing with XML setting and reach the XML Web Publishing interface ([CISA KEV catalogue, 2026-12-16](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). The sources do not say whether the interface is off by default.
   78  
   79  **Detection:** web access logs of the Web Publishing Engine for requests to the XML Web Publishing interface on a server where Custom Web Publishing with XML is disabled, and for requests that carry an extended privilege header; this follows from the described mechanism, since neither cited page describes the exploitation. Patching does not show whether earlier requests succeeded, so read those logs as far back as they go.
   80  
   81  **Defender takeaway:** upgrade FileMaker Server to 26.0.3 ([ENISA EUVD, 2026-09-23](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431)), and check the Web Publishing Engine logs as above. Neither cited page names a mitigation other than the fixed release.
   82  
   83  ## Update — 2026-12-20T15:50:14Z
   84  
   85  ENISA's record now marks the flaw exploited since 2026-12-16, the day CISA listed it, and no longer carries its earlier exploited-since date, so neither source offers a stable first date of exploitation and the Web Publishing Engine logs are best read as far back as they go ([ENISA EUVD, 2026-09-23](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… to its Known Exploited Vulnerabilities catalog on 2026-12-16, and ENISA's [-record, updated 2026-12-17,-]{+record+} marks it [-exploited since 2026-11-23.-]{+exploited.+} The CNA text says a request carrying an extended privilege …
@@ -9 +9 @@ discovered_at: "2026-12-18T04:31:47Z"
updated_at: [-null-]{+"2026-12-20T15:50:14Z"+}
@@ -41 +41 @@ evidence:
  - quote: [-"Exploited since Nov 23, 2026"-]{+"An authorization bypass vulnerability in the FileMaker Server Web Publishing Engine allowed requests containing an extended privilege header to bypass the disabled Custom Web Publishing with XML setting and access the XML Web Publishing interface."+}
@@ -60,2 +60,10 @@ actions:
… 26.0.3 to 26.0.3 and review Web Publishing Engine access logs {+as far+} back [-to 2026-11-23-]{+as they go+} for requests to the XML Web Publishing interface, including on …
updates:
  [-[]-]{+- at: "2026-12-20T15:50:14Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      ENISA's record dates the exploitation from 2026-12-16 instead of the 2026-11-23 it gave two days+}
{+      earlier, and neither ENISA nor CISA gives a stable first-exploitation date, so the log review+}
{+      reaches as far back as the logs go.+}
{+    fields: [actions, body, evidence, summary]+}
@@ -65 +73 @@ migrated_from: null
… assigned by Apple as CNA, scores it CVSS 3.1 9.1 [-and, in a record updated 2026-12-17,-]{+and+} marks it exploited[-since 2026-11-23-] ([ENISA EUVD, 2026-09-23](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431)).
@@ -71 +79 @@ The CNA text locates the flaw in the FileMaker Server Web Publishing Engine and
… not show whether earlier requests succeeded, so read those logs {+as far+} back [-to the 2026-11-23 exploited-since date.-]{+as they go.+}
@@ -73,0 +82,4 @@ The CNA text locates the flaw in the FileMaker Server Web Publishing Engine and

{+## Update — 2026-12-20T15:50:14Z+}

{+ENISA's record now marks the flaw exploited since 2026-12-16, the day CISA … (50 words, whole in the current state above) … are best read as far back as they go ([ENISA EUVD, 2026-09-23](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-85431)).+}

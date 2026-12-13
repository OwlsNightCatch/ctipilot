# review entries/2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 5/6, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-21606 and CVE-2026-21607, Jira Software and Service Management Data Center: unauthenticated path-traversal file read, PoC, probing (CVSS 4.0 8.7)"
    5  headline: "Jira Data Center 10.3.26 and 11.3.12: unauthenticated file read has a public PoC and reported probing"
    6  summary: >
    7    Atlassian fixed two unauthenticated path-traversal flaws, CVE-2026-21606 and CVE-2026-21607 (CVSS 4.0 8.7 each), in Jira Software Data Center builds 10.3.26 and 11.3.12, with fixes in 10.3.27 and 11.3.13 (Atlassian's tickets were opened 2026-11-12 and resolved 2026-11-17), and its bulletin lists both for Jira Service Management Data Center as well. The Canadian Cyber Centre noted on 2026-12-07 open-source reports of exploitation attempts, Belgium's CCB warned on 2026-12-09, for CVE-2026-21606 only, that a public proof of concept exists and no exploitation was confirmed, and a news report relaying Shadowserver says its honeypots see exploit attempts.
    8  discovered_at: "2026-12-12T04:25:10Z"
    9  updated_at: null
   10  event_date: "2026-12-07"
   11  run_id: 2026-12-12T0356Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, pre-auth, path-traversal, info-disclosure, poc-public, patch-available]
   15  regions: [global]
   16  sectors: [technology, public-sector]
   17  entities: [product:atlassian-jira-software-data-center, product:atlassian-jira-service-management-data-center]
   18  techniques: [T1190, T1005]
   19  affected_products: ["Atlassian Jira Software Data Center", "Atlassian Jira Service Management Data Center"]
   20  cves:
   21    - id: CVE-2026-21606
   22      cvss: "8.7"
   23      epss: null
   24      type: path-traversal
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [poc-public, patch-available]
   28      affected: "Jira Software Data Center 10.3.26 and 11.3.12; Atlassian's bulletin also lists Jira Service Management Data Center (JSDSERVER-16937), with builds given only at product level: 10.3.0 to 10.3.26 and 11.3.0 to 11.3.12 among its affected ranges"
   29      fixed: "10.3.27, 11.3.13"
   30    - id: CVE-2026-21607
   31      cvss: "8.7"
   32      epss: null
   33      type: path-traversal
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [patch-available]
   37      affected: "Jira Software Data Center 10.3.26 and 11.3.12; Atlassian's bulletin also lists Jira Service Management Data Center (JSDSERVER-16938), with builds given only at product level: 10.3.0 to 10.3.26 and 11.3.0 to 11.3.12 among its affected ranges"
   38      fixed: "10.3.27, 11.3.13"
   39  sources:
        … 2 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 40-47
   48    - url: "https://confluence.atlassian.com/security/security-bulletin-november-17-2026-1874690748.html"
   49      publisher: "Atlassian"
   50      date: "2026-11-17"
   51      role: corroborating
        … 3 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 52-63
   64  closed_sources: []
   65  evidence: []
   66  verification: multi-source
   67  sourcing_note: "Atlassian's tickets own the versions, scores and fixes. The Canadian Cyber Centre cites unnamed open-source reporting of exploit attempts and the news site relays one observer (Shadowserver), while the CCB says no exploitation in the wild was confirmed."
   68  confidence: medium
   69  references: []
   70  deep_dive: false
   71  deep_dive_category: null
   72  org_triage: null
   73  classification:
   74    reliability: A
   75    credibility: 2
   76  watchlist_hit: false
   77  actions:
   78    - "Upgrade any Jira Software Data Center on 10.3.26 or 11.3.12 to 10.3.27 or 11.3.13 or later, and upgrade Jira Service Management Data Center to 10.3.27 or 11.3.13, the fixed builds Atlassian's bulletin gives for that product."
   79  updates:
   80    - at: "2026-12-13T15:24:24Z"
   81      run_id: 2026-12-13T1406Z-audit
   82      type: correction
   83      summary: >
   84        Atlassian's security bulletin lists CVE-2026-21606 and CVE-2026-21607 for Jira Service Management
   85        Data Center as well as Jira Software Data Center (JSDSERVER-16937 and JSDSERVER-16938, same score),
   86        with builds given only at product level, for all of the product's CVEs together: affected ranges
   87        including 10.3.0 to 10.3.26 and 11.3.0 to 11.3.12, fixed in 10.3.27 and 11.3.13.
   88      fields: [actions, affected_products, body, cves, entities, sources, summary, title]
   89  migrated_from: null
   90  ---
   91  
   92  Atlassian says CVE-2026-21606 was introduced in Jira Software Data Center 10.3.26 and 11.3.12, scores it CVSS 4.0 8.7 and says it lets an unauthenticated attacker disclose protected resources outside declared resource directories; the fix is a release at or above 10.3.27 or 11.3.13 ([Atlassian, 2026-11-12](https://jira.atlassian.com/browse/JSWSERVER-27106)). CVE-2026-21607 has the same affected versions and score and lets an unauthenticated attacker disclose protected web application files outside the intended resource location ([Atlassian, 2026-11-12](https://jira.atlassian.com/browse/JSWSERVER-27107)). Atlassian's security bulletin lists both CVEs for Jira Service Management Data Center as well, as JSDSERVER-16937 and JSDSERVER-16938 with the same score ([Atlassian, 2026-11-17](https://confluence.atlassian.com/security/security-bulletin-november-17-2026-1874690748.html)). Belgium's CCB, whose 2026-12-09 warning covers CVE-2026-21606 only, says successful exploitation could give an unauthenticated remote attacker access to protected files within the Jira web application directory, including WEB-INF configuration files, that a public proof of concept is available, and that no exploitation in the wild has been confirmed ([CCB, 2026-12-09](https://ccb.belgium.be/advisories/warning-path-traversal-vulnerability-atlassian-jira-software-data-center-patch)). The CCB ties the flaw to a request filter that Jira's bundled Issue Collector plugin registers for legacy jQuery resource URLs under the download path ([CCB, 2026-12-09](https://ccb.belgium.be/advisories/warning-path-traversal-vulnerability-atlassian-jira-software-data-center-patch)), and Daily Security Review says a double URL-decode in that filter lets traversal sequences escape the web root ([Daily Security Review, 2026-12-08](https://dailysecurityreview.com/resources/jira-data-center-flaws-cve-2026-21606-cve-2026-21607-attacked/)). The Canadian Cyber Centre's update of 2026-12-07 says open-source reporting indicates exploitation attempts are being observed for both CVEs ([Canadian Cyber Centre, 2026-11-17](https://cyber.gc.ca/en/alerts-advisories/atlassian-security-advisory-av26-1166)). Daily Security Review, relaying Shadowserver, reports that Shadowserver sees exploit attempts on its honeypots and that a public Nuclei template exists for CVE-2026-21606 ([Daily Security Review, 2026-12-08](https://dailysecurityreview.com/resources/jira-data-center-flaws-cve-2026-21606-cve-2026-21607-attacked/)).
   93  
   94  **Exposure:** Jira Software Data Center on 10.3.26 or 11.3.12, and Jira Service Management Data Center, whose bulletin row gives builds only at product level, with 10.3.0 to 10.3.26 and 11.3.0 to 11.3.12 among its affected ranges ([Atlassian, 2026-11-17](https://confluence.atlassian.com/security/security-bulletin-november-17-2026-1874690748.html)), reachable by unauthenticated clients; the CCB lists those two builds as affected. The Canadian Cyber Centre words the range as versions prior to 10.3.27 and 11.3.13 ([Canadian Cyber Centre, 2026-11-17](https://cyber.gc.ca/en/alerts-advisories/atlassian-security-advisory-av26-1166)), and Atlassian's tickets give the introduced builds, so check any older build against them. The flaw sits in the bundled Issue Collector plugin's filter. Read the version in the Jira administration console.
   95  
   96  **Detection:** Web access logs of the Jira front end for requests to the legacy jQuery resource URLs under the download path (the Issue Collector filter) that carry single or double-encoded traversal sequences, from addresses outside the user base, and any successful response for a path under the web application directory such as a WEB-INF file. Where such reads are found, treat the credentials and settings in the files they reached as exposed.
   97  
   98  **Defender takeaway:** Upgrade the two affected builds to 10.3.27 or 11.3.13; Atlassian's Jira Software tickets limit the flaw to those builds, so an inventory check settles the question quickly. Upgrade Jira Service Management Data Center to 10.3.27 or 11.3.13, the fixed builds of its bulletin row ([Atlassian, 2026-11-17](https://confluence.atlassian.com/security/security-bulletin-november-17-2026-1874690748.html)), and check a publicly reachable instance for such reads.
   99  
  100  ## Correction — 2026-12-13T15:24:24Z
  101  
  102  Atlassian's security bulletin lists CVE-2026-21606 and CVE-2026-21607 under Jira Service Management Data Center too, as JSDSERVER-16937 and JSDSERVER-16938, "Path Traversal (Arbitrary Read/Write) in Jira Service Management Data Center", each scored 8.7 ([Atlassian, 2026-11-17](https://confluence.atlassian.com/security/security-bulletin-november-17-2026-1874690748.html)). For that product the bulletin gives builds only at product level, for all of its CVEs together: affected ranges including 10.3.0 to 10.3.26 and 11.3.0 to 11.3.12, fixed in 10.3.27 and 11.3.13 ([Atlassian, 2026-11-17](https://confluence.atlassian.com/security/security-bulletin-november-17-2026-1874690748.html)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4 +4 @@ kind: vulnerability
title: "CVE-2026-21606 and CVE-2026-21607, Jira Software {+and Service Management+} Data Center: unauthenticated path-traversal file read, [-public PoC and-]{+PoC,+} probing[-reported-] (CVSS 4.0 8.7)"
@@ -7 +7 @@ summary: >
… 10.3.27 and 11.3.13 (Atlassian's tickets were opened 2026-11-12 and resolved [-2026-11-17).-]{+2026-11-17), and its bulletin lists both for Jira Service Management Data Center as well.+} The Canadian Cyber Centre noted on 2026-12-07 open-source reports of …
@@ -17 +17 @@ sectors: [technology, public-sector]
entities: [-[product:atlassian-jira-software-data-center]-]{+[product:atlassian-jira-software-data-center, product:atlassian-jira-service-management-data-center]+}
@@ -19 +19 @@ techniques: [T1190, T1005]
affected_products: ["Atlassian Jira Software Data {+Center", "Atlassian Jira Service Management Data+} Center"]
@@ -28 +28 @@ cves:
    affected: [-"10.3.26-]{+"Jira Software Data Center 10.3.26+} and [-11.3.12"-]{+11.3.12; Atlassian's bulletin also lists Jira Service Management Data Center (JSDSERVER-16937), with builds given only at product level: 10.3.0 to 10.3.26 and 11.3.0 to 11.3.12 among its affected ranges"+}
@@ -37 +37 @@ cves:
    affected: [-"10.3.26-]{+"Jira Software Data Center 10.3.26+} and [-11.3.12"-]{+11.3.12; Atlassian's bulletin also lists Jira Service Management Data Center (JSDSERVER-16938), with builds given only at product level: 10.3.0 to 10.3.26 and 11.3.0 to 11.3.12 among its affected ranges"+}
@@ -47,0 +48,4 @@ sources:
  {+- url: "https://confluence.atlassian.com/security/security-bulletin-november-17-2026-1874690748.html"+}
{+    publisher: "Atlassian"+}
{+    date: "2026-11-17"+}
{+    role: corroborating+}
@@ -74,2 +78,11 @@ actions:
… Center on 10.3.26 or 11.3.12 to 10.3.27 or 11.3.13 or [-later."-]{+later, and upgrade Jira Service Management Data Center to 10.3.27 or 11.3.13, the fixed builds Atlassian's bulletin gives for that product."+}
updates:
  [-[]-]{+- at: "2026-12-13T15:24:24Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Atlassian's security bulletin lists CVE-2026-21606 and CVE-2026-21607 for Jira Service Management+}
{+      Data Center as well as Jira Software Data Center (JSDSERVER-16937 and JSDSERVER-16938, same score),+}
{+      with builds given only at product level, for all of the product's CVEs together: affected ranges+}
{+      including 10.3.0 to 10.3.26 and 11.3.0 to 11.3.12, fixed in 10.3.27 and 11.3.13.+}
{+    fields: [actions, affected_products, body, cves, entities, sources, summary, title]+}
@@ -79 +92 @@ migrated_from: null
… web application files outside the intended resource location ([Atlassian, 2026-11-12](https://jira.atlassian.com/browse/JSWSERVER-27107)). {+Atlassian's security bulletin lists both CVEs for Jira Service Management Data Center as well, as JSDSERVER-16937 and JSDSERVER-16938 with the same score ([Atlassian, 2026-11-17](https://confluence.atlassian.com/security/security-bulletin-november-17-2026-1874690748.html)).+} Belgium's CCB, whose 2026-12-09 warning covers CVE-2026-21606 only, says successful …
@@ -81 +94 @@ Atlassian says CVE-2026-21606 was introduced in Jira Software Data Center 10.3.2
**Exposure:** Jira Software Data Center on 10.3.26 or 11.3.12, {+and Jira Service Management Data Center, whose bulletin row gives builds only at product level, with 10.3.0 to 10.3.26 and 11.3.0 to 11.3.12 among its affected ranges ([Atlassian, 2026-11-17](https://confluence.atlassian.com/security/security-bulletin-november-17-2026-1874690748.html)),+} reachable by unauthenticated clients; the CCB lists those two builds …
@@ -85 +98,5 @@ Atlassian says CVE-2026-21606 was introduced in Jira Software Data Center 10.3.2
… Upgrade the two affected builds to 10.3.27 or 11.3.13; Atlassian's {+Jira Software+} tickets limit the flaw to those builds, so an inventory check settles the question [-quickly,-]{+quickly. Upgrade Jira Service Management Data Center to 10.3.27 or 11.3.13, the fixed builds of its bulletin row ([Atlassian, 2026-11-17](https://confluence.atlassian.com/security/security-bulletin-november-17-2026-1874690748.html)),+} and {+check+} a publicly reachable instance[-should be checked-] for such reads.

{+## Correction — 2026-12-13T15:24:24Z+}

{+Atlassian's security bulletin lists CVE-2026-21606 and CVE-2026-21607 under Jira Service Management Data … (67 words, whole in the current state above) … 10.3.26 and 11.3.0 to 11.3.12, fixed in 10.3.27 and 11.3.13 ([Atlassian, 2026-11-17](https://confluence.atlassian.com/security/security-bulletin-november-17-2026-1874690748.html)).+}

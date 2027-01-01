# review entries/2026-12-29/cve-2026-160357-hitachi-content-platform.md against e4cd3bd4a124d889596de03000515144923f436e for 2027-01-01T0355Z-intel: current state and every change whole; collapsed: sources 1/1, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-160357, Hitachi Content Platform: unauthenticated code execution through the metadata query interface (CVSS 9.3)"
    5  headline: "Hitachi Content Platform: unauthenticated code execution; disable the metadata query API now"
    6  summary: >
    7    An unauthenticated attacker may be able to run code on Hitachi Content Platform nodes through the metadata query API. As of 1 January no fix is out: disable the API and check for planted files.
    8  discovered_at: "2026-12-29T04:40:00Z"
    9  updated_at: "2027-01-01T04:36:21Z"
   10  event_date: "2026-12-28"
   11  run_id: 2026-12-29T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, auth-bypass, pre-auth, no-patch]
   15  regions: [global]
   16  sectors: [technology]
   17  entities:
   18    - product:hitachi-content-platform
   19  techniques: [T1190, T1505.003]
   20  affected_products: ["Hitachi Content Platform"]
   21  cves:
   22    - id: CVE-2026-160357
   23      cvss: "9.3"
   24      cvss_version: "4.0"
   25      type: rce
   26      vector: zero-click
   27      auth: pre-auth
   28      status: [no-patch, mitigation-only]
   29      affected: "HCP up to and including 10.1.1.14"
   30      fixed: "none released; hotfixes 9.7.3 and 10.1.1 HF1 targeted 11 January, 10.1.2 planned"
   31  sources:
        … 1 sources record(s) unchanged since e4cd3bd4a124d889596de03000515144923f436e, lines 32-35
   36  closed_sources: []
   37  evidence: []
   38  verification: single-source
   39  sourcing_note: "Hitachi Vantara speaks for its own product."
   40  confidence: high
   41  references: []
   42  deep_dive: false
   43  deep_dive_category: null
   44  org_triage: null
   45  classification:
   46    reliability: A
   47    credibility: 2
   48  surface_hit: false
   49  actions:
   50    - "Hitachi Content Platform: disable the metadata query API (MQE Search) and confirm that unauthenticated requests to the query endpoint are rejected; before any cleanup, record paths, hashes, ownership and timestamps of unexpected JSP files in the gateway web root and of the Java and class files generated from them, and keep copies of the gateway and Solr logs."
   51  updates:
   52    - at: "2027-01-01T04:36:21Z"
   53      run_id: 2027-01-01T0355Z-intel
   54      type: update
   55      summary: >
   56        Hitachi now targets hotfixes 9.7.3 and 10.1.1 HF1 for 11 January, and its advisory, revised on 29
   57        December 2026, no longer lists the additional gateway mitigation, leaving the metadata query API
   58        disable as the mitigation.
   59      fields: [actions, body, cves, summary]
   60  migrated_from: null
   61  ---
   62  
   63  Flaws in the authentication handling and XML processing of the metadata query (MQE Search) interface, combined, may let an unauthenticated attacker with network access place and run files on a Hitachi Content Platform (HCP) node. As of 1 January no fix is out: hotfixes 9.7.3 and 10.1.1 HF1 are targeted for 11 January, and a permanent fix is planned for release 10.1.2, date to be confirmed. Until then the advisory recommends disabling the metadata query API, which affects applications that use the HCP Search API ([Hitachi Vantara, 2026-12-28](https://security.hitachivantara.com/api/v1/security-advisories/29294)).
   64  
   65  **Exposure:** HCP up to and including 10.1.1.14 with MQE Search enabled and reachable over the network ([Hitachi Vantara, 2026-12-28](https://security.hitachivantara.com/api/v1/security-advisories/29294)).
   66  
   67  **Detection:** the mitigation does not remove files already placed. Review gateway access logs for suspicious requests to `/query`, Solr administrative activity and unexpected JSP files in the gateway web root with the Java and class files generated from them ([Hitachi Vantara, 2026-12-28](https://security.hitachivantara.com/api/v1/security-advisories/29294)).
   68  
   69  ## Update — 2027-01-01T04:36:21Z
   70  
   71  Hitachi now targets hotfixes 9.7.3 and 10.1.1 HF1 for 11 January, and its advisory, revised on 29 December 2026, no longer lists the additional gateway mitigation, leaving the metadata query API disable as the mitigation. The permanent fix is planned for release 10.1.2, date to be confirmed; with the API disabled, unauthenticated requests to the query endpoint should be rejected ([Hitachi Vantara, 2026-12-28](https://security.hitachivantara.com/api/v1/security-advisories/29294)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain e4cd3bd4a124d889596de03000515144923f436e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7,2 +7 @@ summary: >
… on Hitachi Content Platform nodes through the metadata query API. [-No fixed-]
[-  version-]{+As of 1 January no fix+} is [-named:-]{+out:+} disable the API and check for planted files.
@@ -10 +9 @@ discovered_at: "2026-12-29T04:40:00Z"
updated_at: [-null-]{+"2027-01-01T04:36:21Z"+}
@@ -31 +30 @@ cves:
    fixed: [-"no fixed version named"-]{+"none released; hotfixes 9.7.3 and 10.1.1 HF1 targeted 11 January, 10.1.2 planned"+}
@@ -51,2 +50,10 @@ actions:
… "Hitachi Content Platform: disable the metadata query API (MQE Search)[-on every node, since stopping only the indexer is not enough, and restrict gateway forwarded headers-] and [-external XML access with Hitachi support;-]{+confirm that unauthenticated requests to the query endpoint are rejected;+} before any cleanup, record [-paths-]{+paths, hashes, ownership+} and [-hashes-]{+timestamps+} of unexpected JSP files in the gateway web root and of the Java and class files generated from [-them."-]{+them, and keep copies of the gateway and Solr logs."+}
updates:
  [-[]-]{+- at: "2027-01-01T04:36:21Z"+}
{+    run_id: 2027-01-01T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Hitachi now targets hotfixes 9.7.3 and 10.1.1 HF1 for 11 January, and its advisory, revised on 29+}
{+      December 2026, no longer lists the additional gateway mitigation, leaving the metadata query API+}
{+      disable as the mitigation.+}
{+    fields: [actions, body, cves, summary]+}
@@ -56 +63 @@ migrated_from: null
[-An authentication bypass-]{+Flaws+} in the {+authentication handling and XML processing of the+} metadata query (MQE Search) [-interface combined with Apache Solr CoreAdmin functionality-]{+interface, combined,+} may let an unauthenticated attacker with network access place and run files on a Hitachi Content Platform (HCP) node. [-The advisory names-]{+As of 1 January+} no [-fixed version-]{+fix is out: hotfixes 9.7.3+} and {+10.1.1 HF1 are targeted for 11 January, and a permanent fix is planned for release 10.1.2, date to be confirmed. Until then the advisory+} recommends disabling the metadata query [-API on every node,-]{+API,+} which affects applications that use the HCP Search[-API. The advisory adds a second mitigation, restricting gateway forwarded headers and external XML access on every node with Hitachi's Global Support Center, and says to contact it first where the-] API[-cannot be disabled-] ([Hitachi Vantara, 2026-12-28](https://security.hitachivantara.com/api/v1/security-advisories/29294)).
@@ -60,0 +68,4 @@ An authentication bypass in the metadata query (MQE Search) interface combined w

{+## Update — 2027-01-01T04:36:21Z+}

{+Hitachi now targets hotfixes 9.7.3 and 10.1.1 HF1 for 11 January, and … (63 words, whole in the current state above) … unauthenticated requests to the query endpoint should be rejected ([Hitachi Vantara, 2026-12-28](https://security.hitachivantara.com/api/v1/security-advisories/29294)).+}

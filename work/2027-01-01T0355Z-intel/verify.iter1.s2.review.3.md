# review entries/2026-12-29/cve-2026-160357-hitachi-content-platform.md against e4cd3bd4a124d889596de03000515144923f436e for 2027-01-01T0355Z-intel: current state and every change whole; collapsed: sources 1/1, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-160357, Hitachi Content Platform: unauthenticated code execution through the metadata query interface (CVSS 9.3)"
    5  headline: "Hitachi Content Platform: unauthenticated code execution; disable the metadata query API now"
    6  summary: >
    7    An unauthenticated attacker may be able to run code on Hitachi Content Platform nodes through the metadata query API. No fix is
    8    out yet: disable the API and check for planted files.
    9  discovered_at: "2026-12-29T04:40:00Z"
   10  updated_at: "2027-01-01T04:36:21Z"
   11  event_date: "2026-12-28"
   12  run_id: 2026-12-29T0355Z-intel
   13  priority: notable
   14  immediate_action: null
   15  tags: [vulnerabilities, rce, auth-bypass, pre-auth, no-patch]
   16  regions: [global]
   17  sectors: [technology]
   18  entities:
   19    - product:hitachi-content-platform
   20  techniques: [T1190, T1505.003]
   21  affected_products: ["Hitachi Content Platform"]
   22  cves:
   23    - id: CVE-2026-160357
   24      cvss: "9.3"
   25      cvss_version: "4.0"
   26      type: rce
   27      vector: zero-click
   28      auth: pre-auth
   29      status: [no-patch, mitigation-only]
   30      affected: "HCP up to and including 10.1.1.14"
   31      fixed: "none released; hotfixes 9.7.3 and 10.1.1 HF1 targeted 11 January, 10.1.2 planned"
   32  sources:
        … 1 sources record(s) unchanged since e4cd3bd4a124d889596de03000515144923f436e, lines 33-36
   37  closed_sources: []
   38  evidence: []
   39  verification: single-source
   40  sourcing_note: "Hitachi Vantara speaks for its own product."
   41  confidence: high
   42  references: []
   43  deep_dive: false
   44  deep_dive_category: null
   45  org_triage: null
   46  classification:
   47    reliability: A
   48    credibility: 2
   49  surface_hit: false
   50  actions:
   51    - "Hitachi Content Platform: disable the metadata query API (MQE Search) and confirm that unauthenticated requests to the query endpoint are rejected; before any cleanup, record paths, hashes, ownership and timestamps of unexpected JSP files in the gateway web root and of the Java and class files generated from them."
   52  updates:
   53    - at: "2027-01-01T04:36:21Z"
   54      run_id: 2027-01-01T0355Z-intel
   55      type: update
   56      summary: >
   57        Hitachi now targets hotfixes 9.7.3 and 10.1.1 HF1 for 11 January and plans the permanent fix in
   58        release 10.1.2, date to be confirmed.
   59      fields: [actions, body, cves, summary]
   60  migrated_from: null
   61  ---
   62  
   63  Flaws in the authentication handling and XML processing of the metadata query (MQE Search) interface, combined, may let an unauthenticated attacker with network access place and run files on a Hitachi Content Platform (HCP) node. No fix is out yet: hotfixes 9.7.3 and 10.1.1 HF1 are targeted for 11 January, and a permanent fix is planned for release 10.1.2, date to be confirmed. Until then the advisory recommends disabling the metadata query API, which affects applications that use the HCP Search API ([Hitachi Vantara, 2026-12-28](https://security.hitachivantara.com/api/v1/security-advisories/29294)).
   64  
   65  **Exposure:** HCP up to and including 10.1.1.14 with MQE Search enabled and reachable over the network ([Hitachi Vantara, 2026-12-28](https://security.hitachivantara.com/api/v1/security-advisories/29294)).
   66  
   67  **Detection:** the mitigation does not remove files already placed. Review gateway access logs for suspicious requests to `/query`, Solr administrative activity and unexpected JSP files in the gateway web root with the Java and class files generated from them ([Hitachi Vantara, 2026-12-28](https://security.hitachivantara.com/api/v1/security-advisories/29294)).
   68  
   69  ## Update — 2027-01-01T04:36:21Z
   70  
   71  Hitachi now targets hotfixes 9.7.3 and 10.1.1 HF1 for 11 January and plans the permanent fix in release 10.1.2, date to be confirmed. The revised advisory no longer lists the additional gateway mitigation or the metadata query indexer steps; disabling the metadata query API remains the mitigation, and unauthenticated requests to the query endpoint should then be rejected ([Hitachi Vantara, 2026-12-28](https://security.hitachivantara.com/api/v1/security-advisories/29294)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain e4cd3bd4a124d889596de03000515144923f436e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7,2 +7,2 @@ summary: >
… Hitachi Content Platform nodes through the metadata query API. No [-fixed-]
[-  version-]{+fix+} is
  [-named:-]{+out yet:+} disable the API and check for planted files.
@@ -10 +10 @@ discovered_at: "2026-12-29T04:40:00Z"
updated_at: [-null-]{+"2027-01-01T04:36:21Z"+}
@@ -31 +31 @@ cves:
    fixed: [-"no fixed version named"-]{+"none released; hotfixes 9.7.3 and 10.1.1 HF1 targeted 11 January, 10.1.2 planned"+}
@@ -51,2 +51,9 @@ actions:
… "Hitachi Content Platform: disable the metadata query API (MQE Search)[-on every node, since stopping only the indexer is not enough, and restrict gateway forwarded headers-] and [-external XML access with Hitachi support;-]{+confirm that unauthenticated requests to the query endpoint are rejected;+} before any cleanup, record [-paths-]{+paths, hashes, ownership+} and [-hashes-]{+timestamps+} of unexpected JSP files in the gateway web root and …
updates:
  [-[]-]{+- at: "2027-01-01T04:36:21Z"+}
{+    run_id: 2027-01-01T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Hitachi now targets hotfixes 9.7.3 and 10.1.1 HF1 for 11 January and plans the permanent fix in+}
{+      release 10.1.2, date to be confirmed.+}
{+    fields: [actions, body, cves, summary]+}
@@ -56 +63 @@ migrated_from: null
[-An authentication bypass-]{+Flaws+} in the {+authentication handling and XML processing of the+} metadata query (MQE Search) [-interface combined with Apache Solr CoreAdmin functionality-]{+interface, combined,+} may let an unauthenticated attacker with network access place and run files on a Hitachi Content Platform (HCP) node. [-The advisory names no fixed version-]{+No fix is out yet: hotfixes 9.7.3+} and {+10.1.1 HF1 are targeted for 11 January, and a permanent fix is planned for release 10.1.2, date to be confirmed. Until then the advisory+} recommends disabling the metadata query [-API on every node,-]{+API,+} which affects applications that use the HCP Search[-API. The advisory adds a second mitigation, restricting gateway forwarded headers and external XML access on every node with Hitachi's Global Support Center, and says to contact it first where the-] API[-cannot be disabled-] ([Hitachi Vantara, 2026-12-28](https://security.hitachivantara.com/api/v1/security-advisories/29294)).
@@ -60,0 +68,4 @@ An authentication bypass in the metadata query (MQE Search) interface combined w

{+## Update — 2027-01-01T04:36:21Z+}

{+Hitachi now targets hotfixes 9.7.3 and 10.1.1 HF1 for 11 January and … (61 words, whole in the current state above) … requests to the query endpoint should then be rejected ([Hitachi Vantara, 2026-12-28](https://security.hitachivantara.com/api/v1/security-advisories/29294)).+}

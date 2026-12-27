# review entries/2026-12-05/cve-2026-80325-and-cve-2026-80326-ping-identity-pingidm.md against a524ab42f83f5994aa1fa779d9f8cf4cbb486ee2 for 2026-12-27T0355Z-intel: current state and every change whole; collapsed: sources 3/4, evidence 0/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-80325 and CVE-2026-80326, Ping Identity PingIDM: script execution and a field-level access-control bypass (CVSS 4.0 9.3)"
    5  headline: "PingIDM: CISA withdrew both flaws from its exploited-vulnerabilities list, finding insufficient evidence"
    6  summary: >
    7    PingIDM's CVE-2026-80325 allows an authenticated user to run scripts on the IDM server, and CVE-2026-80326 lets a lower-privileged user bypass field-level access controls. CISA withdrew its exploited listing for insufficient evidence.
    8  discovered_at: "2026-12-05T04:47:11Z"
    9  updated_at: null
   10  event_date: "2026-12-04"
   11  run_id: 2026-12-05T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, identity, rce, priv-esc]
   15  regions: [global]
   16  sectors: []
   17  entities: ["product:ping-identity-pingidm"]
   18  techniques: [T1059, T1068]
   19  affected_products: ["Ping Identity PingIDM"]
   20  cves:
   21    - id: CVE-2026-80325
   22      cvss: "9.3"
   23      epss: null
   24      type: rce
   25      vector: zero-click
   26      auth: post-auth
   27      status: [patch-available]
   28      affected: "PingIDM 7.3.0 to 7.3.3, 7.4.0 to 7.4.3, 7.5.0 to 7.5.3, 8.0.0 to 8.0.2 and 8.1.0 to 8.1.1"
   29      fixed: "New installations of 8.1.2, 8.0.3 and 7.5.4 are unaffected by default; upgrading to one of them requires a configuration update"
   30    - id: CVE-2026-80326
   31      cvss: "9.3"
   32      epss: null
   33      type: priv-esc
   34      vector: zero-click
   35      auth: post-auth
   36      status: [patch-available]
   37      affected: "PingIDM 7.0.0 to 7.0.4, 7.1.0 to 7.1.6, 7.2.0 to 7.2.2, 7.3.0 to 7.3.3, 7.4.0 to 7.4.3, 7.5.0 to 7.5.3, 8.0.0 to 8.0.2 and 8.1.0 to 8.1.1"
   38      fixed: "No fixed version named in the CVE record"
   39  sources:
        … 3 sources record(s) unchanged since a524ab42f83f5994aa1fa779d9f8cf4cbb486ee2, lines 40-51
   52    - url: "https://ccb.belgium.be/advisories/warning-two-critical-vulnerabilities-pingidm-can-be-exploited-execute-arbitrary-scripts"
   53      publisher: "CCB Belgium"
   54      date: "2026-12-07"
   55      role: corroborating
   56  closed_sources: []
   57  evidence:
   58    - quote: "CISA has determined that there is insufficient evidence to support the continued inclusion of CVE-2026-80325 and CVE-2026-80326 in the Known Exploited Vulnerabilities (KEV) Catalog."
   59      publisher: "CISA"
   60      source_url: "https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog"
   61    - quote: "These vulnerabilities are actively exploited in the wild."
   62      publisher: "CCB Belgium"
   63      source_url: "https://ccb.belgium.be/advisories/warning-two-critical-vulnerabilities-pingidm-can-be-exploited-execute-arbitrary-scripts"
   64  verification: single-source
   65  sourcing_note: >
   66    Mechanics, scores and versions come from Ping Identity's own CVE records; CISA withdrew its exploitation listing.
   67  confidence: medium
   68  references: []
   69  deep_dive: false
   70  deep_dive_category: null
   71  org_triage: null
   72  classification:
   73    reliability: A
   74    credibility: 2
   75  watchlist_hit: false
   76  actions:
   77    - "Upgrade every PingIDM deployment on an affected release to 8.1.2, 8.0.3 or 7.5.4 together with the configuration update Ping's CVE-2026-80325 record says the upgrade requires, and read Ping's advisory PingIDM-SECADV202607 for the CVE-2026-80326 fix."
   78  updates:
   79    - at: "2026-12-27T04:36:48Z"
   80      run_id: 2026-12-27T0355Z-intel
   81      type: correction
   82      summary: >
   83        CISA removed CVE-2026-80325 and CVE-2026-80326 from its Known Exploited Vulnerabilities catalog,
   84        finding insufficient evidence to keep them there, so neither should be treated as confirmed
   85        exploited.
   86      fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title, verification]
   87  migrated_from: null
   88  ---
   89  
   90  Ping Identity's record for CVE-2026-80325 (CVSS 4.0 9.3) says an authenticated user can use policy object validation to execute arbitrary scripts on the IDM server ([ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864)). Its record for CVE-2026-80326 (CVSS 4.0 9.3) says a lower-privileged user can bypass field-level access controls through managed object copying ([ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867)).
   91  
   92  CISA's alert added both to its Known Exploited Vulnerabilities catalog; an update of 17 December to that alert removed them for insufficient evidence ([CISA, 2026-12-04](https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog)). Belgium's CCB warning, published before the removal, still calls them actively exploited ([CCB Belgium, 2026-12-07](https://ccb.belgium.be/advisories/warning-two-critical-vulnerabilities-pingidm-can-be-exploited-execute-arbitrary-scripts)). ENISA's records, updated 21 December, still carry an exploited-since date of 4 December ([ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864)). No source describes an observed attack, as of 27 December.
   93  
   94  **Exposure:** both flaws list PingIDM 7.3.0 to 7.3.3, 7.4.0 to 7.4.3, 7.5.0 to 7.5.3, 8.0.0 to 8.0.2 and 8.1.0 to 8.1.1; CVE-2026-80326 also lists 7.0.0 to 7.0.4, 7.1.0 to 7.1.6 and 7.2.0 to 7.2.2. An attacker needs a user identity, authenticated or lower-privileged. For CVE-2026-80325, upgrading to 8.1.2, 8.0.3 or 7.5.4 also requires a configuration update ([ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864); [ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867)).
   95  
   96  **Detection:** IDM audit and access logs for policy-validation calls and managed-object copy operations by non-administrative identities, the two operations the records name; this follows from the mechanism, as no attack is described.
   97  
   98  ## Correction — 2026-12-27T04:36:48Z
   99  
  100  CISA removed CVE-2026-80325 and CVE-2026-80326 from its Known Exploited Vulnerabilities catalog, finding insufficient evidence to keep them there, so neither should be treated as confirmed exploited. Its alert carries the removal in an update of 17 December ([CISA, 2026-12-04](https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog)). Belgium's CCB warning, published before the removal, still calls them actively exploited ([CCB Belgium, 2026-12-07](https://ccb.belgium.be/advisories/warning-two-critical-vulnerabilities-pingidm-can-be-exploited-execute-arbitrary-scripts)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain a524ab42f83f5994aa1fa779d9f8cf4cbb486ee2: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
… CVE-2026-80326, Ping Identity PingIDM: script execution and a field-level access-control [-bypass, both in CISA KEV-]{+bypass+} (CVSS 4.0 9.3)"
headline: "PingIDM:[-script execution and a privilege bypass both added to-] CISA [-KEV, with no source detailing the exploitation"-]{+withdrew both flaws from its exploited-vulnerabilities list, finding insufficient evidence"+}
@@ -7 +7 @@ summary: >
  [-CISA added Ping Identity PingIDM flaws-]{+PingIDM's+} CVE-2026-80325 [-and CVE-2026-80326 to its Known Exploited Vulnerabilities catalog on 2026-12-04 on evidence of active exploitation and names no actor, victim or technique. Ping Identity's CVE records (CVSS 4.0 9.3 each) say-]{+allows+} an authenticated user [-can-]{+to+} run[-arbitrary-] scripts on the IDM [-server through policy object validation (CVE-2026-80325)-]{+server,+} and {+CVE-2026-80326 lets+} a lower-privileged user[-can-] bypass field-level access [-controls through managed object copying (CVE-2026-80326). New installations of 8.1.2, 8.0.3 and 7.5.4 are unaffected by default-]{+controls. CISA withdrew its exploited listing+} for [-the first, and none of the cited sources says how, by whom or against whom either flaw was exploited.-]{+insufficient evidence.+}
@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, identity, rce, [-priv-esc, actively-exploited, cisa-kev]-]{+priv-esc]+}
@@ -27 +27 @@ cves:
    status: [-[exploited, cisa-kev, patch-available]-]{+[patch-available]+}
@@ -36 +36 @@ cves:
    status: [-[exploited, cisa-kev]-]{+[patch-available]+}
@@ -51,0 +52,4 @@ sources:
  {+- url: "https://ccb.belgium.be/advisories/warning-two-critical-vulnerabilities-pingidm-can-be-exploited-execute-arbitrary-scripts"+}
{+    publisher: "CCB Belgium"+}
{+    date: "2026-12-07"+}
{+    role: corroborating+}
@@ -54 +58 @@ evidence:
  - quote: [-"based on-]{+"CISA has determined that there is insufficient+} evidence {+to support the continued inclusion+} of [-active exploitation"-]{+CVE-2026-80325 and CVE-2026-80326 in the Known Exploited Vulnerabilities (KEV) Catalog."+}
@@ -57 +61,4 @@ evidence:
  {+- quote: "These vulnerabilities are actively exploited in the wild."+}
{+    publisher: "CCB Belgium"+}
{+    source_url: "https://ccb.belgium.be/advisories/warning-two-critical-vulnerabilities-pingidm-can-be-exploited-execute-arbitrary-scripts"+}
verification: [-single-source-national-cert-]{+single-source+}
@@ -59 +66 @@ sourcing_note: >
[-Exploitation is stated by CISA's KEV listing, which gives no detail; ENISA's records carry an exploited-since marker of the same date and name no source for it.-]  Mechanics, scores and versions come from[-the CVE records-] Ping [-Identity published as CNA, as served by ENISA EUVD.-]{+Identity's own CVE records; CISA withdrew its exploitation listing.+}
@@ -70,2 +77,10 @@ actions:
… 8.1.2, 8.0.3 or 7.5.4 together with the configuration update Ping's [-CVE-]{+CVE-2026-80325+} record says the upgrade requires, and read Ping's advisory PingIDM-SECADV202607 for the CVE-2026-80326 [-fix, because-]{+fix."+}
{+updates:+}
{+  - at: "2026-12-27T04:36:48Z"+}
{+    run_id: 2026-12-27T0355Z-intel+}
{+    type: correction+}
{+    summary: >+}
      CISA [-lists both flaws as exploited-]{+removed CVE-2026-80325+} and [-the record names no fixed version for the second."-]
[-updates: []-]{+CVE-2026-80326 from its Known Exploited Vulnerabilities catalog,+}
{+      finding insufficient evidence to keep them there, so neither should be treated as confirmed+}
{+      exploited.+}
{+    fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title, verification]+}
@@ -75 +90 @@ migrated_from: null
[-CISA added two Ping Identity PingIDM flaws, CVE-2026-80325 and CVE-2026-80326, to its Known Exploited Vulnerabilities catalog on 2026-12-04 on evidence of active exploitation, and its alert names no actor, victim, technique or count ([CISA, 2026-12-04](https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog)).-]Ping Identity's record for CVE-2026-80325 (CVSS 4.0 9.3) says an … lower-privileged user can bypass field-level access controls through managed object [-copying, which could let a user obtain elevated privileges or gain unauthorized control over the application-]{+copying+} ([ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867)).
@@ -77 +92 @@ CISA added two Ping Identity PingIDM flaws, CVE-2026-80325 and CVE-2026-80326, t
[-CVE-2026-80325 affects PingIDM 7.3.0 to 7.3.3, 7.4.0 to 7.4.3, 7.5.0 to 7.5.3, 8.0.0 to 8.0.2 and 8.1.0-]{+CISA's alert added both+} to[-8.1.1, and-] its [-record says new installations-]{+Known Exploited Vulnerabilities catalog; an update+} of [-8.1.2, 8.0.3 and 7.5.4 are unaffected by default while upgrading-]{+17 December+} to [-one of-]{+that alert removed+} them [-requires a configuration update-]{+for insufficient evidence ([CISA, 2026-12-04](https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog)). Belgium's CCB warning, published before the removal, still calls them actively exploited ([CCB Belgium, 2026-12-07](https://ccb.belgium.be/advisories/warning-two-critical-vulnerabilities-pingidm-can-be-exploited-execute-arbitrary-scripts)). ENISA's records, updated 21 December, still carry an exploited-since date of 4 December+} ([ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864)). [-CVE-2026-80326 additionally lists 7.0.0 to 7.0.4, 7.1.0 to 7.1.6 and 7.2.0 to 7.2.2 and names no fixed version ([ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867)). The records link Ping Identity's advisory PingIDM-SECADV202607 ([ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864)), and neither they nor CISA's alert say how either flaw was exploited, by whom or against which deployments ([ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864); [CISA, 2026-12-04](https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog)).-]{+No source describes an observed attack, as of 27 December.+}
@@ -79 +94 @@ CVE-2026-80325 affects PingIDM 7.3.0 to 7.3.3, 7.4.0 to 7.4.3, 7.5.0 to 7.5.3, 8
**Exposure:** [-a-]{+both flaws list+} PingIDM [-deployment on a listed release where an-]{+7.3.0 to 7.3.3, 7.4.0 to 7.4.3, 7.5.0 to 7.5.3, 8.0.0 to 8.0.2 and 8.1.0 to 8.1.1; CVE-2026-80326 also lists 7.0.0 to 7.0.4, 7.1.0 to 7.1.6 and 7.2.0 to 7.2.2. An+} attacker [-can obtain-]{+needs+} a user identity,[-since both records require an-] authenticated or [-lower-privileged user-]{+lower-privileged. For CVE-2026-80325, upgrading to 8.1.2, 8.0.3 or 7.5.4 also requires a configuration update+} ([ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864); [ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867)).[-No source says which accounts or endpoints exploitation needed.-]
@@ -81 +96 @@ CVE-2026-80325 affects PingIDM 7.3.0 to 7.3.3, 7.4.0 to 7.4.3, 7.5.0 to 7.5.3, 8
… and access logs for policy-validation calls and managed-object copy operations[-made-] by non-administrative identities, the two operations the records name; this follows from the[-described-] mechanism, [-since-]{+as+} no [-source describes the exploitation.-]{+attack is described.+}
@@ -83 +98,3 @@ CVE-2026-80325 affects PingIDM 7.3.0 to 7.3.3, 7.4.0 to 7.4.3, 7.5.0 to 7.5.3, 8
[-**Defender takeaway:** move affected deployments to 8.1.2, 8.0.3 or 7.5.4 with the configuration update the record requires ([ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141864)),-]{+## Correction — 2026-12-27T04:36:48Z+}

{+CISA removed CVE-2026-80325+} and[-take the-] CVE-2026-80326[-fix-] from [-Ping's advisory, because the record for it names no fixed release ([ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141867)). Because CVE-2026-80325 is script execution on the IDM server, treat the credentials the IDM service stores-]{+its Known Exploited Vulnerabilities catalog, finding insufficient evidence to keep them there, so neither should be treated+} as [-exposed on any deployment where the logs cannot rule out use-]{+confirmed exploited. Its alert carries the removal in an update of 17 December ([CISA, 2026-12-04](https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog)). Belgium's CCB warning, published+} before the [-upgrade; this is reasoning from the mechanism, not a reported finding.-]{+removal, still calls them actively exploited ([CCB Belgium, 2026-12-07](https://ccb.belgium.be/advisories/warning-two-critical-vulnerabilities-pingidm-can-be-exploited-execute-arbitrary-scripts)).+}

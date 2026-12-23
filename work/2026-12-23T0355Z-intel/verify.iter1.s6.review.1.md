# review entries/2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable.md against adcdeb6cef262eae102234c20298d2624c0c14fc for 2026-12-23T0355Z-intel: current state and every change whole; collapsed: sources 2/4, evidence 1/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-149358, CAREL boss HVAC/R supervisors: predictable service-account credentials can give unauthenticated admin access, exploited (CVSS 9.3)"
    5  headline: "CAREL boss supervisors: built-in service account can give unauthenticated admin access; exploited, update now"
    6  summary: >
    7    CAREL says predictable credentials of a privileged service account built into its boss, boss one, boss micro and boss mini HVAC/R supervisors were exploited in November 2026: an unauthenticated attacker reaching the web interface could gain administrative access and change set points and alarms. Fixes are Service Pack 1.15.0 (boss mini: hotfix 20260501), out since April and May; release 2.x is not affected. Preserve and review logs before updating.
    8  discovered_at: "2026-12-22T04:31:50Z"
    9  updated_at: "2026-12-23T04:28:22Z"
   10  event_date: "2026-12-21"
   11  run_id: 2026-12-22T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, ot-ics, actively-exploited, auth-bypass, pre-auth, patch-available]
   15  regions: [europe, switzerland]
   16  sectors: [manufacturing]
   17  entities: []
   18  techniques: [T1190, T1078.001]
   19  affected_products: ["CAREL boss", "CAREL boss one", "CAREL boss micro", "CAREL boss mini"]
   20  cves:
   21    - id: CVE-2026-149358
   22      cvss: "9.3"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, patch-available]
   28      affected: "boss, boss one and boss micro before Service Pack 1.15.0; boss mini before Service Pack 1.15.0 hotfix 20260501; release 2.x not affected"
   29      fixed: "Service Pack 1.15.0; boss mini: Service Pack 1.15.0 hotfix 20260501"
   30  sources:
        … 2 sources record(s) unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, lines 31-38
   39    - url: "https://cmslr.carel.com/documents/d/global/202673_security_advisory"
   40      publisher: "CAREL (advisory 26073)"
   41      date: "2026-12-21"
   42      role: primary
   43    - url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1750/"
   44      publisher: "CERT-FR (CERTFR-2026-AVI-1750)"
   45      date: "2026-12-22"
   46      role: corroborating
   47  closed_sources: []
   48  evidence:
        … 1 evidence record(s) unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, lines 49-52
   53    - quote: "Exploitation of this vulnerability was observed in November 2026."
   54      publisher: "CAREL"
   55      source_url: "https://cmslr.carel.com/documents/d/global/202673_security_advisory"
   56  verification: multi-source
   57  sourcing_note: >
   58    CAREL's own advisory and CSIRT Italia's coordinated-disclosure alert both state the exploitation and CERT-FR restates it; none names an actor, victim or count. BACS's earlier warning is context for the exposure class only.
   59  confidence: high
   60  references: []
   61  deep_dive: false
   62  deep_dive_category: null
   63  org_triage: null
   64  classification:
   65    reliability: A
   66    credibility: 2
   67  watchlist_hit: false
   68  actions:
   69    - "Update every CAREL boss, boss one and boss micro supervisor to Service Pack 1.15.0 and every boss mini to Service Pack 1.15.0 hotfix 20260501 (release 2.x is not affected), first preserving and reviewing its device logs for unexpected privileged logins and factory-resetting any supervisor with signs of compromise; until updated, keep it off the internet and restrict TCP 8443 on boss 1.x."
   70  updates:
   71    - at: "2026-12-23T04:28:22Z"
   72      run_id: 2026-12-23T0355Z-intel
   73      type: update
   74      summary: >
   75        CAREL published its own advisory: exploitation was observed in November 2026, release 2.x is not
   76        affected, the fixes shipped in April and May, and operators should preserve logs, factory-reset any
   77        supervisor with signs of compromise and change all passwords.
   78      fields: [actions, body, confidence, cves, evidence, sources, sourcing_note, summary, verification]
   79  migrated_from: null
   80  ---
   81  CSIRT Italia's coordinated-disclosure alert of 2026-12-21, issued with the vendor, covers CAREL's boss, boss one, boss micro and boss mini, hardware and software supervisors for HVAC/R (heating, ventilation, air-conditioning and refrigeration) plants, and says the flaw has been the object of active exploitation ([CSIRT Italia, 2026-12-21](https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-prodotti-carel)). CVE-2026-149358, a use of weak credentials scored CVSS 4.0 9.3 in the alert, comes from predictable credentials of a privileged service account built into the supervisors ([CSIRT Italia, 2026-12-21](https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-prodotti-carel)). A remote unauthenticated attacker with network access to the supervisor's web management interface could use them to gain administrative access, read supervision data and change the system configuration, including set points, schedules and alarms, which could interrupt supervision of refrigeration and air-conditioning plants ([CSIRT Italia, 2026-12-21](https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-prodotti-carel)).
   82  
   83  Affected are boss, boss one and boss micro before Service Pack 1.15.0, and boss mini before Service Pack 1.15.0 hotfix 20260501, while software release 2.x is not affected ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory)); the alert recommends updating through CAREL's channels and, where that is delayed, applying the mitigation actions in the vendor's security bulletin and CAREL's Security Hardening Guide 2.2 ([CSIRT Italia, 2026-12-21](https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-prodotti-carel)). BACS's warning of 2026-11-10 on cooling controllers, which does not name CAREL, says attackers reach management interfaces that are directly reachable from the internet ([BACS, 2026-11-10](https://www.bacs.admin.ch/de/warnung-kuehlanlagen-de)).
   84  
   85  **Exposure:** a boss, boss one, boss micro or boss mini supervisor below the fixed release, in particular one whose web management interface is reachable from the internet or from a network an attacker can enter; the alert gives no way to read the running version.
   86  
   87  **Detection:** CAREL asks operators to preserve and review device logs for unexpected privileged logins before updating, and says a clean review cannot rule out a compromise ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory)). Also check firewall or reverse-proxy logs for connections to a supervisor's web interface from outside the plant's management network, and set point, schedule or alarm changes nobody made.
   88  
   89  **Defender takeaway:** update to the fixed release now, internet-reachable supervisors first; where the logs show signs of compromise, factory-reset the supervisor, change all passwords and update, and where updating must wait, keep it off the internet and, on boss 1.x, restrict TCP 8443 to authorised addresses ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory)).
   90  
   91  ## Update — 2026-12-23T04:28:22Z
   92  
   93  CAREL's own advisory 26073, published 2026-12-21 and revised on 2026-12-22 as version 1.1, says exploitation of the built-in privileged service account was observed in November 2026, that software release 2.x of the boss products is not affected, and that the fixed releases had already shipped in April (Service Pack 1.15.0 for boss, boss one and boss micro) and May (hotfix 20260501 for boss mini), so an updated site may already be covered ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory)). It asks operators to review and preserve the logs before updating, and on signs of compromise to factory-reset the supervisor, change all passwords and update ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory)). CERT-FR dates the exploitation from November 2026 ([CERT-FR, 2026-12-22](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1750/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain adcdeb6cef262eae102234c20298d2624c0c14fc: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
  [-CSIRT Italia-]{+CAREL+} says[-CVE-2026-149358,-] predictable credentials of a privileged service account built into [-CAREL-]{+its+} boss, boss one, boss micro and boss mini HVAC/R [-supervisors, has been actively exploited; a remote-]{+supervisors were exploited in November 2026: an+} unauthenticated attacker [-with network access to-]{+reaching+} the web[-management-] interface could gain administrative access and change set [-points, schedules-]{+points+} and alarms. [-The alert scores it CVSS 4.0 9.3 and lists fixes in Service Pack 1.15.0, and for boss mini in-]{+Fixes are+} Service Pack 1.15.0 {+(boss mini:+} hotfix [-20260501. Operators of refrigeration-]{+20260501), out since April+} and [-air-conditioning plants should update-]{+May; release 2.x is not affected. Preserve+} and [-keep the interface off the internet.-]{+review logs before updating.+}
@@ -9 +9 @@ discovered_at: "2026-12-22T04:31:50Z"
updated_at: [-null-]{+"2026-12-23T04:28:22Z"+}
@@ -28 +28 @@ cves:
… Service Pack 1.15.0; boss mini before Service Pack 1.15.0 hotfix [-20260501"-]{+20260501; release 2.x not affected"+}
@@ -38,0 +39,8 @@ sources:
  {+- url: "https://cmslr.carel.com/documents/d/global/202673_security_advisory"+}
{+    publisher: "CAREL (advisory 26073)"+}
{+    date: "2026-12-21"+}
{+    role: primary+}
{+  - url: "https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1750/"+}
{+    publisher: "CERT-FR (CERTFR-2026-AVI-1750)"+}
{+    date: "2026-12-22"+}
{+    role: corroborating+}
@@ -45 +53,4 @@ evidence:
  {+- quote: "Exploitation of this vulnerability was observed in November 2026."+}
{+    publisher: "CAREL"+}
{+    source_url: "https://cmslr.carel.com/documents/d/global/202673_security_advisory"+}
verification: [-single-source-national-cert-]{+multi-source+}
@@ -47,2 +58,2 @@ sourcing_note: >
  {+CAREL's own advisory and+} CSIRT [-Italia states-]{+Italia's coordinated-disclosure alert both state+} the exploitation and [-the score in its own coordinated-disclosure alert, with no vendor bulletin or CVE record available to confirm either. The alert-]{+CERT-FR restates it; none+} names [-no-]{+an+} actor, victim or [-count;-]{+count.+} BACS's earlier warning is context for the exposure class only.
confidence: [-medium-]{+high+}
@@ -58,2 +69,10 @@ actions:
… and every boss mini to Service Pack 1.15.0 hotfix 20260501 [-now,-]{+(release 2.x is not affected), first preserving and reviewing its device logs for unexpected privileged logins+} and {+factory-resetting any supervisor with signs of compromise;+} until [-each-]{+updated, keep it off the internet and restrict TCP 8443 on boss 1.x."+}
{+updates:+}
{+  - at: "2026-12-23T04:28:22Z"+}
{+    run_id: 2026-12-23T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CAREL published its own advisory: exploitation was observed in November 2026, release 2.x+} is [-updated apply-]{+not+}
{+      affected,+} the [-mitigation actions-]{+fixes shipped+} in [-CAREL's security bulletin and Security Hardening Guide 2.2."-]
[-updates: []-]{+April and May, and operators should preserve logs, factory-reset any+}
{+      supervisor with signs of compromise and change all passwords.+}
{+    fields: [actions, body, confidence, cves, evidence, sources, sourcing_note, summary, verification]+}
@@ -64 +83 @@ CSIRT Italia's coordinated-disclosure alert of 2026-12-21, issued with the vendo
… Pack 1.15.0, and boss mini before Service Pack 1.15.0 hotfix [-20260501;-]{+20260501, while software release 2.x is not affected ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory));+} the alert recommends updating through CAREL's channels and, where that …
@@ -68 +87,5 @@ Affected are boss, boss one and boss micro before Service Pack 1.15.0, and boss
**Detection:** {+CAREL asks operators to preserve and review device logs for unexpected privileged logins before updating, and says a clean review cannot rule out a compromise ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory)). Also check+} firewall or reverse-proxy logs for connections to a supervisor's web interface from outside the plant's management network, and[-the supervisor's own audit trail, where it keeps one, for sessions of its built-in service account and for-] set point, schedule or alarm changes nobody [-made;-]{+made.+}

{+**Defender takeaway:** update to+} the [-alert publishes no indicators, and patching does not-]{+fixed release now, internet-reachable supervisors first; where the logs+} show [-whether-]{+signs of compromise, factory-reset+} the [-interface was already used.-]{+supervisor, change all passwords and update, and where updating must wait, keep it off the internet and, on boss 1.x, restrict TCP 8443 to authorised addresses ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory)).+}

{+## Update — 2026-12-23T04:28:22Z+}
@@ -70 +93 @@ Affected are boss, boss one and boss micro before Service Pack 1.15.0, and boss
[-**Defender takeaway:** update to-]{+CAREL's own advisory 26073, published 2026-12-21 and revised on 2026-12-22 as version 1.1, says exploitation of+} the [-fixed-]{+built-in privileged service account was observed in November 2026, that software+} release [-now, treating-]{+2.x of the boss products is not affected, and that the fixed releases had already shipped in April (Service Pack 1.15.0 for boss, boss one and boss micro) and May (hotfix 20260501 for boss mini), so+} an [-interface reachable from-]{+updated site may already be covered ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory)). It asks operators to review and preserve+} the [-internet as-]{+logs before updating, and on signs of compromise to factory-reset+} the [-first case,-]{+supervisor, change all passwords+} and [-until then apply-]{+update ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory)). CERT-FR dates+} the [-vendor's mitigation actions.-]{+exploitation from November 2026 ([CERT-FR, 2026-12-22](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1750/)).+}

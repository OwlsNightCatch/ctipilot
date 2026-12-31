# review entries/2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 4/5, evidence 2/3, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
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
   27      status: [exploited, patch-available, cisa-kev]
   28      affected: "boss, boss one and boss micro before Service Pack 1.15.0; boss mini before Service Pack 1.15.0 hotfix 20260501; release 2.x not affected"
   29      fixed: "Service Pack 1.15.0; boss mini: Service Pack 1.15.0 hotfix 20260501"
   30  sources:
        … 4 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 31-46
   47    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   48      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   49      date: "2026-12-29"
   50      role: corroborating
   51  closed_sources: []
   52  evidence:
        … 2 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 53-59
   60    - quote: "CAREL boss Supervisors Use of Weak Credentials Vulnerability"
   61      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   62      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   63  verification: single-source
   64  sourcing_note: >
   65    CAREL says it identified the flaw itself and coordinated disclosure with CSIRT Italia, whose alert also states the exploitation, and CERT-FR restates it: one assessor. None names an actor, victim or count; BACS's earlier warning is context for the exposure class only.
   66  confidence: high
   67  references: []
   68  deep_dive: false
   69  deep_dive_category: null
   70  org_triage: null
   71  classification:
   72    reliability: A
   73    credibility: 2
   74  watchlist_hit: false
   75  actions:
   76    - "Update every CAREL boss, boss one and boss micro supervisor to Service Pack 1.15.0 and every boss mini to Service Pack 1.15.0 hotfix 20260501 (release 2.x is not affected), reviewing and preserving its logs for unexpected privileged logins before the update, without delaying it, and again after it; on signs of compromise preserve the evidence, restrict network access in coordination with site operations, contact psirt@carel.com and export the configuration, diagnostic log and a full backup before any factory reset; until updated, keep it off the internet and restrict TCP 8443 on boss 1.x."
   77  updates:
   78  … 2026-12-23T04:28:22Z update: CAREL published its own advisory: exploitation was observed in November 2026, release 2.x is not affected, the fixes shipped in April and May, and on signs of compromise operators should preserve evidence and take exports before a factory reset, then change all passwords.
   86    - at: "2026-12-31T04:51:00Z"
   87      run_id: 2026-12-31T0355Z-intel
   88      type: update
   89      internal: true
   90      summary: >
   91        CISA lists CVE-2026-149358 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   92        records.
   93      fields: [cves, evidence, sources]
   94  migrated_from: null
   95  ---
   96  CSIRT Italia's coordinated-disclosure alert of 2026-12-21, issued with the vendor, covers CAREL's boss, boss one, boss micro and boss mini, hardware and software supervisors for HVAC/R (heating, ventilation, air-conditioning and refrigeration) plants, and says the flaw has been the object of active exploitation ([CSIRT Italia, 2026-12-21](https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-prodotti-carel)). CVE-2026-149358, a use of weak credentials scored CVSS 4.0 9.3 in the alert, comes from predictable credentials of a privileged service account built into the supervisors ([CSIRT Italia, 2026-12-21](https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-prodotti-carel)). A remote unauthenticated attacker with network access to the supervisor's web management interface could use them to gain administrative access, read supervision data and change the system configuration, including set points, schedules and alarms, which could interrupt supervision of refrigeration and air-conditioning plants ([CSIRT Italia, 2026-12-21](https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-prodotti-carel)).
   97  
   98  Affected are boss, boss one and boss micro before Service Pack 1.15.0, and boss mini before Service Pack 1.15.0 hotfix 20260501, while software release 2.x is not affected ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory)); the alert recommends updating through CAREL's channels and, where that is delayed, applying the mitigation actions in the vendor's security bulletin and CAREL's Security Hardening Guide 2.2 ([CSIRT Italia, 2026-12-21](https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-prodotti-carel)). BACS's warning of 2026-11-10 on cooling controllers, which does not name CAREL, says attackers reach management interfaces that are directly reachable from the internet ([BACS, 2026-11-10](https://www.bacs.admin.ch/de/warnung-kuehlanlagen-de)).
   99  
  100  **Exposure:** a boss, boss one, boss micro or boss mini supervisor below the fixed release, in particular one whose web management interface is reachable from the internet or from a network an attacker can enter; the installed version, with the hotfix identifier on boss mini, shows in the supervisor's web interface ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory)).
  101  
  102  **Detection:** CAREL asks operators to preserve device logs before updating, without delaying the update, to review them for unexpected privileged logins and repeat the check after updating, and says a clean review cannot rule out a compromise; anomalous configurations or unexpected code or applications are signs of one ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory)). Also check firewall or reverse-proxy logs for connections to a supervisor's web interface from outside the plant's management network, and set point, schedule or alarm changes nobody authorised.
  103  
  104  **Defender takeaway:** update to the fixed release now, internet-reachable supervisors first; on signs of compromise, preserve the evidence, take the configuration, log and full backup exports, then factory-reset, change all passwords and update; where updating must wait, keep it off the internet and, on boss 1.x, restrict TCP 8443 to authorised addresses ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory)).
  105  ## Update — 2026-12-23T04:28:22Z
  106  
  107  CAREL's own advisory 26073, published 2026-12-21 and revised on 2026-12-22 as version 1.1, says exploitation of the built-in privileged service account was observed in November 2026, that software release 2.x of the boss products is not affected, and that the fixed releases had already shipped in April (Service Pack 1.15.0 for boss, boss one and boss micro) and May (hotfix 20260501 for boss mini), so an updated site may already be covered ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory)). It asks operators to review and preserve the logs before updating, and on signs of compromise to preserve the evidence, restrict network access in coordination with site operations, contact psirt@carel.com and export the configuration, diagnostic log and a full backup before a factory reset, then change all passwords and update ([CAREL, 2026-12-21](https://cmslr.carel.com/documents/d/global/202673_security_advisory)). CERT-FR dates the exploitation from November 2026 ([CERT-FR, 2026-12-22](https://www.cert.cyber.gouv.fr/avis/CERTFR-2026-AVI-1750/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -27 +27 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -46,0 +47,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
@@ -55,0 +60,3 @@ evidence:
  {+- quote: "CAREL boss Supervisors Use of Weak Credentials Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -78,0 +86,8 @@ updates:
  {+- at: "2026-12-31T04:51:00Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-149358 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records.+}
{+    fields: [cves, evidence, sources]+}

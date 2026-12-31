# review entries/2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition.md against fb99efd39b7ee9df86dce8146a45b4ed06a10d97 for 2026-12-29T0355Z-intel: current state and every change whole; collapsed: sources 2/3, evidence 2/3, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-155261, Rocket Terminal Emulator Web Edition: unauthenticated connection relay into internal networks (CVSS 6.9)"
    5  headline: "Rocket Terminal Emulator Web Edition flaws reported exploited: upgrade RTE Web and WDM to 10.3.1.5"
    6  summary: >
    7    Rocket says it is aware of reported exploitation of flaws in its web terminal emulator, including one that lets
    8    an unauthenticated attacker open connections into internal networks. Upgrade to 10.3.1.5 and change stored
    9    mainframe credentials.
   10  discovered_at: "2026-12-26T04:25:00Z"
   11  updated_at: null
   12  event_date: "2026-12-22"
   13  run_id: 2026-12-26T0355Z-intel
   14  priority: notable
   15  immediate_action: null
   16  tags: [vulnerabilities, pre-auth, actively-exploited, patch-available]
   17  regions: [global]
   18  sectors: [public-sector, finance]
   19  entities: ["product:rocket-terminal-emulator-web-edition", "product:rocket-web-deployment-manager"]
   20  techniques: [T1190, T1046]
   21  affected_products: ["Rocket Terminal Emulator Web Edition", "Rocket Web Deployment Manager"]
   22  cves:
   23    - id: CVE-2026-155261
   24      cvss: "6.9"
   25      epss: null
   26      type: ssrf
   27      vector: zero-click
   28      auth: pre-auth
   29      status: [exploited, patch-available, cisa-kev]
   30      affected: "RTE Web, all 10.x releases"
   31      fixed: "10.3.1.5 (RTE Web)"
   32  sources:
        … 2 sources record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 33-40
   41    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   42      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   43      date: "2026-12-28"
   44      role: corroborating
   45  closed_sources: []
   46  evidence:
        … 2 evidence record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 47-52
   53    - quote: "Rocket Software Rocket Terminal Emulator Missing Authentication for Critical Function Vulnerability"
   54      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   55      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   56  verification: multi-source
   57  sourcing_note: >
   58    Rocket reports the exploitation; the CVE record, assigned by CISA, describes the flaw.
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
   69    - "Upgrade RTE Web, and Web Deployment Manager where it manages RTE Desktop, to 10.3.1.5 now."
   70    - "Change every mainframe credential stored in RTE Web or Web Deployment Manager sessions, whether or not the upgrade is done, and check the RTE Web host's network logs for connections to addresses that are not configured hosts."
   71  updates:
   72    - at: "2026-12-29T04:42:00Z"
   73      run_id: 2026-12-29T0355Z-intel
   74      type: update
   75      internal: true
   76      summary: >
   77        CISA lists CVE-2026-155261 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   78        records.
   79      fields: [cves, evidence, sources]
   80  migrated_from: null
   81  ---
   82  
   83  In its update of 12/22/2026, Rocket Software says RTE Web, its browser-based terminal emulator, and Web Deployment Manager (WDM) have vulnerabilities fixed in 10.3.1.5, and that it is aware of reported exploitation of them ([Rocket Software, 2026-12-16](https://community.rocketsoftware.com/rocket-host-access-24/rocket-te-web-rte-web-and-rocket-web-deployment-manager-wdm-security-vulnerability-36712)). One, CVE-2026-155261, lets a remote unauthenticated attacker open WebSocket TCP connections to any address the RTE Web application can reach, so otherwise unreachable hosts can be enumerated and contacted ([ENISA EUVD, 2026-12-18](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-161232)).
   84  
   85  **Exposure:** every 10.x release of RTE Web ([ENISA EUVD, 2026-12-18](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-161232)). Rocket TE Desktop deployments managed through WDM are affected too, and RTE Desktop itself needs no upgrade ([Rocket Software, 2026-12-16](https://community.rocketsoftware.com/rocket-host-access-24/rocket-te-web-rte-web-and-rocket-web-deployment-manager-wdm-security-vulnerability-36712)).
   86  
   87  **Detection:** network logs for connections from the RTE Web host to internal addresses that are not configured hosts.

## This fire's changes, word by word (git diff -U0 --word-diff=plain fb99efd39b7ee9df86dce8146a45b4ed06a10d97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -29 +29 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -40,0 +41,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-12-28"+}
{+    role: corroborating+}
@@ -48,0 +53,3 @@ evidence:
  {+- quote: "Rocket Software Rocket Terminal Emulator Missing Authentication for Critical Function Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -64 +71,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-29T04:42:00Z"+}
{+    run_id: 2026-12-29T0355Z-intel+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-155261 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records.+}
{+    fields: [cves, evidence, sources]+}

# review entries/2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api.md against fb99efd39b7ee9df86dce8146a45b4ed06a10d97 for 2026-12-29T0355Z-intel: current state and every change whole; collapsed: sources 4/5, evidence 3/4, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-152654, SonicWall SMA 1000: management console REST API authentication bypass (CVSS 3.0 9.8)"
    5  headline: "SonicWall SMA 1000 12.4.x management API bypass now in CISA KEV; fixed in 12.4.3-04052"
    6  summary: >
    7    CISA listed CVE-2026-152654, an unauthenticated management API bypass in SonicWall SMA 1000 (6210, 7210, 8200v)
    8    12.4.x, as exploited on 28 December 2026. It lets attackers read and change settings and, where SSH is reachable, may let them take control of the operating system. SonicWall calls exploitation unconfirmed. Fixed in 12.4.3-04052; 12.5.0-03082
    9    and earlier 12.5.x are unaffected.
   10  discovered_at: "2026-12-18T04:31:46Z"
   11  updated_at: "2026-12-29T04:41:59Z"
   12  event_date: "2026-12-17"
   13  run_id: 2026-12-18T0355Z-intel
   14  priority: high
   15  immediate_action: null
   16  tags: [vulnerabilities, auth-bypass, pre-auth, patch-available, actively-exploited, cisa-kev]
   17  regions: [global]
   18  sectors: []
   19  entities: ["product:sonicwall-sma-1000"]
   20  techniques: [T1190]
   21  affected_products: ["SonicWall SMA 1000 Series"]
   22  cves:
   23    - id: CVE-2026-152654
   24      cvss: "9.8"
   25      epss: null
   26      type: auth-bypass
   27      vector: zero-click
   28      auth: pre-auth
   29      status: [exploited, cisa-kev, patch-available]
   30      affected: "SMA 1000 models 6210, 7210 and 8200v on 12.4.3-03670 (platform-hotfix) and older versions"
   31      fixed: "12.4.3-04052 (platform-hotfix) and higher versions"
   32  sources:
        … 4 sources record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 33-48
   49    - url: "https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog"
   50      publisher: "CISA"
   51      date: "2026-12-28"
   52      role: corroborating
   53  closed_sources: []
   54  evidence:
        … 3 evidence record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 55-64
   65    - quote: "based on evidence of active exploitation"
   66      publisher: "CISA"
   67      source_url: "https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog"
   68  verification: single-source
   69  sourcing_note: "SonicWall's advisory is the only source for the flaw and fix; CISA lists evidence of active exploitation, SonicWall calls it unconfirmed, and NCSC-CH's earlier label cites press coverage."
   70  confidence: medium
   71  references: []
   72  deep_dive: false
   73  deep_dive_category: null
   74  org_triage: null
   75  classification:
   76    reliability: A
   77    credibility: 2
   78  watchlist_hit: false
   79  actions:
   80    - "Upgrade every SMA 1000 on 12.4.x (models 6210, 7210, 8200v) to 12.4.3-04052 or higher, and until then restrict the management interface (TCP 8443) to trusted administrative networks and block inbound SSH (TCP 22) at an upstream firewall; on any appliance whose management interface was ever reachable from an untrusted network, run the compromise check in SonicWall's advisory."
   81  rule_admission:
   82    ids: ["due-2c42f1f4"]
   83    rule: "exploited-in-a-well-known-product"
   84    family: "network-edge"
   85    computed_at: "2026-12-29T03:56Z"
   86  updates:
   87  … 2026-12-19T04:49:56Z update: NCSC-CH's Cyber Security Hub lists the SMA 1000 flaw as "Actively Exploited" (2026-12-18) while SonicWall's advisory still says exploitation affecting customer systems is unconfirmed, and CERT-FR issued alert CERTFR-2026-ALE-024 the same day, repeating SonicWall's workarounds and, with its first check reversed, its hunt list.
   96    - at: "2026-12-29T04:41:59Z"
   97      run_id: 2026-12-29T0355Z-intel
   98      type: update
   99      change:
  100        kind: exploited
  101        line: "CISA lists CVE-2026-152654 as exploited. Run SonicWall's compromise check, first where the management interface was reachable from untrusted networks."
  102      summary: >
  103        CISA added CVE-2026-152654 to its Known Exploited Vulnerabilities catalogue on 28 December 2026,
  104        citing evidence of active exploitation, while SonicWall's advisory, unchanged since 2026-12-17,
  105        still calls exploitation affecting customer systems unconfirmed.
  106      fields: [body, cves, evidence, headline, rule_admission, sources, sourcing_note, summary, tags, title]
  107  migrated_from: null
  108  ---
  109  
  110  SonicWall's advisory SNWLID-2026-0024, first published and last updated on 2026-12-17, describes an authentication bypass in the management console REST API of SMA 1000 Series appliances running firmware 12.4.x: a remote, unauthenticated attacker who can reach the management interface can read the appliance configuration and change security-relevant settings, and on appliances where SSH is reachable may be able to take control of the underlying operating system ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)). The advisory lists CWE-288 and CVSS 3.0 9.8 (AV:N/AC:L/PR:N/UI:N) ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)).
  111  
  112  CISA added the flaw to its Known Exploited Vulnerabilities catalogue on 28 December 2026 ([CISA, 2026-12-28](https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog)). SonicWall's advisory, still at its initial release of 2026-12-17, says it "has been made aware of suspected exploitation attempts targeting this vulnerability" and that "exploitation affecting customer systems remains unconfirmed", and names no actor, victim or technique ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)). NCSC-CH listed the status as "Actively Exploited" on 2026-12-18 ([NCSC-CH, 2026-12-18](https://security-hub.ncsc.admin.ch/#/posts/13396)), and CERT-FR alert CERTFR-2026-ALE-024 repeats SonicWall's statement and workarounds and recommends patching as soon as possible ([CERT-FR, 2026-12-18](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-024/)).
  113  
  114  Affected are SMA 1000 models 6210, 7210 and 8200v on 12.4.3-03670 (platform-hotfix) and older versions, and the fix is 12.4.3-04052 (platform-hotfix) and higher ([SonicWall PSIRT, 2026-12-17](https://psirtapi.global.sonicwall.com/api/v1/vulndetail/?advisory_id=SNWLID-2026-0024)). The advisory states the flaw does not affect those models on 12.5.0-03082 (platform-hotfix) or earlier 12.5.x, SSL-VPN on SonicWall firewalls or the SMA 100 Series ([SonicWall PSIRT, 2026-12-17](https://psirtapi.global.sonicwall.com/api/v1/vulndetail/?advisory_id=SNWLID-2026-0024)). The advisory's mitigation list still says to install the fixed firmware "once it is released", although its fixed-version table already names 12.4.3-04052 ([SonicWall PSIRT, 2026-12-17](https://psirtapi.global.sonicwall.com/api/v1/vulndetail/?advisory_id=SNWLID-2026-0024)).
  115  
  116  **Exposure:** an SMA 1000 on 12.4.x whose management interface (TCP 8443) is reachable from a network the administrators do not control; SonicWall says the management interface should never be reachable from the internet ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)).
  117  
  118  **Detection:** management API requests from addresses outside the administrative networks, especially requests that succeeded without an associated administrator login; unexpected configuration exports; changes to SSH settings or allowed-host lists that no administrator made; unknown entries in SSH authorized keys; SSH logins from unfamiliar addresses, root in particular; and new or changed accounts, scheduled tasks or startup scripts ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)); CERT-FR's version of the list names authentication attempts that failed where SonicWall's names requests that succeeded without an administrator login ([CERT-FR, 2026-12-18](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-024/)). Collect these from the appliance and from centrally forwarded logs, since an attacker with this access can change the appliance's own SSH settings.
  119  
  120  **Defender takeaway:** upgrade 12.4.x appliances to 12.4.3-04052 or higher now, and until then restrict TCP 8443 to trusted administrative networks and block inbound SSH at the upstream firewall, because the appliance's own SSH settings are among what the flaw lets an attacker change ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024); [SonicWall PSIRT, 2026-12-17](https://psirtapi.global.sonicwall.com/api/v1/vulndetail/?advisory_id=SNWLID-2026-0024)). Where the management interface was ever reachable from an untrusted network, run the compromise check above before treating the appliance as clean.
  121  
  122  ## Update — 2026-12-19T04:49:56Z   … unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, 115 words, lines 122-127
  128  ## Update — 2026-12-29T04:41:59Z
  129  
  130  CISA added CVE-2026-152654 to its Known Exploited Vulnerabilities catalogue on 28 December 2026, citing evidence of active exploitation, while SonicWall's advisory, unchanged since 2026-12-17, still calls exploitation affecting customer systems unconfirmed ([CISA, 2026-12-28](https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog), [SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)). Appliances whose management interface was reachable from untrusted networks need its compromise check as well as the upgrade.

## This fire's changes, word by word (git diff -U0 --word-diff=plain fb99efd39b7ee9df86dce8146a45b4ed06a10d97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "CVE-2026-152654, SonicWall SMA 1000: management {+console REST+} API authentication [-bypass, suspected exploitation attempts, fixed in 12.4.3-04052-]{+bypass+} (CVSS 3.0 9.8)"
headline: "SonicWall SMA 1000 [-12.4.x:-]{+12.4.x+} management API [-authentication bypass, suspected exploitation attempts,-]{+bypass now in CISA KEV;+} fixed in 12.4.3-04052"
@@ -7 +7,3 @@ summary: >
  [-SonicWall advisory SNWLID-2026-0024 (2026-12-17) describes-]{+CISA listed CVE-2026-152654,+} an [-authentication bypass (CVSS 3.0 9.8) in the-]{+unauthenticated+} management[-console REST-] API [-of-]{+bypass in SonicWall+} SMA 1000[-Series appliances-] (6210, 7210, 8200v)
  {+12.4.x, as exploited+} on [-firmware 12.4.x: a remote, unauthenticated attacker who reaches the management interface can-]{+28 December 2026. It lets attackers+} read[-the configuration-] and change [-security-relevant settings, and-]{+settings and, where SSH is reachable,+} may {+let them+} take control of the operating [-system where SSH is reachable.-]{+system.+} SonicWall[-reports suspected exploitation attempts and-] calls exploitation [-affecting customer systems unconfirmed; NCSC-CH lists the status as actively exploited.-]{+unconfirmed.+} Fixed in 12.4.3-04052; 12.5.0-03082
  and earlier 12.5.x are [-not affected.-]{+unaffected.+}
@@ -9 +11 @@ discovered_at: "2026-12-18T04:31:46Z"
updated_at: [-"2026-12-19T04:49:56Z"-]{+"2026-12-29T04:41:59Z"+}
@@ -14 +16 @@ immediate_action: null
tags: [vulnerabilities, auth-bypass, pre-auth, [-patch-available]-]{+patch-available, actively-exploited, cisa-kev]+}
@@ -27 +29 @@ cves:
    status: [-[patch-available]-]{+[exploited, cisa-kev, patch-available]+}
@@ -46,0 +49,4 @@ sources:
  {+- url: "https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog"+}
{+    publisher: "CISA"+}
{+    date: "2026-12-28"+}
{+    role: corroborating+}
@@ -58,0 +65,3 @@ evidence:
  {+- quote: "based on evidence of active exploitation"+}
{+    publisher: "CISA"+}
{+    source_url: "https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog"+}
@@ -60,2 +69 @@ verification: single-source
sourcing_note: [->-]
[-  SonicWall's own-]{+"SonicWall's+} advisory is the only source for the flaw and [-the fixes, with the affected-]{+fix; CISA lists evidence of active exploitation, SonicWall calls it unconfirmed,+} and[-fixed tables read from the advisory record behind the page.-] NCSC-CH's [-"Actively Exploited"-]{+earlier+} label [-lists-]{+cites+} press [-coverage among its references and names no further evidence, CERT-FR repeats SonicWall's statement of suspected attempts, and CISA's KEV catalogue did not list the CVE as of 2026-12-18.-]{+coverage."+}
@@ -72,0 +81,5 @@ actions:
{+rule_admission:+}
{+  ids: ["due-2c42f1f4"]+}
{+  rule: "exploited-in-a-well-known-product"+}
{+  family: "network-edge"+}
{+  computed_at: "2026-12-29T03:56Z"+}
@@ -82,0 +96,11 @@ updates:
  {+- at: "2026-12-29T04:41:59Z"+}
{+    run_id: 2026-12-29T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: "CISA lists CVE-2026-152654 as exploited. Run SonicWall's compromise check, first where the management interface was reachable from untrusted networks."+}
{+    summary: >+}
{+      CISA added CVE-2026-152654 to its Known Exploited Vulnerabilities catalogue on 28 December 2026,+}
{+      citing evidence of active exploitation, while SonicWall's advisory, unchanged since 2026-12-17,+}
{+      still calls exploitation affecting customer systems unconfirmed.+}
{+    fields: [body, cves, evidence, headline, rule_admission, sources, sourcing_note, summary, tags, title]+}
@@ -88 +112 @@ SonicWall's advisory SNWLID-2026-0024, first published and last updated on 2026-
[-SonicWall writes that-]{+CISA added the flaw to its Known Exploited Vulnerabilities catalogue on 28 December 2026 ([CISA, 2026-12-28](https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog)). SonicWall's advisory, still at its initial release of 2026-12-17, says+} it "has been made aware of suspected exploitation attempts targeting this vulnerability" and that "exploitation affecting customer systems remains [-unconfirmed" ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)). The advisory-]{+unconfirmed", and+} names no actor, victim or [-technique. NCSC-CH's Cyber Security Hub lists-]{+technique ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)). NCSC-CH listed+} the[-current exploitation-] status as "Actively Exploited" [-in its advisory of-]{+on+} 2026-12-18 ([NCSC-CH, 2026-12-18](https://security-hub.ncsc.admin.ch/#/posts/13396)), [-while SonicWall's advisory, as of 2026-12-19 still at its initial release of 2026-12-17, calls exploitation affecting customer systems unconfirmed ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)).-]{+and+} CERT-FR[-issued-] alert CERTFR-2026-ALE-024[-on 2026-12-18, which-] repeats SonicWall's [-knowledge of suspected exploitation attempts-]{+statement+} and[-its-] workarounds and recommends patching as soon as possible ([CERT-FR, 2026-12-18](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-024/)).
@@ -96 +120 @@ Affected are SMA 1000 models 6210, 7210 and 8200v on 12.4.3-03670 (platform-hotf
**Defender takeaway:** upgrade 12.4.x appliances to 12.4.3-04052 or higher [-without waiting for a confirmed exploit,-]{+now,+} and until then restrict TCP 8443 to trusted administrative networks …
@@ -102,0 +127,4 @@ CERT-FR issued alert CERTFR-2026-ALE-024 on 2026-12-18 for SMA 1000 models 6210,

{+## Update — 2026-12-29T04:41:59Z+}

{+CISA added CVE-2026-152654 to its Known Exploited Vulnerabilities catalogue on 28 December … (54 words, whole in the current state above) … from untrusted networks need its compromise check as well as the upgrade.+}

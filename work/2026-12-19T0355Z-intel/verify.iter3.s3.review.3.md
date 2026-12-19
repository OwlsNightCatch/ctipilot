# review entries/2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api.md against 79e1a7e5c7b683551466e0f3895a0b61c0917cce for 2026-12-19T0355Z-intel: current state and every change whole; collapsed: sources 2/4, evidence 1/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-152654, SonicWall SMA 1000: management API authentication bypass, suspected exploitation attempts, fixed in 12.4.3-04052 (CVSS 3.0 9.8)"
    5  headline: "SonicWall SMA 1000 12.4.x: management API authentication bypass, suspected exploitation attempts, fixed in 12.4.3-04052"
    6  summary: >
    7    SonicWall advisory SNWLID-2026-0024 (2026-12-17) describes an authentication bypass (CVSS 3.0 9.8) in the management console REST API of SMA 1000 Series appliances (6210, 7210, 8200v) on firmware 12.4.x: a remote, unauthenticated attacker who reaches the management interface can read the configuration and change security-relevant settings, and may take control of the operating system where SSH is reachable. SonicWall reports suspected exploitation attempts and calls exploitation affecting customer systems unconfirmed; NCSC-CH lists the status as actively exploited. Fixed in 12.4.3-04052; 12.5.0-03082 and earlier 12.5.x are not affected.
    8  discovered_at: "2026-12-18T04:31:46Z"
    9  updated_at: "2026-12-19T04:49:56Z"
   10  event_date: "2026-12-17"
   11  run_id: 2026-12-18T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, auth-bypass, pre-auth, patch-available]
   15  regions: [global]
   16  sectors: []
   17  entities: ["product:sonicwall-sma-1000"]
   18  techniques: [T1190]
   19  affected_products: ["SonicWall SMA 1000 Series"]
   20  cves:
   21    - id: CVE-2026-152654
   22      cvss: "9.8"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [patch-available]
   28      affected: "SMA 1000 models 6210, 7210 and 8200v on 12.4.3-03670 (platform-hotfix) and older versions"
   29      fixed: "12.4.3-04052 (platform-hotfix) and higher versions"
   30  sources:
        … 2 sources record(s) unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, lines 31-38
   39    - url: "https://security-hub.ncsc.admin.ch/#/posts/13396"
   40      publisher: "NCSC-CH (Cyber Security Hub)"
   41      date: "2026-12-18"
   42      role: corroborating
   43    - url: "https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-024/"
   44      publisher: "CERT-FR (alert CERTFR-2026-ALE-024)"
   45      date: "2026-12-18"
   46      role: corroborating
   47  closed_sources: []
   48  evidence:
        … 1 evidence record(s) unchanged since 79e1a7e5c7b683551466e0f3895a0b61c0917cce, lines 49-51
   52    - quote: "Actively Exploited"
   53      publisher: "NCSC-CH (Cyber Security Hub)"
   54      source_url: "https://security-hub.ncsc.admin.ch/#/posts/13396"
   55    - quote: "The vendor says it is aware of suspected exploitation attempts targeting this vulnerability. (translated from French)"
   56      original: "L'éditeur indique avoir connaissance de tentatives d'exploitation suspectées ciblant cette vulnérabilité."
   57      publisher: "CERT-FR"
   58      source_url: "https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-024/"
   59  verification: single-source
   60  sourcing_note: >
   61    SonicWall's own advisory is the only source for the flaw and the fixes, with the affected and fixed tables read from the advisory record behind the page. NCSC-CH's "Actively Exploited" label lists press coverage among its references and names no further evidence, CERT-FR repeats SonicWall's statement of suspected attempts, and CISA's KEV catalogue did not list the CVE as of 2026-12-18.
   62  confidence: medium
   63  references: []
   64  deep_dive: false
   65  deep_dive_category: null
   66  org_triage: null
   67  classification:
   68    reliability: A
   69    credibility: 2
   70  watchlist_hit: false
   71  actions:
   72    - "Upgrade every SMA 1000 on 12.4.x (models 6210, 7210, 8200v) to 12.4.3-04052 or higher, and until then restrict the management interface (TCP 8443) to trusted administrative networks and block inbound SSH (TCP 22) at an upstream firewall; on any appliance whose management interface was ever reachable from an untrusted network, run the compromise check in SonicWall's advisory."
   73  updates:
   74    - at: "2026-12-19T04:49:56Z"
   75      run_id: 2026-12-19T0355Z-intel
   76      type: update
   77      summary: >
   78        NCSC-CH's Cyber Security Hub lists the SMA 1000 flaw as "Actively Exploited" (2026-12-18) while
   79        SonicWall's advisory still says exploitation affecting customer systems is unconfirmed, and CERT-FR
   80        issued alert CERTFR-2026-ALE-024 the same day, repeating SonicWall's workarounds and, with its first
   81        check reversed, its hunt list.
   82      fields: [body, evidence, sources, sourcing_note, summary]
   83  migrated_from: null
   84  ---
   85  
   86  SonicWall's advisory SNWLID-2026-0024, first published and last updated on 2026-12-17, describes an authentication bypass in the management console REST API of SMA 1000 Series appliances running firmware 12.4.x: a remote, unauthenticated attacker who can reach the management interface can read the appliance configuration and change security-relevant settings, and on appliances where SSH is reachable may be able to take control of the underlying operating system ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)). The advisory lists CWE-288 and CVSS 3.0 9.8 (AV:N/AC:L/PR:N/UI:N) ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)).
   87  
   88  SonicWall writes that it "has been made aware of suspected exploitation attempts targeting this vulnerability" and that "exploitation affecting customer systems remains unconfirmed" ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)). The advisory names no actor, victim or technique. NCSC-CH's Cyber Security Hub lists the current exploitation status as "Actively Exploited" in its advisory of 2026-12-18 ([NCSC-CH, 2026-12-18](https://security-hub.ncsc.admin.ch/#/posts/13396)), while SonicWall's advisory, as of 2026-12-19 still at its initial release of 2026-12-17, calls exploitation affecting customer systems unconfirmed ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)). CERT-FR issued alert CERTFR-2026-ALE-024 on 2026-12-18, which repeats SonicWall's knowledge of suspected exploitation attempts and its workarounds and recommends patching as soon as possible ([CERT-FR, 2026-12-18](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-024/)).
   89  
   90  Affected are SMA 1000 models 6210, 7210 and 8200v on 12.4.3-03670 (platform-hotfix) and older versions, and the fix is 12.4.3-04052 (platform-hotfix) and higher ([SonicWall PSIRT, 2026-12-17](https://psirtapi.global.sonicwall.com/api/v1/vulndetail/?advisory_id=SNWLID-2026-0024)). The advisory states the flaw does not affect those models on 12.5.0-03082 (platform-hotfix) or earlier 12.5.x, SSL-VPN on SonicWall firewalls or the SMA 100 Series ([SonicWall PSIRT, 2026-12-17](https://psirtapi.global.sonicwall.com/api/v1/vulndetail/?advisory_id=SNWLID-2026-0024)). The advisory's mitigation list still says to install the fixed firmware "once it is released", although its fixed-version table already names 12.4.3-04052 ([SonicWall PSIRT, 2026-12-17](https://psirtapi.global.sonicwall.com/api/v1/vulndetail/?advisory_id=SNWLID-2026-0024)).
   91  
   92  **Exposure:** an SMA 1000 on 12.4.x whose management interface (TCP 8443) is reachable from a network the administrators do not control; SonicWall says the management interface should never be reachable from the internet ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)).
   93  
   94  **Detection:** management API requests from addresses outside the administrative networks, especially requests that succeeded without an associated administrator login; unexpected configuration exports; changes to SSH settings or allowed-host lists that no administrator made; unknown entries in SSH authorized keys; SSH logins from unfamiliar addresses, root in particular; and new or changed accounts, scheduled tasks or startup scripts ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)); CERT-FR's version of the list names authentication attempts that failed where SonicWall's names requests that succeeded without an administrator login ([CERT-FR, 2026-12-18](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-024/)). Collect these from the appliance and from centrally forwarded logs, since an attacker with this access can change the appliance's own SSH settings.
   95  
   96  **Defender takeaway:** upgrade 12.4.x appliances to 12.4.3-04052 or higher without waiting for a confirmed exploit, and until then restrict TCP 8443 to trusted administrative networks and block inbound SSH at the upstream firewall, because the appliance's own SSH settings are among what the flaw lets an attacker change ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024); [SonicWall PSIRT, 2026-12-17](https://psirtapi.global.sonicwall.com/api/v1/vulndetail/?advisory_id=SNWLID-2026-0024)). Where the management interface was ever reachable from an untrusted network, run the compromise check above before treating the appliance as clean.
   97  
   98  ## Update — 2026-12-19T04:49:56Z
   99  
  100  NCSC-CH's Cyber Security Hub advisory of 2026-12-18 lists the current exploitation status as "Actively Exploited" and cites press coverage among its references ([NCSC-CH, 2026-12-18](https://security-hub.ncsc.admin.ch/#/posts/13396)). As of 2026-12-19 SonicWall's advisory is unchanged at its initial release of 2026-12-17: suspected exploitation attempts are known, and exploitation affecting customer systems remains unconfirmed ([SonicWall PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)). The two statuses stand side by side, and the exposure and the action are the same under either.
  101  
  102  CERT-FR issued alert CERTFR-2026-ALE-024 on 2026-12-18 for SMA 1000 models 6210, 7210 and 8200v on 12.4.x before 12.4.3-04052. It repeats SonicWall's knowledge of suspected exploitation attempts and its workarounds, lists its compromise checks with the first one reversed to failed authentication attempts, and strongly recommends patching as soon as possible ([CERT-FR, 2026-12-18](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-024/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 79e1a7e5c7b683551466e0f3895a0b61c0917cce: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… REST API of SMA 1000 Series appliances (6210, 7210, 8200v) [-running-]{+on+} firmware [-12.4.x. A-]{+12.4.x: a+} remote, unauthenticated attacker who reaches the management interface can read … where SSH is reachable. SonicWall reports suspected exploitation attempts and [-says-]{+calls+} exploitation affecting customer systems [-is unconfirmed.-]{+unconfirmed; NCSC-CH lists the status as actively exploited.+} Fixed in 12.4.3-04052;[-not affected on-] 12.5.0-03082 [-or-]{+and+} earlier [-12.5.x.-]{+12.5.x are not affected.+}
@@ -9 +9 @@ discovered_at: "2026-12-18T04:31:46Z"
updated_at: [-null-]{+"2026-12-19T04:49:56Z"+}
@@ -38,0 +39,8 @@ sources:
  {+- url: "https://security-hub.ncsc.admin.ch/#/posts/13396"+}
{+    publisher: "NCSC-CH (Cyber Security Hub)"+}
{+    date: "2026-12-18"+}
{+    role: corroborating+}
{+  - url: "https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-024/"+}
{+    publisher: "CERT-FR (alert CERTFR-2026-ALE-024)"+}
{+    date: "2026-12-18"+}
{+    role: corroborating+}
@@ -43,0 +52,7 @@ evidence:
  {+- quote: "Actively Exploited"+}
{+    publisher: "NCSC-CH (Cyber Security Hub)"+}
{+    source_url: "https://security-hub.ncsc.admin.ch/#/posts/13396"+}
{+  - quote: "The vendor says it is aware of suspected exploitation attempts targeting this vulnerability. (translated from French)"+}
{+    original: "L'éditeur indique avoir connaissance de tentatives d'exploitation suspectées ciblant cette vulnérabilité."+}
{+    publisher: "CERT-FR"+}
{+    source_url: "https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-024/"+}
@@ -46 +61 @@ sourcing_note: >
[-Single source:-]  SonicWall's own advisory {+is the only source+} for [-its own product,-]{+the flaw and the fixes,+} with the affected and fixed tables read from the advisory record behind the page. [-No independent report-]{+NCSC-CH's "Actively Exploited" label lists press coverage among its references and names no further evidence, CERT-FR repeats SonicWall's statement+} of [-exploitation was found-]{+suspected attempts,+} and CISA's KEV catalogue [-does-]{+did+} not list the CVE as of 2026-12-18.
@@ -58 +73,10 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-19T04:49:56Z"+}
{+    run_id: 2026-12-19T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      NCSC-CH's Cyber Security Hub lists the SMA 1000 flaw as "Actively Exploited" (2026-12-18) while+}
{+      SonicWall's advisory still says exploitation affecting customer systems is unconfirmed, and CERT-FR+}
{+      issued alert CERTFR-2026-ALE-024 the same day, repeating SonicWall's workarounds and, with its first+}
{+      check reversed, its hunt list.+}
{+    fields: [body, evidence, sources, sourcing_note, summary]+}
@@ -64 +88 @@ SonicWall's advisory SNWLID-2026-0024, first published and last updated on 2026-
… PSIRT, 2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)). The advisory names no actor, victim or technique. {+NCSC-CH's Cyber Security Hub lists the current exploitation status as "Actively Exploited" … (67 words, whole in the current state above) … and its workarounds and recommends patching as soon as possible ([CERT-FR, 2026-12-18](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-024/)).+}
@@ -70 +94 @@ Affected are SMA 1000 models 6210, 7210 and 8200v on 12.4.3-03670 (platform-hotf
… or changed accounts, scheduled tasks or startup scripts ([SonicWall PSIRT, [-2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)).-]{+2026-12-17](https://psirt.global.sonicwall.com/vuln-detail/SNWLID-2026-0024)); CERT-FR's version of the list names authentication attempts that failed where SonicWall's names requests that succeeded without an administrator login ([CERT-FR, 2026-12-18](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-024/)).+} Collect these from the appliance and from centrally forwarded logs, …
@@ -72,0 +97,6 @@ Affected are SMA 1000 models 6210, 7210 and 8200v on 12.4.3-03670 (platform-hotf

{+## Update — 2026-12-19T04:49:56Z+}

{+NCSC-CH's Cyber Security Hub advisory of 2026-12-18 lists the current exploitation status … (70 words, whole in the current state above) … side, and the exposure and the action are the same under either.+}

{+CERT-FR issued alert CERTFR-2026-ALE-024 on 2026-12-18 for SMA 1000 models 6210, 7210 … (52 words, whole in the current state above) … authentication attempts, and strongly recommends patching as soon as possible ([CERT-FR, 2026-12-18](https://www.cert.cyber.gouv.fr/alerte/CERTFR-2026-ALE-024/)).+}

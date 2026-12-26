# review entries/2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina.md against f55a481b5f06b4880e0759331a3fcb67f524048e for 2026-12-26T0355Z-intel: current state and every change whole; collapsed: sources 3/4, evidence 2/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "SEPPmail GINA: self-registration flaw exploited in an AI-assisted attack, fixed in hotfix 15.1.2.2"
    5  headline: "SEPPmail GINA flaw under attack: install hotfix 15.1.2.2, check its scan, then re-enable GINA"
    6  summary: >
    7    SEPPmail's hotfix 15.1.2.2 closes a GINA self-registration flaw exploited in an AI-assisted attack. Install it,
    8    check its scan, then re-enable GINA; 15.1.2.1 does not fix the flaw.
    9  discovered_at: "2026-12-25T04:22:00Z"
   10  updated_at: "2026-12-26T04:30:33Z"
   11  event_date: "2026-12-23"
   12  run_id: 2026-12-25T0355Z-intel
   13  priority: critical
   14  immediate_action:
   15    title: "Install SEPPmail hotfix 15.1.2.2 now"
   16    action: >
   17      Install hotfix 15.1.2.2 on every SEPPmail appliance, keeping GINA off until then, check the scan result
   18      and re-enable GINA only afterwards. Keep all appliance logs.
   19  tags: [vulnerabilities, zero-day, actively-exploited, patch-available, ai-abuse]
   20  regions: [switzerland, dach]
   21  sectors: [public-sector]
   22  entities: ["product:seppmail-secure-e-mail-gateway", "incident:seppmail-gina-targeted-attacks-2026-12"]
   23  techniques: [T1190]
   24  affected_products: ["SEPPmail Secure E-Mail Gateway"]
   25  cves: []
   26  sources:
        … 3 sources record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 27-38
   39    - url: "https://downloads.seppmail.com/extrelnotes/151/ERN15.1.html"
   40      publisher: "SEPPmail release notes"
   41      date: "2026-12-25"
   42      role: corroborating
   43  closed_sources: []
   44  evidence:
        … 2 evidence record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 45-48
   49    - quote: "Only this version closes the vulnerability in GINA; 15.1.2.1 does not yet contain the fix."
   50      publisher: "SEPPmail status page"
   51      source_url: "https://seppmail.statuspal.eu/incidents/260837"
   52  verification: single-source
   53  sourcing_note: "SEPPmail's own status page, notice and release notes are the only first-hand accounts; no CVE identifier is published as of 2026-12-26."
   54  confidence: high
   55  references: ["2026-11-26/seppmail-15-1-2-gina-template-injection-account-takeover", "2026-11-05/seppmail-gateway-15-1-1-unauth-root-rce-and-file-access"]
   56  deep_dive: false
   57  deep_dive_category: null
   58  org_triage: null
   59  classification:
   60    reliability: A
   61    credibility: 2
   62  watchlist_hit: false
   63  actions:
   64    - "Keep all appliance logs and install hotfix 15.1.2.2 on every SEPPmail appliance, leaving GINA off until then; versions 14.x to 15.0.7 may need two steps, older than 14.x contact support."
   65    - "Read the hotfix's scan result on the Admin GUI home page, review the self-registered accounts it lists and open a support ticket for anything but a clean result."
   66    - "Disable GINA self-registration in every domain that does not need it (it is on by default for new GINA domains), then re-enable GINA."
   67  updates:
   68    - at: "2026-12-26T04:30:33Z"
   69      run_id: 2026-12-26T0355Z-intel
   70      type: update
   71      change:
   72        kind: fix
   73        line: "Hotfix 15.1.2.2 is out and is the only version that closes the flaw. Install it, check its scan, then re-enable GINA."
   74      summary: >
   75        SEPPmail released hotfix 15.1.2.2 on 25 December; only it closes the GINA flaw, hotfix 15.1.2.1 does
   76        not, and it also fixes a second flaw involving uploaded certificates.
   77      fields: [actions, body, evidence, headline, immediate_action, sources, sourcing_note, summary, tags, title]
   78  migrated_from: null
   79  ---
   80  
   81  SEPPmail says it is the target of attacks that mainly use GINA, the web interface through which external recipients read and reply to encrypted mail, and it switched GINA off in SEPPmail.cloud on 23 December 2026 ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)). On 24 December the vendor said an AI-assisted attack exploited a vulnerability in GINA self-registration, on a very small, single-digit number of cloud instances, whose customers it is contacting directly, and that on current findings no data was exposed or exfiltrated there ([SEPPmail status page, 2026-12-23](https://seppmail.statuspal.eu/incidents/260837)). It calls attacker access to data on appliances very unlikely ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)). Hotfix 15.1.2.2 of 25 December is the only version that closes the flaw; 15.1.2.1 of 21 December does not ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)) ([SEPPmail release notes, 2026-12-25](https://downloads.seppmail.com/extrelnotes/151/ERN15.1.html)) ([SEPPmail revision history, 2026-12-21](https://docs.seppmail.com/en/20_revision-history.html)).
   82  
   83  **Exposure:** SEPPmail appliances below 15.1.2.2 running GINA ([SEPPmail release notes, 2026-12-25](https://downloads.seppmail.com/extrelnotes/151/ERN15.1.html)); the flaw does not exist where self-registration is disabled ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)). SEPPmail.cloud applies the hotfix itself and customers need to do nothing ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)).
   84  
   85  **Detection:** after the update the appliance scans once for self-registered GINA accounts in managed domains and shows them on the Admin GUI home page ([SEPPmail release notes, 2026-12-25](https://downloads.seppmail.com/extrelnotes/151/ERN15.1.html)). Keep all appliance logs for later analysis ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)).
   86  
   87  **Defender takeaway:** attackers also try already-fixed flaws in older versions, so check an appliance that ran below 15.1.2 for more than this one ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)).
   88  
   89  ## Update — 2026-12-26T04:30:33Z
   90  
   91  SEPPmail released hotfix 15.1.2.2 on 25 December, available in the appliance interface from 15:30; only it closes the GINA flaw, and hotfix 15.1.2.1 does not ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)) ([SEPPmail release notes, 2026-12-25](https://downloads.seppmail.com/extrelnotes/151/ERN15.1.html)). Install it, check its scan and re-enable GINA only afterwards; SEPPmail applies it in its cloud ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)). The release notes give the flaw CVSS 8.6 with a CVE id pending and list a second fix, for email addresses in uploaded certificates (CVSS 7.2) ([SEPPmail release notes, 2026-12-25](https://downloads.seppmail.com/extrelnotes/151/ERN15.1.html)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f55a481b5f06b4880e0759331a3fcb67f524048e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "SEPPmail GINA: self-registration flaw exploited in {+an+} AI-assisted [-attacks, disable GINA until the hotfix"-]{+attack, fixed in hotfix 15.1.2.2"+}
headline: [-"Attackers exploit SEPPmail GINA self-registration: switch-]{+"SEPPmail+} GINA [-off until the-]{+flaw under attack: install+} hotfix [-is installed"-]{+15.1.2.2, check its scan, then re-enable GINA"+}
@@ -7,4 +7,2 @@ summary: >
  [-SEPPmail reports targeted attacks through GINA, the web interface for external recipients, exploiting-]{+SEPPmail's hotfix 15.1.2.2 closes+} a {+GINA+} self-registration flaw [-with no published CVE. SEPPmail.cloud disabled GINA on 23 December and saw-]
[-  exploitation on a single-digit number of cloud instances. A hotfix is expected on 25 December around-]
[-  12:00 CET; appliance operators are told to disable GINA on every version and keep all logs.-]{+exploited in an AI-assisted attack. Install it,+}
{+  check its scan, then re-enable GINA; 15.1.2.1 does not fix the flaw.+}
@@ -12 +10 @@ discovered_at: "2026-12-25T04:22:00Z"
updated_at: [-null-]{+"2026-12-26T04:30:33Z"+}
@@ -17 +15 @@ immediate_action:
  title: [-"Disable-]{+"Install+} SEPPmail [-GINA-]{+hotfix 15.1.2.2+} now"
@@ -19,4 +17,3 @@ immediate_action:
    [-SEPPmail reports targeted attacks exploiting a GINA self-registration flaw, with a-]{+Install+} hotfix [-expected on-]
[-    25 December around 12:00 CET. Switch GINA off-]{+15.1.2.2+} on every SEPPmail appliance, [-keep all logs, and install-]{+keeping GINA off until then, check+} the[-hotfix with its built-in-] scan [-once it is out.-]{+result+}
{+    and re-enable GINA only afterwards. Keep all appliance logs.+}
tags: [vulnerabilities, zero-day, actively-exploited, [-no-patch,-]{+patch-available,+} ai-abuse]
@@ -41,0 +39,4 @@ sources:
  {+- url: "https://downloads.seppmail.com/extrelnotes/151/ERN15.1.html"+}
{+    publisher: "SEPPmail release notes"+}
{+    date: "2026-12-25"+}
{+    role: corroborating+}
@@ -47,0 +49,3 @@ evidence:
  {+- quote: "Only this version closes the vulnerability in GINA; 15.1.2.1 does not yet contain the fix."+}
{+    publisher: "SEPPmail status page"+}
{+    source_url: "https://seppmail.statuspal.eu/incidents/260837"+}
@@ -49 +53 @@ verification: single-source
sourcing_note: "SEPPmail's own status [-page and-]{+page,+} notice {+and release notes+} are the only first-hand accounts; no CVE identifier is published as of [-2026-12-25."-]{+2026-12-26."+}
@@ -60,4 +64,14 @@ actions:
  - [-"Switch GINA off now-]{+"Keep all appliance logs and install hotfix 15.1.2.2+} on every SEPPmail appliance, [-whatever its version (System > Advanced settings > GINA GUI: untick HTTPS Port 443, then Save), and keep all appliance logs."-]
[-  - "Install SEPPmail's hotfix once released, keeping-]{+leaving+} GINA off until [-then,-]{+then; versions 14.x to 15.0.7 may need two steps, older than 14.x contact support."+}
{+  - "Read the hotfix's scan result on the Admin GUI home page, review the self-registered accounts it lists+} and[-read its automated scan;-] open a support ticket [-if the scan indicates-]{+for+} anything [-other than not affected."-]{+but a clean result."+}
  - [-"Update-]{+"Disable GINA self-registration in+} every [-appliance older than 15.1.2, ideally straight to 15.1.2.1 (already released;-]{+domain that does+} not {+need it (it is on by default for new GINA domains), then re-enable GINA."+}
{+updates:+}
{+  - at: "2026-12-26T04:30:33Z"+}
{+    run_id: 2026-12-26T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: fix+}
{+      line: "Hotfix 15.1.2.2 is out and is the only version that closes the flaw. Install it, check its scan, then re-enable GINA."+}
{+    summary: >+}
{+      SEPPmail released hotfix 15.1.2.2 on 25 December; only it closes+} the GINA {+flaw,+} hotfix [-still to come), because attackers-]{+15.1.2.1 does+}
{+      not, and it+} also [-try already-fixed flaws."-]
[-updates: []-]{+fixes a second flaw involving uploaded certificates.+}
{+    fields: [actions, body, evidence, headline, immediate_action, sources, sourcing_note, summary, tags, title]+}
@@ -67 +81,5 @@ migrated_from: null
… it switched GINA off in SEPPmail.cloud on 23 December 2026[-at 16:25 CET-] ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)). [-In its update of-]{+On+} 24 December the vendor [-says-]{+said+} an AI-assisted attack exploited a vulnerability in GINA self-registration, on a very small, single-digit number of cloud instances, {+whose customers it is contacting directly,+} and that on current findings no data was exposed or exfiltrated {+there+} ([SEPPmail status page, 2026-12-23](https://seppmail.statuspal.eu/incidents/260837)). [-For-]{+It calls attacker access to data on+} appliances[-it considers it-] very [-unlikely, given the kind-]{+unlikely ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)). Hotfix 15.1.2.2+} of [-attack,-]{+25 December is the only version+} that {+closes+} the [-attackers could reach data-]{+flaw; 15.1.2.1+} of [-any kind-]{+21 December does not ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)) ([SEPPmail release notes, 2026-12-25](https://downloads.seppmail.com/extrelnotes/151/ERN15.1.html)) ([SEPPmail revision history, 2026-12-21](https://docs.seppmail.com/en/20_revision-history.html)).+}

{+**Exposure:** SEPPmail appliances below 15.1.2.2 running GINA ([SEPPmail release notes, 2026-12-25](https://downloads.seppmail.com/extrelnotes/151/ERN15.1.html)); the flaw does not exist where self-registration is disabled ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)). SEPPmail.cloud applies the hotfix itself and customers need to do nothing ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)).+}

{+**Detection:** after the update the appliance scans once for self-registered GINA accounts in managed domains and shows them on the Admin GUI home page ([SEPPmail release notes, 2026-12-25](https://downloads.seppmail.com/extrelnotes/151/ERN15.1.html)). Keep all appliance logs for later analysis+} ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)).
@@ -69 +87 @@ SEPPmail says it is the target of attacks that mainly use GINA, the web interfac
[-**Exposure:** SEPPmail appliances running GINA;-]{+**Defender takeaway:** attackers also try already-fixed flaws+} in [-SEPPmail.cloud the vendor has switched GINA off itself, says there is no acute danger for cloud customers and contacts affected ones directly ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)). For appliances, the vendor states the flaw does not exist where self-registration is disabled, but asks every-]{+older versions, so check an+} appliance [-operator to disable GINA whatever the installed version, shown under System > Firmware Version-]{+that ran below 15.1.2 for more than this one+} ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)).
@@ -71 +89 @@ SEPPmail says it is the target of attacks that mainly use GINA, the web interfac
[-**Detection:** Keep all appliance logs for later analysis. The hotfix includes an automated scan that shows whether the appliance was affected, and a support ticket is the next step if it reports anything else ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)).-]{+## Update — 2026-12-26T04:30:33Z+}
@@ -73 +91 @@ SEPPmail says it is the target of attacks that mainly use GINA, the web interfac
[-**Defender takeaway:** Disable GINA now and accept that external recipients cannot decrypt or reply through it meanwhile; the-]{+SEPPmail released+} hotfix [-is expected-]{+15.1.2.2+} on 25 [-December around 12:00 CET, is applied automatically-]{+December, available+} in[-SEPPmail.cloud and installed-] the [-usual way on appliances ([SEPPmail status page, 2026-12-23](https://seppmail.statuspal.eu/incidents/260837)). Update appliances older than 15.1.2 as well, ideally straight to-]{+appliance interface from 15:30; only it closes the GINA flaw, and+} hotfix {+15.1.2.1 does not ([SEPPmail, 2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)) ([SEPPmail+} release [-15.1.2.1, because attackers are also trying already-fixed flaws-]{+notes, 2026-12-25](https://downloads.seppmail.com/extrelnotes/151/ERN15.1.html)). Install it, check its scan and re-enable GINA only afterwards; SEPPmail applies it+} in [-older versions-]{+its cloud+} ([SEPPmail, [-2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)); 15.1.2.1 is already out and is not-]{+2026-12-23](https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/)). The release notes give+} the [-GINA hotfix still to come-]{+flaw CVSS 8.6 with a CVE id pending and list a second fix, for email addresses in uploaded certificates (CVSS 7.2)+} ([SEPPmail [-revision history, 2026-12-21](https://docs.seppmail.com/en/20_revision-history.html)).-]{+release notes, 2026-12-25](https://downloads.seppmail.com/extrelnotes/151/ERN15.1.html)).+}

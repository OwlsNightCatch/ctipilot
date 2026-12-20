# review entries/2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 1/3, evidence 1/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-151937, DrayTek Vigor2962, Vigor3910 and Vigor3912: a remotely triggered stack overflow in the DNS response handler, public exploit, fixed in 4.4.6.4"
    5  headline: "DrayTek Vigor2962, 3910, 3912: remotely triggered DNS response handler overflow with public exploit, fixed in 4.4.6.4"
    6  summary: >
    7    A stack-based buffer overflow in the DrayOS DNS response handler (CVE-2026-151937) of DrayTek Vigor2962, Vigor2962P, Vigor3910, Vigor3912 and Vigor3912S may be attacked remotely; the since-removed proof-of-concept repository described code execution through a crafted DNS response sent to the WAN interface. The repository that NCSC Ireland's references listed, since removed, shipped a proof of concept whose reference target was Vigor2962 4.4.6.3, and NCSC Ireland says the exploit is public and advises installing DrayOS 4.4.6.4 at the highest priority. As of 2026-12-16 no source reports exploitation, and CISA does not list it.
    8  discovered_at: "2026-12-16T04:36:30Z"
    9  updated_at: null
   10  event_date: "2026-12-15"
   11  run_id: 2026-12-16T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, pre-auth, poc-public, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:draytek-vigor2962", "product:draytek-vigor3910", "product:draytek-vigor3912"]
   18  techniques: [T1190]
   19  affected_products: ["DrayTek Vigor2962", "DrayTek Vigor3910", "DrayTek Vigor3912"]
   20  cves:
   21    - id: CVE-2026-151937
   22      cvss: "10.0"
   23      epss: null
   24      type: memory-corruption
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [poc-public, patch-available]
   28      affected: "Vigor2962, Vigor2962P, Vigor3910, Vigor3912 and Vigor3912S up to 4.4.6.3"
   29      fixed: "4.4.6.4"
   30  sources:
   31    - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-156454"
   32      publisher: "ENISA EUVD (CNA record by VulDB, CVE-2026-151937)"
   33      date: "2026-12-15"
   34      role: primary
   35    - url: "https://github.com/yikesoftware/draytek_drayos_dns_cname_stack_overflow"
   36      publisher: "yikesoftware (PoC repository, removed by 2026-12-20)"
   37      date: "2026-11-30"
   38      role: corroborating
        … 1 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 39-42
   43  closed_sources: []
   44  evidence:
   45    - quote: "A security flaw has been discovered in DrayTek Vigor2962, Vigor2962P, Vigor3910, Vigor3912 and Vigor3912S up to 4.4.6.3."
   46      publisher: "ENISA EUVD (CNA record by VulDB, CVE-2026-151937)"
   47      source_url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-156454"
        … 1 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 48-50
   51  verification: single-source
   52  sourcing_note: >
   53    The technical account comes from the proof-of-concept repository that NCSC Ireland's references listed, which returned 404 on 2026-12-20 and can no longer be re-read, and NCSC Ireland's advisory relays VulDB's CVE record, so the sources are not independent and no DrayTek advisory is cited. The affected range up to 4.4.6.3, the fix in 4.4.6.4 and the CVSS 4.0 score of 10.0 are VulDB's, and the 2026-11-30 label is the repository's initial release commit date.
   54  confidence: medium
   55  references: []
   56  deep_dive: false
   57  deep_dive_category: null
   58  org_triage: null
   59  classification:
   60    reliability: B
   61    credibility: 3
   62  watchlist_hit: false
   63  actions: []
   64  updates:
   65    - at: "2026-12-20T15:50:14Z"
   66      run_id: 2026-12-20T1406Z-audit
   67      type: correction
   68      summary: >
   69        The proof-of-concept repository the entry rests on has been removed, and the lower version bounds it
   70        gave were its alone; NCSC Ireland and VulDB's CVE record state the affected range as up to 4.4.6.3,
   71        fixed in 4.4.6.4, and VulDB scores the flaw CVSS 4.0 10.0.
   72      fields: [body, cves, evidence, headline, sources, sourcing_note, summary, tags, techniques, title]
   73  migrated_from: null
   74  ---
   75  
   76  CVE-2026-151937 is a stack-based buffer overflow in the DrayOS DNS Response Handler that NCSC Ireland says may be attacked remotely ([NCSC Ireland, 2026-12-15](https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf)); the proof-of-concept repository in NCSC Ireland's references places it in the handler for CNAME records on DrayTek Vigor2962, Vigor2962P, Vigor3910, Vigor3912 and Vigor3912S ([yikesoftware, 2026-11-30](https://github.com/yikesoftware/draytek_drayos_dns_cname_stack_overflow)). The repository says a crafted DNS response sent to the device's WAN interface corrupts the stack and allows an unauthenticated attacker to execute arbitrary code in the DrayOS guest; the trigger is UDP reachability to any destination port with source port 53 ([yikesoftware, 2026-11-30](https://github.com/yikesoftware/draytek_drayos_dns_cname_stack_overflow)). It rates the preconditions "Very low" and the defence difficulty "High (firmware upgrade only)", and ships a proof of concept that uses the Vigor2962 4.4.6.3 firmware as its reference target, whose demonstrated action adds an administrator account and which modifies persistent configuration ([yikesoftware, 2026-11-30](https://github.com/yikesoftware/draytek_drayos_dns_cname_stack_overflow)). The repository lists Vigor2962 and Vigor2962P 3.9.3 to 4.4.6.3, Vigor3910 up to 4.4.6.3 and Vigor3912 and Vigor3912S 4.3.5.1 to 4.4.6.3 as affected and 4.4.6.4 as fixed ([yikesoftware, 2026-11-30](https://github.com/yikesoftware/draytek_drayos_dns_cname_stack_overflow)). NCSC Ireland's advisory says the exploit has been released to the public and may be used for attacks, and strongly recommends installing updates with the highest priority after thorough testing ([NCSC Ireland, 2026-12-15](https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf)).
   77  
   78  **Exposure:** Vigor2962, Vigor2962P, Vigor3910, Vigor3912 and Vigor3912S up to 4.4.6.3 ([NCSC Ireland, 2026-12-15](https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf)), with a WAN interface that an untrusted network can reach; whether Swiss public bodies run these models is not stated by any source. Read the running DrayOS version on each device.
   79  
   80  **Detection:** unsolicited inbound DNS responses to the device at the upstream firewall or in flow telemetry, and administrator accounts or configuration changes on the device that nobody made, since the removed repository's demonstrated action created an administrator account.
   81  
   82  **Defender takeaway:** install DrayOS 4.4.6.4 on every listed model whose WAN side faces an untrusted network and check the device for administrator accounts and configuration changes that nobody made. No source reports exploitation as of 2026-12-16, and CISA does not list the flaw.
   83  
   84  ## Correction — 2026-12-20T15:50:14Z
   85  
   86  The proof-of-concept repository cited above has been removed, so its account of the trigger, the ratings and the demonstrated administrator account can no longer be re-read, and the lower version bounds given above, 3.9.3 for Vigor2962 and 4.3.5.1 for Vigor3912, rested on it alone. NCSC Ireland and VulDB's CVE record state the affected range only as up to 4.4.6.3, fixed in 4.4.6.4, and VulDB scores the flaw CVSS 4.0 10.0 ([NCSC Ireland, 2026-12-15](https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf); [ENISA EUVD, 2026-12-15](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-156454)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "CVE-2026-151937, DrayTek Vigor2962, Vigor3910 and Vigor3912: a [-crafted WAN-side-]{+remotely triggered stack overflow in the+} DNS response [-lets an attacker run code,-]{+handler,+} public exploit, fixed in 4.4.6.4"
headline: "DrayTek Vigor2962, 3910, 3912: [-WAN-side-]{+remotely triggered+} DNS response {+handler+} overflow with public [-PoC,-]{+exploit,+} fixed in 4.4.6.4"
@@ -7 +7 @@ summary: >
… stack-based buffer overflow in the DrayOS DNS response handler (CVE-2026-151937) [-lets an unauthenticated attacker run code on-]{+of+} DrayTek Vigor2962, Vigor2962P, Vigor3910, Vigor3912 and Vigor3912S {+may be attacked remotely; the since-removed proof-of-concept repository described code execution+} through a crafted DNS [-response, UDP from source port 53,-]{+response+} sent to the WAN interface. The repository that NCSC Ireland's references [-list ships-]{+listed, since removed, shipped+} a proof of concept whose reference target [-is-]{+was+} Vigor2962 4.4.6.3, and NCSC Ireland says the exploit is public …
@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities,[-rce,-] pre-auth, poc-public, patch-available]
@@ -18 +18 @@ entities: ["product:draytek-vigor2962", "product:draytek-vigor3910", "product:dr
techniques: [-[T1190, T1136.001]-]{+[T1190]+}
@@ -22 +22 @@ cves:
    cvss: [-null-]{+"10.0"+}
@@ -28 +28 @@ cves:
    affected: [-"Vigor2962 and Vigor2962P 3.9.3 to 4.4.6.3, Vigor3910 up to 4.4.6.3,-]{+"Vigor2962, Vigor2962P, Vigor3910,+} Vigor3912 and Vigor3912S [-4.3.5.1-]{+up+} to 4.4.6.3"
@@ -30,0 +31,4 @@ sources:
  {+- url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-156454"+}
{+    publisher: "ENISA EUVD (CNA record by VulDB, CVE-2026-151937)"+}
{+    date: "2026-12-15"+}
{+    role: primary+}
@@ -32 +36 @@ sources:
    publisher: "yikesoftware (PoC [-repository)"-]{+repository, removed by 2026-12-20)"+}
@@ -34 +38 @@ sources:
    role: [-primary-]{+corroborating+}
@@ -41,3 +45,3 @@ evidence:
  - quote: "A [-crafted DNS response sent to the device's WAN interface corrupts the stack-]{+security flaw has been discovered in DrayTek Vigor2962, Vigor2962P, Vigor3910, Vigor3912+} and [-allows an unauthenticated attacker-]{+Vigor3912S up+} to [-execute arbitrary code in the DrayOS guest."-]{+4.4.6.3."+}
    publisher: [-"yikesoftware"-]{+"ENISA EUVD (CNA record by VulDB, CVE-2026-151937)"+}
    source_url: [-"https://github.com/yikesoftware/draytek_drayos_dns_cname_stack_overflow"-]{+"https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-156454"+}
@@ -49 +53 @@ sourcing_note: >
  The technical account [-is-]{+comes from+} the proof-of-concept repository that NCSC Ireland's references [-list,-]{+listed, which returned 404 on 2026-12-20 and can no longer be re-read,+} and NCSC Ireland's advisory relays [-the VulDB-]{+VulDB's CVE+} record, so the [-two-]{+sources+} are not [-independent; the fixed version 4.4.6.4 comes from the same two sources,-]{+independent and+} no DrayTek advisory is [-cited,-]{+cited. The affected range up to 4.4.6.3, the fix in 4.4.6.4 and the CVSS 4.0 score of 10.0 are VulDB's,+} and the 2026-11-30 label is the repository's initial release commit date.[-NCSC Ireland's CVSS field reads "1:10", so no score is given.-]
@@ -60 +64,9 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-20T15:50:14Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      The proof-of-concept repository the entry rests on has been removed, and the lower version bounds it+}
{+      gave were its alone; NCSC Ireland and VulDB's CVE record state the affected range as up to 4.4.6.3,+}
{+      fixed in 4.4.6.4, and VulDB scores the flaw CVSS 4.0 10.0.+}
{+    fields: [body, cves, evidence, headline, sources, sourcing_note, summary, tags, techniques, title]+}
@@ -66 +78 @@ CVE-2026-151937 is a stack-based buffer overflow in the DrayOS DNS Response Hand
**Exposure:** [-Vigor2962 and Vigor2962P on 3.9.3 to 4.4.6.3, Vigor3910 up to 4.4.6.3 and-]{+Vigor2962, Vigor2962P, Vigor3910,+} Vigor3912 and Vigor3912S [-on 4.3.5.1-]{+up+} to [-4.4.6.3,-]{+4.4.6.3 ([NCSC Ireland, 2026-12-15](https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf)),+} with a WAN interface that an untrusted network can reach; …
@@ -68 +80 @@ CVE-2026-151937 is a stack-based buffer overflow in the DrayOS DNS Response Hand
**Detection:** unsolicited inbound [-UDP with source port 53-]{+DNS responses+} to the [-WAN address-]{+device+} at the upstream firewall or {+in+} flow telemetry, and[-unexpected-] administrator accounts or configuration changes on the [-device,-]{+device that nobody made,+} since the {+removed repository's+} demonstrated action [-creates-]{+created+} an administrator account.
@@ -70,0 +83,4 @@ CVE-2026-151937 is a stack-based buffer overflow in the DrayOS DNS Response Hand

{+## Correction — 2026-12-20T15:50:14Z+}

{+The proof-of-concept repository cited above has been removed, so its account of … (76 words, whole in the current state above) … scores the flaw CVSS 4.0 10.0 ([NCSC Ireland, 2026-12-15](https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf); [ENISA EUVD, 2026-12-15](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-156454)).+}

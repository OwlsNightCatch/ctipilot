# review entries/2026-11-11/vates-xen-orchestra-vsa-2026-062-auth-bypass-exploited.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 5/5, evidence 6/6, updates 2/3, sections 0/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-133469, Xen Orchestra (VSA-2026-062): an empty-object login cookie bypasses authentication; exploited, can lead to XCP-ng host takeover (CVSS 9.8)"
    5  headline: "Exploited Xen Orchestra auth bypass can lead to root on XCP-ng hosts; update xo-server to 5.213.1 or 5.211.2"
    6  summary: >
    7    Vates advisory VSA-2026-062 of 2026-11-10 rates Critical an authentication bypass in Xen Orchestra, the web management plane for XCP-ng pools: a login cookie that parses to an empty object authenticates as the owner of the first stored token, giving Admin rights and, per Vates, a path to code execution on managed pools and root on XCP-ng nodes. Vates says a threat actor is actively exploiting it; the fixes are xo-server 5.213.1 (latest channel) and 5.211.2 (stable channel), and the flaw is now CVE-2026-133469 (CVSS 3.1 9.8), whose record says it is exploited and fixed in Xen Orchestra 6.9.2 and 6.10.1.
    8  discovered_at: "2026-11-11T03:36:00Z"
    9  updated_at: null
   10  event_date: "2026-11-10"
   11  run_id: 2026-11-11T0256Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, auth-bypass, pre-auth, actively-exploited, patch-available, poc-public]
   15  regions: [global]
   16  sectors: []
   17  entities: ["product:xen-orchestra-appliance", "product:xcp-ng"]
   18  techniques: [T1190, T1550.001, T1053.003]
   19  affected_products: ["Xen Orchestra", "XCP-ng"]
   20  cves:
   21    - id: CVE-2026-133469
   22      cvss: "9.8"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, poc-public, patch-available, cisa-kev]
   28      affected: "xen-orchestra before 6.9.2 (stable) and before 6.10.1 (latest); xo-server before 5.211.2 (stable) and 5.213.0 (latest, fixed in 5.213.1)"
   29      fixed: "xen-orchestra 6.9.2 and 6.10.1 (xo-server 5.211.2 and 5.213.1)"
   30  sources:
        … 5 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 31-50
   51  closed_sources: []
   52  evidence:
        … 6 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 53-70
   71  verification: single-source
   72  sourcing_note: >
   73    Vates is first-hand for its own product and states the exploitation; the CVE record published by GitHub as numbering authority restates it, and the project's GitHub advisory adds the root cause and a proof of concept, and no third-party telemetry or victim count exists. BleepingComputer's release numbers 6.9.1 and 6.10.0 differ from Vates' 6.9.2 and 6.10.1; the CVE record agrees with Vates, and those numbers are used here.
   74  confidence: high
   75  references: []
   76  deep_dive: false
   77  deep_dive_category: null
   78  org_triage: null
   79  classification:
   80    reliability: A
   81    credibility: 2
   82  watchlist_hit: false
   83  actions:
   84    - "Update every Xen Orchestra and Xen Orchestra Appliance to xo-server 5.213.1 (latest channel) or 5.211.2 (stable channel) now, and until then keep its web and REST interface off every network but a dedicated management one."
   85    - "On every Xen Orchestra instance that was reachable from an untrusted network, search the XCP-ng hosts for the artefacts Vates lists (a VM whose platform parameter binds a file to the serial port, an unexpected VM, cron files written by the actor and the dynamic-linker preload file Vates lists), and where compromise is confirmed reinstall from scratch and rotate every secret the Vates stack held, because Vates says cleanup alone cannot guarantee the removal of backdoors."
   86  updates:
   87  … 2026-11-24T04:29:11Z improvement: The flaw now has a CVE id, CVE-2026-133469 (CVSS 3.1 9.8), whose record states it is actively exploited and fixed in Xen Orchestra 6.9.2 and 6.10.1, which settles the release numbers BleepingComputer gave differently; the project's own advisory names the root cause and the token prerequisite and includes a one-request proof of concept. The fixed releases and the actions are unchanged.
   97  … 2026-12-13T14:33:24Z update internal: CISA lists CVE-2026-133469 in its Known Exploited Vulnerabilities catalog, which the CVE status now records.
  105    - at: "2026-12-20T15:36:31Z"
  106      run_id: 2026-12-20T1406Z-audit
  107      type: correction
  108      summary: >
  109        Vates says a compromise can lead to code execution on managed pools and root on XCP-ng nodes, states
  110        that a threat actor exploits the flaw and gives campaign detection steps for files the actor wrote
  111        on XCP-ng hosts; the CVE record lists only the 5.213.0 build below 5.213.1 as affected on the latest
  112        channel, and the project's GitHub advisory does not restate the exploitation.
  113      fields: [body, cves, headline, priority, sourcing_note, summary, title]
  114  migrated_from: null
  115  ---
  116  
  117  Vates published advisory VSA-2026-062 on 2026-11-10, rated Critical, for Xen Orchestra and the Xen Orchestra Appliance (XOA), the web management plane for XCP-ng pools; the flaw is tracked as CVE-2026-133469, CVSS 3.1 9.8 ([Vates, 2026-11-10](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/); [ENISA EUVD, 2026-11-23](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-133254)). Vates says a threat actor is actively exploiting the flaw, that an adversary can bypass authentication and act with Admin privilege, and that a compromise can lead to arbitrary code execution on managed pools and a full takeover of XCP-ng nodes as root ([Vates, 2026-11-10](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/)). The mechanism, per Vates: the REST cookie parser turns an authenticationToken cookie of j:%7B%7D into an empty object, the REST authentication path hands that object to the token provider without requiring a string, the token lookup treats it as unfiltered and returns the first token, and the provider authenticates as that token's owner if the token has not expired; the authenticated token-listing route then returns reusable login token ids ([Vates, 2026-11-10](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/)). The attacker needs network reach to the interface and an unexpired first token in the Xen Orchestra token store, and no credentials or user interaction; the attacker does not choose which token the lookup returns ([Xen Orchestra GitHub advisory, 2026-11-20](https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-2r3w-c2vx-fv5g)).
  118  
  119  Xen Orchestra before 6.9.2 (stable) and before 6.10.1 (latest) is affected, and the fixes are xo-server 5.211.2 on the stable channel and 5.213.1 on the latest channel; Vates strongly recommends that a source install move to the latest master ([Vates, 2026-11-10](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/)). The CVE record names the same fixed releases, 6.9.2 and 6.10.1, and states the flaw is actively exploited in the wild ([ENISA EUVD, 2026-11-23](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-133254)); BleepingComputer named 6.9.1 and 6.10.0 as the fixed releases, which the CVE record contradicts ([BleepingComputer, 2026-11-10](https://www.bleepingcomputer.com/news/security/critical-xen-orchestra-auth-bypass-flaw-exploited-to-hijack-vm-servers/)).
  120  
  121  **Exposure:** any Xen Orchestra or XOA instance below those versions whose web or REST port is reachable from an untrusted network; Vates' first mitigation is a dedicated management network, never the internet ([Vates, 2026-11-10](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/)).
  122  
  123  **Detection:** a successful exploit leaves no Xen Orchestra log, so the signal is on the wire or at a reverse proxy: HTTP requests whose authenticationToken cookie is an empty JSON object in the encoded or the literal form, and Vates warns that a rule written as a regular expression can be bypassed with other encodings ([Vates, 2026-11-10](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/)). On the XCP-ng hosts Vates lists a VM that sends its serial console to a file, a VM with an unexpected name, cron files written by the actor and the dynamic-linker preload file, and says these cover only the known campaign, so their absence does not prove a clean host ([Vates, 2026-11-10](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/)).
  124  
  125  **Defender takeaway:** update now and take the interface off any untrusted network; for an instance that was exposed, treat the stack as possibly compromised, rotate every secret it held (backup remotes, the root and pool secrets, user and OTP secrets, mail-server passwords) and reinstall where compromise is confirmed ([Vates, 2026-11-10](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/)).
  126  
  127  ## Improvement — 2026-11-24T04:29:11Z
  128  
  129  GitHub, as numbering authority, published CVE-2026-133469 for this flaw on 2026-11-23 with CVSS 3.1 9.8; the record states that it is actively exploited in the wild and fixed in 6.9.2 and 6.10.1, the same releases Vates names, and lists xo-server before 5.211.2 and the 5.213.0 build below 5.213.1 as affected ([ENISA EUVD, 2026-11-23](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-133254)). The project's own advisory, published on 2026-11-20, gives the root cause in the REST cookie parser and the token lookup, and the prerequisite: authentication succeeds only if the token returned first is unexpired and belongs to an existing user, and a successful request returns reusable login token ids ([Xen Orchestra GitHub advisory, 2026-11-20](https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-2r3w-c2vx-fv5g)). The advisory includes a one-request proof of concept, so the technique is public ([Xen Orchestra GitHub advisory, 2026-11-20](https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-2r3w-c2vx-fv5g)).
  130  
  131  ## Correction — 2026-12-20T15:36:31Z
  132  
  133  Vates writes that a Xen Orchestra compromise can lead to code execution on managed pools and a full XCP-ng node takeover as root, and states that a threat actor exploits the flaw; its detection steps for this campaign look for files the actor wrote on XCP-ng hosts, though it does not state in prose that the exploitation reached root ([Vates, 2026-11-10](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/)). On the latest channel the CVE record lists xo-server 5.213.0 below 5.213.1 as affected, not every build before 5.213.1 ([ENISA EUVD, 2026-11-23](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-133254)). The project's GitHub advisory gives the root cause and a proof of concept but does not mention exploitation in the wild ([Xen Orchestra GitHub advisory, 2026-11-20](https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-2r3w-c2vx-fv5g)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "CVE-2026-133469,[-Vates-] Xen Orchestra (VSA-2026-062): [-a crafted-]{+an+} empty-object login cookie bypasses [-authentication and is exploited-]{+authentication; exploited, can lead+} to[-take over-] XCP-ng [-hosts; fixed in xo-server 5.213.1 and 5.211.2-]{+host takeover+} (CVSS[-3.1-] 9.8)"
headline: [-"Xen-]{+"Exploited Xen+} Orchestra auth bypass [-is exploited: Admin and-]{+can lead to+} root on XCP-ng hosts; update xo-server to 5.213.1 or 5.211.2"
@@ -7 +7 @@ summary: >
… VSA-2026-062 of 2026-11-10 rates Critical an authentication bypass in Xen [-Orchestra and the Xen Orchestra Appliance,-]{+Orchestra,+} the web management plane for XCP-ng pools: a login cookie … as the owner of the first stored token, giving Admin [-rights,-]{+rights and, per Vates, a path to+} code execution on managed pools and root on XCP-ng nodes. …
@@ -12 +12 @@ run_id: 2026-11-11T0256Z-intel
priority: [-notable-]{+high+}
@@ -28 +28 @@ cves:
… (stable) and before 6.10.1 (latest); xo-server before 5.211.2 (stable) and [-before 5.213.1 (latest)"-]{+5.213.0 (latest, fixed in 5.213.1)"+}
@@ -73 +73 @@ sourcing_note: >
… is first-hand for its own product and states the exploitation;[-its project's GitHub advisory and-] the CVE record published by GitHub as numbering authority [-restate it-]{+restates it,+} and [-add-]{+the project's GitHub advisory adds+} the root cause and [-the CVE id,-]{+a proof of concept,+} and no third-party telemetry or victim count exists. BleepingComputer's release …
@@ -104,0 +105,9 @@ updates:
  {+- at: "2026-12-20T15:36:31Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Vates says a compromise can lead to code execution on managed pools and root on XCP-ng nodes, states+}
{+      that a threat actor exploits the flaw and gives campaign detection steps for files the actor wrote+}
{+      on XCP-ng hosts; the CVE record lists only the 5.213.0 build below 5.213.1 as affected on the latest+}
{+      channel, and the project's GitHub advisory does not restate the exploitation.+}
{+    fields: [body, cves, headline, priority, sourcing_note, summary, title]+}
@@ -110 +119 @@ Vates published advisory VSA-2026-062 on 2026-11-10, rated Critical, for Xen Orc
… on the stable channel and 5.213.1 on the latest channel; {+Vates strongly recommends that+} a source install[-must-] move to the latest master ([Vates, 2026-11-10](https://docs.vates.tech/security-advisories/advisories/2026/vates-sa-2026-062/)). The CVE record …
@@ -120 +129,5 @@ Xen Orchestra before 6.9.2 (stable) and before 6.10.1 (latest) is affected, and
… same releases Vates names, and lists xo-server before 5.211.2 and {+the 5.213.0 build below+} 5.213.1 as affected ([ENISA EUVD, 2026-11-23](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-133254)). The project's own advisory, …

{+## Correction — 2026-12-20T15:36:31Z+}

{+Vates writes that a Xen Orchestra compromise can lead to code execution … (109 words, whole in the current state above) … does not mention exploitation in the wild ([Xen Orchestra GitHub advisory, 2026-11-20](https://github.com/vatesfr/xen-orchestra/security/advisories/GHSA-2r3w-c2vx-fv5g)).+}

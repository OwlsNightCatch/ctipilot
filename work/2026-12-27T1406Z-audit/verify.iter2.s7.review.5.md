# review entries/2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 5/6, evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2025-25249 — Fortinet FortiOS/FortiSwitchManager: unauthenticated CAPWAP heap overflow, exploited since at least July to install the PivotC2 RAT"
    5  headline: "Attackers exploit a Fortinet CAPWAP flaw patched in January to install PivotC2, a RAT built for FortiGate"
    6  summary: >
    7    CISA added CVE-2025-25249 to its Known Exploited Vulnerabilities catalog on
    8    2026-09-09: an unauthenticated heap overflow in the CAPWAP daemon that
    9    FortiOS and FortiSwitchManager use to manage wireless access points.
   10    SOCRadar reports a likely Russian-speaking operator has exploited it since
   11    at least July 2026, targeting more than 30,000 IP addresses and infecting 178
   12    FortiGate devices with PivotC2, a RAT that harvests device credential stores.
   13  discovered_at: "2026-09-10T04:30:00Z"
   14  updated_at: null
   15  event_date: "2026-09-09"
   16  run_id: 2026-09-10T0410Z-intel
   17  priority: high
   18  immediate_action: null
   19  tags: [vulnerabilities, actively-exploited, cisa-kev, rce, pre-auth]
   20  regions: [global]
   21  sectors: [public-sector]
   22  entities: ["product:fortinet-fortios", "malware:pivotc2"]
   23  techniques: [T1190, T1071.001, T1090, T1046, T1552.001, T1021.001, T1059.001, T1055.002, T1027, T1567.002]
   24  affected_products: ["Fortinet FortiOS", "Fortinet FortiSwitchManager", "Fortinet FortiSASE"]
   25  cves:
   26    - id: CVE-2025-25249
   27      cvss: "8.1"
   28      epss: "0.0076"
   29      type: rce
   30      vector: zero-click
   31      auth: pre-auth
   32      status: [exploited, cisa-kev, patch-available]
   33      affected: "FortiOS 6.4 (all), 7.0.0-7.0.17, 7.2.0-7.2.11, 7.4.0-7.4.8, 7.6.0-7.6.3; FortiSwitchManager 7.0.0-7.0.5, 7.2.0-7.2.6; FortiSASE 25.1.a.2, 25.2.b"
   34      fixed: "FortiOS 7.0.18, 7.2.12, 7.4.9, 7.6.4; FortiSwitchManager 7.0.6, 7.2.7; no fixed FortiOS 6.4 build in the vendor advisory; FortiSASE remediated by Fortinet, no customer action"
   35  sources:
        … 2 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 36-43
   44    - url: "https://fortiguard.fortinet.com/psirt/FG-IR-25-084"
   45      publisher: "Fortinet PSIRT (FG-IR-25-084)"
   46      date: "2026-01-13"
   47      role: primary
        … 3 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 48-59
   60  closed_sources: []
   61  evidence:
        … 3 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 62-67
   68  verification: multi-source
   69  sourcing_note: "The campaign, its figures and the likely Russian-speaking operator rest on SOCRadar alone. CVSS is the 8.1 that Fortinet assigned, while SOCRadar prints 9.8, and the FortiSASE status comes from Fortinet's CVE record."
   70  confidence: high
   71  references: []
   72  deep_dive: false
   73  deep_dive_category: null
   74  org_triage: null
   75  classification:
   76    reliability: C
   77    credibility: 2
   78  watchlist_hit: false
   79  actions:
   80    - "Patch every internet-facing FortiGate and FortiSwitchManager to 7.6.4, 7.4.9, 7.2.12 or 7.0.18 (FortiSwitchManager 7.2.7, 7.0.6), or until then remove the fabric access from untrusted interfaces. Where CAPWAP (UDP 5246) was reachable before, check for an implant, rebuild an infected device or restore it from a known-good state, and only then rotate VPN, LDAP and admin credentials."
   81  updates:
   82    - at: "2026-12-31T07:44:21Z"
   83      run_id: 2026-12-27T1406Z-audit
   84      type: correction
   85      summary: >
   86        SOCRadar counts more than 30,000 targeted addresses and 178 infected devices, not 30,000 exploited
   87        ones. Rebuild or restore a compromised device before you rotate its credentials. Fortinet lists no
   88        fix for FortiOS 6.4.
   89      fields: [actions, body, cves, headline, sources, sourcing_note, summary, title]
   90  migrated_from: null
   91  ---
   92  
   93  CISA added CVE-2025-25249 to its Known Exploited Vulnerabilities catalog on 2026-09-09 ([CISA, 2026-09-09](https://www.cisa.gov/news-events/alerts/2026/09/09/cisa-adds-four-known-exploited-vulnerabilities-catalog)). It is a heap-based buffer overflow in the `cw_acd` daemon, which manages wireless access points over CAPWAP and listens on UDP 5246 ([SOCRadar, 2026-09-08](https://socradar.io/blog/cve-2025-25249-pivotc2-fortigate-rat)). SOCRadar's Threat Research Unit reports, with high confidence, that a likely Russian-speaking financially motivated operator has exploited the flaw since at least July 2026, targeting more than 30,000 FortiGate IP addresses and infecting 178 devices ([SOCRadar, 2026-09-08](https://socradar.io/blog/cve-2025-25249-pivotc2-fortigate-rat)). The exploit fingerprints a target's CAPWAP Discovery Response to leak memory pointers and defeat ASLR, matches the reported hardware/software revision against a hardcoded table of thirteen FortiGate and two FortiAP models on FortiOS 7.4.0-7.4.8, then grooms and overflows the daemon's heap-chunk pool via crafted CAPWAP messages to redirect execution ([SOCRadar, 2026-09-08](https://socradar.io/blog/cve-2025-25249-pivotc2-fortigate-rat)). Successful exploitation drops PivotC2, an AI-assisted Node.js RAT purpose-built for FortiGate post-exploitation that maintains a persistent multiplexed TLS channel, supports interactive shells and SOCKS5/HTTP tunneling, and — via an autonomous mode — harvests FortiGate configuration files and encrypted credential stores (VPN PSKs, SSL-VPN and LDAP bind credentials, admin accounts) using a device-specific key pulled from the device's own sync file ([SOCRadar, 2026-09-08](https://socradar.io/blog/cve-2025-25249-pivotc2-fortigate-rat)). In two confirmed US intrusions, operators pivoted further with reverse-SSH relays, network scanning, RDP-enablement registry edits for pass-the-hash, a PowerShell script that downloads and XOR-decrypts a payload before injecting it into `svchost.exe` via `OpenProcess`/`VirtualAllocEx`/`WriteProcessMemory`, and Exchange mailbox exfiltration to attacker-controlled cloud storage ([SOCRadar, 2026-09-08](https://socradar.io/blog/cve-2025-25249-pivotc2-fortigate-rat)). Affected: FortiOS 6.4 through 7.6.3, FortiSwitchManager 7.0-7.2.6, and FortiSASE 25.1.a.2/25.2.b ([GitHub Advisory Database, 2026-09-09](https://github.com/advisories/GHSA-mj8x-m8f5-x4w8)); fixed in FortiOS 7.6.4/7.4.9/7.2.12/7.0.18 and FortiSwitchManager 7.2.7/7.0.6 ([SOCRadar, 2026-09-08](https://socradar.io/blog/cve-2025-25249-pivotc2-fortigate-rat)). Fortinet's advisory names no released fix for FortiOS 6.4, and it gives a workaround: remove the "fabric" access from each interface, or block UDP 5246 to 5249 with a local-in policy ([Fortinet PSIRT, 2026-01-13](https://fortiguard.fortinet.com/psirt/FG-IR-25-084)).
   94  
   95  **Triage:** PivotC2 keeps one outbound TLS connection open to its server and sends a heartbeat every 30 seconds by default ([SOCRadar, 2026-09-08](https://socradar.io/blog/cve-2025-25249-pivotc2-fortigate-rat)). A long-lived TLS session from the FortiGate itself to an address that belongs to neither Fortinet nor a service you configured is the sign to follow up.
   96  
   97  **Defender takeaway:** the patch does not remove an implant that is already running, so credentials rotated on an infected FortiGate can be harvested again. Rebuild an infected device or restore it from a known-good state first, then rotate VPN pre-shared keys, SSL-VPN and LDAP bind credentials and admin passwords ([SOCRadar, 2026-09-08](https://socradar.io/blog/cve-2025-25249-pivotc2-fortigate-rat)).
   98  
   99  ## Correction — 2026-12-31T07:44:21Z
  100  
  101  SOCRadar counts more than 30,000 targeted addresses and 178 infected devices, not 30,000 exploited ones. It says to rebuild a compromised device or restore it from a known-good state, and then to rotate the credentials ([SOCRadar, 2026-09-08](https://socradar.io/blog/cve-2025-25249-pivotc2-fortigate-rat)). Fortinet gives a workaround for devices that cannot be patched yet, lists no released fix for FortiOS 6.4, and still marks the flaw as not known to be exploited ([Fortinet PSIRT, 2026-01-13](https://fortiguard.fortinet.com/psirt/FG-IR-25-084)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "CVE-2025-25249 — Fortinet FortiOS/FortiSwitchManager: unauthenticated CAPWAP heap [-overflow added to CISA KEV, actively-]{+overflow,+} exploited since {+at least+} July [-via-]{+to install+} the PivotC2 RAT"
headline: [-"A months-old-]{+"Attackers exploit a+} Fortinet CAPWAP [-bug reaches CISA KEV alongside an AI-assisted post-exploitation-]{+flaw patched in January to install PivotC2, a+} RAT built[-specifically-] for FortiGate"
@@ -11,2 +11,2 @@ summary: >
  at least July [-2026 against over-]{+2026, targeting more than+} 30,000 {+IP addresses and infecting 178+}
  FortiGate [-IPs, dropping-]{+devices with+} PivotC2, [-an-]
[-  AI-assisted-]{+a+} RAT that harvests device credential stores.
@@ -34 +34 @@ cves:
    fixed: "FortiOS 7.0.18, 7.2.12, 7.4.9, 7.6.4; FortiSwitchManager 7.0.6, [-7.2.7 (no confirmed-]{+7.2.7; no+} fixed [-FortiSASE-]{+FortiOS 6.4+} build in [-sources reached this run)"-]{+the vendor advisory; FortiSASE remediated by Fortinet, no customer action"+}
@@ -43,0 +44,4 @@ sources:
  {+- url: "https://fortiguard.fortinet.com/psirt/FG-IR-25-084"+}
{+    publisher: "Fortinet PSIRT (FG-IR-25-084)"+}
{+    date: "2026-01-13"+}
{+    role: primary+}
@@ -65 +69 @@ verification: multi-source
sourcing_note: [-"Three different-]{+"The campaign, its figures and the likely Russian-speaking operator rest on SOCRadar alone.+} CVSS[-3.1 base scores are in circulation for this CVE: NVD's own analyst-assigned score-] is[-9.8, matching SOCRadar's cited figure;-] the[-CNA/GHSA-published score (Fortinet PSIRT via GHSA-mj8x-m8f5-x4w8) is 8.1; ENISA EUVD's temporal score is 7.4. The CNA-published-] 8.1[-is used here per the primary-source hierarchy, and the three-way discrepancy is disclosed rather than silently resolved. Fortinet's own PSIRT advisory (FG-IR-25-084) could not be fetched despite three attempted transports; fixed-version data is corroborated instead via SentinelOne's and SOCRadar's citations of-] that [-advisory. **Contradiction:** GHSA states affected FortiSASE versions as 25.1.a.2 and 25.2.b; SentinelOne independently states FortiSASE versions 25.1.39-]{+Fortinet assigned, while SOCRadar prints 9.8,+} and[-25.1.51 — a different version-naming scheme for the same product line neither this entry nor-] the[-two sources reconcile. The GHSA-stated-] FortiSASE [-versions are recorded as the affected range since GHSA is the CNA-linked record; the SentinelOne figures are disclosed here rather than silently dropped. The exploitation narrative (PivotC2, the 30,000-target/178-infected figures, the Russian-speaking-operator attribution) rests solely on SOCRadar, which sources.json rates reliability C for its own reporting; GHSA and SentinelOne corroborate only the underlying CVE/version facts, not the campaign detail. Reliability set to C to match SOCRadar's own rated reliability rather than the higher-rated corroborating sources, since the substantive narrative is SOCRadar's alone; credibility reflects a single technical assessor with several publishers."-]{+status comes from Fortinet's CVE record."+}
@@ -76,2 +80,10 @@ actions:
  - "Patch every internet-facing [-FortiGate/FortiSwitchManager-]{+FortiGate and FortiSwitchManager+} to {+7.6.4, 7.4.9, 7.2.12 or 7.0.18 (FortiSwitchManager 7.2.7, 7.0.6), or until then remove+} the [-fixed builds now, and on any device that exposed-]{+fabric access from untrusted interfaces. Where+} CAPWAP (UDP 5246) [-to-]{+was reachable before, check for+} an [-untrusted network before patching, rotate VPN PSKs, SSL-VPN-]{+implant, rebuild an infected device or restore it from a known-good state,+} and {+only then rotate VPN,+} LDAP[-bind credentials-] and admin [-passwords rather than relying on the patch alone — PivotC2's autonomous mode is built to harvest exactly those credential stores."-]{+credentials."+}
updates:
  [-[]-]{+- at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      SOCRadar counts more than 30,000 targeted addresses and 178 infected devices, not 30,000 exploited+}
{+      ones. Rebuild or restore a compromised device before you rotate its credentials. Fortinet lists no+}
{+      fix for FortiOS 6.4.+}
{+    fields: [actions, body, cves, headline, sources, sourcing_note, summary, title]+}
@@ -81 +93,5 @@ migrated_from: null
CISA added CVE-2025-25249 to its Known Exploited Vulnerabilities catalog on [-2026-09-09:-]{+2026-09-09 ([CISA, 2026-09-09](https://www.cisa.gov/news-events/alerts/2026/09/09/cisa-adds-four-known-exploited-vulnerabilities-catalog)). It is+} a heap-based buffer overflow in the `cw_acd` [-CAPWAP daemon that FortiOS and FortiSwitchManager use to manage-]{+daemon, which manages+} wireless access [-points, listening unauthenticated-]{+points over CAPWAP and listens+} on UDP 5246 [-([CISA, 2026-09-09](https://www.cisa.gov/news-events/alerts/2026/09/09/cisa-adds-four-known-exploited-vulnerabilities-catalog)).-]{+([SOCRadar, 2026-09-08](https://socradar.io/blog/cve-2025-25249-pivotc2-fortigate-rat)).+} SOCRadar's Threat Research Unit reports, with high confidence, that a … 2026-09-08](https://socradar.io/blog/cve-2025-25249-pivotc2-fortigate-rat)). Affected: FortiOS 6.4 through 7.6.3, FortiSwitchManager 7.0-7.2.6, and FortiSASE [-25.1.a.2/25.2.b;-]{+25.1.a.2/25.2.b ([GitHub Advisory Database, 2026-09-09](https://github.com/advisories/GHSA-mj8x-m8f5-x4w8));+} fixed in FortiOS 7.6.4/7.4.9/7.2.12/7.0.18 and FortiSwitchManager [-7.2.7/7.0.6, with-]{+7.2.7/7.0.6 ([SOCRadar, 2026-09-08](https://socradar.io/blog/cve-2025-25249-pivotc2-fortigate-rat)). Fortinet's advisory names+} no [-confirmed fixed FortiSASE build in-]{+released fix for FortiOS 6.4, and it gives a workaround: remove the "fabric" access from each interface, or block UDP 5246 to 5249 with a local-in policy ([Fortinet PSIRT, 2026-01-13](https://fortiguard.fortinet.com/psirt/FG-IR-25-084)).+}

{+**Triage:** PivotC2 keeps one outbound TLS connection open to its server and … (49 words, whole in the current state above) … Fortinet nor a service you configured is the sign to follow up.+}

{+**Defender takeaway:**+} the [-sources reached this run.-]{+patch does not remove an implant that is already running, so credentials … (48 words, whole in the current state above) … pre-shared keys, SSL-VPN and LDAP bind credentials and admin passwords ([SOCRadar, 2026-09-08](https://socradar.io/blog/cve-2025-25249-pivotc2-fortigate-rat)).+}
@@ -83 +99 @@ CISA added CVE-2025-25249 to its Known Exploited Vulnerabilities catalog on 2026
[-**Defender takeaway:** any FortiGate that exposed CAPWAP to the internet or an untrusted network segment before patching should be treated as a potential credential-harvesting target, not only a code-execution target-]{+## Correction+} — [-rotate VPN PSKs, SSL-VPN and LDAP bind credentials and admin passwords on affected devices rather than relying on the patch alone.-]{+2026-12-31T07:44:21Z+}
@@ -85 +101 @@ CISA added CVE-2025-25249 to its Known Exploited Vulnerabilities catalog on 2026
[-**Triage:** an unexplained outbound TLS connection-]{+SOCRadar counts more than 30,000 targeted addresses and 178 infected devices, not 30,000 exploited ones. It says to rebuild a compromised device or restore it+} from a [-FortiGate management interface-]{+known-good state, and then+} to {+rotate the credentials ([SOCRadar, 2026-09-08](https://socradar.io/blog/cve-2025-25249-pivotc2-fortigate-rat)). Fortinet gives+} a [-non-Fortinet destination, sustained over hours with periodic small keepalive-sized packets, is-]{+workaround for devices that cannot be patched yet, lists no released fix for FortiOS 6.4, and still marks+} the [-multiplexed C2 channel's signature; normal FortiGate outbound traffic is FortiGuard update/telemetry to Fortinet's own infrastructure,-]{+flaw as+} not [-a persistent operator-controlled tunnel.-]{+known to be exploited ([Fortinet PSIRT, 2026-01-13](https://fortiguard.fortinet.com/psirt/FG-IR-25-084)).+}

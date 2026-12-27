# review entries/2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no.md against a524ab42f83f5994aa1fa779d9f8cf4cbb486ee2 for 2026-12-27T0355Z-intel: current state and every change whole; collapsed: sources 3/4, evidence 2/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-126983, SMB 3.1.1 AES-GMAC signing: nonce reuse could let an on-path attacker forge signed traffic (CVSS 7.4)"
    5  headline: "SMB signing flaw reported exploited; Windows has no update, so apply the mitigations now"
    6  summary: >
    7    CSIRT Italia reports active exploitation of CVE-2026-126983, an SMB 3.1.1 AES-GMAC signing flaw that could let an on-path attacker forge signed traffic. Windows has no update as of 27 December; apply Microsoft's mitigations.
    8  discovered_at: "2026-12-25T04:26:00Z"
    9  updated_at: "2026-12-27T04:37:35Z"
   10  event_date: "2026-12-23"
   11  run_id: 2026-12-25T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, no-patch, actively-exploited]
   15  regions: [global]
   16  sectors: [public-sector, technology]
   17  entities: ["product:microsoft-windows", "product:samba"]
   18  techniques: [T1557, T1565.002]
   19  affected_products: ["Microsoft Windows", "Samba"]
   20  cves:
   21    - id: CVE-2026-126983
   22      cvss: "7.4"
   23      epss: null
   24      type: logic-flaw
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, poc-public, no-patch, mitigation-only]
   28      affected: "Windows 11 24H2 to 26H2 (CSIRT Italia also lists 23H2), Windows Server 2022 and 2025; Samba since 4.15.0"
   29      fixed: "Samba 4.25.3, 4.24.10, 4.23.14; no Windows update as of 2026-12-27"
   30  sources:
        … 3 sources record(s) unchanged since a524ab42f83f5994aa1fa779d9f8cf4cbb486ee2, lines 31-42
   43    - url: "https://www.acn.gov.it/portale/w/rilevato-sfruttamento-attivo-in-rete-della-cve-2026-126983-presente-nel-protocollo-smb"
   44      publisher: "CSIRT Italia (ACN)"
   45      date: "2026-12-26"
   46      role: corroborating
   47  closed_sources: []
   48  evidence:
        … 2 evidence record(s) unchanged since a524ab42f83f5994aa1fa779d9f8cf4cbb486ee2, lines 49-52
   53    - quote: "Active exploitation of CVE-2026-126983, present in the SMB protocol, has been detected on the network. (translated from Italian)"
   54      original: "Rilevato sfruttamento attivo in rete della CVE-2026-126983 presente nel protocollo SMB"
   55      publisher: "CSIRT Italia (ACN)"
   56      source_url: "https://www.acn.gov.it/portale/w/rilevato-sfruttamento-attivo-in-rete-della-cve-2026-126983-presente-nel-protocollo-smb"
   57  verification: multi-source
   58  sourcing_note: >
   59    Exploitation rests on CSIRT Italia's alert; Microsoft's advisory records none.
   60  confidence: high
   61  references: ["2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure"]
   62  deep_dive: false
   63  deep_dive_category: null
   64  org_triage: null
   65  classification:
   66    reliability: A
   67    credibility: 1
   68  watchlist_hit: false
   69  actions:
   70    - "Windows: enforce SMB encryption on servers (Set-SmbServerConfiguration -EncryptData $true) and clients (RequireEncryption), then reboot to cover open sessions; encryption is the only option for SMB over RDMA and shuts out clients without SMB 3.0. Elsewhere, removing AES-GMAC from the client and server signing orders also works, after a reboot."
   71    - "Upgrade Samba to 4.25.3, 4.24.10 or 4.23.14, or set server smb3 signing algorithms = -AES-128-GMAC with the matching client option."
   72  updates:
   73    - at: "2026-12-27T04:37:35Z"
   74      run_id: 2026-12-27T0355Z-intel
   75      type: update
   76      change:
   77        kind: exploited
   78        line: CSIRT Italia reports active exploitation. Apply the Windows SMB mitigations now instead of waiting for the update.
   79      summary: >
   80        CSIRT Italia reports active exploitation of CVE-2026-126983 and names no actor or victim.
   81        Microsoft's advisory, read on 27 December, still marks it "Exploited: No" and lists no Windows
   82        update.
   83      fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags]
   84  migrated_from: null
   85  ---
   86  
   87  SMB 3.1.1 derives the AES-GMAC signing nonce from the message id, which restarts when a session is bound to another connection under the same signing key, so nonces repeat. An attacker who intercepts a session that negotiated AES-GMAC could then forge signed requests and responses and read, modify or delete files the user can access, with no server account ([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)).
   88  
   89  CSIRT Italia reports active exploitation and names no actor or victim ([CSIRT Italia, 2026-12-26](https://www.acn.gov.it/portale/w/rilevato-sfruttamento-attivo-in-rete-della-cve-2026-126983-presente-nel-protocollo-smb)). Microsoft's advisory still marks the flaw "Exploited: No" and says a security update is in development ([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)). Samba shipped releases without AES-GMAC signing, and a proof of concept was discussed publicly ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)); updating Samba does not fix Windows ([The Hacker News, 2026-12-24](https://thehackernews.com/2026/12/microsoft-warns-of-unpatched-smb-flaw.html)).
   90  
   91  **Exposure:** Microsoft marks Windows 11 24H2, 25H2, 26H1 and 26H2 and Server 2022 and 2025 known affected and lists 23H2 without a status; sessions that do not negotiate AES-GMAC signing are not exposed ([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)). CSIRT Italia lists 23H2 among versions awaiting a fix ([CSIRT Italia, 2026-12-26](https://www.acn.gov.it/portale/w/rilevato-sfruttamento-attivo-in-rete-della-cve-2026-126983-presente-nel-protocollo-smb)). Samba is affected in all versions since 4.15.0 ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)).
   92  
   93  **Detection:** an on-path attacker can reset a secondary SMB connection so the client reconnects and binds again, provoking further nonce reuse; look for repeated resets followed by new session binds ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)). No indicator of the reported exploitation is published.
   94  
   95  **Triage:** ordinary network faults also drop and re-establish secondary channels, so weigh resets against other loss on the same path ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)).
   96  
   97  **Defender takeaway:** disabling SMB Multichannel also mitigates on Windows, and port 445 should reach only trusted segments ([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)). On Samba, disabling Multichannel does not protect ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)).
   98  
   99  ## Update — 2026-12-27T04:37:35Z
  100  
  101  CSIRT Italia reports active exploitation of CVE-2026-126983 and names no actor or victim ([CSIRT Italia, 2026-12-26](https://www.acn.gov.it/portale/w/rilevato-sfruttamento-attivo-in-rete-della-cve-2026-126983-presente-nel-protocollo-smb)). Microsoft's advisory, read on 27 December, still marks it "Exploited: No" and lists no Windows update ([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)). Apply the SMB mitigations now instead of waiting for the update.

## This fire's changes, word by word (git diff -U0 --word-diff=plain a524ab42f83f5994aa1fa779d9f8cf4cbb486ee2: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-126983, SMB 3.1.1 AES-GMAC signing: nonce reuse could let an on
headline: [-"Unpatched SMB-]{+"SMB+} signing flaw [-could let on-path attackers forge-]{+reported exploited;+} Windows [-file traffic:-]{+has no update, so+} apply [-mitigations"-]{+the mitigations now"+}
@@ -7,5 +7 @@ summary: >
  [-Microsoft published-]{+CSIRT Italia reports active exploitation of CVE-2026-126983,+} an[-advisory for the already public CVE-2026-126983 (CVSS 7.4):-] SMB 3.1.1[-sessions signed with-] AES-GMAC [-can reuse-]
[-  nonces, so-]{+signing flaw that could let+} an {+on-path+} attacker[-intercepting the traffic could-] forge signed [-requests and read, change or delete-]
[-  files the user can access.-]{+traffic.+} Windows [-11 and Windows Server 2022 and 2025 have-]{+has+} no update as of [-25 December 2026; Samba fixed-]
[-  it in 4.25.3, 4.24.10 and 4.23.14. A proof of concept was discussed publicly; no exploitation is-]
[-  reported.-]{+27 December; apply Microsoft's mitigations.+}
@@ -13 +9 @@ discovered_at: "2026-12-25T04:26:00Z"
updated_at: [-null-]{+"2026-12-27T04:37:35Z"+}
@@ -16 +12 @@ run_id: 2026-12-25T0355Z-intel
priority: [-notable-]{+high+}
@@ -18 +14 @@ immediate_action: null
tags: [vulnerabilities, [-no-patch]-]{+no-patch, actively-exploited]+}
@@ -31,3 +27,3 @@ cves:
    status: [-[poc-public,-]{+[exploited, poc-public,+} no-patch, mitigation-only]
    affected: "Windows 11 24H2 to [-26H2,-]{+26H2 (CSIRT Italia also lists 23H2),+} Windows Server 2022 and 2025; Samba since 4.15.0"
    fixed: "Samba 4.25.3, 4.24.10, 4.23.14; no Windows update as of [-2026-12-23"-]{+2026-12-27"+}
@@ -46,0 +43,4 @@ sources:
  {+- url: "https://www.acn.gov.it/portale/w/rilevato-sfruttamento-attivo-in-rete-della-cve-2026-126983-presente-nel-protocollo-smb"+}
{+    publisher: "CSIRT Italia (ACN)"+}
{+    date: "2026-12-26"+}
{+    role: corroborating+}
@@ -52,0 +53,4 @@ evidence:
  {+- quote: "Active exploitation of CVE-2026-126983, present in the SMB protocol, has been detected on the network. (translated from Italian)"+}
{+    original: "Rilevato sfruttamento attivo in rete della CVE-2026-126983 presente nel protocollo SMB"+}
{+    publisher: "CSIRT Italia (ACN)"+}
{+    source_url: "https://www.acn.gov.it/portale/w/rilevato-sfruttamento-attivo-in-rete-della-cve-2026-126983-presente-nel-protocollo-smb"+}
@@ -54 +58,2 @@ verification: multi-source
sourcing_note: [-null-]{+>+}
{+  Exploitation rests on CSIRT Italia's alert; Microsoft's advisory records none.+}
@@ -64,2 +69,15 @@ watchlist_hit: false
actions:
  [-[]-]{+- "Windows: enforce SMB encryption on servers (Set-SmbServerConfiguration -EncryptData $true) and clients … (50 words, whole in the current state above) … from the client and server signing orders also works, after a reboot."+}
{+  - "Upgrade Samba to 4.25.3, 4.24.10 or 4.23.14, or set server smb3 signing algorithms = -AES-128-GMAC with the matching client option."+}
updates:
  [-[]-]{+- at: "2026-12-27T04:37:35Z"+}
{+    run_id: 2026-12-27T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: CSIRT Italia reports active exploitation. Apply the Windows SMB mitigations now instead of waiting for the update.+}
{+    summary: >+}
{+      CSIRT Italia reports active exploitation of CVE-2026-126983 and names no actor or victim.+}
{+      Microsoft's advisory, read on 27 December, still marks it "Exploited: No" and lists no Windows+}
{+      update.+}
{+    fields: [actions, body, cves, evidence, headline, priority, sources, sourcing_note, summary, tags]+}
@@ -69 +87,7 @@ migrated_from: null
… which restarts when a session is bound to another connection [-while-]{+under+} the {+same+} signing [-key stays the same,-]{+key,+} so nonces [-repeat and can reveal the authentication subkey ([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)). Microsoft says an-]{+repeat. An+} attacker who intercepts a session that negotiated AES-GMAC could then forge[-validly-] signed requests and responses and read, modify or delete files the[-signed-in-] user can access, with no {+server+} account [-on the server; it published its-]{+([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)).+}

{+CSIRT Italia reports active exploitation and names no actor or victim ([CSIRT Italia, 2026-12-26](https://www.acn.gov.it/portale/w/rilevato-sfruttamento-attivo-in-rete-della-cve-2026-126983-presente-nel-protocollo-smb)). Microsoft's+} advisory [-on 23 December 2026 with-]{+still marks+} the flaw [-marked as already publicly disclosed, records no exploitation-]{+"Exploited: No"+} and says a security update is in development ([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)). [-Samba, which has the same protocol problem,-]{+Samba+} shipped releases without AES-GMAC [-signing (4.25.3, 4.24.10, 4.23.14)-]{+signing,+} and [-scores the flaw 8.1-]{+a proof of concept was discussed publicly+} ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)); updating Samba does not fix Windows ([The Hacker …

[-The flaw was already public:-]{+**Exposure:** Microsoft marks Windows 11 24H2, 25H2, 26H1 and 26H2 and Server 2022 and 2025 known affected and lists 23H2 without+} a [-proof of concept was discussed during review of-]{+status; sessions that do not negotiate+} AES-GMAC signing [-patches for-]{+are not exposed ([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)). CSIRT Italia lists 23H2 among versions awaiting a fix ([CSIRT Italia, 2026-12-26](https://www.acn.gov.it/portale/w/rilevato-sfruttamento-attivo-in-rete-della-cve-2026-126983-presente-nel-protocollo-smb)). Samba is affected in all versions since 4.15.0 ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)).+}

{+**Detection:** an on-path attacker can reset a secondary SMB connection so+} the [-Linux kernel's ksmbd server-]{+client reconnects and binds again, provoking further nonce reuse; look for repeated resets followed by new session binds+} ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)). {+No indicator of the reported exploitation is published.+}
@@ -71 +95 @@ SMB 3.1.1 derives the AES-GMAC signing nonce from the message id, which restarts
[-**Exposure:** Microsoft's update table marks Windows 11 24H2, 25H2, 26H1-]{+**Triage:** ordinary network faults also drop+} and [-26H2 and Windows Server 2022 and 2025 as known affected, and lists Windows 11 23H2 without a status; sessions that do not negotiate AES-GMAC signing are not exposed,-]{+re-establish secondary channels,+} so [-inventory which systems negotiate it and which use SMB over RDMA ([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)). Samba is affected in all versions since 4.15.0-]{+weigh resets against other loss on the same path+} ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)).
@@ -73 +97 @@ SMB 3.1.1 derives the AES-GMAC signing nonce from the message id, which restarts
[-**Detection:** An on-path attacker can reset a secondary-]{+**Defender takeaway:** disabling+} SMB [-connection so the client reconnects-]{+Multichannel also mitigates on Windows,+} and [-binds again, which provokes further nonce reuse; repeated resets followed by new session binds are worth a look-]{+port 445 should reach only trusted segments ([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)). On Samba, disabling Multichannel does not protect+} ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)).
@@ -75 +99 @@ SMB 3.1.1 derives the AES-GMAC signing nonce from the message id, which restarts
[-**Triage:** Ordinary network faults also drop and re-establish secondary channels, so weigh resets against other loss on the same path ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)).-]{+## Update — 2026-12-27T04:37:35Z+}
@@ -77 +101 @@ SMB 3.1.1 derives the AES-GMAC signing nonce from the message id, which restarts
[-**Defender takeaway:** Until Windows is fixed, enforce SMB encryption (`Set-SmbServerConfiguration -EncryptData $true` on servers, `RequireEncryption` on clients), the only option for SMB over RDMA, where removing AES-GMAC crashes Windows (bug check 0x27); enforced encryption also shuts out clients without SMB 3.0. Elsewhere removing AES-GMAC from the signing algorithm order-]{+CSIRT Italia reports active exploitation of CVE-2026-126983 and names no actor+} or [-disabling SMB Multichannel also works,-]{+victim ([CSIRT Italia, 2026-12-26](https://www.acn.gov.it/portale/w/rilevato-sfruttamento-attivo-in-rete-della-cve-2026-126983-presente-nel-protocollo-smb)). Microsoft's advisory, read on 27 December, still marks it "Exploited: No"+} and [-port 445 should reach only trusted segments-]{+lists no Windows update+} ([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)). [-For Samba, upgrade or set `server smb3 signing algorithms = -AES-128-GMAC` and-]{+Apply+} the [-matching client option; disabling Multichannel does not protect it, because its signed error responses let an attacker choose-]{+SMB mitigations now instead of waiting for+} the [-nonce and force reuse without it ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)).-]{+update.+}

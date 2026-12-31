# review entries/2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 4/6, evidence 3/3, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-126983, SMB 3.1.1 AES-GMAC signing: nonce reuse could let an on-path attacker forge signed traffic (CVSS 7.4)"
    5  headline: "SMB signing flaw reported exploited; Windows has no update, so apply the mitigations now"
    6  summary: >
    7    CSIRT Italia reports active exploitation of CVE-2026-126983, an SMB 3.1.1 AES-GMAC signing flaw that could let an on-path attacker forge signed traffic. Windows has no update as of 27 December; apply Microsoft's mitigations.
    8  discovered_at: "2026-12-25T04:26:00Z"
    9  updated_at: "2026-12-31T04:46:47Z"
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
   29      fixed: "Samba 4.25.3, 4.24.10, 4.23.14; Debian bookworm 2:4.17.12+dfsg-0+deb12u5, trixie 2:4.22.11+dfsg-0+deb13u2; no Windows update as of 2026-12-27"
   30  sources:
        … 4 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 31-46
   47    - url: "https://security-tracker.debian.org/tracker/DLA-5016-1"
   48      publisher: "Debian LTS"
   49      date: "2026-12-29"
   50      role: corroborating
   51    - url: "https://security-tracker.debian.org/tracker/CVE-2026-126983"
   52      publisher: "Debian"
   53      date: "2026-12-29"
   54      role: corroborating
   55  closed_sources: []
   56  evidence:
        … 3 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 57-64
   65  verification: multi-source
   66  sourcing_note: >
   67    Exploitation rests on CSIRT Italia's alert; Microsoft's advisory records none.
   68  confidence: high
   69  references: ["2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure"]
   70  deep_dive: false
   71  deep_dive_category: null
   72  org_triage: null
   73  classification:
   74    reliability: A
   75    credibility: 1
   76  watchlist_hit: false
   77  actions:
   78    - "Windows: enforce SMB encryption on servers (Set-SmbServerConfiguration -EncryptData $true) and clients (RequireEncryption), then reboot to cover open sessions; encryption is the only option for SMB over RDMA and shuts out clients without SMB 3.0. Elsewhere, removing AES-GMAC from the client and server signing orders also works, after a reboot."
   79    - "Upgrade Samba to 4.25.3, 4.24.10 or 4.23.14 (Debian bookworm 2:4.17.12+dfsg-0+deb12u5, trixie 2:4.22.11+dfsg-0+deb13u2), or set server smb3 signing algorithms = -AES-128-GMAC with the matching client option."
   80  updates:
   81  … 2026-12-27T04:37:35Z update: CSIRT Italia reports active exploitation of CVE-2026-126983 and names no actor or victim. Microsoft's advisory, read on 27 December, still marks it "Exploited: No" and lists no Windows update.
   92    - at: "2026-12-31T04:46:47Z"
   93      run_id: 2026-12-31T0355Z-intel
   94      type: update
   95      change:
   96        kind: fix
   97        line: "Debian bookworm now has a fixed Samba package (DLA-5016-1). Windows still has no update: keep the mitigations."
   98      summary: >
   99        Debian has fixes for the Samba side of this flaw, bookworm 2:4.17.12+dfsg-0+deb12u5 and trixie
  100        2:4.22.11+dfsg-0+deb13u2.
  101      fields: [actions, cves, sources, body]
  102  migrated_from: null
  103  ---
  104  
  105  SMB 3.1.1 derives the AES-GMAC signing nonce from the message id, which restarts when a session is bound to another connection under the same signing key, so nonces repeat. An attacker who intercepts a session that negotiated AES-GMAC could then forge signed requests and responses and read, modify or delete files the user can access, with no server account ([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)).
  106  
  107  CSIRT Italia reports active exploitation and names no actor or victim ([CSIRT Italia, 2026-12-26](https://www.acn.gov.it/portale/w/rilevato-sfruttamento-attivo-in-rete-della-cve-2026-126983-presente-nel-protocollo-smb)). Microsoft's advisory still marks the flaw "Exploited: No" and says a security update is in development ([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)). Samba shipped releases without AES-GMAC signing, and a proof of concept was discussed publicly ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)); updating Samba does not fix Windows ([The Hacker News, 2026-12-24](https://thehackernews.com/2026/12/microsoft-warns-of-unpatched-smb-flaw.html)).
  108  
  109  **Exposure:** Microsoft marks Windows 11 24H2, 25H2, 26H1 and 26H2 and Server 2022 and 2025 known affected and lists 23H2 without a status; sessions that do not negotiate AES-GMAC signing are not exposed ([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)). CSIRT Italia lists 23H2 among versions awaiting a fix ([CSIRT Italia, 2026-12-26](https://www.acn.gov.it/portale/w/rilevato-sfruttamento-attivo-in-rete-della-cve-2026-126983-presente-nel-protocollo-smb)). Samba is affected in all versions since 4.15.0 ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)).
  110  
  111  **Detection:** an on-path attacker can reset a secondary SMB connection so the client reconnects and binds again, provoking further nonce reuse; look for repeated resets followed by new session binds ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)). No indicator of the reported exploitation is published.
  112  
  113  **Triage:** ordinary network faults also drop and re-establish secondary channels, so weigh resets against other loss on the same path ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)).
  114  
  115  **Defender takeaway:** disabling SMB Multichannel also mitigates on Windows, and port 445 should reach only trusted segments ([Microsoft, 2026-12-23](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)). On Samba, disabling Multichannel does not protect ([Samba, 2026-12-10](https://www.samba.org/samba/security/CVE-2026-126983.html)).
  116  
  117  ## Update — 2026-12-27T04:37:35Z   … unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, 40 words, lines 117-120
  121  ## Update — 2026-12-31T04:46:47Z
  122  
  123  Debian has fixes for the Samba side of this flaw, bookworm 2:4.17.12+dfsg-0+deb12u5 and trixie 2:4.22.11+dfsg-0+deb13u2 ([Debian, 2026-12-29](https://security-tracker.debian.org/tracker/CVE-2026-126983); [Debian LTS, 2026-12-29](https://security-tracker.debian.org/tracker/DLA-5016-1)). It does not change anything on Windows, whose mitigations stay necessary.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -9 +9 @@ discovered_at: "2026-12-25T04:26:00Z"
updated_at: [-"2026-12-27T04:37:35Z"-]{+"2026-12-31T04:46:47Z"+}
@@ -29 +29 @@ cves:
    fixed: "Samba 4.25.3, 4.24.10, 4.23.14; {+Debian bookworm 2:4.17.12+dfsg-0+deb12u5, trixie 2:4.22.11+dfsg-0+deb13u2;+} no Windows update as of 2026-12-27"
@@ -46,0 +47,8 @@ sources:
  {+- url: "https://security-tracker.debian.org/tracker/DLA-5016-1"+}
{+    publisher: "Debian LTS"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
{+  - url: "https://security-tracker.debian.org/tracker/CVE-2026-126983"+}
{+    publisher: "Debian"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
@@ -71 +79 @@ actions:
  - "Upgrade Samba to 4.25.3, 4.24.10 or [-4.23.14,-]{+4.23.14 (Debian bookworm 2:4.17.12+dfsg-0+deb12u5, trixie 2:4.22.11+dfsg-0+deb13u2),+} or set server smb3 signing algorithms = -AES-128-GMAC with the …
@@ -83,0 +92,10 @@ updates:
  {+- at: "2026-12-31T04:46:47Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: fix+}
{+      line: "Debian bookworm now has a fixed Samba package (DLA-5016-1). Windows still has no update: keep the mitigations."+}
{+    summary: >+}
{+      Debian has fixes for the Samba side of this flaw, bookworm 2:4.17.12+dfsg-0+deb12u5 and trixie+}
{+      2:4.22.11+dfsg-0+deb13u2.+}
{+    fields: [actions, cves, sources, body]+}
@@ -101,0 +120,4 @@ CSIRT Italia reports active exploitation of CVE-2026-126983 and names no actor o

{+## Update — 2026-12-31T04:46:47Z+}

{+Debian has fixes for the Samba side of this flaw, bookworm 2:4.17.12+dfsg-0+deb12u5 and trixie 2:4.22.11+dfsg-0+deb13u2 ([Debian, 2026-12-29](https://security-tracker.debian.org/tracker/CVE-2026-126983); [Debian LTS, 2026-12-29](https://security-tracker.debian.org/tracker/DLA-5016-1)). It does not change anything on Windows, whose mitigations stay necessary.+}

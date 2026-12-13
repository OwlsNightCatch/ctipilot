# review entries/2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 4/5, evidence 4/5, updates 3/4, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "Lazarus burned a Windows AFD.sys zero-day (CVE-2026-68820) on European defence targets — FudModule v3.1 blinds the endpoint, and the C2 is other people's Roundcube and WordPress servers"
    5  headline: "Check Point ties Operation Dream Job's 2026 wave to an exploited kernel zero-day patched on 11 August, with confirmed compromises in France and Germany"
    6  summary: >
    7    Check Point Research published the analysis behind CVE-2026-68820 on 2026-08-11, the sole
    8    exploitation-detected flaw in Microsoft's August Patch Tuesday: a use-after-free race in the
    9    Windows Ancillary Function Driver for WinSock that a DPRK-linked Lazarus intrusion used to reach
   10    SYSTEM and load the FudModule v3.1 kernel rootkit. The delivery is a fake defence-sector job offer
   11    leading to a trojanised PDF viewer or a DLL-sideloading bundle; the command-and-control runs on
   12    compromised Roundcube and WordPress servers, one of them a French victim organisation later reused
   13    to phish others. Check Point records successful targeting in France and Germany, and CISA added the
   14    CVE to its Known Exploited Vulnerabilities catalog the same day.
   15  discovered_at: "2026-08-12T04:44:00Z"
   16  updated_at: null
   17  event_date: "2026-08-11"
   18  run_id: 2026-08-12T0411Z-intel
   19  priority: high
   20  immediate_action: null
   21  tags: [nation-state, espionage, vulnerabilities, zero-day, actively-exploited, priv-esc, cisa-kev, patch-available, phishing]
   22  regions: [europe, global]
   23  sectors: [defense, public-sector, technology]
   24  nexus: [north-korea-nexus]
   25  entities:
   26    - actor:lazarus-group
   27    - campaign:operation-dream-job
   28    - tool:fudmodule
   29    - malware:mistpen
   30    - malware:foresttiger
   31    - malware:troy-backdoor
   32    - tool:relayshell
   33  techniques: [T1566.003, T1204.002, T1608.006, T1574.001, T1027.009, T1140, T1068, T1014, T1685, T1102.002, T1105, T1620, T1055, T1113, T1082, T1057, T1190, T1505.003]
   34  affected_products: ["Microsoft Windows 11", "Roundcube Webmail"]
   35  cves:
   36    - id: CVE-2026-68820
   37      cvss: "7.0"
   38      epss: null
   39      type: priv-esc
   40      vector: local
   41      auth: post-auth
   42      status: [exploited, cisa-kev, patch-available]
   43      affected: "Windows 11 build 26100 (24H2) and build 26200 (25H2) per the exploit's own version check; Microsoft's advisory covers the supported Windows range"
   44      fixed: "August 2026 Patch Tuesday cumulative update (released 2026-08-11)"
   45    - id: CVE-2025-49113
   46      cvss: null
   47      epss: null
   48      type: rce
   49      vector: user-interaction
   50      auth: post-auth
   51      status: [exploited, patch-available, cisa-kev]
   52      affected: "Roundcube Webmail versions vulnerable to the 2025 deserialization flaw — requires authentication with valid Roundcube credentials"
   53      fixed: null
   54  sources:
        … 4 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 55-70
   71    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   72      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   73      date: "2026-02-20"
   74      role: corroborating
   75  closed_sources: []
   76  evidence:
        … 4 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 77-84
   85    - quote: "RoundCube Webmail Deserialization of Untrusted Data Vulnerability"
   86      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   87      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   88  verification: multi-source
   89  sourcing_note: null
   90  confidence: high
   91  references:
   92    - 2026-07-09/unk-masstraction-roundcube-edge-exploitation
   93  deep_dive: true
   94  deep_dive_category: apt-campaign
   95  org_triage: null
   96  classification:
   97    reliability: B
   98    credibility: 1
   99  watchlist_hit: false
  100  actions:
  101    - "Deploy the August 2026 Windows cumulative update to every Windows 11 24H2/25H2 endpoint that handles externally-sourced documents — CVE-2026-68820 is the exploited step that turns a user-level foothold into SYSTEM and removes endpoint visibility."
  102    - "Check every internet-facing Roundcube instance against the vendor's 2025 advisory for CVE-2025-49113 and treat any unpatched hit as a candidate C2 relay node rather than only a mail-data exposure — look for unexpected PHP files in the web root and repeated small POSTs to plausible-looking static-asset paths."
  103  updates:
  104  … 2026-08-28T07:00:00Z correction internal: The cves[] record for CVE-2025-49113 (Roundcube) inverted the authentication requirement, carrying auth: pre-auth and vector: zero-click. Check Point's own text states exploitation "requires authentication with valid Roundcube credentials" and assesses the actor used leaked credentials to authenticate first; NVD describes the flaw as remote code execution "by authenticated users". The record now carries auth: post-auth and vector: user-interaction, matching the entry's own body text, which already correctly described the access path as combining leaked credentials with the CVE.
  118  … 2026-08-28T15:00:00Z improvement internal: v4.2 migration: the 2026-08-28 metadata correction (CVE-2025-49113 auth/vector fields) converted to an internal record — reader-facing section removed, updated_at recomputed (null: no update-type record).
  127  … 2026-10-11T14:55:23Z improvement internal: Adds a reference to the earlier entry that shares a CVE with this one; the two are distinct findings (different campaigns or developments), so they are linked rather than merged.
  134    - at: "2026-12-13T14:33:23Z"
  135      run_id: 2026-12-13T1406Z-audit
  136      type: update
  137      internal: true
  138      summary: >
  139        CISA lists CVE-2025-49113 in its Known Exploited Vulnerabilities catalog, which the CVE status now
  140        records. The Triage paragraph moved ahead of the Defender takeaway, the contract order, with no word
  141        changed.
  142      fields: [body, cves, sources, evidence]
  143  migrated_from: null
  144  ---
  145  
  146  Check Point Research published the technical analysis behind Microsoft's only exploitation-detected August Patch Tuesday entry on 2026-08-11, and the campaign behind it lands squarely on European defence organisations: the firm states its latest Operation Dream Job wave "focuses on the defense sector in Europe and India" and records "successful targeting observed in Western Europe, including France and Germany", with a compromised organisation headquartered in France subsequently reused by the operators to send spear-phishing to further targets worldwide ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)). Check Point attributes the campaign to the DPRK-linked Lazarus group and is careful about the entry point: it says the exact method used to approach victims in this wave remains unclear, and only *assesses* — from earlier documented Dream Job activity — that targets were likely approached through professional networking platforms or messaging apps ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)).
  147  
  148  **Background.** Operation Dream Job is a long-running recruitment-lure campaign, and the driver at the centre of this intrusion is repeat ground: Check Point notes that FudModule was reported abusing CVE-2024-38193, a use-after-free in the same `afd.sys` driver, back in 2024, and that this build's post-exploitation behaviour is otherwise close to the FudModule v3 that Gen Digital documented that year — 94 of its hardcoded ETW-provider kill GUIDs match the first 94 entries of Gen's published 95-GUID list, in identical order ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)). What is new is the exploit chain, not the rootkit.
  149  
  150  Two delivery chains run in parallel. In the first, the victim opens an encrypted archive holding a legitimate signed PDF-viewer executable, a malicious `libmupdf.dll` loaded by side-loading, and an encrypted payload carrying a `.pdf` extension; launching the executable displays a decoy document — Check Point's example impersonates a Lockheed Martin job description — while the DLL decrypts and runs the MISTPEN in-memory downloader, which uses the Microsoft Graph API against OneDrive to pull further modules. In the second and newer chain, victims receive offers impersonating the privacy-technology company Enveil and download "SecurityPDF", a trojanised MuPDF-based viewer whose File→Open and drag-and-drop paths were modified to look for a fixed marker string in any opened PDF, XOR-decrypt the embedded payload with a single-byte key, write it to `%TEMP%` and launch it as a child process; that stage reflectively loads the previously undocumented Troy backdoor, a 64-bit DLL with 17 operator commands. Check Point identified at least three websites impersonating Enveil distributing the viewer, some ranking at the top of search results, and states explicitly that Enveil itself was neither targeted nor compromised ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)).
  151  
  152  The privilege-escalation step is the part with a CVE. After reconnaissance and persistence modules confirm the host is worth keeping, MISTPEN loads an in-memory local privilege-escalation module targeting `afd.sys`, the Windows Ancillary Function Driver for WinSock. Microsoft's own record describes the flaw as a use-after-free allowing an authorised attacker to elevate privileges locally, scores it CVSS 7.0 with high attack complexity, and marks it exploited but not publicly disclosed before the patch ([MSRC, 2026-08-11](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-68820)). Check Point withholds full detail but describes the mechanism: the driver keeps a small piece of per-socket state, and under specific concurrent conditions two of its own code paths operate on that state simultaneously without synchronisation, so one path can access memory the other has already released — a race that yields a kernel read/write primitive and then SYSTEM. It confirmed on a fully patched Windows 11 system that this is a distinct, previously undocumented bug rather than the superficially similar CVE-2025-60719, and dates in-the-wild use to at least early July 2026; the sample carries an explicit minimum-version check for build 26100 (24H2) with support for 26200 (25H2). Check Point reported the issue on 28 July, Microsoft confirmed it on 31 July, assigned the CVE on 5 August and fixed it on 11 August ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)). CISA added it to the Known Exploited Vulnerabilities catalog on 2026-08-11 ([CISA, 2026-08-11](https://www.cisa.gov/news-events/alerts/2026/08/11/cisa-adds-three-known-exploited-vulnerabilities-catalog)); Rapid7, writing before that listing appeared, noted the CVSS stayed at 7.0 largely because a stable exploit has to win the race ([Rapid7, 2026-08-11](https://www.rapid7.com/blog/post/em-patch-tuesday-august-2026/)).
  153  
  154  What FudModule v3.1 does with SYSTEM is the reason this matters more than a 7.0 suggests. Check Point records the full telemetry teardown carried over from v3 — process, thread and image notify callbacks, object and registry callbacks, minifilter removal by altitude band, termination of the NT Kernel Logger, crash-dump suppression first — plus privileged-handle forgery and a two-hop spawn through `services.exe` into a SYSTEM `msiexec.exe`. The dedicated Microsoft Defender stage from v3 is gone; Defender is now blinded through the same generic security-product suppression path as any other vendor. The genuinely new capability is Smart App Control tampering: inside that SYSTEM-level `msiexec.exe` child, the remote stub zeroes a code-integrity policy state value and invokes `NtSetSystemInformation` with a specific information class to force an in-place reload of the code integrity policy ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)). The final payload differs by chain — ForestTiger, a backdoor Check Point describes as widely attributed to Lazarus, on the sideloading chain; Troy on the trojanised-viewer chain.
  155  
  156  The command-and-control choice is deliberate and is where a defender's network telemetry has a chance. Rather than attacker-registered infrastructure, the operators run through compromised Roundcube webmail and content-management servers, reaching the Roundcube instances by combining leaked credentials with the already-public CVE-2025-49113, and plant RelayShell, a PHP webshell that repurposes those servers as relay nodes. Check Point's stated reasoning is that defence-sector networks are heavily monitored, so blending into ordinary web traffic beats standing up new domains ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)).
  157  
  158  Detection concepts follow from the mechanics rather than from indicators. The rootkit stage produces a near-simultaneous collapse of kernel-sourced telemetry — callback registrations dropping, ETW providers stopping, minifilters unregistering — and the discriminator is what preceded it: a signed security product's own uninstaller doing this is routine maintenance, the same pattern following a document-viewer process or a SYSTEM `msiexec.exe` spawned two hops from `services.exe` is not. MISTPEN's channel is Microsoft Graph against OneDrive, so the anchor is cloud audit and identity telemetry — an endpoint process that has no business calling Graph authenticating to it — not a network signature, since the destination is legitimate Microsoft infrastructure. On the web-server side, RelayShell never executes operator commands in the request path; it splits into victim and operator modes and passes messages through files on disk, so webshell detections that key on command execution inside the HTTP request will not fire, while repeated small POSTs to a plausible-looking static-asset path plus unexplained file churn in the web root will.
  159  
  160  **Triage:** a burst of ETW provider stops, callback deregistrations and minifilter removals is normal when a security product is being upgraded or uninstalled — check the parent process and the account. A vendor-signed uninstaller running under an admin session at a change window is benign; the same teardown originating from a PDF viewer's process tree, or from a SYSTEM `msiexec.exe` whose grandparent is `services.exe` with no corresponding software-deployment record, is the signal. Similarly, Graph API calls to OneDrive are ubiquitous — the discriminator is the calling process, not the destination.
  161  
  162  **Defender takeaway:** patch the August cumulative update on Windows 11 24H2/25H2 fleets that open externally-sourced documents, and treat any unpatched internet-facing Roundcube instance as candidate attacker relay infrastructure rather than only a mail-exposure problem. The exploitation is targeted at defence and aerospace organisations today, but the rootkit's telemetry teardown is generic and will be reused.

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -51 +51 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -53 +53 @@ cves:
    fixed: [-"Roundcube releases from 2025 — see the vendor advisory; referenced here only as the route onto the C2 relay servers"-]{+null+}
@@ -70,0 +71,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-02-20"+}
{+    role: corroborating+}
@@ -80,0 +85,3 @@ evidence:
  {+- quote: "RoundCube Webmail Deserialization of Untrusted Data Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -84 +90,0 @@ confidence: high
[-update_of: null-]
@@ -127,0 +134,9 @@ updates:
  {+- at: "2026-12-13T14:33:23Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2025-49113 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records. The Triage paragraph moved ahead of the Defender takeaway, the contract order, with no word+}
{+      changed.+}
{+    fields: [body, cves, sources, evidence]+}
@@ -145,2 +159,0 @@ Detection concepts follow from the mechanics rather than from indicators. The ro
[-**Defender takeaway:** patch the August cumulative update on Windows 11 24H2/25H2 fleets that open externally-sourced documents, and treat any unpatched internet-facing Roundcube instance as candidate attacker relay infrastructure rather than only a mail-exposure problem. The exploitation is targeted at defence and aerospace organisations today, but the rootkit's telemetry teardown is generic and will be reused.-]

@@ -147,0 +161,2 @@ Detection concepts follow from the mechanics rather than from indicators. The ro

{+**Defender takeaway:** patch the August cumulative update on Windows 11 24H2/25H2 fleets … (55 words, whole in the current state above) … today, but the rootkit's telemetry teardown is generic and will be reused.+}

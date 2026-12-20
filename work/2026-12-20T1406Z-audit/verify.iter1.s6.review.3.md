# review entries/2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 5/5, evidence 5/5, updates 4/5, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "Lazarus used Windows AFD.sys zero-day CVE-2026-68820 against European defence targets with a new FudModule build and Roundcube and WordPress C2"
    5  headline: "Check Point ties Operation Dream Job's 2026 wave to an exploited kernel zero-day patched on 11 August, with confirmed compromises in France and Germany"
    6  summary: >
    7    Check Point Research published the analysis behind CVE-2026-68820 on 2026-08-11: a use-after-free race in the
    8    Windows Ancillary Function Driver for WinSock that a DPRK-linked Lazarus intrusion used to reach
    9    SYSTEM and load a new build of the FudModule kernel rootkit. The delivery is a fake defence-sector job offer
   10    leading to a trojanised PDF viewer or a DLL-sideloading bundle; the command-and-control runs on
   11    compromised Roundcube and WordPress servers, and a compromised French organisation was later reused
   12    to phish others. CISA added the
   13    CVE to its Known Exploited Vulnerabilities catalog the same day.
   14  discovered_at: "2026-08-12T04:44:00Z"
   15  updated_at: null
   16  event_date: "2026-08-11"
   17  run_id: 2026-08-12T0411Z-intel
   18  priority: high
   19  immediate_action: null
   20  tags: [nation-state, espionage, vulnerabilities, zero-day, actively-exploited, priv-esc, cisa-kev, patch-available, phishing]
   21  regions: [europe, global]
   22  sectors: [defense, public-sector, technology]
   23  nexus: [north-korea-nexus]
   24  entities:
   25    - actor:lazarus-group
   26    - campaign:operation-dream-job
   27    - tool:fudmodule
   28    - malware:mistpen
   29    - malware:foresttiger
   30    - malware:troy-backdoor
   31    - tool:relayshell
   32  techniques: [T1566.003, T1204.002, T1608.006, T1574.001, T1027.009, T1140, T1068, T1014, T1685, T1102.002, T1105, T1620, T1055, T1113, T1082, T1057, T1190, T1505.003]
   33  affected_products: ["Microsoft Windows 11", "Roundcube Webmail"]
   34  cves:
   35    - id: CVE-2026-68820
   36      cvss: "7.0"
   37      epss: null
   38      type: priv-esc
   39      vector: local
   40      auth: post-auth
   41      status: [exploited, cisa-kev, patch-available]
   42      affected: "Windows 11 build 26100 (24H2) and build 26200 (25H2) per the exploit's own version check; Microsoft's advisory covers the supported Windows range"
   43      fixed: "August 2026 Patch Tuesday cumulative update (released 2026-08-11)"
   44    - id: CVE-2025-49113
   45      cvss: null
   46      epss: null
   47      type: rce
   48      vector: user-interaction
   49      auth: post-auth
   50      status: [exploited, patch-available, cisa-kev]
   51      affected: "Roundcube Webmail versions vulnerable to the 2025 deserialization flaw — requires authentication with valid Roundcube credentials"
   52      fixed: null
   53  sources:
        … 5 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 54-73
   74  closed_sources: []
   75  evidence:
        … 5 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 76-86
   87  verification: multi-source
   88  sourcing_note: null
   89  confidence: high
   90  references:
   91    - 2026-07-09/unk-masstraction-roundcube-edge-exploitation
   92  deep_dive: true
   93  deep_dive_category: apt-campaign
   94  org_triage: null
   95  classification:
   96    reliability: B
   97    credibility: 1
   98  watchlist_hit: false
   99  actions:
  100    - "Deploy the August 2026 Windows cumulative update to every Windows 11 24H2/25H2 endpoint that handles externally-sourced documents — CVE-2026-68820 is the exploited step that turns a user-level foothold into SYSTEM and removes endpoint visibility."
  101    - "Check every internet-facing Roundcube instance against the vendor's 2025 advisory for CVE-2025-49113 and treat any unpatched hit as a candidate C2 relay node rather than only a mail-data exposure — look for unexpected PHP files in the web root."
  102  updates:
  103  … 2026-08-28T07:00:00Z correction internal: The cves[] record for CVE-2025-49113 (Roundcube) inverted the authentication requirement, carrying auth: pre-auth and vector: zero-click. Check Point's own text states exploitation "requires authentication with valid Roundcube credentials" and assesses the actor used leaked credentials to authenticate first; NVD describes the flaw as remote code execution "by authenticated users". The record now carries auth: post-auth and vector: user-interaction, matching the entry's own body text, which already correctly described the access path as combining leaked credentials with the CVE.
  117  … 2026-08-28T15:00:00Z improvement internal: v4.2 migration: the 2026-08-28 metadata correction (CVE-2025-49113 auth/vector fields) converted to an internal record — reader-facing section removed, updated_at recomputed (null: no update-type record).
  126  … 2026-10-11T14:55:23Z improvement internal: Adds a reference to the earlier entry that shares a CVE with this one; the two are distinct findings (different campaigns or developments), so they are linked rather than merged.
  133  … 2026-12-13T14:33:23Z update internal: CISA lists CVE-2025-49113 in its Known Exploited Vulnerabilities catalog, which the CVE status now records. The Triage paragraph moved ahead of the Defender takeaway, the contract order, with no word changed.
  142    - at: "2026-12-20T15:17:46Z"
  143      run_id: 2026-12-20T1406Z-audit
  144      type: correction
  145      summary: >
  146        Check Point calls the rootkit a new FudModule version, not v3.1; the static-asset detection clause
  147        had no source and is removed; the Enveil and Roundcube-credential statements keep Check Point's
  148        hedges; the sentence calling the rootkit unchanged is removed. Background sentences (disclosure
  149        dates, the Rapid7 CVSS aside, the earlier CVE ids, the dropped Defender stage) were cut to bring the
  150        analysis within its bound.
  151      fields: [actions, body, summary, title]
  152  migrated_from: null
  153  ---
  154  
  155  Check Point Research published the technical analysis behind Microsoft's only exploitation-detected August Patch Tuesday entry ([Rapid7, 2026-08-11](https://www.rapid7.com/blog/post/em-patch-tuesday-august-2026/)) on 2026-08-11, and the campaign behind it lands squarely on European defence organisations: the firm states its latest Operation Dream Job wave "focuses on the defense sector in Europe and India" and records "successful targeting observed in Western Europe, including France and Germany", with a compromised organisation headquartered in France subsequently reused by the operators to send spear-phishing to further targets worldwide ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)). Check Point attributes the campaign to the DPRK-linked Lazarus group and says the method used to approach victims in this wave remains unclear ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)).
  156  
  157  **Background.** Operation Dream Job is a long-running recruitment-lure campaign, and the driver at the centre of this intrusion is repeat ground: Check Point notes that FudModule was reported abusing a use-after-free in the same `afd.sys` driver back in 2024, and that this build's post-exploitation behaviour is otherwise close to the FudModule v3 that Gen Digital documented that year — its hardcoded ETW-provider kill list of 94 GUIDs matches the first 94 entries of Gen's published 95-GUID list, in identical order ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)).
  158  
  159  Two delivery chains run in parallel. In the first, an encrypted archive pairs a legitimate signed PDF-viewer executable with a side-loaded malicious DLL and an encrypted payload; launching the executable displays a decoy job description while the DLL decrypts and runs the MISTPEN in-memory downloader, which uses the Microsoft Graph API against OneDrive to pull further modules. In the second and newer chain, victims receive offers impersonating the privacy-technology company Enveil and download "SecurityPDF", a trojanised MuPDF-based viewer whose File→Open and drag-and-drop paths were modified to look for a fixed marker string in any opened PDF, XOR-decrypt the embedded payload with a single-byte key, write it to `%TEMP%` and launch it as a child process; that stage reflectively loads the previously undocumented Troy backdoor, a 64-bit DLL with 17 operator commands. Check Point identified at least three websites impersonating Enveil distributing the viewer, some ranking at the top of search results, and says it has no indications that Enveil itself was targeted or compromised ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)).
  160  
  161  The privilege-escalation step is the part with a CVE. After reconnaissance and persistence modules confirm the host is worth keeping, MISTPEN loads an in-memory local privilege-escalation module targeting `afd.sys`, the Windows Ancillary Function Driver for WinSock. Microsoft's own record describes the flaw as a use-after-free allowing an authorised attacker to elevate privileges locally, scores it CVSS 7.0 with high attack complexity, and marks it exploited but not publicly disclosed before the patch ([MSRC, 2026-08-11](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-68820)). Check Point withholds full detail but describes the mechanism: the driver keeps a small piece of per-socket state, and under specific concurrent conditions two of its own code paths operate on that state simultaneously without synchronisation, so one path can access memory the other has already released — a race that yields a kernel read/write primitive and then SYSTEM. It confirmed on a fully patched Windows 11 system that this is a distinct, previously undocumented bug, and dates in-the-wild use to at least early July 2026; the sample carries an explicit minimum-version check for build 26100 (24H2) with support for 26200 (25H2) ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)). CISA added it to the Known Exploited Vulnerabilities catalog on 2026-08-11 ([CISA, 2026-08-11](https://www.cisa.gov/news-events/alerts/2026/08/11/cisa-adds-three-known-exploited-vulnerabilities-catalog)).
  162  
  163  What this FudModule build does with SYSTEM is the reason this matters more than a 7.0 suggests. Check Point records the full telemetry teardown carried over from v3 — process, thread and image notify callbacks, object and registry callbacks, minifilter removal by altitude band, termination of the NT Kernel Logger, crash-dump suppression first — plus privileged-handle forgery and a two-hop spawn through `services.exe` into a SYSTEM `msiexec.exe`. The genuinely new capability is Smart App Control tampering: inside that SYSTEM-level `msiexec.exe` child, the remote stub zeroes a code-integrity policy state value and invokes `NtSetSystemInformation` with a specific information class to force an in-place reload of the code integrity policy ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)). The final payload differs by chain — ForestTiger, a backdoor Check Point describes as widely attributed to Lazarus, on the sideloading chain; Troy on the trojanised-viewer chain.
  164  
  165  The command-and-control choice is deliberate and is where a defender's network telemetry has a chance. Rather than attacker-registered infrastructure, the operators run through compromised Roundcube webmail and content-management servers, likely reaching the Roundcube instances with leaked credentials before exploiting the already-public CVE-2025-49113, as Check Point assesses, and plant RelayShell, a PHP webshell that repurposes those servers as relay nodes. Check Point's stated reasoning is that defence-sector networks are heavily monitored, so blending into ordinary web traffic beats standing up new domains ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)).
  166  
  167  Detection concepts follow from the mechanics rather than from indicators. The rootkit stage produces a near-simultaneous collapse of kernel-sourced telemetry — callback registrations dropping, ETW providers stopping, minifilters unregistering — and the discriminator is what preceded it: a signed security product's own uninstaller doing this is routine maintenance, the same pattern following a document-viewer process or a SYSTEM `msiexec.exe` spawned two hops from `services.exe` is not. MISTPEN's channel is Microsoft Graph against OneDrive, so the anchor is cloud audit and identity telemetry — an endpoint process that has no business calling Graph authenticating to it — not a network signature, since the destination is legitimate Microsoft infrastructure. On the web-server side, RelayShell primarily relays messages between the operator and an infected endpoint rather than executing commands, in a victim or operator mode the password in each HTTP POST selects, and passes the messages through files on disk, so webshell detections that key on command execution inside the HTTP request may not fire, while POSTs to an unexpected PHP file with file churn beside it will.
  168  
  169  **Triage:** a burst of ETW provider stops, callback deregistrations and minifilter removals is normal when a security product is being upgraded or uninstalled — check the parent process and the account. A vendor-signed uninstaller running under an admin session at a change window is benign; the same teardown originating from a PDF viewer's process tree, or from a SYSTEM `msiexec.exe` whose grandparent is `services.exe` with no corresponding software-deployment record, is the signal. Similarly, Graph API calls to OneDrive are ubiquitous — the discriminator is the calling process, not the destination.
  170  
  171  **Defender takeaway:** patch the August cumulative update on Windows 11 24H2/25H2 fleets that open externally-sourced documents, and treat any unpatched internet-facing Roundcube instance as candidate attacker relay infrastructure rather than only a mail-exposure problem. The exploitation is targeted at defence and aerospace organisations today, but the rootkit's telemetry teardown is generic and will be reused.
  172  
  173  ## Correction — 2026-12-20T15:17:46Z
  174  
  175  Check Point describes the rootkit as a new version of FudModule whose post-exploitation behaviour is, apart from a completely different exploit chain, quite similar to FudModule v3, with Smart App Control tampering added; it gives it no "v3.1" label, so the label is removed ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)). Check Point says RelayShell primarily acts as a relay, in a mode selected by the password in the HTTP POST; the earlier detection advice on repeated small POSTs to static-asset paths had no source and is removed. Check Point sees no indications that Enveil was targeted or compromised, and assesses that the actor likely used leaked credentials to reach the Roundcube instances before exploiting CVE-2025-49113 ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4 +4 @@ kind: threat
title: "Lazarus [-burned a-]{+used+} Windows AFD.sys zero-day [-(CVE-2026-68820) on-]{+CVE-2026-68820 against+} European defence targets [-—-]{+with a new+} FudModule [-v3.1 blinds the endpoint,-]{+build+} and[-the C2 is other people's-] Roundcube and WordPress [-servers"-]{+C2"+}
@@ -7,2 +7 @@ summary: >
  Check Point Research published the analysis behind CVE-2026-68820 on [-2026-08-11, the sole-]
[-  exploitation-detected flaw in Microsoft's August Patch Tuesday:-]{+2026-08-11:+} a use-after-free race in the
@@ -10 +9 @@ summary: >
  SYSTEM and load {+a new build of+} the FudModule[-v3.1-] kernel rootkit. The delivery is a fake defence-sector job offer
@@ -12,2 +11,2 @@ summary: >
  compromised Roundcube and WordPress servers, [-one of them-]{+and+} a {+compromised+} French[-victim-] organisation {+was+} later reused
  to phish others.[-Check Point records successful targeting in France and Germany, and-] CISA added the
@@ -102 +101 @@ actions:
… exposure — look for unexpected PHP files in the web [-root and repeated small POSTs to plausible-looking static-asset paths."-]{+root."+}
@@ -142,0 +142,10 @@ updates:
  {+- at: "2026-12-20T15:17:46Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Check Point calls the rootkit a new FudModule version, not v3.1; the static-asset detection clause+}
{+      had no source and is removed; the Enveil and Roundcube-credential statements keep Check Point's+}
{+      hedges; the sentence calling the rootkit unchanged is removed. Background sentences (disclosure+}
{+      dates, the Rapid7 CVSS aside, the earlier CVE ids, the dropped Defender stage) were cut to bring the+}
{+      analysis within its bound.+}
{+    fields: [actions, body, summary, title]+}
@@ -146 +155 @@ migrated_from: null
… technical analysis behind Microsoft's only exploitation-detected August Patch Tuesday entry {+([Rapid7, 2026-08-11](https://www.rapid7.com/blog/post/em-patch-tuesday-august-2026/))+} on 2026-08-11, and the campaign behind it lands squarely on … Point attributes the campaign to the DPRK-linked Lazarus group and[-is careful about the entry point: it-] says the[-exact-] method used to approach victims in this wave remains [-unclear, and only *assesses* — from earlier documented Dream Job activity — that targets were likely approached through professional networking platforms or messaging apps-]{+unclear+} ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)).
@@ -148 +157 @@ Check Point Research published the technical analysis behind Microsoft's only ex
… repeat ground: Check Point notes that FudModule was reported abusing[-CVE-2024-38193,-] a use-after-free in the same `afd.sys` [-driver,-]{+driver+} back in 2024, and that this build's post-exploitation behaviour is … the FudModule v3 that Gen Digital documented that year —[-94 of-] its hardcoded ETW-provider kill {+list of 94+} GUIDs [-match-]{+matches+} the first 94 entries of Gen's published 95-GUID list, in identical order ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)).[-What is new is the exploit chain, not the rootkit.-]
@@ -150 +159 @@ Check Point Research published the technical analysis behind Microsoft's only ex
Two delivery chains run in parallel. In the first,[-the victim opens-] an encrypted archive [-holding-]{+pairs+} a legitimate signed PDF-viewer [-executable,-]{+executable with+} a {+side-loaded+} malicious [-`libmupdf.dll` loaded by side-loading,-]{+DLL+} and an encrypted [-payload carrying a `.pdf` extension;-]{+payload;+} launching the executable displays a decoy[-document — Check Point's example impersonates a Lockheed Martin-] job description[-—-] while the DLL decrypts and runs the MISTPEN in-memory downloader, … viewer, some ranking at the top of search results, and [-states explicitly-]{+says it has no indications+} that Enveil itself was[-neither-] targeted [-nor-]{+or+} compromised ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)).
@@ -152 +161 @@ Two delivery chains run in parallel. In the first, the victim opens an encrypted
… Windows 11 system that this is a distinct, previously undocumented [-bug rather than the superficially similar CVE-2025-60719,-]{+bug,+} and dates in-the-wild use to at least early July 2026; … minimum-version check for build 26100 (24H2) with support for 26200 [-(25H2). Check Point reported the issue on 28 July, Microsoft confirmed it on 31 July, assigned the CVE on 5 August and fixed it on 11 August-]{+(25H2)+} ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)). CISA added it to the Known Exploited Vulnerabilities catalog on 2026-08-11 ([CISA, [-2026-08-11](https://www.cisa.gov/news-events/alerts/2026/08/11/cisa-adds-three-known-exploited-vulnerabilities-catalog)); Rapid7, writing before that listing appeared, noted the CVSS stayed at 7.0 largely because a stable exploit has to win the race ([Rapid7, 2026-08-11](https://www.rapid7.com/blog/post/em-patch-tuesday-august-2026/)).-]{+2026-08-11](https://www.cisa.gov/news-events/alerts/2026/08/11/cisa-adds-three-known-exploited-vulnerabilities-catalog)).+}
@@ -154 +163 @@ The privilege-escalation step is the part with a CVE. After reconnaissance and p
What {+this+} FudModule [-v3.1-]{+build+} does with SYSTEM is the reason this matters more than … a two-hop spawn through `services.exe` into a SYSTEM `msiexec.exe`. The[-dedicated Microsoft Defender stage from v3 is gone; Defender is now blinded through the same generic security-product suppression path as any other vendor. The-] genuinely new capability is Smart App Control tampering: inside that …
@@ -156 +165 @@ What FudModule v3.1 does with SYSTEM is the reason this matters more than a 7.0
… the operators run through compromised Roundcube webmail and content-management servers, {+likely+} reaching the Roundcube instances [-by combining-]{+with+} leaked credentials [-with-]{+before exploiting+} the already-public CVE-2025-49113, {+as Check Point assesses,+} and plant RelayShell, a PHP webshell that repurposes those servers …
@@ -158 +167 @@ The command-and-control choice is deliberate and is where a defender's network t
… destination is legitimate Microsoft infrastructure. On the web-server side, RelayShell [-never executes-]{+primarily relays messages between the+} operator [-commands-]{+and an infected endpoint rather than executing commands,+} in [-the request path; it splits into-]{+a+} victim [-and-]{+or+} operator [-modes-]{+mode the password in each HTTP POST selects,+} and passes {+the+} messages through files on disk, so webshell detections that key on command execution inside the HTTP request [-will-]{+may+} not fire, while[-repeated small-] POSTs to [-a plausible-looking static-asset path plus unexplained-]{+an unexpected PHP file with+} file churn [-in the web root-]{+beside it+} will.
@@ -162,0 +172,4 @@ Detection concepts follow from the mechanics rather than from indicators. The ro

{+## Correction — 2026-12-20T15:17:46Z+}

{+Check Point describes the rootkit as a new version of FudModule whose … (117 words, whole in the current state above) … to reach the Roundcube instances before exploiting CVE-2025-49113 ([Check Point Research, 2026-08-11](https://research.checkpoint.com/2026/shattering-the-dream-when-a-job-offer-becomes-a-zero-day-attack/)).+}

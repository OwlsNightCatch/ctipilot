# review entries/2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 2/3, evidence 2/3, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: research
    4  title: "An exposed WebDAV delivery lab shows industrialised .url/.lnk lure testing against CVE-2025-33053, with LLM-written tooling and ClickFix pages"
    5  headline: "1,048 artifacts on an exposed staging server show how a delivery operator now QA-tests lures like a product team"
    6  summary: >
    7    Rapid7 pivoted from a single WebDAV rundll32 alert to an exposed, fully operational malware
    8    delivery lab holding 1,048 artifacts organised like a development workspace: 453 shortcut-based
    9    launchers, 236 filename-spoofing tests, 146 trusted-Windows-tool execution tests, encrypted
   10    droppers, ClickFix pages impersonating Cloudflare, Adobe and Discord, and LLM-generated
   11    operator documentation. The operator was systematically testing CVE-2025-33053 — a Windows
   12    shortcut working-directory resolution flaw that makes a legitimate binary load an
   13    attacker-supplied file from a remote WebDAV share — and its own notes claim the technique
   14    raises no SmartScreen or Mark-of-the-Web prompt.
   15  discovered_at: "2026-07-26T14:05:00Z"
   16  updated_at: null
   17  event_date: "2026-07-20"
   18  run_id: 2026-07-26T1308Z-audit
   19  priority: notable
   20  immediate_action: null
   21  tags: [phishing, ai-abuse, infostealer, organized-crime]
   22  regions: [global]
   23  sectors: [technology]
   24  entities: []
   25  techniques: [T1204.002, T1204.004, T1105, T1218.011]
   26  affected_products: ["Microsoft Windows"]
   27  cves:
   28    - id: CVE-2025-33053
   29      cvss: null
   30      epss: null
   31      type: logic-flaw
   32      vector: user-interaction
   33      auth: pre-auth
   34      status: [exploited, patch-available, cisa-kev]
   35      affected: "Microsoft Windows (shortcut working-directory resolution) — see vendor advisory"
   36      fixed: "Microsoft's June 2025 security update, per The Hacker News"
   37  sources:
        … 2 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 38-45
   46    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   47      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   48      date: "2025-06-10"
   49      role: corroborating
   50  closed_sources: []
   51  evidence:
        … 2 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 52-55
   56    - quote: "Microsoft Windows External Control of File Name or Path Vulnerability"
   57      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   58      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   59  verification: multi-source
   60  sourcing_note: "Rapid7 gives no score for CVE-2025-33053 and mentions the June 2025 patch only through the operator's README; The Hacker News reports CVSS 8.8 and a June 2025 Microsoft patch, and the score is left unset because The Hacker News is not the score's owner."
   61  confidence: high
   62  references: []
   63  deep_dive: false
   64  deep_dive_category: null
   65  org_triage: null
   66  classification:
   67    reliability: B
   68    credibility: 1
   69  watchlist_hit: false
   70  actions: []
   71  updates:
   72    - at: "2026-12-13T14:33:23Z"
   73      run_id: 2026-12-13T1406Z-audit
   74      type: update
   75      internal: true
   76      summary: >
   77        CISA lists CVE-2025-33053 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   78        records. The Triage paragraph moved ahead of the Defender takeaway, the contract order, with no word
   79        changed. The sourcing note and the CVE's fix now say that The Hacker News reports a CVSS 8.8 score
   80        and a June 2025 Microsoft patch; Rapid7 gives no score and mentions the patch only through the
   81        operator's README.
   82      fields: [body, cves, sourcing_note, sources, evidence]
   83  migrated_from: null
   84  ---
   85  
   86  Rapid7's managed-detection practice started from one alert — WebDAV-sourced execution via `rundll32` — and pivoted to the operator's staging infrastructure, which was exposed to the internet. "It was functioning as a fully operational malware delivery lab", holding over a thousand artifacts arranged the way an engineering team arranges a test suite: 453 shortcut-based delivery launchers, 236 filename-spoofing tests, 146 tests of execution through trusted Windows tooling, 89 encrypted droppers, ClickFix pages impersonating Cloudflare, Adobe and Discord, and internal operator documentation ([Rapid7, 2026-07-20](https://www.rapid7.com/blog/post/tr-exposed-webdav-malware-delivery-lab-analysis/)). Rapid7's characterisation of the working method is the finding — "the attacker used LLMs to operate more like a modern software product team" — a line The Hacker News quotes in its own coverage ([The Hacker News, 2026-07-20](https://thehackernews.com/2026/07/exposed-server-reveals-ai-assisted.html)). The specifics behind it — generated README documentation, and bulk-produced lure variants on invoice and salary-statement themes rather than hand-crafted one-offs — are Rapid7's ([Rapid7, 2026-07-20](https://www.rapid7.com/blog/post/tr-exposed-webdav-malware-delivery-lab-analysis/)).
   87  
   88  The technique under test is CVE-2025-33053, a flaw in how Windows resolves the working directory of a shortcut file: a legitimate, signed binary invoked through the shortcut resolves a companion file from the attacker-controlled remote WebDAV path rather than the local filesystem, so the attacker's code executes under the trusted binary's identity. The delivery side pairs WebDAV over HTTP and HTTPS with `search-ms:` URIs, which render a remote share as a familiar local search-results window, to invoke remote `.scr` executables disguised as documents. The operator's own embedded notes on the technique read "NO SmartScreen, NO MoTW warnings!" ([Rapid7, 2026-07-20](https://www.rapid7.com/blog/post/tr-exposed-webdav-malware-delivery-lab-analysis/)) — the claim being that content fetched this way never acquires the Mark-of-the-Web that would otherwise trigger the reputation and protected-view prompts users are trained on. One theme was already live rather than in testing: a national-ID-themed phishing campaign recorded 2,384 launches of a disguised `.scr` file delivering PureRAT to victims in Mexico.
   89  
   90  **Triage:** WebDAV mounts and `rundll32` executions both occur legitimately, so neither alone is the signal. The discriminating pattern is a Windows binary executing with its working directory resolved to a remote UNC or WebDAV path, particularly when the immediate parent is a shortcut invocation from a mail or browser download directory, and when the process subsequently makes outbound connections to the same remote host it loaded from. In process telemetry, correlate the remote working directory with the trusted-binary image path — an administrative script legitimately run from a file share will normally come from an internal, known server, and the discriminator is an external destination combined with a user-initiated document-open lineage.
   91  
   92  **Defender takeaway:** the volume figures matter less than what they imply about tempo. An operator that QA-tests hundreds of launcher variants against endpoint defences, and generates lure content programmatically, will iterate past a signature or a single blocked filename pattern faster than a detection-engineering cycle can respond — so the durable control here is the transport, not the artifact. Outbound WebDAV to the internet has few legitimate uses in most enterprise estates: blocking or tightly allowlisting it at the egress boundary removes the entire class, whereas chasing lure filenames does not. The same applies to the `search-ms:` handler, which is rarely needed on managed endpoints. Because the technique deliberately avoids Mark-of-the-Web, controls that depend on it — protected view, SmartScreen prompts — should not be counted on as the backstop.

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -15,0 +16 @@ discovered_at: "2026-07-26T14:05:00Z"
{+updated_at: null+}
@@ -33 +34 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -35 +36 @@ cves:
    fixed: [-"not stated in the cited research"-]{+"Microsoft's June 2025 security update, per The Hacker News"+}
@@ -44,0 +46,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2025-06-10"+}
{+    role: corroborating+}
@@ -50,0 +56,3 @@ evidence:
  {+- quote: "Microsoft Windows External Control of File Name or Path Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -52 +60 @@ verification: multi-source
sourcing_note: [-"CVSS and patched-version data-]{+"Rapid7 gives no score+} for CVE-2025-33053 [-are not stated in-]{+and mentions the June 2025 patch only through+} the [-cited research-]{+operator's README; The Hacker News reports CVSS 8.8+} and [-are therefore-]{+a June 2025 Microsoft patch, and the score is+} left unset [-rather than sourced from elsewhere."-]{+because The Hacker News is not the score's owner."+}
@@ -54 +61,0 @@ confidence: high
[-update_of: null-]
@@ -63,0 +71,12 @@ actions: []
{+updates:+}
{+  - at: "2026-12-13T14:33:23Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2025-33053 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records. The Triage paragraph moved ahead of the Defender takeaway, the contract order, with no word+}
{+      changed. The sourcing note and the CVE's fix now say that The Hacker News reports a CVSS 8.8 score+}
{+      and a June 2025 Microsoft patch; Rapid7 gives no score and mentions the patch only through the+}
{+      operator's README.+}
{+    fields: [body, cves, sourcing_note, sources, evidence]+}
@@ -71,2 +89,0 @@ The technique under test is CVE-2025-33053, a flaw in how Windows resolves the w
[-**Defender takeaway:** the volume figures matter less than what they imply about tempo. An operator that QA-tests hundreds of launcher variants against endpoint defences, and generates lure content programmatically, will iterate past a signature or a single blocked filename pattern faster than a detection-engineering cycle can respond — so the durable control here is the transport, not the artifact. Outbound WebDAV to the internet has few legitimate uses in most enterprise estates: blocking or tightly allowlisting it at the egress boundary removes the entire class, whereas chasing lure filenames does not. The same applies to the `search-ms:` handler, which is rarely needed on managed endpoints. Because the technique deliberately avoids Mark-of-the-Web, controls that depend on it — protected view, SmartScreen prompts — should not be counted on as the backstop.-]

@@ -73,0 +91,2 @@ The technique under test is CVE-2025-33053, a flaw in how Windows resolves the w

{+**Defender takeaway:** the volume figures matter less than what they imply about … (130 words, whole in the current state above) … view, SmartScreen prompts — should not be counted on as the backstop.+}

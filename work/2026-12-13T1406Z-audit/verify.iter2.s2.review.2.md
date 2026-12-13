# review entries/2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 2/2, evidence 2/2, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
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
   46  closed_sources: []
   47  evidence:
        … 2 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 48-51
   52  verification: multi-source
   53  sourcing_note: "Rapid7 gives no score or fix for CVE-2025-33053; The Hacker News reports CVSS 8.8 and a June 2025 Microsoft patch, and the score is left unset because The Hacker News is not the score's owner."
   54  confidence: high
   55  references: []
   56  deep_dive: false
   57  deep_dive_category: null
   58  org_triage: null
   59  classification:
   60    reliability: B
   61    credibility: 1
   62  watchlist_hit: false
   63  actions: []
   64  updates:
   65    - at: "2026-12-13T14:33:23Z"
   66      run_id: 2026-12-13T1406Z-audit
   67      type: update
   68      internal: true
   69      summary: >
   70        CISA lists CVE-2025-33053 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   71        records. The Triage paragraph moved ahead of the Defender takeaway, the contract order, with no word
   72        changed. The sourcing note and the CVE's fix now say that The Hacker News reports a CVSS 8.8 score
   73        and a June 2025 Microsoft patch, which Rapid7 does not give.
   74      fields: [body, cves, sourcing_note]
   75  migrated_from: null
   76  ---
   77  
   78  Rapid7's managed-detection practice started from one alert — WebDAV-sourced execution via `rundll32` — and pivoted to the operator's staging infrastructure, which was exposed to the internet. "It was functioning as a fully operational malware delivery lab", holding over a thousand artifacts arranged the way an engineering team arranges a test suite: 453 shortcut-based delivery launchers, 236 filename-spoofing tests, 146 tests of execution through trusted Windows tooling, 89 encrypted droppers, ClickFix pages impersonating Cloudflare, Adobe and Discord, and internal operator documentation ([Rapid7, 2026-07-20](https://www.rapid7.com/blog/post/tr-exposed-webdav-malware-delivery-lab-analysis/)). Rapid7's characterisation of the working method is the finding — "the attacker used LLMs to operate more like a modern software product team" — a line The Hacker News quotes in its own coverage ([The Hacker News, 2026-07-20](https://thehackernews.com/2026/07/exposed-server-reveals-ai-assisted.html)). The specifics behind it — generated README documentation, and bulk-produced lure variants on invoice and salary-statement themes rather than hand-crafted one-offs — are Rapid7's ([Rapid7, 2026-07-20](https://www.rapid7.com/blog/post/tr-exposed-webdav-malware-delivery-lab-analysis/)).
   79  
   80  The technique under test is CVE-2025-33053, a flaw in how Windows resolves the working directory of a shortcut file: a legitimate, signed binary invoked through the shortcut resolves a companion file from the attacker-controlled remote WebDAV path rather than the local filesystem, so the attacker's code executes under the trusted binary's identity. The delivery side pairs WebDAV over HTTP and HTTPS with `search-ms:` URIs, which render a remote share as a familiar local search-results window, to invoke remote `.scr` executables disguised as documents. The operator's own embedded notes on the technique read "NO SmartScreen, NO MoTW warnings!" ([Rapid7, 2026-07-20](https://www.rapid7.com/blog/post/tr-exposed-webdav-malware-delivery-lab-analysis/)) — the claim being that content fetched this way never acquires the Mark-of-the-Web that would otherwise trigger the reputation and protected-view prompts users are trained on. One theme was already live rather than in testing: a national-ID-themed phishing campaign recorded 2,384 launches of a disguised `.scr` file delivering PureRAT to victims in Mexico.
   81  
   82  **Triage:** WebDAV mounts and `rundll32` executions both occur legitimately, so neither alone is the signal. The discriminating pattern is a Windows binary executing with its working directory resolved to a remote UNC or WebDAV path, particularly when the immediate parent is a shortcut invocation from a mail or browser download directory, and when the process subsequently makes outbound connections to the same remote host it loaded from. In process telemetry, correlate the remote working directory with the trusted-binary image path — an administrative script legitimately run from a file share will normally come from an internal, known server, and the discriminator is an external destination combined with a user-initiated document-open lineage.
   83  
   84  **Defender takeaway:** the volume figures matter less than what they imply about tempo. An operator that QA-tests hundreds of launcher variants against endpoint defences, and generates lure content programmatically, will iterate past a signature or a single blocked filename pattern faster than a detection-engineering cycle can respond — so the durable control here is the transport, not the artifact. Outbound WebDAV to the internet has few legitimate uses in most enterprise estates: blocking or tightly allowlisting it at the egress boundary removes the entire class, whereas chasing lure filenames does not. The same applies to the `search-ms:` handler, which is rarely needed on managed endpoints. Because the technique deliberately avoids Mark-of-the-Web, controls that depend on it — protected view, SmartScreen prompts — should not be counted on as the backstop.

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -15,0 +16 @@ discovered_at: "2026-07-26T14:05:00Z"
{+updated_at: null+}
@@ -33 +34 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -35 +36 @@ cves:
    fixed: [-"not stated in the cited research"-]{+"Microsoft's June 2025 security update, per The Hacker News"+}
@@ -52 +53 @@ verification: multi-source
sourcing_note: [-"CVSS and patched-version data-]{+"Rapid7 gives no score or fix+} for [-CVE-2025-33053 are not stated in the cited research-]{+CVE-2025-33053; The Hacker News reports CVSS 8.8 and a June 2025 Microsoft patch,+} and [-are therefore-]{+the score is+} left unset [-rather than sourced from elsewhere."-]{+because The Hacker News is not the score's owner."+}
@@ -54 +54,0 @@ confidence: high
[-update_of: null-]
@@ -63,0 +64,11 @@ actions: []
{+updates:+}
{+  - at: "2026-12-13T14:33:23Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2025-33053 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records. The Triage paragraph moved ahead of the Defender takeaway, the contract order, with no word+}
{+      changed. The sourcing note and the CVE's fix now say that The Hacker News reports a CVSS 8.8 score+}
{+      and a June 2025 Microsoft patch, which Rapid7 does not give.+}
{+    fields: [body, cves, sourcing_note]+}
@@ -71,2 +81,0 @@ The technique under test is CVE-2025-33053, a flaw in how Windows resolves the w
[-**Defender takeaway:** the volume figures matter less than what they imply about tempo. An operator that QA-tests hundreds of launcher variants against endpoint defences, and generates lure content programmatically, will iterate past a signature or a single blocked filename pattern faster than a detection-engineering cycle can respond — so the durable control here is the transport, not the artifact. Outbound WebDAV to the internet has few legitimate uses in most enterprise estates: blocking or tightly allowlisting it at the egress boundary removes the entire class, whereas chasing lure filenames does not. The same applies to the `search-ms:` handler, which is rarely needed on managed endpoints. Because the technique deliberately avoids Mark-of-the-Web, controls that depend on it — protected view, SmartScreen prompts — should not be counted on as the backstop.-]

@@ -73,0 +83,2 @@ The technique under test is CVE-2025-33053, a flaw in how Windows resolves the w

{+**Defender takeaway:** the volume figures matter less than what they imply about … (130 words, whole in the current state above) … view, SmartScreen prompts — should not be counted on as the backstop.+}

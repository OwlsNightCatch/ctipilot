# review entries/2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 3/3, evidence 3/3, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: research
    4  title: "An exposed WebDAV delivery lab shows industrialised .url/.lnk lure testing against CVE-2025-33053, with LLM-assisted lures and documentation and ClickFix pages"
    5  headline: "1,048 artifacts on an exposed staging server show how a delivery operator now QA-tests lures like a product team"
    6  summary: >
    7    Rapid7 pivoted from a single WebDAV rundll32 alert to an exposed, fully operational malware
    8    delivery lab holding 1,048 artifacts organised like a development workspace: 453 shortcut-based
    9    launchers, 236 filename-spoofing tests, 146 trusted-Windows-tool execution tests, encrypted
   10    droppers, ClickFix pages impersonating Cloudflare, Adobe and Discord, and operator documentation
   11    that Rapid7 says appears to have been generated with LLMs. The operator was systematically testing CVE-2025-33053 — a Windows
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
        … 3 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 38-49
   50  closed_sources: []
   51  evidence:
        … 3 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 52-58
   59  verification: single-source
   60  sourcing_note: "Rapid7 gives no score for CVE-2025-33053 and mentions the June 2025 patch only through the operator's README; The Hacker News reports CVSS 8.8 and a June 2025 Microsoft patch, and the score is left unset because The Hacker News is not the score's owner. Rapid7 is the only analyst of the server; The Hacker News relays its findings."
   61  confidence: high
   62  references: []
   63  deep_dive: false
   64  deep_dive_category: null
   65  org_triage: null
   66  classification:
   67    reliability: B
   68    credibility: 2
   69  watchlist_hit: false
   70  actions: []
   71  updates:
   72  … 2026-12-13T14:33:23Z update internal: CISA lists CVE-2025-33053 in its Known Exploited Vulnerabilities catalog, which the CVE status now records. The Triage paragraph moved ahead of the Defender takeaway, the contract order, with no word changed. The sourcing note and the CVE's fix now say that The Hacker News reports a CVSS 8.8 score and a June 2025 Microsoft patch; Rapid7 gives no score and mentions the patch only through the operator's README.
   83    - at: "2026-12-20T15:17:46Z"
   84      run_id: 2026-12-20T1406Z-audit
   85      type: correction
   86      summary: >
   87        In the WebDAV delivery service's telemetry Rapid7 ties 2,384 of 2,441 executable launch events to
   88        the CURP lure and counts the same number of interactions with the campaign's folder; it hedges which
   89        material a language model generated, and it is the only analyst of the server.
   90      fields: [body, classification, sourcing_note, summary, title, verification]
   91  migrated_from: null
   92  ---
   93  
   94  Rapid7's managed-detection practice started from one alert — WebDAV-sourced execution via `rundll32` — and pivoted to the operator's staging infrastructure, which was exposed to the internet. "It was functioning as a fully operational malware delivery lab", holding over a thousand artifacts arranged the way an engineering team arranges a test suite: 453 shortcut-based delivery launchers, 236 filename-spoofing tests, 146 tests of execution through trusted Windows tooling, 89 encrypted droppers, ClickFix pages impersonating Cloudflare, Adobe and Discord, and internal operator documentation ([Rapid7, 2026-07-20](https://www.rapid7.com/blog/post/tr-exposed-webdav-malware-delivery-lab-analysis/)). Rapid7's characterisation of the working method is the finding — "the attacker used LLMs to operate more like a modern software product team" — a line The Hacker News quotes in its own coverage ([The Hacker News, 2026-07-20](https://thehackernews.com/2026/07/exposed-server-reveals-ai-assisted.html)). The specifics behind it — README documentation that appears LLM-generated, and bulk-produced lure variants on invoice and salary-statement themes rather than hand-crafted one-offs — are Rapid7's ([Rapid7, 2026-07-20](https://www.rapid7.com/blog/post/tr-exposed-webdav-malware-delivery-lab-analysis/)).
   95  
   96  The technique under test is CVE-2025-33053, a flaw in how Windows resolves the working directory of a shortcut file: a legitimate, signed binary invoked through the shortcut resolves a companion file from the attacker-controlled remote WebDAV path rather than the local filesystem, so the attacker's code executes under the trusted binary's identity. The delivery side pairs WebDAV over HTTP and HTTPS with `search-ms:` URIs, which render a remote share as a familiar local search-results window, to invoke remote `.scr` executables disguised as documents. The operator's own embedded notes on the technique read "NO SmartScreen, NO MoTW warnings!" ([Rapid7, 2026-07-20](https://www.rapid7.com/blog/post/tr-exposed-webdav-malware-delivery-lab-analysis/)) — the claim being that content fetched this way never acquires the Mark-of-the-Web that would otherwise trigger the reputation and protected-view prompts users are trained on. One theme was already live rather than in testing: the folder of a campaign impersonating Mexico's CURP national-ID lookup, whose final payload was PureRAT, was the most accessed, with 2,384 recorded interactions ([Rapid7, 2026-07-20](https://www.rapid7.com/blog/post/tr-exposed-webdav-malware-delivery-lab-analysis/)).
   97  
   98  **Triage:** WebDAV mounts and `rundll32` executions both occur legitimately, so neither alone is the signal. The discriminating pattern is a Windows binary executing with its working directory resolved to a remote UNC or WebDAV path, particularly when the immediate parent is a shortcut invocation from a mail or browser download directory, and when the process subsequently makes outbound connections to the same remote host it loaded from. In process telemetry, correlate the remote working directory with the trusted-binary image path — an administrative script legitimately run from a file share will normally come from an internal, known server, and the discriminator is an external destination combined with a user-initiated document-open lineage.
   99  
  100  **Defender takeaway:** the volume figures matter less than what they imply about tempo. An operator that QA-tests hundreds of launcher variants against endpoint defences, and generates lure content programmatically, will iterate past a signature or a single blocked filename pattern faster than a detection-engineering cycle can respond — so the durable control here is the transport, not the artifact. Outbound WebDAV to the internet has few legitimate uses in most enterprise estates: blocking or tightly allowlisting it at the egress boundary removes the entire class, whereas chasing lure filenames does not. The same applies to the `search-ms:` handler, which is rarely needed on managed endpoints. Because the technique deliberately avoids Mark-of-the-Web, controls that depend on it — protected view, SmartScreen prompts — should not be counted on as the backstop.
  101  
  102  ## Correction — 2026-12-20T15:17:46Z
  103  
  104  In the WebDAV delivery service's telemetry Rapid7 ties 2,384 of 2,441 executable launch events to the CURP lure, a disguised `.scr` whose chain ends in PureRAT, and counts the same number of interactions with the campaign's folder, the most accessed ([Rapid7, 2026-07-20](https://www.rapid7.com/blog/post/tr-exposed-webdav-malware-delivery-lab-analysis/)). Rapid7 hedges which material a language model generated and says the takeaway is not that AI wrote the malware but that the attacker used LLMs to work like a software product team ([Rapid7, 2026-07-20](https://www.rapid7.com/blog/post/tr-exposed-webdav-malware-delivery-lab-analysis/)). Rapid7 is the only analyst of the server, which The Hacker News relays.

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4 +4 @@ kind: research
… delivery lab shows industrialised .url/.lnk lure testing against CVE-2025-33053, with [-LLM-written tooling-]{+LLM-assisted lures and documentation+} and ClickFix pages"
@@ -10,2 +10,2 @@ summary: >
  droppers, ClickFix pages impersonating Cloudflare, Adobe and Discord, and[-LLM-generated-] operator [-documentation.-]{+documentation+}
{+  that Rapid7 says appears to have been generated with LLMs.+} The operator was systematically testing CVE-2025-33053 — a Windows
@@ -59,2 +59,2 @@ evidence:
verification: [-multi-source-]{+single-source+}
… left unset because The Hacker News is not the score's [-owner."-]{+owner. Rapid7 is the only analyst of the server; The Hacker News relays its findings."+}
@@ -68 +68 @@ classification:
  credibility: [-1-]{+2+}
@@ -82,0 +83,8 @@ updates:
  {+- at: "2026-12-20T15:17:46Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      In the WebDAV delivery service's telemetry Rapid7 ties 2,384 of 2,441 executable launch events to+}
{+      the CURP lure and counts the same number of interactions with the campaign's folder; it hedges which+}
{+      material a language model generated, and it is the only analyst of the server.+}
{+    fields: [body, classification, sourcing_note, summary, title, verification]+}
@@ -86 +94 @@ migrated_from: null
… coverage ([The Hacker News, 2026-07-20](https://thehackernews.com/2026/07/exposed-server-reveals-ai-assisted.html)). The specifics behind it —[-generated-] README [-documentation,-]{+documentation that appears LLM-generated,+} and bulk-produced lure variants on invoice and salary-statement themes rather …
@@ -88 +96 @@ Rapid7's managed-detection practice started from one alert — WebDAV-sourced ex
… on. One theme was already live rather than in testing: {+the folder of+} a[-national-ID-themed phishing-] campaign [-recorded-]{+impersonating Mexico's CURP national-ID lookup, whose final payload was PureRAT, was the most accessed, with+} 2,384 [-launches of a disguised `.scr` file delivering PureRAT to victims in Mexico.-]{+recorded interactions ([Rapid7, 2026-07-20](https://www.rapid7.com/blog/post/tr-exposed-webdav-malware-delivery-lab-analysis/)).+}
@@ -92,0 +101,4 @@ The technique under test is CVE-2025-33053, a flaw in how Windows resolves the w

{+## Correction — 2026-12-20T15:17:46Z+}

{+In the WebDAV delivery service's telemetry Rapid7 ties 2,384 of 2,441 executable … (89 words, whole in the current state above) … is the only analyst of the server, which The Hacker News relays.+}

# review entries/2026-08-28/isolated-vm-toctou-type-confusion-sandbox-escape.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 2/2, evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "isolated-vm sandbox escape (GHSA-864f-rcv7-6rh4): type confusion in ExternalCopy's transferList lets sandboxed code take over the host process"
    5  headline: "Sandboxed code can escape isolated-vm, the sandbox under n8n and other automation platforms; fixed in 7.0.1 and 6.2.0"
    6  summary: >
    7    Endor Labs found a type-confusion vulnerability in isolated-vm, the Node.js sandboxing library
    8    (1M+ weekly downloads) that gives untrusted JavaScript its own V8 Isolate. A time-of-check-to-
    9    time-of-use flaw in ExternalCopy's transferList marshaling lets a guest use a getter to swap a
   10    validated ArrayBuffer for an attacker-chosen value on a second, unchecked read, yielding a
   11    controlled-address read/write primitive and full guest-to-host escape. No CVE assigned as of 2026-08-28;
   12    fixed in isolated-vm 7.0.1 and 6.2.0.
   13  discovered_at: "2026-08-28T05:42:00Z"
   14  updated_at: null
   15  event_date: "2026-08-08"
   16  run_id: 2026-08-28T0409Z-intel
   17  priority: high
   18  immediate_action: null
   19  tags: [vulnerabilities, priv-esc, patch-available, ai-abuse]
   20  regions: [global, europe]
   21  sectors: [public-sector, technology]
   22  entities: []
   23  techniques: [T1611]
   24  affected_products: ["isolated-vm (npm package)", "n8n", "Activepieces", "Mastra AI", "Budibase", "Sim.ai", "Directus", "Rocket.Chat"]
   25  cves: []
   26  sources:
        … 2 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 27-34
   35  closed_sources: []
   36  evidence:
        … 3 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 37-42
   43  verification: multi-source
   44  sourcing_note: "The maintainer's advisory and Endor Labs, which found the flaw, both describe it. GHSA-864f-rcv7-6rh4 was its only identifier as of 2026-08-28."
   45  confidence: high
   46  references: []
   47  deep_dive: false
   48  deep_dive_category: null
   49  org_triage: null
   50  classification:
   51    reliability: B
   52    credibility: 1
   53  watchlist_hit: false
   54  actions:
   55    - "Upgrade isolated-vm to 7.0.1 (mainline) or 6.2.0 (6.x backport) on any self-hosted platform that uses it as a code-execution sandbox — n8n, Activepieces, Mastra AI, Budibase, Sim.ai, Directus and Rocket.Chat are all named production consumers — and treat any AI-agent or workflow-automation deployment that executes model- or user-generated code through this library as exposed until confirmed patched."
   56  updates:
   57    - at: "2026-12-27T15:19:30Z"
   58      run_id: 2026-12-27T1406Z-audit
   59      type: correction
   60      summary: >
   61        Code inside the sandbox can reach the flaw, and so can a caller whose array the host code passes as
   62        `transferList`, without any guest. Endor Labs' full escape takes several stages rather than one
   63        call.
   64      fields: [body, headline, sourcing_note, summary, title]
   65  migrated_from: null
   66  ---
   67  
   68  isolated-vm gives each untrusted-JavaScript sandbox its own V8 Isolate — a separate heap with no shared object graph with the host, the same primitive Chrome uses to separate tabs. Endor Labs (credited discoverer, no CVE assigned as of 2026-08-28) found that the isolation primitive itself held; what broke is the C++ marshaling code that copies values across the boundary: "we did not break the V8 Isolate. We broke the code that carries data into it" ([Endor Labs, 2026-08-20](https://www.endorlabs.com/learn/ghsa-864f-rcv7-6rh4-critical-type-confusion-vulnerability-in-isolated-vm)).
   69  
   70  `ExternalCopy`'s `transferList` option — a `postMessage`-style zero-copy ArrayBuffer transfer — walks the transfer-list array twice in `src/external_copy/serializer.cc`: the first walk validates each element with `IsArrayBuffer()` and registers it; the second performs an unchecked `handle.As<ArrayBuffer>()` reinterpret-cast with no re-validation. Because `transfer_list` is a real JavaScript array and both walks read it via a genuine property access that invokes JS accessors, a guest can define `transferList[0]` as a getter that returns a real ArrayBuffer on the first read — satisfying walk 1's check — and an attacker-chosen value on the second read; the unchecked cast then treats that value as an ArrayBuffer, yielding a controlled-address read/write primitive: "As <ArrayBuffer>() is not a checked conversion. It is a bare reinterpret-cast that tells V8, 'trust me, this is an ArrayBuffer.' The code assumes it is safe because walk 1 already checked, but that assumption only holds if the two walks see the same values" ([Endor Labs, 2026-08-20](https://www.endorlabs.com/learn/ghsa-864f-rcv7-6rh4-critical-type-confusion-vulnerability-in-isolated-vm)). Endor Labs escalated this from a single `ivm.Reference` — the minimum capability any embedder must hand a sandbox for it to do anything at all — to full host control-flow hijacking, demonstrating a complete guest-to-host escape.
   71  
   72  Fixed in 7.0.1 (mainline) and 6.2.0 (6.x backport), both released 2026-08-08, by wrapping `ExternalCopy::Copy` in a `v8::Isolate::DisallowJavascriptExecutionScope` that prevents any guest JS — getters, proxies, interceptors — from running during the copy, closing the time-of-check-to-time-of-use window outright: "the maintainer responded quickly and shipped a fix in versions 7.0.1 and 6.2.0. The patch wraps ExternalCopy::Copy in a v8::Isolate::DisallowJavascriptExecutionScope, which prevents any user JavaScript (getters, proxies, interceptors) from running during the copy" ([Endor Labs, 2026-08-20](https://www.endorlabs.com/learn/ghsa-864f-rcv7-6rh4-critical-type-confusion-vulnerability-in-isolated-vm)).
   73  
   74  isolated-vm (1M+ weekly downloads) is the sandbox of record for a wide range of AI-agent and automation platforms that execute model- or user-generated code: Endor Labs names n8n (which recommends isolated-vm for its Code-node task runners), Activepieces, Mastra AI (its "code mode" tool-orchestration execution), Budibase (which migrated off the deprecated vm2), Sim.ai, Directus and Rocket.Chat as production consumers whose guest/host boundary is this exact library. An attacker who can run code inside the sandbox can use the flaw, which is exactly what these platforms let users or models do. Host code that passes a caller-influenced array as `transferList` is affected even without a guest ([isolated-vm maintainer, 2026-08-08](https://github.com/laverdet/isolated-vm/security/advisories/GHSA-864f-rcv7-6rh4)).
   75  
   76  **Triage:** any self-hosted platform advertising sandboxed code execution via isolated-vm should confirm its patched version directly — a version check against the platform's own release notes rather than against isolated-vm's version alone, since embedders bundle it at different cadences. A host Node.js process that dies with a segmentation fault (exit code 139) while it runs sandboxed code is a sign worth following up: the published crash proof ends that way ([isolated-vm maintainer, 2026-08-08](https://github.com/laverdet/isolated-vm/security/advisories/GHSA-864f-rcv7-6rh4)).
   77  
   78  ## Correction — 2026-12-27T15:19:30Z
   79  
   80  There are two ways to reach the flaw: code that runs inside the sandbox, and host code that passes a caller-influenced array as `transferList`, which is affected without any guest ([isolated-vm maintainer, 2026-08-08](https://github.com/laverdet/isolated-vm/security/advisories/GHSA-864f-rcv7-6rh4)). Endor Labs' full escape takes several stages rather than one call ([Endor Labs, 2026-08-20](https://www.endorlabs.com/learn/ghsa-864f-rcv7-6rh4-critical-type-confusion-vulnerability-in-isolated-vm)). The published proof crashes the host process with a segmentation fault, so failed attempts can be visible ([isolated-vm maintainer, 2026-08-08](https://github.com/laverdet/isolated-vm/security/advisories/GHSA-864f-rcv7-6rh4)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "isolated-vm sandbox escape (GHSA-864f-rcv7-6rh4): [-a TOCTOU type-confusion-]{+type confusion+} in ExternalCopy's transferList [-marshaling breaks-]{+lets sandboxed code take over+} the [-V8 Isolate guest/host boundary —-]{+host process"+}
{+headline: "Sandboxed code can escape isolated-vm,+} the sandbox [-underneath a wide range of AI-agent-]{+under n8n+} and [-low-code-]{+other+} automation [-platforms"-]
[-headline: "The V8 Isolate held; the code that carries data across it did not,-]{+platforms; fixed in 7.0.1+} and [-a guest can turn that into full host control-flow hijacking"-]{+6.2.0"+}
@@ -11 +11 @@ summary: >
  controlled-address read/write primitive and full guest-to-host escape. No CVE assigned [-yet;-]{+as of 2026-08-28;+}
@@ -44,5 +44 @@ verification: multi-source
sourcing_note: [->-]
[-  Confirmed directly against both the GitHub Security Advisory (the-]{+"The+} maintainer's [-own record)-]{+advisory+} and Endor [-Labs' independent technical analysis, satisfying two-source verification without a CVE-]
[-  identifier — GHSA-864f-rcv7-6rh4 is-]{+Labs, which found+} the {+flaw, both describe it. GHSA-864f-rcv7-6rh4 was its+} only identifier[-assigned-] as of [-this run, and the OSV API-]
[-  404s on it per the discovering team's own report.-]{+2026-08-28."+}
@@ -60 +56,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-27T15:19:30Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Code inside the sandbox can reach the flaw, and so can a caller whose array the host code passes as+}
{+      `transferList`, without any guest. Endor Labs' full escape takes several stages rather than one+}
{+      call.+}
{+    fields: [body, headline, sourcing_note, summary, title]+}
@@ -64 +68 @@ migrated_from: null
… tabs. Endor Labs (credited discoverer, no CVE assigned as of [-this run)-]{+2026-08-28)+} found that the isolation primitive itself held; what broke is …
@@ -70 +74 @@ Fixed in 7.0.1 (mainline) and 6.2.0 (6.x backport), both released 2026-08-08, by
… as production consumers whose guest/host boundary is this exact library. [-The absence of a CVE identifier does not soften-]{+An attacker who can run code inside+} the [-exposure: an anonymous, single-call escape from-]{+sandbox can use+} the [-isolation primitive-]{+flaw, which is exactly what these platforms let users or models do. Host code+} that {+passes+} a [-widely-deployed class of self-hosted automation platforms advertises-]{+caller-influenced array+} as [-its safety boundary-]{+`transferList`+} is [-the class of flaw that demands action ahead of a routine patch cycle regardless of-]{+affected even without+} a [-formal severity score.-]{+guest ([isolated-vm maintainer, 2026-08-08](https://github.com/laverdet/isolated-vm/security/advisories/GHSA-864f-rcv7-6rh4)).+}
@@ -72 +76,5 @@ isolated-vm (1M+ weekly downloads) is the sandbox of record for a wide range of
… isolated-vm's version alone, since embedders bundle it at different cadences. [-There-]{+A host Node.js process that dies with a segmentation fault (exit code 139) while it runs sandboxed code+} is [-no telemetry-side discriminator for this flaw once patched;-]{+a sign worth following up:+} the [-mitigation is entirely upgrade-based, since-]{+published crash proof ends that way ([isolated-vm maintainer, 2026-08-08](https://github.com/laverdet/isolated-vm/security/advisories/GHSA-864f-rcv7-6rh4)).+}

{+## Correction — 2026-12-27T15:19:30Z+}

{+There are two ways to reach+} the [-vulnerable-]{+flaw:+} code [-path executes-]{+that runs+} inside the [-sandbox implementation itself-]{+sandbox, and host code that passes a caller-influenced array as `transferList`, which is affected without any guest ([isolated-vm maintainer, 2026-08-08](https://github.com/laverdet/isolated-vm/security/advisories/GHSA-864f-rcv7-6rh4)). Endor Labs' full escape takes several stages+} rather than [-producing an externally observable behavioral signature before-]{+one call ([Endor Labs, 2026-08-20](https://www.endorlabs.com/learn/ghsa-864f-rcv7-6rh4-critical-type-confusion-vulnerability-in-isolated-vm)). The published proof crashes+} the [-escape completes.-]{+host process with a segmentation fault, so failed attempts can be visible ([isolated-vm maintainer, 2026-08-08](https://github.com/laverdet/isolated-vm/security/advisories/GHSA-864f-rcv7-6rh4)).+}

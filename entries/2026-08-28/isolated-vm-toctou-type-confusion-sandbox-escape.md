---
schema: 1
kind: vulnerability
title: "isolated-vm sandbox escape (GHSA-864f-rcv7-6rh4): type confusion in ExternalCopy's transferList lets sandboxed code take over the host process"
headline: "Sandboxed code can escape isolated-vm, the sandbox under n8n and other automation platforms; fixed in 7.0.1 and 6.2.0"
summary: >
  Endor Labs found a type-confusion vulnerability in isolated-vm, the Node.js sandboxing library
  (1M+ weekly downloads) that gives untrusted JavaScript its own V8 Isolate. A time-of-check-to-
  time-of-use flaw in ExternalCopy's transferList marshaling lets a guest use a getter to swap a
  validated ArrayBuffer for an attacker-chosen value on a second, unchecked read, yielding a
  controlled-address read/write primitive and full guest-to-host escape. No CVE assigned as of 2026-08-28;
  fixed in isolated-vm 7.0.1 and 6.2.0.
discovered_at: "2026-08-28T05:42:00Z"
updated_at: null
event_date: "2026-08-08"
run_id: 2026-08-28T0409Z-intel
priority: high
immediate_action: null
tags: [vulnerabilities, priv-esc, patch-available, ai-abuse]
regions: [global, europe]
sectors: [public-sector, technology]
entities: []
techniques: [T1611]
affected_products: ["isolated-vm (npm package)", "n8n", "Activepieces", "Mastra AI", "Budibase", "Sim.ai", "Directus", "Rocket.Chat"]
cves: []
sources:
  - url: "https://github.com/laverdet/isolated-vm/security/advisories/GHSA-864f-rcv7-6rh4"
    publisher: "GitHub Security Advisory (isolated-vm maintainer)"
    date: "2026-08-08"
    role: primary
  - url: "https://www.endorlabs.com/learn/ghsa-864f-rcv7-6rh4-critical-type-confusion-vulnerability-in-isolated-vm"
    publisher: "Endor Labs"
    date: "2026-08-20"
    role: primary
closed_sources: []
evidence:
  - quote: "As <ArrayBuffer>() is not a checked conversion. It is a bare reinterpret-cast that tells V8, \"trust me, this is an ArrayBuffer.\" The code assumes it is safe because walk 1 already checked, but that assumption only holds if the two walks see the same values."
    publisher: "Endor Labs"
  - quote: "We did not break the V8 Isolate. We broke the code that carries data into it."
    publisher: "Endor Labs"
  - quote: "The maintainer responded quickly and shipped a fix in versions 7.0.1 and 6.2.0. The patch wraps ExternalCopy::Copy in a v8::Isolate::DisallowJavascriptExecutionScope, which prevents any user JavaScript (getters, proxies, interceptors) from running during the copy."
    publisher: "Endor Labs"
verification: multi-source
sourcing_note: "The maintainer's advisory and Endor Labs, which found the flaw, both describe it. GHSA-864f-rcv7-6rh4 was its only identifier as of 2026-08-28."
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 1
watchlist_hit: false
actions:
  - "Upgrade isolated-vm to 7.0.1 (mainline) or 6.2.0 (6.x backport) on any self-hosted platform that uses it as a code-execution sandbox — n8n, Activepieces, Mastra AI, Budibase, Sim.ai, Directus and Rocket.Chat are all named production consumers — and treat any AI-agent or workflow-automation deployment that executes model- or user-generated code through this library as exposed until confirmed patched."
updates:
  - at: "2026-12-31T07:44:21Z"
    run_id: 2026-12-27T1406Z-audit
    type: correction
    summary: >
      Code inside the sandbox can reach the flaw, and so can a caller whose array the host code passes as
      `transferList`, without any guest. Endor Labs' full escape takes several stages rather than one
      call.
    fields: [body, headline, sourcing_note, summary, title]
migrated_from: null
---

isolated-vm gives each untrusted-JavaScript sandbox its own V8 Isolate — a separate heap with no shared object graph with the host, the same primitive Chrome uses to separate tabs. Endor Labs (credited discoverer, no CVE assigned as of 2026-08-28) found that the isolation primitive itself held; what broke is the C++ marshaling code that copies values across the boundary: "we did not break the V8 Isolate. We broke the code that carries data into it" ([Endor Labs, 2026-08-20](https://www.endorlabs.com/learn/ghsa-864f-rcv7-6rh4-critical-type-confusion-vulnerability-in-isolated-vm)).

`ExternalCopy`'s `transferList` option — a `postMessage`-style zero-copy ArrayBuffer transfer — walks the transfer-list array twice in `src/external_copy/serializer.cc`: the first walk validates each element with `IsArrayBuffer()` and registers it; the second performs an unchecked `handle.As<ArrayBuffer>()` reinterpret-cast with no re-validation. Because `transfer_list` is a real JavaScript array and both walks read it via a genuine property access that invokes JS accessors, a guest can define `transferList[0]` as a getter that returns a real ArrayBuffer on the first read — satisfying walk 1's check — and an attacker-chosen value on the second read; the unchecked cast then treats that value as an ArrayBuffer, yielding a controlled-address read/write primitive: "As <ArrayBuffer>() is not a checked conversion. It is a bare reinterpret-cast that tells V8, 'trust me, this is an ArrayBuffer.' The code assumes it is safe because walk 1 already checked, but that assumption only holds if the two walks see the same values" ([Endor Labs, 2026-08-20](https://www.endorlabs.com/learn/ghsa-864f-rcv7-6rh4-critical-type-confusion-vulnerability-in-isolated-vm)). Endor Labs escalated this from a single `ivm.Reference` — the minimum capability any embedder must hand a sandbox for it to do anything at all — to full host control-flow hijacking, demonstrating a complete guest-to-host escape.

Fixed in 7.0.1 (mainline) and 6.2.0 (6.x backport), both released 2026-08-08, by wrapping `ExternalCopy::Copy` in a `v8::Isolate::DisallowJavascriptExecutionScope` that prevents any guest JS — getters, proxies, interceptors — from running during the copy, closing the time-of-check-to-time-of-use window outright: "the maintainer responded quickly and shipped a fix in versions 7.0.1 and 6.2.0. The patch wraps ExternalCopy::Copy in a v8::Isolate::DisallowJavascriptExecutionScope, which prevents any user JavaScript (getters, proxies, interceptors) from running during the copy" ([Endor Labs, 2026-08-20](https://www.endorlabs.com/learn/ghsa-864f-rcv7-6rh4-critical-type-confusion-vulnerability-in-isolated-vm)).

isolated-vm (1M+ weekly downloads) is the sandbox of record for a wide range of AI-agent and automation platforms that execute model- or user-generated code: Endor Labs names n8n (which recommends isolated-vm for its Code-node task runners), Activepieces, Mastra AI (its "code mode" tool-orchestration execution), Budibase (which migrated off the deprecated vm2), Sim.ai, Directus and Rocket.Chat as production consumers whose guest/host boundary is this exact library ([Endor Labs, 2026-08-20](https://www.endorlabs.com/learn/ghsa-864f-rcv7-6rh4-critical-type-confusion-vulnerability-in-isolated-vm)). An attacker who can run code inside the sandbox can use the flaw, which is exactly what these platforms let users or models do. Host code that passes a caller-influenced array as `transferList` is affected even without a guest ([isolated-vm maintainer, 2026-08-08](https://github.com/laverdet/isolated-vm/security/advisories/GHSA-864f-rcv7-6rh4)).

**Triage:** any self-hosted platform advertising sandboxed code execution via isolated-vm should confirm its patched version directly — a version check against the platform's own release notes rather than against isolated-vm's version alone, since embedders bundle it at different cadences. A host Node.js process that dies with a segmentation fault (exit code 139) while it runs sandboxed code is a sign worth following up: the published crash proof ends that way ([isolated-vm maintainer, 2026-08-08](https://github.com/laverdet/isolated-vm/security/advisories/GHSA-864f-rcv7-6rh4)).

## Correction — 2026-12-31T07:44:21Z

There are two ways to reach the flaw: code that runs inside the sandbox, and host code that passes a caller-influenced array as `transferList`, which is affected without any guest ([isolated-vm maintainer, 2026-08-08](https://github.com/laverdet/isolated-vm/security/advisories/GHSA-864f-rcv7-6rh4)). Endor Labs' full escape takes several stages rather than one call ([Endor Labs, 2026-08-20](https://www.endorlabs.com/learn/ghsa-864f-rcv7-6rh4-critical-type-confusion-vulnerability-in-isolated-vm)). The published proof crashes the host process with a segmentation fault, so failed attempts can be visible ([isolated-vm maintainer, 2026-08-08](https://github.com/laverdet/isolated-vm/security/advisories/GHSA-864f-rcv7-6rh4)).

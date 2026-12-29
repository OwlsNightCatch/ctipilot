---
schema: 1
kind: research
title: "Claude Desktop shipped a server-unlocked device-check module, removed in 20.3155.2"
headline: "Claude Desktop carried a remotely unlocked device-check module, removed in 20.3155.2"
summary: >
  Claude Desktop builds carried an encrypted device-check module unlocked by a server-sent key. A public analysis
  says 20.3155.2, released on 28 December 2026, no longer contains it.
discovered_at: "2026-12-29T04:39:40Z"
updated_at: null
event_date: "2026-12-28"
run_id: 2026-12-29T0355Z-intel
priority: notable
immediate_action: null
tags: [ai-abuse]
regions: [global]
sectors: [public-sector]
entities:
  - product:claude-desktop
techniques: [T1027.013, T1140, T1082, T1033, T1518.001]
affected_products: ["Anthropic Claude Desktop"]
cves: []
sources:
  - url: "https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md"
    publisher: "LiteLoaderCC"
    date: "2026-12-28"
    role: primary
  - url: "https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/"
    publisher: "IT-Connect"
    date: "2026-12-28"
    role: corroborating
closed_sources: []
evidence:
  - quote: "the latest stable release, `20.3155.2`, has removed `umber-finch`."
    publisher: "LiteLoaderCC"
    source_url: "https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md"
  - quote: "The file was present in the Windows, macOS and Linux applications, at least since 15 December 2026."
    original: "Le fichier était présent dans les applications Windows, macOS et Linux, au moins depuis le 15 décembre 2026."
    publisher: "IT-Connect"
    source_url: "https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/"
verification: single-source
sourcing_note: "One independent analysis; the vendor's statement is read through IT-Connect."
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: C
  credibility: 2
surface_hit: false
actions: []
updates: []
migrated_from: null
---

A third-party analysis of Claude Desktop `19.39161.4` and `20.3155.1` found an encrypted component, `umber-finch`. The server hands the client a temporary key that decrypts a local WebAssembly program, with a list of the checks to run. Run offline on Windows, it made 153 native system queries and built a 136-field report ([LiteLoaderCC, 2026-12-28](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)).

The fields include the Windows machine identifier, TPM public keys, Secure Boot, BitLocker and Defender state, listening ports, hosts-file edits, user names and environment variables. One live capture showed 20 readable fields plus an encrypted block of unknown content, and no reading of conversations was found, although some of the module's requests could not be decrypted. An Anthropic staff member called it a test on some accounts against account farms and resale, and said it is switched off ([IT-Connect, 2026-12-28](https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/)).

**Exposure:** Windows, macOS and Linux builds since at least 15 December 2026. `20.3155.2`, and `19.39161.8` on the previous branch, no longer contain the module. Another audit says the enterprise setting `disableEssentialTelemetry` blocked it ([IT-Connect, 2026-12-28](https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/)).

**Detection:** software inventory: Claude Desktop below `20.3155.2` (or `19.39161.8` on the previous branch), or the `umber-finch.bin` file inside an installed copy.

**Defender takeaway:** update managed installs, and where device or user data matters, ask the vendor what was collected on which accounts.

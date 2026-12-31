---
schema: 1
kind: research
title: "Claude Desktop shipped a server-unlocked device-check module, removed in 20.3155.2 (stable)"
headline: "Claude Desktop carried a remotely unlocked device-check module, removed in 20.3155.2 (stable)"
summary: >
  Anthropic confirms it ran a device-check test in Claude Desktop from December 15 to 27 on fewer than 10% of
  consumer accounts, never Team or Enterprise. Fixed versions are out for every desktop release channel.
discovered_at: "2026-12-29T04:39:40Z"
updated_at: "2026-12-31T04:47:53Z"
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
  - url: "https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude"
    publisher: "Anthropic"
    date: "2026-12-29"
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
verification: multi-source
sourcing_note: "One independent analysis; Anthropic's help article confirms the test, its dates, the accounts and the fixed versions."
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: C
  credibility: 1
surface_hit: false
actions: []
updates:
  - at: "2026-12-31T04:47:53Z"
    run_id: 2026-12-31T0355Z-intel
    type: update
    summary: >
      Anthropic confirms the device check, a fraud-prevention test on fewer than 10% of consumer accounts
      from December 15 to 27; it collected hashed device identifiers and security settings, not chats or
      documents.
    fields: [body, classification, headline, sources, sourcing_note, summary, title, verification]
migrated_from: null
---

A third-party analysis of Claude Desktop `19.39161.4` and `20.3155.1` found an encrypted component, `umber-finch`. The server hands the client a temporary key that decrypts a local WebAssembly program, with a list of the checks to run. Run offline on Windows, it made 153 native system queries and built a 136-field report ([LiteLoaderCC, 2026-12-28](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md)).

The fields include the Windows machine identifier, TPM public keys, Secure Boot, BitLocker and Defender state, listening ports, hosts-file edits, user names and environment variables. One live capture showed 20 readable fields plus an encrypted block of unknown content, and no reading of conversations was found, although some of the module's requests could not be decrypted. An Anthropic staff member called it a test on some accounts against account farms and resale, and said it is switched off ([IT-Connect, 2026-12-28](https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/)).

**Exposure:** personal Free, Pro, Max or Ultra accounts, even on work devices, between December 15 and 27; Anthropic says Team and Enterprise accounts, third-party installs and Claude for Government were never included. The test is removed in `20.3155.2` (stable), `20.9373.0` or higher (latest) and `19.39161.8` or higher (staggered) ([Anthropic, 2026-12-29](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)). The module was in the Windows, macOS and Linux applications at least since 15 December ([IT-Connect, 2026-12-28](https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/)). Anthropic says its iOS and Android apps held similar test code that collected data, now off, with removal updates still to come ([Anthropic, 2026-12-29](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)). Another audit says the enterprise setting `disableEssentialTelemetry` blocked it ([IT-Connect, 2026-12-28](https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/)).

**Detection:** software inventory: Claude Desktop below the fixed version of its channel. Anthropic says the `umber-finch` file does not mean the check ran or that data was collected ([Anthropic, 2026-12-29](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).

**Defender takeaway:** update managed and Linux installs, which do not update themselves, and check whether staff used personal plans on work devices.

## Update — 2026-12-31T04:47:53Z

Anthropic confirms the device check: a fraud-prevention test from December 15 to 27 on fewer than 10% of consumer accounts, never Team, Enterprise or API accounts, or Claude Code in the terminal. It collected hashed machine identifiers, hardware serial numbers and TPM public keys, disk-encryption, antivirus and VPN status and whether an employer managed the device, but not chats or documents. Managed installs and Linux apt installs need IT action to update ([Anthropic, 2026-12-29](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)).

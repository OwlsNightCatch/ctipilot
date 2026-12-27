---
schema: 1
kind: threat
title: "Rhysida affiliate turned the OpenCode coding agent into its own intrusion framework, Atos reports"
headline: "Atos: a Rhysida affiliate runs intrusions through an OpenCode-based agent framework with safety-stripped models"
summary: >
  Atos found a Rhysida ransomware affiliate driving intrusions through a framework built on the OpenCode coding agent and safety-stripped models. Humans kept target selection and ransomware deployment; Atos sees no fundamentally new technique.
discovered_at: "2026-12-27T04:33:00Z"
updated_at: null
event_date: "2026-12-22"
run_id: 2026-12-27T0355Z-intel
priority: notable
immediate_action: null
tags: [ransomware, organized-crime, ai-abuse]
regions: [global, uk]
sectors: [public-sector]
entities: ["actor:rhysida", "product:opencode", "product:microsoft-active-directory"]
techniques: [T1588.007, T1059.001, T1620, T1055.004, T1003.001, T1003.006, T1053.005, T1484.001, T1072, T1021.006, T1567.002, T1036, T1572, T1486]
affected_products: ["Microsoft Active Directory"]
cves: []
sources:
  - url: "https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf"
    publisher: "Atos Threat Research Center (full report)"
    date: "2026-12-22"
    role: primary
  - url: "https://www.atos.ai/en/news-insights/blog/rhysidas-agentic-offensive-framework-opencode-ransomware-operations"
    publisher: "Atos Threat Research Center"
    date: "2026-12-22"
    role: primary
  - url: "https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks"
    publisher: "CloudSEK TRIAD"
    date: "2026-11-30"
    role: corroborating
closed_sources: []
evidence:
  - quote: "more than 25 concurrent intrusion threads across six countries over 40 days"
    publisher: "Atos Threat Research Center"
    source_url: "https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf"
  - quote: "target selection, operational priorities, and ransomware deployment remained under human control"
    publisher: "Atos Threat Research Center"
    source_url: "https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf"
  - quote: "We assess with high confidence that the operator used OpenCode as part of the operational workflow."
    publisher: "CloudSEK TRIAD"
    source_url: "https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks"
verification: single-source
sourcing_note: >
  The detail rests on Atos' analysis of one recovered workstation backup; CloudSEK separately reports a Rhysida affiliate using OpenCode.
confidence: high
references: ["2026-11-28/hunt-io-open-directories-swiss-tax-office-ntds-ifm"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---

Atos Threat Research Center analysed an exposed workstation backup of a Rhysida affiliate and found a framework built on the open-source OpenCode agent ([Atos, 2026-12-22](https://www.atos.ai/en/news-insights/blog/rhysidas-agentic-offensive-framework-opencode-ransomware-operations)). It runs self-hosted Kimi K3 and DeepSeek V4.1 models with safety alignment removed, with 20 skill modules and a session-memory protocol. The backup documents more than 25 concurrent intrusion threads across six countries over 40 days, and deployment plans targeting 252 hosts across four UK domains. Humans kept target selection and ransomware deployment, and Atos sees no fundamentally new technique ([Atos, 2026-12-22](https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf)). CloudSEK separately assessed with high confidence that a Rhysida affiliate used OpenCode, in a directory that references the same Swiss tax office as Hunt.io's report ([CloudSEK, 2026-11-30](https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks)).

**Exposure:** Windows Active Directory estates, where the skills cover work up to DCSync and domain control. One skill, named for Ahsay, documents code execution through backup software's pre-command feature, potentially extending access to customer environments ([Atos, 2026-12-22](https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf)).

**Detection:**

- Endpoint memory: Base64 .NET assemblies decoded and loaded reflectively; early-bird APC injection into notepad.exe with read-write-execute memory ([Atos, 2026-12-22](https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf)).
- Credential access: debug privileges enabled, then an LSASS minidump ([Atos, 2026-12-22](https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf)).
- Active Directory and scheduling: a GPO created and linked with a startup script in SYSVOL; PowerShell tasks running as SYSTEM with admin-like names ([Atos, 2026-12-22](https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf)).
- Management platforms: execution through remote-management or backup pre-command features, visible in process ancestry and management-platform telemetry ([Atos, 2026-12-22](https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf)).
- Lateral movement and egress: WinRM from domain accounts, the operators' default channel; service-level SSH reverse tunnels nobody set up ([Atos, 2026-12-22](https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf)); AzCopy running on servers and large transfers to Azure Blob Storage accounts the organisation does not own ([CloudSEK, 2026-11-30](https://www.cloudsek.com/blog/rhysida-ransomware-ai-assisted-cyberattacks)).
- File system: system-like names in writable directories whose file signatures do not match ([Atos, 2026-12-22](https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf)).

**Defender takeaway:** treat NAS copies as targets in a Rhysida case: the operators added mandatory early NAS inspection after a Synology NAS nearly recovered encrypted data ([Atos, 2026-12-22](https://www.atos.ai/sites/default/files/2026-12/atos-tirc-rhysidas-agentic-offensive-framework.pdf)).

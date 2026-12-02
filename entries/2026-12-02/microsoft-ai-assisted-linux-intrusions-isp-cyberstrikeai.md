---
schema: 1
kind: threat
title: "Microsoft: an AI-assisted intrusion at an internet service provider ran from first console contact to containment in a few hours and was linked to a CyberStrikeAI console, and seven Linux intrusions at government, retail, telecom, rail, education and hosting targets share its command patterns without a confirmed link"
headline: "Microsoft: AI-assisted Linux intrusion at an ISP through PHP shells, plus seven similar cases; hunt command bursts"
summary: >
  Microsoft Security Research describes an intrusion at an internet service provider in which Linux activity was consistent with AI-assisted
  orchestration and the infrastructure was linked to a CyberStrikeAI console: PHP shells reached three peer servers within 13 minutes and an internal
  relay was set up when outbound connections failed. Seven further Linux intrusions, among them a government organization and a national rail
  provider, share its command patterns, but Microsoft names no vulnerability and does not confirm one campaign or operator.
discovered_at: "2026-12-02T04:48:00Z"
updated_at: null
event_date: "2026-12-01"
run_id: 2026-12-02T0355Z-intel
priority: notable
immediate_action: null
tags: [ai-abuse]
regions: [global]
sectors: [telco, public-sector, transport, education, retail]
entities: ["tool:cyberstrikeai", "tool:artex"]
techniques: [T1190, T1059.004, T1505.003, T1552.001, T1552.004, T1213, T1090.001, T1557.001, T1567.004, T1570]
affected_products: []
cves: []
sources:
  - url: "https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/"
    publisher: "Microsoft Security Research"
    date: "2026-12-01"
    role: primary
closed_sources: []
evidence:
  - quote: "Microsoft investigated an intrusion at an internet service provider where rapid, adaptive activity across Linux systems was consistent with AI-assisted orchestration."
    publisher: "Microsoft Security Research"
    source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/"
  - quote: "These are not confirmed CyberStrikeAI operations or one campaign."
    publisher: "Microsoft Security Research"
    source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/"
verification: single-source
sourcing_note: >
  Microsoft is the only source and uses hedged wording (consistent with, assesses, strongly suggests, likely); the page names no CVE, product
  version, actor designation, victim country or confidence level, and its lead paragraph states the seven further cases were driven by AI-enabled
  tooling where its body says likely also driven. The case-level ATT&CK list on the page is not tied to individual cases.
confidence: medium
references:
  - 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  - 2026-11-25/unit42-agentic-ai-attackers-web-shell-footholds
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

Microsoft investigated an intrusion at an internet service provider where rapid, adaptive activity across Linux systems was consistent with AI-assisted orchestration, and linked infrastructure used in the operation to a CyberStrikeAI console ([Microsoft Security Research, 2026-12-01](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)). From the first recovered console contact to containment took a few hours: the operation gained command execution through a custom PHP application (how it got access is not stated), read the application's security configuration and credential-decoding routine, called the application's own database helper to query subscriber records about seven minutes after the first recovered command, uploaded PHP shells to three peer servers within 13 minutes, and later configured one peer as an internal relay for two that could not reach an external destination ([Microsoft Security Research, 2026-12-01](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)). Microsoft reads the speed of that workaround as strongly suggesting AI-assisted orchestration, and says the evidence does not establish complete autonomy or a continuous end-to-end command-and-control session ([Microsoft Security Research, 2026-12-01](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)).

Within the past month the operator replaced the CyberStrikeAI console on the same infrastructure with a modified version of ARTEX, rebranded Hounded; because several unrelated actors use ARTEX, Microsoft says this does not by itself link the operation to earlier reported ARTEX activity ([Microsoft Security Research, 2026-12-01](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)). Seven further Linux intrusions share the ISP case's task-ID naming and shell command patterns: a government organization (WebLogic-origin command execution, then remote-administration and authentication-relay activity), a retailer's Talend integration servers, a telecommunications and payments provider, a national rail transport provider's content-management servers, a business school, a university and a shared hosting provider whose backups yielded password and signing-key material ([Microsoft Security Research, 2026-12-01](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)). The footholds were shells spawned by PHP-FPM, PHP-CGI, WebLogic, Talend and Next.js; Microsoft names no vulnerability, says these are not confirmed CyberStrikeAI operations or one campaign, and could not tell whether one operator was involved ([Microsoft Security Research, 2026-12-01](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)).

**Exposure:** a Linux server that runs an internet-facing PHP, WebLogic, Talend or Next.js application whose account can read application configuration, stored credentials, keys or backups; Microsoft gives no vulnerable version for the footholds ([Microsoft Security Research, 2026-12-01](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)).

**Detection:** Microsoft's hunting recipes look in process telemetry for application runtimes (PHP, Java, Node, Apache, nginx) as initiating or parent process of shells that run batches of commands printing label lines that start with ===, ### or ---, for 20 or more distinct command lines per host within one minute under PHP, Java or Node, for command lines that read credential and key files such as .env, wp-config.php, authorized_keys or id_rsa, for curl uploads to a notification service, and for authentication-relay tool names, with thresholds to be tuned ([Microsoft Security Research, 2026-12-01](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)). The relay hides egress: native executables contacted local listeners rather than public addresses, so hunts limited to binaries making direct internet connections could miss the activity, and Microsoft advises alerting when a server forwards traffic for its peers, opens unexpected listeners or rapidly probes the internal network ([Microsoft Security Research, 2026-12-01](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)).

**Defender takeaway:** hunt for bursts of distinct commands under application runtimes and for servers relaying for their peers, not only for outbound connections. After any confirmed shell, rotate the database and service credentials the application could read, replace SSH keys and revoke tokens and sessions, because removing a shell does not invalidate access material that was already exposed ([Microsoft Security Research, 2026-12-01](https://www.microsoft.com/en-us/security/blog/2026/12/01/threat-actors-use-ai-assisted-framework-to-target-linux-systems-cyberstrike/)).

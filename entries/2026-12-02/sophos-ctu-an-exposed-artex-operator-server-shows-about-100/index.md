---
schema: 1
kind: threat
title: "Sophos CTU: an exposed ARTEX operator server shows about 100 organisations targeted, mostly financial, mainly through database paths"
headline: "ARTEX operator server exposed: SQL injection, xp_cmdshell, linked-server abuse seen; alert in the database tier"
summary: >
  Sophos CTU found an exposed server holding the task data of an ARTEX campaign against about 100 organisations between 2026-10-09 and 2026-11-11, about 80 percent in finance and concentrated on Southeast Asian payment and banking firms. Most confirmed escalation paths passed through a database (blind SQL injection, xp_cmdshell, linked-server abuse, MySQL user-defined functions), beside server-side request forgery and credential harvesting, on old configuration weaknesses and not new CVEs. CTU lists database-tier detections and says there is insufficient evidence to attribute the activity.
discovered_at: "2026-12-02T16:49:20Z"
updated_at: null
event_date: "2026-12-02"
run_id: 2026-12-02T1611Z-intel
priority: notable
immediate_action: null
tags: [ai-abuse, sqli]
regions: [apac]
sectors: [finance]
entities: ["tool:artex", "tool:adaptixc2"]
techniques: [T1590, T1595.001, T1595.002, T1595.003, T1596.001, T1596.003, T1594, T1046, T1190, T1069, T1059.003, T1059.004, T1021, T1505.003, T1552.001, T1078, T1606, T1550.001]
affected_products: ["Microsoft SQL Server"]
cves: []
sources:
  - url: "https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign"
    publisher: "Sophos Counter Threat Unit"
    date: "2026-12-02"
    role: primary
closed_sources: []
evidence:
  - quote: "All stages were chained by the framework without operator direction, and each step was conditioned on the previous result."
    publisher: "Sophos Counter Threat Unit"
    source_url: "https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign"
  - quote: "the attacks exploited old, well-known weaknesses caused by poor configuration rather than new vulnerabilities."
    publisher: "Sophos Counter Threat Unit"
    source_url: "https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign"
  - quote: "There is insufficient evidence to attribute this activity to a known threat group."
    publisher: "Sophos Counter Threat Unit"
    source_url: "https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign"
verification: single-source
sourcing_note: >
  Sophos CTU is the only source and describes its own reading of an operator server it found exposed. No independent pickup was found.
confidence: medium
references:
  - 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  - 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial
  - 2026-12-02/microsoft-ai-assisted-linux-intrusions-isp-cyberstrikeai
  - 2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach
  - 2026-11-18/barracuda-cloud-intrusion-vendor-held-key-artex-consistent
  - 2026-11-26/okta-ai-agents-mail-tm-disposable-signups-blocklist-decay
  - 2026-11-29/csirt-italia-ai-agent-bulletin-deepseek-harness-pentagi
  - 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland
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

Sophos Counter Threat Unit (CTU) found an internet-facing server exposing the data of an active intrusion campaign run with ARTEX, an agentic offensive framework that directs LLM agents from discovery to exploitation up to remote code execution ([Sophos CTU, 2026-12-02](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)). The task data covers about 100 organisations, and about 80 percent of the named targets are in finance, with a concentration of payment and banking firms in Southeast Asia ([Sophos CTU, 2026-12-02](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)).

CTU says the attacks used old configuration weaknesses, not new vulnerabilities, and that in the best-evidenced case the framework chained every stage without operator direction: one task mapped more than 30 subdomains of a target, found an internet-facing integration API, confirmed a SQL injection through a Boolean oracle and used an existing database trust to run commands on a second host ([Sophos CTU, 2026-12-02](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)). Most confirmed escalation paths passed through a database: CTU's technique table lists a time-based blind SQL injection confirmed on Microsoft SQL Server, server-role membership checks, xp_cmdshell, linked-server abuse and MySQL user-defined functions on an end-of-life server ([Sophos CTU, 2026-12-02](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)). One branch went from an exposed administration console to credentials in a configuration file, then to MySQL command execution and a PHP web shell on a mounted backup share ([Sophos CTU, 2026-12-02](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)). Other techniques CTU confirmed in the dataset include mapping private address space through a server-side request forgery sink by response latency, reading IBM AS/400 library members over FTP for cloud credentials and minting administrator tokens from an exposed signing key, which a server-side authorization check rejected ([Sophos CTU, 2026-12-02](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)).

CTU found no evidence in the exposed data of bulk exfiltration, ransomware, destructive tooling or extortion, and the task data does not show the automated component deploying a custom implant or loader ([Sophos CTU, 2026-12-02](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)). CTU says an AdaptixC2 backdoor was observed on victims' systems, yet the exposed campaign records do not document its use against any target, and that the access paths, credentials and network maps the campaign produced are usable by whoever holds them and reachable by third parties ([Sophos CTU, 2026-12-02](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)). CTU says there is insufficient evidence to attribute the activity ([Sophos CTU, 2026-12-02](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)).

**Exposure:** internet-facing applications and APIs that pass input into database queries, application database accounts with server-administrator rights, leftover linked-server trusts, xp_cmdshell or MySQL user-defined functions available, server-side URL fetch features that reach private address space, and secrets in configuration files, repository history or legacy consoles ([Sophos CTU, 2026-12-02](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)).

**Detection:** database audit and query logs first, for deliberate time-delay constructs in queries, server-role membership checks issued by an application service account, invocation or enablement of xp_cmdshell, creation of MySQL user-defined functions and statements executed through linked-server relationships ([Sophos CTU, 2026-12-02](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)). Then egress from application and database tiers, because ARTEX confirmed exploitation with out-of-band callbacks such as DNS lookups, and web logs for a server-side URL fetch that resolves to loopback, link-local or private space ([Sophos CTU, 2026-12-02](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)). CTU notes that the AdaptixC2 sample serialises its C2 messages with MessagePack, which helps identify the family because several other commodity frameworks use JSON ([Sophos CTU, 2026-12-02](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)).

**Defender takeaway:** alert on the database signals above, disable xp_cmdshell and MySQL user-defined functions where unused, remove server-administrator roles from application principals and linked-server trusts whose integration has ended, and rotate secrets found in configuration files, repository history and legacy consoles ([Sophos CTU, 2026-12-02](https://www.sophos.com/en-us/blog/backstage-at-an-artex-financial-campaign)).

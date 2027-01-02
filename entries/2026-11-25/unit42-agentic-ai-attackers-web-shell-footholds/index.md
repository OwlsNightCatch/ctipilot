---
schema: 1
kind: threat
title: "Unit 42: more than ten campaigns in July to September 2026 ran autonomous AI agents from web-shell footholds on vulnerable web applications, with a command-gap median of 1.4 seconds, ===[Title]=== script headers and 40 to 100 unique Base64 payloads per session"
headline: "Unit 42: AI agents behind web shells in 10+ campaigns; hunt 1.4 s command gaps and ===[Title]=== headers"
summary: >
  Unit 42 tracked more than ten campaigns between July and September 2026 in which different attackers pointed autonomous AI agents at targets in sectors including government, logistics, manufacturing and education. Every campaign began with a web shell on a vulnerable web application, after which the agent did reconnaissance, credential harvesting, privilege escalation and lateral movement mostly with single-use scripts and no compiled implants. Unit 42 reports no new technique but measurable traces: a median gap of 1.4 seconds between commands in a subset of attacks (23.9 seconds in the human phase), section headers such as ===[Title]=== in every campaign, and 40 to 100 unique Base64 payloads per session.
discovered_at: "2026-11-25T04:40:00Z"
updated_at: "2026-12-02T21:13:22Z"
event_date: "2026-11-24"
run_id: 2026-11-25T0356Z-intel
priority: notable
immediate_action: null
tags: [ai-abuse]
regions: [global]
sectors: [public-sector, transport, manufacturing, education]
entities: [tool:cyberstrikeai, tool:artex, tool:pentagi, tool:cairn-exploitation-engine]
techniques: [T1190, T1505.003, T1059.006, T1059.001, T1068, T1552.005, T1580, T1021.002, T1518.001, T1110.001, T1059.003, T1059.004, T1078.004, T1552.001, T1555.006]
affected_products: []
cves: []
sources:
  - url: "https://unit42.paloaltonetworks.com/autonomous-ai-agent-threat-campaigns/"
    publisher: "Palo Alto Networks Unit 42"
    date: "2026-11-24"
    role: primary
  - url: "https://reliaquest.com/blog/threat-spotlight-how-ai-agents-turned-one-exposed-endpoint-into-a-server-takeover/"
    publisher: "ReliaQuest"
    date: "2026-10-07"
    role: corroborating
  - url: "https://arcticwolf.com/resources/blog/agentic-intrusions-in-the-wild/"
    publisher: "Arctic Wolf Labs"
    date: "2026-12-02"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Once an AI operator took command, the median inter-command gap dropped to 1.4 seconds."
    publisher: "Palo Alto Networks Unit 42"
    source_url: "https://unit42.paloaltonetworks.com/autonomous-ai-agent-threat-campaigns/"
  - quote: "In every campaign that we observed, AI operators used section headers in shell commands and scripts, such as ===[Title]===."
    publisher: "Palo Alto Networks Unit 42"
    source_url: "https://unit42.paloaltonetworks.com/autonomous-ai-agent-threat-campaigns/"
  - quote: "On Windows, IIS worker processes spawned cmd.exe, PowerShell, and scripting utilities. On Linux, PHP-FPM workers spawned shell commands."
    publisher: "Arctic Wolf Labs"
    source_url: "https://arcticwolf.com/resources/blog/agentic-intrusions-in-the-wild/"
  - quote: "In one sequence, a production application secret was retrieved and then modified 16 times."
    publisher: "Arctic Wolf Labs"
    source_url: "https://arcticwolf.com/resources/blog/agentic-intrusions-in-the-wild/"
verification: multi-source
sourcing_note: "Unit 42's campaign telemetry is one vendor's and no victims are named, and the labelling of the activity as agentic is Unit 42's inference. Unit 42 says no behavioural marker links the activity to a specific model or framework. ReliaQuest corroborates only that the same address acted as a staging host with a CyberStrikeAI login page and says it could not tell whether that tool played a part in its own incident. Arctic Wolf Labs reports its own telemetry of the same web-shell pattern and of a cloud pivot, and names no victims."
confidence: medium
references:
  - 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  - 2026-11-14/cyberstrikeai-aws-cloudtrail-intrusion-one-source-ip
  - 2026-10-09/reliaquest-llm-agents-spring-batch-tomcat-nashorn-system
  - 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions: []
updates:
  - at: "2026-12-02T21:13:22Z"
    run_id: 2026-12-02T2049Z-intel
    type: update
    summary: >
      Arctic Wolf Labs reports its own telemetry of the same web-shell pattern on IIS and PHP applications
      and adds a cloud pivot: an actor using an ARTEX fork moved from an IIS application hosted in EC2
      into AWS within about two hours, validated six IAM users in four seconds and read and rewrote a
      production secret.
    fields: [body, entities, evidence, sources, sourcing_note, techniques, verification]
migrated_from: null
---

Unit 42 tracked more than ten global campaigns between July and September 2026 in which different attackers deployed autonomous AI agents, against sectors including government, logistics, manufacturing, agriculture and education. Every campaign began with a web shell deployed through a vulnerable web application, typically supplied by the human operator, after which the agent did reconnaissance, credential harvesting, privilege escalation and lateral movement; Unit 42 names no product, CVE or flaw class for the entry vectors and says the novelty was speed and efficiency, not technique ([Unit 42, 2026-11-24](https://unit42.paloaltonetworks.com/autonomous-ai-agent-threat-campaigns/)).

The traces: a median gap of 1.4 seconds between commands once an agent took over, against 23.9 seconds in the human phase of a subset of attacks; about 800 unique commands in 140 minutes in one case; section headers such as ===[Title]=== in shell commands and scripts in every campaign and step-by-step reasoning notes in more than half; 40 to 100 unique, target-tailored Base64 payloads per session; and no compiled implants, the arsenal being in most cases simple single-use scripts such as PHP web shells, PowerShell WMI backdoors and Python credential harvesters. The agents probed defences: the same find command ran on six endpoints excluding three security vendors, and one agent applied strace to the Microsoft Defender for Endpoint daemon ([Unit 42, 2026-11-24](https://unit42.paloaltonetworks.com/autonomous-ai-agent-threat-campaigns/)).

The Copy Fail exploit recurred across several organisations; in a different attack sequence an agent tried the public PwnKit and CVE-2024-1086 binaries, then wrote custom C on the target and rewrote the exploit in Python, and Unit 42 saw agents try five techniques in sequence when earlier ones failed. In one AWS case it switched to IMDSv2 token acquisition after IMDSv1 was blocked and enumerated 20 services across eight regions; in another it pushed web shells to more than 40 locations on a Windows IIS server within 26 minutes, and Unit 42 describes another agent that found a vendor's GitLab credentials on a victim's web server and tried to brute-force access to that GitLab instance, exploiting no GitLab flaw ([Unit 42, 2026-11-24](https://unit42.paloaltonetworks.com/autonomous-ai-agent-threat-campaigns/)).

Unit 42 found no behavioural marker tying the activity to a model or framework; a command-and-control address in one campaign also hosted a CyberStrikeAI instance, from which it infers the orchestration platform ([Unit 42, 2026-11-24](https://unit42.paloaltonetworks.com/autonomous-ai-agent-threat-campaigns/)). ReliaQuest saw a credential-gated CyberStrikeAI login page on a staging host and could not determine whether the tool played a part ([ReliaQuest, 2026-10-07](https://reliaquest.com/blog/threat-spotlight-how-ai-agents-turned-one-exposed-endpoint-into-a-server-takeover/)).

**Exposure:** internet-facing web servers that host a vulnerable web application; Unit 42 does not name the applications.

**Detection:** in process-lineage telemetry, shells and scripts spawned through a web shell's `sh -c` interface in bursts seconds apart, with ===[Title]=== headers or reasoning-style comments and many unique Base64 payloads; the same enumeration command across hosts excluding security-product directories, and tracing of the endpoint-security daemon; on cloud workloads, a switch to IMDSv2 token requests after IMDSv1 is blocked.

**Triage:** Base64 commands and reconnaissance appear in human-operated intrusions; Unit 42's discriminators are the volume and uniqueness of payloads, the command cadence and the headers, which it says rarely appear in human-operated attacks except with pre-coded scripts.

**Defender takeaway:** hunt web-server hosts for these traces, looking for volumes of single-use scripts rather than malware families, and close the web-tier entry first; enforce MFA, sign-in rate limiting and source-address restriction on services whose credentials sit on web servers, as Unit 42 advises for GitLab.

## Update — 2026-12-02T21:13:22Z

Arctic Wolf Labs reports from its own telemetry on agentic penetration-testing frameworks, naming ARTEX, PentAGI, CyberStrikeAI, CAIRN and Redamon among those it observed in connection with malicious activity, and says targets included IIS and PHP-based applications supporting business or administrative workflows, often with file-upload or data-processing functionality, and that on Windows IIS worker processes spawned cmd.exe, PowerShell and scripting utilities while on Linux PHP-FPM workers spawned shell commands ([Arctic Wolf, 2026-12-02](https://arcticwolf.com/resources/blog/agentic-intrusions-in-the-wild/)). In one Linux intrusion 90 distinct commands ran over two hours with a median interval of 27 seconds, and task markers such as ===CREDS=== and ===GROUPS=== separated command output from the surrounding HTTP response ([Arctic Wolf, 2026-12-02](https://arcticwolf.com/resources/blog/agentic-intrusions-in-the-wild/)). Arctic Wolf describes the intervals between discovery, credential use, service probing and data access as frequently measured in seconds ([Arctic Wolf, 2026-12-02](https://arcticwolf.com/resources/blog/agentic-intrusions-in-the-wild/)), and its 27-second median is far slower than Unit 42's 1.4-second figure, so command cadence is a lead rather than a fixed threshold.

In an intrusion Arctic Wolf associates with AntiFox, an ARTEX fork, activity moved from an IIS application hosted in EC2 to the wider AWS environment, and within about two hours the actor used credentials from residential proxy infrastructure to enumerate cloud identities and services ([Arctic Wolf, 2026-12-02](https://arcticwolf.com/resources/blog/agentic-intrusions-in-the-wild/)). Recovered access keys were used to call GetCallerIdentity, six IAM users were validated within four seconds, and several minutes later an EC2 instance-role identity was validated and used ([Arctic Wolf, 2026-12-02](https://arcticwolf.com/resources/blog/agentic-intrusions-in-the-wild/)). The actor then retrieved stored secrets from AWS Secrets Manager, in one sequence retrieving and then modifying a production application secret 16 times, and enumerated Bedrock models, agents, action groups and knowledge bases ([Arctic Wolf, 2026-12-02](https://arcticwolf.com/resources/blog/agentic-intrusions-in-the-wild/)).

Arctic Wolf says every observed intrusion still depended on known vulnerabilities, exposed services and usable credentials, and that its detections surfaced web shells, malicious web-server commands and malicious outbound communications regardless of the model behind them ([Arctic Wolf, 2026-12-02](https://arcticwolf.com/resources/blog/agentic-intrusions-in-the-wild/)).

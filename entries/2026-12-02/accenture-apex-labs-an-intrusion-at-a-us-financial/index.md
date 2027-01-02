---
schema: 1
kind: incident
title: "Accenture APEX Labs: an intrusion at a US financial organisation, matching ARTEX tradecraft, abused password reset, MFA enrolment, open sign-up and an API key"
headline: "Accenture: ARTEX-style intrusion abused password reset, MFA enrolment and an APIM key; alert on the sequence"
summary: >
  Accenture APEX Labs describes an intrusion at a US financial organisation, active from 2026-07-30, that took over administrator accounts by abusing password reset and MFA enrolment, created accounts through open self-registration and used an API Management subscription key to mint storage SAS tokens, ending in about 8.6 GB of exfiltration. APEX assesses with moderate confidence that ARTEX-derived or comparable agentic tooling supported parts of it, saw no ARTEX-specific markers, and favors sequence and velocity detections over static indicators.
discovered_at: "2026-12-02T13:49:20Z"
updated_at: null
event_date: "2026-12-01"
run_id: 2026-12-02T1325Z-intel
priority: notable
immediate_action: null
tags: [ai-abuse, identity, cloud, data-breach]
regions: [us]
sectors: [finance]
entities: ["tool:artex", "tool:scopeweaver", "incident:accenture-apex-us-financial-artex-style-intrusion-2026-07"]
techniques: [T1595.002, T1595.003, T1110.003, T1098.005, T1136.003, T1078.004, T1530, T1565.001]
affected_products: ["Microsoft Azure API Management", "Microsoft Azure Blob Storage"]
cves: []
sources:
  - url: "https://accenture.github.io/cyber-intelligence/artex-intrusion/"
    publisher: "Accenture APEX Labs"
    date: "2026-12-01"
    role: primary
closed_sources: []
evidence:
  - quote: "APEX Labs assesses ARTEX-derived or comparable agentic tooling supported portions of the intrusion."
    publisher: "Accenture APEX Labs"
    source_url: "https://accenture.github.io/cyber-intelligence/artex-intrusion/"
  - quote: "nor could we establish when the operator began using the framework or for which stages of the attack."
    publisher: "Accenture APEX Labs"
    source_url: "https://accenture.github.io/cyber-intelligence/artex-intrusion/"
  - quote: "In a later sequence on an administrator account, a password was established about 0.9 seconds after the reset."
    publisher: "Accenture APEX Labs"
    source_url: "https://accenture.github.io/cyber-intelligence/artex-intrusion/"
  - quote: "The available evidence confirms successful writes but does not, by itself, establish that those files were executed as web shells."
    publisher: "Accenture APEX Labs"
    source_url: "https://accenture.github.io/cyber-intelligence/artex-intrusion/"
verification: single-source
sourcing_note: >
  Accenture APEX Labs, the responding firm, is the only source and describes a case it investigated; the victim is unnamed beyond "US-based financial sector organization" and no vulnerable product or CVE is named. The ARTEX link is APEX's moderate-confidence assessment: it saw no ARTEX-specific markers and could not establish when the operator began using the framework or for which stages. The report also publishes network indicators and detection rules. The page prints only "December 2026"; the date used is that of the commit that added it to the publisher's repository.
confidence: medium
references:
  - 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  - 2026-11-28/kudelski-offensive-ai-identity-lifecycle-insurer
  - 2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland
  - 2026-11-18/barracuda-cloud-intrusion-vendor-held-key-artex-consistent
  - 2026-11-26/okta-ai-agents-mail-tm-disposable-signups-blocklist-decay
  - 2026-11-29/csirt-italia-ai-agent-bulletin-deepseek-harness-pentagi
  - 2026-12-02/microsoft-ai-assisted-linux-intrusions-isp-cyberstrikeai
  - 2026-10-02/zammad-cve-2026-102489-102490-exploited-divd-breach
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

Accenture APEX Labs investigated an intrusion at a US financial sector organisation whose behavior matched published ARTEX tradecraft, with malicious activity from 2026-07-30, four days after ARTEX's public release ([Accenture APEX Labs, 2026-12-01](https://accenture.github.io/cyber-intelligence/artex-intrusion/)). APEX assesses with moderate confidence that ARTEX-derived or comparable agentic tooling supported parts of it, citing the high-velocity pattern and the same source address hosting a ScopeWeaver console, an ARTEX derivative, in October 2026; it saw no ARTEX-specific markers and could not establish when the operator began using the framework or for which stages ([Accenture APEX Labs, 2026-12-01](https://accenture.github.io/cyber-intelligence/artex-intrusion/)). APEX notes that the FBI reported actors using ARTEX across finance, government, technology, defense and healthcare ([Accenture APEX Labs, 2026-12-01](https://accenture.github.io/cyber-intelligence/artex-intrusion/)).

After path guessing and a Nuclei scan, a password-grant sweep against staff usernames failed with thousands of failed logins, and the attacker switched to account-recovery abuse: in the first takeover a password was set about five minutes after a reset ticket, the attacker then enrolled its own TOTP factor and signed in as an administrator, and in a later sequence on an administrator account the password was set about 0.9 seconds after the reset ([Accenture APEX Labs, 2026-12-01](https://accenture.github.io/cyber-intelligence/artex-intrusion/)). Accounts were also created through an open self-registration endpoint ([Accenture APEX Labs, 2026-12-01](https://accenture.github.io/cyber-intelligence/artex-intrusion/)). The attacker then probed a document system and a server-side HTML-to-PDF converter with path-traversal, SSRF-style and UNC-path tests, and used an API Management subscription key to request SAS tokens for Azure storage ([Accenture APEX Labs, 2026-12-01](https://accenture.github.io/cyber-intelligence/artex-intrusion/)). Thirteen stored documents were modified within 19 seconds, .aspx and .html files with shell-like names were uploaded, and about 8.6 GB across about 8,000 files left the environment; APEX says the evidence does not establish that the uploaded files were executed as web shells ([Accenture APEX Labs, 2026-12-01](https://accenture.github.io/cyber-intelligence/artex-intrusion/)).

**Exposure:** organisations whose identity platform lets a password reset lead straight to a new password and a new MFA factor, that leave public self-registration open on internal or admin applications, or that hold long-lived API Management subscription keys able to mint storage SAS tokens; the report names no vulnerable product or CVE ([Accenture APEX Labs, 2026-12-01](https://accenture.github.io/cyber-intelligence/artex-intrusion/)).

**Detection:** authentication logs for a password-reset request, a password change within minutes, a new MFA factor enrolment and a successful login from a source new to that user, in that order, and for one source requesting resets for several users or failing logins for many; API Management gateway logs for one subscription key with high call volume or many source addresses within minutes; storage logs for writes of active content such as .aspx and .html through SAS, anonymous or account-key access, and bulk overwrites within seconds; web logs for file://, UNC or internal addresses in URL parameters and for converters making outbound requests; and anomalous download volume per identity or key. APEX judges sequence and velocity detections likely to be more effective than static indicators, because ARTEX infrastructure and tool fingerprints change ([Accenture APEX Labs, 2026-12-01](https://accenture.github.io/cyber-intelligence/artex-intrusion/)).

**Defender takeaway:** alert on the reset-to-enrolment sequence, make a password reset unable to enrol a new MFA factor, close open self-registration on internal and admin applications, and rotate API Management keys and issue only short-lived, read-only user delegation SAS tokens; where the chain is found, review accounts and authentication factors created or changed since the first activity and revoke sessions and refresh tokens ([Accenture APEX Labs, 2026-12-01](https://accenture.github.io/cyber-intelligence/artex-intrusion/)).

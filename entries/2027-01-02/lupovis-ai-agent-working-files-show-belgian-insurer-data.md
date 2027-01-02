---
schema: 1
kind: threat
title: "Lupovis: AI agent working files show Belgian insurer data collected via leaked app credentials and Graph"
headline: "Lupovis: AI agent took a Belgian insurer's data with leaked app secrets, Microsoft Graph and Power BI"
summary: >
  An AI agent collected a Belgian insurer's customer data through leaked application credentials, Microsoft Graph,
  Power BI and CRM APIs, without an exploit in the files Lupovis obtained. Tenants whose app secrets read data
  tenant-wide face the same route if a secret leaks.
discovered_at: "2027-01-02T04:38:18Z"
updated_at: null
event_date: "2026-12-02"
run_id: 2027-01-02T0355Z-intel
priority: notable
immediate_action: null
tags: [data-breach, cloud, identity, ai-abuse]
regions: [europe]
sectors: [finance]
entities: ["product:microsoft-entra-id", "product:microsoft-graph", "product:microsoft-sharepoint-online", "product:microsoft-power-bi", "product:microsoft-dataverse"]
techniques: [T1552.001, T1078.004, T1550.001, T1069.003, T1087.004, T1213.002, T1530, T1119, T1560.001, T1048, T1572]
affected_products: ["Microsoft Entra ID", "Microsoft Graph", "Microsoft Power BI", "Microsoft SharePoint Online", "Microsoft Dataverse"]
cves: []
sources:
  - url: "https://www.lupovis.io/blog/belgian-insurer-ai-agent-ledger-4-6-million-identities"
    publisher: "Lupovis"
    date: "2027-01-01"
    role: primary
closed_sources: []
evidence:
  - quote: "Three routes appear, all of them API access with credentials rather than exploits."
    publisher: "Lupovis"
    source_url: "https://www.lupovis.io/blog/belgian-insurer-ai-agent-ledger-4-6-million-identities"
verification: single-source
sourcing_note: "Single source for the agent analysis: Lupovis, from files it obtained. The insurer is not named; Lupovis says it disclosed an incident on cloud-hosted customer support systems on 8 December 2026."
confidence: medium
references: ["2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
surface_hit: false
actions: []
updates: []
migrated_from: null
---

Lupovis obtained the working files of an AI agent that collected a Belgian insurer's data. They hold no initial-access report and show three API routes: client-credentials tokens for the insurer's own API gateway with hard-coded secrets, an Entra ID app-only token for Power BI, and CRM data whose file names point to Dataverse ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/belgian-insurer-ai-agent-ledger-4-6-million-identities)).

Its progress log shows SharePoint indexing under way on 2 December ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/belgian-insurer-ai-agent-ledger-4-6-million-identities)). The agent walked Microsoft 365 groups through Microsoft Graph and downloaded files by priority score. It opened PDFs with passwords taken from their file names, reported 37 secrets in scripts and documents and synced data to the operator's server over SSH ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/belgian-insurer-ai-agent-ledger-4-6-million-identities)).

**Exposure:** Microsoft 365, Power BI and Dataverse tenants whose app registrations hold client secrets with tenant-wide read rights, and own APIs whose client-credentials secrets sit in code, configuration or documents ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/belgian-insurer-ai-agent-ledger-4-6-million-identities)).

**Detection:**

- Authentication logs: service-principal sign-ins from an app and address pair not seen in the previous 60 days ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/belgian-insurer-ai-agent-ledger-4-6-million-identities)).
- Application logs: Microsoft Graph activity logs, if enabled, showing one app walking every group's drives and lists ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/belgian-insurer-ai-agent-ledger-4-6-million-identities)).
- Audit logs: a few hundred app-only SharePoint downloads as `app@sharepoint` in an afternoon, spread across sites; Power BI dataset queries by apps; Dataverse bulk reads by application users, with activity logging on ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/belgian-insurer-ai-agent-ledger-4-6-million-identities)).
- Network telemetry: SSH, `rsync` or token requests involving the two operator addresses Lupovis publishes ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/belgian-insurer-ai-agent-ledger-4-6-million-identities)).

**Triage:** scheduled integrations sign in as service principals too. The signal is an app that always used your own cloud and now signs in from a hosting provider ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/belgian-insurer-ai-agent-ledger-4-6-million-identities)).

**Defender takeaway:** rotate tenant-wide Graph, SharePoint, Power BI and Dataverse app secrets and your APIs' client secrets, limit the Power BI service-principal API setting to one security group, restrict service-principal sign-ins to named locations, and search SharePoint for secret-bearing scripts and password-named files ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/belgian-insurer-ai-agent-ledger-4-6-million-identities)).

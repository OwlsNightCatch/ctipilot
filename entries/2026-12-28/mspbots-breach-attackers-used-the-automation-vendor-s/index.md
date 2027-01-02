---
schema: 1
kind: incident
title: "MSPbots breach: attackers used the automation vendor's Microsoft 365 app access and stored secrets"
headline: "MSPbots breach: attackers used its Microsoft 365 apps; revoke every key, consent and secret"
summary: >
  Attackers used the Entra applications and stored secrets of MSP automation vendor MSPbots to reach customers' Microsoft 365 tenants and IT Glue. Current and former customers are told to revoke every credential.
discovered_at: "2026-12-28T04:43:06Z"
updated_at: null
event_date: "2026-12-24"
run_id: 2026-12-28T0355Z-intel
priority: notable
immediate_action: null
tags: [data-breach, supply-chain, identity, cloud]
regions: [global]
sectors: [technology]
entities: ["incident:mspbots-breach-2026-12", "product:mspbots"]
techniques: [T1199, T1059, T1552, T1550.001, T1555]
affected_products: ["MSPbots"]
cves: []
sources:
  - url: "https://community.hudu.com/discussions/post/mspbots-security-incident-what-hudu-customers-should-do-now-OoE3U75jzVbArEg"
    publisher: "Hudu"
    date: "2026-12-25"
    role: primary
  - url: "https://smtpedia.com/mspbots-breach-revoke-api-keys-microsoft-365-entra-apps/"
    publisher: "SMTPedia"
    date: "2026-12-26"
    role: corroborating
  - url: "https://guardz.com/blog/mspbots-breach-microsoft-365/"
    publisher: "Guardz"
    date: "2026-12-27"
    role: corroborating
closed_sources: []
evidence:
  - quote: "MSPbots has disclosed a security breach and is asking current and past customers to revoke all API keys and access connected to its platform, including Hudu."
    publisher: "Hudu"
    source_url: "https://community.hudu.com/discussions/post/mspbots-security-incident-what-hudu-customers-should-do-now-OoE3U75jzVbArEg"
  - quote: "MSPbots has not said how the attackers got in, what data they took or how many customers are affected."
    publisher: "SMTPedia"
    source_url: "https://smtpedia.com/mspbots-breach-revoke-api-keys-microsoft-365-entra-apps/"
verification: multi-source
sourcing_note: "Attack details are Huntress's, relayed by SMTPedia, and MSPbots' request is relayed by Hudu and SMTPedia. Guardz reports its own telemetry."
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 1
surface_hit: false
actions:
  - "Export each MSPbots application's grants, then remove it from every Microsoft 365 tenant and revoke the sessions and reset the password of the administrator who consented."
  - "Revoke every API key MSPbots held (PSA, RMM, IT Glue, Hudu), issue no new one until MSPbots says reconnecting is safe, and rotate the secrets it used, the IT Glue or Hudu passwords those keys could read and any credentials typed into Hudu articles or company notes, former integrations included."
  - "Export and keep, then search, Entra ID, Exchange and documentation-tool audit logs (self-hosted Hudu: web server or reverse proxy access logs) from 23 December for MSPbots application sign-ins, new app credentials or consent grants, new inbox or transport rules and bulk password reads."
updates: []
migrated_from: null
---

MSPbots, a vendor of triage and automation tools that hold credentials to the systems managed service providers (MSPs) run for clients ([SMTPedia, 2026-12-26](https://smtpedia.com/mspbots-breach-revoke-api-keys-microsoft-365-entra-apps/)), asks current and past customers to revoke all API keys and access ([Hudu, 2026-12-25](https://community.hudu.com/discussions/post/mspbots-security-incident-what-hudu-customers-should-do-now-OoE3U75jzVbArEg)). Huntress says that on 24 December an attacker sent SQL queries through MSPbots' cloud to its agent on an MSP's PSA server, extracted a stored Microsoft 365 application secret and enabled command execution. On 25 December it confirmed malicious use of MSPbots Entra applications in other environments, and more than 450 IT Glue passwords were read at a second MSP in about 12 minutes ([SMTPedia, 2026-12-26](https://smtpedia.com/mspbots-breach-revoke-api-keys-microsoft-365-entra-apps/)). Entry point, data taken and number of customers are unknown ([SMTPedia, 2026-12-26](https://smtpedia.com/mspbots-breach-revoke-api-keys-microsoft-365-entra-apps/)). In one US tenant Guardz saw scheduled Microsoft Planner plan-list reads by the integration under an administrator identity until 25 December, but no new role, app secret or mailbox rule, and judged the tenant exposed rather than compromised ([Guardz, 2026-12-27](https://guardz.com/blog/mspbots-breach-microsoft-365/)).

**Exposure:** MSPs that use or used MSPbots, and clients whose Microsoft 365, IT Glue, Hudu, PSA or RMM systems were connected to it ([SMTPedia, 2026-12-26](https://smtpedia.com/mspbots-breach-revoke-api-keys-microsoft-365-entra-apps/)).

**Detection:** logs from 23 December onward ([SMTPedia, 2026-12-26](https://smtpedia.com/mspbots-breach-revoke-api-keys-microsoft-365-entra-apps/)):

- Entra ID: new app credentials, consent grants or role assignments, and non-interactive or service-principal sign-ins by the MSPbots application ID doing anything new ([Guardz, 2026-12-27](https://guardz.com/blog/mspbots-breach-microsoft-365/)).
- Exchange: new inbox rules, forwarding and transport rules.
- IT Glue and Hudu: password reads through MSPbots API keys; on self-hosted Hudu, unfamiliar API activity in the web server or reverse proxy access logs ([Hudu, 2026-12-25](https://community.hudu.com/discussions/post/mspbots-security-incident-what-hudu-customers-should-do-now-OoE3U75jzVbArEg)).
- PSA server: SQL queries sent to the MSPbots agent and command execution newly enabled.

**Defender takeaway:** if an MSP runs your tenant, ask whether it ever connected MSPbots, former use included, and what it has revoked.

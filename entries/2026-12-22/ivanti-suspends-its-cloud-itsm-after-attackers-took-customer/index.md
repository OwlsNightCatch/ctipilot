---
schema: 1
kind: incident
title: "Ivanti suspends its cloud ITSM after attackers took customer-supplied integration credentials and used them against Microsoft 365 tenants"
headline: "Ivanti cloud ITSM suspended: stolen integration credentials used against Microsoft 365; rotate what you gave it"
summary: >
  Ivanti suspended its cloud-hosted ITSM on 2026-12-21 after attackers accessed credentials customers had shared with it, and said on 2026-12-22 that all commercial ITSM customers should treat them as compromised. Microsoft, tracking the activity as Storm-3429, saw application secrets used against Microsoft Graph, mailbox searches and new credentials added for persistence. Rotate every secret, mail and identity ones first, and review service-principal activity.
discovered_at: "2026-12-22T04:29:10Z"
updated_at: "2026-12-23T04:30:18Z"
event_date: "2026-12-21"
run_id: 2026-12-22T0355Z-intel
priority: high
immediate_action: null
tags: [supply-chain, cloud, identity, ai-abuse]
regions: [global]
sectors: [technology]
entities: ["incident:ivanti-itsm-cloud-credential-database-incident-2026-12", "actor:storm-3429", "product:ivanti-neurons-for-itsm"]
techniques: [T1199, T1078.004, T1087.004, T1069.003, T1098.001, T1114.002, T1119, T1552.008, T1555.006, T1580]
affected_products: ["Ivanti Neurons for ITSM"]
cves: []
sources:
  - url: "https://status.ivanticloud.com/incidents/7s1snlgcr914"
    publisher: "Ivanti Cloud status page"
    date: "2026-12-21"
    role: primary
  - url: "https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html"
    publisher: "The Hacker News"
    date: "2026-12-22"
    role: corroborating
  - url: "https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/"
    publisher: "Nomios UK Cyber Defence Operations Centre"
    date: "2026-12-21"
    role: corroborating
  - url: "https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/"
    publisher: "IT-Connect"
    date: "2026-12-22"
    role: corroborating
  - url: "https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/"
    publisher: "Microsoft Security Research"
    date: "2026-12-23"
    role: primary
  - url: "https://expel.com/blog/ivanti-itsm-incident-entra-app-access/"
    publisher: "Expel"
    date: "2026-12-22"
    role: corroborating
  - url: "https://ccb.belgium.be/advisories/warning-ivanti-itsm-cloud-security-incident-compromised-integration-credentials-used"
    publisher: "Centre for Cybersecurity Belgium (CCB)"
    date: "2026-12-22"
    role: corroborating
closed_sources: []
evidence:
  - quote: "To contain a security incident, Ivanti has proactively suspended ITSM service."
    publisher: "Ivanti Cloud status page"
    source_url: "https://status.ivanticloud.com/incidents/7s1snlgcr914"
  - quote: "Our investigation has confirmed successful authentication using existing application credentials, followed by suspicious Microsoft Graph activity."
    publisher: "Nomios UK Cyber Defence Operations Centre"
    source_url: "https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/"
  - quote: "credentials harvested during the attack have been used on a limited number of customers' environments"
    publisher: "Ivanti, quoted by The Hacker News"
    source_url: "https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html"
  - quote: "Since December 18, 2026, Microsoft Defender Experts investigated a campaign targeting Ivanti’s service principals and application integrations"
    publisher: "Microsoft Security Research"
    source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/"
  - quote: "In its December 22 update, Ivanti said all commercial ITSM customers should consider the credentials they shared with Ivanti compromised."
    publisher: "Expel, relaying Ivanti"
    source_url: "https://expel.com/blog/ivanti-itsm-incident-entra-app-access/"
verification: multi-source
sourcing_note: >
  Ivanti's own bulletin is read through Nomios UK, IT-Connect, The Hacker News, Expel and CCB. Microsoft, Nomios UK and Expel each report their own view of the credential abuse.
confidence: high
references: ["2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated", "2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "Rotate every secret you gave Ivanti's cloud ITSM, mail and collaboration integrations first and then identity ones, export Entra sign-in logs (kept 7 days on the Free tier, 30 on P1 or P2) and audit logs now, disable sign-in for any affected service principal and review credentials added to applications since 2026-12-17."
  - "If you run Ivanti ITSM on-premises, suspend the Anonymous User functionality, as Ivanti asks."
updates:
  - at: "2026-12-23T04:30:18Z"
    run_id: 2026-12-23T0355Z-intel
    type: update
    summary: >
      Microsoft published the Storm-3429 attack chain (sign-ins with valid secrets from 2026-12-18,
      credential-term mailbox searches, added application credentials, cloud keys taken), Ivanti now says
      all commercial ITSM customers should consider shared credentials compromised, and on-premises
      customers are asked to suspend Anonymous User.
    fields: [actions, body, evidence, sources, sourcing_note, summary, techniques]
migrated_from: null
---
Ivanti suspended its cloud-hosted ITSM service on 2026-12-21 "to contain a security incident" ([Ivanti Cloud status page, 2026-12-21](https://status.ivanticloud.com/incidents/7s1snlgcr914)), and IT-Connect counts 13 environments down ([IT-Connect, 2026-12-22](https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/)). Ivanti has confirmed that attackers accessed a database holding credentials that customers had shared with Ivanti ITSM ([Nomios UK, 2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/); [IT-Connect, 2026-12-22](https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/)). Ivanti's bulletin, as The Hacker News quotes it, says credentials harvested in the attack have been used in a limited number of customers' environments and that Ivanti knows of only "a handful" of customers whose data may have been affected ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)). The same article reports that Ivanti corroborated Microsoft's assessment that the attack is automated, ARTEX included, and says it has no evidence of a zero-day ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)).

Microsoft tracks the campaign as Storm-3429 and describes valid application secrets used against Microsoft Graph for reconnaissance, mailbox searches and persistence since 2026-12-18 ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)). Nomios UK's SOC saw attempts to use credentials tied to Ivanti ITSM integrations on 2026-12-20 and confirmed successful application-credential sign-ins followed by Graph requests involving directory information; it notes that a valid client secret can authenticate as the application with no interactive sign-in or MFA challenge ([Nomios UK, 2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/)).

IT-Connect relays Ivanti's timeline: first suspicious activity on 2026-12-17 in one cloud environment, suspicious sign-ins in other environments on 2026-12-20 and a full suspension on 2026-12-21. It adds that how the attackers got in is not known and that nothing links the incident to the critical ITSM flaw disclosed on 2026-12-08, whose cloud version Ivanti says had been patched since 2026-11-08 ([IT-Connect, 2026-12-22](https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/)). The credentials Ivanti tells customers to rotate span far more than Microsoft 365: its list, as The Hacker News reproduces it, spans Exchange and Graph secrets, Entra ID application secrets, directory bind accounts, ADFS and SAML keys, SSO secrets, and Jira, Azure DevOps, GitHub, SAP and Salesforce credentials, with email and collaboration first and identity and access management second ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)).

**Exposure:** organisations that used Ivanti's cloud-hosted ITSM; Ivanti says all commercial ITSM customers should consider the credentials shared with it compromised ([Expel, 2026-12-22](https://expel.com/blog/ivanti-itsm-incident-entra-app-access/)).

**Detection:** Entra ID service-principal sign-ins (`AADServicePrincipalSignInLogs`) for the applications tied to Ivanti ITSM (successes from unseen addresses, failed invalid-secret attempts, success shortly after failures, several sources on one application, against at least 30 days of history, applications holding Mail.ReadWrite, Mail.Send, User.Read.All or Directory.Read.All first), then Microsoft Graph activity logs, Exchange Online mail-item audit records matched on time, mailbox and application rather than source address (Graph access can show Microsoft infrastructure addresses there), and directory audit logs for added secrets and certificates ([Nomios UK, 2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/); [Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)). Also review Key Vault list operations and Azure Resource Manager logs for storage-key, cluster-credential and run-command requests ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)).

**Triage:** an unfamiliar sign-in location alone does not show abuse; the question is whether the sign-in is unusual for that specific application ([Nomios UK, 2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/)).

**Defender takeaway:** treat every secret held in Ivanti's cloud ITSM as compromised ([Expel, 2026-12-22](https://expel.com/blog/ivanti-itsm-incident-entra-app-access/)): rotate it, disable sign-in for affected service principals and export their logs ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)), and review activity from at least 2026-12-17, earlier where logs allow; on-premises ITSM customers suspend Anonymous User ([CCB, 2026-12-22](https://ccb.belgium.be/advisories/warning-ivanti-itsm-cloud-security-incident-compromised-integration-credentials-used)). Block inbound traffic that appears to come from ITSM, service-principal traffic above all, as Ivanti advises ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)).
## Update — 2026-12-23T04:30:18Z

Microsoft published its own account of Storm-3429. The earliest successful service-principal sign-in it saw was on 2026-12-18 at 08:13 UTC with a valid client secret, and a broader wave from 2026-12-19 22:16 UTC ran for about seven and a half hours from cloud-hosted addresses; after Graph reconnaissance the actor searched mailboxes for terms such as password, secret, VPN, SQL, connection string and API key ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)). In some tenants it added client secrets and certificates to other applications and later signed in with them (the verified secrets were set to expire in December 2028), and where the applications had Azure access it retrieved storage account keys and AKS cluster admin credentials and sent a run-command request to a virtual machine ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)). Disable sign-in for the affected service principal rather than deleting it, replace its credentials, note that app-only tokens already issued keep working for 60 to 90 minutes by default, and export logs early; the mailbox search terms are visible in the Graph activity log request URI ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)).

Expel saw follow-on Graph activity in five organisations it already had incidents for, with read-only mailbox access where it had visibility, and relays Ivanti's 2026-12-22 update that all commercial ITSM customers should consider the shared credentials compromised and that hundreds of customers report attempted exploitation ([Expel, 2026-12-22](https://expel.com/blog/ivanti-itsm-incident-entra-app-access/)). CCB adds that Ivanti asks on-premises ITSM customers to suspend Anonymous User functionality, and CCB itself advises not to treat the lack of a notification as proof of being unaffected ([CCB, 2026-12-22](https://ccb.belgium.be/advisories/warning-ivanti-itsm-cloud-security-incident-compromised-integration-credentials-used)).

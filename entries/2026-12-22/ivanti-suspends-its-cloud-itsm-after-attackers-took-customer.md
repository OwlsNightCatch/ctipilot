---
schema: 1
kind: incident
title: "Ivanti suspends its cloud ITSM after attackers took customer-supplied integration credentials and used them against Microsoft 365 tenants"
headline: "Ivanti cloud ITSM suspended: stolen integration credentials used against Microsoft 365; rotate what you gave it"
summary: >
  Ivanti suspended its cloud-hosted ITSM service on 2026-12-21 after attackers accessed a database of credentials that customers had shared with it, some of which were then used in a limited number of customers' environments. Microsoft tracks the campaign as Storm-3429 and describes application credentials used against Microsoft Graph for reconnaissance, mailbox searches and persistence, which needs no user sign-in. Customers of Ivanti's cloud ITSM should rotate the secrets they gave it, mail and identity ones first, and review service-principal activity.
discovered_at: "2026-12-22T04:29:10Z"
updated_at: null
event_date: "2026-12-21"
run_id: 2026-12-22T0355Z-intel
priority: high
immediate_action: null
tags: [supply-chain, cloud, identity, ai-abuse]
regions: [global]
sectors: [technology]
entities: ["incident:ivanti-itsm-cloud-credential-database-incident-2026-12", "actor:storm-3429", "product:ivanti-neurons-for-itsm"]
techniques: [T1199, T1078.004, T1087.004, T1114.002]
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
verification: multi-source
sourcing_note: >
  Ivanti's bulletin is read through Nomios UK, IT-Connect and The Hacker News, and Microsoft's Storm-3429 attribution through The Hacker News's quotation of it. Nomios UK's telemetry is an independent view of the credential abuse.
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
  - "Rotate every secret you gave Ivanti's cloud ITSM, starting with mail and collaboration integrations (Exchange, Graph, Teams) and then identity ones (Entra ID application secrets, LDAP and Active Directory bind accounts, SSO client secrets), and review Entra ID service-principal sign-ins and credentials added to applications since 2026-12-17."
updates: []
migrated_from: null
---
Ivanti suspended its cloud-hosted ITSM service on 2026-12-21 "to contain a security incident" ([Ivanti Cloud status page, 2026-12-21](https://status.ivanticloud.com/incidents/7s1snlgcr914)), and IT-Connect counts 13 environments down ([IT-Connect, 2026-12-22](https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/)). Ivanti has confirmed that attackers accessed a database holding credentials that customers had shared with Ivanti ITSM ([Nomios UK, 2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/); [IT-Connect, 2026-12-22](https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/)). Ivanti's bulletin, as The Hacker News quotes it, says credentials harvested in the attack have been used in a limited number of customers' environments and that Ivanti knows of only "a handful" of customers whose data may have been affected ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)). The same article reports that Ivanti corroborated Microsoft's assessment that the attack is automated, ARTEX included, and says it has no evidence of a zero-day ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)).

Microsoft, in an X post The Hacker News quotes, tracks the campaign as Storm-3429 and describes use of application credentials to reach Microsoft Graph, conduct reconnaissance, search mailboxes and establish persistent access, aimed at Ivanti's service principals and application integrations in Entra ID tenants since 2026-12-19 ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)). Nomios UK's SOC saw attempts to use credentials tied to Ivanti ITSM integrations on 2026-12-20 and confirmed successful application-credential sign-ins followed by Graph requests involving directory information; it notes that a valid client secret can authenticate as the application with no interactive sign-in or MFA challenge ([Nomios UK, 2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/)).

IT-Connect relays Ivanti's timeline: first suspicious activity on 2026-12-17 in one cloud environment, suspicious sign-ins in other environments on 2026-12-20 and a full suspension on 2026-12-21. It adds that how the attackers got in is not known and that nothing links the incident to the critical ITSM flaw disclosed on 2026-12-08, whose cloud version Ivanti says had been patched since 2026-11-08 ([IT-Connect, 2026-12-22](https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/)). The credentials Ivanti tells customers to rotate span far more than Microsoft 365: its list, as The Hacker News reproduces it, spans Exchange and Graph secrets, Entra ID application secrets, directory bind accounts, ADFS and SAML keys, SSO secrets, and Jira, Azure DevOps, GitHub, SAP and Salesforce credentials, with email and collaboration first and identity and access management second ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)).

**Exposure:** every organisation that runs Ivanti's cloud-hosted ITSM should treat the secrets it gave the service as potentially exposed ([IT-Connect, 2026-12-22](https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/)).

**Detection:** the Entra ID service-principal sign-in log table (`AADServicePrincipalSignInLogs`) for the applications tied to Ivanti ITSM integrations: successful sign-ins from previously unseen IP addresses, failed attempts with invalid client secrets, successful sign-ins shortly after failures and several source addresses against one application, compared with at least 30 days of history, with applications holding Mail.ReadWrite, Mail.Send, User.Read.All or Directory.Read.All reviewed first ([Nomios UK, 2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/)). Where Microsoft Graph activity logs exist, correlate those sign-ins with requests from the same application identity (failed requests included), then check Exchange Online audit records for mail-item access, matching on time, mailbox and application, not source address, since Graph access can show Microsoft infrastructure addresses there ([Nomios UK, 2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/)). Also unauthorised credential additions to applications, which Microsoft's steps name ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)).

**Triage:** an unfamiliar sign-in location alone does not show abuse; the question is whether the sign-in is unusual for that specific application ([Nomios UK, 2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/)).

**Defender takeaway:** treat every secret held in Ivanti's cloud ITSM as exposed: rotate in Ivanti's order and review service-principal activity back to 2026-12-17.

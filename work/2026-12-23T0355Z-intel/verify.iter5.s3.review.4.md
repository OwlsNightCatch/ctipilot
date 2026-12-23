# review entries/2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer.md against adcdeb6cef262eae102234c20298d2624c0c14fc for 2026-12-23T0355Z-intel: current state and every change whole; collapsed: sources 4/7, evidence 3/5, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Ivanti suspends its cloud ITSM after attackers took customer-supplied integration credentials and used them against Microsoft 365 tenants"
    5  headline: "Ivanti cloud ITSM suspended: stolen integration credentials used against Microsoft 365; rotate what you gave it"
    6  summary: >
    7    Ivanti suspended its cloud-hosted ITSM on 2026-12-21 after attackers accessed credentials customers had shared with it, and said on 2026-12-22 that all commercial ITSM customers should treat them as compromised. Microsoft, tracking the activity as Storm-3429, saw application secrets used against Microsoft Graph, mailbox searches and new credentials added for persistence. Rotate every secret, mail and identity ones first, and review service-principal activity.
    8  discovered_at: "2026-12-22T04:29:10Z"
    9  updated_at: "2026-12-23T04:30:18Z"
   10  event_date: "2026-12-21"
   11  run_id: 2026-12-22T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [supply-chain, cloud, identity, ai-abuse]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["incident:ivanti-itsm-cloud-credential-database-incident-2026-12", "actor:storm-3429", "product:ivanti-neurons-for-itsm"]
   18  techniques: [T1199, T1078.004, T1087.004, T1069.003, T1098.001, T1114.002, T1119, T1552.008, T1555.006, T1580]
   19  affected_products: ["Ivanti Neurons for ITSM"]
   20  cves: []
   21  sources:
        … 4 sources record(s) unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, lines 22-37
   38    - url: "https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/"
   39      publisher: "Microsoft Security Research"
   40      date: "2026-12-23"
   41      role: primary
   42    - url: "https://expel.com/blog/ivanti-itsm-incident-entra-app-access/"
   43      publisher: "Expel"
   44      date: "2026-12-22"
   45      role: corroborating
   46    - url: "https://ccb.belgium.be/advisories/warning-ivanti-itsm-cloud-security-incident-compromised-integration-credentials-used"
   47      publisher: "Centre for Cybersecurity Belgium (CCB)"
   48      date: "2026-12-22"
   49      role: corroborating
   50  closed_sources: []
   51  evidence:
        … 3 evidence record(s) unchanged since adcdeb6cef262eae102234c20298d2624c0c14fc, lines 52-60
   61    - quote: "Since December 18, 2026, Microsoft Defender Experts investigated a campaign targeting Ivanti’s service principals and application integrations"
   62      publisher: "Microsoft Security Research"
   63      source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/"
   64    - quote: "In its December 22 update, Ivanti said all commercial ITSM customers should consider the credentials they shared with Ivanti compromised."
   65      publisher: "Expel, relaying Ivanti"
   66      source_url: "https://expel.com/blog/ivanti-itsm-incident-entra-app-access/"
   67  verification: multi-source
   68  sourcing_note: >
   69    Ivanti's own bulletin is read through Nomios UK, IT-Connect, The Hacker News, Expel and CCB. Microsoft, Nomios UK and Expel each report their own view of the credential abuse.
   70  confidence: high
   71  references: ["2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated", "2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse"]
   72  deep_dive: false
   73  deep_dive_category: null
   74  org_triage: null
   75  classification:
   76    reliability: B
   77    credibility: 2
   78  watchlist_hit: false
   79  actions:
   80    - "Rotate every secret you gave Ivanti's cloud ITSM, mail and collaboration integrations first and then identity ones, export Entra sign-in logs (kept 7 days on the Free tier, 30 on P1 or P2) and audit logs now, disable sign-in for any affected service principal and review credentials added to applications since 2026-12-17."
   81    - "If you run Ivanti ITSM on-premises, suspend the Anonymous User functionality, as Ivanti asks."
   82  updates:
   83    - at: "2026-12-23T04:30:18Z"
   84      run_id: 2026-12-23T0355Z-intel
   85      type: update
   86      summary: >
   87        Microsoft published the Storm-3429 attack chain (sign-ins with valid secrets from 2026-12-18,
   88        credential-term mailbox searches, added application credentials, cloud keys taken), Ivanti now says
   89        all commercial ITSM customers should consider shared credentials compromised, and on-premises
   90        customers are asked to suspend Anonymous User.
   91      fields: [actions, body, evidence, sources, sourcing_note, summary, techniques]
   92  migrated_from: null
   93  ---
   94  Ivanti suspended its cloud-hosted ITSM service on 2026-12-21 "to contain a security incident" ([Ivanti Cloud status page, 2026-12-21](https://status.ivanticloud.com/incidents/7s1snlgcr914)), and IT-Connect counts 13 environments down ([IT-Connect, 2026-12-22](https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/)). Ivanti has confirmed that attackers accessed a database holding credentials that customers had shared with Ivanti ITSM ([Nomios UK, 2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/); [IT-Connect, 2026-12-22](https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/)). Ivanti's bulletin, as The Hacker News quotes it, says credentials harvested in the attack have been used in a limited number of customers' environments and that Ivanti knows of only "a handful" of customers whose data may have been affected ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)). The same article reports that Ivanti corroborated Microsoft's assessment that the attack is automated, ARTEX included, and says it has no evidence of a zero-day ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)).
   95  
   96  Microsoft tracks the campaign as Storm-3429 and describes valid application secrets used against Microsoft Graph for reconnaissance, mailbox searches and persistence since 2026-12-18 ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)). Nomios UK's SOC saw attempts to use credentials tied to Ivanti ITSM integrations on 2026-12-20 and confirmed successful application-credential sign-ins followed by Graph requests involving directory information; it notes that a valid client secret can authenticate as the application with no interactive sign-in or MFA challenge ([Nomios UK, 2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/)).
   97  
   98  IT-Connect relays Ivanti's timeline: first suspicious activity on 2026-12-17 in one cloud environment, suspicious sign-ins in other environments on 2026-12-20 and a full suspension on 2026-12-21. It adds that how the attackers got in is not known and that nothing links the incident to the critical ITSM flaw disclosed on 2026-12-08, whose cloud version Ivanti says had been patched since 2026-11-08 ([IT-Connect, 2026-12-22](https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/)). The credentials Ivanti tells customers to rotate span far more than Microsoft 365: its list, as The Hacker News reproduces it, spans Exchange and Graph secrets, Entra ID application secrets, directory bind accounts, ADFS and SAML keys, SSO secrets, and Jira, Azure DevOps, GitHub, SAP and Salesforce credentials, with email and collaboration first and identity and access management second ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)).
   99  
  100  **Exposure:** organisations that used Ivanti's cloud-hosted ITSM; Ivanti says all commercial ITSM customers should consider the credentials shared with it compromised ([Expel, 2026-12-22](https://expel.com/blog/ivanti-itsm-incident-entra-app-access/)).
  101  
  102  **Detection:** Entra ID service-principal sign-ins (`AADServicePrincipalSignInLogs`) for the applications tied to Ivanti ITSM (successes from unseen addresses, failed invalid-secret attempts, success shortly after failures, several sources on one application, against at least 30 days of history, applications holding Mail.ReadWrite, Mail.Send, User.Read.All or Directory.Read.All first), then Microsoft Graph activity logs, Exchange Online mail-item audit records matched on time, mailbox and application rather than source address (Graph access can show Microsoft infrastructure addresses there), and directory audit logs for added secrets and certificates ([Nomios UK, 2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/); [Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)). Also review Key Vault list operations and Azure Resource Manager logs for storage-key, cluster-credential and run-command requests ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)).
  103  
  104  **Triage:** an unfamiliar sign-in location alone does not show abuse; the question is whether the sign-in is unusual for that specific application ([Nomios UK, 2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/)).
  105  
  106  **Defender takeaway:** treat every secret held in Ivanti's cloud ITSM as compromised ([Expel, 2026-12-22](https://expel.com/blog/ivanti-itsm-incident-entra-app-access/)): rotate it, disable sign-in for affected service principals and export their logs ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)), and review activity from at least 2026-12-17, earlier where logs allow; on-premises ITSM customers suspend Anonymous User ([CCB, 2026-12-22](https://ccb.belgium.be/advisories/warning-ivanti-itsm-cloud-security-incident-compromised-integration-credentials-used)).
  107  ## Update — 2026-12-23T04:30:18Z
  108  
  109  Microsoft published its own account of Storm-3429. The earliest successful service-principal sign-in it saw was on 2026-12-18 at 08:13 UTC with a valid client secret, and a broader wave from 2026-12-19 22:16 UTC ran for about seven and a half hours from cloud-hosted addresses; after Graph reconnaissance the actor searched mailboxes for terms such as password, secret, VPN, SQL, connection string and API key ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)). In some tenants it added client secrets and certificates to other applications and later signed in with them (the verified secrets were set to expire in December 2028), and where the applications had Azure access it retrieved storage account keys and AKS cluster admin credentials and sent a run-command request to a virtual machine ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)). Disable sign-in for the affected service principal rather than deleting it, replace its credentials, note that app-only tokens already issued keep working for 60 to 90 minutes by default, and export logs early; the mailbox search terms are visible in the Graph activity log request URI ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)).
  110  
  111  Expel saw follow-on Graph activity in five organisations it already had incidents for, with read-only mailbox access where it had visibility, and relays Ivanti's 2026-12-22 update that all commercial ITSM customers should consider the shared credentials compromised and that hundreds of customers report attempted exploitation ([Expel, 2026-12-22](https://expel.com/blog/ivanti-itsm-incident-entra-app-access/)). CCB adds that Ivanti asks on-premises ITSM customers to suspend Anonymous User functionality, and CCB itself advises not to treat the lack of a notification as proof of being unaffected ([CCB, 2026-12-22](https://ccb.belgium.be/advisories/warning-ivanti-itsm-cloud-security-incident-compromised-integration-credentials-used)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain adcdeb6cef262eae102234c20298d2624c0c14fc: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
  Ivanti suspended its cloud-hosted ITSM[-service-] on 2026-12-21 after attackers accessed[-a database of-] credentials[-that-] customers had shared with it, [-some of which were then used in a limited number of customers' environments. Microsoft tracks-]{+and said on 2026-12-22 that all commercial ITSM customers should treat them as compromised. Microsoft, tracking+} the [-campaign-]{+activity+} as [-Storm-3429 and describes-]{+Storm-3429, saw+} application [-credentials-]{+secrets+} used against Microsoft [-Graph for reconnaissance,-]{+Graph,+} mailbox searches and [-persistence, which needs no user sign-in. Customers of Ivanti's cloud ITSM should rotate the secrets they gave it,-]{+new credentials added for persistence. Rotate every secret,+} mail and identity ones first, and review service-principal activity.
@@ -9 +9 @@ discovered_at: "2026-12-22T04:29:10Z"
updated_at: [-null-]{+"2026-12-23T04:30:18Z"+}
@@ -18 +18 @@ entities: ["incident:ivanti-itsm-cloud-credential-database-incident-2026-12", "a
techniques: [T1199, T1078.004, T1087.004, [-T1114.002]-]{+T1069.003, T1098.001, T1114.002, T1119, T1552.008, T1555.006, T1580]+}
@@ -37,0 +38,12 @@ sources:
  {+- url: "https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/"+}
{+    publisher: "Microsoft Security Research"+}
{+    date: "2026-12-23"+}
{+    role: primary+}
{+  - url: "https://expel.com/blog/ivanti-itsm-incident-entra-app-access/"+}
{+    publisher: "Expel"+}
{+    date: "2026-12-22"+}
{+    role: corroborating+}
{+  - url: "https://ccb.belgium.be/advisories/warning-ivanti-itsm-cloud-security-incident-compromised-integration-credentials-used"+}
{+    publisher: "Centre for Cybersecurity Belgium (CCB)"+}
{+    date: "2026-12-22"+}
{+    role: corroborating+}
@@ -48,0 +61,6 @@ evidence:
  {+- quote: "Since December 18, 2026, Microsoft Defender Experts investigated a campaign targeting Ivanti’s service principals and application integrations"+}
{+    publisher: "Microsoft Security Research"+}
{+    source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/"+}
{+  - quote: "In its December 22 update, Ivanti said all commercial ITSM customers should consider the credentials they shared with Ivanti compromised."+}
{+    publisher: "Expel, relaying Ivanti"+}
{+    source_url: "https://expel.com/blog/ivanti-itsm-incident-entra-app-access/"+}
@@ -51 +69 @@ sourcing_note: >
  Ivanti's {+own+} bulletin is read through Nomios UK, [-IT-Connect and-]{+IT-Connect,+} The Hacker News, {+Expel+} and [-Microsoft's Storm-3429 attribution through The Hacker News's quotation of it.-]{+CCB. Microsoft,+} Nomios [-UK's telemetry is an independent-]{+UK and Expel each report their own+} view of the credential abuse.
@@ -62,2 +80,12 @@ actions:
  - "Rotate every secret you gave Ivanti's cloud ITSM,[-starting with-] mail and collaboration integrations [-(Exchange, Graph, Teams)-]{+first+} and then identity [-ones (Entra ID application secrets, LDAP-]{+ones, export Entra sign-in logs (kept 7 days on the Free tier, 30 on P1 or P2)+} and [-Active Directory bind accounts, SSO client secrets),-]{+audit logs now, disable sign-in for any affected service principal+} and review[-Entra ID service-principal sign-ins and-] credentials added to applications since 2026-12-17."
  {+- "If you run Ivanti ITSM on-premises, suspend the Anonymous User functionality, as Ivanti asks."+}
updates:
  [-[]-]{+- at: "2026-12-23T04:30:18Z"+}
{+    run_id: 2026-12-23T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Microsoft published the Storm-3429 attack chain (sign-ins with valid secrets from 2026-12-18,+}
{+      credential-term mailbox searches, added application credentials, cloud keys taken), Ivanti now says+}
{+      all commercial ITSM customers should consider shared credentials compromised, and on-premises+}
{+      customers are asked to suspend Anonymous User.+}
{+    fields: [actions, body, evidence, sources, sourcing_note, summary, techniques]+}
@@ -68 +96 @@ Ivanti suspended its cloud-hosted ITSM service on 2026-12-21 "to contain a secur
[-Microsoft, in an X post The Hacker News quotes,-]{+Microsoft+} tracks the campaign as Storm-3429 and describes [-use of-]{+valid+} application [-credentials to reach-]{+secrets used against+} Microsoft [-Graph, conduct-]{+Graph for+} reconnaissance, [-search mailboxes and establish persistent access, aimed at Ivanti's service principals-]{+mailbox searches+} and [-application integrations in Entra ID tenants-]{+persistence+} since [-2026-12-19 ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)).-]{+2026-12-18 ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)).+} Nomios UK's SOC saw attempts to use credentials tied to …
@@ -72 +100 @@ IT-Connect relays Ivanti's timeline: first suspicious activity on 2026-12-17 in
**Exposure:** [-every organisation-]{+organisations+} that [-runs-]{+used+} Ivanti's cloud-hosted {+ITSM; Ivanti says all commercial+} ITSM {+customers+} should [-treat-]{+consider+} the [-secrets-]{+credentials shared with+} it [-gave the service as potentially exposed ([IT-Connect, 2026-12-22](https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/)).-]{+compromised ([Expel, 2026-12-22](https://expel.com/blog/ivanti-itsm-incident-entra-app-access/)).+}
@@ -74 +102 @@ IT-Connect relays Ivanti's timeline: first suspicious activity on 2026-12-17 in
**Detection:**[-the-] Entra ID service-principal [-sign-in log table-]{+sign-ins+} (`AADServicePrincipalSignInLogs`) for the applications tied to Ivanti ITSM [-integrations: successful sign-ins-]{+(successes+} from[-previously-] unseen[-IP-] addresses, failed [-attempts with invalid client secrets, successful sign-ins-]{+invalid-secret attempts, success+} shortly after [-failures and-]{+failures,+} several [-source addresses against-]{+sources on+} one application, [-compared with-]{+against+} at least 30 days of history,[-with-] applications holding Mail.ReadWrite, Mail.Send, User.Read.All or Directory.Read.All [-reviewed first ([Nomios UK, 2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/)). Where-]{+first), then+} Microsoft Graph activity [-logs exist, correlate those sign-ins with requests from the same application identity (failed requests included), then check-]{+logs,+} Exchange Online {+mail-item+} audit records [-for mail-item access, matching-]{+matched+} on time, mailbox and [-application, not-]{+application rather than+} source [-address, since Graph-]{+address (Graph+} access can show Microsoft infrastructure addresses [-there-]{+there), and directory audit logs for added secrets and certificates+} ([Nomios UK, [-2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/)).-]{+2026-12-21](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/); [Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)).+} Also [-unauthorised credential additions to applications, which Microsoft's steps name ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html)).-]{+review Key Vault list operations and Azure Resource Manager logs for storage-key, cluster-credential and run-command requests ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)).+}
@@ -78 +106,6 @@ IT-Connect relays Ivanti's timeline: first suspicious activity on 2026-12-17 in
… takeaway:** treat every secret held in Ivanti's cloud ITSM as [-exposed:-]{+compromised ([Expel, 2026-12-22](https://expel.com/blog/ivanti-itsm-incident-entra-app-access/)):+} rotate [-in Ivanti's order-]{+it, disable sign-in for affected service principals and export their logs ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)),+} and review {+activity from at least 2026-12-17, earlier where logs allow; on-premises ITSM customers suspend Anonymous User ([CCB, 2026-12-22](https://ccb.belgium.be/advisories/warning-ivanti-itsm-cloud-security-incident-compromised-integration-credentials-used)).+}
{+## Update — 2026-12-23T04:30:18Z+}

{+Microsoft published its own account of Storm-3429. The earliest successful+} service-principal {+sign-in it saw was on 2026-12-18 at 08:13 UTC with a valid … (159 words, whole in the current state above) … terms are visible in the Graph activity log request URI ([Microsoft, 2026-12-23](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/)).+}

{+Expel saw follow-on Graph+} activity [-back-]{+in five organisations it already had incidents for, with read-only mailbox access … (50 words, whole in the current state above) … attempted exploitation ([Expel, 2026-12-22](https://expel.com/blog/ivanti-itsm-incident-entra-app-access/)). CCB adds that Ivanti asks on-premises ITSM customers+} to [-2026-12-17.-]{+suspend Anonymous User functionality, and CCB itself advises not to treat the lack of a notification as proof of being unaffected ([CCB, 2026-12-22](https://ccb.belgium.be/advisories/warning-ivanti-itsm-cloud-security-incident-compromised-integration-credentials-used)).+}

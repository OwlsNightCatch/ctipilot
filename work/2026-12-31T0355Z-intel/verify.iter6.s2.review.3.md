# review entries/2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 3/3, evidence 3/3, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "ClickDimensions (Click) takes its Dynamics 365 add-on offline as eSentire sees customer Entra ID application secrets abused since 2026-12-18"
    5  headline: "Click (ClickDimensions): app secrets abused, connector credentials may be involved; delete and revoke both"
    6  summary: >
    7    Click (formerly ClickDimensions), a marketing add-on for Microsoft Dynamics 365, took its platform offline on 2026-12-21 to investigate unusual activity. eSentire and Huntress report its customers' Entra ID application secrets abused to get Dataverse, Azure and Graph tokens, and on 2026-12-23 the vendor said connector credentials may be involved too. Organisations using it should delete the application secret, revoke the listed connectors' credentials at each provider and review activity from 16 December.
    8  discovered_at: "2026-12-22T04:30:40Z"
    9  updated_at: "2026-12-31T04:48:33Z"
   10  event_date: "2026-12-21"
   11  run_id: 2026-12-22T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [supply-chain, cloud, identity]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["incident:clickdimensions-application-secret-abuse-2026-12", "product:microsoft-dynamics-365"]
   18  techniques: [T1078.004, T1098.001]
   19  affected_products: ["ClickDimensions", "Microsoft Dynamics 365"]
   20  cves: []
   21  sources:
        … 3 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 22-33
   34  closed_sources: []
   35  evidence:
        … 3 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 36-44
   45  verification: multi-source
   46  sourcing_note: >
   47    The vendor's status page gives its own notice; Huntress's findings are read through The Hacker News because its post was not retrievable, and eSentire reports its own customer telemetry. The vendor has given no root cause and, in eSentire's reading, has not confirmed a compromise.
   48  confidence: medium
   49  references: []
   50  deep_dive: false
   51  deep_dive_category: null
   52  org_triage: null
   53  classification:
   54    reliability: B
   55    credibility: 2
   56  watchlist_hit: false
   57  actions:
   58    - "In every Entra ID tenant that runs ClickDimensions (Click), delete the Click application registration's client secret and enter no new one in Click until the vendor confirms it is safe, revoke the credentials of every connector the vendor lists (not Oktopost or GoToWebinar) at its provider, and review since 2026-12-16 the sign-ins of the application's service principal and of any associated service account, the Entra audit logs for new application registrations, consents, and secrets, certificates, owners or permissions added to any application registration, the Dynamics CRM audit logs for its service user and credentials, and connector activity, extending to Microsoft 365 audit logs where the registration or a service account held more than the Dynamics 365 System Administrator role; where Click connects to Dynamics CRM On-Premises, change the service-account password it uses."
   59  updates:
   60  … 2026-12-24T04:46:04Z update: ClickDimensions said on 2026-12-23 that connector credentials may also be involved and asked customers to replace or revoke them, delete the existing Entra ID client secret (its earlier post still says to enter no new one into Click) and review activity from 18 December.
   68    - at: "2026-12-31T04:48:33Z"
   69      run_id: 2026-12-31T0355Z-intel
   70      type: update
   71      summary: >
   72        In a post of 30 December, ClickDimensions asks customers to review activity from 16 December,
   73        starting with the Dynamics CRM audit logs for unusual activity by its service user or application
   74        credentials.
   75      fields: [actions, body, summary]
   76  migrated_from: null
   77  ---
   78  Click, formerly ClickDimensions, is a marketing-automation platform that integrates with Microsoft Dynamics 365 ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html); [eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)). It took its platform offline on 2026-12-21 while its teams "investigate and assess unusual activity" and advised customers to delete their client secrets ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)). Online customers are told to remove the client secret of the Click application registration in Microsoft Entra ID and not to create or enter a replacement until the vendor confirms it is safe, and on-premises customers to change the service-account password ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)). eSentire reports that the vendor has not stated a root cause or confirmed a compromise ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).
   79  
   80  Huntress, as The Hacker News relays it, detected unauthorized abuse of ClickDimensions customer application secrets across 18 Microsoft 365 or Google Workspace tenants it monitors, with the secret used to obtain tokens for Dataverse, Azure Resource Manager and Microsoft Graph ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html)). In one tenant the actor also took over the application owner's identity and added six new secrets across three applications ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html)). eSentire has seen valid ClickDimensions application secrets used since 2026-12-18 in several customer environments, and says that in the vendor's setup the application holds the System Administrator role in Dynamics 365, so anyone with a valid copy of the secret could sign in as that application with extensive access to Dynamics 365 data ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)). eSentire adds that the actor obtained tokens for Microsoft cloud services and, in some environments, downloaded files from Dynamics 365 ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)). How the secrets were obtained has not been made public ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).
   81  
   82  **Exposure:** an Entra ID tenant that connected Dynamics 365 to ClickDimensions through an application registration whose client secret was entered into the service, and, per the vendor's 23 December post, an organisation that gave the product connector credentials ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)); no source names a Swiss or public-sector victim.
   83  
   84  **Detection:** the application's activity is recorded in the Entra ID service-principal sign-in logs, which are separate from user sign-in logs ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)); review them from 2026-12-16 for sign-ins from the networks and client identifiers the vendor's status page lists, and any other you do not recognise ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)), and review whether the application owner's account, whose access, MFA included, eSentire advises reviewing, was used to add secrets to other applications ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).
   85  
   86  **Defender takeaway:** delete the Click client secret now and keep it deleted until the vendor says otherwise ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)), revoke the credentials of the connectors the vendor lists in its 23 December post (Oktopost and GoToWebinar excepted) at each provider ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)), then check for secrets added to other applications, because in the tenant where the owner's account was taken over, deleting the original secret alone does not remove the actor's access ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).
   87  
   88  ## Update — 2026-12-24T04:46:04Z   … unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, 178 words, lines 88-91
   92  ## Update — 2026-12-31T04:48:33Z
   93  
   94  In a post of 30 December, ClickDimensions asks customers to review activity from 16 December, starting with the Dynamics CRM audit logs for unusual activity by its service user or application credentials. Where the app registration or a service account held more than the Dynamics 365 System Administrator role its setup asks for, it asks them to extend the review to Entra and Microsoft 365 audit logs and consider reducing that access ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… listed connectors' credentials at each provider and review activity from [-2026-12-18.-]{+16 December.+}
@@ -9 +9 @@ discovered_at: "2026-12-22T04:30:40Z"
updated_at: [-"2026-12-24T04:46:04Z"-]{+"2026-12-31T04:48:33Z"+}
@@ -58 +58 @@ actions:
… lists (not Oktopost or GoToWebinar) at its provider, and review {+since 2026-12-16 the sign-ins of+} the application's [-service-principal sign-ins, secrets-]{+service principal and of any associated service account, the Entra audit logs for new application registrations, consents, and secrets, certificates, owners or permissions+} added to [-other applications-]{+any application registration, the Dynamics CRM audit logs for its service user and credentials,+} and connector [-activity since 2026-12-18;-]{+activity, extending to Microsoft 365 audit logs where the registration or a service account held more than the Dynamics 365 System Administrator role;+} where Click connects to Dynamics CRM On-Premises, change the service-account …
@@ -67,0 +68,8 @@ updates:
  {+- at: "2026-12-31T04:48:33Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      In a post of 30 December, ClickDimensions asks customers to review activity from 16 December,+}
{+      starting with the Dynamics CRM audit logs for unusual activity by its service user or application+}
{+      credentials.+}
{+    fields: [actions, body, summary]+}
@@ -76 +84 @@ Huntress, as The Hacker News relays it, detected unauthorized abuse of ClickDime
… ID service-principal sign-in logs, which are separate from user sign-in [-logs;-]{+logs ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments));+} review them from [-2026-12-18-]{+2026-12-16+} for [-unrecognised sign-ins,-]{+sign-ins from the networks and client identifiers the vendor's status page lists, and any other you do not recognise ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)),+} and review whether the application owner's account, whose access, MFA …
@@ -82,0 +91,4 @@ On 2026-12-23 ClickDimensions said the credentials involved may extend beyond th

{+## Update — 2026-12-31T04:48:33Z+}

{+In a post of 30 December, ClickDimensions asks customers to review activity … (76 words, whole in the current state above) … 365 audit logs and consider reducing that access ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)).+}

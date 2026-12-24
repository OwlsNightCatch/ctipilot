# review entries/2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline.md against 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87 for 2026-12-24T0355Z-intel: current state and every change whole; collapsed: sources 3/3, evidence 2/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "ClickDimensions (Click) takes its Dynamics 365 add-on offline as eSentire sees customer Entra ID application secrets abused since 2026-12-18"
    5  headline: "Click (ClickDimensions): app secrets abused, connector credentials may be involved; delete and revoke both"
    6  summary: >
    7    Click (formerly ClickDimensions), a marketing add-on for Microsoft Dynamics 365, took its platform offline on 2026-12-21 to investigate unusual activity. eSentire and Huntress report its customers' Entra ID application secrets abused to get Dataverse, Azure and Graph tokens, and on 2026-12-23 the vendor said connector credentials may be involved too. Organisations using it should delete the application secret, revoke the listed connectors' credentials at each provider and review activity from 2026-12-18.
    8  discovered_at: "2026-12-22T04:30:40Z"
    9  updated_at: "2026-12-24T04:46:04Z"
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
        … 3 sources record(s) unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, lines 22-33
   34  closed_sources: []
   35  evidence:
   36    - quote: "we have identified that the credentials involved may extend beyond your Dynamics connection to include credentials for connectors you have set up in ClickDimensions."
   37      publisher: "ClickDimensions status page"
   38      source_url: "https://status.clickdimensions.com/"
        … 2 evidence record(s) unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, lines 39-44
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
   58    - "In every Entra ID tenant that runs ClickDimensions (Click), delete the Click application registration's client secret and enter no new one in Click until the vendor confirms it is safe, revoke the credentials of every connector the vendor lists (not Oktopost or GoToWebinar) at its provider, and review the application's service-principal sign-ins, secrets added to other applications and connector activity since 2026-12-18; where Click connects to Dynamics CRM On-Premises, change the service-account password it uses."
   59  updates:
   60    - at: "2026-12-24T04:46:04Z"
   61      run_id: 2026-12-24T0355Z-intel
   62      type: update
   63      summary: >
   64        ClickDimensions said on 2026-12-23 that connector credentials may also be involved and asked
   65        customers to replace or revoke them, delete the existing Entra ID client secret (its earlier post
   66        still says to enter no new one into Click) and review activity from 18 December.
   67      fields: [actions, body, evidence, headline, summary]
   68  migrated_from: null
   69  ---
   70  Click, formerly ClickDimensions, is a marketing-automation platform that integrates with Microsoft Dynamics 365 ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html); [eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)). It took its platform offline on 2026-12-21 while its teams "investigate and assess unusual activity" and advised customers to delete their client secrets ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/)). Online customers are told to remove the client secret of the Click application registration in Microsoft Entra ID and not to create or enter a replacement until the vendor confirms it is safe, and on-premises customers to change the service-account password ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/)). eSentire reports that the vendor has not stated a root cause or confirmed a compromise ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).
   71  
   72  Huntress, as The Hacker News relays it, detected unauthorized abuse of ClickDimensions customer application secrets across 18 Microsoft 365 or Google Workspace tenants it monitors, with the secret used to obtain tokens for Dataverse, Azure Resource Manager and Microsoft Graph ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html)). In one tenant the actor also took over the application owner's identity and added six new secrets across three applications ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html)). eSentire has seen valid ClickDimensions application secrets used since 2026-12-18 in several customer environments, and says that in the vendor's setup the application holds the System Administrator role in Dynamics 365, so anyone with a valid copy of the secret could sign in as that application with extensive access to Dynamics 365 data ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)). eSentire adds that the actor obtained tokens for Microsoft cloud services and, in some environments, downloaded files from Dynamics 365 ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)). How the secrets were obtained has not been made public ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).
   73  
   74  **Exposure:** an Entra ID tenant that connected Dynamics 365 to ClickDimensions through an application registration whose client secret was entered into the service, and, per the vendor's 23 December post, an organisation that gave the product connector credentials ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/)); no source names a Swiss or public-sector victim.
   75  
   76  **Detection:** the application's activity is recorded in the Entra ID service-principal sign-in logs, which are separate from user sign-in logs; review them from 2026-12-18 for unrecognised sign-ins, and review whether the application owner's account, whose access, MFA included, eSentire advises reviewing, was used to add secrets to other applications ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).
   77  
   78  **Defender takeaway:** delete the Click client secret now and keep it deleted until the vendor says otherwise ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/)), revoke the credentials of the connectors the vendor lists in its 23 December post (Oktopost and GoToWebinar excepted) at each provider ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/)), then check for secrets added to other applications, because in the tenant where the owner's account was taken over, deleting the original secret alone does not remove the actor's access ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).
   79  
   80  ## Update — 2026-12-24T04:46:04Z
   81  
   82  On 2026-12-23 ClickDimensions said the credentials involved may extend beyond the Dynamics connection to credentials for connectors set up in the product, and asked customers to replace or revoke them in each provider's own settings (Oktopost and GoToWebinar need no action for now). It asks administrators to review activity from 18 December for every application registration, account and connector credential used with it, including audit logs for secrets or certificates added to any application registration, new registrations, new owners and unrecognised permissions or consents, sign-ins of any Teams Webinar connector registration and each connector provider's audit log, and is removing the Click service user's CRM permissions ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/)). The same post asks Online customers to rotate the Entra ID client secret, deleting the existing one, while the earlier post below it still says not to enter a replacement into Click until the vendor confirms it is safe. It adds that not finding its listed indicators does not confirm an environment was not accessed, and that activity logs are kept only for a limited period, so they should be exported now ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "ClickDimensions (Click) takes its Dynamics 365 add-on offline as eSentir
headline: "Click [-(ClickDimensions) offline: customer Entra ID-]{+(ClickDimensions):+} app secrets [-abused;-]{+abused, connector credentials may be involved;+} delete [-the Click client secret"-]{+and revoke both"+}
@@ -7 +7 @@ summary: >
… for Microsoft Dynamics 365, took its platform offline on 2026-12-21[-and told online customers-] to [-remove the Click application's client secret in Entra ID.-]{+investigate unusual activity.+} eSentire[-reports abuse of customer application secrets since 2026-12-18-] and Huntress [-reports it too, used-]{+report its customers' Entra ID application secrets abused+} to get[-tokens for-] Dataverse, Azure[-Resource Manager-] and [-Microsoft Graph, while-]{+Graph tokens, and on 2026-12-23+} the vendor [-has stated no root cause. Any organisation running Dynamics 365 with the add-on-]{+said connector credentials may be involved too. Organisations using it+} should [-treat that secret as burned-]{+delete the application secret, revoke the listed connectors' credentials at each provider+} and review [-the application's activity.-]{+activity from 2026-12-18.+}
@@ -9 +9 @@ discovered_at: "2026-12-22T04:30:40Z"
updated_at: [-null-]{+"2026-12-24T04:46:04Z"+}
@@ -35,0 +36,3 @@ evidence:
  {+- quote: "we have identified that the credentials involved may extend beyond your Dynamics connection to include credentials for connectors you have set up in ClickDimensions."+}
{+    publisher: "ClickDimensions status page"+}
{+    source_url: "https://status.clickdimensions.com/"+}
@@ -55,2 +58,10 @@ actions:
  - "In every Entra ID tenant that runs ClickDimensions (Click), [-remove-]{+delete+} the Click application registration's client [-secret,-]{+secret and+} enter no [-replacement-]{+new one in Click+} until the vendor confirms it is safe, {+revoke the credentials of every connector the vendor lists (not Oktopost or GoToWebinar) at its provider,+} and review the application's service-principal [-sign-ins and any-]{+sign-ins,+} secrets added to other applications {+and connector activity+} since [-2026-12-18."-]{+2026-12-18; where Click connects to Dynamics CRM On-Premises, change the service-account password it uses."+}
updates:
  [-[]-]{+- at: "2026-12-24T04:46:04Z"+}
{+    run_id: 2026-12-24T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      ClickDimensions said on 2026-12-23 that connector credentials may also be involved and asked+}
{+      customers to replace or revoke them, delete the existing Entra ID client secret (its earlier post+}
{+      still says to enter no new one into Click) and review activity from 18 December.+}
{+    fields: [actions, body, evidence, headline, summary]+}
@@ -63 +74 @@ Huntress, as The Hacker News relays it, detected unauthorized abuse of ClickDime
… an application registration whose client secret was entered into the [-service;-]{+service, and, per the vendor's 23 December post, an organisation that gave the product connector credentials ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/));+} no source names a Swiss or public-sector victim.
@@ -67 +78,5 @@ Huntress, as The Hacker News relays it, detected unauthorized abuse of ClickDime
… secret now and keep it deleted until the vendor says [-otherwise,-]{+otherwise ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/)), revoke the credentials of the connectors the vendor lists in its 23 December post (Oktopost and GoToWebinar excepted) at each provider ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/)),+} then check for secrets added to other applications, because in …

{+## Update — 2026-12-24T04:46:04Z+}

{+On 2026-12-23 ClickDimensions said the credentials involved may extend beyond the Dynamics … (186 words, whole in the current state above) … limited period, so they should be exported now ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/)).+}

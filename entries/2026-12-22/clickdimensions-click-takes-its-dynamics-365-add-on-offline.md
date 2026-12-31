---
schema: 1
kind: incident
title: "ClickDimensions (Click) takes its Dynamics 365 add-on offline as eSentire sees customer Entra ID application secrets abused since 2026-12-18"
headline: "Click (ClickDimensions): app secrets abused, connector credentials may be involved; delete and revoke both"
summary: >
  Click (formerly ClickDimensions), a marketing add-on for Microsoft Dynamics 365, took its platform offline on 2026-12-21 to investigate unusual activity. eSentire and Huntress report its customers' Entra ID application secrets abused to get Dataverse, Azure and Graph tokens, and on 2026-12-23 the vendor said connector credentials may be involved too. Organisations using it should delete the application secret, revoke the listed connectors' credentials at each provider and review activity from 16 December.
discovered_at: "2026-12-22T04:30:40Z"
updated_at: "2026-12-31T04:48:33Z"
event_date: "2026-12-21"
run_id: 2026-12-22T0355Z-intel
priority: notable
immediate_action: null
tags: [supply-chain, cloud, identity]
regions: [global]
sectors: [technology]
entities: ["incident:clickdimensions-application-secret-abuse-2026-12", "product:microsoft-dynamics-365"]
techniques: [T1078.004, T1098.001]
affected_products: ["ClickDimensions", "Microsoft Dynamics 365"]
cves: []
sources:
  - url: "https://status.clickdimensions.com/incidents/ssjkfrq1f1h4"
    publisher: "ClickDimensions status page"
    date: "2026-12-21"
    role: primary
  - url: "https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments"
    publisher: "eSentire"
    date: "2026-12-21"
    role: corroborating
  - url: "https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html"
    publisher: "The Hacker News"
    date: "2026-12-22"
    role: corroborating
closed_sources: []
evidence:
  - quote: "we have identified that the credentials involved may extend beyond your Dynamics connection to include credentials for connectors you have set up in ClickDimensions."
    publisher: "ClickDimensions status page"
    source_url: "https://status.clickdimensions.com/incidents/ssjkfrq1f1h4"
  - quote: "We advise deleting your client secrets until further notice."
    publisher: "ClickDimensions status page"
    source_url: "https://status.clickdimensions.com/incidents/ssjkfrq1f1h4"
  - quote: "The managed security provider said it detected this unauthorized abuse across 18 Microsoft 365 or Google Workspace tenants monitored by it."
    publisher: "The Hacker News, relaying Huntress"
    source_url: "https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html"
verification: multi-source
sourcing_note: >
  The vendor's status page gives its own notice; Huntress's findings are read through The Hacker News because its post was not retrievable, and eSentire reports its own customer telemetry. The vendor has given no root cause and, in eSentire's reading, has not confirmed a compromise.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "In every Entra ID tenant that runs ClickDimensions (Click), delete the Click application registration's client secret and enter no new one in Click until the vendor confirms it is safe, revoke the credentials of every connector the vendor lists (not Oktopost or GoToWebinar) at its provider, and review since 2026-12-16 the sign-ins of the application's service principal and of any associated service account, the Entra audit logs for new application registrations, consents, and secrets, certificates, owners or permissions added to any application registration, the Dynamics CRM audit logs for its service user and credentials, and connector activity, extending to Microsoft 365 audit logs where the registration or a service account held more than the Dynamics 365 System Administrator role; where Click connects to Dynamics CRM On-Premises, change the service-account password it uses."
updates:
  - at: "2026-12-24T04:46:04Z"
    run_id: 2026-12-24T0355Z-intel
    type: update
    summary: >
      ClickDimensions said on 2026-12-23 that connector credentials may also be involved and asked
      customers to replace or revoke them, delete the existing Entra ID client secret (its earlier post
      still says to enter no new one into Click) and review activity from 18 December.
    fields: [actions, body, evidence, headline, sources, summary]
  - at: "2026-12-31T04:48:33Z"
    run_id: 2026-12-31T0355Z-intel
    type: update
    summary: >
      In a post of 30 December, ClickDimensions asks customers to review activity from 16 December,
      starting with the Dynamics CRM audit logs for unusual activity by its service user or application
      credentials.
    fields: [actions, body, summary]
migrated_from: null
---
Click, formerly ClickDimensions, is a marketing-automation platform that integrates with Microsoft Dynamics 365 ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html); [eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)). It took its platform offline on 2026-12-21 while its teams "investigate and assess unusual activity" and advised customers to delete their client secrets ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)). Online customers are told to remove the client secret of the Click application registration in Microsoft Entra ID and not to create or enter a replacement until the vendor confirms it is safe, and on-premises customers to change the service-account password ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)). eSentire reports that the vendor has not stated a root cause or confirmed a compromise ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).

Huntress, as The Hacker News relays it, detected unauthorized abuse of ClickDimensions customer application secrets across 18 Microsoft 365 or Google Workspace tenants it monitors, with the secret used to obtain tokens for Dataverse, Azure Resource Manager and Microsoft Graph ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html)). In one tenant the actor also took over the application owner's identity and added six new secrets across three applications ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html)). eSentire has seen valid ClickDimensions application secrets used since 2026-12-18 in several customer environments, and says that in the vendor's setup the application holds the System Administrator role in Dynamics 365, so anyone with a valid copy of the secret could sign in as that application with extensive access to Dynamics 365 data ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)). eSentire adds that the actor obtained tokens for Microsoft cloud services and, in some environments, downloaded files from Dynamics 365 ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)). How the secrets were obtained has not been made public ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).

**Exposure:** an Entra ID tenant that connected Dynamics 365 to ClickDimensions through an application registration whose client secret was entered into the service, and, per the vendor's 23 December post, an organisation that gave the product connector credentials ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)); no source names a Swiss or public-sector victim.

**Detection:** the application's activity is recorded in the Entra ID service-principal sign-in logs, which are separate from user sign-in logs ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)); review them from 2026-12-16 for sign-ins from the networks and client identifiers the vendor's status page lists, and any other you do not recognise ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)), and review whether the application owner's account, whose access, MFA included, eSentire advises reviewing, was used to add secrets to other applications ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).

**Defender takeaway:** delete the Click client secret now and keep it deleted until the vendor says otherwise ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)), revoke the credentials of the connectors the vendor lists in its 23 December post (Oktopost and GoToWebinar excepted) at each provider ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)), then check for secrets added to other applications, because in the tenant where the owner's account was taken over, deleting the original secret alone does not remove the actor's access ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).

## Update — 2026-12-24T04:46:04Z

On 2026-12-23 ClickDimensions said the credentials involved may extend beyond the Dynamics connection to credentials for connectors set up in the product, and asked customers to replace or revoke them in each provider's own settings (Oktopost and GoToWebinar need no action for now). It asks administrators to review activity from 18 December for every application registration, account and connector credential used with it, including audit logs for secrets or certificates added to any application registration, new registrations, new owners and unrecognised permissions or consents, sign-ins of any Teams Webinar connector registration and each connector provider's audit log, and is removing the Click service user's CRM permissions ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)). The same post asks Online customers to rotate the Entra ID client secret, deleting the existing one, while the earlier post below it still says not to enter a replacement into Click until the vendor confirms it is safe. It adds that not finding its listed indicators does not confirm an environment was not accessed, and that activity logs are kept only for a limited period, so they should be exported now ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)).

## Update — 2026-12-31T04:48:33Z

In a post of 30 December, ClickDimensions asks customers to review activity from 16 December, starting with the Dynamics CRM audit logs for unusual activity by its service user or application credentials. Where the app registration or a service account held more than the Dynamics 365 System Administrator role its setup asks for, it asks them to extend the review to Entra and Microsoft 365 audit logs and consider reducing that access ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/incidents/ssjkfrq1f1h4)).

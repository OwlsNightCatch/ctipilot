---
schema: 1
kind: incident
title: "ClickDimensions (Click) takes its Dynamics 365 add-on offline as eSentire sees customer Entra ID application secrets abused since 2026-12-18"
headline: "Click (ClickDimensions) offline: customer Entra ID app secrets abused; delete the Click client secret"
summary: >
  Click (formerly ClickDimensions), a marketing add-on for Microsoft Dynamics 365, took its platform offline on 2026-12-21 and told online customers to remove the Click application's client secret in Entra ID. eSentire reports abuse of customer application secrets since 2026-12-18 and Huntress reports it too, used to get tokens for Dataverse, Azure Resource Manager and Microsoft Graph, while the vendor has stated no root cause. Any organisation running Dynamics 365 with the add-on should treat that secret as burned and review the application's activity.
discovered_at: "2026-12-22T04:30:40Z"
updated_at: null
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
  - url: "https://status.clickdimensions.com/"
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
  - quote: "We advise deleting your client secrets until further notice."
    publisher: "ClickDimensions status page"
    source_url: "https://status.clickdimensions.com/"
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
  - "In every Entra ID tenant that runs ClickDimensions (Click), remove the Click application registration's client secret, enter no replacement until the vendor confirms it is safe, and review the application's service-principal sign-ins and any secrets added to other applications since 2026-12-18."
updates: []
migrated_from: null
---
Click, formerly ClickDimensions, is a marketing-automation platform that integrates with Microsoft Dynamics 365 ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html); [eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)). It took its platform offline on 2026-12-21 while its teams "investigate and assess unusual activity" and advised customers to delete their client secrets ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/)). Online customers are told to remove the client secret of the Click application registration in Microsoft Entra ID and not to create or enter a replacement until the vendor confirms it is safe, and on-premises customers to change the service-account password ([ClickDimensions status page, 2026-12-21](https://status.clickdimensions.com/)). eSentire reports that the vendor has not stated a root cause or confirmed a compromise ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).

Huntress, as The Hacker News relays it, detected unauthorized abuse of ClickDimensions customer application secrets across 18 Microsoft 365 or Google Workspace tenants it monitors, with the secret used to obtain tokens for Dataverse, Azure Resource Manager and Microsoft Graph ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html)). In one tenant the actor also took over the application owner's identity and added six new secrets across three applications ([The Hacker News, 2026-12-22](https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html)). eSentire has seen valid ClickDimensions application secrets used since 2026-12-18 in several customer environments, and says that in the vendor's setup the application holds the System Administrator role in Dynamics 365, so anyone with a valid copy of the secret could sign in as that application with extensive access to Dynamics 365 data ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)). eSentire adds that the actor obtained tokens for Microsoft cloud services and, in some environments, downloaded files from Dynamics 365 ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)). How the secrets were obtained has not been made public ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).

**Exposure:** an Entra ID tenant that connected Dynamics 365 to ClickDimensions through an application registration whose client secret was entered into the service; no source names a Swiss or public-sector victim.

**Detection:** the application's activity is recorded in the Entra ID service-principal sign-in logs, which are separate from user sign-in logs; review them from 2026-12-18 for unrecognised sign-ins, and review whether the application owner's account, whose access, MFA included, eSentire advises reviewing, was used to add secrets to other applications ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).

**Defender takeaway:** delete the Click client secret now and keep it deleted until the vendor says otherwise, then check for secrets added to other applications, because in the tenant where the owner's account was taken over, deleting the original secret alone does not remove the actor's access ([eSentire, 2026-12-21](https://www.esentire.com/security-advisories/clickdimensions-application-secrets-abused-to-access-microsoft-cloud-environments)).

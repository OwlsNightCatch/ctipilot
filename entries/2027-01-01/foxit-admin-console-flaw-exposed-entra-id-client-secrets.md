---
schema: 1
kind: incident
title: "Foxit Admin Console flaw exposed some Entra ID client secrets, and unauthorised application sign-ins were seen"
headline: "Foxit customers: delete every Foxit app's client secrets in Entra ID, Foxit's hotfix revokes none"
summary: >
  Attackers exploited a flaw in Foxit Admin Console to access some customers' Entra ID client secrets, and unauthorised
  Entra ID application sign-ins were seen. Delete every Foxit app client secret, because Foxit's hotfix revokes none.
discovered_at: "2027-01-01T04:32:00Z"
updated_at: null
event_date: "2026-12-29"
run_id: 2027-01-01T0355Z-intel
priority: high
immediate_action: null
tags: [data-breach, identity, cloud, supply-chain]
regions: [global]
sectors: [technology]
entities: ["incident:foxit-entra-app-secret-abuse-2026-12", "product:foxit-admin-console"]
techniques: [T1190, T1552, T1078.004, T1199]
affected_products: ["Foxit Admin Console"]
cves: []
sources:
  - url: "https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems"
    publisher: "Foxit"
    date: "2026-12-31"
    role: primary
  - url: "https://status.foxit.com/history/inci_EjaXR3OZucx42A"
    publisher: "Foxit status page"
    date: "2026-12-31"
    role: corroborating
  - url: "https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments"
    publisher: "eSentire TRU"
    date: "2026-12-31"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The investigation determined that attackers exploited a cross-tenant authorization vulnerability to access certain customer integration settings and credentials."
    publisher: "Foxit"
    source_url: "https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems"
  - quote: "The Foxit Admin Console hotfix does not revoke existing credentials."
    publisher: "Foxit"
    source_url: "https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems"
  - quote: "In every case where the secret was still valid, Microsoft Entra ID issued a token for Microsoft Graph"
    publisher: "eSentire TRU"
    source_url: "https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments"
verification: multi-source
sourcing_note: null
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 1
surface_hit: false
actions:
  - "In Entra ID, delete every client secret of any Foxit application registration, older and replacement ones included, and create no new one until Foxit confirms it is safe; this can stop Foxit user, licence and directory synchronisation."
  - "Review user and service principal sign-ins, Entra audit, Graph and Azure activity logs of the Foxit applications, first those with an Azure role, mail or write permission, revoke sessions of users who signed in through them from infrastructure unfamiliar for that user, and export the logs before retention expires."
  - "Where a Foxit application reached Azure Key Vault or Storage, rotate the secrets and keys it could read and review their later use."
updates: []
migrated_from: null
---

Foxit says attackers exploited a cross-tenant authorisation vulnerability in Foxit Admin Console to access certain customer integration settings and credentials, among them SAML single sign-on credentials and some Microsoft Entra ID client secrets used for directory synchronisation. It also saw unauthorised sign-ins to Entra ID applications. It detected the activity on 29 December, linked it to a reconnaissance incident of 24 November and released an emergency hotfix on 30 December that does not revoke existing credentials ([Foxit, 2026-12-31](https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems)).

On 31 December, eSentire saw an unknown party use valid client secrets to obtain Microsoft Graph tokens, then, about eight minutes later, tokens for Azure Resource Manager, Key Vault, Storage, Exchange Online and other services. Where Graph logs existed it saw no Graph requests by the applications after those sign-ins, and a token alone does not prove data access ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).

**Exposure:** Foxit Admin Console customers that connected Entra ID or another integration; Foxit asks them to revoke the directory synchronisation secrets even without suspicious activity ([Foxit status page, 2026-12-31](https://status.foxit.com/history/inci_EjaXR3OZucx42A)). eSentire says application names usually contain "Foxit", for example "Foxit SSO" ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)). It asks to delete the client secret of any Foxit application registration, which can also stop Foxit user and licence synchronisation ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).

**Detection:**

- Entra ID user and service principal sign-ins of the Foxit applications from 24 November, the date Foxit gives for the reconnaissance.
- Entra audit log: new secrets, certificates, owners or roles on those applications ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).
- Microsoft Graph activity logs, and the Azure Activity Log if the application holds an Azure role, for data access or permission changes ([Foxit, 2026-12-31](https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems)).

**Triage:** token requests by a Foxit application for Key Vault, Storage or Exchange Online, or sign-ins from a commercial VPN exit (seen on 31 December, 07:18 to 07:35 UTC), are the signal ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).

**Defender takeaway:** review SAML credentials with your identity provider administrator, as deleting the sync secret leaves SAML sign-in on. Revoke other suspected credentials at the connected service, pause that integration, contact Foxit Support and check every managed customer ([Foxit, 2026-12-31](https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems)). Tokens issued before deletion keep working about an hour ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).

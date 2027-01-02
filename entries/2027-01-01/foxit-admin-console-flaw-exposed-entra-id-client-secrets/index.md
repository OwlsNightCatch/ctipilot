---
schema: 1
kind: incident
title: "Foxit Admin Console flaw exposed identity-provider credentials; eSign accounts, API keys and sign-in tokens also hit"
headline: "Foxit: delete its Entra ID sync secrets and replace eSign API keys, incident not yet fully contained"
summary: >
  Foxit says identity-provider credentials of an estimated 4,500 to 5,000 organisations may be exposed, and it confirms
  unauthorised eSign account access and API credential use. The incident is not yet fully contained: delete every
  Foxit directory-sync client secret and replace eSign API keys.
discovered_at: "2027-01-01T04:32:00Z"
updated_at: "2027-01-02T04:29:43Z"
event_date: "2026-12-29"
run_id: 2027-01-01T0355Z-intel
priority: high
immediate_action: null
tags: [data-breach, identity, cloud, supply-chain]
regions: [global]
sectors: [technology]
entities: ["incident:foxit-entra-app-secret-abuse-2026-12", "product:foxit-admin-console", "product:foxit-esign"]
techniques: [T1190, T1552, T1528, T1078.004, T1199]
affected_products: ["Foxit Admin Console", "Foxit eSign"]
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
  - url: "https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html"
    publisher: "Foxit"
    date: "2027-01-02"
    role: primary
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
  - quote: "The investigation remains active, and the incident has not yet been fully contained."
    publisher: "Foxit"
    source_url: "https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html"
  - quote: "At least 114 organizations have reported actual or attempted unauthorized use of credentials."
    publisher: "Foxit"
    source_url: "https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html"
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
  - "In Entra ID, delete every client secret of any Foxit application registration, older and replacement ones included, and create no new one until Foxit confirms it is safe; this can stop Foxit user, licence and directory synchronisation. Providers managing several customers review every customer's integrations, alerted or not."
  - "Revoke any Google, Okta or other identity-provider credential that may have been exposed, pause that integration and contact Foxit before reconnecting; revoke and replace every Foxit eSign API key and access token, contact Foxit before reconnecting the affected integration, confirm old ones no longer work and check eSign accounts for unexpected access or downloads."
  - "Review sign-in, Entra audit, Graph and Azure activity logs of Foxit applications, first those with an Azure role, mail or write permission, and revoke sessions of users signed in through them from unfamiliar infrastructure. If an application reached Key Vault or Storage, rotate the secrets and keys it could read and review their later use. Export logs before retention expires."
updates:
  - at: "2027-01-02T04:29:43Z"
    run_id: 2027-01-02T0355Z-intel
    type: update
    change:
      kind: action
      line: "Also revoke possibly exposed Google, Okta and other identity-provider credentials and replace Foxit eSign API keys; Foxit says the incident is not yet fully contained."
    summary: >
      The breach also covers Foxit eSign, Foxit Account and certain internal systems, and Foxit says it is
      not yet fully contained. Identity-provider credentials of an estimated 4,500 to 5,000 organisations may be exposed,
      and eSign API users should revoke and replace keys and access tokens.
    fields: [actions, affected_products, body, entities, evidence, headline, sources, summary, techniques, title]
migrated_from: null
---

Foxit says attackers exploited a cross-tenant authorisation vulnerability in Foxit Admin Console, and that identity-provider credentials (Microsoft, Google, Okta and others) of an estimated 4,500 to 5,000 organisations may be exposed, with at least 114 reporting actual or attempted use. It confirms unauthorised access to 920 eSign accounts (about 889 trial accounts) and use of some API credentials. Foxit Account sign-in tokens may survive a password change, and internal systems were accessed. Documents in certain eSign accounts are listed as involved, though the 52 downloads confirmed so far came from Foxit's own test accounts ([Foxit, 2027-01-02](https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html)). Foxit detected the activity on 29 December, linked it to a reconnaissance incident of 24 November and released a hotfix on 30 December that revokes no credentials ([Foxit, 2026-12-31](https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems)). Foxit also observed unauthorised sign-ins to Microsoft Entra ID applications ([Foxit, 2026-12-31](https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems)).

On 31 December, eSentire saw an unknown party use valid client secrets to obtain Microsoft Graph tokens, then, about eight minutes later, tokens for Azure Resource Manager, Key Vault, Storage, Exchange Online and other services. Where Graph logs existed it saw no Graph requests by the applications after those sign-ins, and a token alone does not prove data access ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).

**Exposure:** Foxit Admin Console customers that connected Entra ID or another identity provider, and users of Foxit Account, Foxit eSign or legacy eSign Genie accounts ([Foxit, 2027-01-02](https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html)). Entra ID application names usually contain "Foxit", for example "Foxit SSO" ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).

**Detection:**

- Entra ID user and service principal sign-ins of the Foxit applications from 24 November, the date Foxit gives for the reconnaissance.
- Entra audit log: new secrets, certificates, owners or roles on those applications ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).
- Microsoft Graph activity logs, and the Azure Activity Log if the application holds an Azure role, for data access or permission changes ([Foxit, 2026-12-31](https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems)).

**Triage:** token requests by a Foxit application for Key Vault, Storage or Exchange Online, or sign-ins from a commercial VPN exit (seen on 31 December, 07:18 to 07:35 UTC), are the signal ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).

**Defender takeaway:** review SAML credentials with your identity provider administrator, as deleting the sync secret leaves SAML sign-in on, and change Foxit Account and eSign passwords ([Foxit, 2027-01-02](https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html)). Tokens issued before deletion keep working about an hour ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).

## Update — 2027-01-02T04:29:43Z

The breach also covers Foxit eSign, Foxit Account and certain internal systems, and Foxit says it is not yet fully contained. Identity-provider credentials of an estimated 4,500 to 5,000 organisations may be exposed, at least 114 have reported actual or attempted use, and eSign API users are asked to revoke and replace API keys and access tokens ([Foxit, 2027-01-02](https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html)). The 30 December hotfix does not revoke credentials, so customers must revoke affected ones ([Foxit status page, 2026-12-31](https://status.foxit.com/history/inci_EjaXR3OZucx42A)).

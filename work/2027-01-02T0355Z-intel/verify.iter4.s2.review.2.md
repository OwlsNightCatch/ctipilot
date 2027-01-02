# review entries/2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets.md against 4e010b28e2d99ffe84b37d56b59bb91a444a8f77 for 2027-01-02T0355Z-intel: current state and every change whole; collapsed: sources 3/4, evidence 3/5, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Foxit Admin Console flaw exposed identity-provider credentials; eSign accounts, API keys and sign-in tokens also hit"
    5  headline: "Foxit: delete its Entra ID sync secrets and replace eSign API keys, incident not yet fully contained"
    6  summary: >
    7    Foxit says identity-provider credentials of an estimated 4,500 to 5,000 organisations may be exposed, and it confirms
    8    unauthorised eSign account access and API credential use. The incident is not yet fully contained: delete every
    9    Foxit directory-sync client secret and replace eSign API keys.
   10  discovered_at: "2027-01-01T04:32:00Z"
   11  updated_at: "2027-01-02T04:29:43Z"
   12  event_date: "2026-12-29"
   13  run_id: 2027-01-01T0355Z-intel
   14  priority: high
   15  immediate_action: null
   16  tags: [data-breach, identity, cloud, supply-chain]
   17  regions: [global]
   18  sectors: [technology]
   19  entities: ["incident:foxit-entra-app-secret-abuse-2026-12", "product:foxit-admin-console", "product:foxit-esign"]
   20  techniques: [T1190, T1552, T1528, T1078.004, T1199]
   21  affected_products: ["Foxit Admin Console", "Foxit eSign"]
   22  cves: []
   23  sources:
        … 3 sources record(s) unchanged since 4e010b28e2d99ffe84b37d56b59bb91a444a8f77, lines 24-35
   36    - url: "https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html"
   37      publisher: "Foxit"
   38      date: "2027-01-02"
   39      role: primary
   40  closed_sources: []
   41  evidence:
        … 3 evidence record(s) unchanged since 4e010b28e2d99ffe84b37d56b59bb91a444a8f77, lines 42-50
   51    - quote: "The investigation remains active, and the incident has not yet been fully contained."
   52      publisher: "Foxit"
   53      source_url: "https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html"
   54    - quote: "At least 114 organizations have reported actual or attempted unauthorized use of credentials."
   55      publisher: "Foxit"
   56      source_url: "https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html"
   57  verification: multi-source
   58  sourcing_note: null
   59  confidence: high
   60  references: []
   61  deep_dive: false
   62  deep_dive_category: null
   63  org_triage: null
   64  classification:
   65    reliability: B
   66    credibility: 1
   67  surface_hit: false
   68  actions:
   69    - "In Entra ID, delete every client secret of any Foxit application registration, older and replacement ones included, and create no new one until Foxit confirms it is safe; this can stop Foxit user, licence and directory synchronisation. Providers managing several customers review every customer's integrations, alerted or not."
   70    - "Revoke any Google, Okta or other identity-provider credential that may have been exposed, pause that integration and contact Foxit before reconnecting; revoke and replace every Foxit eSign API key and access token, contact Foxit before reconnecting it, confirm old ones no longer work and check eSign accounts for unexpected access or downloads."
   71    - "Review sign-in, Entra audit, Graph and Azure activity logs of Foxit applications, first those with an Azure role, mail or write permission, and revoke sessions of users signed in through them from unfamiliar infrastructure. If an application reached Key Vault or Storage, rotate the secrets and keys it could read and review their later use. Export logs before retention expires."
   72  updates:
   73    - at: "2027-01-02T04:29:43Z"
   74      run_id: 2027-01-02T0355Z-intel
   75      type: update
   76      change:
   77        kind: action
   78        line: "Also revoke possibly exposed Google, Okta and other identity-provider credentials and replace Foxit eSign API keys; Foxit says the incident is not yet fully contained."
   79      summary: >
   80        The breach also covers Foxit eSign, Foxit Account and certain internal systems, and Foxit says it is
   81        not yet fully contained. Identity-provider credentials of an estimated 4,500 to 5,000 organisations may be exposed,
   82        and eSign API users should revoke and replace keys and access tokens.
   83      fields: [actions, affected_products, body, entities, evidence, headline, sources, summary, techniques, title]
   84  migrated_from: null
   85  ---
   86  
   87  Foxit says attackers exploited a cross-tenant authorisation vulnerability in Foxit Admin Console, and that identity-provider credentials (Microsoft, Google, Okta and others) of an estimated 4,500 to 5,000 organisations may be exposed, with at least 114 reporting actual or attempted use. It confirms unauthorised access to 920 eSign accounts (about 889 trial accounts) and use of some API credentials. Foxit Account sign-in tokens may survive a password change, and internal systems were accessed. Documents in certain eSign accounts are listed as involved, though the 52 downloads confirmed so far came from Foxit's own test accounts ([Foxit, 2027-01-02](https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html)). Foxit detected the activity on 29 December, linked it to a reconnaissance incident of 24 November and released a hotfix on 30 December that revokes no credentials ([Foxit, 2026-12-31](https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems)). Foxit also observed unauthorised sign-ins to Microsoft Entra ID applications ([Foxit, 2026-12-31](https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems)).
   88  
   89  On 31 December, eSentire saw an unknown party use valid client secrets to obtain Microsoft Graph tokens, then, about eight minutes later, tokens for Azure Resource Manager, Key Vault, Storage, Exchange Online and other services. Where Graph logs existed it saw no Graph requests by the applications after those sign-ins, and a token alone does not prove data access ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).
   90  
   91  **Exposure:** Foxit Admin Console customers that connected Entra ID or another identity provider, and users of Foxit Account, Foxit eSign or legacy eSign Genie accounts ([Foxit, 2027-01-02](https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html)). Entra ID application names usually contain "Foxit", for example "Foxit SSO" ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).
   92  
   93  **Detection:**
   94  
   95  - Entra ID user and service principal sign-ins of the Foxit applications from 24 November, the date Foxit gives for the reconnaissance.
   96  - Entra audit log: new secrets, certificates, owners or roles on those applications ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).
   97  - Microsoft Graph activity logs, and the Azure Activity Log if the application holds an Azure role, for data access or permission changes ([Foxit, 2026-12-31](https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems)).
   98  
   99  **Triage:** token requests by a Foxit application for Key Vault, Storage or Exchange Online, or sign-ins from a commercial VPN exit (seen on 31 December, 07:18 to 07:35 UTC), are the signal ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).
  100  
  101  **Defender takeaway:** review SAML credentials with your identity provider administrator, as deleting the sync secret leaves SAML sign-in on, and change Foxit Account and eSign passwords ([Foxit, 2027-01-02](https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html)). Tokens issued before deletion keep working about an hour ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).
  102  
  103  ## Update — 2027-01-02T04:29:43Z
  104  
  105  The breach also covers Foxit eSign, Foxit Account and certain internal systems, and Foxit says it is not yet fully contained. Identity-provider credentials of an estimated 4,500 to 5,000 organisations may be exposed, at least 114 have reported actual or attempted use, and eSign API users are asked to revoke and replace API keys and access tokens ([Foxit, 2027-01-02](https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html)). The 30 December hotfix does not revoke credentials, so customers must revoke affected ones ([Foxit status page, 2026-12-31](https://status.foxit.com/history/inci_EjaXR3OZucx42A)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 4e010b28e2d99ffe84b37d56b59bb91a444a8f77: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: incident
title: "Foxit Admin Console flaw exposed [-some Entra ID client secrets,-]{+identity-provider credentials; eSign accounts, API keys+} and [-unauthorised application sign-ins were seen"-]{+sign-in tokens also hit"+}
headline: [-"Foxit customers:-]{+"Foxit:+} delete [-every Foxit app's client secrets in-]{+its+} Entra [-ID, Foxit's hotfix revokes none"-]{+ID sync secrets and replace eSign API keys, incident not yet fully contained"+}
@@ -7,2 +7,3 @@ summary: >
[-Attackers exploited a flaw in-]  Foxit [-Admin Console-]{+says identity-provider credentials of an estimated 4,500+} to [-access some customers' Entra ID client secrets,-]{+5,000 organisations may be exposed,+} and {+it confirms+}
  unauthorised [-Entra ID application sign-ins were seen. Delete-]{+eSign account access and API credential use. The incident is not yet fully contained: delete+} every
  Foxit [-app-]{+directory-sync+} client [-secret, because Foxit's hotfix revokes none.-]{+secret and replace eSign API keys.+}
@@ -10 +11 @@ discovered_at: "2027-01-01T04:32:00Z"
updated_at: [-null-]{+"2027-01-02T04:29:43Z"+}
@@ -18,3 +19,3 @@ sectors: [technology]
entities: ["incident:foxit-entra-app-secret-abuse-2026-12", [-"product:foxit-admin-console"]-]{+"product:foxit-admin-console", "product:foxit-esign"]+}
techniques: [T1190, T1552, {+T1528,+} T1078.004, T1199]
affected_products: ["Foxit Admin [-Console"]-]{+Console", "Foxit eSign"]+}
@@ -34,0 +36,4 @@ sources:
  {+- url: "https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html"+}
{+    publisher: "Foxit"+}
{+    date: "2027-01-02"+}
{+    role: primary+}
@@ -45,0 +51,6 @@ evidence:
  {+- quote: "The investigation remains active, and the incident has not yet been fully contained."+}
{+    publisher: "Foxit"+}
{+    source_url: "https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html"+}
{+  - quote: "At least 114 organizations have reported actual or attempted unauthorized use of credentials."+}
{+    publisher: "Foxit"+}
{+    source_url: "https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html"+}
@@ -58,4 +69,15 @@ actions:
… is safe; this can stop Foxit user, licence and directory [-synchronisation."-]{+synchronisation. Providers managing several customers review every customer's integrations, alerted or not."+}
  - [-"Review user-]{+"Revoke any Google, Okta or other identity-provider credential that may have been exposed, pause that integration+} and [-service principal sign-ins,-]{+contact Foxit before reconnecting; revoke and replace every Foxit eSign API key and access token, contact Foxit before reconnecting it, confirm old ones no longer work and check eSign accounts for unexpected access or downloads."+}
{+  - "Review sign-in,+} Entra audit, Graph and Azure activity logs of[-the-] Foxit applications, first those with an Azure role, mail or write permission, {+and+} revoke sessions of users[-who-] signed in through them from[-infrastructure-] unfamiliar [-for that user, and export the logs before retention expires."-]
[-  - "Where a Foxit-]{+infrastructure. If an+} application reached[-Azure-] Key Vault or Storage, rotate the secrets and keys it could read and review their later [-use."-]{+use. Export logs before retention expires."+}
updates:
  [-[]-]{+- at: "2027-01-02T04:29:43Z"+}
{+    run_id: 2027-01-02T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: action+}
{+      line: "Also revoke possibly exposed Google, Okta and other identity-provider credentials and replace Foxit eSign API keys; Foxit says the incident is not yet fully contained."+}
{+    summary: >+}
{+      The breach also covers Foxit eSign, Foxit Account and certain internal systems, and Foxit says it is+}
{+      not yet fully contained. Identity-provider credentials of an estimated 4,500 to 5,000 organisations may be exposed,+}
{+      and eSign API users should revoke and replace keys and access tokens.+}
{+    fields: [actions, affected_products, body, entities, evidence, headline, sources, summary, techniques, title]+}
@@ -65 +87 @@ migrated_from: null
… says attackers exploited a cross-tenant authorisation vulnerability in Foxit Admin [-Console to access certain customer integration settings-]{+Console,+} and [-credentials, among them SAML single sign-on-]{+that identity-provider+} credentials {+(Microsoft, Google, Okta+} and [-some Microsoft Entra ID client secrets used for directory synchronisation.-]{+others) of an estimated 4,500 to 5,000 organisations may be exposed, with at least 114 reporting actual or attempted use.+} It [-also saw-]{+confirms+} unauthorised [-sign-ins-]{+access+} to [-Entra ID applications. It-]{+920 eSign accounts (about 889 trial accounts) and use of some API … (52 words, whole in the current state above) … confirmed so far came from Foxit's own test accounts ([Foxit, 2027-01-02](https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html)). Foxit+} detected the activity on 29 December, linked it to a reconnaissance incident of 24 November and released [-an emergency-]{+a+} hotfix on 30 December that [-does not revoke existing-]{+revokes no+} credentials ([Foxit, 2026-12-31](https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems)). {+Foxit also observed unauthorised sign-ins to Microsoft Entra ID applications ([Foxit, 2026-12-31](https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems)).+}
@@ -69 +91 @@ On 31 December, eSentire saw an unknown party use valid client secrets to obtain
… Foxit Admin Console customers that connected Entra ID or another [-integration;-]{+identity provider, and users of+} Foxit [-asks them to revoke the directory synchronisation secrets even without suspicious activity ([Foxit status page, 2026-12-31](https://status.foxit.com/history/inci_EjaXR3OZucx42A)). eSentire says-]{+Account, Foxit eSign or legacy eSign Genie accounts ([Foxit, 2027-01-02](https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html)). Entra ID+} application names usually contain "Foxit", for example "Foxit SSO" ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).[-It asks to delete the client secret of any Foxit application registration, which can also stop Foxit user and licence synchronisation ([eSentire TRU, 2026-12-31](https://www.esentire.com/security-advisories/foxit-application-secrets-used-to-access-microsoft-cloud-environments)).-]
@@ -79 +101,5 @@ On 31 December, eSentire saw an unknown party use valid client secrets to obtain
… provider administrator, as deleting the sync secret leaves SAML sign-in [-on. Revoke other suspected credentials at the connected service, pause that integration, contact-]{+on, and change+} Foxit [-Support-]{+Account+} and [-check every managed customer-]{+eSign passwords+} ([Foxit, [-2026-12-31](https://www.morningstar.com/news/business-wire/20261231559500/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems)).-]{+2027-01-02](https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html)).+} Tokens issued before deletion keep working about an hour ([eSentire …

{+## Update — 2027-01-02T04:29:43Z+}

{+The breach also covers Foxit eSign, Foxit Account and certain internal systems, … (77 words, whole in the current state above) … revoke credentials, so customers must revoke affected ones ([Foxit status page, 2026-12-31](https://status.foxit.com/history/inci_EjaXR3OZucx42A)).+}

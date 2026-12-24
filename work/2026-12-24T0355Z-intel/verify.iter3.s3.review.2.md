# review entries/2026-12-23/dicker-data-temporary-access-passes-delegated-admin.md against 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87 for 2026-12-24T0355Z-intel: current state and every change whole; collapsed: sources 2/3, evidence 2/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Dicker Data: stolen credentials and Temporary Access Passes let an intruder use delegated admin in partners' Microsoft tenancies"
    5  headline: "Cloud distributor breach: Temporary Access Passes beat MFA, delegated admin hit partner tenants"
    6  summary: >
    7    Dicker Data, an Australian Microsoft Cloud Solution Provider, says an unauthorised party signed in with stolen credentials on 19 and 20 December, got past enforced MFA with Temporary Access Passes and used delegated admin access to create accounts and reset passwords in tenants run by its partners. On 2026-12-23 it said it is terminating high-privilege delegated relationships and told partners how to remove its Owner role on their Azure subscriptions. Any tenant a reseller or MSP administers has the same paths to check.
    8  discovered_at: "2026-12-23T04:29:00Z"
    9  updated_at: "2026-12-24T04:46:04Z"
   10  event_date: "2026-12-19"
   11  run_id: 2026-12-23T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [supply-chain, identity, cloud]
   15  regions: [apac]
   16  sectors: [technology]
   17  entities: ["incident:dicker-data-csp-compromise-2026-12"]
   18  techniques: [T1199, T1078.004, T1556.006, T1136.003, T1098.003]
   19  affected_products: ["Microsoft Entra ID", "Microsoft 365"]
   20  cves: []
   21  sources:
        … 2 sources record(s) unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, lines 22-29
   30    - url: "https://www.dickerdata.com.au/blog/key-updates-to-gdap-and-azure-permissions"
   31      publisher: "Dicker Data"
   32      date: "2026-12-23"
   33      role: primary
   34  closed_sources: []
   35  evidence:
   36    - quote: "we are reviewing and terminating delegated access relationships that provide high levels of privilege"
   37      publisher: "Dicker Data"
   38      source_url: "https://www.dickerdata.com.au/blog/key-updates-to-gdap-and-azure-permissions"
        … 2 evidence record(s) unchanged since 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87, lines 39-42
   43  verification: single-source-victim
   44  sourcing_note: >
   45    Dicker Data's own statement and tenant check guide, a first-hand account of its own environment.
   46  confidence: high
   47  references: []
   48  deep_dive: false
   49  deep_dive_category: null
   50  org_triage: null
   51  classification:
   52    reliability: B
   53    credibility: 2
   54  watchlist_hit: false
   55  actions: []
   56  updates:
   57    - at: "2026-12-24T04:46:04Z"
   58      run_id: 2026-12-24T0355Z-intel
   59      type: update
   60      summary: >
   61        Dicker Data said on 2026-12-23 that it is terminating high-privilege delegated access relationships
   62        and told partners how to take its Azure principal out of the Owner role on subscriptions.
   63      fields: [body, evidence, sources, summary]
   64  migrated_from: null
   65  ---
   66  Dicker Data, an Australian distributor and Microsoft Cloud Solution Provider, says an unauthorised third party used stolen credentials to reach its provider management environments on 19 and 20 December and got past the MFA enforced across its tenancies with Temporary Access Passes, a Microsoft sign-in feature ([Dicker Data, 2026-12-20](https://www.dickerdata.com.au/blog/cyber-security-incident-update)). The intruder then used Dicker Data's delegated administrative access to create accounts, assign administrator privileges and reset passwords; 62 tenancies managed by 53 partners were targeted and several were accessed, with no evidence of data theft found as of 2026-12-22 ([Dicker Data, 2026-12-20](https://www.dickerdata.com.au/blog/cyber-security-incident-update)). The company warns the intruder may have set up independent access, such as extra administrator accounts or application registrations, in affected tenancies ([Dicker Data, 2026-12-20](https://www.dickerdata.com.au/blog/cyber-security-incident-update)). This matters for any organisation whose Microsoft 365 tenant a reseller or managed service provider administers, public bodies included.
   67  
   68  **Exposure:** a tenant where a provider holds delegated administrative roles, in particular default access granted beyond what the services require, which Dicker Data says it is now removing from partner tenancies ([Dicker Data, 2026-12-20](https://www.dickerdata.com.au/blog/cyber-security-incident-update)), or Azure subscriptions where the provider's principal holds the Owner role ([Dicker Data, 2026-12-23](https://www.dickerdata.com.au/blog/key-updates-to-gdap-and-azure-permissions)).
   69  
   70  **Detection:** in Entra ID sign-in logs filter cross-tenant access type to service provider, and review unexpected Microsoft Azure CLI sign-ins; on each administrator's authentication methods page, look for unrecognised methods including Temporary Access Passes; then, in audit logs and app registrations, added or updated users, password resets, apps created since 18 December, admin role assignments, application secrets and consent events; Entra ID Free keeps sign-in and audit logs for only seven days, so entries from 19 December start to disappear on 26 December ([Dicker Data, 2026-12-22](https://www.dickerdata.com.au/blog/check-your-microsoft-tenancy)).
   71  
   72  **Defender takeaway:** check now which providers hold delegated roles in your tenant or Owner on your Azure subscriptions ([Dicker Data, 2026-12-23](https://www.dickerdata.com.au/blog/key-updates-to-gdap-and-azure-permissions)), remove the access they do not need, turn off Temporary Access Pass if unused and look for passes administrators do not recognise, exporting logs before the retention window closes ([Dicker Data, 2026-12-22](https://www.dickerdata.com.au/blog/check-your-microsoft-tenancy)).
   73  
   74  ## Update — 2026-12-24T04:46:04Z
   75  
   76  In a post of 2026-12-23 Dicker Data says it is reviewing and terminating delegated access relationships with high privilege, mainly Microsoft Default GDAP relationships, and informing affected customers. It also covers a second standing path, Azure CSP Admin On Behalf Of (AOBO): partners concerned about the access it gives can remove Dicker Data's Foreign Principal from the Owner role and assign only Reader and Support Request Contributor, which keeps Partner Earned Credit, and should not use Reader and Data Access, which exposes storage account keys and shared access signature tokens. The post does not say the intruder used this path ([Dicker Data, 2026-12-23](https://www.dickerdata.com.au/blog/key-updates-to-gdap-and-azure-permissions)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 53d4df07b5c1f8ac61bd5e27fe7de03238cf0c87: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… accounts and reset passwords in tenants run by its partners. {+On 2026-12-23 it said it is terminating high-privilege delegated relationships and told partners how to remove its Owner role on their Azure subscriptions.+} Any tenant a reseller or MSP administers has the same [-path-]{+paths+} to check.
@@ -9 +9 @@ discovered_at: "2026-12-23T04:29:00Z"
updated_at: [-null-]{+"2026-12-24T04:46:04Z"+}
@@ -29,0 +30,4 @@ sources:
  {+- url: "https://www.dickerdata.com.au/blog/key-updates-to-gdap-and-azure-permissions"+}
{+    publisher: "Dicker Data"+}
{+    date: "2026-12-23"+}
{+    role: primary+}
@@ -31,0 +36,3 @@ evidence:
  {+- quote: "we are reviewing and terminating delegated access relationships that provide high levels of privilege"+}
{+    publisher: "Dicker Data"+}
{+    source_url: "https://www.dickerdata.com.au/blog/key-updates-to-gdap-and-azure-permissions"+}
@@ -49 +56,8 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-24T04:46:04Z"+}
{+    run_id: 2026-12-24T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Dicker Data said on 2026-12-23 that it is terminating high-privilege delegated access relationships+}
{+      and told partners how to take its Azure principal out of the Owner role on subscriptions.+}
{+    fields: [body, evidence, sources, summary]+}
@@ -54 +68 @@ Dicker Data, an Australian distributor and Microsoft Cloud Solution Provider, sa
… says it is now removing from partner tenancies ([Dicker Data, [-2026-12-20](https://www.dickerdata.com.au/blog/cyber-security-incident-update)).-]{+2026-12-20](https://www.dickerdata.com.au/blog/cyber-security-incident-update)), or Azure subscriptions where the provider's principal holds the Owner role ([Dicker Data, 2026-12-23](https://www.dickerdata.com.au/blog/key-updates-to-gdap-and-azure-permissions)).+}
@@ -58 +72,5 @@ Dicker Data, an Australian distributor and Microsoft Cloud Solution Provider, sa
… takeaway:** check now which providers hold delegated roles in your [-tenant,-]{+tenant or Owner on your Azure subscriptions ([Dicker Data, 2026-12-23](https://www.dickerdata.com.au/blog/key-updates-to-gdap-and-azure-permissions)),+} remove the access they do not need, turn off Temporary …

{+## Update — 2026-12-24T04:46:04Z+}

{+In a post of 2026-12-23 Dicker Data says it is reviewing and … (103 words, whole in the current state above) … post does not say the intruder used this path ([Dicker Data, 2026-12-23](https://www.dickerdata.com.au/blog/key-updates-to-gdap-and-azure-permissions)).+}

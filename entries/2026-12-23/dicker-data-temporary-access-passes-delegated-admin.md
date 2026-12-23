---
schema: 1
kind: incident
title: "Dicker Data: stolen credentials and Temporary Access Passes let an intruder use delegated admin in partners' Microsoft tenancies"
headline: "Cloud distributor breach: Temporary Access Passes beat MFA, delegated admin hit partner tenants"
summary: >
  Dicker Data, an Australian Microsoft Cloud Solution Provider, says an unauthorised party signed in with stolen credentials on 19 and 20 December, got past enforced MFA with Temporary Access Passes and used delegated admin access to create accounts and reset passwords in tenants run by its partners. Any tenant a reseller or MSP administers has the same path to check.
discovered_at: "2026-12-23T04:29:00Z"
updated_at: null
event_date: "2026-12-19"
run_id: 2026-12-23T0355Z-intel
priority: notable
immediate_action: null
tags: [supply-chain, identity, cloud]
regions: [apac]
sectors: [technology]
entities: ["incident:dicker-data-csp-compromise-2026-12"]
techniques: [T1199, T1078.004, T1556.006, T1136.003, T1098.003]
affected_products: ["Microsoft Entra ID", "Microsoft 365"]
cves: []
sources:
  - url: "https://www.dickerdata.com.au/blog/cyber-security-incident-update"
    publisher: "Dicker Data"
    date: "2026-12-20"
    role: primary
  - url: "https://www.dickerdata.com.au/blog/check-your-microsoft-tenancy"
    publisher: "Dicker Data"
    date: "2026-12-22"
    role: corroborating
closed_sources: []
evidence:
  - quote: "They bypassed the multi-factor authentication (MFA) enforced across our tenancies by using Temporary Access Passes, a Microsoft sign-in feature."
    publisher: "Dicker Data"
  - quote: "They then used our delegated administrative access to create user accounts, assign administrator privileges and reset user passwords in the affected tenancies."
    publisher: "Dicker Data"
verification: single-source-victim
sourcing_note: >
  Dicker Data's own statement and tenant check guide, a first-hand account of its own environment.
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---
Dicker Data, an Australian distributor and Microsoft Cloud Solution Provider, says an unauthorised third party used stolen credentials to reach its provider management environments on 19 and 20 December and got past the MFA enforced across its tenancies with Temporary Access Passes, a Microsoft sign-in feature ([Dicker Data, 2026-12-20](https://www.dickerdata.com.au/blog/cyber-security-incident-update)). The intruder then used Dicker Data's delegated administrative access to create accounts, assign administrator privileges and reset passwords; 62 tenancies managed by 53 partners were targeted and several were accessed, with no evidence of data theft found as of 2026-12-22 ([Dicker Data, 2026-12-20](https://www.dickerdata.com.au/blog/cyber-security-incident-update)). The company warns the intruder may have set up independent access, such as extra administrator accounts or application registrations, in affected tenancies ([Dicker Data, 2026-12-20](https://www.dickerdata.com.au/blog/cyber-security-incident-update)). This matters for any organisation whose Microsoft 365 tenant a reseller or managed service provider administers, public bodies included.

**Exposure:** a tenant where a provider holds delegated administrative roles, in particular default access granted beyond what the services require, which Dicker Data says it is now removing from partner tenancies ([Dicker Data, 2026-12-20](https://www.dickerdata.com.au/blog/cyber-security-incident-update)).

**Detection:** in Entra ID sign-in logs filter cross-tenant access type to service provider, and review unexpected Microsoft Azure CLI sign-ins; on each administrator's authentication methods page, look for unrecognised methods including Temporary Access Passes; then, in audit logs and app registrations, added or updated users, password resets, apps created since 18 December, admin role assignments, application secrets and consent events; Entra ID Free keeps sign-in and audit logs for only seven days, so entries from 19 December start to disappear on 26 December ([Dicker Data, 2026-12-22](https://www.dickerdata.com.au/blog/check-your-microsoft-tenancy)).

**Defender takeaway:** check now which providers hold delegated roles in your tenant, remove the access they do not need, turn off Temporary Access Pass if unused and look for passes administrators do not recognise, exporting logs before the retention window closes ([Dicker Data, 2026-12-22](https://www.dickerdata.com.au/blog/check-your-microsoft-tenancy)).

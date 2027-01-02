---
schema: 1
kind: research
title: "Datadog Security Labs: Entra ID Governance access packages give an attacker with an eligible account or an ID Governance role routes to Exchange Administrator and Global Administrator through eligibility, malicious packages and lifecycle workflows; no patch, no Microsoft statement and no detection guidance yet"
headline: "Entra access packages: eligibility and ID Governance roles chain into Global Administrator; audit both role planes"
summary: >
  Datadog Security Labs shows how an attacker with access to certain Entra ID Governance access packages or ID Governance management roles can
  escalate to privileged roles such as Exchange Administrator, or to Global Administrator through a role-assignable group in a catalog, by
  changing dynamic-group attributes, building malicious packages, assigning packages to themselves or running lifecycle workflows. The posts
  cite no CVE, exploitation or Microsoft response, and Datadog promises detection and hardening guidance in its next post.
discovered_at: "2026-12-02T04:49:05Z"
updated_at: null
event_date: "2026-12-01"
run_id: 2026-12-02T0355Z-intel
priority: notable
immediate_action: null
tags: [identity, cloud]
regions: [global]
sectors: []
entities: ["product:microsoft-entra-id-governance"]
techniques: [T1098.003, T1078.004, T1098]
affected_products: ["Microsoft Entra ID Governance"]
cves: []
sources:
  - url: "https://securitylabs.datadoghq.com/articles/entra-access-packages-part-2-escalations/"
    publisher: "Datadog Security Labs (Part 2)"
    date: "2026-12-01"
    role: primary
  - url: "https://securitylabs.datadoghq.com/articles/entra-access-packages-part-1-privileges/"
    publisher: "Datadog Security Labs (Part 1)"
    date: "2026-11-19"
    role: primary
closed_sources: []
evidence:
  - quote: "This post demonstrates how an attacker with access to certain access packages or ID Governance management roles can escalate their access to privileged roles."
    publisher: "Datadog Security Labs (Part 2)"
    source_url: "https://securitylabs.datadoghq.com/articles/entra-access-packages-part-2-escalations/"
  - quote: "Auditing permissions for entitlement management requires reviewing Entra ID's role assignments, as well as role assignments in ID Governance."
    publisher: "Datadog Security Labs (Part 1)"
    source_url: "https://securitylabs.datadoghq.com/articles/entra-access-packages-part-1-privileges/"
verification: single-source
sourcing_note: >
  Datadog is the discloser and the only source; it describes configuration abuse, not a product flaw, and shows worked walkthroughs for only some
  of the routes. Neither post cites a Microsoft response, a CVE, exploitation or an audit-log event name, and the ATT&CK mapping is the entry's
  own. The examples assume access packages without approval.
confidence: medium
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

Datadog Security Labs, in a series on Microsoft Entra ID Governance entitlement management, shows how an attacker with access to certain access packages or ID Governance management roles can escalate their access to privileged roles ([Datadog, 2026-12-01](https://securitylabs.datadoghq.com/articles/entra-access-packages-part-2-escalations/)). Entitlement management prevents direct assignment of privileged Entra roles such as Global Administrator, but a package can still deliver roles that are powerful outside Entra, such as Exchange Administrator, and role-assignable groups that hold privileged roles ([Datadog, 2026-11-19](https://securitylabs.datadoghq.com/articles/entra-access-packages-part-1-privileges/)).

Part 2 walks through the routes, in examples that assume packages needing no approval ([Datadog, 2026-12-01](https://securitylabs.datadoghq.com/articles/entra-access-packages-part-2-escalations/)). A compromised user who is eligible for a package that grants a role such as Exchange Administrator requests it in the My Access portal and receives it at once. An attacker who is not yet eligible can change a basic attribute that a dynamic-group rule filters on, using a role that may update basic user attributes, or, as the owner of a group that a policy names, add themself to that group, or take over an eligible Entra agent identity by adding a credential to its blueprint. A Catalog Owner or Access Package Manager can build a malicious package from a catalog's own resources, for example a role-assignable group that holds Global Administrator, and switch off justification and approval; Catalog Owners, Access Package Managers and Access Package Assignment Managers can assign a package directly to their own account and bypass the request and approval workflow; a Connected Organization Administrator who also holds a role that can modify access package policies can add an attacker-controlled organization to a policy; and a Lifecycle Workflow Administrator can run a workflow on demand that adds their own account to a group a package policy treats as eligible ([Datadog, 2026-12-01](https://securitylabs.datadoghq.com/articles/entra-access-packages-part-2-escalations/)). Datadog notes that lifecycle workflows have built-in limits and says the route remains possible when certain configurations are in place ([Datadog, 2026-12-01](https://securitylabs.datadoghq.com/articles/entra-access-packages-part-2-escalations/)).

Datadog says putting approvals in place reduces the likelihood, and promises guidance on securing these configurations, monitoring for suspicious access package changes and removing unwanted assignments in its next post, with no date ([Datadog, 2026-12-01](https://securitylabs.datadoghq.com/articles/entra-access-packages-part-2-escalations/)).

**Exposure:** an Entra tenant that uses entitlement management, where a catalog holds a role-assignable group with a privileged role or a role such as Exchange Administrator, or where ID Governance roles (Catalog Owner, Access Package Manager, Access Package Assignment Manager, Connected Organization Administrator) are delegated or the Entra role Lifecycle Workflow Administrator is assigned ([Datadog, 2026-12-01](https://securitylabs.datadoghq.com/articles/entra-access-packages-part-2-escalations/)); Datadog says auditing needs both the Entra role assignments and the role assignments in ID Governance ([Datadog, 2026-11-19](https://securitylabs.datadoghq.com/articles/entra-access-packages-part-1-privileges/)).

**Detection:** Datadog names no log events. From the mechanism, the control-plane audit records to watch are creation and edits of access packages and their policies, direct package assignments, connected-organization additions, lifecycle workflow creation and on-demand runs, and membership changes of groups that policies or dynamic rules reference.

**Defender takeaway:** audit both role planes, the Entra role assignments and the ID Governance roles above, keep role-assignable groups that hold privileged roles out of catalogs, which Datadog calls an inadvisable way to use access packages ([Datadog, 2026-12-01](https://securitylabs.datadoghq.com/articles/entra-access-packages-part-2-escalations/)), and, because Datadog says approvals reduce the likelihood, require approval on any package that delivers privileged access ([Datadog, 2026-12-01](https://securitylabs.datadoghq.com/articles/entra-access-packages-part-2-escalations/)).

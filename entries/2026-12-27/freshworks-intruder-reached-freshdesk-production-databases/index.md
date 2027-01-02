---
schema: 1
kind: incident
title: "Freshworks: intruder reached Freshdesk production databases; reset agent API keys and passwords"
headline: "Freshworks: Freshdesk databases accessed; treat ticket content and auth data as potentially exfiltrated"
summary: >
  Freshworks says a threat actor gained unauthorised access to Freshdesk production databases; support tickets, customer data and authentication information may have been copied. Reset agent API keys and passwords and enforce 2FA.
discovered_at: "2026-12-27T04:34:14Z"
updated_at: null
event_date: "2026-12-20"
run_id: 2026-12-27T0355Z-intel
priority: notable
immediate_action: null
tags: [data-breach, cloud]
regions: [global]
sectors: [technology, public-sector]
entities: ["incident:freshworks-freshdesk-2026-12", "product:freshworks-freshdesk"]
techniques: [T1190, T1213]
affected_products: ["Freshworks Freshdesk"]
cves: []
sources:
  - url: "https://support.freshdesk.com/support/solutions/articles/50000014592-freshdesk-security-notification-faq"
    publisher: "Freshworks"
    date: "2026-12-23"
    role: primary
closed_sources: []
evidence:
  - quote: "On December 20–21, 2026, we became aware that a threat actor gained unauthorized access to production databases in our Freshdesk environment."
    publisher: "Freshworks"
    source_url: "https://support.freshdesk.com/support/solutions/articles/50000014592-freshdesk-security-notification-faq"
  - quote: "we suggest that you treat the information accessed as potentially exfiltrated"
    publisher: "Freshworks"
    source_url: "https://support.freshdesk.com/support/solutions/articles/50000014592-freshdesk-security-notification-faq"
verification: single-source-victim
sourcing_note: >
  Only Freshworks' own FAQ.
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "If you run a Freshdesk help desk: audit integrations and scripts that use API keys, then reset agent API keys (the old key stops working at once) and login passwords, and enforce 2FA for all agent profiles."
updates: []
migrated_from: null
---

Freshworks says that on December 20–21 it became aware that a threat actor had gained unauthorised access to Freshdesk production databases, and that it took steps against the identified vulnerability, which it does not describe. Two kinds of data may have been accessed and copied: customer data and authentication-related information, and customer content, primarily ticket subjects and bodies, in some cases with conversations. Freshworks says it has no evidence of exfiltration or a public leak but, from the observed activity, suggests treating the data as potentially exfiltrated. Its logs do not capture the full results of the queries, so it cannot tell which records or how many. It warns of targeted phishing that uses details of real support interactions ([Freshworks, 2026-12-23](https://support.freshdesk.com/support/solutions/articles/50000014592-freshdesk-security-notification-faq)).

**Exposure:** organisations running a Freshdesk help desk; what staff and citizens wrote into tickets is in scope, and the FAQ does not say how many accounts are affected ([Freshworks, 2026-12-23](https://support.freshdesk.com/support/solutions/articles/50000014592-freshdesk-security-notification-faq)).

**Detection:** unexpected login locations or times, sudden API-usage spikes, unauthorised changes to agent roles or permissions and bulk ticket exports; Enterprise plans can review these under Admin > Account Settings > Audit Logs ([Freshworks, 2026-12-23](https://support.freshdesk.com/support/solutions/articles/50000014592-freshdesk-security-notification-faq)).

**Defender takeaway:** review what your tickets contain (credentials, configuration details, personal data) and treat it as exposed.

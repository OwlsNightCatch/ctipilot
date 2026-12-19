---
schema: 1
kind: threat
title: "BACS week 50: two CEO-fraud attempts against finance staff through Microsoft Teams chat invitations in a senior manager's name"
headline: "BACS: two CEO-fraud attempts through Teams chat invitations, in Swiss German, probably AI-written"
summary: >
  BACS reports two fraud attempts in which criminals contacted finance-department staff through Microsoft Teams, inviting them to a chat that showed a senior manager's name and asking for a larger payment to an account the supposed manager named. The e-mail address beside the name did not match and Teams warned of an external contact; both employees became suspicious and did not pay. BACS says the Swiss-German messages were very probably written with AI.
discovered_at: "2026-12-16T04:36:30Z"
updated_at: null
event_date: "2026-12-15"
run_id: 2026-12-16T0355Z-intel
priority: notable
immediate_action: null
tags: [phishing, ai-abuse]
regions: [switzerland]
sectors: []
entities: ["product:microsoft-teams"]
techniques: [T1566.003, T1684.001]
affected_products: ["Microsoft Teams"]
cves: []
sources:
  - url: "https://www.bacs.admin.ch/de/26w50-de"
    publisher: "BACS (NCSC Switzerland), weekly review of week 50"
    date: "2026-12-15"
    role: primary
closed_sources: []
evidence:
  - quote: "BACS has been notified in recent days of two fraud attempts in which criminals contacted finance-department staff through Microsoft Teams. (translated from German)"
    original: "Dem BACS wurden in den letzten Tagen gleich zwei Betrugsversuche gemeldet, bei denen Kriminelle über Microsoft Teams Mitarbeitende von Finanzabteilungen kontaktiert haben."
    publisher: "BACS"
    source_url: "https://www.bacs.admin.ch/de/26w50-de"
verification: single-source-national-cert
sourcing_note: >
  BACS is the receiving authority and the only source; its page names no victim, sending tenant or date range, and gives no count beyond the two reports.
confidence: high
references: ["2026-10-31/teams-help-desk-impersonation-quick-assist-ad-cs-esc1-esc8"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---

BACS received two reports in which criminals used Microsoft Teams to contact finance-department staff: each target got a chat invitation showing the name of a senior manager, and the e-mail address in brackets beside the name did not match that person ([BACS, 2026-12-15](https://www.bacs.admin.ch/de/26w50-de)). Teams also displayed a warning that the contact came from outside the organisation ([BACS, 2026-12-15](https://www.bacs.admin.ch/de/26w50-de)). The impersonator claimed to be in another call, which kept the exchange to written messages, and in both cases the supposed executives wrote in Swiss German; BACS judges the short messages very probably AI-generated ([BACS, 2026-12-15](https://www.bacs.admin.ch/de/26w50-de)). The goal was a larger payment on the executive's behalf to an account the supposed boss named ([BACS, 2026-12-15](https://www.bacs.admin.ch/de/26w50-de)). Both employees became suspicious and did not pay; one insisted on internal channels only and pointed out that a second person must first approve the transaction ([BACS, 2026-12-15](https://www.bacs.admin.ch/de/26w50-de)). BACS says names, roles and relationships are often readable on company websites and says the cases show criminals no longer rely on e-mail alone for such attacks.

**Exposure:** finance and other payment-releasing staff who can receive chat invitations from outside their organisation on Microsoft Teams.

**Detection:** Teams chat creation and first-contact events from external tenants whose display name equals an internal executive, and the tells BACS names: a mismatched e-mail address beside the name and Teams' external-organisation warning ([BACS, 2026-12-15](https://www.bacs.admin.ch/de/26w50-de)).

**Triage:** an internal manager's chat shows that person's own address and no external-organisation warning; both reported cases showed a mismatched address and the warning.

**Defender takeaway:** hold any payment request that arrives through a first-contact Teams chat in a manager's name until the manager confirms it over another channel such as a phone call, and keep payment release under a documented four-eyes rule, which BACS recommends ([BACS, 2026-12-15](https://www.bacs.admin.ch/de/26w50-de)).

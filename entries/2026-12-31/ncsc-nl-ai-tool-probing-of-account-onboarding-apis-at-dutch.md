---
schema: 1
kind: threat
title: "NCSC-NL: AI-tool probing of account onboarding APIs at Dutch financial firms, other sectors could follow"
headline: "NCSC-NL: AI-driven probing of signup APIs at Dutch financial firms, check your onboarding logs"
summary: >
  NCSC-NL reports attackers using AI tools such as ARTEX against account registration APIs and says other
  sectors could be hit soon. Separately, a BNG Bank security incident has delayed municipal benefit payments.
discovered_at: "2026-12-31T04:43:00Z"
updated_at: null
event_date: "2026-12-30"
run_id: 2026-12-31T0355Z-intel
priority: notable
immediate_action: null
tags: [ai-abuse, identity]
regions: [europe]
sectors: [public-sector, finance]
entities: ["tool:artex", "incident:bng-bank-security-incident-2026-12"]
techniques: [T1595, T1190, T1110.003]
affected_products: []
cves: []
sources:
  - url: "https://www.ncsc.nl/nieuws/cyberdreiging-voor-nederlandse-financiele-sector"
    publisher: "NCSC-NL"
    date: "2026-12-30"
    role: primary
  - url: "https://www.ncsc.nl/nieuws/in-het-nieuws-verstoring-digitale-diensten-nederlandse-banken"
    publisher: "NCSC-NL"
    date: "2026-12-29"
    role: corroborating
  - url: "https://nos.nl/l/2645685"
    publisher: "NOS"
    date: "2026-12-28"
    role: corroborating
  - url: "https://nltimes.nl/2026/12/29/dutch-municipalities-warn-delayed-benefit-payments-bng-bank-security-incident"
    publisher: "NL Times"
    date: "2026-12-29"
    role: corroborating
  - url: "https://www.binnenlandsbestuur.nl/financien/liveblog-bng-bank-ook-woensdag-nog-geen-herstel-verwacht"
    publisher: "Binnenlands Bestuur"
    date: "2026-12-30"
    role: corroborating
closed_sources: []
evidence:
  - quote: "We assess that such large-scale, automated attacks could also hit other sectors and organisations in the short term (translated from Dutch)"
    original: "We schatten in dat op korte termijn zulke grootschalige, geautomatiseerde aanvallen ook andere sectoren en organisaties kunnen treffen."
    publisher: "NCSC-NL"
    source_url: "https://www.ncsc.nl/nieuws/cyberdreiging-voor-nederlandse-financiele-sector"
  - quote: "Because of a security incident the bank has taken certain systems out of use as a precaution (translated from Dutch)"
    original: "Vanwege een beveiligingsincident heeft de bank bepaalde systemen uit voorzorg buiten gebruik gesteld."
    publisher: "NOS"
    source_url: "https://nos.nl/l/2645685"
verification: single-source-national-cert
sourcing_note: "The probing pattern rests on NCSC-NL alone; NCSC-NL does not link it to the BNG Bank incident."
confidence: high
references: ["2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse", "2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions:
  - "On public registration and onboarding APIs, check that no verification step can be skipped and remove hidden or test functions from production."
updates: []
migrated_from: null
---

NCSC-NL sees more suspicious activity against the Dutch financial sector, mostly reconnaissance. Attackers try, with AI tools such as [ARTEX](2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse), to register customer accounts through APIs, skip onboarding steps through a hidden function and probe systems; NCSC-NL says many attempts fail. Reports include more than 1,000 requests from one IP address, hundreds of attempts from one device with changing addresses and temporary e-mail accounts. NCSC-NL assesses that such automated attacks could soon hit other sectors too and sees no sign that particular systems are targeted ([NCSC-NL, 2026-12-30](https://www.ncsc.nl/nieuws/cyberdreiging-voor-nederlandse-financiele-sector)).

Separately, several Dutch banks have had disruptions since 28 December, and NCSC-NL could not yet say whether they are related ([NCSC-NL, 2026-12-29](https://www.ncsc.nl/nieuws/in-het-nieuws-verstoring-digitale-diensten-nederlandse-banken)). BNG Bank took systems offline after a security incident ([NOS, 2026-12-28](https://nos.nl/l/2645685)). It is the main bank of about 95 percent of Dutch municipalities, and benefit payments were delayed ([NL Times, 2026-12-29](https://nltimes.nl/2026/12/29/dutch-municipalities-warn-delayed-benefit-payments-bng-bank-security-incident)). Many municipalities report having found other ways to pay ([Binnenlands Bestuur, 2026-12-30](https://www.binnenlandsbestuur.nl/financien/liveblog-bng-bank-ook-woensdag-nog-geen-herstel-verwacht)).

**Detection:** registration and onboarding endpoint logs for bursts per IP address or device, accounts created without a valid identity check, temporary e-mail accounts and, sometimes, sign-up addresses built from specialist staff names (for example a name with a digit added); login logs for password spraying and brute force ([NCSC-NL, 2026-12-30](https://www.ncsc.nl/nieuws/cyberdreiging-voor-nederlandse-financiele-sector)).

**Defender takeaway:** rate-limit registration, login and password change per IP, device and account, and keep a second route for payments that depend on one bank.

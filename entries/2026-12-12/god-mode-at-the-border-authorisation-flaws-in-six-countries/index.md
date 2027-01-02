---
schema: 1
kind: incident
title: "God Mode at the Border: authorisation flaws in six countries' immigration systems exposed visa, passport and immigration data, a Federal Councillor's among them"
headline: "Six countries' immigration systems exposed visa, passport and migration data; Federal Councillor Cassis's published"
summary: >
  Researcher Eaton Zveare published on 2026-12-10 authorisation flaws in the visa, passport and immigration systems of Nigeria, Ethiopia, Fiji, Sri Lanka, Zambia and Ghana, all fixed according to him; a Swiss Federal Councillor's visa application was among those published. The State Secretariat for Security Policy analysed the case with BACS, informed the departments' information-security officers and made the Federal Councillor aware of possible fraud attempts.
discovered_at: "2026-12-12T04:28:40Z"
updated_at: null
event_date: "2026-12-10"
run_id: 2026-12-12T0356Z-intel
priority: notable
immediate_action: null
tags: [data-breach, vulnerabilities, auth-bypass, info-disclosure]
regions: [switzerland, africa, global]
sectors: [public-sector]
entities: [incident:immigration-systems-god-mode-at-the-border-2026-12]
techniques: [T1190]
affected_products: []
cves: []
sources:
  - url: "https://eaton-works.com/2026/12/10/god-mode-at-the-border/"
    publisher: "Eaton Works (Eaton Zveare)"
    date: "2026-12-10"
    role: primary
  - url: "https://www.20min.ch/story/weltweites-datenleck-visa-leck-sensible-daten-von-bundesrat-cassis-landen-im-netz-103683362"
    publisher: "20 Minuten"
    date: "2026-12-11"
    role: corroborating
  - url: "https://www.blick.ch/fr/monde/suisse-les-demandes-de-visa-dignazio-cassis-et-macron-fuitent/8ttb38l"
    publisher: "Blick (AFP)"
    date: "2026-12-11"
    role: corroborating
  - url: "https://www.nau.ch/politik/international/passdaten-von-politikern-und-promis-london-pruft-moegliches-leck-67214502"
    publisher: "Nau.ch (Keystone-SDA)"
    date: "2026-12-11"
    role: corroborating
  - url: "https://darkreading.com/vulnerabilities-threats/god-mode-flaws-wreak-border-control-havoc"
    publisher: "Dark Reading"
    date: "2026-11-24"
    role: corroborating
closed_sources: []
evidence: []
verification: multi-source
sourcing_note: "The researcher's disclosure is the primary for the flaws; the Swiss federal statements are from the State Secretariat for Security Policy as quoted by 20 Minuten. Zveare says the flaws are fixed and no threat is active."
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

Researcher Eaton Zveare published a disclosure on 2026-12-10 about the visa, passport and immigration systems of Nigeria, Ethiopia, Fiji, Sri Lanka, Zambia and Ghana; he says all the vulnerabilities are fixed and there is no active threat ([Eaton Works, 2026-12-10](https://eaton-works.com/2026/12/10/god-mode-at-the-border/)). Dark Reading, reporting his research, lists the flaw classes as broken object-level authorization, broken function-level authorization and missing authentication in the visa and entry APIs ([Dark Reading, 2026-11-24](https://darkreading.com/vulnerabilities-threats/god-mode-flaws-wreak-border-control-havoc)). Zveare reports full access to 830,000 passport applications in Nigeria's passport back office, with the ability to approve or deny them ([Eaton Works, 2026-12-10](https://eaton-works.com/2026/12/10/god-mode-at-the-border/)). The visa application of Federal Councillor and foreign minister Ignazio Cassis was among those published ([Blick (AFP), 2026-12-11](https://www.blick.ch/fr/monde/suisse-les-demandes-de-visa-dignazio-cassis-et-macron-fuitent/8ttb38l)). The State Secretariat for Security Policy told 20 Minuten that it analysed the incident with BACS, informed the departments' information-security officers and made Cassis aware of possible fraud attempts, and that its room for measures is limited because the flaws sit in foreign systems ([20 Minuten, 2026-12-11](https://www.20min.ch/story/weltweites-datenleck-visa-leck-sensible-daten-von-bundesrat-cassis-landen-im-netz-103683362)). Nigeria's immigration authority confirmed a security incident it calls a cyberattack that happened in 2025 during a maintenance phase ([Nau.ch (Keystone-SDA), 2026-12-11](https://www.nau.ch/politik/international/passdaten-von-politikern-und-promis-london-pruft-moegliches-leck-67214502)). According to Bayerischer Rundfunk, as relayed by 20 Minuten, the files contain numbers and expiry dates of diplomatic and service passports, planned entry and exit dates, mobile numbers and private home addresses ([20 Minuten, 2026-12-11](https://www.20min.ch/story/weltweites-datenleck-visa-leck-sensible-daten-von-bundesrat-cassis-landen-im-netz-103683362)).

**Exposure:** Federal, cantonal and communal officials who filed visa or passport applications through the systems where applications were exposed (Nigeria, Ethiopia, Fiji and Ghana; in Zambia the researcher reached the passport and traveller database, in Sri Lanka a deportation and readmission case system) ([Eaton Works, 2026-12-10](https://eaton-works.com/2026/12/10/god-mode-at-the-border/)), in particular on diplomatic or service passports ([20 Minuten, 2026-12-11](https://www.20min.ch/story/weltweites-datenleck-visa-leck-sensible-daten-von-bundesrat-cassis-landen-im-netz-103683362)). The applications Bayerischer Rundfunk saw parts of carry passport numbers, itineraries, phone numbers and home addresses; no page ties those fields to a single country.

**Detection:** No attacker telemetry applies on the Swiss side, since the data sat in foreign systems; the observable risk is fraud, such as pretext calls or tailored phishing that quotes a traveller's itinerary or phone number.

**Defender takeaway:** Treat the service-passport numbers, itineraries, mobile numbers and home addresses that official travellers submitted to the portals whose applications the researcher shows exposed (Nigeria, Ethiopia, Fiji, Ghana) as exposed, brief those staff on tailored fraud attempts as the State Secretariat did for Cassis, and have the department's information-security officer list who applied.

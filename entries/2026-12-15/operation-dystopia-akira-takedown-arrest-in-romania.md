---
schema: 1
kind: incident
title: "Operation Dystopia: Europol, Eurojust and the Swiss Attorney General's office disrupt part of Akira's infrastructure, one arrest in Romania on a Swiss warrant"
headline: "Operation Dystopia hits Akira: one arrest in Romania on a Swiss warrant, 300+ servers and domains seized or disrupted"
summary: >
  Authorities from 12 countries by Eurojust's count (13 in Europol's own list), coordinated by Eurojust and Europol, announced on 2026-12-14 an action day held on 2026-12-09 against the Akira ransomware group: one suspect arrested in Romania on a Swiss Office of the Attorney General warrant, more than 300 servers and domains seized or disrupted, and more than 750 servers imaged.
  The Swiss office counts more than 200 Swiss companies among Akira's victims, and Eurojust says victims are notified by their national authorities.
discovered_at: "2026-12-15T04:30:21Z"
updated_at: null
event_date: "2026-12-09"
run_id: 2026-12-15T0355Z-intel
priority: notable
immediate_action: null
tags: [ransomware, law-enforcement]
regions: [switzerland, europe, global]
sectors: [public-sector]
entities: ["actor:akira", "incident:operation-dystopia-akira-takedown-2026-12", "actor:m00nservice"]
techniques: [T1078, T1190, T1486, T1657]
affected_products: []
cves: []
sources:
  - url: "https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ"
    publisher: "Swiss Office of the Attorney General and fedpol"
    date: "2026-12-14"
    role: primary
  - url: "https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat"
    publisher: "Eurojust"
    date: "2026-12-14"
    role: primary
  - url: "https://www.europol.europa.eu/media-press/newsroom/news/ransomware-group-akira-targeted-in-global-operation"
    publisher: "Europol"
    date: "2026-12-14"
    role: primary
  - url: "https://databreaches.net/2026/12/14/international-operation-dystopia-hits-moonservice-ransomware-group-akiras-hosting-provider/"
    publisher: "DataBreaches.net (machine translation of the Dutch police release)"
    date: "2026-12-14"
    role: corroborating
  - url: "https://www.bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains/"
    publisher: "BleepingComputer"
    date: "2026-12-14"
    role: corroborating
  - url: "https://www.lemagit.fr/actualites/366655861/Ransomware-Akira-frappe-par-une-operation-judiciaire-internationale"
    publisher: "LeMagIT"
    date: "2026-12-14"
    role: corroborating
  - url: "https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-supports-europol-takedown-of-akira-ransomware-infrastructure"
    publisher: "Bitdefender"
    date: "2026-12-14"
    role: corroborating
  - url: "https://www.justice.gov/opa/pr/us-and-foreign-partners-disrupt-one-worlds-largest-ransomware-networks"
    publisher: "US Department of Justice"
    date: "2026-12-14"
    role: corroborating
closed_sources: []
evidence:
  - quote: "More than 200 Swiss companies have already fallen victim to this group."
    publisher: "Swiss Office of the Attorney General and fedpol"
    source_url: "https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ"
  - quote: "the Akira group tries to gain access to computer networks by using stolen login credentials or exploiting vulnerabilities in the networks"
    publisher: "Eurojust"
    source_url: "https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat"
  - quote: "Akira ransomware emerged around April 2023, but brands previously used to identify the organization in ransom notes to their victims include Conti, Karakurt, Royal, TommyLeaks, and SchoolBoys Ransomware."
    publisher: "US Department of Justice"
    source_url: "https://www.justice.gov/opa/pr/us-and-foreign-partners-disrupt-one-worlds-largest-ransomware-networks"
verification: multi-source
sourcing_note: "The Swiss Office of the Attorney General and Eurojust own the announcement and the US Department of Justice owns the US figures and the court-document history, the Dutch police account reaches it through a machine translation on DataBreaches.net, and the suspect's age comes from BleepingComputer relaying Romanian prosecutors. Europol's own release lists the 13 participating countries."
confidence: high
references: ["2026-08-17/akira-safe-mode-boot-edr-blinding-sonicwall-vpn", "2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions: []
updates:
  - at: "2026-12-17T04:44:39Z"
    run_id: 2026-12-17T0355Z-intel
    type: improvement
    summary: >
      The US Justice Department's release of 2026-12-14 adds the US figures for the same action (at least
      1,830 confirmed US attacks, and about USD 400 million paid by US victims according to the FBI) and
      says unsealed court documents trace Akira, which emerged around April 2023, to earlier ransom-note
      brands including Conti and Karakurt.
    fields: [evidence, sources, sourcing_note, body]
  - at: "2026-12-20T15:15:13Z"
    run_id: 2026-12-20T1406Z-audit
    type: improvement
    summary: >
      Europol's release of 2026-12-14 lists 13 participating countries, Singapore among them, where
      Eurojust counts 12.
    fields: [sources, sourcing_note, summary, body]
  - at: "2026-12-31T07:44:21Z"
    run_id: 2026-12-27T1406Z-audit
    type: improvement
    internal: true
    summary: >
      The Swiss release states the suspect's nationality, and Europol states the role.
    fields: [sourcing_note]
migrated_from: null
---

Eurojust reports that authorities from 12 countries, coordinated by Eurojust and Europol, took targeted action against Akira during a coordinated action day on 9 December: one suspect was arrested in Romania, more than 300 servers and domains used for Akira's operations were seized or disrupted, more than 750 servers were imaged, more than 600 abuse notifications were sent, more than EUR 3 million in cryptocurrency and fiat currency was seized and Germany sent more than 1,650 victim notifications ([Eurojust, 2026-12-14](https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat)). The Swiss Office of the Attorney General (OAG), which took part directly with fedpol, says the arrest rests on a warrant it issued: in October 2026 it extended its criminal proceeding, open since April 2024 after ransomware attacks on Swiss companies between May 2023 and October 2026, to an individual suspected of making extensive IT infrastructure available to the group ([Swiss OAG and fedpol, 2026-12-14](https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ)). The OAG says more than 200 Swiss companies have already fallen victim to the group ([Swiss OAG and fedpol, 2026-12-14](https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ)). The Dutch police say they took down the bulletproof hosting provider m00nservice, which Akira used, with searches at six data-centre locations in the Netherlands and 12 servers seized, and that more arrests cannot be ruled out ([DataBreaches.net, 2026-12-14](https://databreaches.net/2026/12/14/international-operation-dystopia-hits-moonservice-ransomware-group-akiras-hosting-provider/)). BleepingComputer, relaying Europol and Romanian prosecutors, reports that the arrested suspect is a 25-year-old Ukrainian national whom Europol describes as a bulletproof hosting provider for Akira and other cybercrime groups, and who allegedly joined Akira in August 2025 to build and maintain its technical infrastructure ([BleepingComputer, 2026-12-14](https://www.bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains/)).

Eurojust describes Akira as trying to gain access with stolen login credentials or by exploiting vulnerabilities in the networks, then stealing and encrypting files and demanding ransom by email, phone calls or pressure on employees, and counts more than 12,000 victims worldwide ([Eurojust, 2026-12-14](https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat)). LeMagIT reports that after the action Akira's "showcase" site still answered while its negotiation infrastructure and its stolen-data disclosure infrastructure were unavailable, the latter having shown instability before 9 December ([LeMagIT, 2026-12-14](https://www.lemagit.fr/actualites/366655861/Ransomware-Akira-frappe-par-une-operation-judiciaire-internationale)), whereas BleepingComputer says the group continues to operate and its data-leak extortion site remains online ([BleepingComputer, 2026-12-14](https://www.bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains/)). Bitdefender, one of the private partners, writes that Akira can set up new servers but investigators already have the evidence ([Bitdefender, 2026-12-14](https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-supports-europol-takedown-of-akira-ransomware-infrastructure)).

**Exposure:** organisations in Akira's victim set, which the OAG puts at more than 200 Swiss companies and which Eurojust says includes governmental organisations; victims are notified by their national authorities, and Eurojust notes that fewer than 20 percent of ransomware victims report the incident to authorities ([Swiss OAG and fedpol, 2026-12-14](https://www.admin.ch/en/newnsb/vnIhx6VzSTtZ); [Eurojust, 2026-12-14](https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat)).

**Detection:** authentication logs for valid accounts used from unfamiliar addresses and the patch state of network-facing systems cover the two access routes Eurojust names, stolen login credentials and exploited vulnerabilities ([Eurojust, 2026-12-14](https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat)).

**Defender takeaway:** if a national authority notifies your organisation as an Akira victim, start the compromise assessment on those two access routes at once; the action disrupts part of the group's infrastructure and does not end it, since Bitdefender notes Akira can set up new servers ([Eurojust, 2026-12-14](https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat); [Bitdefender, 2026-12-14](https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-supports-europol-takedown-of-akira-ransomware-infrastructure)).

## Improvement — 2026-12-17T04:44:39Z

The US Department of Justice's release of 2026-12-14, the US side of the same action, says Akira is believed responsible for at least 1,830 confirmed attacks in the United States, that the FBI estimated in December 2026 that US victims had paid roughly USD 400 million in ransom, and that the FBI warned more than 1,000 potential victims, allowing dozens to avoid encryption ([US Department of Justice, 2026-12-14](https://www.justice.gov/opa/pr/us-and-foreign-partners-disrupt-one-worlds-largest-ransomware-networks)). It adds that, according to unsealed court documents, Akira emerged around April 2023 and earlier ransom notes used the brands Conti, Karakurt, Royal, TommyLeaks and SchoolBoys. Documents in the case against a Karakurt negotiator describe a Russia-based group led by former Conti ransomware leaders, whose members included former Russian law enforcement officers ([US Department of Justice, 2026-12-14](https://www.justice.gov/opa/pr/us-and-foreign-partners-disrupt-one-worlds-largest-ransomware-networks)). The release names no Swiss victim or further arrest.

## Improvement — 2026-12-20T15:15:13Z

Europol's own release of 2026-12-14 lists 13 participating countries, Singapore among them, where Eurojust counts 12 ([Europol, 2026-12-14](https://www.europol.europa.eu/media-press/newsroom/news/ransomware-group-akira-targeted-in-global-operation)).

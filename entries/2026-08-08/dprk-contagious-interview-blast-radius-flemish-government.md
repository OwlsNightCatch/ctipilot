---
schema: 1
kind: incident
title: "Contagious Interview: a researcher inside the DPRK actors' servers counts 1,640 affected organisations, and a Flemish Government agency confirms a compromise"
headline: "22 months inside North Korean C2 servers: a victim count, and a Flemish Government agency that confirms a compromise"
summary: >
  Researcher Vangelis Stykas disclosed at Black Hat USA on 2026-08-05 that 22 months of access to North Korean
  actors' servers let him identify 1,640 impacted organisations across 57 countries, 700 to 800 of them with
  intrusions he calls "really damaging". Digitaal Vlaanderen, part of the Flemish Government in Belgium, confirmed
  to WIRED that Belgium's Centre for Cybersecurity notified it on 2026-03-03, that the affected workstation was
  isolated and potentially exposed credentials rotated. The dominant access route is the fake-job-interview lure.
  Stykas says seemingly compromised contractors widened the reach, a couple of them with access to up to 30
  companies.
discovered_at: "2026-08-08T04:57:00Z"
updated_at: null
event_date: "2026-08-05"
run_id: 2026-08-08T0409Z-intel
priority: high
immediate_action: null
tags: [nation-state, espionage, data-breach, phishing, supply-chain]
regions: [europe, global]
sectors: [public-sector, technology, finance, healthcare]
entities: [incident:nk-contagious-interview-flemish-government-2026-08, campaign:contagious-interview]
techniques: [T1566, T1204.002, T1199, T1078.004]
affected_products: []
cves: []
sources:
  - url: "https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/"
    publisher: "WIRED"
    date: "2026-08-05"
    role: primary
  - url: "https://databreaches.net/2026/08/07/boston-childrens-hospital-named-in-north-korean-hacking-operation/"
    publisher: "DataBreaches.net"
    date: "2026-08-07"
    role: corroborating
closed_sources: []
evidence:
  - quote: "1,640 companies across 57 countries"
    publisher: "WIRED"
  - quote: "We can confirm that we were notified of this incident on March 3, 2026 by the Centre for Cybersecurity Belgium (CCB), following the researcher’s disclosure,"
    publisher: "WIRED (spokesperson for the Flemish government)"
  - quote: "I have seen a couple of contractors that had access to up to 30 companies,"
    publisher: "WIRED (Vangelis Stykas)"
verification: single-source
sourcing_note: "The victim count and the detail on the actors rest on one researcher's access, reported by WIRED, which also carries the statements of the Flemish government and Japan's CERT. DataBreaches.net relays the report."
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "Enumerate which external contractors and their personally-managed devices currently hold developer keys or standing access to your systems, and scope each one by what a compromise of that single device would reach. The researcher saw a couple of contractors with access to up to 30 companies."
updates:
  - at: "2026-12-27T14:57:31Z"
    run_id: 2026-12-27T1406Z-audit
    type: correction
    summary: >
      The Flemish government does not say that a contractor's workstation was compromised, as the first
      version did.
    fields: [actions, body, headline, sourcing_note, summary, title, verification]
migrated_from: null
---

The interesting number in this disclosure is not the victim count. Researcher Vangelis Stykas told Black Hat USA on 2026-08-05 that nearly two years of maintained access to North Korean actors' servers — in some cases reaching the operators' own infected workstations — let him identify "1,640 companies across 57 countries" affected by the country's operations, with around 700 to 800 of them suffering intrusions he describes as "really damaging": company access, root access to servers, root access to AWS ([WIRED, 2026-08-05](https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/)).

The number that changes a defender's model is 30. For many of the impacted organisations, Stykas says, seemingly compromised external contractors — who often held developer keys or access to multiple systems — vastly increased the potential blast radius of a successful attack: "I have seen a couple of contractors that had access to up to 30 companies" ([WIRED, 2026-08-05](https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/)). The initial access is the long-documented one: developers lured with fake job offers at high salaries and asked to download a program as a coding test, which silently installs malware — the technique Microsoft tracks as the Contagious Interview campaign, running since as early as 2022 ([WIRED, 2026-08-05](https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/)).

Two European public bodies are named, Digitaal Vlaanderen and Italy's Supreme Judicial Council, and the Flemish one has confirmed. A spokesperson for the Flemish government told WIRED: "We can confirm that we were notified of this incident on March 3, 2026 by the Centre for Cybersecurity Belgium (CCB), following the researcher's disclosure," adding that the affected workstation was isolated, potentially exposed credentials and access were revoked and rotated, and that on its investigation the incident has been contained and remediated ([WIRED, 2026-08-05](https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/)). Japan's CERT says it confirmed the researcher's findings and worked with AEON Smart Technology on remediation ([WIRED, 2026-08-05](https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/)). Boston Children's Hospital, also named, says the incident involved a former contractor's personal device rather than its own systems ([DataBreaches.net, 2026-08-07](https://databreaches.net/2026/08/07/boston-childrens-hospital-named-in-north-korean-hacking-operation/)). Several other named organisations did not respond to WIRED. Stykas attributes broadly to North Korean operations and names no tracked cluster.

**Triage:** this campaign's initial access looks like ordinary developer behaviour by design — an engineer running an unfamiliar project as part of a hiring process is a developer running an unfamiliar project. The discriminator available in telemetry is not the execution itself but its provenance and timing: a build or interpreter chain originating from a freshly cloned repository or a downloaded archive that no ticket, project or repository in the organisation accounts for, on an endpoint belonging to someone who is not being onboarded to that work.

**Defender takeaway:** the Flemish statement speaks of one affected workstation and does not say whose it was. The agency learned of its own compromise from its national CERT relaying an outside researcher, five months before the public disclosure. Coinbase, by contrast, says its own controls flagged risks in a contractor's set-up before the researcher's tip ([WIRED, 2026-08-05](https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/)). For a public-sector estate the practical question is not "are our contractors trained against fake recruiters" but "what would one compromised contractor device reach".

## Correction — 2026-12-27T14:57:31Z

The Flemish government does not say that a contractor's workstation was compromised, as the first version did. Its statement names only "the affected workstation" and potentially exposed credentials that were revoked and rotated ([WIRED, 2026-08-05](https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/)). The contractor's personal device belongs to the case of Boston Children's Hospital. The advice to scope contractor access rests on the researcher's own remark about a couple of contractors with access to up to 30 companies, and an agency should count its employees' developer machines in the same review.

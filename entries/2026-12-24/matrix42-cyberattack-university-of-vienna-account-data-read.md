---
schema: 1
kind: incident
title: "Matrix42 cyberattack: University of Vienna account data read, vendor advises key rotation"
headline: "Matrix42 attack reached user data of a customer; the vendor advises changing passwords and keys"
summary: >
  The University of Vienna says an attack on Matrix42, a German endpoint and service management vendor, read
  e-mail addresses and account identifiers of its users from the vendor's sign-in service. Matrix42 separately
  confirmed the 13 December attack, said some of its e-mail with customers may be compromised and, as a precaution, advised
  changing passwords and regularly rotating keys used with its environment.
discovered_at: "2026-12-24T04:35:54Z"
updated_at: null
event_date: "2026-12-13"
run_id: 2026-12-24T0355Z-intel
priority: notable
immediate_action: null
tags: [data-breach, supply-chain]
regions: [dach, europe]
sectors: [public-sector, education]
entities: [incident:matrix42-cyberattack-2026-12]
techniques: [T1213.006]
affected_products: ["Matrix42"]
cves: []
sources:
  - url: "https://zid.univie.ac.at/it-security/e-mail/sicherheitsvorfall-matrix42"
    publisher: "University of Vienna, ZID"
    date: "2026-12-23"
    role: primary
  - url: "https://zid.univie.ac.at/artikel/sicherheitsvorfall-beim-externen-it-dienstleister-matrix42"
    publisher: "University of Vienna, ZID"
    date: "2026-12-23"
    role: primary
  - url: "https://borncity.com/blog/2026/12/16/cyberangriff-auf-it-dienstleister-matrix-42-dez-2026/"
    publisher: "BornCity"
    date: "2026-12-16"
    role: corroborating
  - url: "https://www.itreseller.ch/Artikel/87676/Jubilaeum_10_Jahre_Matrix42_Helvetia.html"
    publisher: "IT Reseller"
    date: "2018-10-04"
    role: corroborating
closed_sources: []
evidence:
  - quote: "In the course of a cyberattack, unauthorised persons also read personal data of users of the University of Vienna. (translated from German)"
    original: "Im Zuge eines Cyberangriffs wurden von Unbefugten auch personenbezogene Daten von Nutzer*innen der Universität Wien ausgelesen."
    publisher: "University of Vienna, ZID"
verification: multi-source
sourcing_note: >
  The vendor's own notice is only available as relayed by BornCity; no access method or actor is stated.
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
  - "Where Matrix42 products are in use, change the passwords and rotate the keys and other credentials used with the Matrix42 environment, as the vendor advises as a precaution."
updates: []
migrated_from: null
---

The University of Vienna, which obtains software ordering and deployment services (SAM portal, deployment system) from the vendor Matrix42, reports that a cyberattack on the vendor read personal data of its users from the vendor's sign-in service: mainly university e-mail addresses and technical account identifiers, for some accounts also first and last name and matriculation number, but no passwords and no e-mail content ([University of Vienna, 2026-12-23](https://zid.univie.ac.at/it-security/e-mail/sicherheitsvorfall-matrix42)). Matrix42 has closed the security gap and is investigating, and the university reported the incident to its data-protection authority ([University of Vienna, 2026-12-23](https://zid.univie.ac.at/artikel/sicherheitsvorfall-beim-externen-it-dienstleister-matrix42)). Matrix42 had confirmed the 13 December attack on some of its internal systems, said part of its e-mail traffic with a subset of customers may have been compromised, has so far found no sign that notified customers' Matrix42 environments were accessed, and as a precaution advised changing all passwords and regularly rotating keys and other credentials used with the environment ([BornCity, 2026-12-16](https://borncity.com/blog/2026/12/16/cyberangriff-auf-it-dienstleister-matrix-42-dez-2026/), relaying the vendor's notice). A 2018 trade article lists the cantons of Aargau and Zug and Gemeindeverband ICT among Matrix42's Swiss customers ([IT Reseller, 2018-10-04](https://www.itreseller.ch/Artikel/87676/Jubilaeum_10_Jahre_Matrix42_Helvetia.html)); no source says any of them is affected.

**Exposure:** organisations running Matrix42 products (Empirum, service management) ([BornCity, 2026-12-16](https://borncity.com/blog/2026/12/16/cyberangriff-auf-it-dienstleister-matrix-42-dez-2026/)) or exchanging credentials with the vendor, above all those told their correspondence may be compromised.

**Detection:** phishing that uses the read account data to ask users to sign in on linked pages ([University of Vienna, 2026-12-23](https://zid.univie.ac.at/it-security/e-mail/sicherheitsvorfall-matrix42)), phishing that cites real Matrix42 correspondence, part of which the vendor says may have been compromised ([BornCity, 2026-12-16](https://borncity.com/blog/2026/12/16/cyberangriff-auf-it-dienstleister-matrix-42-dez-2026/)), and sign-ins from unfamiliar sources with accounts and keys shared with Matrix42.

**Defender takeaway:** rotate what the vendor names now and watch for targeted phishing; no password reset is needed for the university accounts, whose passwords the university says were not read, unless one was entered on a suspicious page ([University of Vienna, 2026-12-23](https://zid.univie.ac.at/it-security/e-mail/sicherheitsvorfall-matrix42)).

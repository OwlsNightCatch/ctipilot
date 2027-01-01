---
schema: 1
kind: incident
title: "France: tax administration takes all internet-facing applications offline as a wave of attacks hits state sites"
headline: "French tax office takes internet-facing applications offline until 4 January amid attacks on state sites"
summary: >
  France's tax administration has suspended all its internet-exposed applications until 4 January amid attacks on state
  sites. The Paris prosecutor suspects one actor behind four of them, and no entry route is confirmed.
discovered_at: "2027-01-01T04:38:00Z"
updated_at: null
event_date: "2026-12-31"
run_id: 2027-01-01T0355Z-intel
priority: notable
immediate_action: null
tags: [data-breach]
regions: [europe]
sectors: [public-sector]
entities: ["incident:france-government-cyberattack-wave-2026-12", "actor:0xruby"]
techniques: [T1213.006]
affected_products: []
cves: []
sources:
  - url: "https://www.impots.gouv.fr/actualite/indisponibilite-des-portails-de-la-dgfip-et-du-site-impotsgouvfr-du-31-decembre-2026-au-4"
    publisher: "DGFiP"
    date: "2026-12-31"
    role: primary
  - url: "https://www.ouest-france.fr/societe/cyberattaque/le-site-de-traitement-des-permis-de-conduire-suspendu-par-prevention-apres-une-suspicion-de-cyberattaque-5c1893c0-04f3-11f2-9efb-48a3d252f214"
    publisher: "Ouest-France"
    date: "2026-12-31"
    role: corroborating
  - url: "https://www.cnews.fr/vie-numerique/2026-12-31/un-meme-acteur-malveillant-serait-derriere-les-cyberattaques-de-parcoursup"
    publisher: "CNEWS with AFP"
    date: "2026-12-31"
    role: corroborating
  - url: "https://www.it-connect.fr/parcoursup-piratage-site-information-decembre-2026/"
    publisher: "IT-Connect"
    date: "2026-12-31"
    role: corroborating
closed_sources: []
evidence:
  - quote: "DGFiP has decided, as a precaution, to temporarily suspend access to its internet-exposed applications (translated from French)"
    original: "la DGFiP a décidé, par précaution, de suspendre temporairement l’accès à ses applications exposées sur Internet"
    publisher: "DGFiP"
    source_url: "https://www.impots.gouv.fr/actualite/indisponibilite-des-portails-de-la-dgfip-et-du-site-impotsgouvfr-du-31-decembre-2026-au-4"
  - quote: "The Paris prosecutor's office suspects a \"single malicious actor\" behind the recent cyberattacks that targeted the websites of the National Assembly, driving licences (ANTS) and also Parcoursup (translated from French)"
    original: "Le parquet de Paris soupçonne un «même acteur malveillant» à l'origine des récentes cyberattaques ayant visé les sites de l'Assemblée nationale, des permis de conduire (ANTS) ou encore de Parcoursup."
    publisher: "CNEWS with AFP"
    source_url: "https://www.cnews.fr/vie-numerique/2026-12-31/un-meme-acteur-malveillant-serait-derriere-les-cyberattaques-de-parcoursup"
verification: multi-source
sourcing_note: null
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 1
surface_hit: false
actions: []
updates: []
migrated_from: null
---

France's tax administration (DGFiP) says that, as a precaution amid a surge of attacks on public and private sites, it has suspended access to all its internet-exposed applications, including those offered to partners, until the morning of 4 January ([DGFiP, 2026-12-31](https://www.impots.gouv.fr/actualite/indisponibilite-des-portails-de-la-dgfip-et-du-site-impotsgouvfr-du-31-decembre-2026-au-4)). Interior Minister Laurent Nuñez confirmed an intrusion into the France Titres system that handles driving-licence applications, which was suspended at once, and said no data were taken. The leak-alert site FrenchBreaches reports a hacker's unverified claim to 120.4 million rows from the licence system and 70,000 identity-card and passport scans ([Ouest-France, 2026-12-31](https://www.ouest-france.fr/societe/cyberattaque/le-site-de-traitement-des-permis-de-conduire-suspendu-par-prevention-apres-une-suspicion-de-cyberattaque-5c1893c0-04f3-11f2-9efb-48a3d252f214)).

The Paris prosecutor has put the attacks on the National Assembly, the cadastre, ANTS (France Titres) and Parcoursup into one investigation and suspects a single actor; the suspect "0xRuby" had claimed, among others, the Assembly and cadastre attacks. Prime Minister Lecornu warned of a wave of unprecedented scale and said AI tools let attacks be industrialised ([CNEWS with AFP, 2026-12-31](https://www.cnews.fr/vie-numerique/2026-12-31/un-meme-acteur-malveillant-serait-derriere-les-cyberattaques-de-parcoursup)). The file 0xRuby published from the Parcoursup information site is a copy of its Drupal database with 66 site administrator accounts, including accounts of regional health agencies, and a Cloudflare API token ([IT-Connect, 2026-12-31](https://www.it-connect.fr/parcoursup-piratage-site-information-decembre-2026/)).

**Defender takeaway:** for Swiss administrations running similar public sites: after a CMS compromise, treat the CDN API tokens and partner administrator accounts stored in its database as exposed and rotate them.

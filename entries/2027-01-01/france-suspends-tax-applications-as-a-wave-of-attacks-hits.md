---
schema: 1
kind: incident
title: "France: state sites taken offline and data compromised at the identity-document agency as attack wave widens"
headline: "France confirms data compromise at identity agency and closes Interior Ministry public sites for three days"
summary: >
  France confirms a personal-data compromise at its identity-document agency and is closing all Interior Ministry
  public websites for three days. Tax applications stay suspended until 4 January. The Paris prosecutor suspects one
  actor behind four attacks; no entry route is confirmed.
discovered_at: "2027-01-01T04:38:00Z"
updated_at: "2027-01-02T04:30:55Z"
event_date: "2026-12-31"
run_id: 2027-01-01T0355Z-intel
priority: notable
immediate_action: null
tags: [data-breach]
regions: [europe]
sectors: [public-sector]
entities: ["incident:france-government-cyberattack-wave-2026-12", "actor:0xruby"]
techniques: [T1213.006, T1491.002]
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
  - url: "https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html"
    publisher: "Franceinfo"
    date: "2026-12-31"
    role: primary
  - url: "https://www.france24.com/fr/france/20261231-sites-suspendus-donn%C3%A9es-vol%C3%A9es-les-services-publics-sous-une-vague-de-cyberattaques"
    publisher: "France 24"
    date: "2026-12-31"
    role: corroborating
  - url: "https://frenchbreaches.com/alertes/bourges-cyberattaque-site-mairie-laurent-nunez-myc4h9nmkr9ijcdclch"
    publisher: "FrenchBreaches"
    date: "2026-12-31"
    role: corroborating
  - url: "https://www.lefigaro.fr/secteur/high-tech/un-pirate-revendique-une-vaste-cyberattaque-contre-le-ministere-du-logement-et-de-la-ville-20270101"
    publisher: "Le Figaro"
    date: "2027-01-01"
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
  - quote: "A data compromise was established late in the morning (translated from French)"
    original: "Une compromission de données a été caractérisée en fin de matinée"
    publisher: "Franceinfo"
    source_url: "https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html"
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
updates:
  - at: "2027-01-02T04:30:55Z"
    run_id: 2027-01-02T0355Z-intel
    type: update
    summary: >
      The Interior Ministry established on 31 December that data at France Titres had been compromised and
      that personal data may have been stolen, and is closing all its public websites for three days. ANSSI was
      asked to reassess electronic voting, the Bourges website was defaced in 0xRuby's name, and a hacker claims
      about 13.3 million Housing Ministry profiles.
    fields: [body, evidence, headline, sources, summary, techniques, title]
migrated_from: null
---

France's tax administration (DGFiP) says that, as a precaution amid a surge of attacks on public and private sites, it has suspended access to all its internet-exposed applications, including those offered to partners, until the morning of 4 January ([DGFiP, 2026-12-31](https://www.impots.gouv.fr/actualite/indisponibilite-des-portails-de-la-dgfip-et-du-site-impotsgouvfr-du-31-decembre-2026-au-4)). Interior Minister Laurent Nuñez confirmed an intrusion into the France Titres system that handles driving-licence applications, which was suspended at once. The leak-alert site FrenchBreaches reports a hacker's unverified claim to 120.4 million rows from the licence system and 70,000 identity-card and passport scans ([Ouest-France, 2026-12-31](https://www.ouest-france.fr/societe/cyberattaque/le-site-de-traitement-des-permis-de-conduire-suspendu-par-prevention-apres-une-suspicion-de-cyberattaque-5c1893c0-04f3-11f2-9efb-48a3d252f214)). The ministry established a data compromise late in the morning of 31 December, says personal data may have been stolen, and is closing all its public websites for three days ([Franceinfo, 2026-12-31](https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html)).

The Paris prosecutor has put the attacks on the National Assembly, the cadastre, ANTS (France Titres) and Parcoursup into one investigation and suspects a single actor; the suspect "0xRuby" had claimed, among others, the Assembly and cadastre attacks. Prime Minister Lecornu warned of a wave of unprecedented scale and said AI tools let attacks be industrialised ([CNEWS with AFP, 2026-12-31](https://www.cnews.fr/vie-numerique/2026-12-31/un-meme-acteur-malveillant-serait-derriere-les-cyberattaques-de-parcoursup)). The file 0xRuby published from the Parcoursup information site is a copy of its Drupal database with 66 site administrator accounts, including accounts of regional health agencies, and a Cloudflare API token ([IT-Connect, 2026-12-31](https://www.it-connect.fr/parcoursup-piratage-site-information-decembre-2026/)).

**Defender takeaway:** for Swiss administrations running similar public sites: after a CMS compromise, treat the CDN API tokens and partner administrator accounts stored in its database as exposed and rotate them.

## Update — 2027-01-02T04:30:55Z

The Interior Ministry established on 31 December that data at France Titres had been compromised and that personal data may have been stolen, and is closing all its public websites for three days ([Franceinfo, 2026-12-31](https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html)). Franceinfo says it confirmed several people's identities in the attacker's published sample of identity-card and passport copies ([Franceinfo, 2026-12-31](https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html)). The Prime Minister asked ANSSI to reassess electronic voting ([France 24, 2026-12-31](https://www.france24.com/fr/france/20261231-sites-suspendus-donn%C3%A9es-vol%C3%A9es-les-services-publics-sous-une-vague-de-cyberattaques)). The Bourges city website was defaced in 0xRuby's name, with no theft of residents' data confirmed ([FrenchBreaches, 2026-12-31](https://frenchbreaches.com/alertes/bourges-cyberattaque-site-mairie-laurent-nunez-myc4h9nmkr9ijcdclch)). A hacker claims about 13.3 million profiles from Housing Ministry applications; the ministry had not responded ([Le Figaro, 2027-01-01](https://www.lefigaro.fr/secteur/high-tech/un-pirate-revendique-une-vaste-cyberattaque-contre-le-ministere-du-logement-et-de-la-ville-20270101)).

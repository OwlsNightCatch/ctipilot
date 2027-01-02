# review entries/2027-01-01/france-suspends-tax-applications-as-a-wave-of-attacks-hits.md against 4e010b28e2d99ffe84b37d56b59bb91a444a8f77 for 2027-01-02T0355Z-intel: current state and every change whole; collapsed: sources 4/8, evidence 2/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "France: state sites taken offline and data compromised at the identity-document agency as attack wave widens"
    5  headline: "France confirms data compromise at identity agency and closes Interior Ministry public sites for three days"
    6  summary: >
    7    France confirms a personal-data compromise at its identity-document agency and is closing all Interior Ministry
    8    public websites for three days. Tax applications stay suspended until 4 January. The Paris prosecutor suspects one
    9    actor behind four attacks; no entry route is confirmed.
   10  discovered_at: "2027-01-01T04:38:00Z"
   11  updated_at: "2027-01-02T04:30:55Z"
   12  event_date: "2026-12-31"
   13  run_id: 2027-01-01T0355Z-intel
   14  priority: notable
   15  immediate_action: null
   16  tags: [data-breach]
   17  regions: [europe]
   18  sectors: [public-sector]
   19  entities: ["incident:france-government-cyberattack-wave-2026-12", "actor:0xruby"]
   20  techniques: [T1213.006, T1491.002]
   21  affected_products: []
   22  cves: []
   23  sources:
        … 4 sources record(s) unchanged since 4e010b28e2d99ffe84b37d56b59bb91a444a8f77, lines 24-39
   40    - url: "https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html"
   41      publisher: "Franceinfo"
   42      date: "2026-12-31"
   43      role: primary
   44    - url: "https://www.france24.com/fr/france/20261231-sites-suspendus-donn%C3%A9es-vol%C3%A9es-les-services-publics-sous-une-vague-de-cyberattaques"
   45      publisher: "France 24"
   46      date: "2026-12-31"
   47      role: corroborating
   48    - url: "https://frenchbreaches.com/alertes/bourges-cyberattaque-site-mairie-laurent-nunez-myc4h9nmkr9ijcdclch"
   49      publisher: "FrenchBreaches"
   50      date: "2026-12-31"
   51      role: corroborating
   52    - url: "https://www.lefigaro.fr/secteur/high-tech/un-pirate-revendique-une-vaste-cyberattaque-contre-le-ministere-du-logement-et-de-la-ville-20270101"
   53      publisher: "Le Figaro"
   54      date: "2027-01-01"
   55      role: corroborating
   56  closed_sources: []
   57  evidence:
        … 2 evidence record(s) unchanged since 4e010b28e2d99ffe84b37d56b59bb91a444a8f77, lines 58-65
   66    - quote: "A data compromise was established late in the morning (translated from French)"
   67      original: "Une compromission de données a été caractérisée en fin de matinée"
   68      publisher: "Franceinfo"
   69      source_url: "https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html"
   70  verification: multi-source
   71  sourcing_note: null
   72  confidence: high
   73  references: []
   74  deep_dive: false
   75  deep_dive_category: null
   76  org_triage: null
   77  classification:
   78    reliability: B
   79    credibility: 1
   80  surface_hit: false
   81  actions: []
   82  updates:
   83    - at: "2027-01-02T04:30:55Z"
   84      run_id: 2027-01-02T0355Z-intel
   85      type: update
   86      summary: >
   87        The Interior Ministry established on 31 December that data at France Titres had been compromised and
   88        that personal data may have been stolen, and is closing all its public websites for three days. ANSSI was
   89        asked to reassess electronic voting, the Bourges website was defaced in 0xRuby's name, and a hacker claims
   90        about 13.3 million Housing Ministry profiles.
   91      fields: [body, evidence, headline, sources, summary, techniques, title]
   92  migrated_from: null
   93  ---
   94  
   95  France's tax administration (DGFiP) says that, as a precaution amid a surge of attacks on public and private sites, it has suspended access to all its internet-exposed applications, including those offered to partners, until the morning of 4 January ([DGFiP, 2026-12-31](https://www.impots.gouv.fr/actualite/indisponibilite-des-portails-de-la-dgfip-et-du-site-impotsgouvfr-du-31-decembre-2026-au-4)). Interior Minister Laurent Nuñez confirmed an intrusion into the France Titres system that handles driving-licence applications, which was suspended at once. The leak-alert site FrenchBreaches reports a hacker's unverified claim to 120.4 million rows from the licence system and 70,000 identity-card and passport scans ([Ouest-France, 2026-12-31](https://www.ouest-france.fr/societe/cyberattaque/le-site-de-traitement-des-permis-de-conduire-suspendu-par-prevention-apres-une-suspicion-de-cyberattaque-5c1893c0-04f3-11f2-9efb-48a3d252f214)). The ministry established a data compromise late in the morning of 31 December, says personal data may have been stolen, and is closing all its public websites for three days ([Franceinfo, 2026-12-31](https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html)).
   96  
   97  The Paris prosecutor has put the attacks on the National Assembly, the cadastre, ANTS (France Titres) and Parcoursup into one investigation and suspects a single actor; the suspect "0xRuby" had claimed, among others, the Assembly and cadastre attacks. Prime Minister Lecornu warned of a wave of unprecedented scale and said AI tools let attacks be industrialised ([CNEWS with AFP, 2026-12-31](https://www.cnews.fr/vie-numerique/2026-12-31/un-meme-acteur-malveillant-serait-derriere-les-cyberattaques-de-parcoursup)). The file 0xRuby published from the Parcoursup information site is a copy of its Drupal database with 66 site administrator accounts, including accounts of regional health agencies, and a Cloudflare API token ([IT-Connect, 2026-12-31](https://www.it-connect.fr/parcoursup-piratage-site-information-decembre-2026/)).
   98  
   99  **Defender takeaway:** for Swiss administrations running similar public sites: after a CMS compromise, treat the CDN API tokens and partner administrator accounts stored in its database as exposed and rotate them.
  100  
  101  ## Update — 2027-01-02T04:30:55Z
  102  
  103  The Interior Ministry established on 31 December that data at France Titres had been compromised and that personal data may have been stolen, and is closing all its public websites for three days ([Franceinfo, 2026-12-31](https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html)). Franceinfo says it confirmed several people's identities in the attacker's published sample of identity-card and passport copies ([Franceinfo, 2026-12-31](https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html)). The Prime Minister asked ANSSI to reassess electronic voting ([France 24, 2026-12-31](https://www.france24.com/fr/france/20261231-sites-suspendus-donn%C3%A9es-vol%C3%A9es-les-services-publics-sous-une-vague-de-cyberattaques)). The Bourges city website was defaced in 0xRuby's name, with no theft of residents' data confirmed ([FrenchBreaches, 2026-12-31](https://frenchbreaches.com/alertes/bourges-cyberattaque-site-mairie-laurent-nunez-myc4h9nmkr9ijcdclch)). A hacker claims about 13.3 million profiles from Housing Ministry applications; the ministry had not responded ([Le Figaro, 2027-01-01](https://www.lefigaro.fr/secteur/high-tech/un-pirate-revendique-une-vaste-cyberattaque-contre-le-ministere-du-logement-et-de-la-ville-20270101)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 4e010b28e2d99ffe84b37d56b59bb91a444a8f77: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: incident
title: "France: [-tax administration takes all internet-facing applications-]{+state sites taken+} offline {+and data compromised at the identity-document agency+} as [-a-]{+attack+} wave [-of attacks hits state sites"-]{+widens"+}
headline: [-"French tax office takes internet-facing applications offline until 4 January amid attacks on state sites"-]{+"France confirms data compromise at identity agency and closes Interior Ministry public sites for three days"+}
@@ -7,2 +7,3 @@ summary: >
  [-France's tax administration has suspended all-]{+France confirms a personal-data compromise at+} its [-internet-exposed-]{+identity-document agency and is closing all Interior Ministry+}
{+  public websites for three days. Tax+} applications {+stay suspended+} until 4 [-January amid attacks on state-]
[-  sites.-]{+January.+} The Paris prosecutor suspects one
  actor behind four [-of them, and-]{+attacks;+} no entry route is confirmed.
@@ -10 +11 @@ discovered_at: "2027-01-01T04:38:00Z"
updated_at: [-null-]{+"2027-01-02T04:30:55Z"+}
@@ -19 +20 @@ entities: ["incident:france-government-cyberattack-wave-2026-12", "actor:0xruby"
techniques: [-[T1213.006]-]{+[T1213.006, T1491.002]+}
@@ -38,0 +40,16 @@ sources:
  {+- url: "https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html"+}
{+    publisher: "Franceinfo"+}
{+    date: "2026-12-31"+}
{+    role: primary+}
{+  - url: "https://www.france24.com/fr/france/20261231-sites-suspendus-donn%C3%A9es-vol%C3%A9es-les-services-publics-sous-une-vague-de-cyberattaques"+}
{+    publisher: "France 24"+}
{+    date: "2026-12-31"+}
{+    role: corroborating+}
{+  - url: "https://frenchbreaches.com/alertes/bourges-cyberattaque-site-mairie-laurent-nunez-myc4h9nmkr9ijcdclch"+}
{+    publisher: "FrenchBreaches"+}
{+    date: "2026-12-31"+}
{+    role: corroborating+}
{+  - url: "https://www.lefigaro.fr/secteur/high-tech/un-pirate-revendique-une-vaste-cyberattaque-contre-le-ministere-du-logement-et-de-la-ville-20270101"+}
{+    publisher: "Le Figaro"+}
{+    date: "2027-01-01"+}
{+    role: corroborating+}
@@ -48,0 +66,4 @@ evidence:
  {+- quote: "A data compromise was established late in the morning (translated from French)"+}
{+    original: "Une compromission de données a été caractérisée en fin de matinée"+}
{+    publisher: "Franceinfo"+}
{+    source_url: "https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html"+}
@@ -61 +82,10 @@ actions: []
updates:
  [-[]-]{+- at: "2027-01-02T04:30:55Z"+}
{+    run_id: 2027-01-02T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      The Interior Ministry established on 31 December that data at France Titres had been compromised and+}
{+      that personal data may have been stolen, and is closing all its public websites for three days. ANSSI was+}
{+      asked to reassess electronic voting, the Bourges website was defaced in 0xRuby's name, and a hacker claims+}
{+      about 13.3 million Housing Ministry profiles.+}
{+    fields: [body, evidence, headline, sources, summary, techniques, title]+}
@@ -65 +95 @@ migrated_from: null
… Titres system that handles driving-licence applications, which was suspended at [-once, and said no data were taken.-]{+once.+} The leak-alert site FrenchBreaches reports a hacker's unverified claim to … licence system and 70,000 identity-card and passport scans ([Ouest-France, 2026-12-31](https://www.ouest-france.fr/societe/cyberattaque/le-site-de-traitement-des-permis-de-conduire-suspendu-par-prevention-apres-une-suspicion-de-cyberattaque-5c1893c0-04f3-11f2-9efb-48a3d252f214)). {+The ministry established a data compromise late in the morning of 31 December, says personal data may have been stolen, and is closing all its public websites for three days ([Franceinfo, 2026-12-31](https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-ministere-de-l-interieur-confirme-que-des-donnees-a-caractere-personnel-ont-pu-etre-derobees-apres-la-cyberattaque-de-france-titres_8351525.html)).+}
@@ -69,0 +100,4 @@ The Paris prosecutor has put the attacks on the National Assembly, the cadastre,

{+## Update — 2027-01-02T04:30:55Z+}

{+The Interior Ministry established on 31 December that data at France Titres … (103 words, whole in the current state above) … from Housing Ministry applications; the ministry had not responded ([Le Figaro, 2027-01-01](https://www.lefigaro.fr/secteur/high-tech/un-pirate-revendique-une-vaste-cyberattaque-contre-le-ministere-du-logement-et-de-la-ville-20270101)).+}

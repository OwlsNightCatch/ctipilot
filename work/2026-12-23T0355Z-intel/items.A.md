# S2#3
title: 'Czech Republic: NÚKIB director dismissed after the Interior Ministry attack; the ministry says an intruder
  held its network for at least 17 months with only three months of logs, and the infrastructure stayed in use'
sources:
- url: https://www.lupa.cz/aktuality/vlada-odvolala-sefa-nukibu-lukase-kintra/
  publisher: Lupa.cz (relaying Seznam Zpravy)
  date: '2026-12-21'
  role: primary
- url: https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/
  publisher: Lupa.cz (deputy minister Klucka press conference)
  date: '2026-12-14'
  role: primary
- url: https://www.seznamzpravy.cz/clanek/domaci-politika-negativni-zpetnou-vazbu-mi-osobne-nikdo-nedal-rika-odvolany-sef-nukib-323630
  publisher: Seznam Zpravy (interview with the dismissed director)
  date: '2026-12-22'
  role: corroborating
- url: https://www.ceskenoviny.cz/zpravy/kyberutok-na-vnitro-nebyl-podle-babise-hlavnim-duvodem-odvolani-kintra/2918793
  publisher: Ceske noviny (CTK)
  date: '2026-12-22'
  role: corroborating
discovery_trace: 'first seen at: lupa-cz (listing sweep), URL https://www.lupa.cz/aktuality/ -> lupa article https://www.lupa.cz/aktuality/vlada-odvolala-sefa-nukibu-lukase-kintra/
  -> linked background https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/
  ; corroboration: news-search (CZ) -> Seznam Zpravy, Ceske noviny'
summary: 'The Czech government dismissed NÚKIB director Lukáš Kintr on 2026-12-21; deputy Tomáš Krejčí leads the
  office meanwhile (ČTK). Prime Minister Babiš told Deník.cz that the Interior Ministry attack was not the main
  reason and that NÚKIB had not used its powers over ministries (ČTK); Kintr says he warned both the current and
  former interior ministers that the ministry''s internal networks were insufficiently separated (ČTK), and the
  government plans 60 new NÚKIB experts and 300 million CZK. At a press conference the deputy interior minister
  Klučka had said (reported 2026-12-14) that the intrusion began in October 2023 and ran undetected until February
  2025, confirmed in June 2025; the ministry held only three months of logs, leaving at least 14 months of attacker
  activity unreconstructable; it removed infected administrator accounts, changed all administrator passwords and
  kept using the potentially compromised infrastructure. He said there are indications the current attack is linked:
  it came through a trade union''s application on a virtual server placed inside Czech Police infrastructure and
  exposed to the public internet, using an account with a password set in 2014, last active in August 2025, and
  the investigation had found no sign of AI agents. For defenders: keep authentication and network logs well beyond
  three months, treat a confirmed long-dwell intrusion as requiring rebuild and segmentation rather than password
  rotation alone (analyst reading of the reported facts), and inventory third-party applications hosted inside administration
  networks.

  '
claims:
- text: Czech government dismissed the NÚKIB director on 21 December
  kind: fact
  owner: Seznam Zpravy
  source_url: https://www.seznamzpravy.cz/clanek/domaci-politika-negativni-zpetnou-vazbu-mi-osobne-nikdo-nedal-rika-odvolany-sef-nukib-323630
  passage: Premiér Andrej Babiš (ANO) v pondělí odvolal ředitele Národního úřadu pro kybernetickou a informační
    bezpečnost (NÚKIB) Lukáše Kintra.
- text: Deputy Tomáš Krejčí leads NÚKIB
  kind: fact
  owner: CTK
  source_url: https://www.ceskenoviny.cz/zpravy/kyberutok-na-vnitro-nebyl-podle-babise-hlavnim-duvodem-odvolani-kintra/2918793
  passage: Úřad nyní vede dosavadní náměstek Tomáš Krejčí
- text: Kintr says he warned current and former ministers that internal networks were insufficiently separated
  kind: claim
  owner: Lukas Kintr (CTK)
  source_url: https://www.ceskenoviny.cz/zpravy/kyberutok-na-vnitro-nebyl-podle-babise-hlavnim-duvodem-odvolani-kintra/2918793
  passage: že upozorňoval na nedostatečně oddělené vnitřní sítě ministerstva vnitra současného i minulého ministra
- text: NÚKIB is to hire 60 experts and receive 300 million crowns
  kind: claim
  owner: CTK
  source_url: https://www.ceskenoviny.cz/zpravy/kyberutok-na-vnitro-nebyl-podle-babise-hlavnim-duvodem-odvolani-kintra/2918793
  passage: Úřad by měl nabrat 60 nových expertů a dostane na to 300 milionů korun.
- text: Intrusion began October 2023 and ran undetected until February 2025
  kind: claim
  owner: Deputy minister Klucka
  source_url: https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/
  passage: Útok započal podle dostupných informací v říjnu roku 2023 a do února 2025 se tento útočník v infrastruktuře
    ministerstva vnitra pohyboval, aniž by byl zjištěn
- text: Only three months of logs existed, leaving at least 14 months with no data
  kind: claim
  owner: Deputy minister Klucka
  source_url: https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/
  passage: Logy mělo ministerstvo v té době pouze za tři měsíce. To znamená, že vzniká minimálně 14 měsíců pohybu
    útočníka v infrastruktuře ministerstva vnitra
- text: Ministry kept using the potentially compromised infrastructure
  kind: claim
  owner: Lupa.cz citing Klucka
  source_url: https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/
  passage: rozhodlo, že bude potenciálně kompromitovanou infrastrukturu dál používat
- text: Remediation then was removing infected admin accounts and changing all admin passwords
  kind: claim
  owner: Deputy minister Klucka
  source_url: https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/
  passage: odstranění infikovaných administrátorských účtů a současně změna hesel všech administrátorských účtů
    v infrastruktuře
- text: Current attack came through a trade union application on a virtual server inside Police infrastructure and
    exposed to the internet
  kind: claim
  owner: Deputy minister Klucka
  source_url: https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/
  passage: Útok probíhal přes aplikaci odborového svazu, na virtuálním serveru, tedy subjektu zcela mimo rezort
    ministerstva vnitra, která ale byla umístěna do infrastruktury Policie ČR a byla připojena do veřejného internetu
- text: Account used had a password created in 2014
  kind: claim
  owner: Deputy minister Klucka
  source_url: https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/
  passage: Využit byl účet, který měl heslo vytvořené v roce 2014, a to heslo tam bylo až do útoku
- text: Investigation found no traces of AI agents so far
  kind: claim
  owner: Lupa.cz citing Klucka
  source_url: https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/
  passage: Vyšetřování podle něj zatím nenašlo stopy využití AI agentů.
evidence:
- quote: Logy mělo ministerstvo v té době pouze za tři měsíce.
  attribution: Deputy Interior Minister Klucka (via Lupa.cz)
  source_url: https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/
- quote: Využit byl účet, který měl heslo vytvořené v roce 2014, a to heslo tam bylo až do útoku
  attribution: Deputy Interior Minister Klucka (via Lupa.cz)
  source_url: https://www.lupa.cz/aktuality/kyberutocnik-byl-v-siti-ministerstva-vnitra-17-mesicu-o-vetsine-jeho-pusobeni-nema-urad-data/
region_nexus: Czech Republic (peer central-European interior ministry); transferable to any administration network
primary_sector_nexus: direct
sector: public-sector
cves: []
techniques:
- T1078
- T1199
affected_products: []
entity_keys:
- incident:czech-interior-ministry-cyberattack-2026-12
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: update-of:2026-12-12/czech-interior-ministry-shuts-down-its-network-after
extended_notes: 'correction: the entry says (from a CTK paraphrase) "the address of the account from which the attack
  was activated dates from 2014"; Lupa''s direct quote of Klucka says the account had a PASSWORD created in 2014
  ("Využit byl účet, který měl heslo vytvořené v roce 2014"), and that an account was used. The entry also says
  the sources do not say whether a flaw or valid credentials were used; this quote states an account was used (not
  how the password was obtained). The 2026-12-14 Lupa article is older than the window and was not in the entry;
  the 2026-12-21 dismissal is the fresh development that makes it current.

  '

# S2#1
title: Basel-Stadt, Basel-Landschaft and the University of Basel restrict foreign and external access to their online
  services over the holidays, both cantons citing the BACS warning about AI-agent attacks
sources:
- url: https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein
  publisher: Kanton Basel-Stadt (Regierungsrat)
  date: '2026-12-22'
  role: primary
- url: https://www.baselland.ch/politik-und-behorden/direktionen/finanz-und-kirchendirektion/praeventive-massnahmen-it-infrastruktur
  publisher: Kanton Basel-Landschaft (page prints no publication date; 2026-12-18 is the stated start of the restriction)
  date: '2026-12-18'
  role: primary
- url: https://www.swissinfo.ch/ger/kanton-basel-stadt-und-universit%c3%a4t-basel-beschr%c3%a4nken-online-zugriff/92582974
  publisher: SWI swissinfo.ch (Keystone-SDA)
  date: '2026-12-22'
  role: corroborating
- url: https://onlinereports.ch/a/basel-stadt-schraenkt-online-zugriffe-aus-dem-ausland-ein
  publisher: OnlineReports
  date: '2026-12-22'
  role: corroborating
- url: https://www.bacs.admin.ch/de/26-ki-agenten-1-de
  publisher: BACS (recommendation the cantons follow)
  date: '2026-11-24'
  role: background
discovery_trace: 'first seen at: bs-ch-medienmitteilungen (sitemap probe), URL https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein
  -> pivot: onlinereports-ch, URL https://onlinereports.ch/a/basel-stadt-schraenkt-online-zugriffe-aus-dem-ausland-ein
  (names Baselland and University of Basel) -> primary: baselland.ch Oeffnungszeiten release linking to https://www.baselland.ch/politik-und-behorden/direktionen/finanz-und-kirchendirektion/praeventive-massnahmen-it-infrastruktur;
  uni corroboration: news-search -> swissinfo'
summary: 'Basel-Stadt says it is temporarily restricting access from abroad to its public online services and IT
  systems from 2026-12-22, expected until Monday 2027-01-04, a precaution that follows BACS recommendations; services
  stay reachable from Switzerland and the situation is reassessed in the new year. Basel-Landschaft states that
  since 2026-12-18 internet-facing authority services are limited to access from Switzerland (geo-blocking), that
  especially exposed internet applications not strictly needed over the holidays are only partly available until
  2027-01-04, and that only digital services of directorates, special authorities and courts that are essential
  to keep state services running are offered online; it says staff will act at once if a security incident occurs.
  Keystone-SDA and OnlineReports report that the University of Basel, hit last week (data theft from its UNIverse
  portal), leaves only its website, IT site and selected services reachable without VPN from 2026-12-23 to 2027-01-11.
  The measure matches BACS''s 2026-11-24 recommendation to limit access to exposed systems, for example by geo-blocking
  or an allow-list (BACS). BACS and both cantons frame the risk as AI agents scanning for flaws around the clock
  over the holidays.

  '
claims:
- text: Basel-Stadt restricts foreign access to public online services and IT systems from 22 December until expected
    4 January 2027
  kind: fact
  owner: Kanton Basel-Stadt
  source_url: https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein
  passage: Der Kanton Basel-Stadt schränkt den Zugriff auf seine öffentlichen Online-Dienste und IT-Systeme aus
    dem Ausland ab dem 22. Dezember vorübergehend ein. Die Massnahme gilt voraussichtlich bis Montag, 4. Januar
    2027.
- text: Basel-Stadt says the measure is precautionary and based on BACS recommendations
  kind: fact
  owner: Kanton Basel-Stadt
  source_url: https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein
  passage: Sie erfolgt vorsorglich und stützt sich auf Empfehlungen des Bundesamts für Cybersicherheit (BACS).
- text: Basel-Stadt expects a further intensification of AI-agent attacks over the holidays
  kind: assessment
  owner: Kanton Basel-Stadt
  source_url: https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein
  passage: Über die Festtage ist mit einer weiteren Intensivierung von Cyberangriffen durch KI-Agenten zu rechnen.
- text: Basel-Landschaft has geo-blocked internet authority services to Swiss access since 18 December
  kind: fact
  owner: Kanton Basel-Landschaft
  source_url: https://www.baselland.ch/politik-und-behorden/direktionen/finanz-und-kirchendirektion/praeventive-massnahmen-it-infrastruktur
  passage: So ist ab Freitag, 18. Dezember 2026, die Verfügbarkeit von Behördendienstleistungen über das Internet
    auf Zugriffe aus der Schweiz beschränkt (Geo-Blocking).
- text: Basel-Landschaft offers only essential digital services of directorates, special authorities and courts
    over the holidays
  kind: fact
  owner: Kanton Basel-Landschaft
  source_url: https://www.baselland.ch/politik-und-behorden/direktionen/finanz-und-kirchendirektion/praeventive-massnahmen-it-infrastruktur
  passage: Über die Fest- und Feiertage werden nur jene digitalen Behördendienste der Direktionen, Besondere Behörden
    und Gerichte über Internet angeboten, welche zwingend zur Aufrechterhaltung der staatlichen Leistungen über
    diese Tage notwendig sind.
- text: 'Basel-Landschaft: exposed internet applications not needed over the holidays are limited until 4 January
    2027'
  kind: fact
  owner: Kanton Basel-Landschaft
  source_url: https://www.baselland.ch/politik-und-behorden/direktionen/finanz-und-kirchendirektion/praeventive-massnahmen-it-infrastruktur
  passage: Besonders exponierte Internetanwendungen, die über die Festtage nicht zwingend benötigt werden, sind
    bis am 4. Januar 2027 nur eingeschränkt verfügbar.
- text: University of Basel limits access without VPN until 11 January 2027
  kind: claim
  owner: Keystone-SDA
  source_url: https://www.swissinfo.ch/ger/kanton-basel-stadt-und-universit%c3%a4t-basel-beschr%c3%a4nken-online-zugriff/92582974
  passage: Bei der Universität blieben von Mittwoch bis zum 11. Januar 2027 nur die Webseite der Hochschule, ihre
    IT-Seite sowie ausgewählte Angebote ohne VPN zugänglich
- text: University members with VPN access are not affected
  kind: claim
  owner: Keystone-SDA
  source_url: https://www.swissinfo.ch/ger/kanton-basel-stadt-und-universit%c3%a4t-basel-beschr%c3%a4nken-online-zugriff/92582974
  passage: Universitätsangehörige mit VPN-Zugang seien nicht betroffen.
- text: BACS recommends limiting access to exposed systems, e.g. geo-blocking or an allow-list
  kind: fact
  owner: BACS
  source_url: https://www.bacs.admin.ch/de/26-ki-agenten-1-de
  passage: Limitieren Sie wenn möglich den Zugang zu solchen Systemen, z. B. mittels Geo-Blocking oder dem Einsatz
    einer «Allow-Liste» für bestimmte IP-Adressen oder Netzbereiche.
evidence:
- quote: So ist ab Freitag, 18. Dezember 2026, die Verfügbarkeit von Behördendienstleistungen über das Internet
    auf Zugriffe aus der Schweiz beschränkt (Geo-Blocking).
  attribution: Kanton Basel-Landschaft
  source_url: https://www.baselland.ch/politik-und-behorden/direktionen/finanz-und-kirchendirektion/praeventive-massnahmen-it-infrastruktur
- quote: Der Kanton Basel-Stadt schränkt den Zugriff auf seine öffentlichen Online-Dienste und IT-Systeme aus dem
    Ausland ab dem 22. Dezember vorübergehend ein.
  attribution: Kanton Basel-Stadt
  source_url: https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein
region_nexus: 'Switzerland: two cantonal administrations and the University of Basel'
primary_sector_nexus: direct
sector: public-sector
cves: []
techniques:
- T1190
- T1595.002
affected_products: []
entity_keys: []
new_entities: []
relation_suggestions: []
verification: MULTI-SOURCE
confidence: HIGH
novelty: update-of:2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland
extended_notes: 'The BACS entry already carries the geo-blocking recommendation (verified by grep), not the fact
  that cantons are now doing it. The composer may prefer a standalone entry; either way this is a peer-administration
  defensive action inside the coverage window. Telemetry angle for defenders who copy it: authentication and web
  access logs for non-Swiss sources after the block (and Swiss-hosted VPS or residential proxies, which geo-blocking
  does not stop - that caveat is an analyst assessment, not in the sources, so do not attribute it). Related entries:
  2026-11-21 Basel-Landschaft cross-border permit theft, 2026-12-19 University of Basel UNIverse theft. The Basel-Landschaft
  page''s metadata has no publication date (date_guess must not be cited). University of Basel''s own notice was
  not found (unibas.ch news listing has no item).

  '


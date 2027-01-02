# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Which outages without an attacker clear PD-11(c) as your definition states it? Return who rules out an attack and as of when, the start and end, and what the public could not use. Suppliers of the attack surface (the definition's § Attack surface duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, attack surface) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, with the neighbour public-sector list the planner runs beside it, then `news-search` for a named lead, `--country` for a neighbour story that list lacks, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 11 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 1 unseen in-window item(s)
  - 2027-01-01 New iOS exploit kit "d0wnp0ur" targets iPhones to steal session cookies <https://www.bleepingcomputer.com/news/security/new-ios-exploit-kit-d0wnp0ur-targets-iphones-to-steal-session-cookies/> [covered? d0wnp0ur → 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors (publisher not cited, dated after its last update)]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 1 unseen in-window item(s)
  - 2027-01-01 Info on thousands of Sotheby’s high-wealth bidders leaked after “nothing but silence and stalling” <https://databreaches.net/2027/01/01/info-on-thousands-of-sothebys-high-wealth-bidders-leaked-after-nothing-but-silence-and-stalling/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## zaufana-trzecia-strona — Zaufana Trzecia Strona [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://zaufanatrzeciastrona.pl/ · feed https://zaufanatrzeciastrona.pl/feed/
probe: new, 1 unseen in-window item(s)
  - 2027-01-01 Weekendowa Lektura: odcinek 709 [2027-01-01]. Bierzcie i czytajcie <https://zaufanatrzeciastrona.pl/post/weekendowa-lektura-odcinek-709-2027-01-01-bierzcie-i-czytajcie/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 15 unseen in-window item(s)
  - 2027-01-01 Sellsy <https://frenchbreaches.com/alertes/sellsy-cyberattaque-fuite-donnees-bancaires-facturation-clients-mydgq8prn9n7dauk2k8>
  - 2027-01-01 Ministère de la Ville et du Logement (DGALN) <https://frenchbreaches.com/alertes/ministere-du-logement-dgaln-cyberattaque-cadastre-fuite-de-donnees-myde7ovhyqyzzoxdi1>
  - 2027-01-01 Accor <https://frenchbreaches.com/alertes/accor-piratage-reservations-hotels-donnees-clients-myd9jlrtvhazondlky>
  - 2027-01-01 VINCI Autoroutes (via Basware) <https://frenchbreaches.com/alertes/vinci-autoroutes-piratage-basware-iban-fournisseurs-myd96so74n82i6gieao>
  - 2027-01-01 Michelin <https://frenchbreaches.com/alertes/michelin-cyberattaque-piratage-geant-pneumatique-myd8unw46pmds2c7ma>
  - 2027-01-01 Up Kalidea (via Tick&Shop) <https://frenchbreaches.com/alertes/up-kalidea-piratage-billetterie-cse-tickandshop-mybw48fwmam9kswey0l>
  - 2027-01-01 IMT Nord Europe <https://frenchbreaches.com/alertes/imt-nord-europe-alumni-donnees-personnelles-prestataire-cnil-myd0x65w79793ol2tqd>
  - 2027-01-01 Atrium Gestion (via Neoteem) <https://frenchbreaches.com/alertes/atrium-gestion-neoteem-lojii-vol-adresses-email-myd0w46z73uzr8rbarf>
  - 2027-01-01 Skello <https://frenchbreaches.com/alertes/skello-piratage-iban-securite-sociale-donnees-rh-myd0uw02c8bshtzr7h>
  - 2027-01-01 Eaux de l'Est (via Suez) <https://frenchbreaches.com/alertes/societe-eaux-est-moselle-cyberattaque-cnil-myd0g8kkamkihrlieu>
  - 2027-01-01 École de Navigation Française (ENF Paris) <https://frenchbreaches.com/alertes/permis-bateau-enf-paris-naviforma-fuite-donnees-myd0bxvku9rq6eihmyh>
  - 2027-01-01 Banque Populaire (via iPaidThat) <https://frenchbreaches.com/alertes/banque-populaire-iban-ipaidthat-facturation-electronique-myd06jd7c7e9bjgz8m>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 9 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items fuitesinfos` lists them)
  - 2027-01-01 Ministère du Logement : fuite de données revendiquée visant 13,3 millions de personnes <https://fuitesinfos.fr/article/2027-01-01-ministere-de-la-ville-et-du-logement>
  - 2027-01-01 Accor : fuite de données touchant des réservations d'hôtel <https://fuitesinfos.fr/article/2026-12-31-accor>
  - 2027-01-01 IMT Nord Europe Alumni : fuite de données possible chez un prestataire <https://fuitesinfos.fr/article/2026-12-31-imt-nord-europe-alumni>
  - 2027-01-01 Tick&Shop : fuite de données sur une plateforme de billetterie <https://fuitesinfos.fr/article/2027-01-01-tickandshop>
  - 2027-01-01 Up Kalidea : fuite de données touchant les utilisateurs de sa billetterie <https://fuitesinfos.fr/article/2027-01-01-up-kalidea>
  - 2027-01-01 Hôtel La Manufacture à Paris : fuite de données chez un prestataire <https://fuitesinfos.fr/article/2026-12-31-hotel-la-manufacture>
  - 2027-01-01 Skello : fuite de données touchant les comptes de ses entreprises clientes <https://fuitesinfos.fr/article/2027-01-01-skello>
  - 2027-01-01 ShopWeDo : fuite de données visant environ 1,83 million d'adresses e-mail <https://fuitesinfos.fr/article/2026-12-31-shopwedo>
  - 2027-01-01 Kumulus Vape : fuite de données de clients après une intrusion sur un serveur <https://fuitesinfos.fr/article/2027-01-01-kumulus-vape>
notes …- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 2 unseen in-window item(s)
  - 2027-01-01 Mustafa Suleyman: 15 KI-Vorhersagen für 2027 <https://borncity.com/blog/2027/01/02/mustafa-suleyman-15-ki-vorhersagen-fuer-2027/>
  - 2027-01-01 Foxit-Lücke: Secrets erlauben Zugriff auf Microsoft-Konten <https://borncity.com/blog/2027/01/01/foxit-luecke-secrets-erlauben-zugriff-auf-microsoft-konten/> [covered? foxit → 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets (publisher not cited, dated after its last update)]
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 2 unseen in-window item(s)
  - 2027-01-01 HUG: Marco est le premier bébé de 2027 né à la Maternité <https://www.tdg.ch/hug-marco-est-le-premier-bebe-de-2027-ne-a-la-maternite-775484541964>
  - 2027-01-01 Aéroport de Genève: les secrets du secteur France <https://www.tdg.ch/aeroport-de-geneve-les-secrets-du-secteur-france-983223395666>
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 40 unseen in-window item(s) · the 6 with a security word in the title lead, newest first within each group
  - 2027-01-01 Cyberattaque Basware : VINCI Autoroutes confirme une extraction de données de fournisseurs, ce que vérifient les entreprises concernées <https://www.dpo-partage.fr/vinci-autoroutes-basware-extraction-donnees-verifications-fournisseurs/>
  - 2027-01-01 Michelin : incident de cybersécurité, ce que vérifient clients et fournisseurs du groupe <https://www.dpo-partage.fr/michelin-incident-cybersecurite-verifications-entreprises/>
  - 2027-01-01 Société des Eaux de l’Est : incident de cybersécurité et services en ligne suspendus, les vérifications pour les abonnés professionnels <https://www.dpo-partage.fr/societe-des-eaux-de-l-est-incident-cybersecurite-services-en-ligne-verifications/>
  - 2027-01-01 IMT Nord Europe Alumni : accès non autorisé chez un prestataire informatique, les vérifications pour les entreprises du réseau <https://www.dpo-partage.fr/imt-nord-europe-alumni-acces-non-autorise-prestataire-verifications-recruteurs/>
  - 2027-01-01 Incident fournisseur IA : ce que vérifient les entreprises utilisatrices en janvier 2027 après les attaques visant Anthropic, Google et Mistral <https://www.dpo-partage.fr/incident-fournisseur-ia-anthropic-google-mistral-verifications-entreprises/>
  - 2027-01-01 Briefing RGPD du 1er janvier 2027 : France Titres compromis, sites de l’Intérieur fermés, données de santé touchées chez Alptis <https://www.dpo-partage.fr/briefing-rgpd-2027-01-01/>
  - 2027-01-01 Revendication de h4x0r LAaB visant Burgess : ce que vérifient les entreprises partenaires le 2 janvier 2027 <https://www.dpo-partage.fr/revendication-h4x0r-laab-burgess-yachts-verifications-entreprises/>
  - 2027-01-01 Revendication visant l’INPI : ce que vérifient les entreprises après l’annonce du 1er janvier 2027 <https://www.dpo-partage.fr/revendication-inpi-registre-national-entreprises-verifications/>
  - 2027-01-01 Revendication de WhiteArmor visant Sovos : ce que vérifient les entreprises clientes le 2 janvier 2027 <https://www.dpo-partage.fr/revendication-whitearmor-sovos-verifications-entreprises-clientes/>
  - 2027-01-01 Accès non autorisé chez Metricool détecté le 21 décembre 2026 : ce que vérifient les entreprises clientes <https://www.dpo-partage.fr/metricool-acces-non-autorise-donnees-clients-paiements-verifications/>
  - 2027-01-01 Revendication de ShadowByt3$ visant Toll Holdings : ce que vérifient les entreprises clientes le 1er janvier 2027 <https://www.dpo-partage.fr/revendication-shadowbyt3-toll-holdings-verifications-entreprises/>
  - 2027-01-01 Revendication visant CFGI Management : ce que vérifient les entreprises clientes du cabinet le 1er janvier 2027 <https://www.dpo-partage.fr/revendication-cfgi-management-verifications-entreprises-clientes/>
  - … 28 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …t; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## linformatique-org — Linformatique.org [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.linformatique.org · feed https://www.linformatique.org/feed/
probe: new, 52 unseen in-window item(s) · the 4 with a security word in the title lead, newest first within each group
  - 2027-01-01 Sauvegarder Metabase, réinitialiser un mot de passe et gérer OIDC <https://www.linformatique.org/sauvegarder-metabase-reinitialiser-mot-de-passe-gerer-oidc/>
  - 2027-01-01 Le CyberPeace Institute devient PROTECT.NGO face aux fuites <https://www.linformatique.org/cyberpeace-institute-devient-protect-ngo-stephane-duguin/>
  - 2027-01-01 Anthropic bloque une cyberattaque similaire à celle visant Google <https://www.linformatique.org/anthropic-bloque-cyberattaque-similaire-vol-code-google-gemini/>
  - 2027-01-01 Parcoursup coupe son site d’information après une cyberattaque <https://www.linformatique.org/parcoursup-site-information-hors-ligne-cyberattaque-0xruby/>
  - 2027-01-01 Les grandes découvertes scientifiques qui ont marqué 2026 <https://www.linformatique.org/decouvertes-scientifiques-majeures-2026-bilan/>
  - 2027-01-01 Ce que les chercheurs prévoient vraiment pour l’IA en 2027 <https://www.linformatique.org/experts-previsions-ia-technologie-2027-agents/>
  - 2027-01-01 Epic Games Store referme son calendrier avec Another Crab’s Treasure <https://www.linformatique.org/epic-games-store-another-crabs-treasure-bilan-jeux-gratuits/>
  - … 45 more: `python3 tools/plan_sweep.py <run-id> --items linformatique-org`
notes …ournalism. Promote to active after 3 contributing runs. | 2026-12-24 2026-12-24T0355Z-intel: content verdict flagged no security vocabulary because the feed is general IT news; scoped as general-news.

## bluewin-ch-schweiz — blue News (bluewin.ch), Schweiz section, Keystone-SDA wire text [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.bluewin.ch/de/news/schweiz/
notes …`news-search --country CH --resolve`. Wire text, so reliability B (agency copy of first-hand statements). | 2026-12-21 (2026-12-21T0355Z-intel): promoted candidate to active, cited by published entries from 5 distinct runs (latest 2026-12-18T0355Z-intel; sources.promotion_due) | 2026-12-29 2026-12-29T0355Z-intel: general Swiss news section, so the health check no longer expects security vocabulary

## hn-incident-notices — Hacker News incident titles (hnrss.org) [standard/candidate, rotation, lookback 26 h, rss, rel D]
url https://news.ycombinator.com/newest · feed https://hnrss.org/newest?q=%22security+incident%22+OR+breach+OR+hacked+OR+compromised+OR+backdoor&points=20&search_attrs=title&count=30
probe: failed — feed unreadable via both transports: direct=(upstream HTTP 502); jina=(reader proxy failed for https://hnrss.org/newest?q=%22security+incident%22+OR+breach+OR+hacked+OR+compromised+OR+backdoor&points=20&search_a)
notes …Discovery lead only, hence reliability D: never cite this feed or a Hacker News thread, cite the vendor page the title links. Added by the 2026-12-25 platform review: it links vendors' own incident notices within the hour or two (ZeroTier 2026-12-25T02:49Z, 66 minutes before the fire that missed it, anacron 2026-12-24T19:48Z). About one matching title a day, many of them off topic.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour story the neighbour public-sector list below lacks (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
34 article(s) an earlier fire's agents already saw are left out.
2027-01-02 03:47Z | Die Weltwoche | weltwoche.ch | de | Cyberangriff auf Google: Hacker stiehlt Code von zwei Gemini-KI-Modellen
2027-01-01 19:01Z | zentralplus | zentralplus.ch | de | Cyberangriff auf Kühne + Nagel → https://www.zentralplus.ch/news/cyberangriff-auf-kuehne-nagel-2922427/
2027-01-01 18:46Z | Corriere del Ticino | cdt.ch | it | Kühne+Nagel vittima di un attacco informatico
2027-01-01 18:22Z | finanzen.ch | finanzen.ch | de | Kühne + Nagel-Aktie: Logistikkonzern meldet Cyberangriff → https://www.finanzen.ch/nachrichten/aktien/kuehne-+-nagel-aktie-logistikkonzern-meldet-cyberangriff-1036858474
2027-01-01 17:19Z | The Cryptonomist | cryptonomist.ch | it | Attacco hacker in Virginia: stato d’emergenza sui sussidi → https://cryptonomist.ch/2027/01/01/attacco-hacker-in-virginia/
2027-01-01 15:08Z | Schaffhausen24 | schaffhausen24.ch | de | Hacker hatten Zugriff auf Daten von 700’000 Mobiliar-Kunden
2027-01-01 11:09Z | wundo.ch | wundo.ch | de | Cyberangriff gegen Mobiliar viel schlimmer als befürchtet: 700'000 Kunden betroffen
2027-01-02 03:02Z | Netz Trends | netz-trends.de | de | Plaud-Datenleck: Unbefugter Zugriff auf Aufnahmen und Transkripte → https://www.netz-trends.de/plaud-datenleck-aufnahmen-transkripte-januar-2027/
2027-01-02 00:50Z | Outre-mer La 1ère | la1ere.franceinfo.fr | fr | Cyberattaque : les données personnelles de clients de Need Eat pourraient avoir été exposées
2027-01-02 00:30Z | www.prudencia.media | prudencia.media | fr | Un incident de cybersécurité affecte les systèmes informatiques de Michelin
2027-01-02 00:25Z | Netz Trends | netz-trends.de | de | TUI-Datenleck: Auch IBAN möglich – das können Fluggäste tun
2027-01-01 23:56Z | FrenchBreaches | frenchbreaches.com | fr | Cyberattaques : au moins 27 services de l’État perturbés en France, voici lesquels → https://frenchbreaches.com/blog/cyberattaques-fermeture-sites-gouvernementaux-france
2027-01-01 23:52Z | VOL.AT | vol.at | de | KI-gestützte Hackerangriffe setzen Banken weltweit unter Druck (not among the 224 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2027-01-01 23:52Z | Vietnam.vn | vietnam.vn | it | Attenzione: il malware P7 attacca gli iPhone, rubando dati. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2027-01-01 23:24Z | T24 Economia | t24economia.it | it | Attacco hacker, Regione Toscana paralizzata: incerta la ripresa delle attività il 4 gennaio → https://www.t24economia.it/territori/attacco-hacker-regione-paralizzata-a-rischio-la-ripresa-delle-attivita-lunedi-4-gennaio
2027-01-01 23:24Z | CEO Magazyn | ceo.com.pl | de | Cyberangriff auf Michelin: Konzern warnt vor Beeinträchtigungen seiner Dienste (not among the 37 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2027-01-01 23:00Z | IDNFinancials | idnfinancials.com | fr | Les cyberattaques augmentent, plusieurs banques aux Pays-Bas restreignent l'accès (not among the 98 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2027-01-01 22:46Z | FrenchBreaches | frenchbreaches.com | fr | Metricool, utilisé par 4 millions de professionnels, confirme un vol de données clients → https://frenchbreaches.com/blog/metricool-cyberattaque-fuite-donnees-paiement-clients
2027-01-01 22:45Z | KarloBag.eu | karlobag.eu | de | BRB: Pix-Überweisungen nach Hackerangriff gesperrt
2027-01-01 22:35Z | Il Sole 24 ORE | stream24.ilsole24ore.com | it | Cyberattacco al settore energetico Gb, Mosca respinge le accuse
2027-01-01 22:12Z | H-NEWS | hnews.ma | fr | Pays-Bas : fuite de données chez Chaabi Bank → https://hnews.ma/fr/121376/
2027-01-01 22:02Z | ÈliveBrescia TV | elivebrescia.tv | it | Attacco informatico ad A2A, violati i dati di alcuni clienti → https://www.elivebrescia.tv/attacco-informatico-ad-a2a-violati-i-dati-di-alcuni-clienti/
2027-01-01 21:57Z | FrenchBreaches | frenchbreaches.com | fr | AXA : la branche turque du géant français de l'assurance visée par une revendication de piratage → https://frenchbreaches.com/blog/axa-sigorta-piratage-assurance-turquie
2027-01-01 21:55Z | FrenchBreaches | frenchbreaches.com | fr | Cyberattaque au Luxembourg : un groupe de sept entreprises confirme un vol de données → https://frenchbreaches.com/blog/luxembourg-piratage-sept-entreprises-iso-groupe
2027-01-01 21:53Z | agenziagiornalisticaopinione.it | agenziagiornalisticaopinione.it | it | "CORRIERE DELL'ALTO ADIGE" - RASSEGNA STAMPA / IN EDICOLA OGGI 02/01/2027 * «ATTACCO HACKER ALLA PROVINCIA NEL GIORNO DI CAPODANNO / GLI HACKER HANNO VIOLATO IL PORTALE MYCIVIS: COMPARSA LA SCRITTA "FREE PA → https://www.agenziagiornalisticaopinione.it/opinionmix/corriere-dellalto-adige-rassegna-stampa-in-edicola-oggi-02-01-2027-attacco-hacker-alla-provincia-nel-giorno-di-capodanno-gli-hacker-hanno-violato-il-portale-mycivis-comparsa-la/
2027-01-01 21:51Z | remio | remio.ai | fr | Chemist Warehouse met son site hors ligne après une fuite de données
2027-01-01 21:26Z | Le Figaro | lefigaro.fr | fr | Un pirate revendique une vaste cyberattaque contre le ministère du Logement et de la Ville → https://www.lefigaro.fr/secteur/high-tech/un-pirate-revendique-une-vaste-cyberattaque-contre-le-ministere-du-logement-et-de-la-ville-20270101
2027-01-01 21:22Z | FrenchBreaches | frenchbreaches.com | fr | Foxit piraté : le géant du PDF aux 700 millions d'utilisateurs confirme un vol de documents → https://frenchbreaches.com/blog/foxit-piratage-fuite-donnees-documents-clients [covered? foxit → 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets (publisher not cited, dated after its last update)]
2027-01-01 21:20Z | Entrevue.fr | entrevue.fr | fr | Cyberattaques et fuites de données en France : toute l’actualité et les dates clés (not among the 231 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2027-01-01 21:00Z | Cyberattaque.org | cyberattaque.org | fr | Sellsy confirme une cyberattaque et suspend sa plateforme pendant quatre jours → https://www.cyberattaque.org/sellsy-confirme-une-cyberattaque-et-suspend-sa-plateforme-pendant-quatre-jours/
2027-01-01 20:44Z | remio | remio.ai | de | Cyberangriff auf Orlando Health: Zugriff auf Epic wiederhergestellt
2027-01-01 20:43Z | remio | remio.ai | de | Chemist Warehouse nimmt Website nach Datendiebstahl vom Netz
2027-01-01 20:43Z | Sky TG24 | tg24.sky.it | it | Alpitour vittima di un attacco hacker: su WhatsApp arriva la truffa dei falsi hotel
2027-01-01 20:17Z | Fuites Infos | fuitesinfos.fr | fr | Ministère du Logement : fuite de données revendiquée visant 13,3 millions de personnes → https://fuitesinfos.fr/article/2027-01-01-ministere-de-la-ville-et-du-logement
2027-01-01 20:08Z | Anwalt.de | anwalt.de | de | Hanseatic Bank: Cyberangriff bestätigt – was Kunden jetzt tun sollten und wann die Bank haftet
2027-01-01 20:02Z | Zazoom Social News | zazoom.it | it | Un gruppo di hacker dice di aver rubato i dati dei clienti Poste Italiane | non sappiamo quali (not among the 400 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2027-01-01 20:01Z | KarloBag.eu | karlobag.eu | de | TUI Airways: Cyberangriff und Datenleck bei Buchungen
2027-01-01 19:58Z | DW.com | dw.com | de | CDU-Mitgliedernetz "CDUplus" nach mutmaßlichem Hackerangriff offline: Beiträge fordern Merz-Rücktritt (not among the 97 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2027-01-01 19:57Z | Cyberattaque.org | cyberattaque.org | fr | Cyberattaque du ministère du Logement : 13,3 millions de personnes revendiquées → https://www.cyberattaque.org/cyberattaque-du-ministere-du-logement-133-millions-de-personnes-revendiquees/
2027-01-01 19:52Z | NIEDERLAUSITZ aktuell | niederlausitz-aktuell.de | de | Landtag Brandenburg schaltet nach Verdacht auf Cyberangriff Dienste ab → https://www.niederlausitz-aktuell.de/niederlausitz-aktuell/orte/brandenburg/338384/landtag-brandenburg-cyberangriff-verdacht-parlamentsdokumentation-lobbyregister-offline-glomas.html
2027-01-01 19:51Z | FrenchBreaches | frenchbreaches.com | fr | Le ministère du Logement aurait été piraté : les données de millions de Français potentiellement dérobées → https://frenchbreaches.com/blog/ministere-logement-piratage-fuite-donnees-millions-francais
2027-01-01 19:46Z | Capital.fr | capital.fr | fr | Carte d’identité, passeport, permis : un pirate affirme avoir volé 70 000 fichiers à l’État, ce que vous risquez → https://www.capital.fr/economie-politique/carte-didentite-passeport-permis-un-pirate-affirme-avoir-vole-70-000-fichiers-a-letat-ce-que-vous-risquez-1533026
2027-01-01 19:44Z | Franceinfo | franceinfo.fr | fr | Cyberattaques contre les sites des services publics : qui est le pirate qui défie les autorités ? → https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/cyberattaques-contre-les-sites-des-services-publics-qui-est-le-pirate-qui-defie-les-autorites_8352851.html
2027-01-01 19:31Z | Hamburger Abendblatt | abendblatt.de | de | Nach Cyberangriff auf Hanseatic Bank: OLB sperrt Zugang zur App → https://www.abendblatt.de/hamburg/wirtschaft/article414076788/nach-cyberangriff-auf-hanseatic-bank-olb-sperrt-zugang-zur-app.html
2027-01-01 19:31Z | La Montagne | lamontagne.fr | fr | Michelin victime d’une cyberattaque : des perturbations attendues sur ses services et applications

## Neighbour public-sector sweep (run by the planner: Google News DE, AT, FR, IT editions, the window only)
Incident headlines naming a municipality, a regional government, a university, a hospital or a public-sector IT supplier in a neighbour country, newest first. Such a victim shows a pattern the constituency shares (a supplier serving many authorities, a university portal), so weigh each against PD-11 before you drill it, and claim it first. A line marked `[covered? …]` names an in-window entry.
35 article(s) an earlier fire's agents already saw are left out.
9 headline(s) naming no cyber incident in the title, or from a home-country outlet the press sweep above lists, are left out.
2027-01-01 20:28Z | DIE ZEIT | zeit.de | DE | Cyberangriffe: Verfassungsschutz warnt vor Cyberangriffen »in ungekanntem Ausmaß«
2027-01-01 20:27Z | Le Berry Républicain | leberry.fr | FR | « Les Français ont droit à la protection des données personnelles » : le ministre Laurent Nuñez, après les cyberattaques qui touchent la France et Bourges, sa ville natale
2027-01-01 19:12Z | Le Berry Républicain | leberry.fr | FR | Le parquet de Paris mène l’enquête sur le piratage du site internet de la ville de Bourges
2027-01-01 19:07Z | Cremaoggi | cremaoggi.it | IT | A2A: "In recente attacco informatico violati dati di alcuni clienti Energia"
2027-01-01 18:05Z | VTrend | vtrend.it | IT | Toscana, attacco informatico alle infrastrutture digitali regionali: coinvolti anche i servizi sanitari → https://vtrend.it/toscana-attacco-informatico-alle-infrastrutture-digitali-regionali-coinvolti-anche-i-servizi-sanitari/
2027-01-01 17:52Z | Hasepost | hasepost.de | DE | Verfassungsschutz warnt vor KI-Cyberangriffen → https://hasepost.de/verfassungsschutz-warnt-vor-ki-cyberangriffen-793244/
2027-01-01 17:31Z | Oldenburger Online Zeitung | oldenburger-onlinezeitung.de | DE | KI-Cyberangriffe: Verfassungsschutz warnt Firmen und Behörden
2027-01-01 17:30Z | AD HOC NEWS | ad-hoc-news.de | DE | BfV warnt vor KI-Cyberangriffen auf Unternehmen und Behörden
2027-01-01 17:04Z | FrenchBreaches | frenchbreaches.com | FR | Piratage de VINCI Autoroutes, des IBAN potentiellement volés → https://frenchbreaches.com/alertes/vinci-autoroutes-piratage-basware-iban-fournisseurs-myd96so74n82i6gieao
2027-01-01 16:29Z | Le Point | lepoint.fr | FR | « Salut Laurent Nuñez » : le hacker 0xRuby frappe dans le fief natal du ministre
2027-01-01 16:09Z | The Decoder | the-decoder.de | DE | Merry Hackmas: Welle von Cyberangriffen trifft Behörden, Kliniken und Unternehmen weltweit → https://the-decoder.de/merry-hackmas-welle-von-cyberangriffen-trifft-behoerden-kliniken-und-unternehmen-weltweit/
2027-01-01 15:37Z | Netz Trends | netz-trends.de | DE | Hackerangriff auf Landtage: Dienstleister Glomas soll betroffen sein
2027-01-01 15:16Z | heise online | heise.de | DE | Cyberangriff auf französische Ausweisbehörde
2027-01-01 15:15Z | taz.de | taz.de | DE | Möglicher Angriff auf IT-Dienstleister: Cyberangriff auf Landtag? → https://taz.de/Moeglicher-Angriff-auf-IT-Dienstleister/!6242661/
2027-01-01 15:00Z | Clubic.com | clubic.com | FR | Par précaution, l'accès aux comptes en ligne est coupé dans plusieurs banques italiennes jusqu'au 4 janvier après une cyberattaque à Noël → https://www.clubic.com/actualite-646429-banques-italiennes-comptes-en-ligne-coupes-precaution-cyberattaque.html
2027-01-01 14:45Z | Sud Radio | sudradio.fr | FR | 0xRuby : ce que l’on sait du hacker qui défie l’État et Laurent Nuñez → https://www.sudradio.fr/politique/0xruby-ce-que-lon-sait-du-hacker-qui-defie-letat-et-laurent-nunez
2027-01-01 14:16Z | Agenziaimpress.it | agenziaimpress.it | IT | Toscana sotto attacco informatico. “Non rispondete a Email che chiedono pagamenti”

# Victim channels behind covered incidents — 2 changed of 28 watched (0 seeded, 4 unreadable, 22 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://status.foxit.com/history/inci_EjaXR3OZucx42A
entries 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · +16/−1 lines since 2027-01-01T0355Z-intel (2027-01-01)
  + Next update: January 2, 2027, 12:00 PM MT (19:00 UTC), or sooner if there is significant new information.
  + Investigation and containment activities remain ongoing. An emergency hotfix for Foxit Admin Console was released on December 30, and additional remediation measures are being deployed and validated.
  + Foxit Admin Console: Our investigation has identified potential exposure of additional customer integration settings and credentials, including those associated with Microsoft, Google and Okta. Customers should complete 
  + Foxit Account: Our investigation has identified unauthorized access to certain user email addresses and sign-in tokens. Resetting a password alone does not end existing sessions. Foxit is working to invalidate affected t
  + Foxit continues to prioritize customer protection, containment and remediation. We are providing direct notifications to affected customers and will publish further updates on this status page.
  + Nov 2026 - Jan 2027
  + January 1, 2027, 20:00 UTC — Investigating and Monitoring
  + Foxit eSign: Our investigation has confirmed unauthorized account access, document downloads and unauthorized use of certain API credentials. We continue to investigate the nature and extent of this activity, including t
  + … 8 more added lines (read the cached page)

## https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool
entries 2027-01-01/zapier-employee-account-used-to-query-customer-zap · +5/−3 lines since 2027-01-01T0355Z-intel (2027-01-01)
  + description: "Status: Active investigation and customer remediation in progress. We have identified a security incident where an unauthorized third party used a Zapier team member’s account to gain access to Lo..."
  + date_printed: "2027-01-02" # time datetime, as the page writes it
  + | **January 1, 2027 4:44 PM PT** | Added when we found this activity and when we began notifying customers. |
  + Zapier did not detect this abuse of the account’s access at the time. On December 28, 2026, while investigating a report of misused API tokens, we found suspicious queries in our analytics tool. On December 30, we conclu
  + - **Credential Cleanup Tool ([available now](https://zapier.com/app/assets/connections/credential-cleanup)):** Surfaces Zap steps with potential plain-text credentials and guides you through rotating and migrating them t

Unreadable this fire (open one by hand only when its incident is still developing): https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/ (fetch_source: all transports failed for https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-); https://www.berikon.ch/_rte/information/3099892 (fetch_source: all transports failed for https://www.berikon.ch/_rte/information/3099892: direct=(<urlopen error [Errno 104] Connection reset by peer>); trafilat); https://www.berikon.ch/_rte/information/3100099 (fetch_source: all transports failed for https://www.berikon.ch/_rte/information/3100099: direct=(<urlopen error [Errno 104] Connection reset by peer>); trafilat); https://www.oberentfelden.ch/_rte/information/3100051 (fetch_source: all transports failed for https://www.oberentfelden.ch/_rte/information/3100051: direct=(<urlopen error [Errno 104] Connection reset by peer>); tr)

Home-region incident entries that moved in the last days and cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox (lausanne ville cyberattack; primary www.swissinfo.ch)
- 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers (mobiliar cyberattack; primary www.cash.ch)

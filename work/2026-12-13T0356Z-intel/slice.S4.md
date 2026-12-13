# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 12 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-12 EVE Online data breach exposes players' real-world identities <https://www.bleepingcomputer.com/news/security/eve-online-data-breach-exposes-players-real-world-identities/>
  - 2026-12-12 AI-powered cyberattacks can be disrupted by Tetris, Breakout <https://www.bleepingcomputer.com/news/security/ai-powered-cyberattacks-can-be-disrupted-by-tetris-breakout/>
  - 2026-12-12 Mobile Apps Are on the Front Line of Financial Cybercrime <https://www.bleepingcomputer.com/news/security/mobile-apps-are-on-the-front-line-of-financial-cybercrime/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 29 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 4 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items databreaches-net` lists them)
  - 2026-12-13 EVE Online data breach exposes players’ real-world identities <https://databreaches.net/2026/12/12/eve-online-data-breach-exposes-players-real-world-identities/>
  - 2026-12-12 Court of Appeals for the Ninth Circuit Lowers the Article III Hurdle for Certain Data-Breach Plaintiffs, but Defenses Remain <https://databreaches.net/2026/12/12/court-of-appeals-for-the-ninth-circuit-lowers-the-article-iii-hurdle-for-certain-data-breach-plaintiffs-but-defenses-remain/>
  - 2026-12-12 Principal Financial Group’s Attack-Related Outage Has Blocked Customer Access for Nine Days <https://databreaches.net/2026/12/12/principal-financial-groups-attack-related-outage-has-blocked-customer-access-for-nine-days/>
  - 2026-12-12 “Kazu” arrested in Morocco over ManageMyHealth cyberattack <https://databreaches.net/2026/12/11/kazu-arrested-in-morocco-over-managemyhealth-cyberattack/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`, probed as `ransomware-live claims --country CH --count 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-12 bravox claims Druckerei Bloch AG (CH, Manufacturing) <https://www.ransomware.live/id/RHJ1Y2tlcmVpIEJsb2NoIEFHQGJyYXZveA==>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 4 unseen in-window item(s)
  - 2026-12-12 Cercle du Marais (via MonClub) <https://frenchbreaches.com/alertes/cercle-du-marais-via-monclub-mxkptldeuv61gui2ch>
  - 2026-12-12 Direction générale du Trésor (Ministère de l’Économie et des Finances) <https://frenchbreaches.com/alertes/direction-g-n-rale-du-tr-sor-minist-re-de-l-conomie-et-des-finances-mxkh24dwj78fqssvkb>
  - 2026-12-12 Nalo <https://frenchbreaches.com/alertes/nalo-mxkg5g2wu7ydv1e4d2j>
  - 2026-12-12 RESE (Eau 17) <https://frenchbreaches.com/alertes/rese-eau-17-mxkeqqh1qujnpjuxrq9>
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 3 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items fuitesinfos` lists them)
  - 2026-12-12 Direction générale du Trésor : cyberattaque via une faille Microsoft <https://fuitesinfos.fr/article/2026-12-12-direction-generale-du-tresor>
  - 2026-12-12 Monta : fuite de données chez le logisticien d'Action et de Mother's Earth <https://fuitesinfos.fr/article/2026-12-07-monta>
  - 2026-12-12 RESE : fuite de données après une cyberattaque par rançongiciel <https://fuitesinfos.fr/article/2026-12-11-rese>
notes …applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories.

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-12 ☕️ Cyberattaque à la direction générale du Trésor <https://next.ink/brief-article/cyberattaque-a-la-direction-generale-du-tresor/>
  - 2026-12-12 Flock : en attendant l’iapocalypse <https://next.ink/273832/flock-en-attendant-liapocalypse/>
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-12 Windows Autopatch: Client Broker-Retirement <https://borncity.com/blog/2026/12/13/windows-autopatch-client-broker-retirement/>
  - 2026-12-12 Windows 11: Task-Manager-Bug durch Nov. 2026-Update <https://borncity.com/blog/2026/12/13/windows-11-task-manager-bug-durch-nov-2026-update/>
  - 2026-12-12 Sicherheitsvorfälle: Klinikum Chemnitz und Online-Apotheke Apolux.de <https://borncity.com/blog/2026/12/12/sicherheitsvorfaelle-klinikum-chemnitz-und-online-apotheke-apolux-de/>
  - 2026-12-12 Sicherheits-News zum 12.12.2026 (Douglas, Fritz Berger etc.) <https://borncity.com/blog/2026/12/12/sicherheits-news-zum-12-12-2026-douglas-fritz-berger-etc/>
  - 2026-12-12 Windows 11: Out-of-Band-Updates KB5143899, KB5143901 für Bluetooth-Bug <https://borncity.com/blog/2026/12/12/windows-11-out-of-band-updates-kb5143899-kb5143901-fuer-bluetooth-bug/>
  - 2026-12-12 Gerücht: Sicherheitsforscher Abdelhamid Naceri (Nightmare Eclipse) ist tot <https://borncity.com/blog/2026/12/12/geruecht-sicherheitsforscher-abdelhamid-naceri-nightmare-eclipse-ist-wohl-tot/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  serbia <https://www.tio.ch/temi/serbia>
  -  belgrado <https://www.tio.ch/temi/belgrado>
notes …set so the planner probes this record mechanically, tested live: the topic page's links read as an undated sitemap: after the first read only new links show, every article of the topic being on point.

## infostealers-hudson-rock — InfoStealers (Hudson Rock threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.infostealers.com/ · feed https://www.infostealers.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-12 Inside a Second NemesIIS Attack Operation: 527 Compromised Hosts Across 273 Organizations <https://www.infostealers.com/article/inside-a-second-nemesiis-attack-operation-527-compromised-hosts-across-273-organizations/>
notes …lymarket/DebugBear script analysis appeared within hours); the direct dated feed https://www.infostealers.com/feed/ returned 8 items in the run. Candidate: promote to active after 3 contributing runs.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 10 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-12 Usurpation d’identité: comment réagir si vous êtes victime de phishing <https://www.tdg.ch/usurpation-didentite-comment-reagir-si-vous-etes-victime-de-phishing-717393884121>
  - 2026-12-12 Escalade: cinq jeunes vivent leur baptême du feu musical <https://www.tdg.ch/escalade-cinq-jeunes-vivent-leur-bapteme-du-feu-musical-685777035085>
  - 2026-12-12 Fintech: ces Genevois devenus milliardaires des paiements <https://www.tdg.ch/fintech-ces-genevois-devenus-milliardaires-des-paiements-469107050292>
  - 2026-12-12 Racisme aux HUG: sept cadres visées par la justice <https://www.tdg.ch/racisme-aux-hug-sept-cadres-visees-par-la-justice-389054169217>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 20 unseen in-window item(s) · the 13 with a security word in the title lead, newest first within each group
  - 2026-12-12 Fuite de données Dedoles : ce que doivent retenir les e-commerçants qui changent de prestataire, au 12 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-dedoles-ui42-ancien-prestataire-e-commercants-que-faire/>
  - 2026-12-12 Fuite Documentissime revendiquée par Chimera : ce que doivent faire les entreprises dont les salariés utilisent le site, au 12 décembre 2026 <https://www.dpo-partage.fr/documentissime-fuite-revendiquee-chimera-entreprises-salaries-mots-de-passe/>
  - 2026-12-12 Fuite de données Appart’City : ce que doivent faire les entreprises qui logent leurs salariés en déplacement, au 12 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-appart-city-entreprises-salaries-deplacement-que-faire/>
  - 2026-12-12 Fuite de données Gîtes de France Savoie : ce que doivent faire les propriétaires d’hébergements, au 12 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-gites-de-france-savoie-proprietaires-hebergements-que-faire/>
  - 2026-12-12 Cyberattaque La Malle Postale : ce que doivent faire les clients de la boutique en ligne, au 12 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-la-malle-postale-boutique-en-ligne-clients-que-faire/>
  - 2026-12-12 Fuite de données Vestiaire Collective : ce que doivent faire les vendeurs professionnels et les utilisateurs, au 12 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-vestiaire-collective-vendeurs-professionnels-utilisateurs-que-faire/>
  - 2026-12-12 Cyberattaque au ministère du Travail et de la Santé : ce que doivent préparer les organismes utilisateurs de ses applications, au 12 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-ministere-travail-sante-plateforme-hebergement-organismes-que-faire/>
  - 2026-12-12 Cyberattaque Simpliciti : ce que doivent faire les collectivités et réseaux de transport à la demande, au 12 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-simpliciti-transport-a-la-demande-collectivites-reseaux-que-faire/>
  - 2026-12-12 Faille présumée chez l’agence web Limpide : ce que doivent vérifier ses clients, au 12 décembre 2026 <https://www.dpo-partage.fr/faille-presumee-agence-web-limpide-clients-sites-sauvegardes-verifications/>
  - 2026-12-12 Fuite de données ENGIE Swapp : ce que doivent faire les partenaires commerciaux qui utilisent l’outil, au 12 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-engie-swapp-partenaires-commerciaux-acces-que-faire/>
  - 2026-12-12 Fuite Essilor et BBGR : ce que doivent faire les opticiens après la confirmation d’Optic 2000, au 12 décembre 2026 <https://www.dpo-partage.fr/fuite-essilor-bbgr-optic-2000-opticiens-commandes-verres-que-faire/>
  - 2026-12-12 Fuite de données MonClub : ce que doivent faire les clubs et associations sportives qui utilisent le logiciel, au 12 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-monclub-sportintech-clubs-associations-sportives-que-faire/>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …t; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## ico-uk — UK ICO breach notifications [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/ · recipe `sitemap https://ico.org.uk/sitemap/ --prefix https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/`
probe: failed — upstream HTTP 500
notes …ath, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page). The enforcement list stays a recipe: `fetch_source.py ico-uk enforcement 10`. | 2026-12-12 2026-12-12 intel run: ico.org.uk answered 'Website unavailable for essential maintenance' on every page (publisher-side maintenance, shell verdict); recipe unchanged, the next sweep re-probes it.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks.
131 article(s) an earlier fire's agents already saw are left out.
2026-12-12 17:24Z | Watson | watson.ch | de | Nestlé wurde gleich von drei Erpresserbanden bedroht – nun ist die Lage eskaliert → https://www.watson.ch/wirtschaft/schweiz/517482702-cyberangriff-auf-nestle-3-erpresserbanden-drohten-dann-eskalierte-es
2026-12-12 12:46Z | imTicker | imticker.ch | de | Massiver Hackerangriff auf drei europäische Airlines – über 575’000 Kunden betroffen → https://imticker.ch/massiver-hackerangriff-auf-drei-europaeische-airlines-ueber-575000-kunden-betroffen/
2026-12-12 12:00Z | Nau | nau.ch | de | Hacker stehlen Daten von 575'000 Fluggästen → https://www.nau.ch/news/europa/hacker-stehlen-daten-von-575000-fluggasten-67214657
2026-12-12 09:11Z | Watson | watson.ch | fr | Trump réagit face aux cyberattaques de l'administration américaine → https://www.watson.ch/fr/international/etats-unis/421313677-etats-unis-trump-reagit-face-aux-cyberattaques-de-l-administration
2026-12-12 08:39Z | HZ Insurance | hzinsurance.ch | de | Maryland ruft nach Cyberangriff den Notstand aus → https://www.hzinsurance.ch/insurance-news/koordinierter-und-von-ki-gestuetzter-cyberangriff/8j76pqh
2026-12-12 08:30Z | stgallen24 | stgallen24.ch | de | Cyberkriminelle greifen Ostschweizer Primarschule an
2026-12-12 08:26Z | 20 Minuten | 20min.ch | fr | Hiver et cyberattaques: Êtes-vous prêt pour une urgence en Suisse ? → https://www.20min.ch/fr/story/faites-le-test-hiver-cyberattaques-guerre-etes-vous-pret-en-cas-de-crise-103680738
2026-12-13 03:06Z | Vietnam.vn | vietnam.vn | de | Ransomware-Angriffe stören den Betrieb zahlreicher Apotheken in Griechenland.
2026-12-13 02:07Z | Defimedia | defimedia.info | fr | Une fuite de données expose les informations personnelles de 500 000 passagers de Ryanair → https://defimedia.info/une-fuite-de-donnees-expose-les-informations-personnelles-de-500-000-passagers-de-ryanair
2026-12-13 01:17Z | NeoTeo | neoteo.com | fr | Fuite de données chez HM Hospitales : que faire
2026-12-13 00:35Z | www.prudencia.media | prudencia.media | fr | Des cyberattaques touchent les ministères sociaux et la direction du Trésor
2026-12-12 23:29Z | L'Energeek | lenergeek.com | fr | Cyberattaque à Bercy : ce que l’on sait pour les entreprises de l’énergie → https://lenergeek.com/2026/12/13/cyberattaque-bercy-entreprises-energie-sanctions/
2026-12-12 23:20Z | Netz Trends | netz-trends.de | de | Britische Atomenergiebehörde: Hackerangriff gemeldet
2026-12-12 22:47Z | SuaraGarut.ID | suaragarut.id | de | Hackerangriff zwingt britische Atomenergiebehörde zum Abschalten von Microsoft-Diensten
2026-12-12 22:43Z | KarloBag.eu | karlobag.eu | de | Cyberangriff auf britische Atomenergiebehörde: Microsoft-Dienste abgeschaltet und interne Kommunikation gestört
2026-12-12 22:30Z | Enerzine | enerzine.com | fr | Bercy frappé à son tour, le Trésor coupe plusieurs services après une faille Microsoft → https://www.enerzine.com/cyberattaque-bercy-tresor-faille-microsoft/202439-2026-12
2026-12-12 21:57Z | Vietnam.vn | vietnam.vn | it | Un attacco informatico interrompe i servizi pubblici nella Repubblica Ceca. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-12 21:40Z | Südtirol News | suedtirolnews.it | de | Südtirol kämpft mit Cyberangriff → https://www.suedtirolnews.it/chronik/suedtirol-kaempft-mit-cyberangriff
2026-12-12 21:20Z | TF1 Info | tf1info.fr | fr | Bercy annonce avoir subi une nouvelle cyberattaque visant le Trésor, deux autres ministères visés → https://www.tf1info.fr/justice-faits-divers/deja-epingle-pour-manquements-par-la-cnil-bercy-annonce-avoir-subi-une-nouvelle-cyberattaque-visant-le-tresor-2481553.html
2026-12-12 20:54Z | Les Dernières Nouvelles d'Alsace | dna.fr | fr | Cybersécurité. Une nouvelle cyberattaque vise le ministère de l'Economie, celui de la Santé et du Travail
2026-12-12 20:47Z | ORF | orf.at | de | Hackerangriff auf britische Atombehörde → https://orf.at/stories/3450861/
2026-12-12 20:44Z | Deutschlandfunk | deutschlandfunk.de | de | Cyberkriminalität - Hacker erbeuten Daten von 575.000 "Billigflieger"-Kunden (not among the 884 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-12 20:23Z | Linformatique.org | linformatique.org | fr | Deloitte révèle un piratage interne touchant la paie de ses salariés → https://www.linformatique.org/deloitte-piratage-interne-donnees-paie-salaries/
2026-12-12 20:12Z | agenzia giornalistica opinione | agenziagiornalisticaopinione.it | it | Attacco informatico alla Provincia, salvi i dati sanitari
2026-12-12 20:07Z | KarloBag.eu | karlobag.eu | fr | EVE Online : fuite de données et identité des joueurs
2026-12-12 19:57Z | Spiegel | spiegel.de | de | Großbritannien: Atomenergiebehörde meldet Hackerangriff → https://www.spiegel.de/netzwelt/netzpolitik/grossbritannien-atomenergiebehoerde-meldet-hackerangriff-a-4fe06459-5a4a-4b0a-bbdd-4f13a6ce8c37#ref=rss
2026-12-12 19:55Z | ComputerBase | computerbase.de | de | EVE Online und Vanguard gehackt: Datendiebstahl legt Identität von Spielern offen → https://www.computerbase.de/news/gaming/eve-online-und-vanguard-gehackt-datendiebstahl-legt-identitaet-von-spielern-offen.100790/
2026-12-12 19:52Z | Vietnam.vn | vietnam.vn | fr | Bill Gates met en garde contre le risque de cyberattaques hebdomadaires en 2027 et propose la création d'un organisme de réglementation de l'IA. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-12 19:48Z | Alto Adige | altoadige.it | it | Attacco informatico alla Provincia, nessuna perdita di dati in sanità → https://www.altoadige.it/cronaca/attacco-informatico-alla-provincia-prosegue-il-ripristino-nessuna-perdita-di-dati-in-sanita-rrcdfcjw
2026-12-12 19:41Z | Cyberattaque.org | cyberattaque.org | fr | Les hackers du CHU de Bordeaux s’attaquent à Cegedim et menacent les données médicales
2026-12-12 19:36Z | tagesschau.de | tagesschau.de | de | Mehrere Fluggesellschaften werden Ziel von Cybervorfällen → https://www.tagesschau.de/tagesschau_20_uhr/video-1700288.html
2026-12-12 19:35Z | TecnoAndroid | tecnoandroid.it | it | AGCO, attacco informatico a PTx: impianti fermi e ordini slittano → https://www.tecnoandroid.it/news/agco-attacco-informatico-a-ptx-impianti-fermi-e-ordini-slittano-2029144/
2026-12-12 19:23Z | La Discussione | ladiscussione.com | it | Cyberattacco a Woolworths, la crisi arriva nei campi: raccolti respinti e agricoltori in difficoltà → https://ladiscussione.com/477226/esteri/cyberattacco-woolworths-crisi/
2026-12-12 19:15Z | Bolzano Quotidiano | bolzanoquotidiano.it | it | Attacco informatico in Alto Adige: istituzioni al lavoro per rafforzare la sicurezza e ripristinare i servizi
2026-12-12 19:14Z | Les Echos | lesechos.fr | fr | Bercy de nouveau touché par une cyberattaque → https://www.lesechos.fr/economie-france/budget-fiscalite/bercy-de-nouveau-touche-par-une-cyberattaque-2267623
2026-12-12 19:07Z | RaiNews | rainews.it | de | Nach Cyberangriff auf Landesseiten: "Mehr in Schutz investieren"
2026-12-12 18:54Z | Vietnam.vn | vietnam.vn | fr | Fuite des informations de passeport de Bill Gates, Sam Altman et de nombreuses autres célébrités. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-12 18:54Z | Challenges | challenges.fr | fr | Ce que l’on sait des cyberattaques sur trois ministères → https://www.challenges.fr/economie/ce-que-lon-sait-de-la-nouvelle-cyberattaque-a-bercy-a-la-direction-generale-du-tresor_647560
2026-12-12 18:52Z | Sud Ouest | sudouest.fr | fr | Cyberattaques : les ministères de l’Économie, de la Santé et du Travail ciblés, une cellule de crise activée, aucune revendication → https://www.sudouest.fr/economie/cybersecurite/cyberattaque-de-bercy-la-direction-generale-du-tresor-visee-par-une-nouvelle-intrusion-31895338.php
2026-12-12 18:49Z | ANSA | ansa.it | it | Attacco informatico alla Provincia di Bolzano, prosegue la messa in sicurezza (not among the 44 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-12 18:47Z | Martin Cid Magazine | de.martincid.com | de | Datenleck bei Ryanair legt 500.000 Buchungscodes offen, auch Jet2 ist betroffen → https://de.martincid.com/technologie-2/datenleck-bei-ryanair-legt-500-000-buchungscodes-offen-auch-jet2-ist-betroffen/
2026-12-12 18:47Z | Martin Cid Magazine | fr.martincid.com | fr | Fuite de données chez Ryanair, 500 000 numéros de réservation exposés et Jet2 touchée → https://fr.martincid.com/technologie/fuite-de-donnees-chez-ryanair-500-000-numeros-de-reservation-exposes-et-jet2-touchee/
2026-12-12 18:45Z | fuldainfo.de | fuldainfo.de | de | Cyberangriff auf Alsbach-Hähnlein: Hacker stehlen sensible Bürgerdaten → https://www.fuldainfo.de/cyberangriff-auf-alsbach-haehnlein-hacker-stehlen-sensible-buergerdaten/
2026-12-12 18:44Z | Orange Actualités | actu.orange.fr | fr | Cyberattaque : trois compagnies aériennes, dont Ryanair, touchées par une fuite de données massive
2026-12-12 18:30Z | italien.news | italien.news | de | Cyberangriff: Südtirol sichert IT-Systeme und Dienste ab

# Victim channels behind covered incidents — 2 changed of 18 watched (0 seeded, 0 unreadable, 14 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://www.softwareok.com/?Download=Q-Dir
entries 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat · +47/−4 lines since 2026-12-12T0356Z-intel (2026-12-12)
  + | [**... Various old versions**](https://www.softwareok.com/?Download=OLD) **[... All Freeware Downloads from SoftwareOK.com](https://www.softwareok.com/?Download=All)** **[... Windows 10, 8.1, ... legally download ISOs!
  + title: Download Q-Dir
  + description: Download Q-Dir 12.88 Windows Freeware, the official download page for Q-Dir from the developer page! - The Quad Explorer
  + tags: ['Download', 'Q-Dir', 'Version', '12.88', 'Windows', 'Freeware', 'Officially', 'page', 'developer - The Quad Explorer']
  + | |
  + | | |
  + | [>> ☕ Buy SoftwareOK a Coffee ☕ \<\<](https://www.softwareok.com/?paypal) |
  + | [Home](https://www.softwareok.com/) \| [Thanks](https://www.softwareok.com/?seite=Thanks) \| [Contact](https://www.softwareok.com/?seite=Kontakt) \| [Link me](https://www.softwareok.com/?seite=Link_to_SoftwareOK) \| [F
  + … 39 more added lines (read the cached page)

## https://www.softwareok.com/?seite=Freeware/Q-Dir/History
entries 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat · +5/−2 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + date_modified: "2026-12-12" # time itemprop=dateModified
  + Update on: 12 December 2026
  + **•**Q-Dir language files have been updated
  + **New in version 12.88 // 12 December 2026**
  + **•**Further adjustments and corrections in Quad-Explorer for Windows 11

Re-rendered (re-seeded, not compared): https://infomaniakstatus.com/fr/l1jPWM4PEW (2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily); https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20 (2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix)

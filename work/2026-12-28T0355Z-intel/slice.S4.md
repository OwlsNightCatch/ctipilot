# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Which outages without an attacker clear PD-11(c) as your definition states it? Return who rules out an attack and as of when, the start and end, and what the public could not use. Suppliers of the attack surface (the definition's § Attack surface duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, attack surface) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, with the neighbour public-sector list the planner runs beside it, then `news-search` for a named lead, `--country` for a neighbour story that list lacks, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 12 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-27 Vodafone data breach exposes banking details of some UK customers <https://www.bleepingcomputer.com/news/security/vodafone-data-breach-exposes-banking-details-of-some-uk-customers/>
  - 2026-12-27 Rogers warns of data breach impacting internet and TV customers <https://www.bleepingcomputer.com/news/security/rogers-warns-of-data-breach-impacting-internet-and-tv-customers/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-27 FreakHosting LTD security breach: entire customer database copied (1) <https://databreaches.net/2026/12/27/freakhosting-ltd-security-breach-entire-customer-database-copied/>
  - 2026-12-27 Computer Crime Penalties: Maximum Prison Terms for Hacking by Country <https://databreaches.net/2026/12/27/computer-crime-penalties-maximum-prison-terms-for-hacking-by-country/>
  - 2026-12-27 Research data at several Chinese universities lost forever to ransomware, emergency campus notice says <https://databreaches.net/2026/12/27/research-data-at-several-chinese-universities-lost-forever-to-ransomware-emergency-campus-notice-says/>
  - 2026-12-27 Orlando Health confirms disruption caused by AI-powered ARTEX cyberattack <https://databreaches.net/2026/12/27/orlando-health-confirms-disruption-caused-by-ai-powered-artex-cyberattack/>
  - 2026-12-27 Rajasthan: More than 120 government websites shut over cyber attack threat <https://databreaches.net/2026/12/27/rajasthan-more-than-120-government-websites-shut-over-cyber-attack-threat/>
  - 2026-12-27 Cyberattack disrupts access to Springer Nature publications worldwide <https://databreaches.net/2026/12/27/cyberattack-disrupts-access-to-springer-nature-publications-worldwide/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`, probed as `ransomware-live claims --country CH --count 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-27 Wasp claims Ville de Lausanne (CH, Government & Defense) <https://www.ransomware.live/id/VmlsbGUgZGUgTGF1c2FubmVAV2FzcA==>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 11 unseen in-window item(s)
  - 2026-12-28 Fédération Wallonie-Bruxelles <https://frenchbreaches.com/alertes/federation-wallonie-bruxelles-cyberattaque-services-my6h35xl0qaylik59b1g>
  - 2026-12-27 Equans Belux (via Basware) <https://frenchbreaches.com/alertes/equans-bouygues-cyberattaque-basware-fuite-donnees-bancaires-my69c7croa2dsz8w7ce>
  - 2026-12-27 Ville de Yerres (Mairie) <https://frenchbreaches.com/alertes/yerres-piratage-mairie-fuite-donnees-enfants-iban-my690pazau13bw1iy6u>
  - 2026-12-27 Deboisec (via Arobases) <https://frenchbreaches.com/alertes/deboisec-cyberattaque-fuite-donnees-clients-arobases-my6658bsc7p6wivw2m>
  - 2026-12-27 Déco PLV (via Arobases) <https://frenchbreaches.com/alertes/decoplv-cyberattaque-fuite-donnees-clients-arobases-my662x4fav2rr9s52vm>
  - 2026-12-27 Urgence Visite Médicale <https://frenchbreaches.com/alertes/permis-conduire-piratage-urgence-visite-medicale-fuite-donnees-my65aoh1q2rk61lopfj>
  - 2026-12-27 CMTRA <https://frenchbreaches.com/alertes/cmtra-piratage-fuite-donnees-1779-mots-de-passe-my656jqxyrht8auzjwk>
  - 2026-12-27 Twimmo <https://frenchbreaches.com/alertes/twimmo-piratage-immobilier-1-2-million-donnees-cartes-identite-my64yaxtije02phgwq>
  - 2026-12-27 SOWELL (via D-EDGE) <https://frenchbreaches.com/alertes/sowell-piratage-reservations-hotels-arnaque-whatsapp-2027-my6012jqbauga4vjuv5>
  - 2026-12-27 Savoir Faire & Découverte <https://frenchbreaches.com/alertes/savoir-faire-decouverte-piratage-50000-donnees-mots-de-passe-my644cq2r33ovivx5q>
  - 2026-12-27 Sephora <https://frenchbreaches.com/alertes/sephora-cyberattaque-fuite-donnees-clients-francais-my5uczv7yj8g6026i9a>
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 majicaのポイント不正付与についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/28/005831>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-27T16:23Z: read the listing for what the source published between the lookback start and then
  - 2026-12-27 Ville de Yerres : fuite de données revendiquée, environ 36 000 personnes <https://fuitesinfos.fr/article/2026-12-27-ville-de-yerres>
  - 2026-12-27 CMTRA : fuite de données revendiquée visant environ 1 700 personnes <https://fuitesinfos.fr/article/2026-12-27-cmtra-centre-des-musiques-traditionnelles-rhone-alpes>
  - 2026-12-27 Deboisec : fuite de données revendiquée visant environ 4 170 clients <https://fuitesinfos.fr/article/2026-12-27-deboisec>
  - 2026-12-27 Déco PLV : fuite de données revendiquée portant sur 2 829 comptes clients <https://fuitesinfos.fr/article/2026-12-27-deco-plv>
  - 2026-12-27 Twimmo : fuite de données revendiquée visant des clients d'agences immobilières <https://fuitesinfos.fr/article/2026-12-27-twimmo>
  - 2026-12-27 Urgence Visite Médicale : fuite revendiquée visant environ 1 400 personnes <https://fuitesinfos.fr/article/2026-12-27-urgence-visite-medicale>
  - 2026-12-27 Grande Loge de France : fuite revendiquée de plus de 37 000 documents <https://fuitesinfos.fr/article/2026-12-27-grande-loge-de-france>
  - 2026-12-27 Sowell : faux messages WhatsApp et fuite de données d'origine inconnue <https://fuitesinfos.fr/article/2026-12-27-sowell-hotels-et-residences>
  - 2026-12-27 L'Assurance retraite : environ 370 000 bénéficiaires touchés par une fuite de données <https://fuitesinfos.fr/article/2024-09-13-l-assurance-retraite>
  - 2026-12-27 Savoir-faire et Découverte : fuite de données revendiquée, mots de passe exposés <https://fuitesinfos.fr/article/2026-12-27-savoir-faire-et-decouverte>
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-27 Windows 11 27H2: Native NVMe-Unterstützung und mehr <https://borncity.com/blog/2026/12/28/windows-11-27h2-native-nvme-unterstuetzung-und-mehr/>
  - 2026-12-27 ECC-Umstellung bei smc-kt-Karten; Kulanzfrist bis 31.03.2027 <https://borncity.com/blog/2026/12/28/ecc-umstellung-bei-smc-kt-karten-kulanzfrist-bis-31-03-2027/>
  - 2026-12-27 IT-Dienstleister Adesso Opfer eines Cyberangriffs (Dezember 2026) <https://borncity.com/blog/2026/12/27/it-dienstleister-adesso-opfer-eines-cyberangriffs-dezember-2026/>
  - 2026-12-27 Sicherheitsvorfall/Datenabfluss bei Plusnet (Dez. 2026) <https://borncity.com/blog/2026/12/27/sicherheitsvorfall-datenabfluss-bei-plusnet/>
  - 2026-12-27 Kryptobörse Coinbase gehackt; Millionen Euro Schaden <https://borncity.com/blog/2026/12/27/kryptoboerse-coinbase-gehackt-millionen-euro-schaden/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 1 unseen in-window item(s)
  - 2026-12-27 Négoce: Genève face au défi des recettes fiscales fluctuantes <https://www.tdg.ch/negoce-geneve-face-au-defi-des-recettes-fiscales-fluctuantes-520031132841>
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 39 unseen in-window item(s) · the 16 with a security word in the title lead, newest first within each group
  - 2026-12-27 Fuite de données XEFI Grand Lyon revendiquée : ce que vérifient les clients du prestataire <https://www.dpo-partage.fr/fuite-donnees-xefi-grand-lyon-revendiquee/>
  - 2026-12-27 Fuite de données Limova revendiquée : ce que vérifient les entreprises clientes <https://www.dpo-partage.fr/fuite-donnees-limova-revendiquee/>
  - 2026-12-27 Fuite de données FreakHosting confirmée : ce que vérifient les entreprises clientes <https://www.dpo-partage.fr/fuite-donnees-freakhosting-confirmee/>
  - 2026-12-27 Fuite de données à la mairie de Yerres revendiquée : ce que vérifient les partenaires <https://www.dpo-partage.fr/fuite-donnees-mairie-yerres-revendiquee/>
  - 2026-12-27 Fuite de données Déco PLV revendiquée : ce que vérifient les entreprises clientes de la boutique <https://www.dpo-partage.fr/fuite-donnees-deco-plv-revendiquee/>
  - 2026-12-27 Fuite de données Deboisec revendiquée : ce que vérifient les entreprises clientes de la boutique <https://www.dpo-partage.fr/fuite-donnees-deboisec-revendiquee/>
  - 2026-12-27 Fuite de données Urgence Visite Médicale revendiquée : ce que vérifient médecins agréés, auto-écoles et employeurs <https://www.dpo-partage.fr/fuite-donnees-urgence-visite-medicale-revendiquee/>
  - 2026-12-27 Fuite de données du CMTRA revendiquée : mots de passe des comptes du site, ce que vérifient partenaires et adhérents <https://www.dpo-partage.fr/fuite-donnees-cmtra-revendiquee/>
  - 2026-12-27 Fuite de données Twimmo revendiquée : ce que vérifient les agences immobilières clientes <https://www.dpo-partage.fr/fuite-donnees-twimmo-revendiquee/>
  - 2026-12-27 Fuite de données de Savoir-faire et Découverte revendiquée : ce que vérifient entreprises et financeurs <https://www.dpo-partage.fr/fuite-donnees-savoir-faire-et-decouverte-revendiquee/>
  - 2026-12-27 Fuite de données de la Grande Loge de France revendiquée : ce que vérifient loges et associations partenaires <https://www.dpo-partage.fr/fuite-donnees-grande-loge-de-france-revendiquee/>
  - 2026-12-27 Cyberattaque d’Apex Group revendiquée par Mimori : ce que vérifient sociétés de gestion et family offices <https://www.dpo-partage.fr/cyberattaque-apex-group-revendiquee-mimori/>
  - … 27 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …t; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## linformatique-org — Linformatique.org [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.linformatique.org · feed https://www.linformatique.org/feed/
probe: new, 43 unseen in-window item(s) · the 5 with a security word in the title lead, newest first within each group
  - 2026-12-27 Fuite en Belgique, faut-il bloquer sa carte d’identité <https://www.linformatique.org/belgique-fuite-donnees-bloquer-carte-identite-doc-stop-safeonweb/>
  - 2026-12-27 Des hackers ciblent les yachts de luxe et leurs propriétaires <https://www.linformatique.org/cyberattaques-yachts-luxe-chantage-cameras-courtiers-monaco/>
  - 2026-12-27 Le Galaxy S27 Ultra fuite avec cinq coloris et une sortie tôt <https://www.linformatique.org/galaxy-s27-ultra-cinq-coloris-aqua-blue-raspberry-fevrier-2027/>
  - 2026-12-27 Le cabinet d’avocat de Sarkozy et Durov subit une cyberattaque <https://www.linformatique.org/cabinet-avocat-sarkozy-durov-cyberattaque/>
  - 2026-12-27 Un coffret d’accessoires Marvel Rivals fuite déjà sur Switch 2 <https://www.linformatique.org/marvel-rivals-switch-2-accessoire-fuite/>
  - 2026-12-27 Sauvegarder Vikunja et réparer failed to fetch ou le CORS <https://www.linformatique.org/sauvegarder-vikunja-reparer-failed-to-fetch-securite/>
  - 2026-12-27 Configurer OIDC, CalDAV et serveur MCP dans Vikunja v2.9 <https://www.linformatique.org/configurer-oidc-caldav-mcp-vikunja-taches/>
  - 2026-12-27 Installer Vikunja v2.9 avec Docker, PostgreSQL et Cosign <https://www.linformatique.org/installer-vikunja-docker-postgresql-cosign-cors/>
  - … 35 more: `python3 tools/plan_sweep.py <run-id> --items linformatique-org`
notes …ournalism. Promote to active after 3 contributing runs. | 2026-12-24 2026-12-24T0355Z-intel: content verdict flagged no security vocabulary because the feed is general IT news; scoped as general-news.

## hn-incident-notices — Hacker News incident titles (hnrss.org) [standard/candidate, new, lookback 26 h, rss, rel D]
url https://news.ycombinator.com/newest · feed https://hnrss.org/newest?q=%22security+incident%22+OR+breach+OR+hacked+OR+compromised+OR+backdoor&points=20&search_attrs=title&count=30
probe: new, 1 unseen in-window item(s)
  - 2026-12-27 Popular Torrent Site EZTV Hacked, TV Shows Replaced with Windows Malware <https://torrentfreak.com/popular-torrent-site-eztv-hacked-tv-shows-replaced-with-windows-malware/>
notes … own incident notices within the hour or two (ZeroTier 2026-12-25T02:49Z, 66 minutes before the fire that missed it, anacron 2026-12-24T19:48Z). About one matching title a day, many of them off topic.

## bluewin-ch-schweiz — blue News (bluewin.ch), Schweiz section, Keystone-SDA wire text [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.bluewin.ch/de/news/schweiz/
notes …e section page is a navigation shell and the host serves no RSS (the usual feed paths answer 404), so discovery is through `news-search --country CH --resolve`. Wire text, so reliability B (agency copy of first-hand statements). | 2026-12-21 (2026-12-21T0355Z-intel): promoted candidate to active, cited by published entries from 5 distinct runs (latest 2026-12-18T0355Z-intel; sources.promotion_due)

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour story the neighbour public-sector list below lacks (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
27 article(s) an earlier fire's agents already saw are left out.
2026-12-27 14:21Z | Le Temps | letemps.ch | fr | En vidéo – La BCE conseille de garder du cash chez soi, face à l’explosion des cyberattaques contre les banques (not among the 212 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-27 09:30Z | Radio LFM | lfm.ch | fr | Cyberattaques: avec l'IA, changement de paradigme pour le Canton → https://www.lfm.ch/actualite/suisse/romandie/vaud/lausanne/cyberattaques-avec-lia-changement-de-paradigme-pour-le-canton/
2026-12-27 09:04Z | 20 Minuten | 20min.ch | fr | Cyberattaques : les yachts de luxe sous la menace des pirates informatiques → https://www.20min.ch/fr/story/cyberattaques-les-pirates-des-caraibes-ont-troque-le-sabre-contre-le-clavier-103692154
2026-12-27 08:50Z | s2pmag | s2pmag.ch | fr | Actualité high-tech du 27 décembre 2026 : l’IA au cœur des cyberattaques, SK Hynix accélère et Meta sous pression → https://s2pmag.ch/actualite-high-tech-du-27-decembre-2026-lia-au-coeur-des-cyberattaques-sk-hynix-accelere-et-meta-sous-pression/
2026-12-27 07:54Z | 24 Heures | 24heures.ch | fr | Avec les cyberattaques, faut-il garder du cash à la maison? → https://www.24heures.ch/cyberattaques-faut-il-garder-du-cash-a-la-maison-956505240429
2026-12-27 04:30Z | NZZ | nzz.ch | de | Ihre Bank könnte 2027 gehackt werden – Sicherheitsvorkehrungen im Überblick → https://www.nzz.ch/wirtschaft/71-im-kommenden-jahr-koennte-ihre-bank-opfer-eines-cyberangriffs-werden-und-dann-gilt-der-gute-alte-grundsatz-nur-bares-ist-wahres-ld.10094489
2026-12-27 03:05Z | Nau.ch | nau.ch | de | Hacker erpressen Superreiche auf ihren Yachten → https://www.nau.ch/news/europa/hacker-erpressen-superreiche-auf-ihren-yachten-67219516
2026-12-28 03:50Z | Trending Topics | trendingtopics.eu | de | Cyber-Attacke bei Mistral: User erst nach 50 Tagen informiert
2026-12-28 03:42Z | KarloBag.eu | karlobag.eu | de | Maybank Singapore: Cyberangriff und unbefugte Überweisungen
2026-12-28 03:34Z | AD HOC NEWS | ad-hoc-news.de | de | LG CNS-Aktie: Datenleck im Supportsystem am 28. Dezember 2026 → https://www.ad-hoc-news.de/boerse/news/nebenwerte/lg-cns-aktie-datenleck-im-supportsystem-am-28-dezember-2026/70703763
2026-12-28 03:00Z | Lausitzer Rundschau | lr-online.de | de | Cyberangriff auf Lübben: So will Brandenburg seine Städte besser schützen → https://www.lr-online.de/lausitz/luebben/cyberangriff-auf-luebben-so-will-brandenburg-seine-staedte-besser-schuetzen-79890725.html
2026-12-28 02:55Z | AD HOC NEWS | ad-hoc-news.de | de | Jaccs-Aktie: Datenleck am 23. Dezember betrifft 32.622 Datensätze → https://www.ad-hoc-news.de/boerse/news/nebenwerte/jaccs-aktie-datenleck-am-23-dezember-betrifft-32-622-datensaetze/70703719
2026-12-28 02:49Z | LSi Africa | lsi-africa.com | fr | Cybercriminalité : la BOAD victime d’une attaque par rançongiciel
2026-12-28 02:46Z | Handelsblatt | handelsblatt.com | de | Cyberangriff: Südkorea – Datenleck bei Samsung nach Hackerangriff auf Zulieferer
2026-12-28 02:44Z | SZ.de | sueddeutsche.de | de | Südkorea: Datenleck bei Samsung nach Hackerangriff auf Zulieferer - Wirtschaft - SZ.de
2026-12-28 02:40Z | MarketScreener Schweiz | ch.marketscreener.com | de | Malaysias Maybank schränkt nach Cyberangriff das Online-Banking in Singapur ein
2026-12-28 02:40Z | MarketScreener Deutschland | de.marketscreener.com | de | Malaysias Maybank schränkt nach Cyberangriff das Online-Banking in Singapur ein
2026-12-28 02:34Z | MarketScreener Deutschland | de.marketscreener.com | de | Cyberangriff in Singapur führte zu nicht autorisierten Überweisungen, erklärt Malayan Banking
2026-12-28 02:29Z | TradingView | de.tradingview.com | de | Südkorea: Datenleck bei Samsung nach Hackerangriff auf Zulieferer
2026-12-28 02:15Z | Vietnam.vn | vietnam.vn | de | Hacker drangen in die polizeilichen Geheimdienstsysteme Neuseelands ein.
2026-12-28 02:04Z | Vietnam.vn | vietnam.vn | de | Singapur: Cyberangriff auf Maybank, zahlreiche Kunden erhalten unautorisierte Geldüberweisungen.
2026-12-28 02:00Z | 재경일보 | news.jkn.co.kr | de | Webzen: Datenleck bei globalen „MU“-Diensten – IDs und E-Mails offengelegt → https://news.jkn.co.kr/editions/german/post/1202323
2026-12-28 02:00Z | 재경일보 | news.jkn.co.kr | fr | Fuite de données personnelles sur les services mondiaux de Webzen pour « MU » : identifiants et adresses e-mail exposés → https://news.jkn.co.kr/editions/french/post/1202322
2026-12-28 01:46Z | Vietnam.vn | vietnam.vn | fr | Singapour : Une cyberattaque cible Maybank, de nombreux clients reçoivent des virements non autorisés.
2026-12-28 01:40Z | Actufinance | actufinance.fr | fr | Nexi : piratage touchant 42 000 transactions bancaires
2026-12-28 01:28Z | KarloBag.eu | karlobag.eu | de | Bunnings weitet Warnung vor möglichem Datenleck aus
2026-12-28 01:01Z | Radio-Canada | ici.radio-canada.ca | fr | Cyberattaques facilitées par l’IA : à quoi s’attendre pour 2027?
2026-12-28 00:47Z | BruxellesToday | bruxellestoday.be | fr | Encore une cyberattaque : HelloFresh victime d’un vol de données de clients à l’aide de l’intelligence artificielle
2026-12-28 00:32Z | Libnanews | libnanews.com | fr | Cyberattaque : Mistral AI confirme un accès non autorisé à des environnements Vibe → https://libnanews.com/cyberattaque-mistral-ai-confirme-un-acces-non-autorise-a-des-environnements-vibe/
2026-12-28 00:28Z | French Breaches | frenchbreaches.com | fr | Maisons connectées : Loxone piraté, plus de 200 Go de données revendiqués → https://frenchbreaches.com/blog/loxone-cyberattaque-fuite-donnees-maisons-connectees
2026-12-28 00:12Z | Vietnam.vn | vietnam.vn | it | Il sistema bancario greco è stato preso di mira da un attacco informatico basato sull'intelligenza artificiale. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-28 00:01Z | Nacionale | nacionale.com | de | Cyberangriff auf Vodafone: Sind Kunden in Deutschland betroffen? Bisher ist nur Großbritannien gemeldet
2026-12-27 23:51Z | Vietnam.vn | vietnam.vn | fr | Le système bancaire grec a été la cible d'une cyberattaque utilisant l'intelligence artificielle. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-27 23:50Z | Vietnam.vn | vietnam.vn | de | Das griechische Bankensystem wurde Ziel eines KI-gestützten Cyberangriffs. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-27 23:50Z | 재경일보 | news.jkn.co.kr | fr | Fuite de données personnelles de 4 507 employés de Toss : un pirate accède aux outils internes → https://news.jkn.co.kr/editions/french/post/1201814
2026-12-27 23:48Z | French Breaches | frenchbreaches.com | fr | Barcelone : la célèbre Sagrada Família visée par une cyberattaque présumée → https://frenchbreaches.com/blog/sagrada-familia-barcelone-cyberattaque-piratage
2026-12-27 23:43Z | L-Post | lpost.be | fr | La Fédération Wallonie-Bruxelles est à son tour touchée par « un incident majeur de cybersécurité » → https://lpost.be/la-federation-wallonie-bruxelles-est-a-son-tour-touchee-par-un-incident-majeur-de-cybersecurite/
2026-12-27 23:42Z | Le Journal de Montréal | journaldemontreal.com | fr | Cyberattaques qui se multiplient: comment protéger ses renseignements personnels? → https://www.journaldemontreal.com/2026/12/27/cyberattaques-qui-se-multiplient-comment-proteger-ses-renseignements-personnels
2026-12-27 23:35Z | French Breaches | frenchbreaches.com | fr | Coinbase piraté : plus de 80 millions de dollars auraient été dérobés au géant des cryptomonnaies → https://frenchbreaches.com/blog/coinbase-cyberattaque-piratage-vol-80-millions-dollars
2026-12-27 23:32Z | MarketScreener Deutschland | de.marketscreener.com | de | Vodafone meldet Zugriff auf Kundendaten bei Cyberangriff
2026-12-27 23:32Z | MarketScreener Schweiz | ch.marketscreener.com | de | Vodafone meldet Zugriff auf Kundendaten bei Cyberangriff
2026-12-27 23:32Z | French Breaches | frenchbreaches.com | fr | Un géant des newsletters aux 400 000 clients piraté : des données personnelles compromises → https://frenchbreaches.com/blog/cleverreach-cyberattaque-piratage-fuite-donnees-newsletters
2026-12-27 23:31Z | TVA Nouvelles | tvanouvelles.ca | fr | Cyberattaques qui se multiplient: comment protéger ses renseignements personnels? → https://www.tvanouvelles.ca/2026/12/27/cyberattaques-qui-se-multiplient-comment-proteger-ses-renseignements-personnels
2026-12-27 23:31Z | French Breaches | frenchbreaches.com | fr | Dataiku : le géant français de l'intelligence artificielle victime d'un piratage de données → https://frenchbreaches.com/blog/dataiku-cyberattaque-piratage-donnees-clients
2026-12-27 23:23Z | Netz Trends | netz-trends.de | de | Vodafone-Cyberangriff: Unter 25.000 Kunden in Großbritannien sollen betroffen sein

## Neighbour public-sector sweep (run by the planner: Google News DE, AT, FR, IT editions, the window only)
Incident headlines naming a municipality, a regional government, a university, a hospital or a public-sector IT supplier in a neighbour country, newest first. Such a victim shows a pattern the constituency shares (a supplier serving many authorities, a university portal), so weigh each against PD-11 before you drill it, and claim it first. A line marked `[covered? …]` names an in-window entry.
34 article(s) an earlier fire's agents already saw are left out.
26 headline(s) naming no cyber incident in the title, or from a home-country outlet the press sweep above lists, are left out.
2026-12-28 01:55Z | Vietnam.vn | vietnam.vn | DE | Asien wird während der Feiertage zum Jahresende mit einer Welle groß angelegter Cyberangriffe konfrontiert sein.
2026-12-27 23:20Z | French Breaches | frenchbreaches.com | FR | Fédération Wallonie-Bruxelles : une cyberattaque confirmée → https://frenchbreaches.com/alertes/federation-wallonie-bruxelles-cyberattaque-services-my6h35xl0qaylik59b1g
2026-12-27 21:53Z | Les Affaires | lesaffaires.com | FR | Cyberattaques: les entreprises jouent avec le feu → https://www.lesaffaires.com/bourse/economie/cyberattaques-les-entreprises-jouent-avec-le-feu/
2026-12-27 21:12Z | Agenparl | agenparl.eu | IT | Africa occidentale, attacco ransomware alla BOAD: confermata la divulgazione non autorizzata di dati → https://agenparl.eu/2026/12/27/africa-occidentale-attacco-ransomware-alla-boad-confermata-la-divulgazione-non-autorizzata-di-dati/
2026-12-27 21:08Z | HiTech.Expert | expert.com.ua | FR | Cyberattaque contre Orlando Health : l’hôpital passe temporairement aux dossiers papier
2026-12-27 21:08Z | HiTech.Expert | expert.com.ua | IT | Attacco informatico a Orlando Health: l'ospedale passa temporaneamente alle cartelle cliniche cartacee.
2026-12-27 20:59Z | BornCity | borncity.com | DE | IT-Dienstleister Adesso Opfer eines Cyberangriffs (Dezember 2026)Borns IT- und Windows-Blog (not among the 218 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-27 20:07Z | Agenparl | agenparl.eu | IT | Vodafone sotto attacco informatico nel Regno Unito: coinvolti meno di 25.000 clienti, servizi di comunicazione operativi → https://agenparl.eu/2026/12/27/vodafone-sotto-attacco-informatico-nel-regno-unito-coinvolti-meno-di-25-000-clienti-servizi-di-comunicazione-operativi/
2026-12-27 20:00Z | DHnet | dhnet.be | FR | Bonne nouvelle pour les étudiants en blocus après la cyberattaque: la plateforme Blackboard devrait être disponible dans les 24 à 36 heures → https://www.dhnet.be/actu/belgique/2026/12/27/bonne-nouvelle-pour-les-etudiants-en-blocas-apres-la-cyberattaque-la-plateforme-blackboard-devrait-etre-disponible-dans-les-24-a-36-heures-YS7GYFYYLRBUBERBMAQLQNC7TM/
2026-12-27 19:50Z | French Breaches | frenchbreaches.com | FR | Cyberattaque : ENGIE Belgique alerte ses clients sur les risques de fausses factures → https://frenchbreaches.com/blog/engie-belgique-cyberattaque-facturation-electronique-donnees-clients
2026-12-27 19:22Z | Blogspan.net Presse | blogspan.net | AT | Plusnet: Datendiebstahl beim Provider, Portal offline → https://www.blogspan.net/plusnet-cyberangriff-kundendaten-zugaenge-tauschen/
2026-12-27 19:09Z | Agenparl | agenparl.eu | IT | Attacco informatico alla banca digitale greca Snappi: a rischio i dati di oltre 20.700 clienti → https://agenparl.eu/2026/12/27/attacco-informatico-alla-banca-digitale-greca-snappi-a-rischio-i-dati-di-oltre-20-700-clienti/
2026-12-27 19:00Z | 24matins | 24matins.fr | FR | Les cyberattaques dopées à l’IA mettent Cloudflare sous pression → https://www.24matins.fr/les-cyberattaques-dopees-a-lia-mettent-cloudflare-sous-pression-1426562
2026-12-27 18:57Z | Agenparl | agenparl.eu | IT | Francia, attacco informatico al Comune di La Ciotat: a rischio migliaia di dati personali → https://agenparl.eu/2026/12/27/francia-attacco-informatico-al-comune-di-la-ciotat-a-rischio-migliaia-di-dati-personali/
2026-12-27 17:51Z | AktienCheck.de | aktiencheck.de | AT | Vodafone Aktie: Cyberangriff bestätigt, London hat zu

# Victim channels behind covered incidents — 2 changed of 23 watched (0 seeded, 3 unreadable, 18 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://status.ivanticloud.com/incidents/7s1snlgcr914
entries 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · +15/−5 lines since 2026-12-27T0355Z-intel (2026-12-27)
  + <meta name="issued" content="1798430128">
  + <form id="subscribe-form-email" action="/subscriptions/new-email" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="EjNjocrnndbnYatFn24sAdPZOWPRUDHA_fbieT9Axm2n
  + <form id="subscribe-form-sms" action="/subscriptions/new-sms" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="pyqvAIMrSaQhuMbi_GMVsc7T7hkPVlLZ38q4njMNoncSmlh_
  + <form id="subscribe-form-webhook" action="/subscriptions/webhook.json" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="ZaiOneksoIxGfGLQjD86T2J3XKuRiVC3t0hvBoJ
  + <span class="whitespace-pre-wrap">To ensure we can continue providing timely updates, we are moving communications for this ongoing service disruption to a new incident notification.<br><br>This is a continuation of the 
  + Posted <span class="ago" data-datetime-unix="1798374200000"></span>Dec <var data-var='date'>27</var>, <var data-var='year'>2026</var> - <var data-var='time'>12:23</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798369788000"></span>Dec <var data-var='date'>27</var>, <var data-var='year'>2026</var> - <var data-var='time'>11:09</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798366224000"></span>Dec <var data-var='date'>27</var>, <var data-var='year'>2026</var> - <var data-var='time'>10:10</var> UTC
  + … 7 more added lines (read the cached page)

## https://status.zerotier.com/api/posts/PEAUZTB
entries 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be · +1/−2 lines since 2026-12-27T0355Z-intel (2026-12-27)
  + Our continuing investigation has not identified evidence of any further impact beyond what was disclosed in our Dec 24, 2026, 5:00 PM PST notice, below. As we shared on December 24, preliminary findings showed there was 

Unreadable this fire (open one by hand only when its incident is still developing): https://api.adoptium.net/v3/info/available_releases (fetch_source: all transports failed for https://api.adoptium.net/v3/info/available_releases: direct=(direct HTTP 200, 428 B); trafilatura=(no readable body); ji); https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php (fetch_source: all transports failed for https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php: direct=(<urlopen error [Errno 104] Conn); https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/ (fetch_source: all transports failed for https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/: direct=(d)

Home-region incident entries that moved in the last days and cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions (dbmilch tsm database intrusion; primary www.tsmsolutions.ch)
- 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner (railaway webshop data theft; primary www.swissinfo.ch)

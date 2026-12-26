# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, with the neighbour public-sector list the planner runs beside it, then `news-search` for a named lead, `--country` for a neighbour story that list lacks, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 15 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-25 Google finds year-old Anacron backdoor affecting Debian, Ubuntu, Kali Linux <https://www.bleepingcomputer.com/news/security/google-finds-year-old-anacron-backdoor-affecting-debian-ubuntu-kali-linux/> [covered? ubuntu → 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root (publisher not cited, dated after its last update); ubuntu → 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december (publisher not cited, dated after its last update)]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-25 FBI searches of Americans’ data bypassed FISA privacy safeguards <https://cyberinsider.com/fbi-surveillance-searches-bypassed-fisa-privacy-safeguards/>
  - 2026-12-25 ZeroTier confirms data breach, urges users to recreate their networks <https://cyberinsider.com/zerotier-data-breach-network-security/>
  - 2026-12-25 Apple AirDrop zero-click attacks can compromise fully patched iPhones <https://cyberinsider.com/apple-airdrop-zero-click-attacks-iphone/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-25 Seoul National University Hospital payment agency hacked… some patient information leaked <https://databreaches.net/2026/12/25/seoul-national-university-hospital-payment-agency-hacked-some-patient-information-leaked/>
  - 2026-12-25 South Korea says cyberattack may have exposed data of 860,000 travelers <https://databreaches.net/2026/12/25/south-korea-says-cyberattack-may-have-exposed-data-of-860000-travelers/>
  - 2026-12-25 ARTEX agents posed as an Air Force colonel to self-register on a DoD platform <https://databreaches.net/2026/12/25/artex-agents-posed-as-an-air-force-colonel-to-self-register-on-a-dod-platform/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`, probed as `ransomware-live claims --country CH --count 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-25 thegentlemen claims Romasco Group (CH, Hospitality) <https://www.ransomware.live/id/Um9tYXNjbyBHcm91cEB0aGVnZW50bGVtZW4=>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## zaufana-trzecia-strona — Zaufana Trzecia Strona [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://zaufanatrzeciastrona.pl/ · feed https://zaufanatrzeciastrona.pl/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-25 Weekendowa Lektura: odcinek 708 [2026-12-25]. Bierzcie i czytajcie <https://zaufanatrzeciastrona.pl/post/weekendowa-lektura-odcinek-707-2026-12-19-bierzcie-i-czytajcie-kopia/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 11 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items frenchbreaches` lists them)
  - 2026-12-26 ATOL <https://frenchbreaches.com/alertes/atol-piratage-fuite-donnees-sante-clients-decembre-2026-my3ubgys4ibxr66ncqp>
  - 2026-12-26 La Ciotat <https://frenchbreaches.com/alertes/la-ciotat-cyberattaque-piratage-fuite-donnees-cartes-identit-my3mw8tzjkl4m7mg4g>
  - 2026-12-25 GR Pneus <https://frenchbreaches.com/alertes/gr-pneus-cyberattaque-fuite-donnees-clients-paypal-my3m7dsmqtm7c24v9ok>
  - 2026-12-25 RailAway <https://frenchbreaches.com/alertes/railaway-cff-cyberattaque-piratage-fuite-donnees-31000-clients-my3de31y3ung37vgmd1> [covered? railaway → 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner (publisher not cited, dated after its last update)]
  - 2026-12-25 Publicis Groupe (Starcom) <https://frenchbreaches.com/alertes/publicis-groupe-starcom-cyberattaque-fuite-donnees-publicitaires-my3b9y3teftbylevesu>
  - 2026-12-25 Nexity (via Kaliti) <https://frenchbreaches.com/alertes/nexity-cyberattaque-piratage-kaliti-fuite-donnees-clients-my39a21bmalixqwf25>
  - 2026-12-25 Les Contamines-Montjoie (via e-Liberty) <https://frenchbreaches.com/alertes/les-contamines-montjoie-cyberattaque-fuite-donnees-ski-e-liberty-my32rfz3emmzev3m>
  - 2026-12-25 Bemove (via Basware) <https://frenchbreaches.com/alertes/bemove-figaro-cyberattaque-basware-fuite-donnees-bancaires-my32nyd9s249r4ja>
  - 2026-12-25 My Little Box <https://frenchbreaches.com/alertes/my-little-box-cyberattaque-fuite-donnees-mots-de-passe-my32kgzdzt36kvdc>
  - 2026-12-25 FlexiSpot <https://frenchbreaches.com/alertes/flexispot-cyberattaque-piratage-cartes-bancaires-clients-my2w191lv0dsyqub>
  - 2026-12-25 Aéroport de Nice (via Isoskèle) <https://frenchbreaches.com/alertes/aeroport-nice-cyberattaque-fuite-donnees-clients-isoskele-my2tguu5cvto80ss>
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-25 復旧や対策の後に再び攻撃にあったインシデント事例についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/25/173726>
  - 2026-12-25 GitHub上に残る「ARTEX」の複製と派生版についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/25/154345>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-25 GR Pneus : fuite de données revendiquée visant 1 919 clients <https://fuitesinfos.fr/article/2026-12-25-gr-pneus>
  - 2026-12-25 Aéroport de Nice : fuite de données de clients chez son prestataire Isoskèle <https://fuitesinfos.fr/article/2026-12-24-aeroports-de-la-cote-d-azur>
  - 2026-12-25 My Little Box : cyberattaque touchant les mots de passe de ses clients <https://fuitesinfos.fr/article/2026-12-25-my-little-box>
  - 2026-12-25 FlexiSpot : fuite de données possible sur la page de paiement en France <https://fuitesinfos.fr/article/2026-12-25-flexispot>
notes …- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-25 Sicherheits-News – Sammelbeitrag zum 26.12.2026 <https://borncity.com/blog/2026/12/26/sicherheits-news-sammelbeitrag-zum-26-12-2026/>
  - 2026-12-25 Windows: Screenshot-Bug in Nvidia App erzeugt erhöhte SSD-Schreibvorgänge <https://borncity.com/blog/2026/12/26/windows-screenshot-bug-in-nvidia-app-erzeugt-erhoehte-ssd-schreibvorgaenge/>
  - 2026-12-25 Akkus (AA, AAA) mit USB-C-Anschluss <https://borncity.com/blog/2026/12/26/akkus-aa-aaa-mit-usb-c-anschluss/>
  - 2026-12-25 Backdoor in Debian anacron seit 2025 <https://borncity.com/blog/2026/12/25/backdoor-in-debian-anacron-seit-2025/> [covered? debian → 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december (publisher not cited, dated after its last update)]
  - 2026-12-25 Cyberangriff auf US-Anbieter ZeroTier (21.12.2026) <https://borncity.com/blog/2026/12/25/cyberangriff-auf-us-anbieter-zerotier-21-12-2026/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## infostealers-hudson-rock — InfoStealers (Hudson Rock threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.infostealers.com/ · feed https://www.infostealers.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-25 How Infostealer Credentials Fuel ARTEX Attacks <https://www.infostealers.com/article/how-infostealer-credentials-fuel-artex-attacks/>
notes …lymarket/DebugBear script analysis appeared within hours); the direct dated feed https://www.infostealers.com/feed/ returned 8 items in the run. Candidate: promote to active after 3 contributing runs.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 6 unseen in-window item(s)
  - 2026-12-25 Genève: un motard de 17 ans meurt dans un accident à Hermance <https://www.tdg.ch/geneve-un-motard-de-17-ans-meurt-dans-un-accident-a-hermance-479837616895>
  - 2026-12-25 Genève-Servette: Sakari Manninen prolonge son contrat jusqu’en 2029 <https://www.tdg.ch/geneve-servette-sakari-manninen-prolonge-son-contrat-jusquen-2029-300250905846>
  - 2026-12-25 Négoce: des start-up romandes bousculent les géants du secteur <https://www.tdg.ch/negoce-des-start-up-romandes-bousculent-les-geants-du-secteur-884342297686>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 27 unseen in-window item(s) · the 23 with a security word in the title lead, newest first within each group
  - 2026-12-26 Fuite de données Morgan Lewis revendiquée : 3,7 Go annoncés par Paradox et références françaises <https://www.dpo-partage.fr/fuite-donnees-morgan-lewis-revendiquee-decembre-2026/>
  - 2026-12-26 Fuite de données La Ciotat revendiquée : 11 Go annoncés et site défiguré au 25 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-la-ciotat-revendiquee-decembre-2026/>
  - 2026-12-25 Fuite de données GR Pneus revendiquée : 1 919 clients annoncés au 25 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-gr-pneus-revendiquee-decembre-2026/>
  - 2026-12-25 Fuite de données Intersport France revendiquée : 8,1 millions d’enregistrements signalés au 25 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-intersport-france-revendiquee-decembre-2026/>
  - 2026-12-25 Cyberattaque Tangram International Exhibitions : revendication de Memory Hole au 25 décembre 2026, que faire <https://www.dpo-partage.fr/cyberattaque-tangram-international-exhibitions-memory-hole-revendiquee/>
  - 2026-12-25 Cyberattaque Nexity via Kaliti : données clients exposées, que faire <https://www.dpo-partage.fr/cyberattaque-nexity-kaliti-donnees-clients-que-faire/>
  - 2026-12-25 Cyberattaque Publicis Groupe : fuite d’audiences Starcom revendiquée par n0n <https://www.dpo-partage.fr/cyberattaque-publicis-groupe-starcom-n0n-revendiquee/>
  - 2026-12-25 Cyberattaque TotalEnergies Belgique : accès non autorisé à l’espace client au 23 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-totalenergies-belgique-espace-client-donnees-que-faire/>
  - 2026-12-25 Cyberattaque Iberia : données de passagers exposées dans le système de bagages égarés au 25 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-iberia-bagages-egares-donnees-passagers-que-faire/>
  - 2026-12-25 Gestion des correctifs : exploit_agent et le délai suisse de 24 heures, ce qui change pour les articles 32 et 28 du RGPD <https://www.dpo-partage.fr/gestion-des-correctifs-exploit-agent-delai-24-heures-rgpd/>
  - 2026-12-25 Cyberattaque Transcash : données clients et numéros de pièces d’identité exposés au 25 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-transcash-donnees-pieces-identite-que-faire/>
  - 2026-12-25 Cyberattaque Trivec : portail MyTrivec et commandes Buddy exposés du 6 au 21 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-trivec-mytrivec-buddy-restaurants-que-faire/>
  - … 15 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …t; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## linformatique-org — Linformatique.org [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.linformatique.org · feed https://www.linformatique.org/feed/
probe: new, 80 unseen in-window item(s) · the feed reaches back only to 2026-12-25T10:02Z: read the listing for what the source published between the lookback start and then · the 7 with a security word in the title lead, newest first within each group
  - 2026-12-25 Le suspect du piratage de la CCIJP sera jugé en février à Paris <https://www.linformatique.org/ccijp-suspect-19-ans-juge-enquete-diffusion-donnees/>
  - 2026-12-25 Pokémon Winds et Waves laisse fuiter son nouveau mode combat <https://www.linformatique.org/pokemon-winds-waves-fuite-gameplay-combat-noel/>
  - 2026-12-25 L’agence européenne cyber alerte sur l’électroménager connecté <https://www.linformatique.org/enisa-alerte-electromenager-connecte-cyberattaques/>
  - 2026-12-25 Corriger les failles MotW de 7-Zip et éviter les faux sites <https://www.linformatique.org/corriger-failles-motw-7-zip-eviter-faux-sites/>
  - 2026-12-25 Le portail japonais Mynaportal touché par une cyberattaque <https://www.linformatique.org/cyberattaque-japon-mynaportal-300000-personnes-donnees/>
  - 2026-12-25 Le MR belge piraté le jour de Noël, des données exposées <https://www.linformatique.org/cyberattaque-mr-belgique-noel-2026-donnees-membres/>
  - 2026-12-25 Une faille iOS permet d’ouvrir un PDF via AirDrop sans clic <https://www.linformatique.org/faille-ios-cve-2026-114015-airdrop-pdf-sans-clic-calif/> [covered? CVE-2026-114015 → 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned (publisher not cited, dated after its last update)]
  - 2026-12-26 Unicode 18.0 ajoute neuf nouveaux emojis sur nos smartphones <https://www.linformatique.org/neuf-nouveaux-emojis-unicode-cornichon-phare-arrivee/>
  - 2026-12-26 Sauvegarder Linkwarden, réduire la RAM et réparer les captures <https://www.linformatique.org/sauvegarder-linkwarden-reduire-ram-reparer-captures/>
  - 2026-12-26 Configurer les extensions Linkwarden, import Chrome et Ollama <https://www.linformatique.org/configurer-extensions-linkwarden-import-chrome-ollama/>
  - … 70 more: `python3 tools/plan_sweep.py <run-id> --items linformatique-org`
notes …re services, quoting the victims' own notices. Reads through its RSS feed (WordPress, dated items); article pages read with extract. A relay, so leads only: corroborate from the victim notice or A/B journalism. Promote to active after 3 contributing runs. | 2026-12-24 2026-12-24T0355Z-intel: content verdict flagged no security vocabulary because the feed is general IT news; scoped as general-news.

## hn-incident-notices — Hacker News incident titles (hnrss.org) [standard/candidate, rotation, lookback 29 h, rss, rel D]
url https://news.ycombinator.com/newest · feed https://hnrss.org/newest?q=%22security+incident%22+OR+breach+OR+hacked+OR+compromised+OR+backdoor&points=20&search_attrs=title&count=30
probe: failed — feed unreadable via both transports: direct=(upstream HTTP 502); jina=(reader proxy failed for https://hnrss.org/newest?q=%22security+incident%22+OR+breach+OR+hacked+OR+compromised+OR+backdoor&points=20&search_a)
notes …Discovery lead only, hence reliability D: never cite this feed or a Hacker News thread, cite the vendor page the title links. Added by the 2026-12-25 platform review: it links vendors' own incident notices within the hour or two (ZeroTier 2026-12-25T02:49Z, 66 minutes before the fire that missed it, anacron 2026-12-24T19:48Z). About one matching title a day, many of them off topic.

## bluewin-ch-schweiz — blue News (bluewin.ch), Schweiz section, Keystone-SDA wire text [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.bluewin.ch/de/news/schweiz/
notes …e section page is a navigation shell and the host serves no RSS (the usual feed paths answer 404), so discovery is through `news-search --country CH --resolve`. Wire text, so reliability B (agency copy of first-hand statements). | 2026-12-21 (2026-12-21T0355Z-intel): promoted candidate to active, cited by published entries from 5 distinct runs (latest 2026-12-18T0355Z-intel; sources.promotion_due)

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour story the neighbour public-sector list below lacks (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
118 article(s) an earlier fire's agents already saw are left out.
2026-12-25 16:10Z | Nau.ch | nau.ch | de | Hier haben Hacker bisher überall zugeschlagen → https://www.nau.ch/news/schweiz/hier-haben-hacker-bisher-uberall-zugeschlagen-67219276
2026-12-25 11:26Z | Züriunterland24 | zueriunterland24.ch | de | Datendiebstahl beim Sanatorium Kilchberg
2026-12-25 10:19Z | blue News | bluewin.ch | fr | Japon : le principal portail des services publics en ligne piraté → https://www.bluewin.ch/fr/infos/monde/japon-le-principal-portail-des-services-publics-en-ligne-pirat-li.3728123
2026-12-25 07:00Z | DCOD Cybersécurité | dcod.ch | fr | Cybercriminalité : 10 coups de filet et sanctions du 25 décembre 2026 (dont Akira) → https://dcod.ch/2026/12/25/cybercriminalite-25-decembre-2026/
2026-12-26 03:04Z | KarloBag.eu | karlobag.eu | de | HelloFresh: Cyberangriff und Schutz von Kundendaten
2026-12-26 03:00Z | Augsburger Allgemeine | augsburger-allgemeine.de | de | Datenschutzbeauftragter: Zahl der Cyberangriffe in Hessen nimmt rasant zu → https://www.augsburger-allgemeine.de/panorama/datenschutzbeauftragter-zahl-der-cyberangriffe-in-hessen-nimmt-rasant-zu-115953209
2026-12-26 02:38Z | u-Trail | www2.u-trail.com | fr | Le site Betrail piraté : 2,8 millions de profils de traileurs seraient concernés par une fuite de données, dont près d’un million en France → https://www2.u-trail.com/le-site-betrail-pirate-28-millions-de-profils-de-traileurs-seraient-concernes-par-une-fuite-de-donnees-dont-pres-dun-million-en-france/
2026-12-26 02:23Z | Libnanews | libnanews.com | fr | Japon : 300 000 personnes potentiellement touchées par le piratage de services publics → https://libnanews.com/japon-300-000-personnes-potentiellement-touchees-par-le-piratage-de-services-publics/
2026-12-26 02:13Z | dpo partage | dpo-partage.fr | fr | Fuite de données Morgan Lewis revendiquée : 3,7 Go annoncés par Paradox et références françaises → https://www.dpo-partage.fr/fuite-donnees-morgan-lewis-revendiquee-decembre-2026/
2026-12-26 02:13Z | Libnanews | libnanews.com | fr | Corée du Sud : les douanes soupçonnent une cyberattaque assistée par IA → https://libnanews.com/coree-du-sud-les-douanes-soupconnent-une-cyberattaque-assistee-par-ia/
2026-12-26 01:54Z | Terzo Tempo Sport Magazine | terzotemposportmagazine.it | it | Nexi, attacco informatico il 10 dicembre: “Rubati dati ma non c’è allarme per operazioni con carte” → https://terzotemposportmagazine.it/notizie-dallitalia-e-dal-mondo/nexi-attacco-informatico-il-10-dicembre-rubati-dati-ma-non-ce-allarme-per-operazioni-con-carte/
2026-12-26 00:16Z | dpo partage | dpo-partage.fr | fr | Fuite de données La Ciotat revendiquée : 11 Go annoncés et site défiguré au 25 décembre 2026 → https://www.dpo-partage.fr/fuite-donnees-la-ciotat-revendiquee-decembre-2026/
2026-12-26 00:12Z | FrenchBreaches | frenchbreaches.com | fr | Fuite de données : 41 000 échanges d’un grand cabinet d’avocats présent à Paris et Bruxelles → https://frenchbreaches.com/blog/morgan-lewis-piratage-cyberattaque-fuite-donnees-avocats
2026-12-26 00:06Z | Demócrata | democrata.es | it | La Corea del Sud indaga un cyberattacco con l’IA al proprio portale doganale che colpisce 860.000 persone → https://www.democrata.es/it/internazionale/la-corea-del-sud-indaga-un-cyberattacco-con-l-ia-al-proprio-portale-doganale-che-colpisce-860-000-persone/
2026-12-25 23:48Z | Le Devoir | ledevoir.com | fr | Des pirates informatiques ont accédé aux données des clients de HelloFresh
2026-12-25 23:46Z | Cryptopolitan | cryptopolitan.com | fr | Lido entame une réorganisation des validateurs Ethereum sur 20 jours après le piratage
2026-12-25 23:39Z | FrenchBreaches | frenchbreaches.com | fr | La Ciotat piratée : 11 Go de données personnelles revendiqués → https://frenchbreaches.com/alertes/la-ciotat-cyberattaque-piratage-fuite-donnees-cartes-identit-my3mw8tzjkl4m7mg4g
2026-12-25 23:37Z | CEO Economy | ceoeconomy.com | fr | Cyberattaques pilotées par l'IA : les systèmes d'allocations chômage des États perturbés, la SSA coupe l'accès aux données (not among the 34 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-25 23:17Z | Linformatique.org | linformatique.org | fr | Le suspect du piratage de la CCIJP sera jugé en février à Paris → https://www.linformatique.org/ccijp-suspect-19-ans-juge-enquete-diffusion-donnees/
2026-12-25 23:09Z | TF1 Info | tf1info.fr | fr | 🔴 Suspicion de cyberattaque du système de télépaiement des contraventions, l'accès au site suspendu → https://www.tf1info.fr/justice-faits-divers/videos/video-suspicion-de-cyberattaque-du-systeme-de-telepaiement-des-contraventions-l-acces-au-site-suspendu-94400-2484847.html
2026-12-25 23:07Z | dpo partage | dpo-partage.fr | fr | Fuite de données GR Pneus revendiquée : 1 919 clients annoncés au 25 décembre 2026 → https://www.dpo-partage.fr/fuite-donnees-gr-pneus-revendiquee-decembre-2026/
2026-12-25 22:54Z | Fuites Infos | fuitesinfos.fr | fr | GR Pneus : fuite de données revendiquée visant 1 919 clients → https://fuitesinfos.fr/article/2026-12-25-gr-pneus
2026-12-25 22:47Z | FrenchBreaches | frenchbreaches.com | fr | Crédit Agricole : sa filiale Credibom victime d'une cyberattaque → https://frenchbreaches.com/blog/credibom-credit-agricole-cyberattaque-fuite-donnees-clients
2026-12-25 22:15Z | myheimat.de | myheimat.de | de | Kelag-Cyberangriff: Bis zu 240.000 Kundendatensätze betroffen, 121-mal Bankdaten → https://www.myheimat.de/c-blaulicht/kelag-cyberangriff-bis-zu-240000-kundendatensaetze-betroffen-121-mal-bankdaten_a3659723
2026-12-25 22:15Z | Tunisie Numérique | tunisienumerique.com | fr | Suisse : une fuite de données chez RailAway touche 31 000 clients → https://www.tunisienumerique.com/suisse-une-fuite-de-donnees-chez-railaway-touche-31-000-clients/ [covered? railaway → 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner (publisher not cited, dated after its last update)]
2026-12-25 21:57Z | Libnanews | libnanews.com | fr | Aéroport de Beyrouth : piratage signalé du site internet, un emblème évoquant le Hezbollah → https://libnanews.com/aeroport-de-beyrouth-piratage-signale-du-site-internet-un-embleme-evoquant-le-hezbollah/
2026-12-25 21:19Z | Associated Medias | associatedmedias.com | it | Attacco hacker a Nexi, sottratti dati delle carte di pagamento: coinvolte 42mila transazioni
2026-12-25 21:17Z | KarloBag.eu | karlobag.eu | de | Cyberangriff auf MatchWorks: Kundendaten betroffen
2026-12-25 21:05Z | RTL Info | rtl.be | fr | Cyberattaque contre le MR : les données personnelles des élus et des sympathisants exposées, le site des hackers finalement hors ligne → https://www.rtl.be/actu/vos-temoignages/cyberattaque-contre-le-mr-les-donnees-personnelles-des-elus-et-des-sympathisants/2026-12-25/article/811003
2026-12-25 21:00Z | GRland | grland.com | de | Snappi in Griechenland: Cyberangriff könnte 20.737 Kunden betreffen → https://www.grland.com/de/wirtschaft/snappi-cyberangriff-moeglicher-datenverlust/
2026-12-25 20:33Z | alanews | alanews.it | it | Nexi ha subito un attacco informatico il 10 dicembre: rubati i dati delle carte di credito → https://www.alanews.it/2026/12/25/tecnologia/nexi-10-dicembre-subito-attacco-informatico-rubati-dati-carte-codici/
2026-12-25 20:25Z | TecnoAndroid | tecnoandroid.it | it | Orlen e Tauron, attacco hacker: carte bloccate e dati a rischio → https://www.tecnoandroid.it/news/orlen-e-tauron-attacco-hacker-carte-bloccate-e-dati-a-rischio-2036553/
2026-12-25 20:10Z | TF1 Info | tf1info.fr | fr | Cyberattaque : le site de paiement des amendes hors-service → https://www.tf1info.fr/societe/videos/video-cyberattaque-le-site-de-paiement-des-amendes-hors-service-44479-2484887.html
2026-12-25 20:04Z | Demócrata | democrata.es | fr | Cyberattaque contre Iberia : voici les données personnelles concernées et les précautions que les passagers doivent prendre → https://www.democrata.es/fr/digital-ia/cyberattaque-contre-iberia-voici-les-donnees-personnelles-concernees-et-les-precautions-que-les-passagers-doivent-prendre/
2026-12-25 20:00Z | KarloBag.eu | karlobag.eu | de | Iberia: Cyberangriff und mögliche Offenlegung von Passagierdaten
2026-12-25 19:52Z | BornCity | borncity.com | de | Cyberangriff auf US-Anbieter ZeroTier (21.12.2026)Borns IT- und Windows-Blog (not among the 213 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-25 19:52Z | Investing.com | it.investing.com | it | Corea del Sud: sospetto attacco hacker con AI espone dati personali
2026-12-25 19:24Z | Vietnam.vn | vietnam.vn | it | Il sistema di dichiarazione doganale online della Corea del Sud è stato oggetto di un attacco informatico. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-25 19:19Z | Cyber Security 360 | cybersecurity360.it | it | Attacco ad A2A a Natale: chiariamo le conseguenze → https://www.cybersecurity360.it/nuove-minacce/attacco-ad-a2a-a-natale-chiariamo-le-conseguenze/
2026-12-25 19:13Z | FrenchBreaches | frenchbreaches.com | fr | RailAway (CFF) piraté : 31 000 clients victimes d'une fuite → https://frenchbreaches.com/alertes/railaway-cff-cyberattaque-piratage-fuite-donnees-31000-clients-my3de31y3ung37vgmd1 [covered? railaway → 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner (publisher not cited, dated after its last update)]
2026-12-25 18:55Z | 재경일보 | news.jkn.co.kr | fr | Le Bureau de la sécurité nationale renforce la surveillance contre le piratage pour les fêtes de fin d'année et vérifie la posture de réponse de la KISA → https://news.jkn.co.kr/editions/french/post/1196900
2026-12-25 18:55Z | Eventi e News | eventi.news | it | Allarme Nexi, attacco hacker ai sistemi: rubati dati delle carte e codici CVV. Cosa rischiano i clienti
2026-12-25 18:46Z | Gaiaitalia.com Notizie | gaiaitalia.com | it | Nexi, pagamenti digitali, denuncia di avere subìto un attacco informatico
2026-12-25 18:45Z | HDblog.it | hdblog.it | it | Nexi è stata hackerata: rubati alcuni dati delle carte di pagamento, inclusi dei CVV → https://www.hdblog.it/sicurezza/articoli/n681285/nexi-attacco-hacker-dati-carte-credito-cvv/
2026-12-25 18:40Z | dpo partage | dpo-partage.fr | fr | Fuite de données Intersport France revendiquée : 8,1 millions d'enregistrements signalés au 25 décembre 2026 → https://www.dpo-partage.fr/fuite-donnees-intersport-france-revendiquee-decembre-2026/

## Neighbour public-sector sweep (run by the planner: Google News DE, AT, FR, IT editions, the window only)
Incident headlines naming a municipality, a regional government, a university, a hospital or a public-sector IT supplier in a neighbour country, newest first. Such a victim shows a pattern the constituency shares (a supplier serving many authorities, a university portal), so weigh each against PD-11 before you drill it, and claim it first. A line marked `[covered? …]` names an in-window entry.
68 article(s) an earlier fire's agents already saw are left out.
15 headline(s) naming no cyber incident in the title, or from a home-country outlet the press sweep above lists, are left out.
2026-12-26 00:50Z | Vietnam.vn | vietnam.vn | AT | Cyberangriffe – eine grenzüberschreitende Bedrohung (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-25 21:55Z | Hassan KOHEN | kohenavocats.com | FR | Cyberattaque au ministère de l’Intérieur, données exposées ou accès coupé : que faire, quelles peines et quelle indemnisation
2026-12-25 20:06Z | Vietnam.vn | vietnam.vn | IT | Ondata di attacchi alle navi in ​​Medio Oriente
2026-12-25 19:09Z | KarloBag.eu | karlobag.eu | DE | WordPress-Angriffe über Firewall einer Universität
2026-12-25 19:09Z | KarloBag.eu | karlobag.eu | FR | Attaques WordPress via le pare-feu d'une université
2026-12-25 18:08Z | Vietnam.vn | vietnam.vn | DE | Südkoreas Online-Zolldeklarationssystem wurde Ziel eines Cyberangriffs.
2026-12-25 18:05Z | Nordest24 | nordest24.it | IT | Attacco hacker a Nexi, rubati i dati delle carte e in alcuni casi anche i codici CVV → https://www.nordest24.it/attacco-informatico-nexi-dati-carte-rubati-movimenti-da-controllare
2026-12-25 18:00Z | ToscanaMediaNews.it | toscanamedianews.it | IT | Hacker all'attacco, violato un sistema di Nexi
2026-12-25 17:32Z | Radio-Canada | ici.radio-canada.ca | FR | Retour sur une année fournie en cyberattaques → https://ici.radio-canada.ca/article/info/2309558/cyberattaques-canada-2026
2026-12-25 17:17Z | FrenchBreaches | frenchbreaches.com | FR | Nexity : fuite de données des clients après le piratage de Kaliti → https://frenchbreaches.com/alertes/nexity-cyberattaque-piratage-kaliti-fuite-donnees-clients-my39a21bmalixqwf25
2026-12-25 17:05Z | FrenchBreaches | frenchbreaches.com | FR | Cyberattaque chez KFC : les données de 17,45 millions de clients japonais menacées → https://frenchbreaches.com/blog/kfc-japon-cyberattaque-fuite-donnees-17-millions-clients
2026-12-25 15:33Z | Zamin.uz | zamin.uz | DE | Schweiz empfiehlt Bevölkerung wegen drohender Cyberangriffe, Bargeld zu Hause aufzubewahren
2026-12-25 15:24Z | Adnkronos | adnkronos.com | IT | Nexi, attacco informatico il 10 dicembre: "Rubati dati di carte ma non c'è allarme" → https://www.adnkronos.com/economia/nexi-furto-carte-codice-cvv_6QhpKEBBg0yDTGssCtBQyh
2026-12-25 14:00Z | 24matins | 24matins.fr | FR | Cyberattaque à Beauvau, des téléphones pros coupés par précaution → https://www.24matins.fr/cyberattaque-a-beauvau-des-telephones-pros-coupes-par-precaution-1426547
2026-12-25 13:54Z | Vietnam.vn | vietnam.vn | DE | Öffentliche Dienstleistungssysteme in Frankreich und Japan sind von Cybersicherheitsvorfällen betroffen.
2026-12-25 13:01Z | Reporteri.net | reporteri.net | DE | KI erleichtert Hackern die Arbeit – Cyberangriffe nehmen weltweit zu

# Victim channels behind covered incidents — 2 changed of 21 watched (0 seeded, 4 unreadable, 15 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall
entries 2026-12-25/cleverreach-breach-intruders-exploited-an-unknown-flaw · +6/−4 lines since 2026-12-25T0355Z-intel (2026-12-25)
  + description: "Stand: 25.12.2026 10:45 Uhr | Diese Seite wird fortlaufend aktualisiert.Der Schutz Ihrer persönlichen Daten und Ihr Vertrauen sind uns sehr wichtig. Deshalb möchten wir Sie offen darüber informiere..."
  + **Stand: 25.12.2026 10:45 Uhr** | Diese Seite wird fortlaufend aktualisiert.
  + Unbefugte Dritte haben eine bis dahin unbekannte Sicherheitslücke ausgenutzt und sich so kurzzeitig Zugriff auf einen Teil unserer Systeme verschafft. Dieser Zugriff betraf personenbezogene Daten.
  + | **Das Wichtigste in Kürze** **Wann:** In der Nacht zum Dienstag, den 22.12.2026 **Was:** Unbefugte haben kurzzeitig auf einen Teil unserer Systeme zugegriffen. **Was ist zu tun:** Bitte arbeiten Sie die [Checkliste](ht
  + - Der Fremdzugriff wurde am 22.12.2026 um 06:02 Uhr aufgrund verdächtiger Account-Aktivitäten festgestellt. Beendet wurde dieser am 22.12.2026 um 06:52 Uhr.
  + - Die Meldung an den Landesbeauftragten für den Datenschutz Niedersachsen wurde am 23.12.2026 um 07:46 Uhr MEZ (UTC+01:00) übermittelt. Eine Anzeige beim Landeskriminalamt Niedersachsen, Dezernat 62 "Cybercrime", wurde e

## https://status.ivanticloud.com/incidents/7s1snlgcr914
entries 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · +17/−5 lines since 2026-12-25T0355Z-intel (2026-12-25)
  + <meta name="issued" content="1798257023">
  + <form id="subscribe-form-email" action="/subscriptions/new-email" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="1NR0HRFluOCprcO2SMp81clO4w3hRkc1CnQsysoisxQS
  + <form id="subscribe-form-sms" action="/subscriptions/new-sms" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="txqMQzOtslHh3ZESM7hhwndxYiVo37sCMJlG5B-JXyxxxnWi
  + <form id="subscribe-form-webhook" action="/subscriptions/webhook.json" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="7t68YemWw_99uDkwcjXybgNOPxG1hkZ5OkKjmfT
  + Posted <span class="ago" data-datetime-unix="1798255850000"></span>Dec <var data-var='date'>26</var>, <var data-var='year'>2026</var> - <var data-var='time'>03:30</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798246350000"></span>Dec <var data-var='date'>26</var>, <var data-var='year'>2026</var> - <var data-var='time'>00:52</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798240744000"></span>Dec <var data-var='date'>25</var>, <var data-var='year'>2026</var> - <var data-var='time'>23:19</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798232473000"></span>Dec <var data-var='date'>25</var>, <var data-var='year'>2026</var> - <var data-var='time'>21:01</var> UTC
  + … 9 more added lines (read the cached page)

Unreadable this fire (open one by hand only when its incident is still developing): https://api.adoptium.net/v3/info/available_releases (fetch_source: all transports failed for https://api.adoptium.net/v3/info/available_releases: direct=(direct HTTP 200, 428 B); trafilatura=(no readable body); ji); https://pksoftech.ch/de/newsreader/Cyberangriff-auf-die-PKSoftechAG (396 characters); https://www.abacus.ch/cyberangriff (396 characters); https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php (fetch_source: all transports failed for https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php: direct=(refused: cannot resolve 'www.be)

Home-region incident entries that moved in the last days and cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application (vaudoise assurances cyberattack; primary www.finanzwire.com)
- 2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions (dbmilch tsm database intrusion; primary www.tsmsolutions.ch)
- 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner (railaway webshop data theft; primary www.swissinfo.ch)

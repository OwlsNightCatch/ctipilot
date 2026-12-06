# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, dwell time and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame incidents around the transferable lesson, never the victim's name. Shape: disclosures and regulator records first, breach journalism for discovery (`news-search` for regional press, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 11 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 4 unseen in-window item(s)
  - 2026-12-05 Mixpanel discloses new security breach impacting customers <https://www.bleepingcomputer.com/news/security/mixpanel-discloses-new-security-breach-impacting-customers/>
  - 2026-12-05 Anthropic, OpenAI confirm flaws in cryptography securing the internet <https://www.bleepingcomputer.com/news/security/anthropic-openai-confirm-flaws-in-cryptography-securing-the-internet/>
  - 2026-12-05 GL.iNet admits using reverse shells on routers during breach response <https://www.bleepingcomputer.com/news/security/glinet-admits-using-reverse-shells-on-routers-during-breach-response/>
  - 2026-12-05 CTM360: Fake Google Play and App Store pages push casino scams <https://www.bleepingcomputer.com/news/security/ctm360-fake-google-play-and-app-store-pages-push-casino-scams/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-05 Chrome to reject HTTPS certificates backed by P-256 CA keys in March <https://cyberinsider.com/chrome-https-certificate-post-quantum-cryptography/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items databreaches-net` lists them)
  - 2026-12-05 Empath Health Remains Silent After Daixin Leaks 191,000 Purported Patient Records <https://databreaches.net/2026/12/05/empath-health-remains-silent-after-daixin-leaks-191000-purported-patient-records/>
  - 2026-12-05 Hong Kong accounting body data breach exposes 110,000 people’s records <https://databreaches.net/2026/12/05/hong-kong-accounting-body-data-breach-exposes-110000-peoples-records/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## zaufana-trzecia-strona — Zaufana Trzecia Strona [standard/candidate, new, lookback 97 h, bridge, rel B]
url https://zaufanatrzeciastrona.pl/ · feed https://zaufanatrzeciastrona.pl/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-05 Weekendowa Lektura: odcinek 705 [2026-12-05]. Bierzcie i czytajcie <https://zaufanatrzeciastrona.pl/post/weekendowa-lektura-odcinek-705-2026-12-05-bierzcie-i-czytajcie/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 12 unseen in-window item(s)
  - 2026-12-06 ADEENA (via OdiCE) <https://frenchbreaches.com/alertes/adeena-via-odice-mxb28depnqzbxcq2wy>
  - 2026-12-05 Hotelnet <https://frenchbreaches.com/alertes/hotelnet-mxaxuxg8zoxxhjadd3>
  - 2026-12-05 D-EDGE <https://frenchbreaches.com/alertes/d-edge-mxaxtm70xpo0booj2jp>
  - 2026-12-05 Les produits Naturels (via Arobases) <https://frenchbreaches.com/alertes/les-produits-naturels-via-arobases-mxapf873iewlm5z1wr>
  - 2026-12-05 123-Magnet (via Arobases) <https://frenchbreaches.com/alertes/123-magnet-via-arobases-mxapbwfsj19bbiu4j19>
  - 2026-12-05 Un Jour un Homme (via Arobases) <https://frenchbreaches.com/alertes/un-jour-un-homme-via-arobases-mxao8x0ohagbyc7yrmw>
  - 2026-12-05 Toys Shopping (via Arobases) <https://frenchbreaches.com/alertes/toys-shopping-via-arobases-mxao3r1ucs57q4zd5iu>
  - 2026-12-05 La Boîte à Pizza <https://frenchbreaches.com/alertes/la-bo-te-pizza-mxanzds5c9knyusgklt>
  - 2026-12-05 Technique Extrême (via Arobases) <https://frenchbreaches.com/alertes/technique-extr-me-via-arobases-mxanvv50lvjele04uh>
  - 2026-12-05 Containers du Monde (via Arobases) <https://frenchbreaches.com/alertes/containers-du-monde-via-arobases-mxansdqtdvcqqu65ekp>
  - 2026-12-05 Beauty Success <https://frenchbreaches.com/alertes/beauty-success-mxan7aj43mmofkfhzw6>
  - 2026-12-05 Kha Home Design (via Arobases) <https://frenchbreaches.com/alertes/kha-home-design-via-arobases-mxan3q90qe6gb5je45>
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-05T17:33Z: read the listing for what the source published between the lookback start and then
  - 2026-12-06 D-Edge : fuite de données de réservation les 20 et 21 octobre <https://fuitesinfos.fr/article/2026-11-21-d-edge>
  - 2026-12-06 D-Edge : fuite de données de réservations après une cyberattaque <https://fuitesinfos.fr/article/2026-11-26-d-edge>
  - 2026-12-06 123-Magnet : fuite revendiquée visant plus de 95 000 adresses électroniques <https://fuitesinfos.fr/article/2026-12-05-123-magnet>
  - 2026-12-06 Les Produits Naturels : fuite revendiquée exposant 89 989 adresses e-mail <https://fuitesinfos.fr/article/2026-12-05-les-produits-naturels>
  - 2026-12-05 Kha Home Design : fuite revendiquée visant 2 922 clients <https://fuitesinfos.fr/article/2026-12-05-kha-home-design>
  - 2026-12-05 Un Jour Un Homme : fuite revendiquée visant environ 36 000 clients <https://fuitesinfos.fr/article/2026-12-05-un-jour-un-homme>
  - 2026-12-05 Containers du Monde : fuite revendiquée exposant 5 721 adresses e-mail <https://fuitesinfos.fr/article/2026-12-05-containers-du-monde>
  - 2026-12-05 La Boîte à Pizza : fuite revendiquée visant 21 703 clients <https://fuitesinfos.fr/article/2026-12-05-la-boite-a-pizza>
  - 2026-12-05 Technique Extrême : fuite de données revendiquée visant 17 979 personnes <https://fuitesinfos.fr/article/2026-12-05-technique-extreme>
  - 2026-12-05 Toys Shopping : fuite de données revendiquée visant 1 717 clients <https://fuitesinfos.fr/article/2026-12-05-toys-shopping>
notes …d{4}-\d{2}-\d{2}-[a-z0-9-]+)","name":"([^"]+)" returns about 26 dated items with titles. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-05 Les résultats de notre concours et la liste des 15 gagnants… alors heureux ? <https://next.ink/266061/les-resultats-de-notre-concours-et-la-liste-des-15-gagnants-alors-heureux/>
  - 2026-12-05 Flock : Buzz cut ! <https://next.ink/272422/flock-buzz-cut/>
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 10 unseen in-window item(s)
  - 2026-12-05 Die "Dark-Mode"-Pest; Ende ergonomischer Themes? <https://borncity.com/blog/2026/12/06/die-dark-mode-pest-ende-ergonomischer-themes/>
  - 2026-12-05 Diskferry: Mac-Festplatten unter Windows lesen <https://borncity.com/blog/2026/12/06/diskferry-mac-festplatten-unter-windows-lesen/>
  - 2026-12-05 Google-Analyse: Die finanziellen Folgen von LLM-Jacking <https://borncity.com/blog/2026/12/06/google-analyse-die-finanziellen-folgen-von-llm-jacking/>
  - 2026-12-05 Digital Independence Day: Teti.ai – eine Europäische KI aus Italien <https://borncity.com/blog/2026/12/06/digital-independence-day-europaeische-ki-aus-italien/>
  - 2026-12-05 EasyPark-Phishing (Dez. 2026) <https://borncity.com/blog/2026/12/06/easypark-phishing-dez-2026/>
  - 2026-12-05 Cybervorfall bei Versicherungsmakler CLARK <https://borncity.com/blog/2026/12/05/cybervorfall-bei-versicherungsmakler-clark/>
  - 2026-12-05 Cybervorfall bei Kontist-App und Online-Banking <https://borncity.com/blog/2026/12/05/cybervorfall-bei-kontist-app-und-online-banking/>
  - 2026-12-05 Cyberangriff auf die webgo GmbH <https://borncity.com/blog/2026/12/05/cyberangriff-auf-die-webgo-gmbh/>
  - 2026-12-05 Pressemitteilung zum IONOS-Cybervorfall: Lustiges aus dem Paulanergarten … (4.12.2026) <https://borncity.com/blog/2026/12/05/ionos-cybervorfall-lustiges-aus-dem-paulanergarten-4-12-2026/>
  - 2026-12-05 FRITZ patcht CVE-2026-98432 in ersten FRITZ!Boxen <https://borncity.com/blog/2026/12/05/fritz-patcht-cve-2026-98432-in-fritzboxen/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve
notes … cyber stories surface through the article pages and Google News RSS searches (see tio-ch-attacco-informatico). | 2026-12-02 (platform review, from the 2026-12-02T0355Z-intel recipe notes): the Genève listing exposes no article hrefs to extract or the raw bridge. Discover stories with a Google News RSS search (news-search) and then a WebSearch limited to tdg.ch, and read each article with extract.

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, rotation, lookback 29 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico
notes …`extract` per article (S4). | 2026-11-30 (S4): Google News RSS search works through the bridge for Swiss local stories the US-geolocated WebSearch misses: `fetch_source.py feed 'https://news.google.com/rss/search?q=<query>+when:7d&hl=fr&gl=CH&ceid=CH:fr' 20` (use gl=CH); item links are Google redirect pages, so resolve the real article with a title-matched WebSearch limited to the outlet's domain.

## venarix — VenariX [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://venarix.com/blog
notes … 61 days); the listing reads fine; max_staleness_days set to 120. | 2026-10-29 (S4): `extract https://venarix.com/blog` returns the post list cleanly (the raw `url` call returns the Astro shell); newest dated post 2026-08-24, so the 120-day staleness allowance still holds | 2026-11-24 intel fire (v4.25): newest dated post 2026-08-10; the staleness allowance lapses around 2026-12-08, re-judge then.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`).
140 article(s) an earlier fire's agents already saw are left out.
2026-12-06 02:16Z | Nachrichten.fr | nachrichten.fr | de | Bei Cyberangriff auf Gironde Numérique sind Daten abgeflossen → https://nachrichten.fr/bei-cyberangriff-auf-gironde-numerique-sind-daten-abgeflossen/
2026-12-06 00:33Z | BornCity | borncity.com | de | Cyberangriff auf die webgo GmbH
2026-12-05 23:41Z | French Breaches | frenchbreaches.com | fr | ADEENA piraté : les dossiers de primes énergie menacés
2026-12-05 22:58Z | Pasquale Pillitteri | pasqualepillitteri.it | de | Mooney bestätigt Hackerangriff und hat kein Lösegeld gezahlt
2026-12-05 22:54Z | Pasquale Pillitteri | pasqualepillitteri.it | fr | Mooney confirme le piratage et dit n'avoir payé aucune rançon
2026-12-05 22:01Z | French Breaches | frenchbreaches.com | fr | Vous avez réservé un hôtel pour les vacances ? Attention à ces arnaques sur WhatsApp → https://frenchbreaches.com/blog/reservations-hotels-cyberattaques-arnaques-whatsapp
2026-12-05 21:41Z | French Breaches | frenchbreaches.com | fr | Hotelnet piraté : fuite de données de réservations d'hôtels → https://frenchbreaches.com/alertes/hotelnet-cyberattaque-fuite-donnees-reservations-hotels-mxaxuxg8zoxxhjadd3
2026-12-05 21:36Z | French Breaches | frenchbreaches.com | fr | D-EDGE piraté : les données de clients d'hôtels compromises → https://frenchbreaches.com/alertes/cyberattaque-d-edge-fuite-donnees-reservations-hotels-mxaxtm70xpo0booj2jp
2026-12-05 21:17Z | Dukagjini - Lajmet e fundit | dukagjini.com | de | Cyberangriff: Griechisches Steuerportal knapp drei Stunden offline → https://www.dukagjini.com/de/2026/12/cyberangriff-griechisches-steuerportal-knapp-stunden-offline-f0640d/
2026-12-05 21:10Z | French Breaches | frenchbreaches.com | fr | Cyberattaque : des cartes-cadeaux bloquées chez de grandes enseignes à quelques semaines de Noël → https://frenchbreaches.com/blog/intersolve-cyberattaque-cartes-cadeaux-france
2026-12-05 20:45Z | TecnoAndroid | tecnoandroid.it | it | Attacco hacker al Canada: violato NEXCOL, rubati 125.000 file → https://www.tecnoandroid.it/news/attacco-hacker-al-canada-violato-nexcol-rubati-125-000-file-2025066/
2026-12-05 20:44Z | eSecurity Planet | esecurityplanet.com | fr | SAP confirme une cyberattaque : ce que les clients doivent vérifier
2026-12-05 20:30Z | saarnews | saarnews.com | de | Hackerangriff: Jugendherbergen im Saarland warnen Gäste
2026-12-05 20:17Z | Kreta Tipp | kretatipp.de | de | Cyberangriff auf griechische Behörden: myAADE zeitweise abgeschaltet
2026-12-05 20:04Z | ladepeche.fr | ladepeche.fr | fr | "On l'a fait en défensif et non en offensif" : plus d'un mois après la cyberattaque des réfrigérateurs de supermarchés, la France a répondu à l'Iran → https://www.ladepeche.fr/2026/12/05/on-la-fait-en-defensif-et-non-en-offensif-plus-dun-mois-apres-la-cyberattaque-des-refrigerateurs-de-supermarches-la-france-a-repondu-a-liran-13688448.php
2026-12-05 19:55Z | Android Digital | android-digital.de | de | CLARK: Datenleck bei Dienstleister – IBAN und Anträge betroffen → https://www.android-digital.de/security/clark-datenleck-122566/
2026-12-05 19:50Z | schwerin.news | schwerin.news | de | AfD-Datenleck: Datenschutzbehörde kündigt Maßnahmen gegen Meldebehörden an – Ermittlungen gegen Landesverband laufen
2026-12-05 18:44Z | Radio-Canada | ici.radio-canada.ca | fr | Piratage assisté par l’IA : les grandes banques canadiennes se veulent rassurantes → https://ici.radio-canada.ca/article/info/2305273/piratage-ia-banques-canadiennes-cybersecurite
2026-12-05 18:10Z | Kingofgeek | kingofgeek.com | fr | Cyberattaque Gironde Numérique : vos documents transmis à la mairie sont-ils concernés ? → https://www.kingofgeek.com/2026/12/cyberattaque-gironde-numerique-donnees-mairie-que-faire/
2026-12-05 17:44Z | French Breaches | frenchbreaches.com | fr | Les Produits Naturels : une vaste fuite de données clients → https://frenchbreaches.com/alertes/les-produits-naturels-piratage-fuite-donnees-clients-mxapf873iewlm5z1wr
2026-12-05 17:33Z | Fuites Infos | fuitesinfos.fr | fr | Toys Shopping : fuite de données revendiquée visant 1 717 clients → https://fuitesinfos.fr/article/2026-12-05-toys-shopping
2026-12-05 17:05Z | Cyberattaque.org | cyberattaque.org | fr | La Boîte à Pizza : 21 000 commandes diffusées par un hacker
2026-12-05 17:04Z | French Breaches | frenchbreaches.com | fr | La Boîte à Pizza : une importante fuite de données clients → https://frenchbreaches.com/alertes/la-boite-a-pizza-fuite-donnees-piratage-arobases-mxanzds5c9knyusgklt
2026-12-05 17:01Z | French Breaches | frenchbreaches.com | fr | Technique Extrême : des milliers de données clients exposées → https://frenchbreaches.com/alertes/containers-du-monde-fuite-donnees-piratage-arobases-mxansdqtdvcqqu65ekp
2026-12-05 17:00Z | letarnlibre.com | letarnlibre.com | fr | MAZAMET. Mazamet : une cyberattaque a paralysé les services informatiques de la mairie pendant plusieurs jours → https://www.letarnlibre.com/actualite-15921-mazamet-mazamet-une-cyberattaque-a-paralyse-les-services-informatiques-de-la-mairie-pendant-plusieurs-jours
2026-12-05 16:52Z | Seven Radio | sevenradio.fr | fr | Gironde Numérique ciblé par une cyberattaque : des centaines de milliers de fichiers dérobés
2026-12-05 16:51Z | Nordkurier | nordkurier.de | de | Cyberattacke auf IT-Dienstleister: Internet-Seite der Stadt vorerst im Notbetrieb → https://www.nordkurier.de/regional/schwerin/schwerin/cyberattacke-auf-it-dienstleister-internet-seite-der-stadt-vorerst-im-notbetrieb-5060609
2026-12-05 16:46Z | franceinfo | franceinfo.fr | fr | Le syndicat mixte Gironde numérique visé par une cyberattaque, les pirates revendiquent le vol de plus de 200 000 fichiers → https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/le-syndicat-mixte-gironde-numerique-vise-par-une-cyberattaque-les-pirates-revendiquent-le-vol-de-plus-de-200-000-fichiers_8315394.html
2026-12-05 16:42Z | French Breaches | frenchbreaches.com | fr | Beauty Success : une fuite de données clients revendiquée → https://frenchbreaches.com/alertes/beauty-success-piratage-fuite-donnees-clients-mxan7aj43mmofkfhzw6
2026-12-05 16:22Z | Open | open.online | it | Chiedono 200 euro su Whatsapp per confermare il tavolo al ristorante: come funziona la truffa su Superb che coinvolge 300 locali italiani → https://www.open.online/2026/12/05/chiedono-soldi-confermare-tavolo-ristorante-truffa-piattaforma-superb-locali-italiani/
2026-12-05 16:12Z | KarloBag.eu | karlobag.eu | de | Cyberangriff auf webgo: Kundendaten und Schutzmaßnahmen
2026-12-05 16:01Z | ici.fr | ici.fr | fr | Le syndicat mixte Gironde numérique victime d'une cyberattaque → https://www.ici.fr/nouvelle-aquitaine/gironde-33/bordeaux/le-syndicat-mixte-gironde-numerique-victime-d-une-cyberattaque-5535459
2026-12-05 15:34Z | Cyberattaque.org | cyberattaque.org | fr | Xerox : les QR codes de ses imprimantes renvoient vers du porno
2026-12-05 15:30Z | ComputerBase | computerbase.de | de | Kundendaten in Gefahr: Hoster webgo meldet Cyberangriff und rät zum Passwortwechsel → https://www.computerbase.de/news/wirtschaft/cyberangriff-auf-hoster-webgo-angreifer-sollen-zugriff-auf-kundendaten-erhalten-haben.100687/
2026-12-05 15:24Z | Sud Ouest | sudouest.fr | fr | Une cyberattaque cible le syndicat mixte Gironde Numérique, plus de 200 000 fichiers volés selon les pirates → https://www.sudouest.fr/faits-divers/une-cyberattaque-cible-le-syndicat-mixte-gironde-numerique-plus-de-200-000-fichiers-voles-selon-les-pirates-31796915.php
2026-12-05 15:17Z | The Decoder | the-decoder.de | de | KI-Hackerangriff auf Doordash betrifft Nutzer in vier Ländern → https://the-decoder.de/ki-hackerangriff-auf-doordash-betrifft-nutzer-in-vier-laendern/
2026-12-05 15:01Z | Le Figaro | lefigaro.fr | fr | La Grèce met son site fiscal hors ligne après une cyberattaque → https://www.lefigaro.fr/flash-eco/la-grece-met-son-site-fiscal-hors-ligne-apres-une-cyberattaque-20261205
2026-12-05 14:43Z | AK-Kurier | ak-kurier.de | de | Cyberangriff auf Jugendherbergen in Rheinland-Pfalz → https://www.ak-kurier.de/akkurier/www/artikel/179186-cyberangriff-auf-jugendherbergen-in-rheinland-pfalz
2026-12-05 14:28Z | Pasquale Pillitteri | pasqualepillitteri.it | it | Attacco hacker a Mooney rivendicato, 66 GB di IBAN e codici fiscali
2026-12-05 14:19Z | La Voce di New York | lavocedinewyork.com | it | Bitcoin ancora in calo, scende sotto i 42.000 dollari
2026-12-05 14:18Z | Seven Radio | sevenradio.fr | fr | Gironde Numérique visé par une cyberattaque massive : des gigaoctets de données dérobés
2026-12-05 14:02Z | Journal du Geek | journaldugeek.com | fr | Nvidia victime d’un nouveau piratage ? Les hackers réclament une rançon → https://www.journaldugeek.com/2026/12/05/nvidia-victime-dun-nouveau-piratage-les-hackers-reclament-une-rancon/
2026-12-05 13:40Z | Pasquale Pillitteri | pasqualepillitteri.it | de | AstraZeneca gehackt? Inception will Datensätze von 751.000 Patienten haben
2026-12-05 13:32Z | Pasquale Pillitteri | pasqualepillitteri.it | fr | AstraZeneca piraté ? Inception revendique les données de 751 000 patients
2026-12-05 13:31Z | Wochenblatt Reporter | wochenblatt-reporter.de | de | Hackerangriff in Rheinland-Pfalz: Warnung an Herbergsgäste → https://www.wochenblatt-reporter.de/c-ratgeber/hackerangriff-in-rheinland-pfalz-warnung-an-herbergsgaeste_a963244

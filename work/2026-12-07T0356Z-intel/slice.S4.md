# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep closing your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 13 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 5 unseen in-window item(s)
  - 2026-12-06 ArtexPot honeypot exploits ARTEX AI flaws to hack back attackers <https://www.bleepingcomputer.com/news/security/artexpot-honeypot-exploits-artex-ai-flaws-to-hack-back-attackers/> [covered? artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100; artex → 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial]
  - 2026-12-06 Liberty Mutual investigates data breach after hackers email customers <https://www.bleepingcomputer.com/news/security/liberty-mutual-investigates-data-breach-after-hackers-email-customers/>
  - 2026-12-06 Principal Financial Group hit by cyberattack, takes systems offline <https://www.bleepingcomputer.com/news/security/principal-financial-group-cyberattack-forces-systems-offline/>
  - 2026-12-06 FBI urges automated defenses against AI-powered cyberattacks <https://www.bleepingcomputer.com/news/security/fbi-urges-automated-defenses-against-ai-powered-cyberattacks/>
  - 2026-12-06 Monash IVF data breach exposes fertility, patient data <https://www.bleepingcomputer.com/news/security/monash-ivf-data-breach-exposes-fertility-patient-data/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 9 unseen in-window item(s)
  - 2026-12-07 DeepSeek Could Limit Its Most Powerful Models, Citing Cyberattacks <https://databreaches.net/2026/12/06/deepseek-could-limit-its-most-powerful-models-citing-cyberattacks/> [covered? deepseek → 2026-11-29/csirt-italia-ai-agent-bulletin-deepseek-harness-pentagi]
  - 2026-12-06 TH: Bangkok Dusit Medical Services issues statement after cyberattacks on affiliated hospitals <https://databreaches.net/2026/12/06/th-bangkok-dusit-medical-services-issues-statement-after-cyberattacks-on-affiliated-hospitals/>
  - 2026-12-06 Principal Financial Group hit by cyberattack, takes systems offline <https://databreaches.net/2026/12/06/principal-financial-group-hit-by-cyberattack-takes-systems-offline/>
  - 2026-12-06 HK: Hong Kong Baptist Hospital data breaches under investigation <https://databreaches.net/2026/12/06/hk-hong-kong-baptist-hospital-data-breaches-under-investigation/>
  - 2026-12-06 Medical Practice Network Hit by Ransomware: Data of Up to 225,000 Patients Affected <https://databreaches.net/2026/12/06/medical-practice-network-hit-by-ransomware-data-of-up-to-225000-patients-affected/>
  - 2026-12-06 AU: Woolworths Confirms Customer Data Stolen in Cyberattack on 14 Million-Record Database <https://databreaches.net/2026/12/06/au-woolworths-confirms-customer-data-stolen-in-cyberattack-on-14-million-record-database/>
  - 2026-12-06 Japanese artist bait hackers with 600 million fake identities <https://databreaches.net/2026/12/06/japanese-artist-bait-hackers-with-600-million-fake-identities/>
  - 2026-12-06 KR: Personal data of nearly 14,000 prosecution employees leaked through welfare website breach <https://databreaches.net/2026/12/06/kr-personal-data-of-nearly-14000-prosecution-employees-leaked-through-welfare-website-breach/>
  - 2026-12-06 IT: Mooney confirms hacker attack, says no ransom was paid <https://databreaches.net/2026/12/06/it-mooney-confirms-hacker-attack-says-no-ransom-was-paid/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 emperador claims Nestle (CH, Agriculture and Food Production) <https://www.ransomware.live/id/TmVzdGxlQGVtcGVyYWRvcg==>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 7 unseen in-window item(s)
  - 2026-12-07 Couleurs Tropiques (via Arobases) <https://frenchbreaches.com/alertes/couleurs-tropiques-via-arobases-mxciu2valuzv0tqscf>
  - 2026-12-07 Université de Brest (UBO) <https://frenchbreaches.com/alertes/universit-de-brest-ubo-mxcipaefdrzci5k7hcb>
  - 2026-12-06 Educagri <https://frenchbreaches.com/alertes/educagri-mxcfv6op4ki3a707k7e>
  - 2026-12-06 Ma Cave à Vin <https://frenchbreaches.com/alertes/ma-cave-vin-mxcejjl7cyys00d1715>
  - 2026-12-06 Avatacar <https://frenchbreaches.com/alertes/avatacar-mxbuxsyh9cj1wd65d9q>
  - 2026-12-06 WeHunt <https://frenchbreaches.com/alertes/wehunt-mxbt32ubfy0twauslp>
  - 2026-12-06 Archipel Habitat (via Maileva) <https://frenchbreaches.com/alertes/archipel-habitat-via-maileva-mxbstslt357own4apuy>
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 AI企業が開示した暗号解析進展と耐量子暗号への移行前倒しについてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/06/182337>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 3 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items fuitesinfos` lists them)
  - 2026-12-06 Educagri : fuite revendiquée visant 95 080 personnes <https://fuitesinfos.fr/article/2026-12-06-educagri>
  - 2026-12-06 Ma Cave à Vin : fuite de données revendiquée visant 88 047 clients <https://fuitesinfos.fr/article/2026-12-06-ma-cave-a-vin>
  - 2026-12-06 Avatacar : une cyberattaque touche les coordonnées de ses clients <https://fuitesinfos.fr/article/2026-12-06-avatacar>
notes …applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories.

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-06 Defender-Plattform 4.18.26110.5 legt GPO-Import auf DCs lahm <https://borncity.com/blog/2026/12/07/defender-plattform-4-18-26110-5-legt-gpo-import-auf-dcs-lahm/>
  - 2026-12-06 Von Deepfakes bis zur Helpdesk-Identitätsfälschung: Warum stärkere Verifizierung entscheidend ist <https://borncity.com/blog/2026/12/07/von-deepfakes-bis-zur-helpdesk-identitaetsfaelschung-warum-staerkere-verifizierung-entscheidend-ist/>
  - 2026-12-06 BSI Bilanz zu 1 Jahr NIS-2 <https://borncity.com/blog/2026/12/06/bsi-bilanz-zu-1-jahr-nis-2/>
  - 2026-12-06 Sicherheitsvorfall bei Spiele-Plattform IndieGala (Oktober 2026) <https://borncity.com/blog/2026/12/06/sicherheitsvorfall-bei-spiele-plattform-indiegala-oktober-2026/>
  - 2026-12-06 Dark-Mode jetzt im Blog verfügbar <https://borncity.com/blog/2026/12/06/dark-mode-jetzt-im-blog-verfuegbar/>
  - 2026-12-06 Grommunio Update vom 05.12.2026 endet mit http Error 500 <https://borncity.com/blog/2026/12/06/grommunio-update-vom-05-12-2026-endet-mit-http-error-500/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.cyberdaily.au/security · feed https://www.cyberdaily.au/security?format=feed&type=rss
probe: new, 3 unseen in-window item(s)
  - 2026-12-07 The Industry Reacts: The Woolworths Everyday Rewards hack <https://www.cyberdaily.au/security/14543-the-industry-reacts-the-woolworths-everyday-rewards-hack>
  - 2026-12-07 AI could make cyber crime cheaper and easier as Australian losses hit $4.9bn <https://www.cyberdaily.au/security/14542-ai-could-make-cybercrime-cheaper-and-easier-as-australian-losses-hit-4-9-billion>
  - 2026-12-07 Exclusive: Woolworths customer data already for sale on a Russian hacking forum; 10m+ Aussies allegedly impacted <https://www.cyberdaily.au/security/14540-exclusive-woolworths-customer-data-already-for-sale-on-a-russian-hacking-forum-10m-aussies-allegedly-impacted>
notes …record every fire instead of waiting for rotation (13 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 Serveurs : HPE mise sur AMD pour contrer Dell associé à Nvidia <https://www.lemagit.fr/actualites/366655623/Serveurs-HPE-mise-sur-AMD-pour-contrer-Dell-associe-a-Nvidia>
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, rotation, lookback 29 h, bridge, rel C]
url https://www.dpo-partage.fr/
notes …Added 2026-12-06T0355Z-intel: French data-protection practitioners' write-ups that link a victim's own channels and say what the notice leaves unpublished and what a customer does first; cited in the Infomaniak update. Reads with `extract <article URL>`.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve
notes … cyber stories surface through the article pages and Google News RSS searches (see tio-ch-attacco-informatico). | 2026-12-02 (platform review, from the 2026-12-02T0355Z-intel recipe notes): the Genève listing exposes no article hrefs to extract or the raw bridge. Discover stories with a Google News RSS search (news-search) and then a WebSearch limited to tdg.ch, and read each article with extract.

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico
notes …`extract` per article (S4). | 2026-11-30 (S4): Google News RSS search works through the bridge for Swiss local stories the US-geolocated WebSearch misses: `fetch_source.py feed 'https://news.google.com/rss/search?q=<query>+when:7d&hl=fr&gl=CH&ceid=CH:fr' 20` (use gl=CH); item links are Google redirect pages, so resolve the real article with a title-matched WebSearch limited to the outlet's domain.

## venarix — VenariX [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://venarix.com/blog · recipe `sitemap https://venarix.com/blog --prefix https://venarix.com/blog/`
probe: baseline — first read of a sitemap without dates: its 29 pages are recorded, and the next fire's probe lists the pages added since
notes …ed post 2026-08-24, so the 120-day staleness allowance still holds | 2026-11-24 intel fire (v4.25): newest dated post 2026-08-10; the staleness allowance lapses around 2026-12-08, re-judge then. | 2026-12-06 health_cmd: the blog listing page read as an undated sitemap (v4.68, 29 post links compared with the last fire's read). Prompted by the platform review of 2026-12-06 (unprobed active records).

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks.
72 article(s) an earlier fire's agents already saw are left out.
2026-12-07 03:48Z | blue News | bluewin.ch | fr | Cyberattaque: LG Energy Solution suspend sa production mondiale (not among the 651 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-07 03:18Z | zentralplus | zentralplus.ch | de | Cyberangriff auf Batteriehersteller → https://www.zentralplus.ch/news/cyberangriff-auf-batteriehersteller-2916629/
2026-12-07 03:00Z | SRF | srf.ch | de | Cyberangriff entdeckt: LG Energy Solution stellt Produktion ein. (not among the 118 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-06 11:26Z | Rhône FM | rhonefm.ch | fr | Cyberattaques impliquant l'IA: 12 signalements reçus jusqu'ici
2026-12-07 03:30Z | TradingView | de.tradingview.com | de | Batteriehersteller LG Energy Solution stoppt nach Cyberangriff Produktion weltweit
2026-12-07 03:24Z | upday News | upday.com | de | Stromausfall und Hackerangriff: So schützt du deinen Haushalt → https://www.upday.com/de/stromausfall-und-hackerangriff-so-schutzt-du-deinen-haushalt/9zq6cpx
2026-12-07 03:19Z | AD HOC NEWS | ad-hoc-news.de | de | Osaka Gas-Aktie: Neun Online-Dienste nach Cyberangriff gestoppt → https://www.ad-hoc-news.de/boerse/news/nebenwerte/osaka-gas-aktie-neun-online-dienste-nach-cyberangriff-gestoppt/70651363
2026-12-07 02:50Z | 재경일보 | news.jkn.co.kr | de | LG Energy Solution blockiert nach Cyberangriff interne Systeme weltweit – Produktionsstopp noch in Prüfung → https://news.jkn.co.kr/editions/german/post/1149033
2026-12-07 02:50Z | 재경일보 | news.jkn.co.kr | fr | LG Energy Solution coupe ses systèmes mondiaux suite à une cyberattaque ; l'impact sur la production est en cours d'évaluation → https://news.jkn.co.kr/editions/french/post/1149031
2026-12-07 02:45Z | 재경일보 | news.jkn.co.kr | de | LG Energy Solution stoppt weltweite Produktion nach Cyberangriff mit Ransomware-Verdacht → https://news.jkn.co.kr/editions/german/post/1149026
2026-12-07 02:37Z | WELT | welt.de | de | Südkorea: LG stoppt nach Cyberangriff weltweite Batterieproduktion → https://www.welt.de/wirtschaft/article6b1619f25dd56e60f2c902bd/suedkorea-lg-stoppt-nach-cyberangriff-weltweite-batterieproduktion.html
2026-12-07 02:30Z | 재경일보 | news.jkn.co.kr | de | LG Energy Solution stoppt nach Cyberangriff sämtliche Produktionslinien und unterbricht Netzwerk zur Eindämmung von Schäden → https://news.jkn.co.kr/editions/german/post/1148963
2026-12-07 02:30Z | 재경일보 | news.jkn.co.kr | fr | LG Energy Solution suspend l'intégralité de ses lignes de production suite à une cyberattaque et coupe son réseau pour limiter les dégâts → https://news.jkn.co.kr/editions/french/post/1148962
2026-12-07 02:27Z | Handelsblatt | handelsblatt.com | de | Hackerangriff: LG stoppt weltweite Batterieproduktion
2026-12-07 02:26Z | Salzburger Nachrichten | sn.at | de | LG stoppt wegen Cyberangriff Batterieproduktion weltweit → https://www.sn.at/wirtschaft/welt/lg-stoppt-wegen-cyberangriff-batterieproduktion-weltweit-art-688053
2026-12-07 02:23Z | Südtirol News | suedtirolnews.it | de | LG stoppt wegen Cyberangriff Batterieproduktion weltweit → https://www.suedtirolnews.it/wirtschaft/lg-stoppt-wegen-cyberangriff-batterieproduktion-weltweit
2026-12-07 02:16Z | Handelsblatt | handelsblatt.com | de | Hackerangriffe: Cyberangriff verzögert IPO des japanischen Unternehmens WHI
2026-12-07 02:16Z | AD HOC NEWS | ad-hoc-news.de | de | LG Energy Solution stoppt weltweit Batterieproduktion nach Cyberangriff → https://www.ad-hoc-news.de/wirtschaft/lg-energy-solution-stoppt-weltweit-batterieproduktion-nach-cyberangriff/70651292
2026-12-07 02:07Z | Investing.com France | fr.investing.com | fr | Les actions LG Energy Solution chutent après une cyberattaque mondiale
2026-12-07 02:07Z | Investing.com - Quotazioni, Borsa, Economia e Finanza | it.investing.com | it | Le azioni LG Energy Solution ai minimi di 2 settimane dopo un cyberattacco
2026-12-07 01:38Z | TradingView | tradingview.com | fr | Le fabricant de batteries LG Energy Solution suspend l'activité de ses usines dans le monde entier à la suite d'une cyberattaque (not among the 117 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-07 01:26Z | Boursorama | boursorama.com | fr | EN EXCLUSIVITÉ-Une cyberattaque perturbe le projet d'introduction en bourse de WHI, une société de logiciels s → https://www.boursorama.com/bourse/actualites/en-exclusivite-une-cyberattaque-perturbe-le-projet-d-introduction-en-bourse-de-whi-une-societe-de-logiciels-soutenue-par-bain-selon-certaines-sources-75d209c65993bb12093a034b77d38920
2026-12-07 01:26Z | TradingView | it.tradingview.com | it | Secondo alcune fonti, un attacco informatico ha compromesso il piano di quotazione in borsa della società di software WHI, sostenuta da Bain
2026-12-07 01:24Z | MarketScreener Schweiz | ch.marketscreener.com | de | Australische Woolworths: Stichprobe von Kundendaten nach Cyberangriff online veröffentlicht
2026-12-07 01:12Z | MarketScreener Deutschland | de.marketscreener.com | de | Batteriehersteller LG Energy Solution setzt Werke weltweit nach Cyberangriff außer Betrieb
2026-12-07 01:12Z | MarketScreener Italia | it.marketscreener.com | it | LG Energy Solution sospende gli stabilimenti in tutto il mondo dopo un attacco informatico
2026-12-07 00:53Z | French Breaches | frenchbreaches.com | fr | Cyberattaque : un géant mondial des logiciels de gestion ciblé, 703 Go de données revendiqués par des pirates → https://frenchbreaches.com/blog/infor-cyberattaque-everest-fuite-donnees-code-source
2026-12-07 00:41Z | MarketScreener Schweiz | ch.marketscreener.com | de | Cyberangriff bringt IPO-Pläne des von Bain unterstützten Softwareunternehmens WHI durcheinander, sagen Quellen
2026-12-07 00:41Z | Zonebourse Suisse | ch.zonebourse.com | fr | Une cyberattaque perturbe le projet d’introduction en Bourse de l’éditeur de logiciels WHI, soutenu par Bain, selon des sources
2026-12-07 00:41Z | MarketScreener Italia | it.marketscreener.com | it | Il cyberattacco compromette il piano di IPO della società software WHI sostenuta da Bain, secondo alcune fonti
2026-12-07 00:40Z | TradingView | tradingview.com | de | Cyberangriff durchkreuzt laut Insidern die Börsengangpläne des von Bain unterstützten Softwareunternehmens WHI (not among the 117 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-07 00:36Z | French Breaches | frenchbreaches.com | fr | Cyberattaque : Nestlé ciblé par un groupe de pirates qui réclame 80 millions de dollars de rançon → https://frenchbreaches.com/blog/nestle-cyberattaque-ransomware-emperador-fuite-donnees
2026-12-07 00:16Z | French Breaches | frenchbreaches.com | fr | Couleur Tropiques piraté : les données clients divulguées → https://frenchbreaches.com/alertes/couleur-tropiques-piratage-arobases-fuite-donnees-clients-mxciu2valuzv0tqscf
2026-12-07 00:12Z | French Breaches | frenchbreaches.com | fr | Université de Brest piratée : 30 000 étudiants exposés → https://frenchbreaches.com/alertes/universite-brest-ubo-piratage-fuite-donnees-etudiants-mxcipaefdrzci5k7hcb
2026-12-07 00:05Z | 재경일보 | news.jkn.co.kr | fr | Robert Kiyosaki, auteur de "Père riche, père pauvre" : "J'ai tout vendu en cryptomonnaies... par crainte du piratage par l'IA" → https://news.jkn.co.kr/editions/french/post/1148515
2026-12-06 23:36Z | Cyberattaque.org | cyberattaque.org | fr | Nestlé : un groupe ransomware réclame 80 millions de dollars et menace de diffuser des données internes
2026-12-06 23:26Z | Fuites Infos | fuitesinfos.fr | fr | Ma Cave à Vin : fuite de données revendiquée visant 88 047 clients → https://fuitesinfos.fr/article/2026-12-06-ma-cave-a-vin
2026-12-06 22:55Z | Cyberattaque.org | cyberattaque.org | fr | Educagri : les données de 100 000 personnes en fuite après une cyberattaque
2026-12-06 22:52Z | French Breaches | frenchbreaches.com | fr | Educagri piraté : 101 000 personnes potentiellement exposées → https://frenchbreaches.com/alertes/educagri-piratage-fuite-donnees-enseignement-agricole-mxcfv6op4ki3a707k7e
2026-12-06 22:24Z | Radio France | radiofrance.fr | fr | L'IA gère désormais les cyberattaques quasiment en autonomie, "avec un pirate qui la regarde travailler" → https://www.radiofrance.fr/franceculture/podcasts/l-info-de-france-culture/l-ia-gere-desormais-les-cyberattaques-quasiment-en-autonomie-avec-un-pirate-qui-la-regarde-travailler-2872640
2026-12-06 22:16Z | French Breaches | frenchbreaches.com | fr | Ma Cave à Vin piraté : 91 000 clients exposés → https://frenchbreaches.com/alertes/ma-cave-a-vin-piratage-fuite-donnees-clients-mxcejjl7cyys00d1715
2026-12-06 21:13Z | Linformatique.org | linformatique.org | fr | Confidentialité WhatsApp, passkeys et verrous contre le piratage → https://www.linformatique.org/confidentialite-whatsapp-passkeys-securite/
2026-12-06 21:03Z | AktienCheck.de | aktiencheck.de | de | SAF-HOLLAND: Starkes Q1 trotz Cyberattacke - Aktienanalyse
2026-12-06 20:53Z | Netz Trends | netz-trends.de | de | webgo-Cyberangriff: Zugriff auf Kundendaten, Bankdaten möglich
2026-12-06 20:37Z | French Breaches | frenchbreaches.com | fr | Piratage d’EduConnect : les données de millions d’élèves désormais accessibles gratuitement sur le dark web → https://frenchbreaches.com/blog/educonnect-piratage-donnees-eleves-publication-gratuite-dark-web

# Victim channels behind covered incidents — 1 changed of 13 watched (0 seeded, 0 unreadable, 11 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://www.nomachine.com/SU11X00295
entries 2026-11-29/nomachine-personal-edition-windows-installer-trojanised · +4/−8 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + - [SEARCH](https://kb.nomachine.com/SU11X00295)
  + - [nm_search_template](https://none/)
  + [English](https://www.nomachine.com/world-wide-page)
  + - [English](https://www.nomachine.com/world-wide-page)

Re-rendered (re-seeded, not compared): https://infomaniakstatus.com/fr/l1jPWM4PEW (2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily)

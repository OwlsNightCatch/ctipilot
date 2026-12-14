# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 9 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-13 Cloudflare to stop its 1.1.1.1 DNS service in Belgium on January 2 <https://www.bleepingcomputer.com/news/security/cloudflare-to-stop-its-1111-dns-service-in-belgium-on-january-2/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items databreaches-net` lists them)
  - 2026-12-13 SinCity Hosting LLC’s “Request for Official Company Documentation” <https://databreaches.net/2026/12/13/sincity-hosting-llcs-request-for-offical-company-documentation/>
  - 2026-12-13 This autumn, AI agents began stealing money from lenders and banks — read Group-1B’s report <https://databreaches.net/2026/12/13/this-autumn-ai-agents-began-stealing-money-from-lenders-and-banks-read-group-1bs-report/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`, probed as `ransomware-live claims --country CH --count 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 4 unseen in-window item(s)
  - 2026-12-13 ven0m claims JMCO (CH, Not Found) <https://www.ransomware.live/id/Sk1DT0B2ZW4wbQ==>
  - 2026-12-13 ven0m claims BTEE SA (CH, Energy & Utilities) <https://www.ransomware.live/id/QlRFRSBTQUB2ZW4wbQ==>
  - 2026-12-13 ven0m claims Mybat.ch (CH, Technology) <https://www.ransomware.live/id/TXliYXQuY2hAdmVuMG0=>
  - 2026-12-13 ven0m claims Kestuboua (CH, Not Found) <https://www.ransomware.live/id/S2VzdHVib3VhQHZlbjBt>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 6 unseen in-window item(s)
  - 2026-12-14 Atlantique Caisses Systèmes (ACS) <https://frenchbreaches.com/alertes/atlantique-caisses-syst-mes-acs-mxmmtqttw9i9dyffqsq>
  - 2026-12-13 La Ligue Francophone de Football (LFFS) <https://frenchbreaches.com/alertes/la-ligue-francophone-de-football-lffs-mxm69v3j8auqsjidqds>
  - 2026-12-13 Office de Tourisme de l'Auxerrois <https://frenchbreaches.com/alertes/office-de-tourisme-de-l-auxerrois-mxm3tc0261dilidg9sv>
  - 2026-12-13 Coopérative U (via Bazaarvoice) <https://frenchbreaches.com/alertes/coop-rative-u-via-bazaarvoice-mxm3mddzbsoqft7i6uu>
  - 2026-12-13 You Vape <https://frenchbreaches.com/alertes/you-vape-mxm3xuni5tejv31stmc>
  - 2026-12-13 Pôle Éco-conception <https://frenchbreaches.com/alertes/p-le-co-conception-mxlcpqd92yvv6i1btb6>
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-14 ALLA FRANCE : fuite de données revendiquée portant sur 376 Go de fichiers <https://fuitesinfos.fr/article/2026-11-20-alla-france>
  - 2026-12-13 YouVape : cyberattaque sur un outil interne, données de clients consultées <https://fuitesinfos.fr/article/2026-12-13-youvape>
  - 2026-12-13 Coopérative U : fuite de données chez son prestataire d'avis clients <https://fuitesinfos.fr/article/2026-12-13-cooperative-u>
  - 2026-12-13 Office de tourisme de l'Auxerrois : fuite de données d'environ 2 000 adresses e-mail <https://fuitesinfos.fr/article/2026-12-12-office-de-tourisme-de-l-auxerrois>
notes …- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 8 unseen in-window item(s)
  - 2026-12-13 Microsoft 365 verliert die Aktivierung (Dez. 2026) <https://borncity.com/blog/2026/12/14/microsoft-365-verliert-die-aktivierung/>
  - 2026-12-13 MC1585908: Microsoft 365-App-Rollback auf 2608 im Dez. 2026 <https://borncity.com/blog/2026/12/14/mc1585908-microsoft-365-apps-rollback-auf-2608/>
  - 2026-12-13 Workshop: GePenar: AppLocker DeepDive von Mark Heitbrink (14.01.2027) <https://borncity.com/blog/2026/12/14/workshop-gepenar-applocker-deepdive-von-mark-heitbrink-14-01-2027/>
  - 2026-12-13 Azure Storage Probleme in verschiedenen Regionen (13.12.2026) <https://borncity.com/blog/2026/12/13/azure-storage-probleme-in-verschiedenen-regionen-13-12-2026/>
  - 2026-12-13 Praxisbericht: NemesIIS im Exchange-Log – Teil 3 <https://borncity.com/blog/2026/12/13/praxisbericht-nemesiis-im-exchange-log-teil-3/>
  - 2026-12-13 NemesIIS und ASP.NET-Kompromittierungen finden – Teil 2 <https://borncity.com/blog/2026/12/13/nemesiis-und-asp-net-kompromittierungen-finden-teil-2/>
  - 2026-12-13 Cyberangriffswelle weltweit (NemesIIS, ASP.NET) – Teil 1 <https://borncity.com/blog/2026/12/13/cyberangriffswelle-in-den-usa-nemesiis-asp-net/>
  - 2026-12-13 US Trace Act und Chinas AI-Restriktion befeuern LLM-Downloads <https://borncity.com/blog/2026/12/13/us-trace-act-und-chinas-ai-restriktion-befeuern-llm-downloads/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.cyberdaily.au/security · feed https://www.cyberdaily.au/security?format=feed&type=rss
probe: new, 5 unseen in-window item(s)
  - 2026-12-14 Australia must prepare for next generation of cyber threats, academic warns <https://www.cyberdaily.au/security/14579-australia-must-prepare-for-next-generation-of-cyber-threats-academic-warns>
  - 2026-12-14 NZ Reserve Bank pulls website offline after discovering vulnerabilities <https://www.cyberdaily.au/security/14577-nz-reserve-bank-pulls-website-offline-after-discovering-vulnerabilities>
  - 2026-12-14 Exclusive: Hacker behind Woolworths breach offers Australia Post data for sale on hacking forum <https://www.cyberdaily.au/security/14576-exclusive-hacker-behind-woolworths-breach-offers-australia-post-data-for-sale-on-hacking-forum>
  - 2026-12-14 Australian Army targets cyber defence at Exercise Cyber Sentinels <https://www.cyberdaily.au/security/14575-australian-army-targets-cyber-defence-at-exercise-cyber-sentinels>
  - 2026-12-14 Monash IVF treatment records published to dark web <https://www.cyberdaily.au/security/14574-monash-ivf-treatment-records-published-to-darkweb>
notes …record every fire instead of waiting for rotation (13 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  LUCAS PINHEIRO BRAATHEN <https://www.tio.ch/temi/lucas-pinheiro-braathen>
notes …set so the planner probes this record mechanically, tested live: the topic page's links read as an undated sitemap: after the first read only new links show, every article of the topic being on point.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 5 unseen in-window item(s)
  - 2026-12-13 Servette: Gourvennec s’excuse après le naufrage à Lucerne <https://www.tdg.ch/servette-gourvennec-sexcuse-apres-le-naufrage-a-lucerne-315600366627>
  - 2026-12-13 Servette: ce club en crise doit se poser les bonnes questions <https://www.tdg.ch/servette-ce-club-en-crise-doit-se-poser-les-bonnes-questions-205949836521>
  - 2026-12-13 Super League en direct: Servette affronte Lucerne, un concurrent direct au classement <https://www.tdg.ch/servette-affronte-lucerne-un-concurrent-direct-au-classement-807765731380>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
149 article(s) an earlier fire's agents already saw are left out.
2026-12-14 00:49Z | The Cryptonomist | cryptonomist.ch | it | Attacco hacker a Binance nel 2019 → https://cryptonomist.ch/2026/12/14/attacco-hacker-a-binance-2/
2026-12-14 03:48Z | Cyberattaque.org | cyberattaque.org | fr | Atlantique Caisses Systèmes : les données de 8 000 clients et prospects en fuite après une cyberattaque
2026-12-14 03:40Z | Foro3D | foro3d.com | fr | The Fight for Beardlandia remplace les ennemis par des pirates s'il détecte une copie piratée
2026-12-14 03:12Z | French Breaches | frenchbreaches.com | fr | À l’approche de Noël, une cyberattaque paralyse les cartes cadeaux de grandes enseignes
2026-12-14 02:53Z | Fuites Infos | fuitesinfos.fr | fr | ALLA FRANCE : fuite de données revendiquée portant sur 376 Go de fichiers → https://fuitesinfos.fr/article/2026-11-20-alla-france
2026-12-14 02:50Z | Les Nouvelles Calédoniennes | lnc.nc | fr | Australie : une cyberattaque coûte près de 13 milliards de francs au géant des supermarchés Woolworths
2026-12-14 02:41Z | Il Globo | ilglobo.com | it | L’attacco informatico è costato a Woolworths 180 milioni di dollari in mancate vendite
2026-12-14 02:29Z | France 24 | france24.com | fr | Australie : 108 millions d'euros de manque à gagner pour Woolworths après une cyberattaque → https://www.france24.com/fr/info-en-continu/20261214-australie-108-millions-d-euros-de-manque-%C3%A0-gagner-pour-woolworths-apr%C3%A8s-une-cyberattaque
2026-12-14 02:03Z | French Breaches | frenchbreaches.com | fr | Atlantique Caisses Systèmes : une fuite de données revendiquée → https://frenchbreaches.com/alertes/atlantique-caisses-systemes-cyberattaque-fuite-donnees-crm-mxmmtqttw9i9dyffqsq
2026-12-14 01:36Z | Coinfomania | coinfomania.com | fr | Des failles de sécurité révélées dans le piratage de Binance → https://coinfomania.com/fr/insights-into-binances-2019-hack-reveal-security-oversights-fr/
2026-12-14 01:32Z | Vietnam.vn | vietnam.vn | de | Überraschende Zahlen zu Ransomware-Angriffen.
2026-12-14 01:30Z | French Breaches | frenchbreaches.com | fr | Microsoft dans la tourmente : plus de 1 300 failles de sécurité et des milliers de serveurs déjà attaqués → https://frenchbreaches.com/blog/microsoft-cyberattaques-mondiales-failles-securite-decembre-2026
2026-12-14 01:23Z | French Breaches | frenchbreaches.com | fr | Le gestionnaire de mots de passe 1Password piraté, des données personnelles de clients dérobées
2026-12-14 01:19Z | Il Globo | ilglobo.com | it | Diffusi i dati dei pazienti dopo l’attacco informatico al Monash IVF
2026-12-14 01:09Z | Le Figaro | lefigaro.fr | fr | Australie : 109 millions d’euros de manque à gagner pour les supermarchés Woolworths après une cyberattaque → https://www.lefigaro.fr/international/australie-environ-109-millions-d-euros-de-manque-a-gagner-pour-les-supermarches-woolworths-apres-une-cyberattaque-20261214
2026-12-14 00:56Z | French Breaches | frenchbreaches.com | fr | Cyberattaque contre Regus : des pirates réclament 800 000 dollars et menacent de publier des données de salariés → https://frenchbreaches.com/blog/regus-cyberattaque-fuite-donnees-salaries-coworking
2026-12-14 00:48Z | Outre-mer La 1ère | la1ere.franceinfo.fr | fr | Australie : la cyberattaque contre Woolworths coûte déjà 180 millions de dollars au géant des supermarchés
2026-12-14 00:30Z | TradingView | tradingview.com | fr | Australie : 117 M USD de manque à gagner pour les supermarchés Woolworths après une cyberattaque (not among the 124 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-14 00:28Z | French Breaches | frenchbreaches.com | fr | Cyberattaque : après Nantes, Lyon et Lorient un prestataire équipant près de 70 clubs sportifs potentiellement piraté
2026-12-14 00:12Z | Pause Hardware | pausehardware.com | fr | Un accès compromis expose les identités derrière les personnages d’EVE Online et Vanguard → https://pausehardware.com/eve-online-fuite-donnees-comptes-vanguard/
2026-12-13 23:36Z | Investing.com Deutsch | de.investing.com | de | Woolworths: Online-Handel nach Cyberangriff weiter lahmgelegt – Wiederaufnahme ungewiss
2026-12-13 23:36Z | Investing.com France | fr.investing.com | fr | Woolworths : les achats en ligne toujours suspendus après une cyberattaque
2026-12-13 23:36Z | Investing.com - Quotazioni, Borsa, Economia e Finanza | it.investing.com | it | Woolworths: l’e-commerce resta offline dopo il cyberattacco
2026-12-13 22:28Z | French Breaches | frenchbreaches.com | fr | Cyberattaque : un géant mondial des logiciels de gestion ciblé, 703 Go de données revendiqués par des pirates
2026-12-13 22:23Z | French Breaches | frenchbreaches.com | fr | Piratage des impôts : la CNIL épingle le fisc après le vol de données de plus d’un million de personnes → https://frenchbreaches.com/blog/cnil-mise-en-demeure-dgfip-piratage-impots-cadastre
2026-12-13 22:22Z | French Breaches | frenchbreaches.com | fr | Les pirates à leur tour piratés : les données de 335 000 membres d'un forum cybercriminel divulguées
2026-12-13 22:02Z | French Breaches | frenchbreaches.com | fr | SEGA victime d'une fuite massive de données touchant 2,2 millions d'adresses email
2026-12-13 22:01Z | French Breaches | frenchbreaches.com | fr | Contabo victime d'une cyberattaque, l'hébergeur allemand confirme une intrusion dans ses systèmes
2026-12-13 22:00Z | French Breaches | frenchbreaches.com | fr | Smith & Wesson piraté ? 47,8 Go de données sensibles revendiqués
2026-12-13 21:58Z | French Breaches | frenchbreaches.com | fr | L'application de gestion de tâches Todoist piratée, les données de 6 % de ses utilisateurs dérobées
2026-12-13 21:47Z | Zonebourse Suisse | ch.zonebourse.com | fr | Monash IVF Group confirme la publication en ligne de données de patients volées lors d’une cyberattaque
2026-12-13 21:43Z | French Breaches | frenchbreaches.com | fr | Private jets: Villiers targeted by cyberattack, customer and flight data potentially stolen
2026-12-13 21:43Z | French Breaches | frenchbreaches.com | fr | Cyberattack against Regus: hackers demand $800,000 and threaten to publish employee data
2026-12-13 21:43Z | French Breaches | frenchbreaches.com | fr | Cyberattack: an insurance giant with operations in France threatened with a leak of 1.5 million documents
2026-12-13 21:42Z | French Breaches | frenchbreaches.com | fr | Ryanair confirms data breach affecting 500,000 passengers after incident at its payment provider
2026-12-13 20:51Z | ad-hoc-news.de | ad-hoc-news.de | de | EVE Online: Datenleck legt E-Mail-Adressen und Charakternamen offen
2026-12-13 20:51Z | ad-hoc-news.de | ad-hoc-news.de | de | Fnatic-Datenleck: Have I Been Pwned verzeichnet 269.727 Konten
2026-12-13 19:56Z | L'Agefi | agefi.fr | fr | Les cyberattaques se multiplient dans le secteur aérien européen → https://www.agefi.fr/news/entreprises/les-cyberattaques-se-multiplient-dans-le-secteur-aerien-en-europe
2026-12-13 19:23Z | iPhonote | iphonote.com | fr | Courses U : fuite de données chez le prestataire d’avis
2026-12-13 19:11Z | La Presse de Tunisie | lapresse.tn | fr | Etats-Unis: Le Pentagone enquête sur un piratage présumé dans ses réseaux informatiques
2026-12-13 18:54Z | Solutions-Numeriques | solutions-numeriques.com | fr | L’État reconnaît deux cyberattaques en vingt-quatre heures → https://www.solutions-numeriques.com/letat-reconnait-deux-cyberattaques-en-vingt-quatre-heures/
2026-12-13 18:27Z | TradingView | fr.tradingview.com | fr | Australie : 108 millions d'euros de manque à gagner pour Woolworths après une cyberattaque
2026-12-13 18:22Z | FrenchBreaches | frenchbreaches.com | fr | Football en salle : une fuite de données touche la LFFS → https://frenchbreaches.com/alertes/lffs-football-en-salle-belgique-fuite-donnees-bigleagues-mxm69v3j8auqsjidqds
2026-12-13 18:06Z | Cyberattaque.org | cyberattaque.org | fr | Cyberattaque chez Gîtes de France : des vacanciers ciblés par de faux messages sur WhatsApp
2026-12-13 17:41Z | Matrice Digitale | matricedigitale.it | it | Cyberattacco alla UK Atomic Energy Authority: siti sicuri → https://www.matricedigitale.it/2026/12/13/cyberattacco-uk-atomic-energy-authority-microsoft-nucleare/

# Victim channels behind covered incidents — 0 changed of 17 watched (0 seeded, 2 unreadable, 14 unchanged)

No victim page changed since an earlier fire read it. Nothing to triage here.

Unreadable this fire (open one by hand only when its incident is still developing): https://infomaniakstatus.com/fr/l1jPWM4PEW (396 characters); https://pksoftech.ch/de/newsreader/Cyberangriff-auf-die-PKSoftechAG (396 characters)

Re-rendered (re-seeded, not compared): https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack)

Home-region incident entries of the last 72 h that cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador (nestle cybersecurity incident)
- 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries (immigration systems god mode at the border)

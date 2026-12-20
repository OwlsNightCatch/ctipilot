# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 12 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-19 Fake fixes in OpenAI Codex, Claude Code GitHub Issues push malware <https://www.bleepingcomputer.com/news/security/fake-fixes-in-openai-codex-claude-code-github-issues-push-malware/>
  - 2026-12-19 Konami breach impacts up to 2.24 million accounts dating back to 2003 <https://www.bleepingcomputer.com/news/security/konami-breach-impacts-up-to-224-million-accounts-dating-back-to-2003/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-19 IKEA investigates customer data exposure following Yotpo breach <https://cyberinsider.com/ikea-yotpo-data-breach/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 7 unseen in-window item(s)
  - 2026-12-20 Attorney General James Secures $1.1 Million and Cybersecurity Reforms from Evolve Bank After Data Breach <https://databreaches.net/2026/12/19/attorney-general-james-secures-1-1-million-and-cybersecurity-reforms-from-evolve-bank-after-data-breach/>
  - 2026-12-19 About 350,000 Albertans may be affected by cyberattack, province says <https://databreaches.net/2026/12/19/about-350000-albertans-may-be-affected-by-cyberattack-province-says/>
  - 2026-12-19 Oxnard Union confirms data breach two weeks after cyberattack <https://databreaches.net/2026/12/19/oxnard-union-confirms-data-breach-two-weeks-after-cyberattack/>
  - 2026-12-19 Never-before-seen cyberweapon used in US water system attacks <https://databreaches.net/2026/12/19/never-before-seen-cyberweapon-used-in-us-water-system-attacks/>
  - 2026-12-19 Deloitte data breach exposed info of nearly 390,000 employees <https://databreaches.net/2026/12/19/deloitte-data-breach-exposed-info-of-nearly-390000-employees/>
  - 2026-12-19 Clinic owner sentenced in multimillion-dollar fraud scheme involving non-existent psychotherapy services <https://databreaches.net/2026/12/19/clinic-owner-sentenced-in-multimillion-dollar-fraud-scheme-involving-non-existent-psychotherapy-services/>
  - 2026-12-19 AI Attack Tools are Making Margin Calls on Tech Debt <https://databreaches.net/2026/12/19/ai-attack-tools-are-making-margin-calls-on-tech-debt/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`, probed as `ransomware-live claims --country CH --count 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 8 unseen in-window item(s)
  - 2026-12-19 ven0m claims Kimai Valais (CH, Other) <https://www.ransomware.live/id/S2ltYWkgVmFsYWlzQHZlbjBt>
  - 2026-12-19 ven0m claims BTEE Airport Leak (CH, Transportation) <https://www.ransomware.live/id/QlRFRSBBaXJwb3J0IExlYWtAdmVuMG0=>
  - 2026-12-19 ven0m claims Letunnel.com (CH, Technology) <https://www.ransomware.live/id/TGV0dW5uZWwuY29tQHZlbjBt>
  - 2026-12-19 ven0m claims City of Liddes (CH, Government & Defense) <https://www.ransomware.live/id/Q2l0eSBvZiBMaWRkZXNAdmVuMG0=>
  - 2026-12-19 ven0m claims Valais State Employee Union (CH, Government & Defense) <https://www.ransomware.live/id/VmFsYWlzIFN0YXRlIEVtcGxveWVlIFVuaW9uQHZlbjBt>
  - 2026-12-19 ven0m claims JMCO Full Festivals (CH, Hospitality) <https://www.ransomware.live/id/Sk1DTyBGdWxsIEZlc3RpdmFsc0B2ZW4wbQ==>
  - 2026-12-19 ven0m claims Cens (CH, Not Found) <https://www.ransomware.live/id/Q2Vuc0B2ZW4wbQ==>
  - 2026-12-19 Falcon claims Transocean Ltd (CH, Energy & Utilities) <https://www.ransomware.live/id/VHJhbnNvY2VhbiBMdGRARmFsY29u>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## zaufana-trzecia-strona — Zaufana Trzecia Strona [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://zaufanatrzeciastrona.pl/ · feed https://zaufanatrzeciastrona.pl/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-19 Weekendowa Lektura: odcinek 707 [2026-12-19]. Bierzcie i czytajcie <https://zaufanatrzeciastrona.pl/post/weekendowa-lektura-odcinek-707-2026-12-19-bierzcie-i-czytajcie/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 26 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items frenchbreaches` lists them)
  - 2026-12-20 JM Contactless <https://frenchbreaches.com/alertes/jm-contactless-mxv8dig6yhf9q9do59k>
  - 2026-12-20 Office public de l'habitat d'Aubervilliers <https://frenchbreaches.com/alertes/office-public-de-l-habitat-d-aubervilliers-mxv8ajkmu75rrk6a5m9>
  - 2026-12-20 Les Jours <https://frenchbreaches.com/alertes/les-jours-mxv87o4uocug1k663a>
  - 2026-12-20 Unigift <https://frenchbreaches.com/alertes/unigift-mxv0zft4hkdr508h4kc>
  - 2026-12-20 Université de Bâle (Universität Basel) <https://frenchbreaches.com/alertes/universit-de-b-le-universit-t-basel-mxv0y3l8glfnbvrkbou>
  - 2026-12-19 Kimai Valais (JM Contactless) <https://frenchbreaches.com/alertes/kimai-valais-jm-contactless-mxuyw7aa1un3lguxk7>
  - 2026-12-19 Fédération des magistrats, des enseignants et du personnel de l'État du Valais (FMEP) <https://frenchbreaches.com/alertes/f-d-ration-des-magistrats-des-enseignants-et-du-personnel-de-l-tat-du-valais-fmep-mxuyp6adbr3r46eou3u>
  - 2026-12-19 Tunnel du Grand-Saint-Bernard (TGSB / SISEX) <https://frenchbreaches.com/alertes/tunnel-du-grand-saint-bernard-tgsb-sisex-mxuyhyh6sdzerzsydk>
  - 2026-12-19 Office de tourisme de Fouesnant-les Glénan (via Nurtik) <https://frenchbreaches.com/alertes/office-de-tourisme-de-fouesnant-les-gl-nan-via-nurtik-mxuy3uvcj4tsvxtrtio>
  - 2026-12-19 La Clusaz (via e-Liberty) <https://frenchbreaches.com/alertes/la-clusaz-via-e-liberty-mxuxms46anafbd94ejs>
  - 2026-12-19 Le Journal du Dimanche (JDD) <https://frenchbreaches.com/alertes/le-journal-du-dimanche-jdd-mxuxw75e2esrmv9y3g5>
  - 2026-12-19 CONSUEL <https://frenchbreaches.com/alertes/consuel-mxuslp49xffi47mmuf>
  - … 14 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-19T15:40Z: read the listing for what the source published between the lookback start and then
  - 2026-12-20 Le Journal du Dimanche victime d'une cyberattaque contre son site <https://fuitesinfos.fr/article/2026-12-19-le-journal-du-dimanche>
  - 2026-12-19 CONSUEL : fuite de données sur les dossiers d'installations électriques <https://fuitesinfos.fr/article/2026-12-19-consuel>
  - 2026-12-19 Wylson et Fuchsia Paris : fuite de données revendiquée visant 1 278 clients <https://fuitesinfos.fr/article/2026-12-19-wylson-et-fuchsia-paris>
  - 2026-12-19 Challenge Diffusion : fuite de données revendiquée visant 56 700 clients <https://fuitesinfos.fr/article/2026-12-19-challenge-diffusion>
  - 2026-12-19 Bijouterie Salam : fuite revendiquée de 59 085 adresses électroniques <https://fuitesinfos.fr/article/2026-12-19-bijouterie-salam>
  - 2026-12-19 Numeripharm : fuite de données revendiquée visant 3 991 clients <https://fuitesinfos.fr/article/2026-12-19-numeripharm>
  - 2026-12-19 Rasoir Expert : fuite de données revendiquée visant 30 515 clients <https://fuitesinfos.fr/article/2026-12-19-rasoir-expert>
  - 2026-12-19 Equipièce : fuite de données revendiquée visant 13 445 clients <https://fuitesinfos.fr/article/2026-12-19-equipiece>
  - 2026-12-19 C-Négoce : fuite de données revendiquée visant 3 631 clients <https://fuitesinfos.fr/article/2026-12-19-c-negoce>
  - 2026-12-19 Nation Informatique : fuite revendiquée visant 22 408 clients <https://fuitesinfos.fr/article/2026-12-18-nation-informatique>
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-19 Flock : au pied l’IA ! <https://next.ink/274925/flock-au-pied-lia/>
  - 2026-12-19 Rachat de SFR : engagements signés, y compris avec les syndicats <https://next.ink/274965/rachat-de-sfr-engagements-signes-y-compris-avec-les-syndicats/>
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-19 Praxisbericht: NemesIIS in Exchange-Protokollen – Teil 4 <https://borncity.com/blog/2026/12/20/praxisbericht-nemesiis-in-exchange-protokollen-teil-4/> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
  - 2026-12-19 Tailscale basiertes Remote-Desktop-Programm; Projekt IronRDP: Remote Browser Protocol <https://borncity.com/blog/2026/12/20/tailscale-basiertes-remote-desktop-programm/>
  - 2026-12-19 Erweiterte Datenlöschung für Windows 11-Geräte <https://borncity.com/blog/2026/12/20/erweiterte-datenloeschung-fuer-windows-11-geraete/>
  - 2026-12-19 Surface Laptop Ultra: Firmware-Update gegen Neustart-Bug <https://borncity.com/blog/2026/12/19/surface-laptop-ultra/>
  - 2026-12-19 Sicherheitsvorfall bei Shelly, das muss man wissen <https://borncity.com/blog/2026/12/19/sicherheitsvorfall-bei-shelly-das-muss-man-wissen/>
  - 2026-12-19 Ist LibreOffice künftig keine "freie" Software mehr? <https://borncity.com/blog/2026/12/19/libreoffice-ist-keine-freie-software-mehr/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/`
probe: new, 3 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  turismo <https://www.tio.ch/temi/turismo>
  -  natale <https://www.tio.ch/temi/natale>
  -  casale litta <https://www.tio.ch/temi/casale-litta>
notes …set so the planner probes this record mechanically, tested live: the topic page's links read as an undated sitemap: after the first read only new links show, every article of the topic being on point.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 12 unseen in-window item(s)
  - 2026-12-19 DIRECT. Le GSHC joue un gros derby aux Vernets ce soir <https://www.tdg.ch/direct-le-gshc-joue-un-gros-derby-aux-vernets-ce-soir-144997198518>
  - 2026-12-19 Servette: les Grenat défient un Young Boys en grande forme <https://www.tdg.ch/servette-les-grenat-defient-un-young-boys-en-grande-forme-551060410766>
  - 2026-12-19 Servette: Marco Burch prolonge son contrat jusqu’en 2030 <https://www.tdg.ch/servette-marco-burch-prolonge-son-contrat-jusquen-2030-854223270781>
  - … 9 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## ico-uk — UK ICO breach notifications [standard/active, rotation, lookback 29 h, api, rel A]
url https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/ · recipe `ico 1 --feed`, probed as `ico 1 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: failed — ico: upstream HTTP 403 for https://ico.org.uk/api/search
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes … API (25 dated items a page, about five weeks), and the planner probes it. Item pages read with extract. | 2026-12-13 2026-12-13 platform review, later: the ico recipe reads both listings through the API by default, news and blogs plus the enforcement actions (reprimands and notices to public bodies among them), merged by date. ico-uk enforcement falls back to the same API while the sitemap fails.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
121 article(s) an earlier fire's agents already saw are left out.
2026-12-19 20:36Z | SRF | srf.ch | de | Täglich grüsst die Cyberattacke (not among the 145 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-19 17:58Z | Blick | blick.ch | fr | 220 millions envolés dans un casse numérique, neuf suspects mis en examen → https://www.blick.ch/fr/monde/france/credit-mutuel-arkea-neuf-mises-en-examen-apres-le-piratage/fehxq76
2026-12-19 16:56Z | Watson | watson.ch | fr | Deux grandes entreprises espagnoles visées par des cyberattaques → https://www.watson.ch/fr/international/cybercrime/106870993-deux-grandes-entreprises-espagnoles-visees-par-des-cyberattaques
2026-12-19 16:49Z | The Cryptonomist | cryptonomist.ch | it | L’attacco hacker a Binance da 6,3 miliardi partì da un test di coding → https://cryptonomist.ch/2026/12/19/attacco-hacker-a-binance-3/
2026-12-19 16:33Z | Watson | watson.ch | fr | Cyberattaques: cet expert craint pour la stabilité de la Suisse → https://www.watson.ch/fr/suisse/economie/908903420-cyberattaques-cet-expert-craint-pour-la-stabilite-de-la-suisse
2026-12-19 13:46Z | Watson | watson.ch | fr | Rolex subit à son tour la vague de cyberattaques → https://www.watson.ch/fr/suisse/securite/254699489-rolex-subit-a-son-tour-la-vague-de-cyberattaques
2026-12-19 12:25Z | Blick | blick.ch | fr | La vague de cyberattaques continue: Rolex frappé à son tour (not among the 487 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-19 11:54Z | JVMag | jvmag.ch | fr | Piratage : Digitec Galaxus visé par une cybermenace, les choses à savoir → https://jvmag.ch/2026/12/19/piratage-digitec-galaxus-vise-par-une-cybermenace-les-choses-a-savoir/
2026-12-19 11:48Z | 24 Heures | 24heures.ch | fr | Rolex touché par une cyberattaque, des données de clients ont été dérobées → https://www.24heures.ch/rolex-le-geant-horloger-genevois-victime-dune-cyberattaque-516366836967
2026-12-19 11:38Z | 20 Minuten | 20min.ch | fr | Cyberattaque chez Rolex : des données compromises, mais pas de mots de passe → https://www.20min.ch/fr/story/securite-rolex-derniere-victime-en-date-de-la-vague-de-cyberattaques-103688266
2026-12-19 11:05Z | Le Matin | lematin.ch | fr | Rolex: Enquête ouverte après une cyberattaque ciblant les données clients → https://www.lematin.ch/story/geneve-rolex-victime-d-une-cyberattaque-des-donnees-clients-derobees-103688253
2026-12-19 10:46Z | Nau.ch | nau.ch | de | Jetzt wird auch Luxusuhren-Hersteller Rolex gehackt! → https://www.nau.ch/news/schweiz/jetzt-wurde-auch-luxusuhren-hersteller-rolex-gehackt-67217630
2026-12-19 10:14Z | www.mobilityblog.ch | mobilityblog.ch | de | Cyberangriff bei Renfe Viajeros trifft Nutzerdaten → https://www.mobilityblog.ch/cyberangriff-renfe-viajeros/
2026-12-19 09:59Z | Watson | watson.ch | de | Cyberattacken: Rolex bestätigt Datenklau ++ IBAN-Nummern bei Digitec-Partner erbeutet → https://www.watson.ch/wirtschaft/schweiz/984206371-cyberangriffe-auf-die-schweiz-digitec-galaxus-bestaetigt-datendiebstahl
2026-12-19 08:44Z | Le Matin | lematin.ch | fr | Pirates informatiques ciblent Digitec Galaxus: des données clients en danger → https://www.lematin.ch/story/cyberattaques-en-suisse-vols-de-donnees-et-chantage-les-pirates-profitent-de-noel-103688176
2026-12-19 07:26Z | Tribune de Genève | tdg.ch | fr | Vos données SIG ont-elles été volées par des pirates ? → https://www.tdg.ch/sig-un-abonne-sur-vingt-touche-par-un-vol-de-donnees-647015524985
2026-12-19 07:25Z | Radio Basilisk | basilisk.ch | de | Cyberangriff auf die Universität Basel → https://www.basilisk.ch/p/cyberangriff-auf-die-universitaet-basel-7LJ0mibUzWfmj8A0SqBJGp
2026-12-20 03:44Z | DHnet | dhnet.be | fr | Le ministère australien de l'Intérieur touché par une cyberattaque → https://www.dhnet.be/dernieres-depeches/2026/12/20/le-ministere-australien-de-linterieur-touche-par-une-cyberattaque-YF2G4DHBXFCU3LYMKEWM3DJFOU/
2026-12-20 03:26Z | Notebookcheck.fr | notebookcheck.biz | fr | PlayStation indique que son service d’assistance pourrait divulguer des identifiants de comptes PSN, après le piratage du compte d’un youtubeur
2026-12-20 03:11Z | Radio-Canada | ici.radio-canada.ca | fr | Trousse d'urgence en cas de cyberattaque : les Canadiens se préparent
2026-12-20 03:05Z | FrenchBreaches | frenchbreaches.com | fr | UTMB, Caprices Festival, Foire du Valais : un piratage massif menace les données de festivaliers → https://frenchbreaches.com/blog/piratage-festivals-suisse-jm-contactless-liste-evenements
2026-12-20 02:43Z | KarloBag.eu | karlobag.eu | de | Bank of Maharashtra: Cyberbetrug mit 925,4 Millionen Rupien
2026-12-20 02:30Z | FrenchBreaches | frenchbreaches.com | fr | JM Contactless piraté : vaste fuite de données de festivaliers
2026-12-20 02:28Z | FrenchBreaches | frenchbreaches.com | fr | Cyberattaque : le bailleur social d'Aubervilliers ciblé → https://frenchbreaches.com/alertes/oph-aubervilliers-cyberattaque-ransomware-mxv8ajkmu75rrk6a5m9
2026-12-20 02:28Z | FrenchBreaches | frenchbreaches.com | fr | Cyberattack: Aubervilliers social housing provider targeted
2026-12-20 02:26Z | FrenchBreaches | frenchbreaches.com | fr | Les Jours piraté : les données de ses abonnés compromises → https://frenchbreaches.com/alertes/les-jours-cyberattaque-fuite-donnees-abonnes-mxv87o4uocug1k663a
2026-12-20 02:26Z | FrenchBreaches | frenchbreaches.com | fr | Les Jours hacked: subscriber data compromised → https://frenchbreaches.com/alertes/les-jours-cyberattaque-fuite-donnees-abonnes-mxv87o4uocug1k663a
2026-12-20 02:13Z | Fuites Infos | fuitesinfos.fr | fr | Le Journal du Dimanche victime d'une cyberattaque contre son site → https://fuitesinfos.fr/article/2026-12-19-le-journal-du-dimanche
2026-12-20 01:36Z | MarketScreener Schweiz | ch.marketscreener.com | de | Australisches Innenministerium von Cyberangriff auf Online-Dienste betroffen
2026-12-20 01:36Z | Zonebourse | zonebourse.com | fr | Le ministère australien de l’Intérieur touché par une cyberattaque visant ses services en ligne
2026-12-20 01:36Z | MarketScreener Italia | it.marketscreener.com | it | Il Dipartimento degli Affari interni australiano colpito da un attacco informatico ai servizi online
2026-12-20 00:13Z | CEO Magazyn | ceo.com.pl | de | JYSK-Datenleck: Warnung vor gefälschten Rechnungen
2026-12-20 00:04Z | Le Journal de Montréal | journaldemontreal.com | fr | Cyberattaque en Alberta: 350 000 personnes pourraient être touchées → https://www.journaldemontreal.com/2026/12/19/cyberattaque-en-alberta-le-gouvernement-annonce-que-350-000-personnes-pourraient-etre-touchees
2026-12-20 00:04Z | QUB radio | qub.ca | fr | Cyberattaque en Alberta: le gouvernement annonce que 350 000 personnes pourraient être touchées
2026-12-19 23:50Z | Audimax.de | audimax.de | de | Cyberangriff in Alberta: Rund 350.000 Menschen betroffen
2026-12-19 23:24Z | Netz Trends | netz-trends.de | de | Hugendubel Cyberangriff: Filialen offen, Shop offline
2026-12-19 23:12Z | Outre-mer La 1ère | la1ere.franceinfo.fr | fr | Australie : les supermarchés Aldi à leur tour victimes d’une cyberattaque
2026-12-19 23:04Z | FrenchBreaches | frenchbreaches.com | fr | Unigift piraté : les données personnelles des clients exposées → https://frenchbreaches.com/alertes/leclerc-piratage-fuite-donnees-cartes-fidelite-mxuc76npl6lxrx7i2jp
2026-12-19 23:04Z | FrenchBreaches | frenchbreaches.com | fr | Unigift hacked: customers' personal data exposed (not among the 73 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-19 23:02Z | FrenchBreaches | frenchbreaches.com | fr | Université de Bâle piratée : 54 000 enregistrements volés → https://frenchbreaches.com/alertes/universite-bale-cyberattaque-fuite-donnees-54000-mxv0y3l8glfnbvrkbou
2026-12-19 23:02Z | FrenchBreaches | frenchbreaches.com | fr | University of Basel hacked: 54,000 records stolen (not among the 73 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-19 22:58Z | Radio-Canada | ici.radio-canada.ca | fr | Cybersécurité : les attaques se multiplient en Occident (not among the 243 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-19 22:30Z | Radio-Canada | ici.radio-canada.ca | fr | Cyberattaque : les ventes grimpent chez Happy Yak après les recommandations d’Ottawa → https://ici.radio-canada.ca/article/info/2308629/happy-yak-cyberattaque-repas-deshydrates-provisions
2026-12-19 22:22Z | La Presse | lapresse.ca | fr | Cyberattaque menée contre l’Alberta | Les renseignements de 350 000 Albertains volés, affirme le gouvernement → https://www.lapresse.ca/actualites/national/2026-12-19/cyberattaque-contre-l-alberta/les-renseignements-de-350-000-albertains-voles-affirme-le-gouvernement.php
2026-12-19 22:04Z | Il Sole 24 ORE | ilsole24ore.com | it | Attacco hacker allo studio legale Chiomenti: «Incidente limitato e circoscritto» → https://www.ilsole24ore.com/art/attacco-hacker-gruppo-2027-dataleaks-studio-legale-chiomenti-AJAtGorC

# Victim channels behind covered incidents — 1 changed of 14 watched (0 seeded, 2 unreadable, 10 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/zerobytes-a-l-origine-du-vol-de-donnees-du-fisc-revendique-un-piratage-de-donnees-visant-l-education-nationale-fin-juillet_8152235.html
entries 2026-08-15/france-dgfip-tax-authority-credential-intrusion · +6/−0 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + -
  + audio La cryptographie sur un fil : est-elle menacée par l'IA ?
  + Le syndicat mixte Gironde numérique visé par une cyberattaque, les pirates revendiquent le vol de plus de 200 000 fichiers
  + Trois hommes mis en examen dans l'enquête sur Brixhub, un moteur de recherche illicite qui revend des données personnelles volées
  + "On a eu un sous-investissement en cybersécurité pendant des années", explique un spécialiste après le piratage du CHU de Bordeaux
  + Les données de près de quatre millions de personnes concernées par le piratage du CHU de Bordeaux fin novembre

Unreadable this fire (open one by hand only when its incident is still developing): https://infomaniakstatus.com/fr/l1jPWM4PEW (396 characters); https://pksoftech.ch/de/newsreader/Cyberangriff-auf-die-PKSoftechAG (396 characters)

Re-rendered (re-seeded, not compared): https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack)

Home-region incident entries of the last 72 h that cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms (axpo cyberattack)
- 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack (transports publics lausannois cyberattack)
- 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data (sig geneve customer data theft)
- 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based (ti m cyberattack)
- 2026-12-19/university-of-basel-reports-theft-of-about-54-000-personal (university of basel universe portal data theft)

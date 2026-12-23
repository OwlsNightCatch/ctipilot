# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, with the neighbour public-sector list the planner runs beside it (v4.151), then `news-search` for a named lead, `--country` for a neighbour story that list lacks, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 14 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 9 unseen in-window item(s)
  - 2026-12-22 Insurance giant Sompo warns of breach exposing 27.6 million records <https://www.bleepingcomputer.com/news/security/insurance-giant-sompo-warns-of-breach-exposing-276-million-records/>
  - 2026-12-22 Hackers breach Microsoft Cloud Partner environments at Dicker Data <https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-cloud-partner-environments-at-dicker-data/>
  - 2026-12-22 German police investigate teen behind AI-built Prime Market drug platform <https://www.bleepingcomputer.com/news/legal/german-police-investigate-teen-behind-ai-built-prime-market-drug-platform/>
  - 2026-12-22 Vercel removes 9,100 malicious AI skills stealing Windows credentials <https://www.bleepingcomputer.com/news/security/vercel-removes-9-100-malicious-ai-skills-stealing-windows-credentials/>
  - 2026-12-22 USPS confirms cyberattack after 'The Cabal' claims data theft <https://www.bleepingcomputer.com/news/security/usps-confirms-cyberattack-after-the-cabal-claims-data-theft/>
  - 2026-12-22 Archetyp dark web marketplace admin gets nine years in prison <https://www.bleepingcomputer.com/news/security/archetyp-dark-web-marketplace-admin-gets-nine-years-in-prison/>
  - 2026-12-22 Ivanti shuts down ITSM cloud services after AI-driven cyberattack <https://www.bleepingcomputer.com/news/security/ivanti-suspends-itsm-cloud-environments-after-ai-powered-cyberattack/>
  - 2026-12-22 Apple patches MobileBackup zero-day flaw exploited in attacks <https://www.bleepingcomputer.com/news/security/apple-patches-mobilebackup-zero-day-flaw-exploited-in-attacks/>
  - 2026-12-22 US charges ShinyHunters members with operating BreachForums hacker forum <https://www.bleepingcomputer.com/news/security/us-charges-shinyhunters-members-over-breachforums-operation/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-22 WhatsApp begins rolling out quantum-resistant end-to-end encryption <https://cyberinsider.com/meta-accelerates-post-quantum-cryptography-migration/> [covered? quantum → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher not cited, dated after its last update)]
  - 2026-12-22 US indicts two alleged ShinyHunters hackers behind BreachForums <https://cyberinsider.com/doj-indicts-shinyhunters-breachforums-founders/>
  - 2026-12-22 Apple fixes iPhone zero-day exploited in targeted attacks <https://cyberinsider.com/apple-ios-27-3-1-zero-day-private-relay-ip-leak/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-23 Rethinking Data Breach Notification Laws: Regulatory Expectations Must Evolve <https://databreaches.net/2026/12/22/rethinking-data-breach-notification-laws-regulatory-expectations-must-evolve/>
  - 2026-12-22 USPS confirms cyberattack after ‘The Cabal’ claims data theft <https://databreaches.net/2026/12/22/usps-confirms-cyberattack-after-the-cabal-claims-data-theft/>
  - 2026-12-22 UK: HMRC Data Breach Exposes 8.5 Million Taxpayers as Cover-Up Allegations Spark Outrage <https://databreaches.net/2026/12/22/uk-hmrc-data-breach-exposes-8-5-million-taxpayers-as-cover-up-allegations-spark-outrage/>
  - 2026-12-22 Yazio data breach exposes personal data of 26.5 million users <https://databreaches.net/2026/12/22/yazio-data-breach-exposes-personal-data-of-26-5-million-users/>
  - 2026-12-22 AU: Queensland Health confirms data breach affecting nearly 29,000 individuals <https://databreaches.net/2026/12/22/au-queensland-health-confirms-data-breach-affecting-nearly-29000-individuals/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 16 unseen in-window item(s)
  - 2026-12-23 Linvosges (via INFFLUX) <https://frenchbreaches.com/alertes/linvosges-fuite-donnees-clients-infflux-mxzkiypob4w1zdrn>
  - 2026-12-22 IKEA Suisse (via Yotpo) <https://frenchbreaches.com/alertes/ikea-suisse-cyberattaque-fuite-donnees-723000-clients-yotpo-mxzaz28o3p22ijyg0od>
  - 2026-12-22 ENEMAT <https://frenchbreaches.com/alertes/enemat-cyberattaque-fuite-donnees-primes-energie-cee-mxz6csx767zgvgzgnsv>
  - 2026-12-22 Isoskèle (Groupe La Poste) <https://frenchbreaches.com/alertes/isoskele-la-poste-cyberattaque-piratage-fuite-donnees-clients-mxz5tjm3myrnmeojxf>
  - 2026-12-22 Socialter (via OPPER) <https://frenchbreaches.com/alertes/socialter-cyberattaque-fuite-donnees-abonnes-opper-mxz3s9ebycl3njgjc8>
  - 2026-12-22 Ciel & Espace (via OPPER) <https://frenchbreaches.com/alertes/ciel-espace-cyberattaque-piratage-opper-fuite-donnees-abonnes-mxz06r7187wzcqduex6>
  - 2026-12-22 Signpost <https://frenchbreaches.com/alertes/signpost-cyberattaque-piratage-fuite-donnees-ecoles-europe-mxyzm90y8o9ave4bscr>
  - 2026-12-22 Cegid <https://frenchbreaches.com/alertes/cegid-cyberattaque-qonto-suspension-paiements-bancaires-mxyu88z6ocw8brw9nv>
  - 2026-12-22 Chilowé <https://frenchbreaches.com/alertes/chilowe-cyberattaque-piratage-fuite-donnees-clients-mxyr5dbddzw1edz8dpl>
  - 2026-12-22 IKEA Belgique (via Yotpo) <https://frenchbreaches.com/alertes/ikea-belgique-cyberattaque-fuite-donnees-935000-clients-yotpo-mxyqhkhdqf31fivt2x>
  - 2026-12-22 Clarens Automobiles <https://frenchbreaches.com/alertes/clarens-automobiles-cyberattaque-fuite-donnees-clients-peugeot-citroen-mxyq7spazb5d92cjq6>
  - 2026-12-22 La Revue Dessinée et TOPO (via OPPER) <https://frenchbreaches.com/alertes/la-revue-dessinee-topo-cyberattaque-fuite-donnees-opper-mxyq5s3t4up2zi7qi8v>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 7 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items piyolog` lists them)
  - 2026-12-23 年末年始の不正アクセス防止を理由とするサービス計画停止についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/23/103620>
  - 2026-12-23 警視庁の運転免許学科試験の予約で取り入れられたボット対策についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/23/101404>
  - 2026-12-22 NHK ONEへの不正アクセスについてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/22/230245>
  - 2026-12-22 マイナポータル関連システムへの不正アクセスについてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/22/215554>
  - 2026-12-22 「Movable Type」の脆弱性CVE-2026-144980などについてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/22/215112>
  - 2026-12-22 iPhoneを狙う攻撃ツール「Coruna」「DarkSword」についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/22/182340>
  - 2026-12-22 skills .sh の人気上位を偽スキルが占めた LeaderboardCoup についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/22/152809> [covered? leaderboardcoup → 2026-12-22/leaderboardcoup-about-9-100-malicious-ai-agent-skills (publisher not cited, dated after its last update)]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-22T15:10Z: read the listing for what the source published between the lookback start and then
  - 2026-12-23 Ciel & Espace : fuite de données possible après le piratage d'Opper <https://fuitesinfos.fr/article/2026-12-22-ciel-et-espace>
  - 2026-12-23 Socialter : fuite de données possible chez son prestataire d'abonnements <https://fuitesinfos.fr/article/2026-12-22-socialter>
  - 2026-12-23 Screwfix : fuite de données clients après le piratage de Yotpo <https://fuitesinfos.fr/article/2026-12-22-screwfix>
  - 2026-12-23 OPH d'Aubervilliers : fuite de données visant ses locataires <https://fuitesinfos.fr/article/2026-12-21-oph-d-aubervilliers>
  - 2026-12-23 Yepoda : fuite de données clients après le piratage de Yotpo <https://fuitesinfos.fr/article/2026-12-22-yepoda>
  - 2026-12-22 ENEMAT : cyberattaque sur un outil de gestion de dossiers de primes CEE <https://fuitesinfos.fr/article/2026-12-22-enemat>
  - 2026-12-22 Chilowé : cyberattaque sur l'hébergement de deux anciens sites <https://fuitesinfos.fr/article/2026-12-22-chilowe>
  - 2026-12-22 Clarens Automobiles : fuite de données, des coordonnées de clients copiées <https://fuitesinfos.fr/article/2026-12-21-clarens-automobiles>
  - 2026-12-22 Polylang : cyberattaque, mots de passe et clés de licence réinitialisés <https://fuitesinfos.fr/article/2026-12-22-polylang>
  - 2026-12-22 La Revue Dessinée et TOPO : cyberattaque chez le prestataire d'abonnements <https://fuitesinfos.fr/article/2026-12-22-la-revue-dessinee-et-topo>
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 13 unseen in-window item(s) · the 5 with a security word in the title lead, newest first within each group
  - 2026-12-22 ☕️ AlphaTango, le portail officiel des utilisateurs de drones, est victime d’une cyberattaque <https://next.ink/brief-article/alphatango-le-portail-officiel-des-utilisateurs-de-drones-est-victime-dune-cyberattaque/>
  - 2026-12-22 Les « mesures élémentaires » pour se parer des cyberattaques d’essaims d’agents IA <https://next.ink/275216/les-mesures-elementaires-pour-se-parer-des-cyberattaques-dessaims-dagents-ia/>
  - 2026-12-22 ☕️ Proton lance son alternative à Google Traduction, la confidentialité en prime <https://next.ink/brief-article/proton-lance-son-alternative-a-google-traduction-la-confidentialite-en-prime/>
  - 2026-12-22 Une proposition de loi propose d’étendre le « plaider coupable » à la cybercriminalité <https://next.ink/275128/une-proposition-de-loi-propose-detendre-le-plaider-coupable-a-la-cybercriminalite/>
  - 2026-12-22 ☕️ Apple corrige une faille de sécurité déjà corrigée en août <https://next.ink/brief-article/apple-corrige-une-faille-de-securite-deja-corrigee-en-aout/>
  - 2026-12-22 ☕️ L’Italie s’attaque aux modifications unilatérales des abonnements de Google et Microsoft <https://next.ink/brief-article/litalie-sattaque-aux-modifications-unilaterales-des-abonnements-de-google-et-microsoft/>
  - 2026-12-22 ☕️ Kimi K3.2 Flash, moins puissant mais beaucoup moins cher <https://next.ink/brief-article/kimi-k3-2-flash-moins-puissant-mais-beaucoup-moins-cher/>
  - 2026-12-22 Muse Network : les agents IA de Meta peuvent maintenant discuter entre eux <https://next.ink/275256/muse-network-les-agents-ia-de-meta-peuvent-maintenant-discuter-entre-eux/>
  - 2026-12-22 Epic Games s’explique sur l’interdiction d’entraîner des IA sur Fortnite <https://next.ink/275123/epic-games-sexplique-sur-linterdiction-dentrainer-des-ia-sur-fortnite/>
  - 2026-12-22 Jolla tente une tablette avec écran e-ink optionnel <https://next.ink/275214/jolla-tente-une-tablette-avec-ecran-e-ink-optionnel/>
  - 2026-12-22 Les US adoptent la loi sur le contrôle des puces à l’export, l’Europe et ASML grincent des dents <https://next.ink/275197/les-us-adoptent-la-loi-sur-le-controle-des-puces-a-lexport-leurope-et-asml-grincent-des-dents/>
  - 2026-12-22 Google contredit Google sur les conséquences des aperçus IA pour le trafic web <https://next.ink/275177/google-contredit-google-sur-les-consequences-des-apercus-ia-pour-le-trafic-web/>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items next-ink`
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 ScanFellow DS130 Dokumentenscanner unter Windows Teil 3 <https://borncity.com/blog/2026/12/23/scanfellow-ds130-dokumentenscanner-unter-windows-teil-3/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## infostealers-hudson-rock — InfoStealers (Hudson Rock threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.infostealers.com/ · feed https://www.infostealers.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 AI Coding Skills Are Now Delivering Infostealers & and Exposing AI Secrets <https://www.infostealers.com/article/ai-skills-infostealers-and-the-secrets-on-developer-machines/>
notes …lymarket/DebugBear script analysis appeared within hours); the direct dated feed https://www.infostealers.com/feed/ returned 8 items in the run. Candidate: promote to active after 3 contributing runs.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 17 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-22 HUG: les services informatiques essentiels sont rétablis <https://www.tdg.ch/hug-les-operations-non-urgentes-reprennent-apres-la-panne-346479658449>
  - 2026-12-22 Genève: une IA a appelé le 144 à la place de deux patients <https://www.tdg.ch/geneve-une-ia-a-appele-le-144-a-la-place-de-deux-patients-515638910296>
  - 2026-12-22 Collège Saint-Louis: surveillance renforcée après la chute grave d’un élève <https://www.tdg.ch/college-saint-louis-surveillance-renforcee-apres-la-chute-grave-dun-eleve-885500911088>
  - 2026-12-22 Arve: la pollution aux hydrocarbures est maîtrisée <https://www.tdg.ch/arve-la-pollution-aux-hydrocarbures-est-maitrisee-708003864046>
  - … 13 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-22 En 2027, les offres SecNumCloud du Français OUTSCALE rejoindront la marketplace de l’Américain AWS <https://www.lemagit.fr/actualites/366656159/En-2027-les-offres-SecNumCloud-du-Francais-OUTSCALE-rejoindront-la-marketplace-de-lamericain-AWS>
  - 2026-12-22 SAP rachète le français Pigment pour en faire sa future plateforme de planification de référence <https://www.lemagit.fr/actualites/366656156/SAP-rachete-le-francais-Pigment-pour-en-faire-sa-future-plateforme-de-planification-de-reference>
  - 2026-12-22 Contrôle de l’IA : les USA adoptent une loi à la sévérité inédite <https://www.lemagit.fr/actualites/366656193/Controle-de-lIA-les-USA-adoptent-une-loi-a-la-severite-inedite>
  - 2026-12-22 Claude Opus 5.6 et Sonnet 5.6 : Anthropic maîtrise un peu mieux la génération de tokens <https://www.lemagit.fr/actualites/366656154/Claude-Opus-56-et-Sonnet-56-Anthropic-maitrise-un-peu-mieux-la-generation-de-tokens>
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 33 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items dpo-partage` lists them) · the 20 with a security word in the title lead, newest first within each group
  - 2026-12-23 Fuite de données Yepoda : ce que l’e-mail aux clients apprend aux boutiques utilisant Yotpo, au 23 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-yepoda-yotpo-information-clients-que-faire/>
  - 2026-12-23 Fuite de données Screwfix : ce que doivent vérifier les artisans et les e-commerçants utilisant Yotpo, au 23 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-screwfix-yotpo-commandes-artisans-que-faire/>
  - 2026-12-22 Fuite de données Socialter via Opper : que doivent faire les éditeurs ? <https://www.dpo-partage.fr/fuite-donnees-socialter-opper-abonnes-editeurs-que-faire/>
  - 2026-12-22 Fuite de données ENEMAT : primes énergie, que doivent faire les artisans et partenaires ? <https://www.dpo-partage.fr/fuite-donnees-enemat-primes-energie-artisans-partenaires-que-faire/>
  - 2026-12-22 Cyberattaque Isoskèle : 500 Go revendiqués, que doivent faire les entreprises clientes ? <https://www.dpo-partage.fr/cyberattaque-isoskele-la-poste-500-go-revendiques-clients-que-faire/>
  - 2026-12-22 Fuite de données Ciel & Espace via Opper <https://www.dpo-partage.fr/fuite-donnees-ciel-et-espace-opper-que-faire/>
  - 2026-12-22 Fuite de données SDG Group revendiquée : que doivent vérifier ses clients ? <https://www.dpo-partage.fr/fuite-donnees-sdg-group-revendication-que-verifier/>
  - 2026-12-22 Confidentialité Gemini : une faille exposait les titres de conversation, ce que le DPO vérifie en décembre 2026 <https://www.dpo-partage.fr/confidentialite-gemini-titres-conversation/>
  - 2026-12-22 Cyberattaque Cegid : paiements suspendus, que faire ? <https://www.dpo-partage.fr/cyberattaque-cegid-qonto-paiements-ebics-que-faire/>
  - 2026-12-22 Cyberattaque IA : l’autorité néerlandaise alerte après plus de 500 violations en une semaine <https://www.dpo-partage.fr/cyberattaque-ia-lautorite-neerlandaise-alerte-apres-plus-de-500-violations-en-une-semaine/>
  - 2026-12-22 Fuite de données La Revue Dessinée et TOPO via Opper <https://www.dpo-partage.fr/fuite-donnees-revue-dessinee-topo-opper-que-faire/>
  - 2026-12-22 Fuite de données Chilowé : le risque des anciens sites <https://www.dpo-partage.fr/fuite-donnees-chilowe-anciens-sites-que-faire/>
  - … 21 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …t; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## linformatique-org — Linformatique.org [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.linformatique.org · feed https://www.linformatique.org/feed/
probe: new, 69 unseen in-window item(s) · the 6 with a security word in the title lead, newest first within each group
  - 2026-12-22 Unit 42 alerte sur la flambée des outils de piratage par agents IA <https://www.linformatique.org/unit-42-palo-alto-hausse-frameworks-offensifs-agents-ia/>
  - 2026-12-22 Crédit Mutuel Arkéa, le casse cyber estimé à 220 millions d’euros <https://www.linformatique.org/credit-mutuel-arkea-cyberattaque-220-millions-euros-enquete/>
  - 2026-12-22 Vaudoise Assurances victime d’une cyberattaque par agents IA <https://www.linformatique.org/cyberattaque-vaudoise-assurances-suisse-donnees-agents-ia/>
  - 2026-12-22 Réparer Thunderbird lent, bloqué ou qui redemande le mot de passe <https://www.linformatique.org/reparer-thunderbird-lent-bloque-mot-de-passe-boucle/>
  - 2026-12-22 Caixa Geral de Depósitos frappée par une cyberattaque majeure <https://www.linformatique.org/cyberattaque-caixa-geral-depositos-banque-portugal-coupure/>
  - 2026-12-22 IKEA Belgique, 935 710 clients touchés par la fuite chez Yotpo <https://www.linformatique.org/ikea-belgique-935710-clients-touches-fuite-donnees-yotpo/>
  - 2026-12-22 Ozlo Sleepbuds 2, les écouteurs de nuit qui misent sur le confort <https://www.linformatique.org/ozlo-sleepbuds-2-ecouteurs-nuit-autonomie-14h-prix/>
  - 2026-12-22 Violet Phone, un mobile à 99 dollars sous VioletOS sans Android <https://www.linformatique.org/violet-phone-99-dollars-violetos-sel4-rust-sans-android/>
  - 2026-12-22 Configurer Gmail, Orange ou Outlook dans Thunderbird en IMAP sécurisé <https://www.linformatique.org/configurer-gmail-orange-outlook-thunderbird-imap-oauth/>
  - … 60 more: `python3 tools/plan_sweep.py <run-id> --items linformatique-org`
notes …rough its RSS feed (WordPress, dated items); article pages read with extract. A relay, so leads only: corroborate from the victim notice or A/B journalism. Promote to active after 3 contributing runs.

## bluewin-ch-schweiz — blue News (bluewin.ch), Schweiz section, Keystone-SDA wire text [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.bluewin.ch/de/news/schweiz/
notes …e section page is a navigation shell and the host serves no RSS (the usual feed paths answer 404), so discovery is through `news-search --country CH --resolve`. Wire text, so reliability B (agency copy of first-hand statements). | 2026-12-21 (2026-12-21T0355Z-intel): promoted candidate to active, cited by published entries from 5 distinct runs (latest 2026-12-18T0355Z-intel; sources.promotion_due)

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour story the neighbour public-sector list below lacks (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
73 article(s) an earlier fire's agents already saw are left out.
2026-12-23 02:04Z | Blick | blick.ch | de | Ikea-Kundendaten gestohlen – 723’000 Schweizer betroffen
2026-12-22 21:08Z | Klein Report | kleinreport.ch | de | Cyberangriff auf Vaudoise Versicherungen
2026-12-22 20:35Z | Nau.ch | nau.ch | de | Axpo-Cyberangriff betrifft Daten von Mitarbeitenden → https://www.nau.ch/news/wirtschaft/axpo-cyberangriff-betrifft-daten-von-mitarbeitenden-67218581 [covered? axpo cyberangriff → 2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms (publisher not cited, dated after its last update)]
2026-12-22 20:25Z | Corriere del Ticino | cdt.ch | it | Axpo: «L'attacco informatico ha interessato i dati dei dipendenti»
2026-12-22 18:54Z | ArcInfo | arcinfo.ch | fr | Cyberattaques en Suisse: la liste des entreprises piratées s’allonge (not among the 39 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-22 18:14Z | rts.ch | rts.ch | fr | Cyberattaques en Suisse: Ikea, Vaudoise et Interhome visés
2026-12-22 17:00Z | Le Nouvelliste | lenouvelliste.ch | fr | FMEP, Liddes, festivals: une cyberattaque chez un prestataire valaisan expose les données de nombreuses organisations → https://www.lenouvelliste.ch/valais/fmep-liddes-festivals-une-cyberattaque-chez-un-prestataire-valaisan-expose-les-donnees-de-nombreuses-organisations-1526572
2026-12-22 16:52Z | Le Temps | letemps.ch | de | Wegen Cyberangriffen rät die Europäische Zentralbank, für den Fall eines Bankausfalls Bargeld zu Hause aufzubewahren → https://www.letemps.ch/de/cyber/cybersicherheit/wegen-cyberangriffen-rat-die-europaische-zentralbank-fur-den-fall-eines-bankausfalls-bargeld-zu-hause-aufzubewahren
2026-12-22 16:31Z | Blick | blick.ch | fr | Vos données ont été volées? Voici les pièges à éviter (not among the 469 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-22 16:10Z | 24 Heures | 24heures.ch | fr | Ikea: 723’000 clients suisses touchés, vos données font-elles partie de la fuite? → https://www.24heures.ch/ikea-une-cyberattaque-expose-les-donnes-de-723000-clients-suisses-641206989737
2026-12-22 15:20Z | Le Matin | lematin.ch | fr | Cyberattaque chez la Vaudoise: des données sensibles dérobées par IA → https://www.lematin.ch/story/cyberattaque-la-vaudoise-assurances-victime-d-un-vol-de-donnees-par-ia-103690233
2026-12-22 15:13Z | zentralplus | zentralplus.ch | de | Internationale Cyberattacke auf Ikea → https://www.zentralplus.ch/news/internationale-cyberattacke-auf-ikea-2920446/
2026-12-22 15:12Z | 20 Minuten | 20min.ch | fr | Cyberattaque chez La Vaudoise : coordonnées et sinistres exposés → https://www.20min.ch/fr/story/assurances-la-vaudoise-a-son-tour-affectee-par-un-vol-de-donnees-103690225
2026-12-22 15:08Z | Cash | cash.ch | de | Vaudoise Versicherungen von Datendiebstahl betroffen → https://www.cash.ch/news/top-news/vaudoise-versicherungen-von-datendiebstahl-betroffen-994526
2026-12-22 14:59Z | NZZ | nzz.ch | de | Mehr Cyberangriffe in Europa: Transa Opfer eines KI-gestützten Hacks (not among the 240 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-22 14:52Z | Watson | watson.ch | fr | Une ex-filiale de Migros a été victime d'une cyberattaque → https://www.watson.ch/fr/suisse/cybercrime/793243557-interhome-ex-filiale-de-migros-victime-d-une-cyberattaque
2026-12-22 14:51Z | 24 Heures | 24heures.ch | fr | Des pirates utilisent l’IA pour dérober des données à la Vaudoise Assurances → https://www.24heures.ch/vaudoise-assurances-donnees-volees-lors-dune-cyberattaque-113568854242
2026-12-22 14:49Z | finanzen.ch | finanzen.ch | de | Vaudoise Versicherungen-Aktie dennoch grün: Cyberangriff kostet Kundendaten → https://www.finanzen.ch/nachrichten/aktien/vaudoise-versicherungen-aktie-dennoch-gruen-cyberangriff-kostet-kundendaten-1036850427
2026-12-22 14:48Z | Nau.ch | nau.ch | de | Ikea: Datenleck betrifft 723'000 Kunden in der Schweiz → https://www.nau.ch/news/wirtschaft/datenleck-bei-ikea-betrifft-723000-kunden-in-der-schweiz-67218520
2026-12-22 14:46Z | Blick | blick.ch | fr | Vol de données massif chez Ikea! Plus de 7200'00 clients en Suisse touchés → https://www.blick.ch/fr/suisse/ikea-une-cyberattaque-touche-723000-clients-en-suisse/ht30p1s
2026-12-22 14:43Z | Finanz und Wirtschaft | fuw.ch | de | Cyberangriff auf Vaudoise: Kriminelle stehlen Kundendaten mit KI-Agenten → https://www.fuw.ch/vaudoise-cyberangriff-mit-ai-agenten-kundendaten-gestohlen-824812591513
2026-12-22 14:43Z | Ticinonline | tio.ch | it | Attacco hacker, rubati i dati di 723'000 clienti svizzeri di Ikea → https://www.tio.ch/svizzera/attualita/1970050/attacco-hacker-rubati-i-dati-di-723-000-clienti-svizzeri-di-ikea
2026-12-22 14:42Z | blue News | bluewin.ch | de | Datenleck bei Ikea betrifft 723'000 Kunden in der Schweiz → https://www.bluewin.ch/de/news/wirtschaft/datenleck-bei-ikea-betrifft-723-000-kunden-in-der-schweiz-li.3725528
2026-12-22 14:42Z | Corriere del Ticino | cdt.ch | it | Anche Vaudoise vittima degli hacker: rubati diversi dati personali
2026-12-22 14:41Z | SWI swissinfo.ch | swissinfo.ch | de | Datenleck bei Ikea betrifft 723’000 Kunden in der Schweiz → https://www.swissinfo.ch/ger/datenleck-bei-ikea-betrifft-723%27000-kunden-in-der-schweiz/92584729
2026-12-22 14:26Z | Watson | watson.ch | fr | La Vaudoise Assurances a été victime d'une cyberattaque → https://www.watson.ch/fr/suisse/vaud/582894267-la-vaudoise-assurances-a-ete-victime-d-une-cyberattaque
2026-12-22 14:26Z | blue News | bluewin.ch | de | Cyberangriff auf Vaudoise – Versicherer warnt vor Identitätsmissbrauch → https://www.bluewin.ch/de/news/wirtschaft/vaudoise-versicherungen-von-datendiebstahl-betroffen-li.3725498
2026-12-22 14:12Z | finews.ch | finews.ch | de | Cyberattacken: Jetzt trifft es die Vaudoise → https://www.finews.ch/news/versicherungen/75179-serie-von-cyberangriffen-schweizer-finanzplatz-maerki-baumann-avaloq-und-abacus-vaudoise-datendiebstahl-kuenstliche-intelligenz
2026-12-22 14:04Z | ajour | ajour.ch | de | Sportcenter Büren wird Opfer von Cyberangriff
2026-12-22 14:00Z | finanzen.ch | finanzen.ch | de | Vaudoise Versicherungen von Datendiebstahl betroffen → https://www.finanzen.ch/nachrichten/aktien/vaudoise-versicherungen-von-datendiebstahl-betroffen-1036850389
2026-12-22 12:44Z | bluewin.ch | bluewin.ch | fr | Transactions non autorisées à la suite de cyberattaques → https://www.bluewin.ch/fr/infos/economie/transactions-non-autorisees-a-la-suite-de-cyberattaques-li.3725420
2026-12-22 12:30Z | DCOD Cybersécurité | dcod.ch | fr | La police frappe Akira, avec un rôle clé de la Suisse
2026-12-22 10:11Z | OnlineReports | onlinereports.ch | de | Basel-Stadt schränkt Online-Zugriffe aus dem Ausland ein → https://onlinereports.ch/a/basel-stadt-schraenkt-online-zugriffe-aus-dem-ausland-ein
2026-12-22 09:30Z | DCOD Cybersécurité | dcod.ch | fr | La justice suisse accuse deux membres présumés de 8Base
2026-12-22 07:00Z | DCOD Cybersécurité | dcod.ch | fr | Cyberattaques : 12 piratages d’ampleur du 22 décembre 2026 (dont Corée du Nord)
2026-12-22 06:38Z | 24 Heures | 24heures.ch | fr | Cyberattaque aux TL à Lausanne, pourquoi les pannes persistent six jours après → https://www.24heures.ch/tl-les-pannes-persistent-six-jours-apres-la-cyberattaque-365014275622
2026-12-22 05:05Z | blue News | bluewin.ch | it | Galaxus colpito da un attacco hacker: ecco cosa possono fare i truffatori con il tuo IBAN → https://www.bluewin.ch/it/digitale/galaxus-colpito-da-un-attacco-hacker-ecco-cosa-possono-fare-i-truffatori-con-il-tuo-iban-li.3722159
2026-12-22 04:13Z | Anzeiger von Saanen | anzeigervonsaanen.ch | de | Cyberangriff auf Reservationssystem – Gstaad Palace warnt seine Gäste
2026-12-23 03:21Z | French Breaches | frenchbreaches.com | fr | Linvosges victime d’une fuite de données via INFFLUX → https://frenchbreaches.com/alertes/linvosges-fuite-donnees-clients-infflux-mxzkiypob4w1zdrn
2026-12-23 03:21Z | French Breaches | frenchbreaches.com | fr | Linvosges hit by a data breach via INFFLUX → https://frenchbreaches.com/alertes/linvosges-fuite-donnees-clients-infflux-mxzkiypob4w1zdrn
2026-12-23 03:16Z | L'Echo | lecho.be | fr | Cyberattaques et fuites de données en série: les bons réflexes pour éviter le phishing → https://www.lecho.be/monargent/banque-et-assurances/cyberattaques-et-fuites-de-donnees-en-serie-les-bons-reflexes-pour-eviter-le-phishing/10710192.html
2026-12-23 02:20Z | CEO Magazyn | ceo.com.pl | de | Cyberangriff auf Axpo: Daten polnischer Geschäftspartner und Beschäftigter gestohlen
2026-12-23 02:00Z | Eventi e News | eventi.news | it | Attacco hacker contro il gestore dell'acqua: sito fuori uso per due ore, attivati i sistemi di difesa → https://www.eventi.news/attacco-hacker-contro-il-gestore-dellacqua-sito-fuori-uso-per-due-ore-attivati-i-sistemi-di-difesa
2026-12-23 01:22Z | Vietnam.vn | vietnam.vn | de | Australien befürchtet eine anhaltende Welle von Cyberangriffen.
2026-12-23 01:06Z | Il Messaggero | ilmessaggero.it | it | «Tenete contanti in casa», l'allarme della Bce: quanti soldi è meglio avere se un attacco hacker blocca carte e bancomat → https://www.ilmessaggero.it/economia/schede/contanti_casa_allarme_bce_quanti_soldi_avere_carte_bancomat_bloccati-9967017.html

## Neighbour public-sector sweep (run by the planner: Google News DE, AT, FR, IT editions, the window only)
Incident headlines naming a municipality, a regional government, a university, a hospital or a public-sector IT supplier in a neighbour country, newest first. Such a victim shows a pattern the constituency shares (a supplier serving many authorities, a university portal), so weigh each against PD-11 before you drill it, and claim it first. A line marked `[covered? …]` names an in-window entry.
67 article(s) an earlier fire's agents already saw are left out.
2026-12-23 00:50Z | Vietnam.vn | vietnam.vn | DE | Gewährleistung der Cybersicherheit während der Feiertage zum Jahresende. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-22 22:54Z | French Breaches | frenchbreaches.com | FR | IKEA Suisse : fuite de données de 723 000 clients → https://frenchbreaches.com/alertes/ikea-suisse-cyberattaque-fuite-donnees-723000-clients-yotpo-mxzaz28o3p22ijyg0od
2026-12-22 21:52Z | Dosya Haber | dosyahaber.com | DE | EZB-Aufseherin warnt vor Bankausfällen durch KI-Cyberangriffe → https://dosyahaber.com/post/ezb-aufseherin-warnt-vor-bankausfaellen-durch-ki-cyberangriffe-17537384620220
2026-12-22 20:59Z | French Breaches | frenchbreaches.com | FR | SteelSeries victime d'une fuite de données : les informations personnelles et les commandes de clients compromises → https://frenchbreaches.com/blog/steelseries-cyberattaque-fuite-donnees-clients-yotpo
2026-12-22 20:44Z | Corriere del Ticino | cdt.ch | IT | Lago di Como, addio alla spiaggetta davanti al Tempio Voltiano
2026-12-22 19:54Z | Il Tamburino Sardo | iltamburino.it | IT | Cybersicurezza, resilienza digitale e protezione delle infrastrutture pubbliche: una strategia per Sassari e il Nord Sardegna
2026-12-22 18:00Z | 24matins | 24matins.fr | FR | Cyberattaque chez Fnac Darty : des données clients ont fuité → https://www.24matins.fr/cyberattaque-chez-fnac-darty-des-donnees-clients-ont-fuite-1426380
2026-12-22 17:37Z | French Breaches | frenchbreaches.com | FR | Signpost piraté : le prestataire de 3 500 écoles touché → https://frenchbreaches.com/alertes/signpost-cyberattaque-piratage-fuite-donnees-ecoles-europe-mxyzm90y8o9ave4bscr
2026-12-22 17:07Z | heise online | heise.de | AT | Afterbuy nach Cyberangriff: Neustart im Weihnachtsgeschäft
2026-12-22 16:19Z | 24 Heures | 24heures.ch | FR | La première banque du Portugal paralysée par une cyberattaque pendant plusieurs jours → https://www.24heures.ch/portugal-la-principale-banque-visee-par-une-cyberattaque-871703535205
2026-12-22 15:13Z | Forschung & Lehre | forschung-und-lehre.de | DE | Cyberangriff: Hackerangriff an LMU lag vermutlich an Softwarelücke
2026-12-22 15:02Z | TICsanté | ticsante.com | FR | Articles
2026-12-22 14:49Z | Merkur.de | merkur.de | DE | Nach Hackerangriff auf Olching: Update aus dem Rathaus – Erste Entwarnung (not among the 671 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-22 14:41Z | blue News | bluewin.ch | FR | Cyberattaque contre la Vaudoise: des pirates utilisent l'IA pour dérober des données personnelles → https://www.bluewin.ch/fr/infos/suisse/cyberattaque-contre-la-vaudoise-l-assureur-met-en-garde-contre-l-usurpation-d-identite-li.3725520
2026-12-22 14:36Z | STERN.de | stern.de | DE | Cybersicherheit: Brandenburg will Kommunen besser vor Cyberangriffen schützen
2026-12-22 14:03Z | Le Nouvelliste | lenouvelliste.ch | FR | A l’Hôpital du Valais, les tentatives de cyberattaques font partie du quotidien → https://www.lenouvelliste.ch/valais/a-lhopital-du-valais-les-tentatives-de-cyberattaques-font-partie-du-quotidien-1526510

# Victim channels behind covered incidents — 3 changed of 18 watched (0 seeded, 3 unreadable, 12 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://status.clickdimensions.com/
entries 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · +3/−0 lines since 2026-12-22T0355Z-intel (2026-12-22)
  + **Update**- As a precautionary measure, we have temporarily taken our platform offline while our technical teams investigate and assess unusual activity. We are also attempting to remove access permissions from the servi
  + `22`,
  + `11:41`UTC

## https://status.ivanticloud.com/incidents/7s1snlgcr914
entries 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · +19/−5 lines since 2026-12-22T0355Z-intel (2026-12-22)
  + <span class="whitespace-pre-wrap">To contain a security incident, Ivanti has proactively suspended ITSM service. You can find more information here: <a target="_blank" href="https://forums.ivanti.com/s/article/Ivanti-IT-
  + <meta name="issued" content="1797997957">
  + <form id="subscribe-form-email" action="/subscriptions/new-email" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="xTXsLPlr4p-HW8CVvtTwmRzxlMGdhzeNiZ9UG1qgBZqx
  + <form id="subscribe-form-sms" action="/subscriptions/new-sms" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="3FgNlbb__v-h-s7MWguPud36jK7lonuE7MYSG0u0ssaoHtcN
  + <form id="subscribe-form-webhook" action="/subscriptions/webhook.json" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="ki6h1wSWjyx3BDQKphBlyysxFpidzVo25QVth3a
  + Posted <span class="ago" data-datetime-unix="1797991251000"></span>Dec <var data-var='date'>23</var>, <var data-var='year'>2026</var> - <var data-var='time'>02:00</var> UTC
  + Posted <span class="ago" data-datetime-unix="1797987686000"></span>Dec <var data-var='date'>23</var>, <var data-var='year'>2026</var> - <var data-var='time'>01:01</var> UTC
  + Posted <span class="ago" data-datetime-unix="1797984570000"></span>Dec <var data-var='date'>23</var>, <var data-var='year'>2026</var> - <var data-var='time'>00:09</var> UTC
  + … 11 more added lines (read the cached page)

## https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten
entries 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · +1/−1 lines since 2026-12-22T0355Z-intel (2026-12-22)
  + ## Stand: 22.12.2026

Unreadable this fire (open one by hand only when its incident is still developing): https://infomaniakstatus.com/fr/l1jPWM4PEW (396 characters); https://pksoftech.ch/de/newsreader/Cyberangriff-auf-die-PKSoftechAG (396 characters); https://pksoftech.ch/de/newsreader/Information-zum-Cyberangriff-auf-die-PKSoftechAG (396 characters)

Home-region incident entries of the last 72 h that cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting (btee awhm developer hosting intrusion; primary frenchbreaches.com)

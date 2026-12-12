# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 16 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 11 unseen in-window item(s)
  - 2026-12-11 Ryanair data breach at payment provider impacts 500,000 passengers <https://www.bleepingcomputer.com/news/security/ryanair-data-breach-at-payment-provider-impacts-500-000-passengers/>
  - 2026-12-11 Logitech Harmony cloud outage leaves TV remotes unusable for days <https://www.bleepingcomputer.com/news/technology/logitech-harmony-cloud-outage-leaves-tv-remotes-unusable-for-days/>
  - 2026-12-11 Czech government shuts down IT systems to contain cyberattack <https://www.bleepingcomputer.com/news/security/czech-government-shuts-down-it-systems-to-contain-cyberattack/>
  - 2026-12-11 Unpatched critical orjson Python library flaws allow code execution <https://www.bleepingcomputer.com/news/security/unpatched-critical-orjson-python-library-flaws-allow-code-execution/>
  - 2026-12-11 FL Studio tells users 'please update' to fix code execution flaw <https://www.bleepingcomputer.com/news/security/fl-studio-tells-users-please-update-to-fix-code-execution-flaw/>
  - 2026-12-11 Police seize Chaos ransomware sites, confirm link to BlackSuit <https://www.bleepingcomputer.com/news/security/police-seize-chaos-ransomware-sites-confirm-link-to-blacksuit/>
  - 2026-12-11 Telecom is a Production System: Closing the Enterprise Security Blind Spot <https://www.bleepingcomputer.com/news/security/telecom-is-a-production-system-closing-the-enterprise-security-blind-spot/>
  - 2026-12-11 GitHub says hackers breached 4,300 internal repos in May incident <https://www.bleepingcomputer.com/news/security/github-says-hackers-breached-4-300-internal-repos-in-may-incident/>
  - 2026-12-11 F5 warns of BIG-IP APM, AI security zero-days exploited in attacks <https://www.bleepingcomputer.com/news/security/f5-patches-big-ip-apm-ai-security-flaws-exploited-as-zero-days/>
  - 2026-12-11 Microsoft confirms Windows Hello issues after December updates <https://www.bleepingcomputer.com/news/microsoft/microsoft-confirms-windows-hello-issues-after-december-updates/>
  - 2026-12-11 Hackers reportedly breach US Cyber Command, target Pentagon <https://www.bleepingcomputer.com/news/security/hackers-reportedly-breach-us-cyber-command-target-pentagon/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cnil-fr — CNIL France [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.cnil.fr/fr/actualites · feed https://www.cnil.fr/rss · recipe `url --direct https://www.cnil.fr/fr/actualites`
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Algorithmes et décisions : comment savoir si les règles relatives aux décisions automatisées s’appliquent ? <https://www.cnil.fr/fr/decisions-automatisees-quelles-regles>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-11 US defense bill could force scanning of encrypted cloud storage <https://cyberinsider.com/stop-csam-act-nda%d0%b0-encryption-privacy/>
  - 2026-12-11 Paragon spyware can survive iPhone reboots and iOS updates <https://cyberinsider.com/paragon-graphite-spyware-iphone-persistence/>
  - 2026-12-11 Proton refuses LaLiga’s mass blocking demands, warns of EU-wide censorship <https://cyberinsider.com/proton-refuses-laligas-mass-blocking-demands-warns-of-eu-wide-censorship/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-12 Data breach impacts 500k customers – Ryanair <https://databreaches.net/2026/12/11/data-breach-impacts-500k-customers-ryanair/>
  - 2026-12-12 Maryland is 1st state to declare emergency over cyberattacks targeting government agencies <https://databreaches.net/2026/12/11/maryland-is-1st-state-to-declare-emergency-over-cyberattacks-targeting-government-agencies/>
  - 2026-12-11 Rockwood teachers report thousands stolen from Anthem health savings accounts <https://databreaches.net/2026/12/11/rockwood-teachers-report-thousands-stolen-from-anthem-health-savings-accounts/>
  - 2026-12-11 Delta Airlines Data Breach: Examining the Data Tranche; What We Know So Far <https://databreaches.net/2026/12/11/delta-airlines-data-breach-examining-the-data-tranche-what-we-know-so-far/>
  - 2026-12-11 Government immigration systems around the world exposed millions of people’s passports and travel data <https://databreaches.net/2026/12/11/government-immigration-systems-around-the-world-exposed-millions-of-peoples-passports-and-travel-data/>
  - 2026-12-11 SinCity Hosting experienced a data breach. Did its customers ever read the fine print? (1) <https://databreaches.net/2026/12/11/sincity-hosting-experienced-a-data-breach-did-its-customers-ever-read-the-fine-print/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`, probed as `ransomware-live claims --country CH --count 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Onslaught claims Nestlé (CH, Agriculture and Food Production) <https://www.ransomware.live/id/TmVzdGzDqUBPbnNsYXVnaHQ=>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## zaufana-trzecia-strona — Zaufana Trzecia Strona [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://zaufanatrzeciastrona.pl/ · feed https://zaufanatrzeciastrona.pl/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Weekendowa Lektura: odcinek 706 [2026-12-11]. Bierzcie i czytajcie <https://zaufanatrzeciastrona.pl/post/weekendowa-lektura-odcinek-706-2026-12-11-bierzcie-i-czytajcie/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 14 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items frenchbreaches` lists them)
  - 2026-12-12 Charlie Crane Paris <https://frenchbreaches.com/alertes/charlie-crane-paris-mxjqwy4gmwb77droe6l>
  - 2026-12-12 Cegedim <https://frenchbreaches.com/alertes/cegedim-mxjor8hnkb0yedh420a>
  - 2026-12-12 Moselis (via Maileva) <https://frenchbreaches.com/alertes/moselis-via-maileva-mxjnkhlfy88lmm5s4qq>
  - 2026-12-11 La Malle Postale <https://frenchbreaches.com/alertes/la-malle-postale-mxje7sygd8rmt7qm1w>
  - 2026-12-11 Point.P <https://frenchbreaches.com/alertes/point-p-mxje41gltlcd80iy86l>
  - 2026-12-11 Cuisine-à-Crocs <https://frenchbreaches.com/alertes/cuisine---crocs-mxj5rnm3llebtrj9slr>
  - 2026-12-11 Vestiaire Collective <https://frenchbreaches.com/alertes/vestiaire-collective-mxj3nbllk09z99in1m>
  - 2026-12-11 Ledger <https://frenchbreaches.com/alertes/ledger-mxixsbfjnlxlpnpz7kj>
  - 2026-12-11 MonClub <https://frenchbreaches.com/alertes/monclub-mxixc0h4slje0qrhrc9>
  - 2026-12-11 Rennes : La Tour d'Auvergne (via MonClub) <https://frenchbreaches.com/alertes/rennes-la-tour-d-auvergne-via-monclub-mxix7peuo54zjtjrtqr>
  - 2026-12-11 Paris Université Club (via MonClub) <https://frenchbreaches.com/alertes/paris-universit-club-via-monclub-mxiutauimu4yzofsju>
  - 2026-12-11 Dedoles (via ui42) <https://frenchbreaches.com/alertes/dedoles-via-ui42-mxiuf6crrlcygiopumi>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-12 Amadeus のシステム障害による多数の国内線欠航についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/12/012155>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 7 unseen in-window item(s)
  - 2026-12-12 Charlie Crane : fuite revendiquée visant les clients de la marque pour enfants <https://fuitesinfos.fr/article/2026-12-12-charlie-crane>
  - 2026-12-11 Ville de Libercourt : fuite de données après une cyberattaque <https://fuitesinfos.fr/article/2026-09-15-ville-de-libercourt>
  - 2026-12-11 MonClub : fuite de données après une cyberattaque visant des clubs sportifs <https://fuitesinfos.fr/article/2026-12-10-monclub>
  - 2026-12-11 Cuisine-à-Crocs : fuite de données touchant les comptes de ses clients <https://fuitesinfos.fr/article/2026-12-11-cuisine-a-crocs>
  - 2026-12-11 La Malle Postale : fuite de données après une cyberattaque sur sa boutique <https://fuitesinfos.fr/article/2026-12-11-la-malle-postale>
  - 2026-12-11 Vestiaire Collective : fuite de données après une cyberattaque <https://fuitesinfos.fr/article/2026-12-11-vestiaire-collective>
  - 2026-12-11 Stuart : fuite de données touchant des destinataires de livraisons <https://fuitesinfos.fr/article/2026-12-10-stuart>
notes …applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories.

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 15 unseen in-window item(s) · the 5 with a security word in the title lead, newest first within each group
  - 2026-12-11 Deux systèmes du Cyber Command américain ont été infiltrés par des pirates étrangers <https://next.ink/273751/deux-systemes-du-cyber-command-americain-ont-ete-infiltres-par-des-pirates-etrangers/>
  - 2026-12-11 ☕️ Cybersécurité : le projet de loi Résilience passe l’étape de la commission mixte paritaire <https://next.ink/brief-article/cybersecurite-le-projet-de-loi-resilience-passe-letape-de-la-commission-mixte-paritaire/>
  - 2026-12-11 ☕️ Une bibliothèque Python vulnérable pousse Home Assistant à publier un correctif urgent <https://next.ink/brief-article/une-bibliotheque-python-vulnerable-pousse-home-assistant-a-publier-un-correctif-urgent/>
  - 2026-12-11 Microsoft corrige en urgence une nouvelle faille critique dans IIS déjà exploitée <https://next.ink/273741/microsoft-corrige-en-urgence-une-nouvelle-faille-critique-dans-iis-deja-exploitee/>
  - 2026-12-11 NVIDIA reconnaît des failles dans ses contrôles et ramène le salaire de Jensen Huang à 1 $ <https://next.ink/273648/nvidia-reconnait-des-failles-dans-ses-controles-et-ramene-le-salaire-de-jensen-huang-a-1/>
  - 2026-12-11 « Palestine libre » : le studio de Big Walk appelle au boycott de Xbox aux Game Awards <https://next.ink/273820/palestine-libre-le-studio-de-big-walk-appelle-au-boycott-de-xbox-aux-game-awards/>
  - 2026-12-11 L’IA générative en entreprise : une utilisation pour des tâches superficielles <https://next.ink/273767/lia-generative-en-entreprise-une-utilisation-pour-des-taches-superficielles/>
  - 2026-12-11 OpenAI s’installe à Shanghai pour préparer ses appareils IA <https://next.ink/273797/openai-sinstalle-a-shanghai-pour-preparer-ses-appareils-ia/>
  - 2026-12-11 ☕️ Apple lance un programme de crédit pour l’iPhone : un impayé peut bloquer des apps <https://next.ink/brief-article/apple-lance-un-programme-de-credit-pour-liphone-un-impaye-peut-bloquer-des-apps/>
  - 2026-12-11 ☕️ Le vol de données du FBI par ShinyHunters concernerait 100 000 personnes <https://next.ink/brief-article/le-vol-de-donnees-du-fbi-par-shinyhunters-concernerait-100-000-personnes/>
  - 2026-12-11 Mattel : il n’y aura pas de Barbie IA sous le sapin <https://next.ink/273537/mattel-il-ny-aura-pas-de-barbie-ia-sous-le-sapin/>
  - 2026-12-11 On a démonté le thermostat connecté Ikea Liljebagge… et les choses ont dérapé <https://next.ink/273650/on-a-demonte-le-thermostat-connecte-ikea-liljebagge-et-les-choses-ont-derape/>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items next-ink`
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-11 Windows: Microsoft bestätigt Windows Hello-Probleme nach Dez. 2026-Update KB5135566 <https://borncity.com/blog/2026/12/12/windows-microsoft-bestaetigt-windows-hello-probleme-nach-dez-2026-update/>
  - 2026-12-11 Sicherheits-News zum 11.12.2026 <https://borncity.com/blog/2026/12/11/sicherheits-news-zum-11-12-2026/>
  - 2026-12-11 Updates Chrome, Edge, Firefox, Thunderbird (8.-10. Dez. 2026) <https://borncity.com/blog/2026/12/11/updates-chrome-edge-firefox-thunderbird-8-10-dez-2026/>
  - 2026-12-11 Inoffizielle Windows 0patch Fixes für NemesIIS-Schwachstelle (CVE-2026-142748) <https://borncity.com/blog/2026/12/11/inoffizielle-windows-0patch-fixes-fuer-nemesiis-schwachstelle-cve-2026-142748/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/`
probe: new, 4 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  LIVE BERNA 13 ore Attacco hacker, amministrazione bernese sotto scacco digitale <https://www.tio.ch/svizzera/cronaca/1968117/amministrazione-attacco-bernese-hacker-bedag>
  -  LIVE SVIZZERA 18 ore Hackerata anche la Mobiliare: a rischio i dati di 10'000 clienti <https://www.tio.ch/svizzera/attualita/1968042/clienti-accessi-accesso-dati-stati>
  -  INTELLIGENZA ARTIFICIALE <https://www.tio.ch/temi/intelligenza-artificiale>
  -  claudio zali <https://www.tio.ch/temi/claudio-zali>
notes …set so the planner probes this record mechanically, tested live: the topic page's links read as an undated sitemap: after the first read only new links show, every article of the topic being on point.

## infostealers-hudson-rock — InfoStealers (Hudson Rock threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.infostealers.com/ · feed https://www.infostealers.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Inside an Exposed NemesIIS Workspace Targeting Government Systems <https://www.infostealers.com/article/inside-an-exposed-nemesiis-workspace-targeting-government-systems/>
notes …lymarket/DebugBear script analysis appeared within hours); the direct dated feed https://www.infostealers.com/feed/ returned 8 items in the run. Candidate: promote to active after 3 contributing runs.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 20 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-11 HUG: un audit révèle des failles dans le département de gériatrie <https://www.tdg.ch/hug-un-audit-revele-des-failles-dans-le-departement-de-geriatrie-476313107594>
  - 2026-12-11 Bûches de Noël: notre sélection d'adresses à Genève <https://www.tdg.ch/buches-de-noel-notre-selection-d-adresses-a-geneve-498099051235>
  - 2026-12-11 Israël: Eisenkot remplace Netanyahou dans la caricature du jour <https://www.tdg.ch/israel-eisenkot-remplace-netanyahou-dans-la-caricature-du-jour-353535921317>
  - 2026-12-11 «GTA VI»: Justice commet 51 titres eighties pour la bande-son du jeu <https://www.tdg.ch/gta-vi-justice-commet-51-titres-eighties-pour-la-bande-son-du-jeu-328105775079>
  - … 16 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-11 NemesIIS : la vulnérabilité de Microsoft IIS sème le chaos <https://www.lemagit.fr/actualites/366655859/NemesIIS-la-vulnerabilite-de-Microsoft-IIS-seme-le-chaos> [covered? microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw]
  - 2026-12-11 Acronis joue la carte des régions <https://www.lemagit.fr/actualites/366655728/Acronis-jour-la-carte-des-regions> [covered? acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve]
  - 2026-12-11 Cyberhebdo du 11 décembre 2026 : encore une semaine redoutablement intense <https://www.lemagit.fr/actualites/366655727/Cyberhebdo-du-11-decembre-2026>
  - 2026-12-11 Infrastructures IA : augmentez vos travaux d’inférence sans payer plus <https://www.lemagit.fr/conseil/Infrastructures-IA-augmentez-vos-travaux-dinference-sans-payer-plus>
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 19 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items dpo-partage` lists them) · the 14 with a security word in the title lead, newest first within each group
  - 2026-12-11 Vulnérabilité RGPD : orjson n’a pas de correctif, ce que l’article 32 impose aux organismes concernés <https://www.dpo-partage.fr/vulnerabilite-rgpd-orjson-sans-correctif/>
  - 2026-12-11 Fuite de données chez Stuart : que vérifier côté marchand ? <https://www.dpo-partage.fr/fuite-donnees-stuart-livraison-marchands/>
  - 2026-12-11 Clinique Bizet : cyberattaque avec demande de rançon, continuité des soins et vérifications des établissements de santé au 9 décembre 2026 <https://www.dpo-partage.fr/clinique-bizet-cyberattaque-rancon-operations-annulees-verifications-etablissements-sante/>
  - 2026-12-11 Fuite de données Bazaarvoice : ce que doivent faire les e-commerçants qui collectent leurs avis clients avec l’outil, au 10 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-bazaarvoice-avis-clients-e-commercants-hema-que-faire/>
  - 2026-12-11 Fuite de données La Bonne App : ce que doivent vérifier les restaurants franchisés et les enseignes de restauration, au 10 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-la-bonne-app-fidelite-restaurants-franchises-que-faire/>
  - 2026-12-11 Fuite de données Doinsport : ce que doivent faire les clubs de padel et de tennis après la republication revendiquée du 8 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-doinsport-clubs-padel-tennis-republication-revendiquee/>
  - 2026-12-11 Fuite de données Imodirect : ce que doivent faire les propriétaires bailleurs et sociétés clientes, au 10 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-imodirect-gestion-locative-bailleurs-que-faire/>
  - 2026-12-11 Fuite de données Étoffe.com : ce que doivent faire les décorateurs et professionnels clients, au 10 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-etoffe-com-decorateurs-professionnels-mots-de-passe/>
  - 2026-12-11 Fuite de données Addveo : ce que doivent faire les serveurs FiveM et communautés hébergés, au 10 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-addveo-serveurs-fivem-hebergement-que-faire/>
  - 2026-12-11 Fuite de données Soulet : ce que doivent faire les clients de la boutique en ligne et les structures acheteuses, au 10 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-soulet-cerland-clients-boutique-que-faire/>
  - 2026-12-11 Fuite de données elloha : ce que doivent faire les hôtels, campings et gîtes clients après l’attaque du 3 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-elloha-hotels-campings-gites-que-faire/>
  - 2026-12-11 Fuite de données Intersolve : ce que doivent faire les enseignes et plateformes clientes en France, au 10 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-intersolve-cartes-cadeaux-wallet-enseignes-clientes-que-faire/>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …t; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks.
87 article(s) an earlier fire's agents already saw are left out.
2026-12-12 02:31Z | zentralplus | zentralplus.ch | de | Notstand in Maryland wegen Cyberangriff → https://www.zentralplus.ch/news/notstand-in-maryland-wegen-cyberangriff-2918083/
2026-12-12 02:26Z | zentralplus | zentralplus.ch | de | Datenleck bei Billig-Fluggesellschaften → https://www.zentralplus.ch/news/datenleck-bei-billig-fluggesellschaften-2918082/
2026-12-11 23:56Z | blue News | bluewin.ch | fr | Cyberattaques à l'IA: Trump donne 90 jours pour traquer les failles → https://www.bluewin.ch/fr/infos/economie/cyberattaques-l-ia-trump-donne-90-jours-pour-traquer-les-failles-li.3708456
2026-12-11 22:43Z | blue News | bluewin.ch | de | Maryland ruft wegen KI-Angriffen den Notstand aus → https://www.bluewin.ch/de/news/international/ki-angriffe-auf-us-versicherungsportal-notstand-in-maryland-li.3708318
2026-12-11 20:01Z | blue News | bluewin.ch | it | Gli hacker colpiscono Bedag, l'azienda dei sistemi dell'amministrazione del Canton Berna → https://www.bluewin.ch/it/attualita/svizzera/hacker-contro-bedag-colpiti-sistemi-amministrazione-canton-berna-li.3708300
2026-12-11 18:20Z | rts.ch | rts.ch | fr | Cybersécurité : Ignazio Cassis ciblé par un piratage mondial
2026-12-11 17:00Z | BauernZeitung | bauernzeitung.ch | de | Online-Shops UFA und Melior wegen Hackerangriff auf Fenaco offline
2026-12-11 16:02Z | SWI swissinfo.ch | swissinfo.ch | de | Berner Bedag Informatik Opfer eines Cyberangriffs → https://www.swissinfo.ch/ger/berner-bedag-informatik-opfer-eines-cyberangriffs/92527789
2026-12-11 15:59Z | Nau | nau.ch | de | Cyberkriminelle greifen Ostschweizer Primarschule an → https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550
2026-12-11 15:44Z | St. Galler Nachrichten | st-galler-nachrichten.ch | de | Abacus kämpft weiter mit Folgen des KI-Angriffs → https://st-galler-nachrichten.ch/news/wirtschaft/abacus-kampft-weiter-mit-folgen-des-ki-angriffs-67214545
2026-12-11 15:39Z | SWI swissinfo.ch | swissinfo.ch | fr | L’entreprise Bedag informatique visée par une cyberattaque → https://www.swissinfo.ch/fre/l%27entreprise-bedag-informatique-vis%c3%a9e-par-une-cyberattaque/92528114
2026-12-11 15:37Z | Watson | watson.ch | fr | Cette entreprise cantonale bernoise est victime d'une cyberattaque → https://www.watson.ch/fr/suisse/berne/135344014-l-entreprise-bedag-est-victime-d-une-cyberattaque
2026-12-11 15:31Z | Nau | nau.ch | de | Sensible Daten von Bundesrat Cassis landen im Netz → https://www.nau.ch/news/schweiz/sensible-daten-von-bundesrat-cassis-landen-im-netz-67214544
2026-12-11 15:30Z | Netzwoche | netzwoche.ch | de | Mobiliar sperrt Kundenportal und App nach Cyberangriff
2026-12-11 15:11Z | 20 Minuten | 20min.ch | de | Pass-Leck: Auch die Visa-Daten von Bundesrat Cassis waren öffentlich im Netz abrufbar → https://www.20min.ch/story/weltweites-datenleck-visa-leck-sensible-daten-von-bundesrat-cassis-landen-im-netz-103683362
2026-12-11 15:00Z | Aargauer Zeitung | aargauerzeitung.ch | de | AZ-Weekly: Die News der Woche im Video
2026-12-11 15:00Z | Plattform J | plattformj.ch | de | Nach Mobiliar der nächste Fall - Berner Informatikunternehmen Bedag erleidet Cyberattacke
2026-12-11 14:58Z | blue News | bluewin.ch | de | ögliches Datenleck: Passdaten von Macron, Prinz Harry und Angelina Jolie betroffen? → https://www.bluewin.ch/de/people/passdaten-von-politikern-und-promis-london-prueft-moegliches-leck-li.3707563
2026-12-11 14:55Z | Ticinonews | ticinonews.ch | it | La Mobiliare vittima di un attacco hacker
2026-12-11 14:54Z | Corriere del Ticino | cdt.ch | it | La Mobiliare vittima di un attacco hacker
2026-12-11 14:41Z | Watson | watson.ch | de | Cyberangriff auf Mobiliar – über 10'000 Versicherte betroffen → https://www.watson.ch/wirtschaft/schweiz/413833802-cyberangriff-auf-mobiliar-ueber-10-000-versicherte-betroffen
2026-12-11 14:20Z | Ticinonline | tio.ch | it | Attacco hacker, amministrazione bernese sotto scacco digitale → https://www.tio.ch/svizzera/cronaca/1968117/amministrazione-attacco-bernese-hacker-bedag
2026-12-11 13:41Z | Netzwoche | netzwoche.ch | de | Cyberkriminelle greifen IT-Infrastruktur der Bedag an
2026-12-11 13:31Z | BärnerBär | baernerbaer.ch | de | Cyberangriff auf IT-Firma des Kantons Bern
2026-12-11 13:26Z | Watson | watson.ch | de | Bedag: IT-Firma des Kantons Bern wird Opfer eines Cyberangriffs → https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs
2026-12-11 13:24Z | Inside IT | inside-it.ch | de | Cyberangriff auf Bedag → https://www.inside-it.ch/cyberangriff-auf-bedag-20261211
2026-12-11 13:16Z | Nau | nau.ch | de | Passdaten von Politikern und Promis: London prüft mögliches Leck → https://www.nau.ch/politik/international/passdaten-von-politikern-und-promis-london-pruft-mogliches-leck-67214502
2026-12-11 13:13Z | LEADER Digital | leaderdigital.ch | de | Cyberangriff auf Abacus bremst den Rechnungsversand
2026-12-11 12:45Z | Der Bund | derbund.ch | de | Cyberangriff mit KI: Hacker brechen in Systeme der Berner Kantonsverwaltung ein
2026-12-11 12:45Z | Berner Zeitung | bernerzeitung.ch | de | Cyberangriff mit KI: Hacker brechen in Systeme der Berner Kantonsverwaltung ein (not among the 49 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-11 11:30Z | zentralplus | zentralplus.ch | de | Cyberangriff auf Mobiliar-Versicherung → https://www.zentralplus.ch/news/cyberangriff-auf-mobiliar-versicherung-2917878/
2026-12-11 11:28Z | The Cryptonomist | cryptonomist.ch | it | Attacco hacker in Nigeria colpisce sistemi di immigrazione → https://cryptonomist.ch/2026/12/11/attacco-hacker-in-nigeria/
2026-12-11 11:20Z | Le Matin | lematin.ch | fr | La Mobilière: Plus de 10'000 clients affectés par une cyberattaque → https://www.lematin.ch/story/cyberattaque-plus-de-10-000-clients-de-la-mobiliere-touches-par-un-piratage-103683359
2026-12-11 11:17Z | Inside IT | inside-it.ch | de | Datenabfluss bei der Mobiliar → https://www.inside-it.ch/datenabfluss-bei-der-mobiliar-20261211
2026-12-11 11:09Z | finews.ch | finews.ch | de | Jetzt ist auch Mobiliar von Cyberangriff betroffen → https://www.finews.ch/news/versicherungen/74973-mobiliar-cyberangriff-kundendienst
2026-12-11 11:07Z | The Cryptonomist | cryptonomist.ch | it | Possibile cyberattacco alla Reserve Bank: sito offline, pagamenti regolari → https://cryptonomist.ch/2026/12/11/cyberattacco-alla-reserve-bank/
2026-12-11 11:06Z | HZ Insurance | hzinsurance.ch | fr | La Mobilière restreint ses services numériques à la clientèle à la suite d’une cyberattaque → https://www.hzinsurance.ch/actualites-assurances/la-mobiliere-restreint-ses-services-numeriques-a-la-clientele-a-la-suite-dune/gennhtx
2026-12-11 10:55Z | RTN.ch | rtn.ch | fr | La Mobilière victime d’une cyberattaque
2026-12-11 10:46Z | HZ Insurance | hzinsurance.ch | de | Cyberangriff bei der Mobiliar → https://www.hzinsurance.ch/insurance-news/mobiliar-cyberangriff-trifft-ueber-10000-versicherte/54n002k
2026-12-11 10:13Z | Nau | nau.ch | de | Mobiliar schränkt nach Cyberangriff digitale Kundendienste ein → https://www.nau.ch/news/wirtschaft/mobiliar-schrankt-nach-cyberangriff-digitale-kundendienste-ein-67214419
2026-12-11 10:12Z | Berner Zeitung | bernerzeitung.ch | de | Cyberangriff auf Mobiliar: Hacker erhalten Zugang zu Daten von über 10’000 Versicherten → https://www.bernerzeitung.ch/mobiliar-hacker-greifen-daten-von-10000-versicherten-ab-781994286963
2026-12-11 10:11Z | Blick | blick.ch | fr | Suisse: La Mobilière bloque son portail en ligne après une cyberattaque → https://www.blick.ch/fr/suisse/suisse-la-mobiliere-bloque-son-portail-en-ligne-apres-une-cyberattaque/32g43lh
2026-12-11 10:10Z | Blick | blick.ch | de | 10'000 Versicherte betroffen: Cyberangriff auf die Mobiliar → https://www.blick.ch/wirtschaft/10000-versicherte-betroffen-cyberangriff-auf-die-mobiliar/9e06t17
2026-12-11 09:59Z | SWI swissinfo.ch | swissinfo.ch | de | Mobiliar schränkt nach Cyberangriff digitale Kundendienste ein → https://www.swissinfo.ch/ger/mobiliar-schr%c3%a4nkt-nach-cyberangriff-digitale-kundendienste-ein/92526245
2026-12-11 09:52Z | The Cryptonomist | cryptonomist.ch | it | Vulnerabilità NemesIIS di Microsoft compromette 1.400 sistemi → https://cryptonomist.ch/2026/12/11/vulnerabilita-nemesiis-di-microsoft/

# Victim channels behind covered incidents — 4 changed of 19 watched (2 seeded, 1 unreadable, 9 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844
entries 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · +7/−5 lines since 2026-12-10T0355Z-intel (2026-12-10)
  + url: https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-11-2026/78844
  + description: "Bulletin ID: HCSEC-2026-64 Publication Date: December 7, 2026 Updated Date: December 11, 2026 December 11, 2026 (18:25 UTC) We are providing an update on the December 9, 2026, security bulletin regarding un
  + date_modified: "2026-12-11" # meta datemodified
  + **Updated Date:** December 11, 2026
  + We are providing an update on the December 9, 2026, security bulletin regarding unauthorized access within the HCP Terraform environment. A small subset of customers have been impacted, and we have notified those custome
  + **December 11, 2026 (18:25 UTC)**
  + Our investigation is ongoing. As we have new information to share, including on restoration of services, updates will be provided here.

## https://www.softwareok.com/?Download=Q-Dir
entries 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat · +4/−46 lines since 2026-12-11T0355Z-intel (2026-12-11)
  + | | | | | | Download for Microsoft Windows OS on **Software**OK.com | | | | | | At download problems, please try another server: ► [EU](https://www.softwareok.eu/?Download=Q-DIR) [DE](https://www.softwareok.de/?Download=
  + title: Download for Microsoft Windows OS on SoftwareOK.com
  + description: Download Windows Freeware, the official download page for from the developer page!
  + tags: ['Download', 'Version', 'Windows', 'Freeware', 'Officially', 'page', 'developer']

## https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20
entries 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix · +0/−1 lines since 2026-12-10T0355Z-intel (2026-12-10)

## https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten
entries 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · +1/−1 lines since 2026-12-11T0355Z-intel (2026-12-11)
  + ## Stand: 11.12.2026

Unreadable this fire (open one by hand only when its incident is still developing): https://www.nomachine.com/SU11X00295 (fetch_source: all transports failed for https://www.nomachine.com/SU11X00295: direct=(direct HTTP 302, 10 B); trafilatura=(no readable body); jina=(reader proxy)

Re-rendered (re-seeded, not compared): https://infomaniakstatus.com/fr/l1jPWM4PEW (2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily); https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack); https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04 (2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix)

# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, with the neighbour public-sector list the planner runs beside it (v4.151), then `news-search` for a named lead, `--country` for a neighbour story that list lacks, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 16 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bitdefender-threat-debrief — Bitdefender Business Insights (Threat Debrief) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bitdefender.com/en-us/blog/businessinsights/ · feed https://www.bitdefender.com/nuxt/api/en-us/rss/businessinsights/
probe: new, 2 unseen in-window item(s)
  - 2026-12-23 As Attacks Escalate, Bitdefender GravityZone Leads in Protection in Latest AV-Comparatives Tests <https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-gravityzone-best-protection-in-av-comparatives-tests>
  - 2026-12-23 Bitdefender APAC Earns the Cyber Trust Mark Advocate Tier for Classical Cybersecurity <https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-apac-cyber-trust-mark-advocate-tier-cybersecurity>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 9 unseen in-window item(s)
  - 2026-12-23 Casio says Yotpo breach exposed 1.35 million customer records <https://www.bleepingcomputer.com/news/security/casio-says-yotpo-breach-exposed-135-million-customer-records/>
  - 2026-12-23 Australian agencies pause online services over holidays to thwart hackers <https://www.bleepingcomputer.com/news/security/australian-agencies-pause-online-services-over-holidays-to-thwart-hackers/>
  - 2026-12-23 W3C resets all account passwords after hackers breach its systems <https://www.bleepingcomputer.com/news/security/w3c-resets-all-account-passwords-after-hackers-breach-its-systems/>
  - 2026-12-23 DigiCert, Barnes & Noble sites compromised to steal credit cards <https://www.bleepingcomputer.com/news/security/digicert-barnes-and-noble-sites-compromised-to-steal-credit-cards/>
  - 2026-12-23 InfraTrust warns of exploited network device flaws, AI-powered attacks <https://www.bleepingcomputer.com/news/security/infratrust-warns-of-exploited-network-device-flaws-ai-powered-attacks/>
  - 2026-12-23 Game marketplace itch.io discloses data breach affecting early users <https://www.bleepingcomputer.com/news/security/game-marketplace-itchio-discloses-data-breach-affecting-early-users/>
  - 2026-12-23 Financial services giant Voya discloses data breach affecting advisors <https://www.bleepingcomputer.com/news/security/voya-financial-discloses-data-breach-exposing-financial-advisors-info/>
  - 2026-12-23 ServiceNow warns of AI Platform zero-day exploited in attacks <https://www.bleepingcomputer.com/news/security/servicenow-warns-of-ai-platform-zero-day-exploited-in-attacks/> [covered? servicenow → 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-23 Man pleads guilty to laundering crypto stolen in $190 million heist <https://www.bleepingcomputer.com/news/security/man-pleads-guilty-to-laundering-crypto-stolen-in-190-million-heist/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-23 FTC sues Roblox and its CEO over alleged child privacy and safety violations <https://cyberinsider.com/ftc-sues-roblox-child-safety-privacy-violations/>
  - 2026-12-23 Meta’s Muse AI agent poses privacy risks even to non-users <https://cyberinsider.com/meta-muse-ai-agent-privacy-security-risks/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 8 unseen in-window item(s)
  - 2026-12-23 Jacksonville University Targeted by Qilin: Documents Containing Personal Information of Students and Family Members Published <https://databreaches.net/2026/12/23/jacksonville-university-targeted-by-qilin-documents-containing-personal-information-of-students-and-family-members-published/>
  - 2026-12-23 Cyberattack in Belgium: 143 municipalities listed after the hacking of Total Waste Solutions <https://databreaches.net/2026/12/23/cyberattack-in-belgium-143-municipalities-listed-after-the-hacking-of-total-waste-solutions/>
  - 2026-12-23 Cyberattack leaves servers of 13 of 14 affected institutions non-functional: Bangladesh Bank <https://databreaches.net/2026/12/23/cyberattack-leaves-servers-of-13-of-14-affected-institutions-non-functional-bangladesh-bank/>
  - 2026-12-23 Allstate cut hundreds of tech jobs the week before its cyber nightmare began <https://databreaches.net/2026/12/23/allstate-cut-hundreds-of-tech-jobs-the-week-before-its-cyber-nightmare-began/>
  - 2026-12-23 CloudSEK allegedly hit by cyberattack, WhiteArmor hackers claim data theft <https://databreaches.net/2026/12/23/cloudsek-allegedly-hit-by-cyberattack-whitearmor-hackers-claim-data-theft/>
  - 2026-12-23 Sompo Japan warns of potential data breach affecting 27.6 million customer records <https://databreaches.net/2026/12/23/sompo-japan-warns-of-potential-data-breach-affecting-27-6-million-customer-records/>
  - 2026-12-23 Kansas Governor Laura Kelly Issues Disaster Declaration, Executive Order in Response to Cyberattack <https://databreaches.net/2026/12/23/kansas-governor-laura-kelly-issues-disaster-declaration-executive-order-in-response-to-cyberattack/>
  - 2026-12-23 Ivanti shuts down ITSM cloud services after AI-driven cyberattack <https://databreaches.net/2026/12/23/ivanti-shuts-down-itsm-cloud-services-after-ai-driven-cyberattack/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`, probed as `ransomware-live claims --country CH --count 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Falcon claims Adecco Group AG (CH, Professional Services) <https://www.ransomware.live/id/QWRlY2NvIEdyb3VwIEFHQEZhbGNvbg==>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 22 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items frenchbreaches` lists them)
  - 2026-12-24 Eudonet <https://frenchbreaches.com/alertes/eudonet-netanswer-cyberattaque-fuite-donnees-alumni-my0yykblv5uri410fch>
  - 2026-12-24 SKEMA Alumni (via Eudonet) <https://frenchbreaches.com/alertes/skema-alumni-cyberattaque-eudonet-netanswer-fuite-donnees-my0yw6y7f8h15t6z3sj>
  - 2026-12-23 MGEN (Mutuelle générale de l'Éducation nationale) <https://frenchbreaches.com/alertes/mgen-cyberattaque-fuite-donnees-securite-sociale-bancaires-my0k17hvvmovpppt>
  - 2026-12-23 Manuscrit (via Yotpo) <https://frenchbreaches.com/alertes/manucurist-cyberattaque-fuite-donnees-clients-yotpo-my0jbcnof7cftv0meec>
  - 2026-12-23 Reporterre <https://frenchbreaches.com/alertes/reporterre-cyberattaque-fuite-donnees-donateurs-my0j73whuk48dyxztmc>
  - 2026-12-23 Convention Gymnique de Lyon (via MonClub) <https://frenchbreaches.com/alertes/convention-gymnique-lyon-piratage-monclub-fuite-donnees-enfants-parents-my0hzmzze2is6u3q5cd>
  - 2026-12-23 Extenso Partner (filiale de Flowbird) <https://frenchbreaches.com/alertes/extenso-flowbird-piratage-stationnement-fuite-donnees-automobilistes-villes-france-my0g8v4hgliiobuz1ka>
  - 2026-12-23 Vaudoise Assurances <https://frenchbreaches.com/alertes/vaudoise-assurances-cyberattaque-fuite-donnees-bancaires-suisse-my0fdnw2iqzamr7z6a>
  - 2026-12-23 La ville de Versailles (via Extenso) <https://frenchbreaches.com/alertes/versailles-cyberattaque-fuite-donnees-stationnement-extenso-my0eznipj8v8h85ieyh>
  - 2026-12-23 Emma Matelas (via Yotpo) <https://frenchbreaches.com/alertes/emma-matelas-cyberattaque-fuite-donnees-yotpo-my0exz0yfg9f71rxpec>
  - 2026-12-23 Tourisme Bretagne (via Nurtik) <https://frenchbreaches.com/alertes/tourisme-bretagne-cyberattaque-fuite-donnees-nurtik-my0d2ynnknn0fr1qx7r>
  - 2026-12-23 Speedo (via Yotpo) <https://frenchbreaches.com/alertes/speedo-cyberattaque-fuite-donnees-clients-yotpo-my0ci3xx87amra5wll>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 セキュリティ企業や関連組織が公表した2027年の脅威予測についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/24/074222>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-23T21:47Z: read the listing for what the source published between the lookback start and then
  - 2026-12-24 Basware : cyberattaque et accès signalé à des données de clients <https://fuitesinfos.fr/article/2026-12-22-basware>
  - 2026-12-24 SKEMA Business School : cyberattaque chez son prestataire Eudonet <https://fuitesinfos.fr/article/2026-12-23-skema-business-school>
  - 2026-12-24 Eudonet : cyberattaque contre l'exploitant de la plateforme Netanswer <https://fuitesinfos.fr/article/2026-12-23-eudonet>
  - 2026-12-24 MGEN : cyberattaque, quelques centaines de comptes potentiellement touchés <https://fuitesinfos.fr/article/2026-12-23-mgen>
  - 2026-12-23 Isoskèle : vol de données chez l'entreprise de data marketing du groupe La Poste <https://fuitesinfos.fr/article/2026-12-22-isoskele>
  - 2026-12-23 Seine-Saint-Denis : des données de bénéficiaires d'aides sociales volées chez un prestataire <https://fuitesinfos.fr/article/2026-12-23-departement-de-la-seine-saint-denis>
  - 2026-12-23 Extenso : accès non autorisé chez un prestataire du stationnement de plusieurs collectivités <https://fuitesinfos.fr/article/2026-12-23-extenso-partner>
  - 2026-12-23 Versailles : accès non autorisé aux données du portail de stationnement <https://fuitesinfos.fr/article/2026-12-23-ville-de-versailles>
  - 2026-12-23 Reporterre : des données de donateurs exposées après une intrusion <https://fuitesinfos.fr/article/2026-12-23-reporterre>
  - 2026-12-23 Crosscall : un accès possible à des données de clients chez Yotpo <https://fuitesinfos.fr/article/2026-12-23-crosscall>
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 8 unseen in-window item(s)
  - 2026-12-23 Des centaines de fuites de données en 2026, annus horribilis de la cybersécurité <https://next.ink/275357/des-centaines-de-fuites-de-donnees-en-2026-annus-horribilis-de-la-cybersecurite/>
  - 2026-12-23 Les vrais experts de Grammarly obtiennent réparation pour leurs doubles IA <https://next.ink/275453/les-vrais-experts-de-grammarly-obtiennent-reparation-pour-leurs-doubles-ia/>
  - 2026-12-23 Le Portugal passe en « mode alerte » face aux cyberattaques et pointe l’IA du doigt <https://next.ink/275365/le-portugal-passe-en-mode-alerte-face-aux-cyberattaques-et-pointe-lia-du-doigt/>
  - 2026-12-23 ☕️ Le rachat de Hugging Face sera examiné par Bruxelles à la demande de NVIDIA <https://next.ink/brief-article/le-rachat-de-hugging-face-sera-examine-par-bruxelles-a-la-demande-de-nvidia/>
  - 2026-12-23 Mistral 5 Nano pour coder : notre comparatif maison face à Opus 5.5 et GPT-6.1 Terra <https://next.ink/275296/mistral-5-nano-pour-coder-notre-comparatif-maison-face-a-opus-5-5-et-gpt-6-1-terra/>
  - 2026-12-23 L’Allemagne adopte la conservation des adresses IP pendant trois mois <https://next.ink/274855/lallemagne-adopte-la-conservation-des-adresses-ip-pendant-trois-mois/>
  - 2026-12-23 ☕️ GPT-Ada, le nouveau modèle IA d’OpenAI très VIP <https://next.ink/brief-article/gpt-ada-le-nouveau-modele-ia-dopenai-tres-vip/>
  - 2026-12-23 Meta aurait partagé 90 To de livres piratés sur BitTorrent <https://next.ink/275292/meta-aurait-partage-90-to-de-livres-pirates-sur-bittorrent/>
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-23 ScanFellow DS130 Dokumentenscanner unter Linux – Teil 4 <https://borncity.com/blog/2026/12/24/scanfellow-ds130-dokumentenscanner-unter-linux-teil-4/>
  - 2026-12-23 Node.js: Proof of Concept (PoC) für CVE-2026-143945 aufgetaucht <https://borncity.com/blog/2026/12/24/node-js-microsoft-beobachtet-angriffe-auf-cve-2026-143945/>
  - 2026-12-23 Sicherheits-News – Sammelbeitrag zum 23.12.2026 (Toom, Digicert, M365 etc.) <https://borncity.com/blog/2026/12/23/sicherheits-news-sammelbeitrag-zum-23-12-2026-toom-digicert-m365-etc/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/ --match /[0-9]{6,}/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  LIVE CANTONE 12 ore Attacco informatico a NonStopGym: «Potrebbero essere stati sottratti i nomi dei clienti» <https://www.tio.ch/ticino/attualita/1970251/attacco-informatico-a-nonstopgym-potrebbero-essere-stati-sottratti-i-nomi-dei-clienti>
  -  LIVE SVIZZERA 15 ore Hacker contro Visilab: rubati i dati dei clienti <https://www.tio.ch/svizzera/cronaca/1970224/visilab-clienti-dati-essere-potrebbero>
notes … topic tags and section pages that the probe printed as new items. The recipe now keeps article paths only (`--match /[0-9]{6,}/`, a seven-digit article id), undated, compared with the last fire read.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 23 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-23 Cyberattaques: Genève ferme des sites web durant les fêtes <https://www.tdg.ch/cyberattaques-geneve-ferme-des-sites-web-durant-les-fetes-746769179170>
  - 2026-12-23 TPG: un incident informatique perturbe l’achat d’abonnements <https://www.tdg.ch/tpg-un-incident-informatique-perturbe-lachat-dabonnements-561527502411>
  - 2026-12-23 National League: Genève gagne aux tirs au but face à Kloten <https://www.tdg.ch/national-league-suivez-la-rencontre-entre-le-gshc-et-kloten-560197454638>
  - 2026-12-23 Clint Eastwood: le dessin du jour de la Tribune de Genève <https://www.tdg.ch/clint-eastwood-le-dessin-du-jour-de-la-tribune-de-geneve-904134742765>
  - 2026-12-23 Noël au Quai: des employés dénoncent des abus <https://www.tdg.ch/noel-au-quai-des-employes-denoncent-des-abus-436915348213>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-23 Infrastructure IA : Corbenic AI lance Galahad pour accélérer le cache <https://www.lemagit.fr/actualites/366656027/Infrastructure-IA-Corbenic-AI-lance-Galahad-pour-accelerer-le-cache>
  - 2026-12-23 Le Ivanti Cloud ITSM reste à l'arrêt après un incident de sécurite <https://www.lemagit.fr/actualites/366656213/Le-Ivanti-Cloud-ITSM-reste-a-larret-apres-un-incident-de-securite>
  - 2026-12-23 Comment Back Market analyse l’empreinte environnementale de l’IA <https://www.lemagit.fr/etude/Comment-Back-Market-estime-lempreinte-environnementale-de-lIA>
  - 2026-12-23 OUTSCALE sur la marketplace AWS : les points de vigilance juridique pour les DSI <https://www.lemagit.fr/conseil/OUTSCALE-sur-la-marketplace-AWS-les-points-de-vigilance-juridique-pour-les-DSI>
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 48 unseen in-window item(s) · the feed reaches back only to 2026-12-23T10:16Z: read the listing for what the source published between the lookback start and then · the 32 with a security word in the title lead, newest first within each group
  - 2026-12-24 Cyberattaque Basware : ce que doivent vérifier les entreprises clientes au 24 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-basware-plateforme-facturation-que-faire/>
  - 2026-12-24 Fuite de données SKEMA Business School via Eudonet : ce que doivent vérifier les écoles au 23 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-skema-business-school-eudonet-netanswer-que-faire/>
  - 2026-12-24 Cyberattaque Eudonet : ce que doivent vérifier les organisations clientes au 23 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-eudonet-netanswer-organisations-clientes-que-faire/>
  - 2026-12-23 Fuite de données Reporterre : coordonnées de donateurs exposées et site hors ligne, ce que doivent retenir les médias et associations au 23 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-reporterre-donateurs-site-hors-ligne-que-faire-2/>
  - 2026-12-23 Fuite de données Manucurist via Yotpo : historiques d’achat exposés, ce que doivent vérifier les boutiques clientes au 23 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-manucurist-yotpo-historiques-achats-que-faire-2/>
  - 2026-12-23 Fuite de données Convention Gymnique de Lyon via MonClub : ce que doivent vérifier les associations sportives clientes, au 23 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-convention-gymnique-lyon-monclub-associations-que-faire-2/>
  - 2026-12-23 Fuite de données Reporterre : coordonnées de donateurs exposées et site hors ligne, ce que doivent retenir les médias et associations au 23 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-reporterre-donateurs-site-hors-ligne-que-faire/>
  - 2026-12-23 Fuite de données Manucurist via Yotpo : historiques d’achat exposés, ce que doivent vérifier les boutiques clientes au 23 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-manucurist-yotpo-historiques-achats-que-faire/>
  - 2026-12-23 Fuite de données Heymondo : numéros de passeport et pièces d’identité exposés, ce que doivent vérifier les entreprises clientes au 23 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-heymondo-passeports-pieces-identite-que-faire-2/>
  - 2026-12-23 Fuite de données Convention Gymnique de Lyon via MonClub : ce que doivent vérifier les associations sportives clientes, au 23 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-convention-gymnique-lyon-monclub-associations-que-faire/>
  - 2026-12-23 Fuite de données CNSMD de Lyon revendiquée : ce que doivent vérifier les établissements partenaires, au 23 décembre 2026 <https://www.dpo-partage.fr/revendication-fuite-donnees-cnsmd-lyon-candidats-que-verifier-2/>
  - 2026-12-23 Fuite de données MGEN : ce que doivent vérifier les employeurs publics et partenaires face au signalement, au 23 décembre 2026 <https://www.dpo-partage.fr/signalement-fuite-donnees-mgen-adherents-que-verifier-2/>
  - … 36 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …Added 2026-12-06T0355Z-intel: French data-protection practitioners' write-ups that link a victim's own channels and say what the notice leaves unpublished and what a customer does first; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## linformatique-org — Linformatique.org [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.linformatique.org · feed https://www.linformatique.org/feed/
probe: new, 71 unseen in-window item(s) · the 15 with a security word in the title lead, newest first within each group
  - 2026-12-23 Des pirates injectent un voleur de mots de passe sur Vimm’s Lair <https://www.linformatique.org/vimms-lair-piratage-roms-remplacees-malware-mopsstealer-windows/>
  - 2026-12-23 Un suspect de 19 ans arrêté à Tours après le piratage de la CCIJP <https://www.linformatique.org/piratage-ccijp-carte-presse-156839-comptes-arrestation-tours/>
  - 2026-12-23 Tesla livre un premier Cybercab privé sous surveillance fédérale <https://www.linformatique.org/tesla-cybercab-premiere-livraison-particulier-austin-enquete-nhtsa/>
  - 2026-12-23 Une faille DNSSEC permettait de forger des réponses authentifiées <https://www.linformatique.org/faille-dnssec-bind-unbound-powerdns-empoisonnement-cache/>
  - 2026-12-23 Exploiter les SMS d’un numéro recyclé expose à trois ans de prison <https://www.linformatique.org/numero-telephone-recycle-sms-ancien-titulaire-code-penal-prison/>
  - 2026-12-23 Fidelity International confirme un vol de données clients <https://www.linformatique.org/fidelity-international-cyberattaque-vol-donnees-clients-royaume-uni/>
  - 2026-12-23 Visilab, McOptic et Linsenmax subissent une cyberattaque en Suisse <https://www.linformatique.org/visilab-mcoptic-linsenmax-cyberattaque-donnees-sante-suisse/>
  - 2026-12-23 Garder du cash et des numéros sur papier face aux cyberattaques <https://www.linformatique.org/cyberattaques-kit-urgence-cash-conserves-numeros-papier/>
  - 2026-12-23 Comparer Bitwarden à KeePassXC, Proton Pass, 1Password et Dashlane <https://www.linformatique.org/comparer-bitwarden-keepassxc-proton-pass-1password-dashlane/> [covered? 1password → 2026-11-26/1password-employee-github-account-backend-compromise (publisher not cited, dated after its last update)]
  - 2026-12-23 Fuites de données en Belgique, un record de plus de 2 500 dossiers <https://www.linformatique.org/belgique-fuites-donnees-record-2500-signalements-apd/>
  - 2026-12-23 Xerox bondit de 42 % sur un boom du papier face aux cyberattaques IA <https://www.linformatique.org/xerox-action-hausse-42-pour-cent-papier-cyberattaques-ia/> [covered? xerox → 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november (publisher not cited, dated after its last update)]
  - 2026-12-23 Cyberattaque chez Cegid, Qonto et Thémis Banque coupent des accès <https://www.linformatique.org/cegid-cyberattaque-plateformes-crb-csb-qonto-themis-banque/>
  - … 59 more: `python3 tools/plan_sweep.py <run-id> --items linformatique-org`
notes …rough its RSS feed (WordPress, dated items); article pages read with extract. A relay, so leads only: corroborate from the victim notice or A/B journalism. Promote to active after 3 contributing runs.

## bluewin-ch-schweiz — blue News (bluewin.ch), Schweiz section, Keystone-SDA wire text [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.bluewin.ch/de/news/schweiz/
notes …e section page is a navigation shell and the host serves no RSS (the usual feed paths answer 404), so discovery is through `news-search --country CH --resolve`. Wire text, so reliability B (agency copy of first-hand statements). | 2026-12-21 (2026-12-21T0355Z-intel): promoted candidate to active, cited by published entries from 5 distinct runs (latest 2026-12-18T0355Z-intel; sources.promotion_due)

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour story the neighbour public-sector list below lacks (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
70 article(s) an earlier fire's agents already saw are left out.
2026-12-24 00:28Z | Nau.ch | nau.ch | de | Interdiscount offenbar ebenfalls Opfer von Hackerangriff → https://www.nau.ch/news/wirtschaft/interdiscount-offenbar-ebenfalls-opfer-von-hackerangriff-67219094
2026-12-23 20:49Z | Watson | watson.ch | de | Interdiscount offenbar ebenfalls Opfer von Hackerangriff → https://www.watson.ch/wirtschaft/schweiz/984206371-cyberangriffe-auf-die-schweiz-interdiscount-offenbar-opfer-von-angriff
2026-12-23 18:28Z | SWI swissinfo.ch | swissinfo.ch | de | Datendiebstahl bei der Sanatorium Kilchberg AG → https://www.swissinfo.ch/ger/datendiebstahl-bei-der-sanatorium-kilchberg-ag/92590789
2026-12-23 17:54Z | imTicker | imticker.ch | de | IKEA-Datenleck betrifft 723’000 Kunden in der Schweiz → https://imticker.ch/ikea-datenleck-betrifft-723000-kunden-in-der-schweiz/
2026-12-23 17:51Z | Ticinonews | ticinonews.ch | it | Interdiscount vittima di un attacco informatico
2026-12-23 17:43Z | Corriere del Ticino | cdt.ch | it | Interdiscount vittima di un attacco informatico, sottratti i dati degli ordini
2026-12-23 17:35Z | Watson | watson.ch | fr | Une filiale de la Coop visée par une cyberattaque → https://www.watson.ch/fr/suisse/technologie/776587488-interdiscount-a-ete-vise-par-une-cyberattaque
2026-12-23 17:28Z | Le Temps | letemps.ch | fr | Avant les Fêtes, la Suisse se place en alerte maximale face aux cyberattaques → https://www.letemps.ch/cyber/cybersecurite/avant-les-fetes-redoutant-le-pire-la-suisse-se-place-en-alerte-maximale-face-aux-cyberattaques
2026-12-23 17:04Z | 24 Heures | 24heures.ch | fr | NonStop Gym victime à son tour d’un vol de données → https://www.24heures.ch/nonstop-gym-la-chaine-victime-dune-cyberattaque-512457932654
2026-12-23 17:02Z | Plattform J | plattformj.ch | de | Cyberangriffe auf Banken - Wie viel Bargeld gehört in den Notvorrat?
2026-12-23 16:51Z | Nau.ch | nau.ch | de | Adecco untersucht möglichen Cyberangriff → https://www.nau.ch/news/wirtschaft/adecco-untersucht-moglichen-cyberangriff-67218925
2026-12-23 16:17Z | SRF | srf.ch | de | Hackerangriff blockiert Fischereipatente in mehreren Kantonen → https://www.srf.ch/news/schweiz/auswirkung-hackerangriff-umsatzeinbussen-keine-fischereipatente-wegen-hackerangriff
2026-12-23 16:00Z | SWI swissinfo.ch | swissinfo.ch | it | Adecco forse nel mirino di attacco: hacker rivendicano furto dati → https://www.swissinfo.ch/ita/adecco-forse-nel-mirino-di-attacco%3a-hacker-rivendicano-furto-dati/92590390
2026-12-23 15:37Z | Tribune de Genève | tdg.ch | fr | Pourquoi Genève coupe une partie de ses services en ligne jusqu'au 4 janvier (not among the 40 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-23 15:32Z | Ticinonline | tio.ch | it | Attacco informatico a NonStopGym: «Potrebbero essere stati sottratti i nomi dei clienti» → https://www.tio.ch/ticino/attualita/1970251/attacco-informatico-a-nonstopgym-potrebbero-essere-stati-sottratti-i-nomi-dei-clienti
2026-12-23 15:30Z | Watson | watson.ch | fr | Adecco aurait été victime d'une cyberattaque → https://www.watson.ch/fr/suisse/technologie/104370457-adecco-aurait-ete-victime-d-une-cyberattaque
2026-12-23 14:43Z | Corriere del Ticino | cdt.ch | it | Possibile attacco informatico ad Adecco: hacker rivendicano il furto di dati
2026-12-23 14:41Z | Finanzen.ch | finanzen.ch | de | Adecco-Aktie unbeeindruckt: Personalvermittler prüft möglichen Cyberangriff → https://www.finanzen.ch/nachrichten/aktien/adecco-aktie-unbeeindruckt-personalvermittler-prueft-moeglichen-cyberangriff-1036851649
2026-12-23 14:26Z | Blick | blick.ch | fr | Visilab: des données clients exposées après un piratage (not among the 463 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-23 14:24Z | Blick | blick.ch | fr | Cyberattaques: Genève ferme des services en ligne pour les Fêtes → https://www.blick.ch/fr/suisse/romande/cyberattaques-geneve-ferme-des-services-en-ligne-pour-les-fetes/g0nkev4
2026-12-23 14:20Z | finanzen.ch | finanzen.ch | de | Adecco untersucht möglichen Cyberangriff → https://www.finanzen.ch/nachrichten/aktien/adecco-aktie-unbeeindruckt-personalvermittler-prueft-moeglichen-cyberangriff-1036851649
2026-12-23 14:20Z | Cash | cash.ch | de | Adecco untersucht möglichen Cyberangriff → https://www.cash.ch/news/top-news/adecco-untersucht-moglichen-cyberangriff-994736
2026-12-23 14:12Z | The Cryptonomist | cryptonomist.ch | it | Attacco hacker a Fidelity: dati personali esposti, investimenti al sicuro
2026-12-23 14:07Z | zentralplus | zentralplus.ch | de | Cyberangriff auf Visilab → https://www.zentralplus.ch/news/cyberangriff-auf-visilab-2920772/
2026-12-23 14:06Z | blue News | bluewin.ch | it | Ecco quanto denaro contante dovresti tenere a casa nel caso ci sia un attacco hacker alla tua banca → https://www.bluewin.ch/it/attualita/svizzera/il-governo-federale-consiglia-di-tenere-una-riserva-in-caso-di-attacchi-hacker-ecco-quanto-contante-dovresti-tenere-a-casa-li.3726681
2026-12-23 14:02Z | Rhône FM | rhonefm.ch | fr | Genève renforce sa lutte contre les cyberattaques durant les fêtes
2026-12-23 14:01Z | JVMag | jvmag.ch | fr | Cyberattaques en Suisse, que se passe-t-il ? L'’IA accélère vraiment la menace ? Faut-il paniquer → https://jvmag.ch/2026/12/23/cyberattaques-en-suisse-que-se-passe-t-il-lia-accelere-vraiment-la-menace-faut-il-paniquer/
2026-12-23 13:46Z | 24 Heures | 24heures.ch | fr | Des données de clients de Visilab tombent aux mains de pirates (not among the 175 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-23 13:43Z | Le Temps | letemps.ch | de | Visilab Opfer eines Cyberangriffs: Persönliche Kundendaten offengelegt → https://www.letemps.ch/de/cyber/visilab-opfer-eines-cyberangriffs-personliche-kundendaten-offengelegt
2026-12-23 13:19Z | Le Nouvelliste | lenouvelliste.ch | fr | Les remontées mécaniques de Zermatt à leur tour victimes d’une cyberattaque → https://www.lenouvelliste.ch/valais/haut-valais/zermatt/les-remontees-mecaniques-de-zermatt-a-leur-tour-victimes-dune-cyberattaque-1526677
2026-12-23 12:26Z | Watson | watson.ch | fr | Visilab victime d'une cyberattaque → https://www.watson.ch/fr/suisse/intelligence-artificielle/795789471-visilab-victime-d-une-cyberattaque
2026-12-23 12:11Z | blue News | bluewin.ch | fr | Des données clients, parfois de santé, ont été exposées par des pirates → https://www.bluewin.ch/fr/infos/economie/visilab-victime-d-une-cyberattaque-li.3726604
2026-12-23 12:00Z | RFJ | rfj.ch | fr | Face aux cyberattaques, réserves de liquide recommandées
2026-12-23 11:45Z | Watson | watson.ch | de | Cyberangriff auf Visilab: Möglicherweise Gesundheitsdaten gestohlen (not among the 424 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-23 11:33Z | Nau.ch | nau.ch | de | Optikerkette Visilab ist Opfer eines Cyberangriffs → https://www.nau.ch/news/wirtschaft/visilab-opfer-eines-cyberangriffs-67218827
2026-12-23 11:16Z | Tribune de Genève | tdg.ch | fr | Après le piratage, la boutique en ligne des TPG restera fermée jusqu’au 25 janvier → https://www.tdg.ch/tpg-la-boutique-en-ligne-restera-fermee-jusquau-25-janvier-504718080347
2026-12-23 10:59Z | Nau.ch | nau.ch | de | Die Bergbahnen Zermatt sind gehackt worden → https://www.nau.ch/news/schweiz/bergbahnen-zermatt-sind-gehackt-worden-67218817
2026-12-23 10:01Z | Corriere del Ticino | cdt.ch | it | Attacchi ransomware: nel mirino anche una società ticinese
2026-12-23 09:34Z | Nau.ch | nau.ch | de | Basel: Cyberangriff – 54'000 Datensätze entwendet → https://www.nau.ch/ort/basel/basel-cyberangriff-54000-datensatze-entwendet-67218774
2026-12-23 09:14Z | bz Basel | bzbasel.ch | de | Axpo meldet Datendiebstahl nach Cyberangriff
2026-12-23 09:14Z | www.bote.ch | bote.ch | de | Hacker-Angriff bei Axpo: Kunden- und Mitarbeiterdaten gestohlen → https://www.bote.ch/nachrichten/schweizundwelt/axpo-meldet-datendiebstahl-nach-cyberangriff-art-1738646
2026-12-23 09:14Z | toggenburgertagblatt.ch | toggenburgertagblatt.ch | de | Axpo meldet Datendiebstahl nach Cyberangriff
2026-12-23 09:14Z | Oltner Tagblatt | oltnertagblatt.ch | de | Axpo meldet Datendiebstahl nach Cyberangriff
2026-12-23 08:29Z | Aargauer Politik | aargauerpolitik.ch | de | Nach Cyber-Angriff auf Axpo: Kundendaten in Polen und Daten von Mitarbeitenden der Axpo Gruppe gestohlen -"Energieversorgung bleibt unbeeinträchtigt" → https://www.aargauerpolitik.ch/nach-cyber-angriff-auf-axpo-kundendaten-in-polen-und-daten-von-mitarbeitenden-der-axpo-gruppe-gestohlen-energieversorgung-bleibt-unbeeintrachtigt/
2026-12-24 03:33Z | FrenchBreaches | frenchbreaches.com | fr | Detego Global : un fournisseur de la police et du renseignement, partenaire de ChapsVision, visé par des pirates → https://frenchbreaches.com/blog/detego-global-piratage-chapsvision-police-renseignement-france

## Neighbour public-sector sweep (run by the planner: Google News DE, AT, FR, IT editions, the window only)
Incident headlines naming a municipality, a regional government, a university, a hospital or a public-sector IT supplier in a neighbour country, newest first. Such a victim shows a pattern the constituency shares (a supplier serving many authorities, a university portal), so weigh each against PD-11 before you drill it, and claim it first. A line marked `[covered? …]` names an in-window entry.
69 article(s) an earlier fire's agents already saw are left out.
25 headline(s) naming no cyber incident in the title, or from a home-country outlet the press sweep above lists, are left out.
2026-12-24 02:54Z | FrenchBreaches | frenchbreaches.com | FR | Eudonet : cyberattaque signalée chez le prestataire de SKEMA → https://frenchbreaches.com/alertes/skema-alumni-cyberattaque-eudonet-netanswer-fuite-donnees-my0yw6y7f8h15t6z3sj
2026-12-23 23:22Z | DIE ZEIT | zeit.de | AT | Frankreich: Verdächtiger nach Hackerangriff in Frankreich festgenommen
2026-12-23 22:30Z | Cyberattaque.org | cyberattaque.org | FR | SKEMA Business School : les données des diplômés menacées par une cyberattaque → https://www.cyberattaque.org/skema-business-school-les-donnees-des-diplomes-menacees-par-une-cyberattaque/
2026-12-23 22:28Z | Cyberattaque.org | cyberattaque.org | FR | Cyberattaque chez Eudonet : les annuaires des grandes écoles ciblés → https://www.cyberattaque.org/cyberattaque-chez-eudonet-les-annuaires-des-grandes-ecoles-cibles/
2026-12-23 21:47Z | Fuites Infos | fuitesinfos.fr | FR | Isoskèle : vol de données chez l'entreprise de data marketing du groupe La Poste → https://fuitesinfos.fr/article/2026-12-22-isoskele
2026-12-23 21:19Z | Der Standard | derstandard.at | DE | Cyberangriff auf IT-Dienstleister der Uni Wien → https://www.derstandard.at/story/3000000355836/cyberangriff-auf-it-dienstleister-der-uni-wien
2026-12-23 20:37Z | njuuz | njuuz.de | DE | Cyberangriffe befürchtet – Stadt schränkt digitale Dienste über die Feiertage ein
2026-12-23 19:36Z | FrenchBreaches | frenchbreaches.com | FR | Manucurist : fuite de données clients après le piratage de Yotpo → https://frenchbreaches.com/alertes/emma-matelas-cyberattaque-fuite-donnees-yotpo-my0exz0yfg9f71rxpec
2026-12-23 19:19Z | Netz Trends | netz-trends.de | DE | Cyberangriff bei Intersport: Club-Mitglieder kommen nicht an ihre Punkte
2026-12-23 18:57Z | FrenchBreaches | frenchbreaches.com | FR | Lyon : un club de gymnastique victime du piratage de MonClub (not among the 54 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-23 18:27Z | NetCost & Security | netcost-security.fr | FR | Peur des cyberattaques la ruée vers l argent provoque une pénurie de billets au Canada → https://www.netcost-security.fr/actualites/278385/peur-des-cyberattaques-la-ruee-vers-l-argent-provoque-une-penurie-de-billets-au-canada/
2026-12-23 18:08Z | FrenchBreaches | frenchbreaches.com | FR | Piratage d'Extenso : les données des automobilistes exposées (not among the 54 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-23 17:55Z | Cyberattaque.org | cyberattaque.org | FR | Une filiale de Flowbird piratée : les automobilistes de plusieurs villes touchés → https://www.cyberattaque.org/extenso-filiale-flowbird-piratee-les-automobilistes-de-plusieurs-villes-touches/
2026-12-23 17:35Z | FrenchBreaches | frenchbreaches.com | FR | Versailles : fuite de données après le piratage d'Extenso → https://frenchbreaches.com/alertes/emma-matelas-cyberattaque-fuite-donnees-yotpo-my0exz0yfg9f71rxpec
2026-12-23 17:32Z | FrenchBreaches | frenchbreaches.com | FR | Emma Matelas victime d'une fuite de données clients → https://frenchbreaches.com/alertes/emma-matelas-cyberattaque-fuite-donnees-yotpo-my0exz0yfg9f71rxpec
2026-12-23 17:18Z | Midi Libre | midilibre.fr | FR | Cyberattaque contre la Commission de la carte de presse : un jeune homme de 19 ans arrêté après la diffusion de données personnelles → https://www.midilibre.fr/2026/12/23/cyberattaque-contre-la-commission-de-la-carte-de-presse-un-jeune-homme-de-19-ans-arrete-apres-la-diffusion-de-donnees-personnelles-13717865.php
2026-12-23 16:44Z | salzburg24 | salzburg24.at | AT | Cyberangriff auf Kelag: Bis zu 240.000 Kundendaten und auch Bankdaten abgegriffen → https://www.salzburg24.at/news/oesterreich/cyberangriff-auf-kelag-bis-zu-240000-kundendaten-und-auch-bankdaten-abgegriffen-art-348841
2026-12-23 16:37Z | 7sur7.be | 7sur7.be | FR | Voici combien de cash vous devrez avoir si une cyberattaque rend votre compte bancaire indisponible → https://www.7sur7.be/belgique/voici-combien-de-cash-vous-devrez-avoir-si-une-cyberattaque-rend-votre-compte-bancaire-indisponible~a9abcde5/
2026-12-23 16:37Z | FrenchBreaches | frenchbreaches.com | FR | Tourisme Bretagne victime d'une fuite de données personnelles → https://frenchbreaches.com/blog/steelseries-cyberattaque-fuite-donnees-clients-yotpo
2026-12-23 16:32Z | DiePresse.com | diepresse.com | AT | Cyberangriff auf Kelag: Daten von bis zu 240.000 Kunden betroffen → https://www.diepresse.com/41576586/cyberangriff-auf-kelag-daten-von-bis-zu-240000-kunden-betroffen

# Victim channels behind covered incidents — 6 changed of 20 watched (0 seeded, 2 unreadable, 10 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://status.clickdimensions.com/
entries 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · +55/−0 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + **Update**- This is an update to our previous notice. We are continuing to proactively keep our applications offline while we continue to investigate unusual activity involving the credentials ClickDimensions uses to con
  + If you find anything you do not recognise, remove it. Activity logs are kept for a limited period, so we recommend exporting them now. This list reflects what we know at this time and may be updated. Not finding these sp
  + We are also proactively removing your Click Service User's CRM access permissions as an additional security precaution. These permissions will need to be restored once services are back online.
  + As our investigation has progressed, we have identified that the credentials involved may extend beyond your Dynamics connection to include credentials for connectors you have set up in ClickDimensions. We are therefore 
  + 1\. Dynamics connection (if you have not already done so)
  + Dynamics 365 Online customers: please rotate the client secret for your ClickDimensions application registration in Microsoft Entra ID, including deleting the existing secret.
  + Dynamics CRM On-Premises customers: please change the service account password used by your ClickDimensions application.
  + 2\. Connectors
  + … 47 more added lines (read the cached page)

## https://www.dickerdata.com.au/blog/check-your-microsoft-tenancy
entries 2026-12-23/dicker-data-temporary-access-passes-delegated-admin · +3/−3 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + date_modified: "2026-12-23" # JSON-LD dateModified
  + [Business Update](https://www.dickerdata.com.au/blog/topic/business-update)
  + [Key Updates to GDAP and Azure Permissions Following the Recent Security Incident](https://www.dickerdata.com.au/blog/key-updates-to-gdap-and-azure-permissions)

## https://www.dickerdata.com.au/blog/cyber-security-incident-update
entries 2026-12-23/dicker-data-temporary-access-passes-delegated-admin · +6/−4 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + date_modified: "2026-12-23" # JSON-LD dateModified
  + [Business Update](https://www.dickerdata.com.au/blog/topic/business-update)
  + [Key Updates to GDAP and Azure Permissions Following the Recent Security Incident](https://www.dickerdata.com.au/blog/key-updates-to-gdap-and-azure-permissions)
  + [Dicker Data & Sektor: Building the Next Chapter of Growth Together](https://www.dickerdata.com.au/blog/dicker-data-sektor-building-the-next-chapter-of-growth-together)
  + [Dicker Data Agrees to Acquire Sektor Group](https://www.dickerdata.com.au/blog/dicker-data-agrees-to-acquire-sektor-group)
  + ### Dicker Data Agrees to Acquire Sektor Group

## https://status.ivanticloud.com/incidents/7s1snlgcr914
entries 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · +25/−5 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + <meta name="issued" content="1798084624">
  + <form id="subscribe-form-email" action="/subscriptions/new-email" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="GpkS0LkWxy8qBIUuTZQ-AYhsPTN8KRWVTT_-eWGLJO9B
  + <form id="subscribe-form-sms" action="/subscriptions/new-sms" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="Cez4AJzaNdiDDIQiGhpTL2a0fyHH3PDbV3bRiBVcVP1SFBTD
  + <form id="subscribe-form-webhook" action="/subscriptions/webhook.json" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="uq8jk5p31KxUaquYRKNlTq_8LqZ5yebUI_oj8dL
  + Posted <span class="ago" data-datetime-unix="1798074525000"></span>Dec <var data-var='date'>24</var>, <var data-var='year'>2026</var> - <var data-var='time'>01:08</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798070367000"></span>Dec <var data-var='date'>23</var>, <var data-var='year'>2026</var> - <var data-var='time'>23:59</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798067251000"></span>Dec <var data-var='date'>23</var>, <var data-var='year'>2026</var> - <var data-var='time'>23:07</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798063319000"></span>Dec <var data-var='date'>23</var>, <var data-var='year'>2026</var> - <var data-var='time'>22:01</var> UTC
  + … 17 more added lines (read the cached page)

## https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/zerobytes-a-l-origine-du-vol-de-donnees-du-fisc-revendique-un-piratage-de-donnees-visant-l-education-nationale-fin-juillet_8152235.html
entries 2026-08-15/france-dgfip-tax-authority-credential-intrusion · +0/−6 lines since 2026-12-20T0355Z-intel (2026-12-20)

## https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten
entries 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · +1/−1 lines since 2026-12-23T0355Z-intel (2026-12-23)
  + ## Stand: 23.12.2026

Unreadable this fire (open one by hand only when its incident is still developing): https://infomaniakstatus.com/fr/l1jPWM4PEW (396 characters); https://www.abacus.ch/cyberangriff (396 characters)

Re-rendered (re-seeded, not compared): https://www.publica.ch/de/dokumente/cybervorfall-erkenntnisse-zum-datenabfluss (2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow); https://www.publica.ch/de/dokumente/newsletter-22102026-cyberangriff-was-wir-wissen-und-was-nicht (2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow)

Home-region incident entries of the last 72 h that cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting (btee awhm developer hosting intrusion; primary frenchbreaches.com)
- 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application (vaudoise assurances cyberattack; primary www.bluewin.ch)

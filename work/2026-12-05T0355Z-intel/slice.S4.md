# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, dwell time and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame incidents around the transferable lesson, never the victim's name. Shape: disclosures and regulator records first, breach journalism for discovery (`news-search` for regional press, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 17 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 10 unseen in-window item(s)
  - 2026-12-04 G.SKILL website hacked to distribute malware in software downloads <https://www.bleepingcomputer.com/news/security/gskill-website-hacked-to-distribute-malware-in-software-downloads/>
  - 2026-12-04 Critical JetBrains TeamCity flaw exploited to hijack build agents <https://www.bleepingcomputer.com/news/security/critical-jetbrains-teamcity-flaw-exploited-to-hijack-build-agents/>
  - 2026-12-04 Google Chrome to block ECDSA P-256 CA certs amid cryptography warnings <https://www.bleepingcomputer.com/news/security/google-chrome-to-block-ecdsa-p-256-ca-certs-amid-cryptography-warnings/>
  - 2026-12-04 Vibe hacking: AI lowers the bar for tinkerers and attackers <https://www.bleepingcomputer.com/news/security/vibe-hacking-ai-lowers-the-bar-for-tinkerers-and-attackers/>
  - 2026-12-04 Hackers use 820 YouTube videos to spread Roblox-themed malware <https://www.bleepingcomputer.com/news/security/hackers-use-820-youtube-videos-to-spread-roblox-themed-malware/>
  - 2026-12-04 OpenEMR healthcare software bugs exploited for credential theft <https://www.bleepingcomputer.com/news/security/openemr-healthcare-software-bugs-exploited-for-credential-theft/>
  - 2026-12-04 Hackers now exploiting critical Veeam flaws patched in August <https://www.bleepingcomputer.com/news/security/hackers-now-exploiting-critical-veeam-flaws-patched-in-august/>
  - 2026-12-04 Meta faces massive EU fine over Facebook, Instagram scam ads <https://www.bleepingcomputer.com/news/security/meta-faces-massive-eu-fine-over-facebook-instagram-scam-ads/>
  - 2026-12-04 Woolworths discloses data breach affecting up to 14 million Australians <https://www.bleepingcomputer.com/news/security/woolworths-discloses-data-breach-affecting-14-million-australians/>
  - 2026-12-04 Hackers exploit new Acronis Backup vulnerability in the wild <https://www.bleepingcomputer.com/news/security/acronis-warns-of-new-backup-plugin-flaw-exploited-in-attacks/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cnil-fr — CNIL France [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.cnil.fr/fr/actualites · feed https://www.cnil.fr/rss · recipe `url --direct https://www.cnil.fr/fr/actualites`
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Journée RGPD à Poitiers : des échanges au cœur des enjeux numériques <https://www.cnil.fr/fr/retour-journee-rgpd-poitiers>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-04 G.Skill’s official download pages link to malware-laced Windows installers <https://cyberinsider.com/g-skills-download-pages-malware-windows-installers/>
  - 2026-12-04 Brave quadruples its free email alias limit to 20 <https://cyberinsider.com/brave-email-alias-limit-increase/>
  - 2026-12-04 Mozilla says it’s speeding up Firefox’s post-quantum rollout <https://cyberinsider.com/firefox-post-quantum-cryptography-transition/>
  - 2026-12-04 Woolworths breach hits customer database holding 14 million records <https://cyberinsider.com/woolworths-data-breach-14-million-customer-records/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 10 unseen in-window item(s)
  - 2026-12-05 DOJ Moves to Weaken Journalists’ Protections <https://databreaches.net/2026/12/04/doj-moves-to-weaken-journalists-protections/>
  - 2026-12-04 ZA: Regulator Orders SASSA to Destroy 7.15 Million Records <https://databreaches.net/2026/12/04/za-regulator-orders-sassa-to-destroy-7-15-million-records/>
  - 2026-12-04 Attackers exploit OpenEMR vulnerabilities that CISA KEV doesn’t even mention? <https://databreaches.net/2026/12/04/attackers-exploit-openemr-vulnerabilities-that-cisa-kev-doesnt-even-mention/>
  - 2026-12-04 Privacy Commissioner of Canada receives commitment from Meta to improve how it addresses Canadians’ concerns related to hacked or disabled accounts <https://databreaches.net/2026/12/04/privacy-commissioner-of-canada-receives-commitment-from-meta-to-improve-how-it-addresses-canadians-concerns-related-to-hacked-or-disabled-accounts/>
  - 2026-12-04 US banks are sharing Social Security numbers with advertising giants Reddit and X <https://databreaches.net/2026/12/04/us-banks-are-sharing-social-security-numbers-with-advertising-giants-reddit-and-x/>
  - 2026-12-04 PowerSchool Breach Puts Subcontractor Security in Focus <https://databreaches.net/2026/12/04/powerschool-breach-puts-subcontractor-security-in-focus/>
  - 2026-12-04 Iran-linked hackers steal US inmate data across multiple states, send bomb threats to jails <https://databreaches.net/2026/12/04/iran-linked-hackers-steal-us-inmate-data-across-multiple-states-send-bomb-threats-to-jails/>
  - 2026-12-04 DoorDash Says Customer Data Exposed by AI-Enabled Cyberattack <https://databreaches.net/2026/12/04/doordash-says-customer-data-exposed-by-ai-enabled-cyberattack/>
  - 2026-12-04 AU: Monash IVF cyberattack exposes sensitive patient data, risks financial data theft <https://databreaches.net/2026/12/04/au-monash-ivf-cyberattack-exposes-sensitive-patient-data-risks-financial-data-theft/>
  - 2026-12-04 Roche activates security measures after alleged cyber attack <https://databreaches.net/2026/12/04/roche-activates-security-measures-after-alleged-cyber-attack/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ico-uk — UK ICO breach notifications [standard/active, new, lookback 49 h, bridge, rel A]
url https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/ · recipe `sitemap https://ico.org.uk/sitemap/ --prefix https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-04 reddit withdraws appeal and accepts 1447m fine for childrens privacy failures <https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/12/reddit-withdraws-appeal-and-accepts-1447m-fine-for-childrens-privacy-failures/>
notes …he blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page). The enforcement list stays a recipe: `fetch_source.py ico-uk enforcement 10`.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`
probe: new, 4 unseen in-window item(s)
  - 2026-12-04 thegentlemen claims Bringhen Group (CH, Not Found) <https://www.ransomware.live/id/QnJpbmdoZW4gR3JvdXBAdGhlZ2VudGxlbWVu>
  - 2026-12-04 thegentlemen claims Markus Knappe Innovative Elektrotechnik (CH, Manufacturing) <https://www.ransomware.live/id/TWFya3VzIEtuYXBwZSBJbm5vdmF0aXZlIEVsZWt0cm90ZWNobmlrQHRoZWdlbnRsZW1lbg==>
  - 2026-12-04 m3rx claims zogg-ag.ch (CH, Agriculture and Food Production) <https://www.ransomware.live/id/em9nZy1hZy5jaEBtM3J4>
  - 2026-12-04 m3rx claims rbmelectricite.ch (CH, Energy & Utilities) <https://www.ransomware.live/id/cmJtZWxlY3RyaWNpdGUuY2hAbTNyeA==>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 11 unseen in-window item(s)
  - 2026-12-04 Infomaniak <https://frenchbreaches.com/alertes/infomaniak-mx9jj4pp8u8nknjb2oj>
  - 2026-12-04 Naolib <https://frenchbreaches.com/alertes/naolib-mx9dvmslafg2zl2ps55>
  - 2026-12-04 Yazio <https://frenchbreaches.com/alertes/yazio-mx9cqbcayoe78u8omtc>
  - 2026-12-04 Gironde Numérique <https://frenchbreaches.com/alertes/gironde-num-rique-mx96up6m8puromdyvqu>
  - 2026-12-04 APF France handicap (via @cteurs+) <https://frenchbreaches.com/alertes/apf-france-handicap-via-cteurs-mx92f1s1hrjqp7764fe>
  - 2026-12-04 Toyota <https://frenchbreaches.com/alertes/toyota-mx90dajzp5v6323ahmi>
  - 2026-12-04 Thule <https://frenchbreaches.com/alertes/thule-mx8zsanqxwhwykaywd>
  - 2026-12-04 FC Nantes <https://frenchbreaches.com/alertes/fc-nantes-mx8zgt0y4m3wezancdk>
  - 2026-12-04 Coupon Network <https://frenchbreaches.com/alertes/coupon-network-mx8z9qbx8btb1cxlfxp>
  - 2026-12-04 Opaline Santé <https://frenchbreaches.com/alertes/opaline-sant-mx8yx3s19cnf9twtca6>
  - 2026-12-04 Néroliane <https://frenchbreaches.com/alertes/n-roliane-mx8ytkirwqltj0ig1er>
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-05 Perplexityへの自律型AIエージェントによる攻撃についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/05/032943>
  - 2026-12-04 App Storeで見つかったスパイウェアUltraMobについてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/04/172241>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-04T11:47Z: read the listing for what the source published between the lookback start and then
  - 2026-12-05 Infomaniak : fuite de données dans les sauvegardes des sites hébergés <https://fuitesinfos.fr/article/2026-12-04-infomaniak>
  - 2026-12-04 Yazio : cyberattaque exposant le poids et le profil de ses utilisateurs <https://fuitesinfos.fr/article/2026-12-02-yazio>
  - 2026-12-04 Naolib : fuite de données après le piratage de l'hébergeur de sa boutique <https://fuitesinfos.fr/article/2026-12-04-naolib>
  - 2026-12-04 Rosedeals (Veepee) : fuite de données chez son partenaire Coupon Network <https://fuitesinfos.fr/article/2026-12-04-rosedeals>
  - 2026-12-04 Néroliane : fuite de données revendiquée visant ses clients <https://fuitesinfos.fr/article/2026-12-04-neroliane>
  - 2026-12-04 Opaline Santé : fuite revendiquée visant 203 562 soignants libéraux <https://fuitesinfos.fr/article/2026-12-04-opaline-sante>
  - 2026-12-04 Gironde Numérique : 55 000 personnes concernées par une fuite de données <https://fuitesinfos.fr/article/2026-12-04-gironde-numerique>
  - 2026-12-04 APF France handicap : fuite revendiquée visant ses contacts et donateurs <https://fuitesinfos.fr/article/2026-12-04-apf-france-handicap>
  - 2026-12-04 Thule : fuite de données touchant ses clients via un prestataire <https://fuitesinfos.fr/article/2026-12-04-thule>
  - 2026-12-04 FC Nantes : fuite de données chez un prestataire de son application <https://fuitesinfos.fr/article/2026-12-04-fc-nantes>
notes …d{4}-\d{2}-\d{2}-[a-z0-9-]+)","name":"([^"]+)" returns about 26 dated items with titles. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 13 unseen in-window item(s) · the 4 with a security word in the title lead, newest first within each group
  - 2026-12-04 ☕️ [MàJ] 4 millions de patients concernés par une fuite de données au CHU de Bordeaux <https://next.ink/brief-article/fuites-de-donnees-au-tour-du-chu-de-bordeaux/>
  - 2026-12-04 Données personnelles : Free met à jour ses conditions relatives à l’entraînement d’IA <https://next.ink/272314/donnees-personnelles-free-met-a-jour-ses-conditions-relatives-a-lentrainement-dia/>
  - 2026-12-04 Kubii et DoorDash victimes de fuites de données <https://next.ink/272319/kubii-et-doordash-victimes-de-fuites-de-donnees/>
  - 2026-12-04 ☕️ Cybersécurité : sept mois après l’annonce, l’État précise la répartition des 200 millions <https://next.ink/brief-article/cybersecurite-sept-mois-apres-lannonce-letat-precise-la-repartition-des-200-millions/>
  - 2026-12-04 Wikipédia lance son opération « Noël sans IA » <https://next.ink/271989/wikipedia-lance-son-operation-noel-sans-ia/>
  - 2026-12-04 Le PDG du CNRS impose sa réorganisation malgré les réticences de certaines communautés <https://next.ink/271511/le-pdg-du-cnrs-impose-sa-reorganisation-malgre-les-reticences-de-certaines-communautes/>
  - 2026-12-04 La France votera en faveur de la conduite assistée de Tesla <https://next.ink/272345/la-france-votera-en-faveur-de-la-conduite-assistee-de-tesla/>
  - 2026-12-04 Bluesky & co : le protocole AT a maintenant ses Spaces privés <https://next.ink/272308/bluesky-co-le-protocole-at-a-maintenant-ses-spaces-prives/>
  - 2026-12-04 Pourquoi Next se dote d’une charte sur l’IA générative <https://next.ink/271836/pourquoi-next-se-dote-dune-charte-sur-lia-generative/>
  - 2026-12-04 Datacenters dans l’espace : le plan de NVIDIA et SpaceX, Google tempère, l’Europe avance <https://next.ink/272141/datacenters-dans-lespace-le-plan-de-nvidia-et-spacex-google-tempere-leurope-avance/>
  - 2026-12-04 Qwen4-35B-A3B : 35 milliards de paramètres et une architecture hybride à poids ouverts <https://next.ink/272175/qwen4-35b-a3b-35-milliards-de-parametres-et-une-architecture-hybride-a-poids-ouverts/>
  - 2026-12-04 Bruxelles reproche à Meta de laisser passer trop de pubs frauduleuses <https://next.ink/272134/bruxelles-reproche-a-meta-de-laisser-passer-trop-de-pubs-frauduleuses/>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items next-ink`
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-04 Erste Hinweise auf Windows 11 27H2 <https://borncity.com/blog/2026/12/05/erste-hinweise-auf-windows-11-27h2/>
  - 2026-12-04 IONOS – 1&1-Phishing nach Ausfall? <https://borncity.com/blog/2026/12/05/ionos-11-phishing-nach-ausfall/>
  - 2026-12-04 Sicherheits-News zum 4.12.2026 <https://borncity.com/blog/2026/12/04/sicherheits-news-zum-4-12-2026/>
  - 2026-12-04 Daten von 225.000 Patienten aus Münchener Sonnen Gesundheitszentrum abgeflossen <https://borncity.com/blog/2026/12/04/daten-von-225-000-patienten-aus-muenchener-sonnen-gesundheitszentrum-abgeflossen/>
  - 2026-12-04 Veeam Agent 13.x: Probleme mit SMTP-Benachrichtigungen <https://borncity.com/blog/2026/12/04/veeam-agent-13-x-probleme-mit-smtp-benachrichtigungen/>
  - 2026-12-04 Autodesk Desktop Connector Sync-Probleme nach Windows 11 Nov. 2026-Update <https://borncity.com/blog/2026/12/04/autodesk-desktop-connector-probleme-nach-windows-11-nov-2026-update/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.cyberdaily.au/security · feed https://www.cyberdaily.au/security?format=feed&type=rss
probe: new, 3 unseen in-window item(s)
  - 2026-12-04 Woolworths discloses data breach, 14m Australians potentially impacted <https://www.cyberdaily.au/security/14539-woolworths-discloses-data-breach-14-million-australians-potentially-impacted>
  - 2026-12-04 Update now! Hackers already targeting critical JetBrains TeamCity vulnerability <https://www.cyberdaily.au/security/14538-update-now-hackers-already-targeting-critical-jetbrains-teamcity-vulnerability>
  - 2026-12-04 Cyber agencies and big tech agree: The time for post-quantum cryptography is now <https://www.cyberdaily.au/security/14537-cyber-agencies-and-big-tech-agree-the-time-for-post-quantum-cryptography-is-now>
notes …record every fire instead of waiting for rotation (13 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## infostealers-hudson-rock — InfoStealers (Hudson Rock threat research) [standard/candidate, new, lookback 97 h, rss, rel B]
url https://www.infostealers.com/ · feed https://www.infostealers.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Fake crypto investigators are using real multimillion-dollar Bitcoin transfers to lure people into a Telegram scam <https://www.infostealers.com/article/fake-crypto-investigators-are-using-real-multimillion-dollar-bitcoin-transfers-to-lure-people-into-a-telegram-scam/>
notes …lymarket/DebugBear script analysis appeared within hours); the direct dated feed https://www.infostealers.com/feed/ returned 8 items in the run. Candidate: promote to active after 3 contributing runs.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-04 En Europe, la souveraineté numérique reste un dilemme <https://www.lemagit.fr/actualites/366655488/En-Europe-la-souverainete-numerique-reste-un-dilemme>
  - 2026-12-04 Au Royaume-Uni, certaines organisations n’auront plus le droit de céder aux rançongiciels <https://www.lemagit.fr/actualites/366655716/Au-Royaume-Uni-certaines-organisations-nauront-plus-de-droit-de-ceder-aux-rancongiciels>
  - 2026-12-04 Cyberhebdo du 4 décembre 2026 : de mal en pis <https://www.lemagit.fr/actualites/366655735/Cyberhebdo-du-4-decembre-2026-de-mal-en-pis>
  - 2026-12-04 Le stockage objet évolue au service de l’IA <https://www.lemagit.fr/tribune/Le-stockage-objet-evolue-au-service-de-lIA>
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve
notes … cyber stories surface through the article pages and Google News RSS searches (see tio-ch-attacco-informatico). | 2026-12-02 (platform review, from the 2026-12-02T0355Z-intel recipe notes): the Genève listing exposes no article hrefs to extract or the raw bridge. Discover stories with a Google News RSS search (news-search) and then a WebSearch limited to tdg.ch, and read each article with extract.

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico
notes …`extract` per article (S4). | 2026-11-30 (S4): Google News RSS search works through the bridge for Swiss local stories the US-geolocated WebSearch misses: `fetch_source.py feed 'https://news.google.com/rss/search?q=<query>+when:7d&hl=fr&gl=CH&ceid=CH:fr' 20` (use gl=CH); item links are Google redirect pages, so resolve the real article with a title-matched WebSearch limited to the outlet's domain.

## venarix — VenariX [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://venarix.com/blog
notes … 61 days); the listing reads fine; max_staleness_days set to 120. | 2026-10-29 (S4): `extract https://venarix.com/blog` returns the post list cleanly (the raw `url` call returns the Astro shell); newest dated post 2026-08-24, so the 120-day staleness allowance still holds | 2026-11-24 intel fire (v4.25): newest dated post 2026-08-10; the staleness allowance lapses around 2026-12-08, re-judge then.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`).
48 article(s) an earlier fire's agents already saw are left out.
2026-12-05 02:09Z | Nau | nau.ch | de | US-Firma gehackt: Cyberangriff trifft auch Manor und Betty Bossi → https://www.nau.ch/news/schweiz/us-firma-gehackt-cyberangriff-trifft-auch-manor-und-betty-bossi-67209827
2026-12-04 17:35Z | 24 Heures | 24heures.ch | fr | Roche visé par des pirates qui menacent de publier des données sensibles
2026-12-04 15:26Z | bz Basel | bzbasel.ch | de | So operieren die Hacker, die möglicherweise Roche gehackt haben
2026-12-04 13:03Z | finanzen.ch | finanzen.ch | de | Roche-Aktie stabil: Pharmakonzern von möglichem Cyberangriff betroffen
2026-12-04 12:13Z | ICTjournal | ictjournal.ch | fr | Cyberattaques: l’OFCS propose deux outils d’aide à la préparation → https://www.ictjournal.ch/news/2026-12-04/cyberattaques-lofcs-propose-deux-outils-daide-a-la-preparation
2026-12-04 10:08Z | rts.ch | rts.ch | fr | Comment réagir en cas de fuite de données personnelles sur un site marchand?
2026-12-04 08:35Z | Digitec | digitec.ch | fr | Piratage chez Roche ? Un groupe de hackers menace de divulguer des données de santé
2026-12-04 07:43Z | 20 Minuten | 20min.ch | fr | Cyberattaques en Suisse: l'IA multiplie les dangers sur nos données → https://www.20min.ch/fr/story/menace-accrue-cyberattaques-faut-il-changer-souvent-ses-mots-de-passe-103678789
2026-12-04 06:40Z | NZZ | nzz.ch | de | Schwächen der Cyberabwehr: Hacker greifen die Bank Maerki Baumann und mutmasslich Roche an
2026-12-04 06:38Z | SRF | srf.ch | de | Cyberangriff auf Roche: Hacker drohen mit Veröffentlichung von Daten
2026-12-04 06:10Z | Nau | nau.ch | de | Roche offenbar von Cyberattacke getroffen → https://www.nau.ch/news/wirtschaft/roche-offenbar-von-cyberattacke-getroffen-67211290
2026-12-04 05:10Z | Watson | watson.ch | fr | Vaste cyberattaque contre Roche: 3 millions de patients concernés → https://www.watson.ch/fr/suisse/sante/478472437-vaste-cyberattaque-contre-roche-3-millions-de-patients-vises
2026-12-05 02:26Z | Fuites Infos | fuitesinfos.fr | fr | Infomaniak : fuite de données dans les sauvegardes des sites hébergés → https://fuitesinfos.fr/article/2026-12-04-infomaniak
2026-12-05 02:24Z | Libnanews | libnanews.com | fr | Cyberattaque au Royaume-Uni : les services de retraite rouvrent après l’intrusion au DWP → https://libnanews.com/cyberattaque-au-royaume-uni-les-services-de-retraite-rouvrent-apres-lintrusion-au-dwp/
2026-12-04 23:28Z | Rue89Bordeaux | rue89bordeaux.com | fr | Cyberattaque contre Gironde Numérique : 55 000 personnes potentiellement concernées par une fuite de données → https://rue89bordeaux.com/2026/12/cyberattaque-contre-gironde-numerique-55-000-personnes-potentiellement-concernees-par-une-fuite-de-donnees/
2026-12-04 22:43Z | French Breaches | frenchbreaches.com | fr | CHU de Bordeaux piraté : près de 4 millions de patients → https://frenchbreaches.com/blog/chu-bordeaux-piratage-fuite-donnees-4-millions-patients
2026-12-04 21:59Z | French Breaches | frenchbreaches.com | fr | Soldes, transactions et mots de passe : MC Pay alerte les créateurs de contenu après une intrusion informatique → https://frenchbreaches.com/blog/mc-pay-cyberattaque-fuite-donnees-youtubeurs
2026-12-04 21:45Z | La Presse | lapresse.ca | fr | Ce qu’il faut savoir ce vendredi | Budget de Montréal, Marie-Philip Poulin et cyberattaque → https://www.lapresse.ca/actualites/2026-12-04/ce-qu-il-faut-savoir-ce-vendredi/budget-de-montreal-marie-philip-poulin-et-cyberattaque.php
2026-12-04 21:38Z | MarketScreener Italia | it.marketscreener.com | it | NRG Energy rende noto un attacco informatico che ha compromesso i dati dei clienti
2026-12-04 21:36Z | TradingView | tradingview.com | fr | NRG Energy annonce une fuite de données touchant ses clients
2026-12-04 21:36Z | TradingView | fr.tradingview.com | fr | NRG Energy annonce une fuite de données touchant ses clients
2026-12-04 21:36Z | Boursorama | boursorama.com | fr | NRG Energy annonce une fuite de données touchant ses clients → https://www.boursorama.com/bourse/actualites/nrg-energy-annonce-une-fuite-de-donnees-touchant-ses-clients-673f6394fec3abb12c05999690956e39
2026-12-04 21:35Z | French Breaches | frenchbreaches.com | fr | Le fabricant des iPhone piraté, 15 millions de dollars → https://frenchbreaches.com/blog/foxconn-apple-iphone-cyberattaque-rancon-fuite-donnees
2026-12-04 20:56Z | Boursorama | boursorama.com | fr | Les IA d'Anthropic et OpenAI mal protégées face au piratage → https://www.boursorama.com/bourse/actualites/les-ia-d-anthropic-et-openai-mal-protegees-face-au-piratage-da0dab19a8fcddbded29f5f922291c2f
2026-12-04 20:09Z | Fuites Infos | fuitesinfos.fr | fr | Yazio : cyberattaque exposant le poids et le profil de ses utilisateurs → https://fuitesinfos.fr/article/2026-12-02-yazio
2026-12-04 20:05Z | Fuites Infos | fuitesinfos.fr | fr | Naolib : fuite de données après le piratage de l'hébergeur de sa boutique → https://fuitesinfos.fr/article/2026-12-04-naolib
2026-12-04 19:59Z | mares media se | joinmares.com | de | Perplexity wehrt KI-Cyberangriff durch Cairn-Agenten ab
2026-12-04 19:34Z | French Breaches | frenchbreaches.com | fr | Naolib piraté : les données des clients dérobées à Nantes → https://frenchbreaches.com/alertes/naolib-nantes-cyberattaque-fuite-donnees-clients-mx9dvmslafg2zl2ps55
2026-12-04 19:31Z | Cyberattaque.org | cyberattaque.org | fr | Naolib : les transports nantais victimes d’une fuite de données → https://www.cyberattaque.org/naolib-les-transports-nantais-victimes-dune-fuite-de-donnees/
2026-12-04 19:20Z | Joyn | joyn.de | de | 17:30 SAT.1 Bayern - Cyberangriff auf Münchner Arztpraxen: Rund 225.000 Patientendaten betroffen
2026-12-04 19:19Z | Cyberattaque.org | cyberattaque.org | fr | BrixHub : quatre personnes interpellées dans l’enquête sur le lookup de données personnelles volées → https://www.cyberattaque.org/brixhub-quatre-personnes-interpellees-dans-lenquete-sur-le-lookup-de-donnees-personnelles-volees/
2026-12-04 19:18Z | Cyberattaque.org | cyberattaque.org | fr | Yazio : une cyberattaque expose le poids et les objectifs alimentaires de ses utilisateurs → https://www.cyberattaque.org/yazio-une-cyberattaque-expose-le-poids-et-les-objectifs-alimentaires-de-ses-utilisateurs/
2026-12-04 19:14Z | La Presse | lapresse.ca | fr | Données fédérales sensibles compromises | Carney ouvert à répliquer à la cyberattaque → https://www.lapresse.ca/actualites/politique/2026-12-04/donnees-federales-sensibles-compromises/carney-ouvert-a-repliquer-a-la-cyberattaque.php
2026-12-04 18:59Z | Demócrata | democrata.es | it | Vox afferma di aver subito un cyberattacco che compromette dati personali dei suoi affiliati
2026-12-04 18:24Z | CNews | cnews.fr | fr | Cyberattaque au CHU de Bordeaux : ce que l'on sait de la fuite de données concernant quatre millions de personnes → https://www.cnews.fr/france/2026-12-04/cyberattaque-au-chu-de-bordeaux-ce-que-lon-sait-de-la-fuite-de-donnees-concernant
2026-12-04 17:51Z | France 3 Régions | france3-regions.franceinfo.fr | fr | "Quatre millions de pans d'intimité dans la nature": l'inquiétude grandit après le piratage massif de données médicales au CHU de Bordeaux
2026-12-04 17:47Z | Gaiaitalia.com Notizie | gaiaitalia.com | it | Un attacco hacker con l’aiuto dell’IA sottrae dati di oltre 18mila carte di credito in Italia
2026-12-04 17:40Z | Radio France | radiofrance.fr | fr | Cyberattaque au CHU de Bordeaux : les données de quatre millions de patients sur le dark web → https://www.radiofrance.fr/franceinter/podcasts/l-info-de-france-inter/cyberattaque-au-chu-de-bordeaux-les-donnees-de-quatre-millions-de-patients-sur-le-dark-web-2482095
2026-12-04 17:33Z | Affaritaliani | affaritaliani.it | it | Francia, maxi attacco hacker all’ospedale di Bordeaux: rubati i dati di 4 milioni di pazienti
2026-12-04 17:30Z | Ouest-France | ouest-france.fr | fr | 10 000 foyers touchés par la cyberattaque à Quimper : des lignes téléphoniques ouvertes pour s’informer
2026-12-04 17:02Z | Punto Informatico | punto-informatico.it | it | ReLeak: furto di dati tramite Microsoft 365 Copilot
2026-12-04 17:00Z | franceinfo | franceinfo.fr | fr | "On a eu un sous-investissement en cybersécurité pendant des années", explique un spécialiste après le piratage du CHU de Bordeaux → https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/on-a-eu-un-sous-investissement-en-cybersecurite-pendant-des-annees-explique-un-specialiste-apres-le-piratage-du-chu-de-bordeaux_8315175.html
2026-12-04 16:59Z | eSecurity Planet | esecurityplanet.com | fr | Accenture enquête sur des allégations de rançongiciel et les risques pour les données clients
2026-12-04 16:59Z | TradingView | tradingview.com | fr | Suisse: le géant pharmaceutique Roche enquête sur une cyberattaque
2026-12-04 16:58Z | alanews | alanews.it | it | Francia, hackerato l’ospedale di Bordeaux: rubati i dati di quasi 4 milioni di pazienti → https://www.alanews.it/2026/12/04/esteri/attacco-hacker-all-ospedale-bordeaux-rubati-dati-clinici/

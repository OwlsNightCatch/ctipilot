# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, dwell time and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame incidents around the transferable lesson, never the victim's name. Shape: disclosures and regulator records first, breach journalism for discovery (`news-search` for regional press, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 21 records (window 170 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new.

## bitdefender-threat-debrief — Bitdefender Business Insights (Threat Debrief) [standard/active, new, lookback 170 h, rss, rel B]
url https://www.bitdefender.com/en-us/blog/businessinsights/ · feed https://www.bitdefender.com/nuxt/api/en-us/rss/businessinsights/
probe: new, 3 unseen in-window item(s)
  - 2026-12-03 Bitdefender Statement on Cryptographic Resilience and Post-Quantum Readiness <https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-cryptographic-resilience-post-quantum-readiness>
  - 2026-12-03 When Trusted Tools Become Attacker Tools: What 8.4 Million Security Events Reveal <https://www.bitdefender.com/en-us/blog/businessinsights/how-trusted-tools-abused-by-cyber-threat-actors>
  - 2026-12-01 No AI Security Team? You Still Need AI Security. <https://www.bitdefender.com/en-us/blog/businessinsights/how-to-have-ai-security-without-ai-team>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 170 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: partial, 0 unseen in-window item(s), 1 already cited, 14 triaged and dropped by an earlier fire (`--items bleepingcomputer` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-03T20:08Z · the feed reaches back only to 2026-12-03T20:08Z: read the listing for what the source published between the lookback start and then
notes …ed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cnil-fr — CNIL France [standard/active, new, lookback 170 h, bridge, rel A]
url https://www.cnil.fr/fr/actualites · feed https://www.cnil.fr/rss · recipe `url --direct https://www.cnil.fr/fr/actualites`
probe: new, 1 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items cnil-fr` lists them)
  - 2026-12-03 Ordre du jour de la séance plénière du 3 décembre 2026 <https://www.cnil.fr/fr/ordre-du-jour-de-la-seance-pleniere-du-3-decembre-2026>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cyberinsider — CyberInsider [standard/active, new, lookback 170 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 7 unseen in-window item(s), 15 triaged and dropped by an earlier fire (`--items cyberinsider` lists them)
  - 2026-12-01 TZRat Android malware secretly livestreams victims’ screens <https://cyberinsider.com/tzrat-android-malware-screen-spying/>
  - 2026-12-01 UltraMob spyware hid in Apple’s App Store for six months <https://cyberinsider.com/ultramob-iphone-android-spyware-app-store/>
  - 2026-12-01 Anthropic’s Claude finds theoretical quantum attack on lattice cryptography <https://cyberinsider.com/anthropic-claude-quantum-algorithm-post-quantum-cryptography/>
  - 2026-11-30 AI-assisted attack compromised 738,000 payment cards <https://cyberinsider.com/ai-assisted-payment-processor-data-breach/>
  - 2026-11-30 GreedyRat botnet hijacks Android TV boxes to sell home internet bandwidth <https://cyberinsider.com/greedyrat-android-tv-box-botnet/>
  - 2026-11-30 Cryptographers form review group as RSA-2048 break rumors spread <https://cyberinsider.com/rsa-2048-break-rumors-cryptographers-review-group/>
  - 2026-11-29 RuneScape players urged to change passwords after Jagex breach <https://cyberinsider.com/runescape-jagex-security-breach-password-reset/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 170 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 5 unseen in-window item(s), 35 triaged and dropped by an earlier fire (`--items databreaches-net` lists them) · the feed reaches back only to 2026-12-01T12:53Z: read the listing for what the source published between the lookback start and then
  - 2026-12-06 Medical Practice Network Hit by Ransomware: Data of Up to 225,000 Patients Affected <https://databreaches.net/2026/12/06/medical-practice-network-hit-by-ransomware-data-of-up-to-225000-patients-affected/>
  - 2026-12-06 AU: Woolworths Confirms Customer Data Stolen in Cyberattack on 14 Million-Record Database <https://databreaches.net/2026/12/06/au-woolworths-confirms-customer-data-stolen-in-cyberattack-on-14-million-record-database/>
  - 2026-12-06 Japanese artist bait hackers with 600 million fake identities <https://databreaches.net/2026/12/06/japanese-artist-bait-hackers-with-600-million-fake-identities/>
  - 2026-12-06 KR: Personal data of nearly 14,000 prosecution employees leaked through welfare website breach <https://databreaches.net/2026/12/06/kr-personal-data-of-nearly-14000-prosecution-employees-leaked-through-welfare-website-breach/>
  - 2026-12-06 IT: Mooney confirms hacker attack, says no ransom was paid <https://databreaches.net/2026/12/06/it-mooney-confirms-hacker-attack-says-no-ransom-was-paid/>
notes …he outlet it relays or the primary it names (S4). | 2026-12-02 2026-12-02 (run 2026-12-02T2049Z-intel): S4 found every transport failing: direct feed returns an anti-bot challenge page, ?feed=rss2 and /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ico-uk — UK ICO breach notifications [standard/active, new, lookback 170 h, bridge, rel A]
url https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/ · recipe `sitemap https://ico.org.uk/sitemap/ --prefix https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/`
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items ico-uk` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-02 statement on uk launch of openai dots <https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/12/statement-on-uk-launch-of-openai-dots/>
notes …he blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page). The enforcement list stays a recipe: `fetch_source.py ico-uk enforcement 10`.

## ransomware-live — Ransomware.live [standard/active, new, lookback 170 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`
probe: new, 3 unseen in-window item(s), 5 triaged and dropped by an earlier fire (`--items ransomware-live` lists them)
  - 2026-12-02 Inception claims F. Hoffmann-La Roche AG (CH, Healthcare) <https://www.ransomware.live/id/Ri4gSG9mZm1hbm4tTGEgUm9jaGUgQUdASW5jZXB0aW9u>
  - 2026-12-01 Booba Project claims The Dureco AG (CH, Manufacturing) <https://www.ransomware.live/id/VGhlIER1cmVjbyBBR0BCb29iYSBQcm9qZWN0> [covered? booba → 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap]
  - 2026-12-01 Kotik claims jettly.com (CH, Transportation) <https://www.ransomware.live/id/amV0dGx5LmNvbUBLb3Rpaw==>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## troyhunt — Troy Hunt — Have I Been Pwned [standard/active, new, lookback 170 h, rss, rel B]
url https://www.troyhunt.com/ · feed https://feeds.feedburner.com/TroyHunt
probe: new, 1 unseen in-window item(s)
  - 2026-11-30 Weekly Update 532: The HIBP CLI, MZK9-GH0, AI Breach Disclosure Analysis <https://www.troyhunt.com/weekly-update-532/>
notes …admiralty audit: B — original first-hand breach research (HIBP), high reputation; weekly video roundups are low IOC/TTP density but that does not lower the source-reliability letter. No status change.

## zaufana-trzecia-strona — Zaufana Trzecia Strona [standard/candidate, new, lookback 170 h, bridge, rel B]
url https://zaufanatrzeciastrona.pl/ · feed https://zaufanatrzeciastrona.pl/feed/
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items zaufana-trzecia-strona` lists them)
  - 2026-12-01 Killnet od środka - pieniądze, ambicje i konflikty pod szyldem haktywizmu <https://zaufanatrzeciastrona.pl/post/killnet-od-srodka-pieniadze-ambicje-i-konflikty-pod-szyldem-haktywizmu/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 170 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 9 unseen in-window item(s), 1 already cited, 50 triaged and dropped by an earlier fire (`--items frenchbreaches` lists them) · the feed reaches back only to 2026-12-01T13:23Z: read the listing for what the source published between the lookback start and then
  - 2026-12-06 Avatacar <https://frenchbreaches.com/alertes/avatacar-mxbuxsyh9cj1wd65d9q>
  - 2026-12-06 WeHunt <https://frenchbreaches.com/alertes/wehunt-mxbt32ubfy0twauslp>
  - 2026-12-06 Archipel Habitat (via Maileva) <https://frenchbreaches.com/alertes/archipel-habitat-via-maileva-mxbstslt357own4apuy>
  - 2026-12-04 Coupon Network (via Rosedeals Veepee) <https://frenchbreaches.com/alertes/coupon-network-via-rosedeals-veepee-mx8z9qbx8btb1cxlfxp>
  - 2026-12-01 Grenoble École de Management (GEM Alpine Business School) <https://frenchbreaches.com/alertes/grenoble-cole-de-management-gem-alpine-business-school-221feca055a4>
  - 2026-12-01 Crystal & Laplace <https://frenchbreaches.com/alertes/crystal-laplace-mx4onj7butqsui8ui3k>
  - 2026-12-01 Racines <https://frenchbreaches.com/alertes/racines-mx4odlff48ae6pwdccl>
  - 2026-12-01 MaxOutil <https://frenchbreaches.com/alertes/maxoutil-mx4o7k0jlq7vtg18nb>
  - 2026-12-01 Maytronics <https://frenchbreaches.com/alertes/maytronics-mx4o5jaoz67k5f8urlo>
notes … search (see tio-ch-attacco-informatico recipe). | 2026-12-02 (platform review, from the 2026-12-02T0355Z-intel recipe notes): alert pages now meet an anti-bot interstitial on extract and the raw bridge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 170 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 5 unseen in-window item(s), 6 triaged and dropped by an earlier fire (`--items piyolog` lists them)
  - 2026-12-06 AI企業が開示した暗号解析進展と耐量子暗号への移行前倒しについてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/06/182337>
  - 2026-12-02 カゴヤ・ジャパンのデータセンター電源設備障害についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/02/010355>
  - 2026-12-01 RSA-2048がAIで破られたとする噂についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/01/141605>
  - 2026-12-01 米空軍のクラウド基盤「Cloud One」への不正侵入についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/01/110744>
  - 2026-11-30 日本ファクトチェックセンターの党首討論検証記事の誤りについてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/11/30/113306>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/candidate, new, lookback 170 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 1 unseen in-window item(s), 9 triaged and dropped by an earlier fire (`--items fuitesinfos` lists them) · the feed reaches back only to 2026-12-05T17:33Z: read the listing for what the source published between the lookback start and then
  - 2026-12-06 Avatacar : une cyberattaque touche les coordonnées de ses clients <https://fuitesinfos.fr/article/2026-12-06-avatacar>
notes …so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories.

## next-ink — Next (next.ink) [standard/candidate, new, lookback 170 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 6 unseen in-window item(s), 44 triaged and dropped by an earlier fire (`--items next-ink` lists them) · the feed reaches back only to 2026-12-01T09:39Z: read the listing for what the source published between the lookback start and then
  - 2026-12-04 NVIDIA : jeu de massacre au Sénat pour Jensen Huang <https://next.ink/272131/nvidia-jeu-de-massacre-au-senat-pour-jensen-huang/>
  - 2026-12-01 Crypto post-quantique : Anthropic publie une attaque théorique, sans réel danger <https://next.ink/271137/crypto-post-quantique-anthropic-publie-une-attaque-theorique-sans-reel-danger/>
  - 2026-12-01 Face à l’afflux de démos, Steam annule la prochaine édition de son Next Fest <https://next.ink/271225/face-a-lafflux-de-demos-steam-annule-la-prochaine-edition-de-son-next-fest/>
  - 2026-12-01 ☕️ Flock : Éric, vous avez un message en attente <https://next.ink/brief-article/flock-eric-vous-avez-un-message-en-attente/>
  - 2026-12-01 ASML au cœur de tensions commerciales entre les États-Unis et l’Europe <https://next.ink/271161/asml-au-coeur-de-tensions-commerciales-entre-les-etats-unis-et-leurope/>
  - 2026-12-01 ☕️ Après quatre ans, Free Pro obtient sa qualification SecNumCloud 3.2 de l’ANSSI <https://next.ink/brief-article/apres-quatre-ans-free-pro-obtient-sa-qualification-secnumcloud-3-2-de-lanssi/>
notes …state-breach reporting (REACTIV analysis 2026-10-01, cited in this run's ANSSI entry). RECIPE: `feed https://next.ink/feed 20` (verified 2026-10-02) then `extract <link>`. (2026-10-02T0404Z-intel) | 2026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 170 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 6 unseen in-window item(s), 39 triaged and dropped by an earlier fire (`--items borncity` lists them)
  - 2026-12-06 Sicherheitsvorfall bei Spiele-Plattform IndieGala (Oktober 2026) <https://borncity.com/blog/2026/12/06/sicherheitsvorfall-bei-spiele-plattform-indiegala-oktober-2026/>
  - 2026-12-06 Dark-Mode jetzt im Blog verfügbar <https://borncity.com/blog/2026/12/06/dark-mode-jetzt-im-blog-verfuegbar/>
  - 2026-12-06 Grommunio Update vom 05.12.2026 endet mit http Error 500 <https://borncity.com/blog/2026/12/06/grommunio-update-vom-05-12-2026-endet-mit-http-error-500/>
  - 2026-12-03 Bricht die RSA-Verschlüsselung? Warnung von BSI und NSA <https://borncity.com/blog/2026/12/03/nsa-warnung-zur-verschluesselung/>
  - 2026-11-30 Windows 11: Treiber können OS crashen; Microsoft plant Änderungen <https://borncity.com/blog/2026/11/30/windows-11-treiber-koennen-os-crashen-microsoft-plant-aenderungen/>
  - 2026-11-30 Amazon Black Friday Woche vom 19. bis 30. November 2026 <https://borncity.com/blog/2026/11/30/amazon-black-friday-woche/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, new, lookback 170 h, bridge, rel C]
url https://www.cyberdaily.au/security · feed https://www.cyberdaily.au/security?format=feed&type=rss
probe: partial, 0 unseen in-window item(s), 13 triaged and dropped by an earlier fire (`--items cyberdaily-au` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T12:02Z · the feed reaches back only to 2026-12-02T12:02Z: read the listing for what the source published between the lookback start and then
notes …ticle>` reads cleanly. | 2026-11-10: `extract` reads article pages cleanly (2026-11-10). | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (13 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## infostealers-hudson-rock — InfoStealers (Hudson Rock threat research) [standard/candidate, new, lookback 170 h, rss, rel B]
url https://www.infostealers.com/ · feed https://www.infostealers.com/feed/
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items infostealers-hudson-rock` lists them)
  - 2026-11-30 Infostealers Weekly Report: 2026-11-23 – 2026-11-30 <https://www.infostealers.com/report/infostealers-weekly-report-2026-11-23-2026-11-30/>
notes …lymarket/DebugBear script analysis appeared within hours); the direct dated feed https://www.infostealers.com/feed/ returned 8 items in the run. Candidate: promote to active after 3 contributing runs.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 170 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 13 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items lemagit` lists them) · the feed reaches back only to 2026-12-01T05:51Z: read the listing for what the source published between the lookback start and then · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-02 Ransomware : n0n, cette nouvelle enseigne prolifique à qui très peu disent oui <https://www.lemagit.fr/actualites/366655639/Ransomware-n0n-cette-nouvelle-enseigne-prolifique-a-tres-peu-disent-oui>
  - 2026-12-01 Des pirates auraient modifié du code source SAP : que faire pour se protéger ? <https://www.lemagit.fr/actualites/366655548/Des-pirates-auraient-modifie-du-code-source-SAP-que-faire-pour-se-proteger>
  - 2026-12-06 Serveurs : HPE mise sur AMD pour contrer Dell associé à Nvidia <https://www.lemagit.fr/actualites/366655623/Serveurs-HPE-mise-sur-AMD-pour-contrer-Dell-associe-a-Nvidia>
  - 2026-12-02 Chiffrement vs IA : l’annonce d’Anthropic qui fait pschitt <https://www.lemagit.fr/actualites/366655673/Chiffrement-vs-IA-lannonce-dAnthropic-qui-fait-pschitt>
  - 2026-12-02 Amazon Ergo : le géant du e-commerce revient dans la course au LLM <https://www.lemagit.fr/actualites/366655369/Amazon-Ergo-le-geant-du-e-commerce-revient-dans-la-course-au-LLM>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items lemagit`
notes …2026-12-03 S4: independent ransomware-brand statistics and victim-claim analysis (n0n, 2026-12-02); extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, rotation, lookback 170 h, bridge, rel C]
url https://www.dpo-partage.fr/
notes …Added 2026-12-06T0355Z-intel: French data-protection practitioners' write-ups that link a victim's own channels and say what the notice leaves unpublished and what a customer does first; cited in the Infomaniak update. Reads with `extract <article URL>`.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, rotation, lookback 170 h, bridge, rel B]
url https://www.tdg.ch/geneve
notes … cyber stories surface through the article pages and Google News RSS searches (see tio-ch-attacco-informatico). | 2026-12-02 (platform review, from the 2026-12-02T0355Z-intel recipe notes): the Genève listing exposes no article hrefs to extract or the raw bridge. Discover stories with a Google News RSS search (news-search) and then a WebSearch limited to tdg.ch, and read each article with extract.

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, rotation, lookback 170 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico
notes …`extract` per article (S4). | 2026-11-30 (S4): Google News RSS search works through the bridge for Swiss local stories the US-geolocated WebSearch misses: `fetch_source.py feed 'https://news.google.com/rss/search?q=<query>+when:7d&hl=fr&gl=CH&ceid=CH:fr' 20` (use gl=CH); item links are Google redirect pages, so resolve the real article with a title-matched WebSearch limited to the outlet's domain.

## venarix — VenariX [standard/active, rotation, lookback 170 h, bridge, rel B]
url https://venarix.com/blog · recipe `sitemap https://venarix.com/blog --prefix https://venarix.com/blog/`
probe: baseline — first read of a sitemap without dates: its 29 pages are recorded, and the next fire's probe lists the pages added since
notes …ed post 2026-08-24, so the 120-day staleness allowance still holds | 2026-11-24 intel fire (v4.25): newest dated post 2026-08-10; the staleness allowance lapses around 2026-12-08, re-judge then. | 2026-12-06 health_cmd: the blog listing page read as an undated sitemap (v4.68, 29 post links compared with the last fire's read). Prompted by the platform review of 2026-12-06 (unprobed active records).

# Victim channels behind covered incidents — 0 changed of 15 watched (15 seeded, 0 unreadable, 0 unchanged)

No victim page changed since an earlier fire read it. Nothing to triage here.

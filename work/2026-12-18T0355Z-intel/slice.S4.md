# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 16 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bitdefender-threat-debrief — Bitdefender Business Insights (Threat Debrief) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bitdefender.com/en-us/blog/businessinsights/ · feed https://www.bitdefender.com/nuxt/api/en-us/rss/businessinsights/
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 What’s New in GravityZone December 2026 (v 6.79) <https://www.bitdefender.com/en-us/blog/businessinsights/whats-new-in-gravityzone-december-2026>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 11 unseen in-window item(s)
  - 2026-12-17 Booking.com warns of third-party breach exposing ID verification data <https://www.bleepingcomputer.com/news/security/bookingcom-warns-of-third-party-breach-exposing-id-verification-data/>
  - 2026-12-17 Redis suffers security breach exposing customer database backups <https://www.bleepingcomputer.com/news/security/redis-suffers-security-breach-exposing-customer-database-backups/>
  - 2026-12-17 Germany sends Android device alerts to Keenadu malware victims <https://www.bleepingcomputer.com/news/security/germany-sends-android-device-alerts-to-keenadu-malware-victims/>
  - 2026-12-17 PHP fixes two critical RCE flaws in Apache mod_php <https://www.bleepingcomputer.com/news/security/php-fixes-two-critical-rce-flaws-in-apache-mod-php/>
  - 2026-12-17 FTC seeks $1 billion Google settlement over children’s Gemini privacy <https://www.bleepingcomputer.com/news/security/ftc-seeks-1-billion-google-settlement-over-childrens-gemini-privacy/>
  - 2026-12-17 NemesIIS exploitation: From reconnaissance to ransomware <https://www.bleepingcomputer.com/news/security/nemesiis-exploitation-from-reconnaissance-to-ransomware/> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
  - 2026-12-17 Hackers now exploit max-severity SAP NetWeaver flaw in attacks <https://www.bleepingcomputer.com/news/security/hackers-now-exploit-max-severity-sap-netweaver-flaw-in-attacks/> [covered? netweaver → 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows (publisher not cited, dated after its last update)]
  - 2026-12-17 TikTok fined $2 bilion in Europe over addictive design <https://www.bleepingcomputer.com/news/security/eu-fines-tiktok-record-2-billion-over-addictive-design/>
  - 2026-12-17 Microsoft: Users may need to reinstall Windows to fix update failures <https://www.bleepingcomputer.com/news/microsoft/microsoft-warns-update-failures-may-require-a-windows-reinstall/>
  - 2026-12-17 Microsoft: Windows IIS2Bleed flaw now exploited in attacks <https://www.bleepingcomputer.com/news/microsoft/microsoft-flags-windows-iis2bleed-flaw-as-actively-exploited/>
  - 2026-12-17 New GhostBroker Android malware uses 133 exploits to root devices <https://www.bleepingcomputer.com/news/security/new-ghostbroker-android-malware-uses-133-exploits-to-root-devices/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cnil-fr — CNIL France [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.cnil.fr/fr/actualites · feed https://www.cnil.fr/rss · recipe `url --direct https://www.cnil.fr/fr/actualites`
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Ordre du jour de la séance plénière du 17 décembre 2026 <https://www.cnil.fr/fr/ordre-du-jour-de-la-seance-pleniere-du-17-decembre-2026>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-17 Surfshark open-sources its post-quantum VPN protocol Dausos <https://cyberinsider.com/surfshark-dausos-vpn-protocol-open-source-post-quantum/>
  - 2026-12-17 Session fixes plaintext encryption key issue, joins Interfold <https://cyberinsider.com/session-desktop-1-19-encryption-key-protection/>
  - 2026-12-17 Google to pay record $1 billion over Gemini privacy violations <https://cyberinsider.com/google-1-billion-settlement-childrens-privacy-gemini/>
  - 2026-12-17 Windscribe VPN service to leave Canada as Bill C-22 becomes law <https://cyberinsider.com/windscribe-leaves-canada-bill-c-22/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 7 unseen in-window item(s)
  - 2026-12-18 HHS Office for Civil Rights Settles Ransomware Investigation of Central Kentucky Radiology, PLLC <https://databreaches.net/2026/12/17/hhs-office-for-civil-rights-settles-ransomware-investigation-of-central-kentucky-radiology-pllc/>
  - 2026-12-17 Switzerland Indicted Two Russian Nationals in 8Base Ransomware Investigation; They Admitted to Crimes <https://databreaches.net/2026/12/17/switzerland-indicted-two-russian-nationals-in-8base-ransomware-investigation-they-admitted-to-crimes/>
  - 2026-12-17 ‘Strict liability’: The legal standard several states are using to try to rein in AI <https://databreaches.net/2026/12/17/strict-liability-the-legal-standard-several-states-are-using-to-try-to-rein-in-ai/>
  - 2026-12-17 KR: Wonju disability center hit by ransomware <https://databreaches.net/2026/12/17/kr-wonju-disability-center-hit-by-ransomware/>
  - 2026-12-17 Alberta government hit by cyberattack, personal data accessed: minister <https://databreaches.net/2026/12/17/alberta-government-hit-by-cyberattack-personal-data-accessed-minister/>
  - 2026-12-17 OH: City of Moraine investigating claimed cyberattack <https://databreaches.net/2026/12/17/oh-city-of-moraine-investigating-claimed-cyberattack/>
  - 2026-12-17 UK: Alconbury and Brampton Surgeries statement after data breach <https://databreaches.net/2026/12/17/uk-alconbury-and-brampton-surgeries-statement-after-data-breach/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`, probed as `ransomware-live claims --country CH --count 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Syntax claims Digitec Galaxus (CH, Retail & E-Commerce) <https://www.ransomware.live/id/RGlnaXRlYyBHYWxheHVzQFN5bnRheA==>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 31 unseen in-window item(s)
  - 2026-12-18 Enseignement catholique <https://frenchbreaches.com/alertes/enseignement-catholique-mxsbgy7wwjuw8qpyk4f>
  - 2026-12-18 Dieppe-Maritime (via GESBAC) <https://frenchbreaches.com/alertes/dieppe-maritime-via-gesbac-mxs6b615ve99vt988je>
  - 2026-12-18 Interco Normandie Sud Eure (via GESBAC) <https://frenchbreaches.com/alertes/interco-normandie-sud-eure-via-gesbac-mxs64l1zsuba6or85t>
  - 2026-12-17 GESBAC <https://frenchbreaches.com/alertes/gesbac-mxs5uf7bxnsbaxvtps>
  - 2026-12-17 Les médiathèques du Mans <https://frenchbreaches.com/alertes/les-m-diath-ques-du-mans-mxs5rrekx7yqjnvzka>
  - 2026-12-17 Sonepar <https://frenchbreaches.com/alertes/sonepar-mxs4vglmi0dfukerm8>
  - 2026-12-17 Ledger (via Yotpo) <https://frenchbreaches.com/alertes/ledger-via-yotpo-mxsb4ckmw70raql10fs>
  - 2026-12-17 CCI Paris Île-de-France <https://frenchbreaches.com/alertes/cci-paris-le-de-france-mxrv244d2u0aeodi4oa>
  - 2026-12-17 C&A (via Bazaarvoice) <https://frenchbreaches.com/alertes/c-a-via-bazaarvoice-mxrtr04vlvilqt2jdx>
  - 2026-12-17 AlphaTango (DGAC) <https://frenchbreaches.com/alertes/alphatango-dgac-mxrubt1lq6xxd4sfzd>
  - 2026-12-17 SIG Genève <https://frenchbreaches.com/alertes/sig-gen-ve-mxrsdxjh20e6dgoxa93i>
  - 2026-12-17 Quadient (Neopost) <https://frenchbreaches.com/alertes/quadient-neopost-mxrq9o4hle4v5lccvu>
  - … 19 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 12月に修正されたPHPの脆弱性についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/18/073854>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-18T01:11Z: read the listing for what the source published between the lookback start and then
  - 2026-12-18 Cabinet d'Ophtalmologie des Jacobins : fuite de données de patients à Lyon <https://fuitesinfos.fr/article/2026-12-18-cabinet-d-ophtalmologie-des-jacobins>
  - 2026-12-18 Pôle Éco-conception : fuite revendiquée visant 5 685 comptes d'utilisateurs <https://fuitesinfos.fr/article/2026-12-16-pole-eco-conception>
  - 2026-12-18 Atlantique Caisses Systèmes : fuite revendiquée de 8 012 fiches de contacts <https://fuitesinfos.fr/article/2026-12-14-atlantique-caisses-systemes>
  - 2026-12-18 C&A : fuite de données après le piratage de son prestataire d'avis <https://fuitesinfos.fr/article/2026-12-18-ceta>
  - 2026-12-18 Enseignement Catholique : fuite revendiquée de 363 159 lignes <https://fuitesinfos.fr/article/2026-12-17-enseignement-catholique>
  - 2026-12-18 B'nai B'rith France : fuite revendiquée exposant 1 528 comptes <https://fuitesinfos.fr/article/2026-12-17-b-nai-b-rith-france>
  - 2026-12-18 Ledger : fuite de données clients après le piratage de son prestataire Yotpo <https://fuitesinfos.fr/article/2026-12-18-ledger>
  - 2026-12-18 Bonsoirs : fuite de données après le piratage de son prestataire Yotpo <https://fuitesinfos.fr/article/2026-12-18-bonsoirs>
  - 2026-12-18 Ultra Premium Direct : cyberattaque exposant des données de clients <https://fuitesinfos.fr/article/2026-12-16-ultra-premium-direct>
  - 2026-12-18 CCI Paris Île-de-France : fuite de données chez un prestataire informatique <https://fuitesinfos.fr/article/2026-12-18-cci-paris-ile-de-france>
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 17 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-17 Passer root en un clin d’œil : encore une « sale » faille dans le noyau Linux <https://next.ink/274561/passer-root-en-un-clin-doeil-encore-une-sale-faille-dans-le-noyau-linux/>
  - 2026-12-17 Batterie de nouveaux LLM chez Google, dont Gemini Titanium pour la cybersécurité <https://next.ink/274414/batterie-de-nouveaux-llm-chez-google-dont-gemini-titanium-pour-la-cybersecurite/>
  - 2026-12-17 Après avoir mis de l’IA générative partout, Adobe ajoute un bouton pour la désactiver <https://next.ink/274638/apres-avoir-mis-de-lia-generative-partout-adobe-ajoute-un-bouton-pour-la-desactiver/>
  - 2026-12-17 ☕️ Le nouvel Outlook recule, la version classique supportée jusqu’en 2035 <https://next.ink/brief-article/le-nouvel-outlook-recule-la-version-classique-supportee-jusquen-2035/>
  - 2026-12-17 ☕️ AppLovin propose 1,5 milliard de dollars pour racheter Criteo <https://next.ink/brief-article/applovin-propose-15-milliard-de-dollars-pour-racheter-criteo/>
  - … 12 more: `python3 tools/plan_sweep.py <run-id> --items next-ink`
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 8 unseen in-window item(s)
  - 2026-12-18 VMware Workstation Pro 26H2 mit Sicherheitspatches <https://borncity.com/blog/2026/12/18/vmware-workstation-pro-26h2-mit-sicherheitspatches/>
  - 2026-12-17 Windows 11: Microsofts Workaround für Error 0x800f081f bei Update KB5135566 <https://borncity.com/blog/2026/12/18/windows-11-microsofts-workaround-fuer-error-0x800f081f-bei-update-kb5135566/>
  - 2026-12-17 EU-Kommission brummt Tiktok 1,91 Milliarden Euro Geldbuße auf <https://borncity.com/blog/2026/12/17/eu-kommission-brummt-tiktok-191-milliarden-euro-geldbusse-auf/>
  - 2026-12-17 Windows Office Hours bei Microsoft (17. Dezember 2026) <https://borncity.com/blog/2026/12/17/windows-office-hours-bei-microsoft-17-dezember-2026/>
  - 2026-12-17 SMTP-AUTH-Aus bei Microsoft 365: Drucker und Scanner mit SMTPly per OAuth2 weiter betreiben <https://borncity.com/blog/2026/12/17/smtp-auth-aus-bei-microsoft-365-drucker-und-scanner-per-smtply-per-oauth2-weiter-betreiben/>
  - 2026-12-17 CVE-2026-131524: Bei Cisco Firewalls (ASA, FTD) brennt die Hütte, CVSS 10.0 <https://borncity.com/blog/2026/12/17/cve-2026-131524-bei-cisco-firewalls-asa-ftd-brennt-die-huette-cvss-10-0/> [covered? CVE-2026-131524 → 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap (publisher not cited, dated after its last update)]
  - 2026-12-17 MO1596765: Anmeldeprobleme in Microsoft 365 (17.12.2026) <https://borncity.com/blog/2026/12/17/anmeldeprobleme-in-microsoft-365-17-12-2026/>
  - 2026-12-17 Windows 11 / Server 2025: Out-of-Band-(Hotpatch-)Updates gegen Startprobleme <https://borncity.com/blog/2026/12/17/windows-11-server-2025-out-of-band-hotpatch-updates-gegen-startprobleme/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.cyberdaily.au/security · feed https://www.cyberdaily.au/security?format=feed&type=rss
probe: new, 4 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items cyberdaily-au` lists them)
  - 2026-12-18 In Conversation with CrowdStrike’s Michael Sentonas: “That's what makes ARTEX so devastating. It's changed everything.” <https://www.cyberdaily.au/security/14619-in-conversation-with-crowdstrike-s-michael-sentonas-thats-what-makes-artex-so-devastating-its-changed-everything>
  - 2026-12-18 Op-Ed: The $3,000 question in the new scam rules <https://www.cyberdaily.au/security/14618-op-ed-the-3-000-question-in-the-new-scam-rules>
  - 2026-12-18 Former NAB chief pushes for cash plans to protect against bank cyber attacks <https://www.cyberdaily.au/security/14617-former-nab-chief-pushes-for-cash-plans-to-protect-against-bank-cyber-attacks>
  - 2026-12-18 Alliance Airlines staff and commercial data stolen in cyber attack <https://www.cyberdaily.au/security/14616-alliance-airlines-staff-and-commercial-data-stolen-in-cyber-attack>
notes …record every fire instead of waiting for rotation (13 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  vallese <https://www.tio.ch/temi/vallese>
  -  loic meillard <https://www.tio.ch/temi/loic-meillard>
notes …set so the planner probes this record mechanically, tested live: the topic page's links read as an undated sitemap: after the first read only new links show, every article of the topic being on point.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 18 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-17 SIG: vol de données personnelles de clients à Genève <https://www.tdg.ch/sig-vol-de-donnees-personnelles-de-clients-a-geneve-191726119381>
  - 2026-12-17 Grand Conseil: le déficit genevois passe à 536 millions <https://www.tdg.ch/grand-conseil-le-deficit-genevois-passe-a-536-millions-593786976017>
  - 2026-12-17 Bardonnex: la Commune interdit l’affichage commercial <https://www.tdg.ch/bardonnex-la-commune-interdit-laffichage-commercial-849708223325>
  - 2026-12-17 Mousseux: huit bulles genevoises pour les fêtes <https://www.tdg.ch/mousseux-huit-bulles-genevoises-pour-les-fetes-913161918791>
  - … 14 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-17 Gemini Titanium : un modèle de cybersécurité frontière sous accès restreint <https://www.lemagit.fr/actualites/366655831/Gemini-Titanium-un-modele-de-cybersecurite-frontiere-sous-acces-restreint>
  - 2026-12-17 Face aux cyberattaques agentiques, pré-autoriser l’isolation <https://www.lemagit.fr/actualites/366655908/Face-aux-cyberattaques-agentiques-pre-autoriser-lisolation>
  - 2026-12-17 GIPHAR ou les surprises d’un déploiement S/4 <https://www.lemagit.fr/etude/GIPHAR-ou-les-surprises-dun-deploiement-S-4>
  - 2026-12-17 Databricks lève 4 milliards de dollars et libère son ontologie <https://www.lemagit.fr/actualites/366656037/Databricks-leve-4-milliards-de-dollars-et-libere-son-ontologie>
  - 2026-12-17 Comment une architecture cloud native gère le stockage persistant <https://www.lemagit.fr/conseil/Comment-une-architecture-cloud-native-gere-le-stockage-persistant>
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 37 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items dpo-partage` lists them) · the 12 with a security word in the title lead, newest first within each group
  - 2026-12-17 Failles PHP de décembre 2026 : ce que le responsable de traitement doit demander à son hébergeur <https://www.dpo-partage.fr/failles-php-decembre-2026-responsable-de-traitement-hebergeur/>
  - 2026-12-17 Piratage d’Arobases : ce que doivent faire les boutiques en ligne clientes de l’agence web après les revendications du 17 décembre 2026 <https://www.dpo-partage.fr/piratage-arobases-agence-web-boutiques-en-ligne-clientes-revendications-que-faire/>
  - 2026-12-17 Cyberattaque à Asnières-sur-Seine : ce que doivent faire les prestataires, associations et partenaires de la ville, au 17 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-asnieres-sur-seine-mairie-prestataires-associations-partenaires-que-faire/>
  - 2026-12-17 Cyberattaque Ardian : ce que doivent faire les sociétés du portefeuille et les partenaires dont les données sont chez le fonds, au 17 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-ardian-societes-portefeuille-investisseurs-partenaires-que-faire/>
  - 2026-12-17 Piratage Club Employés : ce que doivent vérifier les CSE et les entreprises clientes de la plateforme d’avantages salariés, au 17 décembre 2026 <https://www.dpo-partage.fr/piratage-club-employes-cse-entreprises-clientes-avantages-salaries-que-faire/>
  - 2026-12-17 Fuite de données Akkodis : ce que doit faire l’employeur quand un prestataire RH expose les IBAN de ses salariés, au 17 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-akkodis-iban-salaries-prestataire-employeurs-que-faire/>
  - 2026-12-17 Fuite de données Akkodis : ce que doit faire l’employeur quand un prestataire RH expose les IBAN de ses salariés, au 17 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-akkodis-iban-salaries-prestataire-employeurs-que-faire-2/>
  - 2026-12-17 Cyberattaque Nurtik : ce que doivent faire les offices de tourisme clients de la plateforme de Raccourci Agency, au 17 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-nurtik-raccourci-agency-offices-de-tourisme-que-faire/>
  - 2026-12-17 Cyberattaque Nurtik : ce que doivent faire les offices de tourisme clients de la plateforme de Raccourci Agency, au 17 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-nurtik-raccourci-agency-offices-de-tourisme-que-faire-2/>
  - 2026-12-17 Cyberattaque Primotexto : ce que doivent faire les entreprises qui envoient leurs SMS par la plateforme ou son API, au 17 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-primotexto-sms-cles-api-entreprises-clientes-que-faire/>
  - 2026-12-17 Fuite de données Yotpo : ce que doivent faire les e-commerçants qui utilisent ses avis clients et sa fidélité, au 17 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-yotpo-avis-clients-fidelite-e-commercants-que-faire/>
  - 2026-12-17 Fuite APEXX : pourquoi Ryanair et Jet2 n’ont pas le même risque <https://www.dpo-partage.fr/fuite-apexx-ryanair-jet2-perimetre-par-client/>
  - … 25 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …t; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
119 article(s) an earlier fire's agents already saw are left out.
2026-12-18 02:16Z | Nau.ch | nau.ch | de | Hacker legen Geschenkkarten lahm – auch Schweizer betroffen! → https://www.nau.ch/news/schweiz/hacker-legen-geschenkkarten-lahm-auch-schweizer-betroffen-67216714
2026-12-18 02:03Z | Swiss IT Magazine | itmagazine.ch | de | Axpo meldet Cyberangriff
2026-12-18 02:00Z | Luzerner Zeitung | luzernerzeitung.ch | de | Herzlichen Glückwunsch zum 90. Geburtstag
2026-12-17 22:04Z | Blick | blick.ch | de | Zoo Zürich: Hack bei Aleno gefährdet Besucherdaten (not among the 485 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-17 21:26Z | Blick | blick.ch | de | Mega-Cyberangriff auf Restaurants in der ganzen Schweiz → https://www.blick.ch/wirtschaft/mega-cyberangriff-auf-restaurants-in-der-ganzen-schweiz/z7hx4rp
2026-12-17 20:37Z | blue News | bluewin.ch | de | Nun trifft es Galaxus – Ransomware-Gruppe erbeutet wohl 450'000 Datensätze → https://www.bluewin.ch/de/news/schweiz/nun-trifft-es-galaxus-ransomware-gruppe-klaut-offenbar-450-000-datensaetze-li.3718291
2026-12-17 20:35Z | Watson | watson.ch | de | Digitec Galaxus angeblich gehackt – Daten von 450'000 Nutzern auf dem Spiel → https://www.watson.ch/schweiz/digital/788846764-digitec-galaxus-angeblich-gehackt-daten-von-450-000-nutzern-gestohlen
2026-12-17 20:21Z | Blick | blick.ch | fr | Une vaste cyberattaque vise les restaurants de toute la Suisse → https://www.blick.ch/fr/suisse/police-une-cyberattaque-vise-les-restaurants-de-toute-la-suisse/sm3666c
2026-12-17 18:49Z | 20 Minuten | 20min.ch | fr | Le Zoo de Zurich victime à son tour d'une cyberattaque → https://www.20min.ch/fr/story/zurich-le-zoo-de-zurich-victime-a-son-tour-d-une-cyberattaque-103687406
2026-12-17 18:33Z | Luzerner Zeitung | luzernerzeitung.ch | de | TVO: Nach Tod von Mutter & Tochter – viele Fragen in Horn weiterhin offen
2026-12-17 17:00Z | TeleZüri | telezueri.ch | de | Hackerangriff auf Zürcher Restaurants: Betrüger locken Gäste in Kreditkartenfalle
2026-12-17 16:54Z | Blick | blick.ch | de | Cyberattacken verunsichern die Schweizer Bevölkerung → https://www.blick.ch/video/aktuell/cyberattacken-haeufen-sich-was-denken-schweizer-darueber/zbpbc12
2026-12-17 16:52Z | Luzerner Zeitung | luzernerzeitung.ch | de | Luzerner Güüggali-Zunft hat mit «Diva» eine neue Zunftmeisterin
2026-12-17 16:35Z | Aarau24 | aarau24.ch | de | Cyberangriff auf Jagd- und Fischerei-Software des Kantons Solothurn
2026-12-17 16:15Z | Watson | watson.ch | de | Gefährliche Phishing-Welle betrifft Gastrobetriebe und ihre Kunden → https://www.watson.ch/digital/analyse/877245601-gefaehrliche-phishing-welle-betrifft-schweizer-gastrobetriebe-und-kunden
2026-12-17 16:10Z | Thurgauer Zeitung | thurgauerzeitung.ch | de | Cyberangriffe auf die Thurgauer Verwaltung nehmen deutlich zu
2026-12-17 16:02Z | Linth24 | linth24.ch | de | SCRJ: Hackerangriff auf SGKB Corner mit Phishing
2026-12-17 15:55Z | Nau.ch | nau.ch | de | Wirt packt aus: Hacker fordern 300 Euro von Restaurant-Gästen → https://www.nau.ch/news/schweiz/reservationssystem-von-zurcher-restaurants-gehackt-67216215
2026-12-17 15:53Z | Tages-Anzeiger | tagesanzeiger.ch | de | Hacker verschicken Betrugsmails im Namen von Winterthurer Restaurants (not among the 203 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-17 15:49Z | Watson | watson.ch | fr | Cyberattaques en Suisse: deux Russes poursuivis → https://www.watson.ch/fr/suisse/justice/171002412-deux-russes-poursuivis-pour-des-cyberattaques-en-suisse
2026-12-17 15:48Z | La Télé | latele.ch | fr | Cyberattaque aux TL : écrans, application et billetterie hors service
2026-12-17 15:19Z | Inside IT | inside-it.ch | de | Lausanner Verkehrsbetriebe von Cyberangriff ausgebremst → https://www.inside-it.ch/lausanner-verkehrsbetriebe-von-cyberangriff-ausgebremst-20261217
2026-12-17 15:18Z | Ticinonews | ticinonews.ch | it | Caso Nvidia: «Presto l'incriminazione di Alice Huang»
2026-12-17 15:13Z | NZZ | nzz.ch | de | Attacke auf Schweizer Restaurants: Kundendaten durch Cyberangriff abgeflossen (not among the 284 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-17 14:49Z | htr.ch | htr.ch | fr | Comment les hôtels peuvent-ils se protéger des cyberattaques
2026-12-17 14:40Z | Watson | watson.ch | fr | Les agents IA accélèrent les cyberattaques contre les entreprises → https://www.watson.ch/fr/suisse/cybercrime/629409557-les-agents-ia-accelerent-les-cyberattaques-contre-les-entreprises
2026-12-17 14:20Z | Corriere del Ticino | cdt.ch | it | Due russi incriminati dal Ministero pubblico della Confederazione per attacchi con ransomware
2026-12-17 14:19Z | Ticinonews | ticinonews.ch | it | Due russi incriminati dal Ministero pubblico della Confederazione per attacchi con ransomware
2026-12-17 14:04Z | Polizeiticker | polizeiticker.ch | de | Schweiz – Anklage gegen zwei mutmassliche «8Base»-Hacker → https://polizeiticker.ch/artikel/schweiz-anklage-gegen-zwei-mutmassliche-8base-hacker-298097
2026-12-17 14:04Z | blue News | bluewin.ch | fr | Les agents IA accélèrent les cyberattaques contre les entreprises → https://www.bluewin.ch/fr/infos/suisse/les-agents-ia-acc-l-rent-les-cyberattaques-contre-les-entreprises-li.3717913
2026-12-17 13:57Z | ICTjournal | ictjournal.ch | fr | Record de cyberattaques signalées en Suisse, les agents IA aggravent la menace → https://www.ictjournal.ch/news/2026-12-17/record-de-cyberattaques-signalees-en-suisse-les-agents-ia-aggravent-la-menace
2026-12-17 13:35Z | Tages-Anzeiger | tagesanzeiger.ch | de | Michel Péclard zum Hackerangriff auf Zürcher Restaurants: «Wir setzen wieder aufs Telefon» (not among the 203 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-17 13:15Z | wundo.ch | wundo.ch | de | Hacker greifen die Skischule am Pizol an
2026-12-17 13:10Z | Unfallmeldungen.ch | unfallmeldungen.ch | de | Bern BE: Anklage gegen russische Cyber-Erpresser → https://unfallmeldungen.ch/2026/12/17/bern-be-anklage-gegen-russische-cyber-erpresser/
2026-12-17 10:49Z | Tsüri | tsri.ch | de | Kronenhalle, Anoah und Co.: Hackerangriff trifft Zürcher Restaurants → https://tsri.ch/a/kronenhalle-anoah-und-co-hackerangriff-trifft-zuercher-restaurants
2026-12-17 10:33Z | hockeyfans.ch | hockeyfans.ch | de | Hackerangriff beim SCRJ
2026-12-17 10:22Z | www.bote.ch | bote.ch | de | Grosser Hackerangriff: KKL, EVZ und viele Restaurants betroffen → https://www.bote.ch/nachrichten/zentralschweiz/hackerangriff-auf-aleno-trifft-kkl-evz-und-viele-restaurants-art-1737724
2026-12-17 10:13Z | Le Temps | letemps.ch | it | «È un'escalation significativa»: rivelazioni su un attacco russo in Gran Bretagna mentre Vladimir Putin interviene davanti al G20 (not among the 492 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-17 09:36Z | Basler Zeitung | bazonline.ch | de | Hack bei Reservationsplattform: Basler Wirtin warnt 300 Gäste vor Betrugsmasche (not among the 42 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-17 09:25Z | Berner Zeitung | bernerzeitung.ch | de | Phishing-Versuche nach Sicherheitslücke: Reservationssystem Aleno gehackt: Viele Restaurants betroffen → https://www.bernerzeitung.ch/hackerangriff-auf-aleno-restaurants-warnen-vor-phishing-350131815205
2026-12-17 09:10Z | Berner Zeitung | bernerzeitung.ch | de | Wegen Cyberangriff: Kurz vor Weihnachten fällt der Webshop von Kambly aus → https://www.bernerzeitung.ch/cyberangriff-auf-kambly-webshop-in-trubschachen-offline-128350344897
2026-12-17 08:53Z | 20 Minuten | 20min.ch | de | Aleno gehackt: Péclard warnt vor falschen Reservationsbestätigungen per E-Mail (not among the 373 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-17 08:48Z | Ticinonews | ticinonews.ch | it | Therabody, Inc. richiama i caricabatterie Theragun G4PRO a causa del rischio di incendio
2026-12-17 08:30Z | s2pmag | s2pmag.ch | fr | Actualité high-tech du 17 décembre 2026 : la Suisse en alerte face aux cyberattaques IA, Google renforce la sécurité et les smartphones se tournent vers le recyclage
2026-12-17 07:13Z | Sarganserländer | sarganserlaender.ch | de | Hacker greifen Skischulen Pizol und Flumserberg an – Kundendaten wohl betroffen

# Victim channels behind covered incidents — 4 changed of 13 watched (0 seeded, 0 unreadable, 9 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844
entries 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · +27/−4 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + description: "Bulletin ID: HCSEC-2026-64 Publication Date: December 7, 2026 Updated Date: December 17, 2026 December 17, 2026 (20:22 UTC) We are providing an update on our findings related to the HCP Terraform platform (
  + **Updated Date:** December 17, 2026
  + url: https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-17-2026/78844
  + date_modified: "2026-12-17" # meta datemodified
  + We are providing an update on our findings related to the HCP Terraform platform (previously known as Terraform Cloud or Terraform SaaS).
  + We identified evidence of two attack paths occurring during overlapping time periods:
  + **December 17, 2026 (20:22 UTC)**
  + **Our investigation into HCP Terraform customer data access is now complete. We have found no evidence that customer data within the HCP Terraform platform was accessed through a compromise of the platform or its cryptog
  + … 19 more added lines (read the cached page)

## https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/
entries 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · +1/−4 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + - [Apps](https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/ "Apps")

## https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/zerobytes-a-l-origine-du-vol-de-donnees-du-fisc-revendique-un-piratage-de-donnees-visant-l-education-nationale-fin-juillet_8152235.html
entries 2026-08-15/france-dgfip-tax-authority-credential-intrusion · +6/−0 lines since 2026-12-17T0355Z-intel (2026-12-17)
  + -
  + audio La cryptographie sur un fil : est-elle menacée par l'IA ?
  + Le syndicat mixte Gironde numérique visé par une cyberattaque, les pirates revendiquent le vol de plus de 200 000 fichiers
  + Trois hommes mis en examen dans l'enquête sur Brixhub, un moteur de recherche illicite qui revend des données personnelles volées
  + "On a eu un sous-investissement en cybersécurité pendant des années", explique un spécialiste après le piratage du CHU de Bordeaux
  + Les données de près de quatre millions de personnes concernées par le piratage du CHU de Bordeaux fin novembre

## https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten
entries 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · +1/−1 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + ## Stand: 17.12.2026

Home-region incident entries of the last 72 h that cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania (operation dystopia akira takedown)
- 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long (swiss wastewater plant office network compromise)
- 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting (btee awhm developer hosting intrusion)
- 2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms (axpo cyberattack)
- 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack (transports publics lausannois cyberattack)

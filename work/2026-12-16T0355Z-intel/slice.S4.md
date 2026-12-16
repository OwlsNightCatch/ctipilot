# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 16 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bitdefender-threat-debrief — Bitdefender Business Insights (Threat Debrief) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bitdefender.com/en-us/blog/businessinsights/ · feed https://www.bitdefender.com/nuxt/api/en-us/rss/businessinsights/
probe: new, 2 unseen in-window item(s)
  - 2026-12-15 Surviving NemesIIS Is Only Phase One <https://www.bitdefender.com/en-us/blog/businessinsights/surviving-nemesiis-is-phase-one>
  - 2026-12-15 Pendlock: A Rust Implant That Only Unlocks for Its Victim <https://www.bitdefender.com/en-us/blog/businessinsights/pendlock-rust-implant-malware-research>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 10 unseen in-window item(s)
  - 2026-12-15 Hackers breach Redsys payment gateway, 500,000 credit cards exposed <https://www.bleepingcomputer.com/news/security/hackers-breach-redsys-payment-gateway-500-000-credit-cards-exposed/>
  - 2026-12-15 AI-powered attack hijacked DEUTZ SerDia updates to push infostealer <https://www.bleepingcomputer.com/news/security/ai-powered-attack-hijacked-deutz-serdia-updates-to-push-infostealer/> [covered? serdia → 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential (publisher not cited, dated after its last update)]
  - 2026-12-15 Phishing kit hijacks 2,800 Microsoft 365 accounts in automated attacks <https://www.bleepingcomputer.com/news/security/hostile-harbor-phishing-kit-hijacks-microsoft-365-accounts-in-seconds/>
  - 2026-12-15 Trend Micro discloses data breach after NemesIIS attacks <https://www.bleepingcomputer.com/news/security/trend-micro-discloses-data-breach-after-nemesiis-attacks/>
  - 2026-12-15 Cloud security: Credentials can be rotated, but trust can't <https://www.bleepingcomputer.com/news/security/cloud-security-credentials-can-be-rotated-but-trust-cant/>
  - 2026-12-15 Woolworths reports $180 million sales loss after cyberattacks <https://www.bleepingcomputer.com/news/security/woolworths-reports-180-million-sales-loss-after-cyberattacks/>
  - 2026-12-15 Microsoft warns of freezes, performance issues on PCs without TPM <https://www.bleepingcomputer.com/news/microsoft/microsoft-warns-of-performance-issues-after-november-windows-updates/>
  - 2026-12-15 Hackers automate NemesIIS exploitation with self-spreading malware <https://www.bleepingcomputer.com/news/security/hackers-automate-nemesiis-exploitation-with-self-spreading-malware/>
  - 2026-12-15 Microsoft pushes emergency hotpatch for Windows startup issues <https://www.bleepingcomputer.com/news/microsoft/microsoft-releases-out-of-band-hotpatch-to-fix-windows-startup-issues/>
  - 2026-12-15 Barnes & Noble discloses data breach exposing customer info <https://www.bleepingcomputer.com/news/security/barnes-and-noble-discloses-data-breach-exposing-customer-info/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cnil-fr — CNIL France [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.cnil.fr/fr/actualites · feed https://www.cnil.fr/rss · recipe `url --direct https://www.cnil.fr/fr/actualites`
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Rapport social unique <https://www.cnil.fr/fr/rapport-social-unique>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-15 Proton VPN to appeal Spanish court order requiring mass blocking <https://cyberinsider.com/proton-vpn-laliga-mass-blocking-ruling/>
  - 2026-12-15 Signal source code audit challenges user metadata privacy claims <https://cyberinsider.com/signal-privacy-audit-user-metadata-exposure/>
  - 2026-12-15 iOS 27.3 reintroduces IP address leak in iCloud Private Relay <https://cyberinsider.com/ios-27-3-icloud-private-relay-ip-leak/>
  - 2026-12-15 EFF launches browser extension to block Google and Bing AI summaries <https://cyberinsider.com/eff-just-the-links-disable-google-bing-ai-summaries/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 29 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 7 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items databreaches-net` lists them)
  - 2026-12-15 Praxis EMR Listed by Three Threat Groups <https://databreaches.net/2026/12/15/praxis-emr-listed-by-three-threat-groups/>
  - 2026-12-15 IT impersonators hack Austin Health and other key Victorian health services <https://databreaches.net/2026/12/15/it-impersonators-hack-austin-health-and-other-key-victorian-health-services/>
  - 2026-12-15 Suspected cyber incident disrupts Bothwell patient portal in Missouri <https://databreaches.net/2026/12/15/suspected-cyber-incident-disrupts-bothwell-patient-portal-in-missouri/>
  - 2026-12-15 Insurance giants MetLife and Mutual of Omaha reveal breaches <https://databreaches.net/2026/12/15/insurance-giants-metlife-and-mutual-of-omaha-reveal-breaches/>
  - 2026-12-15 Cyberattack on Spanish payment platform may have exposed data from 500,000 bank cards <https://databreaches.net/2026/12/15/cyberattack-on-spanish-payment-platform-may-have-exposed-data-from-500000-bank-cards/>
  - 2026-12-15 Nine state Affordable Care Act marketplaces went down amid possible cyberattack <https://databreaches.net/2026/12/15/nine-state-affordable-care-act-marketplaces-went-down-amid-possible-cyberattack/>
  - 2026-12-15 U.S. v. Amazon.com, Inc.: Stipulated Order For Permanent Injunction, Civil Penalty Judgment, and Other Relief <https://databreaches.net/2026/12/15/u-s-v-amazon-com-inc-stipulated-order-for-permanent-injunction-civil-penalty-judgment-and-other-relief/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## troyhunt — Troy Hunt — Have I Been Pwned [standard/active, new, lookback 26 h, rss, rel B]
url https://www.troyhunt.com/ · feed https://feeds.feedburner.com/TroyHunt
probe: new, 2 unseen in-window item(s)
  - 2026-12-15 Introducing Pwned Rewind: Your Data Breach History in Review <https://www.troyhunt.com/introducing-pwned-rewind-your-data-breach-history-in-review/>
  - 2026-12-15 Weekly Update 534: Live from Vienna, all the week’s data breaches <https://www.troyhunt.com/weekly-update-534/>
notes …admiralty audit: B — original first-hand breach research (HIBP), high reputation; weekly video roundups are low IOC/TTP density but that does not lower the source-reliability letter. No status change.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 18 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items frenchbreaches` lists them)
  - 2026-12-16 Scalingo <https://frenchbreaches.com/alertes/scalingo-mxpkqq6xccje3iok4ve>
  - 2026-12-16 Le Paradis du Fruit (via La Bonne App) <https://frenchbreaches.com/alertes/le-paradis-du-fruit-via-la-bonne-app-mxpd50h97sek9oo1ywd>
  - 2026-12-16 Volfoni (via La Bonne App) <https://frenchbreaches.com/alertes/volfoni-via-la-bonne-app-mxpd2xf7h53scco4d67>
  - 2026-12-16 Léon (via La Bonne App) <https://frenchbreaches.com/alertes/l-on-via-la-bonne-app-mxpcw80o8bjo35ndt6h>
  - 2026-12-16 Au Bureau (via La Bonne App) <https://frenchbreaches.com/alertes/au-bureau-via-la-bonne-app-mxpcub90t0tsgryrsy>
  - 2026-12-16 Hippopotamus (via La Bonne App) <https://frenchbreaches.com/alertes/hippopotamus-via-la-bonne-app-mxpcqfhhlvt84wfpxg>
  - 2026-12-16 Darjeeling (via Yotpo) <https://frenchbreaches.com/alertes/darjeeling-via-yotpo-mxpcdtjlj0kwix93av>
  - 2026-12-16 Office de tourisme Belledonne-Chartreuse (via Nurtik) <https://frenchbreaches.com/alertes/office-de-tourisme-belledonne-chartreuse-via-nurtik-mxpc2sbcku2ucbx425>
  - 2026-12-16 Office de tourisme de Bénodet (via Nurtik) <https://frenchbreaches.com/alertes/office-de-tourisme-de-b-nodet-via-nurtik-mxpbzmh0y484xfljd6>
  - 2026-12-16 Office de tourisme du Pays Bigouden (via Nurtik) <https://frenchbreaches.com/alertes/office-de-tourisme-du-pays-bigouden-via-nurtik-mxpbwrlqt4c4vg9341o>
  - 2026-12-16 Nurtik <https://frenchbreaches.com/alertes/nurtik-mxpbs5d9hk656pkrp8n>
  - 2026-12-15 SWICA <https://frenchbreaches.com/alertes/swica-mxpajze2ksg7ujr0mmd>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-16 ジョーシスへの不正アクセスとコロプラへの波及についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/16/091043>
  - 2026-12-15 ランサムギャングAkiraに対する国際共同摘発についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/15/232754>
  - 2026-12-15 AIで脆弱性を探すグループ「0day Rubbish」と探索基盤「Plumb」についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/15/232507>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-15T13:55Z: read the listing for what the source published between the lookback start and then
  - 2026-12-16 Marbres & Design : fuite revendiquée visant 12 300 personnes <https://fuitesinfos.fr/article/2026-12-11-marbres-et-design>
  - 2026-12-16 CNEH : fuite revendiquée portant sur la paie de ses salariés et stagiaires <https://fuitesinfos.fr/article/2026-09-30-cneh>
  - 2026-12-16 Piz'wich : fuite revendiquée visant 151 personnes de son usine des Vosges <https://fuitesinfos.fr/article/2026-11-19-piz-wich>
  - 2026-12-16 Nurtik : fuite de données touchant les contacts d'offices de tourisme <https://fuitesinfos.fr/article/2026-12-14-nurtik>
  - 2026-12-15 Darjeeling : fuite de données chez Yotpo, son prestataire d'avis clients <https://fuitesinfos.fr/article/2026-12-16-darjeeling>
  - 2026-12-15 Cdiscount : fuite de données portant sur les mots de passe de clients <https://fuitesinfos.fr/article/2026-12-15-cdiscount>
  - 2026-12-15 Sensilab : fuite de données après le piratage de son prestataire Yotpo <https://fuitesinfos.fr/article/2026-12-15-sensilab>
  - 2026-12-15 FLOA : noms et IBAN de clients extraits lors d'une cyberattaque <https://fuitesinfos.fr/article/2026-12-15-floa>
  - 2026-12-15 Cotral Lab : cyberattaque et extranet client MyCotral suspendu <https://fuitesinfos.fr/article/2026-12-15-cotral-lab>
  - 2026-12-15 Alpine Hearing Protection : fuite de données après le piratage d'un prestataire <https://fuitesinfos.fr/article/2026-12-14-alpine-hearing-protection>
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 17 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-15 ☕️ [MàJ] Cybersécurité (NIS2) : le projet de loi Résilience définitivement adopté au Parlement <https://next.ink/brief-article/cybersecurite-le-projet-de-loi-resilience-passe-letape-de-la-commission-mixte-paritaire/>
  - 2026-12-15 Les OS 27.3 d’Apple sont là, Siri AI veut faire la preuve de son utilité <https://next.ink/274146/les-os-27-3-dapple-sont-la-siri-ai-veut-faire-la-preuve-de-son-utilite/>
  - 2026-12-15 Fujifilm et Ricoh mettent en garde contre les firmwares d’appareils photo bricolés à l’IA <https://next.ink/274141/fujifilm-et-ricoh-mettent-en-garde-contre-les-firmwares-dappareils-photo-bricoles-a-lia/>
  - 2026-12-15 ☕️ Mistral emprunte 229 millions d’euros avec garantie de l’État pour son cluster des Ulis <https://next.ink/brief-article/mistral-emprunte-229-millions-deuros-avec-garantie-de-letat-pour-son-cluster-des-ulis/>
  - … 13 more: `python3 tools/plan_sweep.py <run-id> --items next-ink`
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 10 unseen in-window item(s)
  - 2026-12-15 Micron 2400A NVMe SSD: Leistungseinbruch nach 65.535 Betriebsstunden <https://borncity.com/blog/2026/12/16/micron-2400a-nvme-ssd-leistungseinbruch-nach-65-535-betriebsstunden/>
  - 2026-12-15 VirtualBox 7.2.24 freigegeben <https://borncity.com/blog/2026/12/16/virtualbox-7-2-24-freigegeben/>
  - 2026-12-15 Von Deepfakes bis zur Helpdesk-Identitätsfälschung: Die Verifizierung ist entscheidend <https://borncity.com/blog/2026/12/15/von-deepfakes-bis-zur-helpdesk-identitaetsfaelschung-die-verifizierung-ist-entscheidend/>
  - 2026-12-15 Apple veröffentlicht iOS 27.3 und patzt dabei <https://borncity.com/blog/2026/12/15/apple-veroeffentlicht-ios-27-3-und-patzt-dabei/>
  - 2026-12-15 Sicherheits-News zum 15.12.2026 <https://borncity.com/blog/2026/12/15/sicherheits-news-zum-15-12-2026/>
  - 2026-12-15 IIS-Nightmare: Wurm und Malware zielen auf IIS-Schwachstelle; NASA und Trend Micro tangiert <https://borncity.com/blog/2026/12/15/iis-nightmare-microsoft-informiert-wurm-und-malware-agieren-und-trend-micro-tangiert/>
  - 2026-12-15 Fix für Microsoft 365 Aktivierungs- und Read-Only-Bug (15.12.2026) <https://borncity.com/blog/2026/12/15/fix-fuer-microsoft-365-aktivierungs-und-read-only-bug-15-12-2026/>
  - 2026-12-15 KI-gestützter Supply-Chain-Angriff über DEUTZ AG-Software <https://borncity.com/blog/2026/12/15/ki-gestuetzter-supply-chain-angriff-ueber-deutz-ag-software/>
  - 2026-12-15 Entwickler entlassen; Hat Oracle Virtualbox gekillt? <https://borncity.com/blog/2026/12/15/entwickler-entlassen-hat-oracle-virtualbox-gekillt/>
  - 2026-12-15 Windows News: FAQ zum VBScript-Exit, Support-Ende, Verlust des BIOS- und HyperV 1.0-Supports <https://borncity.com/blog/2026/12/15/windows-news-faq-zum-vbscript-exit-support-ende-verlust-des-bios-und-hyperv-1-0-supports/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.cyberdaily.au/security · feed https://www.cyberdaily.au/security?format=feed&type=rss
probe: new, 7 unseen in-window item(s)
  - 2026-12-16 Exclusive: Cabrini Health investigating cyber incident following 2027 Dataleaks hack claims <https://www.cyberdaily.au/security/14599-exclusive-cabrini-health-investigating-cyber-incident-following-2027-dataleaks-hack-claims>
  - 2026-12-16 TAFE NSW says student and staff data breached in cyber security incident <https://www.cyberdaily.au/security/14598-tafe-nsw-says-student-and-staff-data-breached-in-cyber-security-incident>
  - 2026-12-16 NSW Police confirms third-party data breach impacting “insurance matters” <https://www.cyberdaily.au/security/14597-nsw-police-confirms-third-party-data-breach-impacting-insurance-matters>
  - 2026-12-16 Op-Ed: The most intimate of confidences – when reproductive privacy becomes public <https://www.cyberdaily.au/security/14596-op-ed-the-most-intimate-of-confidences-when-reproductive-privacy-becomes-public>
  - 2026-12-16 Outages cost Australians $3.5bn as customers threaten to walk <https://www.cyberdaily.au/security/14594-outages-cost-australians-3-5-billion-as-customers-threaten-to-walk>
  - 2026-12-16 Australian Finance Group’s CRM taken offline following cyber incident <https://www.cyberdaily.au/security/14593-australian-finance-group-s-crm-taken-offline-following-cyber-incident>
  - 2026-12-16 nib confirms World Nomads cyber incident, service taken offline <https://www.cyberdaily.au/security/14592-nib-confirms-world-nomads-cyber-incident-service-taken-offline>
notes …record every fire instead of waiting for rotation (13 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/`
probe: new, 3 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  LIVE SVIZZERA 14 ore Attacco informatico, bloccati i servizi digitali per caccia e pesca in sei cantoni <https://www.tio.ch/svizzera/attualita/1968756/servizi-sistema-caccia-pesca-cantoni-canton-attacco>
  -  thomas aeschi <https://www.tio.ch/temi/thomas-aeschi>
  -  calcio svizzero <https://www.tio.ch/temi/calcio-svizzero>
notes …set so the planner probes this record mechanically, tested live: the topic page's links read as an undated sitemap: after the first read only new links show, every article of the topic being on point.

## infostealers-hudson-rock — InfoStealers (Hudson Rock threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.infostealers.com/ · feed https://www.infostealers.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 NemesIIS Global Response: After the exploit, the work begins. <https://www.infostealers.com/article/nemesiis-global-response-after-the-exploit-the-work-begins/>
notes …lymarket/DebugBear script analysis appeared within hours); the direct dated feed https://www.infostealers.com/feed/ returned 8 items in the run. Candidate: promote to active after 3 contributing runs.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-15 Artex : quand l’intrusion devient une chaîne d’assemblage <https://www.lemagit.fr/actualites/366655823/Artex-quand-lintrusion-devient-une-chaine-dassemblage> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (publisher not cited, dated after its last update)]
  - 2026-12-15 Relate : Neo4j mise sur une base de données graphes à destination des agents IA <https://www.lemagit.fr/actualites/366655807/Relate-Neo4j-mise-sur-une-base-de-donnees-graphes-a-destination-des-agents-IA>
  - 2026-12-15 NemesIIS : après les rançongiciels, place au ver <https://www.lemagit.fr/actualites/366655822/NemesIIS-apres-les-rancongiciels-place-au-ver>
  - 2026-12-15 Dossier re:Invent26 : AWS veut démontrer qu’il est davantage un artisan de l’IA <https://www.lemagit.fr/essentialguide/Dossier-reInvent26-AWS-veut-demontrer-quil-est-davantage-un-artisan-de-lIA>
  - 2026-12-15 GPT-6.3 Astra : OpenAI doit à nouveau faire ses preuves <https://www.lemagit.fr/actualites/366655885/GPT-63-Astra-OpenAI-doit-a-nouveau-faire-ses-preuves>
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-16 Vibe coding en entreprise : ce que le DPO encadre après les 30 000 applications internes d’Uber <https://www.dpo-partage.fr/vibe-coding-en-entreprise-rgpd-applications-internes/>
  - 2026-12-16 Caviarder un PDF : pourquoi un rectangle noir ne suffit pas avant de répondre à une demande d’accès <https://www.dpo-partage.fr/caviarder-un-pdf-rectangle-noir-droit-acces/>
  - 2026-12-15 Fuite de données DomiFa : comment les CCAS peuvent prévenir les personnes concernées <https://www.dpo-partage.fr/fuite-donnees-domifa-ccas-informer-personnes/>
notes …t; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
108 article(s) an earlier fire's agents already saw are left out.
2026-12-15 21:07Z | 20 Minuten | 20min.ch | fr | Cyberattaque: Six cantons désactivent l'app de gestion de la pêche et de la chasse → https://www.20min.ch/fr/story/apres-une-cyberattaque-pecheurs-et-chasseurs-forces-de-revenir-a-la-paperasse-103685906
2026-12-15 19:57Z | Le Temps | letemps.ch | de | Der Hackerangriff auf Nestlé erreicht mit den ersten Klagen in den USA eine neue Dimension → https://www.letemps.ch/de/cyber/cybersicherheit/der-hackerangriff-auf-nestle-erreicht-mit-den-ersten-klagen-in-den-usa-eine-neue-dimension
2026-12-15 18:05Z | Plattform J | plattformj.ch | de | Auch Kanton Bern betroffen - Cyberattacke auf Ämter für Fischerei und Jagd
2026-12-15 17:44Z | SRF | srf.ch | de | Rekord: Zunahme der Cyberangriffe im November in der Schweiz → https://www.srf.ch/news/wirtschaft/zunehmender-einsatz-von-ki-bund-verzeichnet-im-november-rekord-bei-den-cyberangriffen
2026-12-15 15:53Z | Watson | watson.ch | fr | Artex, l'outil IA qui faire craindre une «hackpocalypse» en Suisse → https://www.watson.ch/fr/suisse/technologie/574258249-artex-l-outil-ia-qui-pirate-la-suisse [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (publisher not cited, dated after its last update)]
2026-12-15 15:47Z | Linth24 | linth24.ch | de | Cyberangriff auf Dienste für Jagd und Fischerei
2026-12-15 15:43Z | The Cryptonomist | cryptonomist.ch | it | Attacco hacker a Sainsbury's: dati clienti forse esposti → https://cryptonomist.ch/2026/12/15/attacco-hacker-a-sainsburys/
2026-12-15 15:27Z | Berner Zeitung | bernerzeitung.ch | de | Cyberangriff auf Solothurner Jagd- und Fischerei-Software abgewehrt → https://www.bernerzeitung.ch/kanton-solothurn-cyberangriff-auf-jagd-und-fischerei-827639581663
2026-12-15 15:27Z | Der Schweizer Bauer | schweizerbauer.ch | de | Cyberangriff auf die Fenaco
2026-12-15 15:13Z | The Cryptonomist | cryptonomist.ch | it | L’attacco hacker a MetLife espone i dati dei clienti USA, ma i benefit continuano → https://cryptonomist.ch/2026/12/15/attacco-hacker-a-metlife/
2026-12-15 15:09Z | Inside IT | inside-it.ch | de | Bacs verzeichnet Rekord bei Meldungen zu Cyberangriffen → https://www.inside-it.ch/bacs-verzeichnet-rekord-bei-meldungen-zu-cyberangriffen-20261215
2026-12-15 14:57Z | zentralplus | zentralplus.ch | de | Cyberangriff trifft sechs Kantone → https://www.zentralplus.ch/news/cyberangriff-trifft-sechs-kantone-2918719/
2026-12-15 14:35Z | Inside IT | inside-it.ch | de | Kantone nehmen nach Cyberangriff Fischerei- und Jagdverwaltung vom Netz → https://www.inside-it.ch/kantone-nehmen-nach-cyberangriff-fischerei-und-jagdverwaltung-vom-netz-20261215
2026-12-15 14:25Z | NZZ | nzz.ch | de | Mit Schweizer Hilfe: Polizei nimmt Mitglied der Hackergruppe Akira in Rumänien fest → https://www.nzz.ch/schweiz/die-polizei-geht-in-einer-grossen-aktion-gegen-die-beruechtigte-hackergruppe-akira-vor-auch-dank-der-schweiz-kommt-es-zu-einer-verhaftung-ld.10092992
2026-12-15 14:13Z | GMX | gmx.ch | de | Hackerangriff auf Zahlungsdienstleister: Tausende Reisende betroffen
2026-12-15 13:10Z | Ticinonline | tio.ch | it | Attacco informatico, bloccati i servizi digitali per caccia e pesca in sei cantoni → https://www.tio.ch/svizzera/attualita/1968756/servizi-sistema-caccia-pesca-cantoni-canton-attacco
2026-12-15 13:05Z | blue News | bluewin.ch | it | Software caccia e pesca fuori servizio in sei cantoni nella Svizzera tedesca → https://www.bluewin.ch/it/digitale/software-caccia-e-pesca-fuori-servizio-in-sei-cantoni-nella-svizzera-tedesca-li.3712456
2026-12-15 12:42Z | htr.ch | htr.ch | de | Laudinella Group warnt Gäste nach Cyberangriff
2026-12-15 12:22Z | NZZ | nzz.ch | de | Die neuesten Meldungen aus der Wirtschaft. (not among the 284 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-15 12:21Z | stgallen24 | stgallen24.ch | de | Cyberangriff trifft Fischer und Jäger: Kanton bietet Zwischenlösung
2026-12-15 12:00Z | wundo.ch | wundo.ch | de | Cyberangriff auf die Fischerei- und Jagdverwaltung
2026-12-15 11:41Z | Herisau24 | herisau24.ch | de | St. Galler Amt für Fischerei und Jagd von Cyberangriff betroffen
2026-12-15 11:35Z | SWI swissinfo.ch | swissinfo.ch | de | St. Galler Amt für Fischerei und Jagd von Cyberangriff betroffen → https://www.swissinfo.ch/ger/st%2e-galler-amt-f%c3%bcr-fischerei-und-jagd-von-cyberangriff-betroffen/92544312
2026-12-15 11:25Z | Nau | nau.ch | de | Ämter für Fischerei und Jagd von Cyberangriff betroffen → https://www.nau.ch/politik/bundeshaus/amter-fur-fischerei-und-jagd-von-cyberangriff-betroffen-67215573
2026-12-15 11:13Z | Le Temps | letemps.ch | de | «Trennen Sie alles vom Internet, was möglich ist»: KI wird zur grossen Bedrohung für die Cybersicherheit und löst eine Welle der Panik aus, die auch die Schweiz erfasst (not among the 477 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-15 11:08Z | St. Galler Tagblatt | tagblatt.ch | de | Cyberangriff legt Fischerei- und Jagdsystem lahm
2026-12-15 11:08Z | Aargauer Zeitung | aargauerzeitung.ch | de | Cyberangriff legt Fischerei- und Jagdsystem lahm
2026-12-15 11:06Z | Aargauer Zeitung | aargauerzeitung.ch | de | Cyberangriff: Abacus hat Datenverschlüsselung verhindert und Lösegeld verweigert
2026-12-15 10:43Z | stgallen24 | stgallen24.ch | de | Cyberangriff trifft Fischer und Jäger
2026-12-15 10:40Z | SWI swissinfo.ch | swissinfo.ch | de | Cyberangriff auf Jagd- und Fischerei-Software des Kantons Solothurn (not among the 1460 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-15 10:37Z | 20 Minuten | 20min.ch | de | Webshop, App, Wildbuch: Nach Hackerangriff sind Fischerei und Jagd in 6 Kantonen offline (not among the 337 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-15 10:36Z | Watson | watson.ch | de | Cyberangriff legt System für Fischerei und Jagd in Schwyz lahm → https://www.watson.ch/digital/datenschutz/255357845-cyberangriff-legt-system-fuer-fischerei-und-jagd-in-schwyz-lahm
2026-12-15 10:36Z | Watson | watson.ch | de | Hacker legen St. Galler Jagd- und Fischereidienste lahm – Datenabfluss unklar (not among the 423 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-15 10:36Z | Finanzen.ch | finanzen.ch | de | Munich Re-Aktie in Grün: Konzern fährt zentrale IT-Systeme nach Cyberattacke wieder hoch → https://www.finanzen.ch/nachrichten/aktien/munich-re-aktie-in-gruen-konzern-fahrt-zentrale-it-systeme-nach-cyberattacke-wieder-hoch-1036841986
2026-12-15 10:35Z | St. Galler Nachrichten | st-galler-nachrichten.ch | de | Kanton St. Gallen: Cyberangriff legt Fischerei- und Jagdsystem lahm (not among the 1424 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-15 10:34Z | Solothurner Zeitung | solothurnerzeitung.ch | de | Cyberangriff legt Jagd- und Fischereisystem lahm – keine neuen Patente möglich
2026-12-15 10:18Z | LEADER Digital | leaderdigital.ch | de | Cyberangriff trifft sechs Kantone – Datenschützer mahnten schon 2021
2026-12-15 09:11Z | Watson | watson.ch | de | Feldschlösschen, Swica und ein Grosskonzern: Das sind die neuesten Hacking-Opfer → https://www.watson.ch/digital/datenschutz/793682601-feldschloesschen-swica-und-deloitte-wurden-gehackt
2026-12-15 07:36Z | Nau | nau.ch | de | Detailhändler Woolworths nach Cyberangriff beeinträchtigt → https://www.nau.ch/news/wirtschaft/detailhandler-woolworths-nach-cyberangriff-beeintrachtigt-67215418
2026-12-15 07:00Z | DCOD Cybersécurité | dcod.ch | fr | Cyberattaques : 12 piratages d’ampleur du 15 décembre 2026 (dont LG Energy Solution)
2026-12-15 06:05Z | 24 Heures | 24heures.ch | fr | Woolworths paralysé par une cyberattaque massive, des millions de clients touchés → https://www.24heures.ch/woolworths-une-cyberattaque-paralyse-le-geant-australien-319474032183
2026-12-16 03:39Z | ici.fr | ici.fr | fr | Cyberattaque : le site Cdiscount visé, des données personnelles volées
2026-12-16 03:30Z | FrenchBreaches | frenchbreaches.com | fr | Scalingo piraté : les données de clients compromises → https://frenchbreaches.com/alertes/scalingo-cyberattaque-fuite-donnees-clients-decembre-2026-mxpkqq6xccje3iok4ve
2026-12-16 03:27Z | Notebookcheck.it | notebookcheck.it | it | Dopo Nvidia, la banda di ransomware afferma ora di aver violato i sistemi di Intel
2026-12-16 03:25Z | Notebookcheck.fr | notebookcheck.biz | fr | Après Nvidia, un groupe de cybercriminels spécialisé dans les rançongiciels affirme avoir piraté Intel

# Victim channels behind covered incidents — 2 changed of 17 watched (0 seeded, 0 unreadable, 13 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844
entries 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · +41/−4 lines since 2026-12-15T0355Z-intel (2026-12-15)
  + description: "Bulletin ID: HCSEC-2026-64 Publication Date: December 7, 2026 Updated Date: December 15, 2026 December 15, 2026 (05:33 UTC) We are providing an update on the HCP Terraform environment (previously known as T
  + **Updated Date:** December 15, 2026
  + url: https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-15-2026/78844
  + date_modified: "2026-12-15" # meta datemodified
  + **December 15, 2026 (05:33 UTC)**
  + We have fully restored service of HCP Terraform and customers can resume operations.
  + **Required Customer Actions:**
  + To support a controlled resumption of operations following the service suspension, we have turned off auto-apply on all runs and workspaces. This will allow customers to resume operations at their discretion.
  + … 33 more added lines (read the cached page)

## https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten
entries 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · +1/−1 lines since 2026-12-15T0355Z-intel (2026-12-15)
  + ## Stand: 15.12.2026

Re-rendered (re-seeded, not compared): https://infomaniakstatus.com/fr/l1jPWM4PEW (2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily); https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack)

Home-region incident entries of the last 72 h that cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania (operation dystopia akira takedown)

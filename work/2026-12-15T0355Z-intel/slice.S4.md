# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 17 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bitdefender-threat-debrief — Bitdefender Business Insights (Threat Debrief) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bitdefender.com/en-us/blog/businessinsights/ · feed https://www.bitdefender.com/nuxt/api/en-us/rss/businessinsights/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Bitdefender Supports Europol Takedown of Akira Ransomware Infrastructure <https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-supports-europol-takedown-of-akira-ransomware-infrastructure>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 10 unseen in-window item(s)
  - 2026-12-14 Hackers poison Popup Maker plugin feed to backdoor WordPress websites <https://www.bleepingcomputer.com/news/security/hackers-poison-popup-maker-plugin-feed-to-backdoor-wordpress-websites/>
  - 2026-12-14 Official Windows Mailbird installer compromised to push malware <https://www.bleepingcomputer.com/news/security/official-windows-mailbird-installer-compromised-to-push-malware/>
  - 2026-12-14 Critical Python fastcore flaw unpatched 5 months after disclosure <https://www.bleepingcomputer.com/news/security/critical-python-fastcore-flaw-unpatched-5-months-after-disclosure/>
  - 2026-12-14 Akira ransomware disrupted in global takedown of 300 servers, domains <https://www.bleepingcomputer.com/news/security/akira-ransomware-disrupted-in-global-takedown-of-300-servers-domains/>
  - 2026-12-14 Backup is now a security control: Building the 2027 MSP stack <https://www.bleepingcomputer.com/news/security/backup-is-now-a-security-control-building-the-2027-msp-stack/>
  - 2026-12-14 Microsoft 365 flaw let hackers spoof 100+ brands in phishing emails <https://www.bleepingcomputer.com/news/security/microsoft-365-flaw-let-hackers-spoof-100-plus-brands-in-phishing-emails/>
  - 2026-12-14 Microsoft: Windows Server 2016 reaches end of support next month <https://www.bleepingcomputer.com/news/microsoft/microsoft-windows-server-2016-reaches-end-of-support-next-month/>
  - 2026-12-14 Microsoft says December security updates may fail on some PCs <https://www.bleepingcomputer.com/news/microsoft/microsoft-says-december-windows-updates-may-fail-on-some-pcs/>
  - 2026-12-14 Deloitte discloses data breach affecting employee payroll info <https://www.bleepingcomputer.com/news/security/deloitte-discloses-data-breach-affecting-employee-payroll-info/>
  - 2026-12-14 Microsoft releases emergency fix for Windows Bluetooth issues <https://www.bleepingcomputer.com/news/microsoft/microsoft-releases-emergency-fix-for-windows-bluetooth-issues/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cnil-fr — CNIL France [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.cnil.fr/fr/actualites · feed https://www.cnil.fr/rss · recipe `url --direct https://www.cnil.fr/fr/actualites`
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 8 conseils de la CNIL et VIGINUM pour sensibiliser aux risques de manipulation en ligne <https://www.cnil.fr/fr/conseils-risques-manipulation>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-14 Mailbird warns of malware in official Windows downloads and updates <https://cyberinsider.com/mailbird-windows-installer-supply-chain-attack/>
  - 2026-12-14 India mandates SIM binding for WhatsApp, Signal and Telegram accounts <https://cyberinsider.com/india-messaging-apps-mandatory-sim-binding/>
  - 2026-12-14 Amnesty exposes the zero-day suppliers behind Predator spyware <https://cyberinsider.com/kryptos-logic-intellexa-predator-spyware-exploits/>
  - 2026-12-14 iOS zero-day lets apps escape sandbox and access private data <https://cyberinsider.com/hotd0g-ios-sandbox-escape-zero-day-exploit/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 8 unseen in-window item(s)
  - 2026-12-15 FTC Rescinds Policy Statement On Breaches Suffered By Health Apps <https://databreaches.net/2026/12/14/ftc-rescinds-policy-statement-on-breaches-suffered-by-health-apps/>
  - 2026-12-15 RU: Moscow film school suspends instructor after hackers expose sexual harassment allegations <https://databreaches.net/2026/12/14/ru-moscow-film-school-suspends-instructor-after-hackers-expose-sexual-harassment-allegations/>
  - 2026-12-15 Barnes & Noble warns customers of data breach <https://databreaches.net/2026/12/14/barnes-noble-warns-customers-of-data-breach/>
  - 2026-12-14 Microsoft’s NemesIIS nightmare deepens as ransomware crews pile on <https://databreaches.net/2026/12/14/microsofts-nemesiis-nightmare-deepens-as-ransomware-crews-pile-on/>
  - 2026-12-14 U.S. Space, Energy And Patent Agencies Hit By New AI Hacking Wave, Data Shows <https://databreaches.net/2026/12/14/u-s-space-energy-and-patent-agencies-hit-by-new-ai-hacking-wave-data-shows/>
  - 2026-12-14 International Operation Dystopia hits moonservice, ransomware group Akira’s hosting provider <https://databreaches.net/2026/12/14/international-operation-dystopia-hits-moonservice-ransomware-group-akiras-hosting-provider/>
  - 2026-12-14 Avant breach exposes identity data on nearly 11 million people <https://databreaches.net/2026/12/14/avant-breach-exposes-identity-data-on-nearly-11-million-people/>
  - 2026-12-14 SinCity Hosting breach update: Unsubstantiated claims and a disputed accusation <https://databreaches.net/2026/12/14/sincity-hosting-breach-update-unsubstantiated-claims-and-a-disputed-accusation/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`, probed as `ransomware-live claims --country CH --count 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 5 unseen in-window item(s)
  - 2026-12-14 ven0m claims Events and Festivals (CH, Hospitality) <https://www.ransomware.live/id/RXZlbnRzIGFuZCBGZXN0aXZhbHNAdmVuMG0=>
  - 2026-12-14 ven0m claims Airports Full leak (CH, Transportation) <https://www.ransomware.live/id/QWlycG9ydHMgRnVsbCBsZWFrQHZlbjBt>
  - 2026-12-14 ven0m claims Musical Band (CH, Other) <https://www.ransomware.live/id/TXVzaWNhbCBCYW5kQHZlbjBt>
  - 2026-12-14 ven0m claims City (CH, Not Found) <https://www.ransomware.live/id/Q2l0eUB2ZW4wbQ==>
  - 2026-12-14 ven0m claims Tunnel Operator (CH, Transportation) <https://www.ransomware.live/id/VHVubmVsIE9wZXJhdG9yQHZlbjBt>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 12 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items frenchbreaches` lists them)
  - 2026-12-15 Étoffe <https://frenchbreaches.com/alertes/toffe-mxo5b85eorp3vl3lioe>
  - 2026-12-15 COS Méditerranée <https://frenchbreaches.com/alertes/cos-m-diterran-e-mxo4pxlgx00zb8k6hok>
  - 2026-12-14 World Freight Company (WFC) <https://frenchbreaches.com/alertes/world-freight-company-wfc-mxntwk10e56iujppc1u>
  - 2026-12-14 e-Liberty <https://frenchbreaches.com/alertes/e-liberty-mxnte2ymfi1dgafwhh>
  - 2026-12-14 Les Saisies (via e-Liberty) <https://frenchbreaches.com/alertes/les-saisies-via-e-liberty-mxnt3ta9hmc53ufg1oo>
  - 2026-12-14 Mont-Blanc Natural Resort (via e-Liberty) <https://frenchbreaches.com/alertes/mont-blanc-natural-resort-via-e-liberty-mxnswl1dpe5z4nfi23>
  - 2026-12-14 Sushi Shop (via Stuart) <https://frenchbreaches.com/alertes/sushi-shop-via-stuart-mxnsmvm4ueuu21zvvom>
  - 2026-12-14 SNCF Optim’services (via Medius) <https://frenchbreaches.com/alertes/sncf-optim-services-via-medius-mxnsig9f50z54yu1vu2>
  - 2026-12-14 Ordre de Malte France (via Flatchr) <https://frenchbreaches.com/alertes/ordre-de-malte-france-via-flatchr-mxnjrl7diyueupeozch>
  - 2026-12-14 Globecast <https://frenchbreaches.com/alertes/globecast-mxnhksasqm5ypz0pcyi>
  - 2026-12-14 Alltricks (via Bazaarvoice) <https://frenchbreaches.com/alertes/alltricks-via-bazaarvoice-mxngtd2ta7hrqu6rs5u>
  - 2026-12-14 DomiFa <https://frenchbreaches.com/alertes/domifa-mxngnfsouwx3mgj7wo>
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-15 セコムトラストシステムズのサーバー証明書の失効についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/15/074637>
  - 2026-12-15 NTT西日本の「証明書発行サービス」への不正アクセスについてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/15/074222>
  - 2026-12-14 はてなブログへの不正アクセスについてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/14/144323>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 5 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items fuitesinfos` lists them)
  - 2026-12-15 e-Liberty : cyberattaque visant les clients de stations de ski <https://fuitesinfos.fr/article/2026-12-09-e-liberty>
  - 2026-12-15 COS Méditerranée : cyberattaque visant les données d'anciens bénéficiaires <https://fuitesinfos.fr/article/2026-11-20-cos-mediterranee>
  - 2026-12-14 Alltricks : fuite de données chez son prestataire d'avis produits <https://fuitesinfos.fr/article/2026-12-14-alltricks>
  - 2026-12-14 DomiFa : fuite de données touchant les personnes domiciliées <https://fuitesinfos.fr/article/2026-12-14-domifa>
  - 2026-12-14 iLovePDF : cyberattaque visant les noms et e-mails de ses utilisateurs <https://fuitesinfos.fr/article/2026-12-14-ilovepdf>
notes …- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 15 unseen in-window item(s) · the 4 with a security word in the title lead, newest first within each group
  - 2026-12-14 La faille NemesIIS dans IIS est largement exploitée <https://next.ink/273973/la-faille-nemesiis-dans-iis-est-largement-exploitee/>
  - 2026-12-14 EVE Online : une fuite de données pourrait démasquer les espions du jeu <https://next.ink/273977/eve-online-une-fuite-de-donnees-pourrait-demasquer-les-espions-du-jeu/>
  - 2026-12-14 Sept mois après l’incident, GitHub confirme que des données clients ont été exfiltrées <https://next.ink/273864/sept-mois-apres-lincident-github-confirme-que-des-donnees-clients-ont-ete-exfiltrees/>
  - 2026-12-14 Le Royaume-Uni accuse la Russie d’avoir cyberattaqué son secteur énergétique <https://next.ink/273866/le-royaume-uni-accuse-la-russie-davoir-cyberattaque-son-secteur-energetique/>
  - 2026-12-14 Dario Amodei veut ralentir l’IA avant qu’elle ne nous échappe <https://next.ink/274007/dario-amodei-veut-ralentir-lia-avant-quelle-ne-nous-echappe/>
  - 2026-12-14 ☕️ Microsoft 365 : un « problème réseau » entraîne des difficultés d’accès à Teams ou Sharepoint <https://next.ink/brief-article/microsoft-365-un-probleme-reseau-entraine-des-difficultes-dacces-a-teams-ou-sharepoint/>
  - 2026-12-14 ☕️ Meta accusée d’avoir scanné de nombreux livres pour entrainer ses IA <https://next.ink/brief-article/meta-accusee-davoir-scanne-de-nombreux-livres-pour-entrainer-ses-ia/>
  - 2026-12-14 Poutine propose aux USA d’installer des data centers dans des mines de charbon en Sibérie <https://next.ink/273905/poutine-propose-aux-usa-dinstaller-des-data-centers-dans-des-mines-de-charbon-en-siberie/>
  - 2026-12-14 OpenAI sort GPT-6.3 Astra pour essayer de relancer sa croissance <https://next.ink/273890/openai-sort-gpt-6-3-astra-pour-essayer-de-relancer-sa-croissance/>
  - 2026-12-14 ☕️ La fondation Wikimedia explique avoir triplé sa facture hardware <https://next.ink/brief-article/la-fondation-wikimedia-explique-avoir-triple-sa-facture-hardware/>
  - 2026-12-14 ☕️ Discord Phoenix : la version native en Rust est en test chez les abonnés Nitro <https://next.ink/brief-article/discord-phoenix-la-version-native-en-rust-est-en-test-chez-les-abonnes-nitro/>
  - 2026-12-14 INESIA : des agents IA permettent des attaques pour des prix modiques <https://next.ink/273814/inesia-des-agents-ia-permettent-des-attaques-pour-des-prix-modiques/>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items next-ink`
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-14 Workshop: Active Directory von Mark Heitbrink (18. – 20.01.2027) <https://borncity.com/blog/2026/12/15/workshop-active-directory-von-mark-heitbrink-18-20-01-2027/>
  - 2026-12-14 Sicherheits-News zum 14.12.2026 <https://borncity.com/blog/2026/12/14/sicherheits-news-zum-14-12-2026/>
  - 2026-12-14 Kontist-Vorfall (Dez. 2026): Situation von Betroffenen eine Woche später <https://borncity.com/blog/2026/12/14/kontist-vorfall-dez-2026-situation-von-betroffenen-eine-woche-spaeter/>
  - 2026-12-14 Windows 11: Installation des Dez. 2026 Update KB5135566 scheitert mit 0x800f081f <https://borncity.com/blog/2026/12/14/windows-11-installation-des-dez-2026-update-kb5135566-scheitert-mit-0x800f081f/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.cyberdaily.au/security · feed https://www.cyberdaily.au/security?format=feed&type=rss
probe: new, 6 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items cyberdaily-au` lists them)
  - 2026-12-15 Exclusive: Aussie healthcare provider ForHealth discloses cyber security incident <https://www.cyberdaily.au/security/14590-exclusive-aussie-healthcare-provider-forhealth-discloses-cyber-security-incident>
  - 2026-12-15 Op-Ed: Mental health data breaches risk exposing more than personal information, warns LGBTQ+ healthcare provider <https://www.cyberdaily.au/security/14589-op-ed-mental-health-data-breaches-risk-exposing-more-than-personal-information-warns-lgbtq-healthcare-provider>
  - 2026-12-15 Busted! Arrests made over ManageMyHealth cyber attack <https://www.cyberdaily.au/security/14588-busted-arrests-made-over-managemyhealth-cyber-attack>
  - 2026-12-15 ‘It’s honestly mind-boggling’: More than half of ASX 300 websites running software with known security flaws <https://www.cyberdaily.au/security/14587-its-honestly-mind-boggling-more-than-half-of-asx-300-websites-running-software-with-known-security-flaws>
  - 2026-12-15 Exclusive: Injury lawyers Arnold Thomas & Becker hit by alleged 2027 Dataleaks cyber attack <https://www.cyberdaily.au/security/14586-exclusive-injury-lawyers-arnold-thomas-becker-hit-by-alleged-2027-dataleaks-cyberattack>
  - 2026-12-15 ‘Limit the blast radius’: How SMBs can protect themselves from AI cyber threats <https://www.cyberdaily.au/security/14585-limit-the-blast-radius-how-smbs-can-protect-themselves-from-ai-cyber-threats>
notes …record every fire instead of waiting for rotation (13 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  LIVE ZURIGO 14 ore Swica colpita da un attacco informatico <https://www.tio.ch/svizzera/economia/1968533/assicurati-attacco-swica-dati-informazioni>
notes …set so the planner probes this record mechanically, tested live: the topic page's links read as an undated sitemap: after the first read only new links show, every article of the topic being on point.

## infostealers-hudson-rock — InfoStealers (Hudson Rock threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.infostealers.com/ · feed https://www.infostealers.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Infostealers Weekly Report: 2026-12-07 – 2026-12-14 <https://www.infostealers.com/report/infostealers-weekly-report-2026-12-07-2026-12-14/>
notes …lymarket/DebugBear script analysis appeared within hours); the direct dated feed https://www.infostealers.com/feed/ returned 8 items in the run. Candidate: promote to active after 3 contributing runs.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 16 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-14 Cybersécurité: un Genevois crée un détecteur de sites piégés <https://www.tdg.ch/cybersecurite-un-genevois-cree-un-detecteur-de-sites-pieges-401840601757>
  - 2026-12-15 Genève: le budget 2027 adopté malgré les désaccords <https://www.tdg.ch/geneve-le-budget-2027-adopte-malgre-les-tensions-208861602411>
  - 2026-12-14 Collonge-Bellerive: un concours photo hivernal lancé <https://www.tdg.ch/collonge-bellerive-un-concours-photo-hivernal-lance-893308931830>
  - 2026-12-14 Beatles: une BD raconte l’histoire méconnue de Ringo Starr <https://www.tdg.ch/beatles-une-bd-raconte-lhistoire-meconnue-de-ringo-starr-102965277628>
  - … 12 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-14 Gemini se connecte à Salesforce, Slack et Tableau <https://www.lemagit.fr/actualites/366655953/Gemini-se-connecte-a-Salesforce-Slack-et-Tableau>
  - 2026-12-14 La flotte d’agents IA de CMA CGM <https://www.lemagit.fr/etude/La-flotte-dagents-IA-de-CMA-CGM>
  - 2026-12-14 De ClickFix à Rhysida : une litanie d’occasions manquées <https://www.lemagit.fr/etude/De-ClickFix-a-Rhysida-une-litanie-doccasions-manquees>
  - 2026-12-14 Ransomware : Akira frappé par une opération judiciaire internationale <https://www.lemagit.fr/actualites/366655861/Ransomware-Akira-frappe-par-une-operation-judiciaire-internationale>
  - 2026-12-14 Stockage de sauvegardes : Cubixion, un nouveau Wasabi européen <https://www.lemagit.fr/actualites/366655883/Stockage-de-sauvegardes-Cubixion-un-nouveau-Wasabi-europeen>
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-14 Analyser une vidéo avec ChatGPT : ce que GPT-6.3 Astra change pour le RGPD depuis le 11 décembre 2026 <https://www.dpo-partage.fr/analyser-video-chatgpt-gpt-6-3-astra-rgpd/>
  - 2026-12-14 PANAME CNIL : la version 1 publiée le 8 décembre 2026, ce que le DPO peut demander à un fournisseur d’IA <https://www.dpo-partage.fr/paname-cnil-version-1-audit-modele-ia-donnees-personnelles/>
notes …t; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
18 article(s) an earlier fire's agents already saw are left out.
2026-12-15 01:38Z | Le Temps | letemps.ch | fr | «L’attaque a l’air très crédible»: Nestlé face au spectre d’un piratage informatique massif
2026-12-14 20:50Z | Streetlife.ch | streetlife.ch | de | Cyberangriff aufs Auto: Diese Gefahren lauern und können teuer werden
2026-12-14 20:48Z | Radio LFM | lfm.ch | fr | Swica à son tour victime d'une cyberattaque → https://www.lfm.ch/actualite/suisse/swica-a-son-tour-victime-dune-cyberattaque/
2026-12-14 17:26Z | Watson | watson.ch | fr | Cyberattaque contre Publica: les données dérobées n'étaient pas anonymes → https://www.watson.ch/fr/suisse/bale-campagne/120766246-publica-les-donnees-derobees-n-etaient-pas-anonymes
2026-12-14 17:00Z | Südostschweiz | suedostschweiz.ch | de | London macht Kreml für Cyberangriff auf britischen Energiesektor verantwortlich → https://www.suedostschweiz.ch/schweiz-und-welt/london-macht-kreml-fuer-cyberangriff-auf-britischen-energiesektor-verantwortlich-2269160
2026-12-14 16:53Z | Linth24 | linth24.ch | de | Abacus-Hacker stehlen E-Mails und Kontaktdaten
2026-12-14 16:50Z | ArcInfo | arcinfo.ch | fr | Les cyberattaques alimentées à l’IA mettent les services informatiques neuchâtelois sous pression → https://www.arcinfo.ch/neuchatel-canton/les-cyberattaques-alimentees-a-lia-mettent-les-services-informatiques-neuchatelois-sous-pression-1525445
2026-12-14 16:49Z | The Cryptonomist | cryptonomist.ch | it | Ransomware Akira colpito in operazione internazionale → https://cryptonomist.ch/2026/12/14/ransomware-akira/
2026-12-14 16:26Z | 20 Minuten | 20min.ch | fr | Opération internationale: arrestation du chef de la maintenance d'Akira en Roumanie → https://www.20min.ch/fr/story/suisseroumanie-gros-bug-pour-les-hackers-leur-chef-de-la-maintenance-arrete-103685431
2026-12-14 15:20Z | imTicker | imticker.ch | de | Schweiz beteiligt sich an Schlag gegen Ransomware-Gruppe AKIRA → https://imticker.ch/schweiz-beteiligt-sich-an-schlag-gegen-ransomware-gruppe-akira/
2026-12-14 15:14Z | SWI swissinfo.ch | swissinfo.ch | de | Krankenversicherer Swica von Cyberangriff betroffen → https://www.swissinfo.ch/ger/krankenversicherer-swica-von-cyberangriff-betroffen/92540134
2026-12-14 15:03Z | Tages-Anzeiger | tagesanzeiger.ch | de | KI greift Schweizer Firmen an – Cyberexperte verhängt Aufnahmestopp (not among the 154 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-14 15:01Z | Finanzen.ch | finanzen.ch | de | Cyberangriff auf PK Softech: Alle Kunden könnten betroffen sein → https://www.finanzen.ch/nachrichten/konjunktur/cyberangriff-auf-pk-softech-alle-kunden-koennten-betroffen-sein-1036839479
2026-12-14 15:01Z | Corriere del Ticino | cdt.ch | it | Colpo internazionale al gruppo hacker AKIRA: un arresto in Romania grazie alle indagini svizzere
2026-12-14 14:56Z | 20 Minuten | 20min.ch | de | Hackergruppe Akira: Ermittler legen über 300 Server und Domains still → https://www.20min.ch/story/hackergruppe-akira-ermittler-legen-ueber-300-server-und-domains-still-103685378
2026-12-14 14:53Z | Le Temps | letemps.ch | it | «È un'escalation significativa»: rivelazioni su un attacco russo in Gran Bretagna mentre Vladimir Putin interviene davanti al G20 → https://www.letemps.ch/it/mondo/europa/e-un-escalation-significativa-rivelazioni-su-un-attacco-russo-in-gran-bretagna-mentre-vladimir-putin-interviene-davanti-al-g20
2026-12-14 14:53Z | Inside IT | inside-it.ch | de | Europol und Fedpol gelingt Schlag gegen Akira-Bande → https://www.inside-it.ch/europol-und-fedpol-gelingt-schlag-gegen-akira-bande-20261214
2026-12-14 14:53Z | Ticinonews | ticinonews.ch | it | Ruolo determinante della Svizzera contro AKIRA: smantellati 300 server, un arresto in Romania
2026-12-14 14:50Z | SWI swissinfo.ch | swissinfo.ch | fr | Swica à son tour victime d’une cyberattaque → https://www.swissinfo.ch/fre/swica-%c3%a0-son-tour-victime-d%27une-cyberattaque/92539948
2026-12-14 14:50Z | La Liberté | laliberte.ch | fr | Assurances. Swica à son tour victime d'une cyberattaque → https://www.laliberte.ch/articles/swica-a-son-tour-victime-dune-cyberattaque-1506768
2026-12-14 14:49Z | LEADER Digital | leaderdigital.ch | de | Hacker erbeuten E-Mails und Kontaktdaten
2026-12-14 14:03Z | Watson | watson.ch | fr | L'assureur Swica a été la cible d'une cyberattaque → https://www.watson.ch/fr/suisse/securite/627190487-l-assureur-swica-a-ete-la-cible-d-une-cyberattaque
2026-12-14 14:00Z | Watson | watson.ch | de | Internationaler Schlag gegen Akira-Hacker mit Schweizer Hilfe → https://www.watson.ch/schweiz/digital/531549122-internationaler-schlag-gegen-akira-hacker-mit-schweizer-hilfe
2026-12-14 13:55Z | Bilanz | bilanz.ch | de | Cyberattacke auf Feldschlösschen: Brauerei warnt vor Betrug
2026-12-14 13:49Z | Nau | nau.ch | de | Krankenversicherer Swica von Cyberangriff betroffen → https://www.nau.ch/news/wirtschaft/krankenversicherer-swica-von-cyberangriff-betroffen-67215228
2026-12-14 13:41Z | Ticinonline | tio.ch | it | Swica colpita da un attacco informatico → https://www.tio.ch/svizzera/economia/1968533/assicurati-attacco-swica-dati-informazioni
2026-12-14 13:07Z | Blick | blick.ch | de | Hacker greifen Schweizer Bierriesen Feldschlösschen an → https://www.blick.ch/wirtschaft/cyberangriff-auf-feldschloesschen-4850-kunden-betroffen/42rhxnw
2026-12-14 12:32Z | St. Galler Tagblatt | tagblatt.ch | de | Datenklau bei Pensionskassen: Firma geht davon aus, dass «alle Kunden betroffen sind»
2026-12-14 12:15Z | Digitec | digitec.ch | it | Hack dei fondi pensione: i dati non erano così anonimi come si pensava → https://www.digitec.ch/it/page/hack-dei-fondi-pensione-i-dati-non-erano-cosi-anonimi-come-si-pensava-44721
2026-12-14 12:15Z | Digitec | digitec.ch | fr | Piratage de caisses de retraite : les données n'étaient pas aussi anonymes qu'on le pensait → https://www.digitec.ch/fr/page/piratage-de-caisses-de-retraite-les-donnees-netaient-pas-aussi-anonymes-quon-le-pensait-44721
2026-12-14 12:15Z | LEADER Digital | leaderdigital.ch | de | Darknet-Scanner schlägt bei 232 Liechtensteiner Organisationen an
2026-12-14 12:06Z | Inside IT | inside-it.ch | de | Abacus-Systeme nach Cybervorfall stabilisiert → https://www.inside-it.ch/abacus-systeme-nach-cybervorfall-stabilisiert-20261214
2026-12-14 11:48Z | The Cryptonomist | cryptonomist.ch | it | Attacco hacker dell'FSB sanzionato dal Regno Unito → https://cryptonomist.ch/2026/12/14/attacco-hacker-dell-fsb/
2026-12-14 11:23Z | Blick | blick.ch | de | KI-Cyberangriffe in der Schweiz: Hitzige Debatte um Sicherheit (not among the 408 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-14 10:34Z | The Cryptonomist | cryptonomist.ch | it | Attacco hacker a Etherscan: compromessi server Microsoft → https://cryptonomist.ch/2026/12/14/attacco-hacker-a-etherscan/
2026-12-14 10:03Z | 24 Heures | 24heures.ch | fr | Londres pointe du doigt le FSB russe après une cyberattaque visant son énergie → https://www.24heures.ch/cyberattaque-londres-accuse-le-fsb-russe-de-viser-son-secteur-energetique-677768497659
2026-12-14 09:38Z | Inside IT | inside-it.ch | de | Cyberkriminelle greifen Primarschule Wilen an → https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214
2026-12-14 08:59Z | NZZ | nzz.ch | de | Grossbritannien beschuldigt Russland eines Cyberangriffs auf die Energieversorgung (not among the 274 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-14 08:35Z | 20 Minuten | 20min.ch | fr | Londres accuse Moscou d’une cyberattaque contre son secteur énergétique, la première du genre → https://www.20min.ch/fr/story/guerre-hybride-londres-accuse-moscou-d-une-cyberattaque-une-premiere-103685152
2026-12-14 07:05Z | HZ Insurance | hzinsurance.ch | de | Datenabfluss bei PK Softech: Umfang weiter unklar
2026-12-14 05:55Z | Corriere del Ticino | cdt.ch | it | Problemi per Instagram, Facebook e WhatsApp
2026-12-14 05:25Z | Blick | blick.ch | fr | Les règles d'or du patron de la cybersécurité en Suisse pour repousser les hackers → https://www.blick.ch/fr/suisse/cyberattaques-comment-se-proteger-en-suisse/6kvnext
2026-12-14 05:13Z | Watson | watson.ch | de | Gescheiterte Anonymisierung, zerstörte Daten: Der Fall PK Softech zieht weitere Kreise → https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein
2026-12-15 03:41Z | Le Devoir | ledevoir.com | fr | Des pirates exploitent une faille de Microsoft pour cibler des agences américaines
2026-12-15 03:37Z | FrenchBreaches | frenchbreaches.com | fr | Vous avez acheté un forfait de ski en ligne ? Attention à vos données personnelles → https://frenchbreaches.com/blog/vacances-ski-cyberattaque-forfaits-stations-donnees-personnelles

# Victim channels behind covered incidents — 3 changed of 17 watched (0 seeded, 0 unreadable, 13 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844
entries 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · +8/−4 lines since 2026-12-12T0356Z-intel (2026-12-12)
  + description: "Bulletin ID: HCSEC-2026-64 Publication Date: December 7, 2026 Updated Date: December 14, 2026 December 14, 2026 (19:31 UTC) We are providing an update on the HCP Terraform environment (previously known as T
  + **Updated Date:** December 14, 2026
  + url: https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-14-2026/78844
  + date_modified: "2026-12-14" # meta datemodified
  + We are providing an update on the HCP Terraform environment (previously known as Terraform Cloud, Terraform SaaS).
  + **December 14, 2026 (19:31 UTC)**
  + We are preparing for HCP Terraform service restoration. We expect return to service will be achieved by 8pm Eastern/5pm Pacific on Monday December 14, 2026.
  + Following the service suspension, we are implementing a feature that will require customers to re-enable operations for their tenant, and allow customers to resume operations at their discretion and control.

## https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten
entries 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · +1/−1 lines since 2026-12-12T0356Z-intel (2026-12-12)
  + ## Stand: 14.12.2026

## https://www.softwareok.com/?Download=Q-Dir
entries 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat · +4/−4 lines since 2026-12-14T0355Z-intel (2026-12-14)
  + | | Download Q-Dir - The Quad-Explorer 12.88 for Microsoft Windows OS on **Software**OK.eu |
  + | [Q-Dir](https://www.softwareok.com/?seite=Freeware/Q-Dir) | [Delete.On.Reboot](https://www.softwareok.com/?seite=Freeware/Delete.On.Reboot) | [OnlyStopWatch](https://www.softwareok.com/?seite=Microsoft/OnlyStopWatch) |
  + | | [WinBin2Iso](https://www.softwareok.com/?seite=Freeware/WinBin2Iso) | [FlyOutNotePad](https://www.softwareok.com/?seite=Freeware/FlyOutNotePad) | [Bitte.Wenden](https://www.softwareok.com/?seite=Freeware/Bitte.Wenden
  + | **© 2026 by Nenad Hrg ERR2: [softwareok.de](https://www.softwareok.de/?) • [softwareok.com](https://www.softwareok.com/) • [softwareok.com](https://www.softwareok.com/) • [softwareok.eu](https://www.softwareok.eu/?)** 

Re-rendered (re-seeded, not compared): https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack)

Home-region incident entries of the last 72 h that cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-12/god-mode-at-the-border-authorisation-flaws-in-six-countries (immigration systems god mode at the border)

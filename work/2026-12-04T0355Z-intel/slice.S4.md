# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, dwell time and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame incidents around the transferable lesson, never the victim's name. Shape: disclosures and regulator records first, breach journalism for discovery (`news-search` for regional press, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 18 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 30 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 12 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items bleepingcomputer` lists them)
  - 2026-12-03 DoorDash discloses data breach caused by AI-powered cyberattack <https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/>
  - 2026-12-03 Fake Meta Ads Manager apps in App Store stole Facebook accounts <https://www.bleepingcomputer.com/news/security/fake-meta-ads-manager-apps-in-app-store-stole-facebook-accounts/>
  - 2026-12-03 American Bar Association battles AI-powered cyberattack <https://www.bleepingcomputer.com/news/security/american-bar-association-battles-ai-powered-cyberattack/>
  - 2026-12-03 Critical vBulletin flaw lets attackers run commands without logging in <https://www.bleepingcomputer.com/news/security/critical-vbulletin-flaw-lets-attackers-run-commands-without-logging-in/>
  - 2026-12-03 Critical 21-year-old Linux flaw lets hackers bypass IPv6 firewall rules <https://www.bleepingcomputer.com/news/security/critical-21-year-old-linux-flaw-lets-hackers-bypass-firewall-rules/>
  - 2026-12-03 How Attackers Are Adapting ClickFix Into Longer Attack Chains <https://www.bleepingcomputer.com/news/security/how-attackers-are-adapting-clickfix-into-longer-attack-chains/>
  - 2026-12-03 Device-code phishing campaign plants rogue devices in 305 Entra tenants <https://www.bleepingcomputer.com/news/security/device-code-phishing-campaign-plants-rogue-devices-in-305-entra-tenants/>
  - 2026-12-03 Zero-Click attacks in Microsoft 365 Copilot enabled data theft <https://www.bleepingcomputer.com/news/security/zero-click-attacks-in-microsoft-365-copilot-enabled-data-theft/>
  - 2026-12-03 UK announces ransomware payment ban for public sector orgs <https://www.bleepingcomputer.com/news/security/uk-will-ban-public-sector-orgs-from-paying-ransomware-gangs/>
  - 2026-12-03 Microsoft: November Windows updates break Autodesk cloud sync <https://www.bleepingcomputer.com/news/microsoft/microsoft-november-windows-11-updates-break-autodesk-cloud-sync/>
  - 2026-12-03 Port of Rotterdam Authority discloses data breach after cyberattack <https://www.bleepingcomputer.com/news/security/port-of-rotterdam-authority-investigates-data-breach-exposing-employee-info/>
  - 2026-12-03 Microsoft: Recent Windows updates cause boot issues on some PCs <https://www.bleepingcomputer.com/news/microsoft/microsoft-recent-windows-updates-cause-boot-issues-on-some-pcs/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cnil-fr — CNIL France [standard/active, new, lookback 38 h, bridge, rel A]
url https://www.cnil.fr/fr/actualites · feed https://www.cnil.fr/rss · recipe `url --direct https://www.cnil.fr/fr/actualites`
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 [Rediffusion] Evènement air 2026 : L'éthique du numérique à l'épreuve des urnes <https://www.cnil.fr/fr/air2026>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cyberinsider — CyberInsider [standard/active, new, lookback 35 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 4 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items cyberinsider` lists them)
  - 2026-12-03 EU says Meta failed to protect Facebook and Instagram users from scam ads <https://cyberinsider.com/meta-dsa-breach-scam-ads-facebook-instagram/>
  - 2026-12-03 LifeStance hit by ransomware attack exposing 1.7 million patients <https://cyberinsider.com/lifestance-ransomware-attack-patient-data-leak/>
  - 2026-12-03 Keyboards from up to 283 brands at risk of keystroke hijacking <https://cyberinsider.com/keyboard-software-vulnerability/>
  - 2026-12-03 NSA urges immediate shift to post-quantum cryptography after AI disclosures <https://cyberinsider.com/nsa-urges-immediate-post-quantum-cryptography-transition/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 8 unseen in-window item(s)
  - 2026-12-03 HHS’ Office for Civil Rights Settles Ransomware Investigation of Electrostim Medical Services, Inc. <https://databreaches.net/2026/12/03/hhs-office-for-civil-rights-settles-ransomware-investigation-of-electrostim-medical-services-inc/>
  - 2026-12-03 The spies left the door open: two years of China-linked espionage commands against at least 23 countries, left readable on GitHub <https://databreaches.net/2026/12/03/the-spies-left-the-door-open-two-years-of-china-linked-espionage-commands-against-at-least-23-countries-left-readable-on-github/>
  - 2026-12-03 Thailand confirms cyberattack on Prime Minister’s Office and consular data <https://databreaches.net/2026/12/03/thailand-confirms-cyberattack-on-prime-ministers-office-and-consular-data/>
  - 2026-12-03 ‘Do Not Ignore This’: Big Tech Warns World To Adopt Advanced Encryption As AI Advances <https://databreaches.net/2026/12/03/do-not-ignore-this-big-tech-warns-world-to-adopt-advanced-encryption-as-ai-advances/>
  - 2026-12-03 UK to Ban Schools, Hospitals from Paying Ransomware Demands <https://databreaches.net/2026/12/03/uk-to-ban-schools-hospitals-from-paying-ransomware-demands/>
  - 2026-12-03 ZA: Information Regulator hits Shoprite with POPIA notice over RansomHouse 2022 data breach <https://databreaches.net/2026/12/03/za-information-regulator-hits-shoprite-with-popia-notice-over-ransomhouse-2022-data-breach/>
  - 2026-12-03 Daixin starts to leak data from Florida hospice and home health care network breach (1) <https://databreaches.net/2026/12/02/daixin-starts-to-leak-data-from-florida-hospice-and-home-health-care-network-breach/>
  - 2026-12-03 LifeStance Health Confirms Security Incident, Investigating Scope (1) <https://databreaches.net/2026/12/02/lifestance-health-confirms-security-incident-investigating-scope/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## kommunaler-notbetrieb-de — kommunaler-notbetrieb.de [standard/candidate, new, lookback 38 h, bridge, rel D]
url https://kommunaler-notbetrieb.de/ · feed https://kommunaler-notbetrieb.de/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Gemeindeverwaltung Alsbach-Hähnlein <https://kommunaler-notbetrieb.de/2026/12/03/gemeindeverwaltung-alsbach-haehnlein/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## ransom-isac — Ransom-ISAC [standard/active, new, lookback 38 h, bridge, rel C]
url https://ransom-isac.org/blog/ · feed https://ransom-isac.org/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Eclipse Ransomware: An Affiliate’s Directory <https://ransom-isac.org/blog/eclipse-ransomware-an-affiliates-directory/>
notes …record every fire instead of waiting for rotation (38 dated items, newest 2026-11-17). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 bravox claims CsBe – ICT Ausbildungszentrum Bern (CH, Education) <https://www.ransomware.live/id/Q3NCZSDigJMgSUNUIEF1c2JpbGR1bmdzemVudHJ1bSBCZXJuQGJyYXZveA==>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 33 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 6 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items frenchbreaches` lists them)
  - 2026-12-04 LovSuit <https://frenchbreaches.com/alertes/lovsuit-mx882abffdyl1qkkwoa>
  - 2026-12-03 Cormeilles-en-Parisis <https://frenchbreaches.com/alertes/cormeilles-en-parisis-mx7rkcipzpzowf6fub>
  - 2026-12-03 Santé au Travail en Cornouaille (via Maileva) <https://frenchbreaches.com/alertes/sant-au-travail-en-cornouaille-via-maileva-mx7ql6h39mxvhq2kttn>
  - 2026-12-03 Sia Habitat (via Maileva) <https://frenchbreaches.com/alertes/sia-habitat-via-maileva-mx7qhft4e40gsxm3i1>
  - 2026-12-03 Atlantique Habitations (via Maileva) <https://frenchbreaches.com/alertes/atlantique-habitations-via-maileva-mx7qe7fvniiq8n2mnm>
  - 2026-12-03 Primagaz (via Maileva) <https://frenchbreaches.com/alertes/primagaz-via-maileva-mx7plfcjggi64brzyk>
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 37 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 LLMに攻撃方法を選ばせるRAT「Neural Override」についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/04/085906>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-04 Rigpa : fuite de données revendiquée visant 9 494 personnes <https://fuitesinfos.fr/article/2026-12-03-rigpa>
  - 2026-12-04 LovSuit : fuite de données revendiquée portant sur 25 343 comptes <https://fuitesinfos.fr/article/2026-12-03-lovsuit>
  - 2026-12-03 Lodgify : cyberattaque visant les réservations de locations saisonnières <https://fuitesinfos.fr/article/2026-12-03-lodgify>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## next-ink — Next (next.ink) [standard/candidate, new, lookback 35 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 11 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items next-ink` lists them)
  - 2026-12-03 En Moldavie, l’ingérence russe passe aussi par les IPTV et les VPN <https://next.ink/270680/en-moldavie-lingerence-russe-passe-aussi-par-les-iptv-et-les-vpn/>
  - 2026-12-03 KIDS Act : le Sénat veut durcir les règles pour toutes les plateformes <https://next.ink/272098/kids-act-le-senat-veut-durcir-les-regles-pour-toutes-les-plateformes/>
  - 2026-12-03 Agents personnels : OpenAI fait débouler ses dots sur l’Europe <https://next.ink/272003/agents-personnels-openai-fait-debouler-ses-dots-sur-leurope/>
  - 2026-12-03 Forte de 167 milliards de dollars, la fondation OpenAI devient la plus riche des États-Unis <https://next.ink/271894/forte-de-167-milliards-de-dollars-la-fondation-openai-devient-la-plus-riche-des-etats-unis/>
  - 2026-12-03 Les États-Unis sonnent l’alerte générale sur le chiffrement… sans dire pourquoi <https://next.ink/271829/les-etats-unis-sonnent-lalerte-generale-sur-le-chiffrement-sans-dire-pourquoi/>
  - 2026-12-03 ☕️ LIDD : vous reprendrez bien un peu du défragmenteur de disque de Windows XP ? <https://next.ink/brief-article/lidd-vous-reprendrez-bien-un-peu-du-defragmenteur-de-disque-de-windows-xp/>
  - 2026-12-03 Fortnite débarque officiellement sur Linux <https://next.ink/271838/fortnite-debarque-officiellement-sur-linux/>
  - 2026-12-03 Des codes QR sur des imprimantes Xerox redirigent vers un site porno <https://next.ink/271799/des-codes-qr-sur-des-imprimantes-xerox-redirigent-vers-un-site-porno/>
  - 2026-12-03 Robots humanoïdes : la Chine restreint les exportations, XPENG se lance en production <https://next.ink/271734/robots-humanoides-la-chine-restreint-les-exportations-xpeng-se-lance-en-production/>
  - 2026-12-03 La crise de la mémoire pousse les marchés PC et smartphone vers une deuxième année noire <https://next.ink/271809/la-crise-de-la-memoire-pousse-les-marches-pc-et-smartphone-vers-une-deuxieme-annee-noire/>
  - 2026-12-03 ☕️ Le Steam Next Fest annulé, itch.io organise son propre festival de démos <https://next.ink/brief-article/le-steam-next-fest-annule-itch-io-organise-son-propre-festival-de-demos/>
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 30 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 4 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items borncity` lists them)
  - 2026-12-03 Windows 11 Update KB5127936: Boot-Probleme durch PxHlpa64.sys bestätigt <https://borncity.com/blog/2026/12/04/windows-11-update-kb5127936-boot-probleme-durch-pxhlpa64-sys-bestaetigt/>
  - 2026-12-03 Windows: UcmTcpciCx.sys, UfxChipidea.sys, IEEE-1394-Treiberstack etc. deprecated <https://borncity.com/blog/2026/12/03/windows-ucmtcpcicx-sys-ufxchipidea-sys-ieee-1394-treiberstack-etc-deprecated/>
  - 2026-12-03 IT-Systeme der EU-Kommission sind down (3.12.2026) <https://borncity.com/blog/2026/12/03/it-systeme-der-eu-kommission-sind-down-3-12-2026/>
  - 2026-12-03 SSL-Zertifikat "hier-im-netz.de" der Telekom abgelaufen <https://borncity.com/blog/2026/12/03/ssl-zertifikat-hier-im-netz-de-der-telekom-abgelaufen/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.cyberdaily.au/security · feed https://www.cyberdaily.au/security?format=feed&type=rss
probe: new, 5 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items cyberdaily-au` lists them)
  - 2026-12-04 Op-Ed: AI is about to get the ISO 27001 treatment <https://www.cyberdaily.au/security/14536-op-ed-ai-is-about-to-get-the-iso-27001-treatment>
  - 2026-12-04 Teetotalled: Dan Murphy’s confirms data breach impacting thousands of customers <https://www.cyberdaily.au/security/14535-teetotalled-dan-murphy-s-confirms-data-breach-impacting-thousands-of-customers>
  - 2026-12-04 Bad delivery: DoorDash confirms AI-powered cyber attack <https://www.cyberdaily.au/security/14534-bad-delivery-doordash-confirms-ai-powered-cyber-attack>
  - 2026-12-04 Exclusive: Kiwi publisher Allied Media responding to Play ransomware attack <https://www.cyberdaily.au/security/14533-exclusive-kiwi-publisher-allied-media-responding-to-play-ransomware-attack>
  - 2026-12-04 CrowdStrike taps NVIDIA technology to accelerate AI agent security <https://www.cyberdaily.au/security/14532-crowdstrike-taps-nvidia-technology-to-accelerate-ai-agent-security>
notes …record every fire instead of waiting for rotation (13 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 29 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-03 Monétisation des agents IA et des serveurs MCP : Salesforce serre la vis <https://www.lemagit.fr/actualites/366655642/Monetisation-des-agents-IA-et-des-serveurs-MCP-Salesforce-serre-la-vis>
  - 2026-12-03 AWS dope ses services à DuckDB pour accélérer les requêtes IA <https://www.lemagit.fr/actualites/366655732/AWS-dope-ses-services-a-DuckDB-pour-accelerer-les-requetes-IA>
  - 2026-12-03 L’automatisation IT s’accélère, mais quid de la gouvernance ? <https://www.lemagit.fr/conseil/Lautomatisation-IT-saccelere-mais-quid-de-la-gouvernance>
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## bitdefender-threat-debrief — Bitdefender Business Insights (Threat Debrief) [standard/active, rotation, lookback 26 h, rss, rel B]
url https://www.bitdefender.com/en-us/blog/businessinsights/ · feed https://www.bitdefender.com/nuxt/api/en-us/rss/businessinsights/
probe: failed — feed unreadable: direct=(upstream HTTP 504); jina returned no items
notes …iness Insights blog's RSS (nuxt API path) lists dated posts including the Threat Debrief. The probe reads it. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, rotation, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve
notes … cyber stories surface through the article pages and Google News RSS searches (see tio-ch-attacco-informatico). | 2026-12-02 (platform review, from the 2026-12-02T0355Z-intel recipe notes): the Genève listing exposes no article hrefs to extract or the raw bridge. Discover stories with a Google News RSS search (news-search) and then a WebSearch limited to tdg.ch, and read each article with extract.

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico
notes …`extract` per article (S4). | 2026-11-30 (S4): Google News RSS search works through the bridge for Swiss local stories the US-geolocated WebSearch misses: `fetch_source.py feed 'https://news.google.com/rss/search?q=<query>+when:7d&hl=fr&gl=CH&ceid=CH:fr' 20` (use gl=CH); item links are Google redirect pages, so resolve the real article with a title-matched WebSearch limited to the outlet's domain.

## venarix — VenariX [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://venarix.com/blog
notes … 61 days); the listing reads fine; max_staleness_days set to 120. | 2026-10-29 (S4): `extract https://venarix.com/blog` returns the post list cleanly (the raw `url` call returns the Astro shell); newest dated post 2026-08-24, so the 120-day staleness allowance still holds | 2026-11-24 intel fire (v4.25): newest dated post 2026-08-10; the staleness allowance lapses around 2026-12-08, re-judge then.

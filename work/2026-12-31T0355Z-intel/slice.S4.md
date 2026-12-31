# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Which outages without an attacker clear PD-11(c) as your definition states it? Return who rules out an attack and as of when, the start and end, and what the public could not use. Suppliers of the attack surface (the definition's § Attack surface duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, attack surface) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, with the neighbour public-sector list the planner runs beside it, then `news-search` for a named lead, `--country` for a neighbour story that list lacks, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 16 records (window 50 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 50 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-29T05:56Z: read the listing for what the source published between the lookback start and then · the 12 with a security word in the title lead, newest first within each group
  - 2026-12-30 Princess Cruises phishing emails use real customer booking data <https://www.bleepingcomputer.com/news/security/princess-cruises-phishing-emails-use-real-customer-booking-data/>
  - 2026-12-30 Fake IT support hackers moved 44 GB of data to the cloud in 80 minutes <https://www.bleepingcomputer.com/news/security/fake-it-support-hackers-moved-44-gb-of-data-to-the-cloud-in-80-minutes/>
  - 2026-12-30 Apache Software Foundation discloses breach, resets credentials <https://www.bleepingcomputer.com/news/security/apache-software-foundation-discloses-breach-resets-credentials/>
  - 2026-12-30 Webinar: Why protecting passwords is no longer enough <https://www.bleepingcomputer.com/news/security/webinar-why-protecting-passwords-is-no-longer-enough/>
  - 2026-12-30 26-year-old Linux glibc flaw gives hackers root on most distros <https://www.bleepingcomputer.com/news/linux/26-year-old-linux-glibc-flaw-gives-hackers-root-on-most-distros/>
  - 2026-12-30 Coinbase says Christmas Day hack didn't affect customer funds <https://www.bleepingcomputer.com/news/security/coinbase-says-december-crypto-theft-didnt-affect-customers/>
  - 2026-12-30 New BunkerBuster Linux kernel flaw lets attackers bypass firewalls <https://www.bleepingcomputer.com/news/security/new-bunkerbuster-linux-kernel-flaw-lets-attackers-bypass-firewalls/>
  - 2026-12-29 PaperCut patches seven flaws exploited in zero-day attacks <https://www.bleepingcomputer.com/news/security/papercut-patches-seven-flaws-exploited-in-zero-day-attacks/> [covered? papercut → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, dated after its last update); papercut → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
  - 2026-12-29 Hackers exploit critical RCE flaw in ByteDance AI agent <https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-rce-flaw-in-bytedance-ai-agent/>
  - 2026-12-29 Wyoming declares state of emergency after flood of cyberattacks <https://www.bleepingcomputer.com/news/security/wyoming-declares-state-of-emergency-after-flood-of-cyberattacks/>
  - 2026-12-29 Google confirms hackers stole Gemini 4 AI model code in breach <https://www.bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach/>
  - 2026-12-29 Red Hat takes Ansible Galaxy offline following security breach <https://www.bleepingcomputer.com/news/security/red-hat-takes-ansible-galaxy-offline-following-security-breach/> [covered? ansible galaxy → 2026-12-29/ansible-galaxy-compromised-through-a-zero-day (publisher not cited, dated after its last update)]
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items bleepingcomputer`
notes …ed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberinsider — CyberInsider [standard/active, new, lookback 50 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-30 iPhone infostealer hides malicious server addresses in Nike, Facebook, and Telegram logos <https://cyberinsider.com/iphone-infostealer-hides-servers-in-logos/>
  - 2026-12-30 Safari’s tracking prevention can be exploited to expose users’ browsing history <https://cyberinsider.com/safari-tracking-prevention-browsing-history-leak/>
  - 2026-12-29 Anthropic rolls back Claude fingerprinting, pledges to delete user data <https://cyberinsider.com/anthropic-removes-claude-desktop-device-fingerprinting/>
  - 2026-12-29 Lantern VPN breach exposes Android and Linux signing keys <https://cyberinsider.com/lantern-vpn-data-breach-signing-keys-exposed/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 50 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 9 unseen in-window item(s)
  - 2026-12-30 Navient Investigates Claim That Hackers Stole 1.1 Million Student Loan Records <https://databreaches.net/2026/12/30/navient-investigates-claim-that-hackers-stole-1-1-million-student-loan-records/>
  - 2026-12-30 SYNLAB hacked: medical, banking data and Social Security numbers stolen <https://databreaches.net/2026/12/30/synlab-hacked-medical-banking-data-and-social-security-numbers-stolen/>
  - 2026-12-30 Google reports theft of two AI models to SEC <https://databreaches.net/2026/12/30/google-reports-theft-of-two-ai-models-to-sec/>
  - 2026-12-29 Attorney General James Secures $7 Million From Yale New Haven Health for Failing to Protect Patients’ Data; Settlement Requires Security Improvements <https://databreaches.net/2026/12/29/attorney-general-james-secures-7-million-from-yale-new-haven-health-for-failing-to-protect-patients-data-settlement-requires-security-improvements/>
  - 2026-12-29 An Alleged ShinyHunters Leader: What the FBI Claimed, What the Dutch Allege, and What the Defense Says <https://databreaches.net/2026/12/29/an-alleged-shinyhunters-leader-what-the-fbi-claimed-what-the-dutch-allege-and-what-the-defense-says/>
  - 2026-12-29 Wyoming Governor Gordon declares state of emergency in response to cyberattacks <https://databreaches.net/2026/12/29/wyoming-governor-gordon-declares-state-of-emergency-in-response-to-cyberattacks/>
  - 2026-12-29 HK: Matilda hospital hit by data breach, investigation under way <https://databreaches.net/2026/12/29/hk-matilda-hospital-hit-by-data-breach-investigation-under-way/>
  - 2026-12-29 Action for AIDS Singapore warns of data breach; Test results, sexual history offered for sale online <https://databreaches.net/2026/12/29/action-for-aids-singapore-warns-of-data-breach-test-results-sexual-history-offered-for-sale-online/>
  - 2026-12-29 SG: About 494,000 Singapore Pools users’ data compromised in cybersecurity incident <https://databreaches.net/2026/12/29/sg-about-494000-singapore-pools-users-data-compromised-in-cybersecurity-incident/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ransom-isac — Ransom-ISAC [standard/active, new, lookback 50 h, bridge, rel C]
url https://ransom-isac.org/blog/ · feed https://ransom-isac.org/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-30 Hyflock: Behind the Mask <https://ransom-isac.org/blog/hyflock-behind-the-mask/>
notes …record every fire instead of waiting for rotation (38 dated items, newest 2026-11-17). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 50 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 44 unseen in-window item(s)
  - 2026-12-31 La Ville de Rochefort <https://frenchbreaches.com/alertes/rochefort-cyberattaque-fuite-donnees-amendes-stationnement-myavdz884v3i5dq06e7>
  - 2026-12-30 Ekobutiks <https://frenchbreaches.com/alertes/ekobutiks-cyberattaque-piratage-fuite-donnees-clients-myaj0rwp8ovubh2797l>
  - 2026-12-30 Ville de Paris (Decider Paris) <https://frenchbreaches.com/alertes/ville-paris-piratage-decider-paris-budget-participatif-fuite-donnees-myadi1agogclbnqzdt>
  - 2026-12-30 Interflora <https://frenchbreaches.com/alertes/interflora-piratage-revendication-fuite-donnees-commandes-clients-myadekwrg0yuf36sxme>
  - 2026-12-30 Ultra Premium Direct <https://frenchbreaches.com/alertes/ultra-premium-direct-nouveau-piratage-fuite-donnees-cartes-bancaires-myactp6yvii25nnl3ua>
  - 2026-12-30 Caisse d'Épargne (via iPaidThat) <https://frenchbreaches.com/alertes/caisse-epargne-cyberattaque-ipaidthat-iban-facturation-electronique-myacfiu9wv1wjznh51m>
  - 2026-12-30 Pixmania <https://frenchbreaches.com/alertes/pixmania-cyberattaque-fuite-donnees-clients-mya9q3p8q8egywbtgt>
  - 2026-12-30 B2C Immobilier <https://frenchbreaches.com/alertes/b2c-immobilier-grenoble-cyberattaque-donnees-clients-mya9f5qjr03oj93trqo>
  - 2026-12-30 Thierry Immobilier (via Neoteem) <https://frenchbreaches.com/alertes/thierry-immobilier-cyberattaque-neoteem-fuite-donnees-mya9e1i95ma9gip9bs>
  - 2026-12-30 Timhotel Le Louvre <https://frenchbreaches.com/alertes/timhotel-le-louvre-paris-cyberattaque-fuite-donnees-mya9co59bqni4ragplk>
  - 2026-12-30 BRAS Immobilier <https://frenchbreaches.com/alertes/bras-immobilier-cyberattaque-fuite-donnees-clients-mya9b8zh6g7i837eljh>
  - 2026-12-30 Bert Enchères <https://frenchbreaches.com/alertes/bert-encheres-piratage-vol-donnees-faux-mails-amazon-mya5sbvdb4wmpjddc0i>
  - … 32 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 50 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-30T17:12Z: read the listing for what the source published between the lookback start and then
  - 2026-12-30 Bert Enchères : cyberattaque et copie des données des comptes utilisateurs <https://fuitesinfos.fr/article/2026-12-30-bert-encheres>
  - 2026-12-30 École de Navigation Française : fuite de données d'élèves du permis bateau <https://fuitesinfos.fr/article/2026-12-30-ecole-de-navigation-francaise>
  - 2026-12-30 Ekobutiks : fuite de données des clients de la boutique de jouets <https://fuitesinfos.fr/article/2026-12-30-ekobutiks>
  - 2026-12-30 Libertic : cyberattaque contre le site de rencontres libertines <https://fuitesinfos.fr/article/2026-12-30-libertic>
  - 2026-12-30 Pixmania : cyberattaque et possible fuite de données de clients <https://fuitesinfos.fr/article/2026-12-24-pixmania>
  - 2026-12-30 Timhotel Le Louvre : fuite de données de clients chez un prestataire <https://fuitesinfos.fr/article/2026-12-30-timhotel-le-louvre>
  - 2026-12-30 Ville de Paris : fuite de données revendiquée visant environ 6 300 personnes <https://fuitesinfos.fr/article/2026-12-30-ville-de-paris>
  - 2026-12-30 Julhiet Sterwen confirme un vol de documents après une usurpation du support informatique <https://fuitesinfos.fr/article/2026-12-21-julhiet-sterwen>
  - 2026-12-30 iPaidThat : fuite de données potentielle touchant des clients Caisse d'Épargne <https://fuitesinfos.fr/article/2026-12-30-ipaidthat>
  - 2026-12-30 Ultra Premium Direct : fuite de données clients après une cyberattaque <https://fuitesinfos.fr/article/2026-12-30-ultra-premium-direct>
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## next-ink — Next (next.ink) [standard/candidate, new, lookback 50 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 20 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items next-ink` lists them) · the 6 with a security word in the title lead, newest first within each group
  - 2026-12-30 Face aux cyberattaques, l’État débranche des sites et prévient que ce n’est pas fini <https://next.ink/276188/face-aux-cyberattaques-letat-debranche-des-sites-et-previent-que-ce-nest-pas-fini/>
  - 2026-12-30 ☕️ [Màj] Le pirate du site de l’Assemblée nationale met en vente 1,69 Go de données <https://next.ink/brief-article/le-site-de-lassemblee-nationale-en-maintenance-apres-un-piratage/>
  - 2026-12-30 Une série d’arrestations décime les chefs présumés du groupe de pirates ShinyHunters <https://next.ink/275658/une-serie-darrestations-decime-les-chefs-presumes-du-groupe-de-pirates-shinyhunters/>
  - 2026-12-29 ☕️ Google piraté : le code de Gemini 4 Hydrogen et de Gemini 4 Carbon a été récupéré <https://next.ink/brief-article/google-pirate-le-code-de-gemini-4-hydrogen-et-de-gemini-4-carbon-a-ete-recupere/>
  - 2026-12-29 Citrix alerte sur un piratage de son service de gestion des terminaux <https://next.ink/275892/citrix-alerte-sur-un-piratage-de-son-service-de-gestion-des-terminaux/>
  - 2026-12-29 Liaison, espionnage et puces NVIDIA : la justice singapourienne poursuit Megaspeed <https://next.ink/275867/liaison-espionnage-et-puces-nvidia-la-justice-singapourienne-poursuit-megaspeed/>
  - 2026-12-30 « Les altruistes efficaces ont raison sur presque tout », avance le patron de l’IA de Meta <https://next.ink/276200/les-altruistes-efficaces-ont-raison-sur-presque-tout-avance-le-patron-de-lia-de-meta/>
  - 2026-12-30 SpaceX veut lancer un réseau de satellites pour les communications lunaires : LunarLink <https://next.ink/276189/spacex-veut-lancer-un-reseau-de-satellites-pour-les-communications-lunaires-lunarlink/>
  - 2026-12-30 Firefox a gagné plus de 8 millions d’utilisateurs grâce au DMA <https://next.ink/276213/firefox-a-gagne-plus-de-8-millions-dutilisateurs-grace-au-dma/>
  - 2026-12-30 ☕️ Flock : Assemblée défacée <https://next.ink/brief-article/flock-assemblee-defacee/>
  - 2026-12-30 Avec l’IA générative, une littérature scientifique envahie par les citations hallucinées <https://next.ink/276084/avec-lia-generative-une-litterature-scientifique-envahie-par-les-citations-hallucinees/>
  - 2026-12-30 [MàJ] Comparatif géant d’une centaine d’IA pour coder en local : 29 petits modèles jusqu’à 5B <https://next.ink/268951/comparatif-geant-de-100-ia-pour-coder-en-local-on-debute-avec-les-modeles-jusqua-5b/>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items next-ink`
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 50 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 12 unseen in-window item(s)
  - 2026-12-30 Chicane: Tool hält AI-Angreifer in gefälschten Websites fest <https://borncity.com/blog/2026/12/31/chicane-tool-haelt-ai-angreifer-in-gefaelschten-websites-fest/>
  - 2026-12-30 noviscan: Software zur Videoüberwachung <https://borncity.com/blog/2026/12/31/noviscan-software-zur-videoueberwachung/>
  - 2026-12-30 Brettchen im Karton: iPad-Desaster in Schulen im Jahr 2026 <https://borncity.com/blog/2026/12/31/brettchen-im-karton-ipad-desaster-in-schulen-im-jahr-2026/>
  - 2026-12-30 ConfusedTCP: Linux-TCP/IP-Lücke (CVE-2026-157840) <https://borncity.com/blog/2026/12/30/confusedtcp-linux-tcp-ip-luecke-cve-2026-157840/>
  - 2026-12-30 mailcow 2026-12b: Kritisches Sicherheitsupdate in SOGo <https://borncity.com/blog/2026/12/30/mailcow-2026-12b-kritisches-sicherheitsupdate-in-sogo/> [covered? mailcow → 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported (publisher not cited, dated after its last update)]
  - 2026-12-30 CopperDragon ein chinesisches Cyberspionage-Ökosystem <https://borncity.com/blog/2026/12/30/copperdragon-ein-chinesisches-cyberspionage-oekosystem/>
  - 2026-12-30 IONOS-Vertrag: Plötzlich Sperre beim E-Mail-Versand? <https://borncity.com/blog/2026/12/30/ionos-vertrag-ploetzlich-sperre-beim-e-mail-versand/>
  - 2026-12-30 ASUS warnt vor Touchpad Driver-Schwachstelle (CVE-2026-137719) – Geräte aussortieren! <https://borncity.com/blog/2026/12/30/asus-warnt-vor-touchpad-driver-schwachstelle-cve-2026-137719-geraete-aussortieren/>
  - 2026-12-29 Desaster intelligente Strom- und Gaszähler Anno 2026 <https://borncity.com/blog/2026/12/30/desaster-intelligente-strom-und-gaszaehler/>
  - 2026-12-29 WTF: GMX, der Cloud-Speicher, Österreichs Urheberrechtsabgabe und Südtirol <https://borncity.com/blog/2026/12/29/wtf-gmx-der-cloud-speicher-oesterreichs-urheberrechtsabgabe-und-sued-tirol/>
  - 2026-12-29 STARFACE: Herunterfahren der Cloud-Instanzen bei netcup und Firstkolo erforderlich <https://borncity.com/blog/2026/12/29/starface-vserver-reboot-bei-netcup-und-firstkolo-erforderlich/> [covered? starface → 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do (publisher cited, dated after its last update)]
  - 2026-12-29 Sicherheits-News zum 29.12.2026 mit Ankündigung einer Änderung <https://borncity.com/blog/2026/12/29/sicherheits-news-sammelbeitrag-zum-29-12-2026/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 50 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/ --match /[0-9]{6,}/`
probe: new, 3 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  LIVE SVIZZERA 17 ore Mobiliare: quasi 700'000 clienti colpiti dall'attacco informatico <https://www.tio.ch/svizzera/cronaca/1971053/clienti-attacco-colpiti-sicurezza-servizi>
  -  LIVE LOSANNA 18 ore Attacco informatico al Comune, sottratti dati personali <https://www.tio.ch/svizzera/cronaca/1971045/dati-losanna-svizzera-stati-autorita>
  -  LIVE SVIZZERA 1 gior Datasport vittima di un attacco informatico <https://www.tio.ch/svizzera/cronaca/1970832/dati-societa-attacco-datasport-vittima>
notes … topic tags and section pages that the probe printed as new items. The recipe now keeps article paths only (`--match /[0-9]{6,}/`, a seven-digit article id), undated, compared with the last fire read.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 50 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 23 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-29 Cyberattaques: Genève met ses services en ligne en pause <https://www.tdg.ch/cyberattaques-geneve-met-ses-services-en-ligne-en-pause-411759657500>
  - 2026-12-30 Genève: la Restauration de 1813 est célébrée sur la Treille <https://www.tdg.ch/geneve-la-restauration-de-1813-est-celebree-sur-la-treille-972008381470>
  - 2026-12-30 Genève: le Conseil d’État ne dit pas non au gaz lacrymogène <https://www.tdg.ch/geneve-le-conseil-detat-ne-dit-pas-non-au-gaz-lacrymogene-648402746224>
  - 2026-12-30 Genève: la Restauration se célèbre le 31 décembre en ville <https://www.tdg.ch/geneve-la-restauration-se-celebre-le-31-decembre-en-ville-502073824026>
  - … 19 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 50 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 9 unseen in-window item(s)
  - 2026-12-30 Intégration : Boomi tente de s’adapter à l’IA souveraine et locale <https://www.lemagit.fr/actualites/366656124/Integration-Boomi-tente-de-sadapter-a-lIA-souveraine-et-locale>
  - 2026-12-30 Storage 43 : face à la pénurie de NAND, le secteur du stockage se réoriente vers les outils d’IA <https://www.lemagit.fr/actualites/366656179/Storage-43-Face-a-la-penurie-de-NAND-le-secteur-du-stockage-se-reoriente-vers-les-outils-dIA>
  - 2026-12-30 Storage 43 – Le stockage devient une usine de préparation des données pour l’IA <https://www.lemagit.fr/ezine/STORAGE/Storage-43-Le-stockage-devient-une-usine-de-preparation-des-donnees-pour-lIA>
  - 2026-12-30 Agents IA poètes : OpenAI ne veut pas froisser ses futurs modèles <https://www.lemagit.fr/actualites/366656177/Agents-IA-poetes-une-responsabilite-partagee-entre-lemploye-et-les-chercheurs-dOpenAI>
  - 2026-12-30 En 2026, l’IA souveraine fait toujours débat en Europe <https://www.lemagit.fr/actualites/366656080/En-2026-lIA-souveraine-fait-debat-en-Europe>
  - 2026-12-30 Stockage : Swarmfile partage des fichiers géants sans téléchargement <https://www.lemagit.fr/actualites/366656079/Stockage-Swarmfile-partage-des-fichiers-geants-sans-telechargement>
  - 2026-12-29 Lorsque la réponse à incident est débordée, il faut un plan B <https://www.lemagit.fr/actualites/366656166/Lorsque-la-reponse-a-incident-est-debordee-il-faut-un-plan-B>
  - 2026-12-29 Développer avec des agents d’IA : sept niveaux de maturité <https://www.lemagit.fr/conseil/Developper-avec-des-agents-dIA-sept-niveaux-de-maturite>
  - 2026-12-29 Les éditeurs tiennent leurs prix, les ESN plient <https://www.lemagit.fr/actualites/366656045/Les-editeurs-tiennent-leurs-prix-les-ESN-plient>
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 50 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 48 unseen in-window item(s) · the feed reaches back only to 2026-12-30T08:38Z: read the listing for what the source published between the lookback start and then · the 24 with a security word in the title lead, newest first within each group
  - 2026-12-31 Sotheby’s : données clients revendiquées par CuckLeaks, vérifications des entreprises au 31 décembre 2026 <https://www.dpo-partage.fr/sothebys-donnees-clients-revendiquees-cuckleaks-verifications-entreprises/>
  - 2026-12-30 Wetu : fuite de données chez le prestataire de Connections, vérifications des voyagistes et agences au 31 décembre 2026 <https://www.dpo-partage.fr/wetu-donnees-voyageurs-connections-verifications-voyagistes-agences/>
  - 2026-12-30 GL.iNet : routeurs et boîtiers KVM compromis via GoodCloud, vérifications des entreprises utilisatrices <https://www.dpo-partage.fr/gl-inet-goodcloud-routeurs-kvm-compromis-verifications-entreprises/>
  - 2026-12-30 Malware P7 sur iPhone : ce que change la campagne de décembre 2026 pour les entreprises et le mode Isolement <https://www.dpo-partage.fr/malware-p7-iphone-mode-isolement-rgpd/>
  - 2026-12-30 Exodus : cyberattaque revendiquée par Red John, vérifications des entreprises au 30 décembre 2026 <https://www.dpo-partage.fr/exodus-cyberattaque-revendiquee-red-john-verifications-entreprises/>
  - 2026-12-30 Clause de confidentialité prestataire : renforcer les contrats de nettoyage des entreprises en 2027 <https://www.dpo-partage.fr/clause-confidentialite-prestataire-nettoyage-rgpd/>
  - 2026-12-30 Cybersécurité 2027 : structures les plus exposées, données volées, arnaques et protections <https://www.dpo-partage.fr/cybersecurite-2027-prospective-menaces-fuites-arnaques/>
  - 2026-12-30 Fuite de données Ultra Premium Direct : réactions des structures clientes à l’incident détecté le 7 décembre 2026 <https://www.dpo-partage.fr/ultra-premium-direct-7-decembre-2026-premier-incident/>
  - 2026-12-30 Décider pour Paris : fuite de données revendiquée le 30 décembre 2026, vérifications pour les associations et collectifs <https://www.dpo-partage.fr/decider-paris-ville-de-paris-fuite-donnees-revendiquee-decembre-2026/>
  - 2026-12-30 Interflora : fuite de données revendiquée le 30 décembre 2026, vérifications pour les entreprises clientes <https://www.dpo-partage.fr/interflora-fuite-donnees-commandes-revendiquee-30-decembre-2026/>
  - 2026-12-30 Fuite de données Ultra Premium Direct : vérifications des clients après le second incident du 27 décembre 2026 <https://www.dpo-partage.fr/ultra-premium-direct-27-decembre-2026-second-incident/>
  - 2026-12-30 Marmiton : fuite de données revendiquée, vérifications des entreprises et partenaires au 30 décembre 2026 <https://www.dpo-partage.fr/marmiton-fuite-donnees-membres-revendiquee-decembre-2026/>
  - … 36 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …Added 2026-12-06T0355Z-intel: French data-protection practitioners' write-ups that link a victim's own channels and say what the notice leaves unpublished and what a customer does first; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## linformatique-org — Linformatique.org [standard/candidate, new, lookback 50 h, rss, rel C]
url https://www.linformatique.org · feed https://www.linformatique.org/feed/
probe: new, 80 unseen in-window item(s) · the feed reaches back only to 2026-12-29T06:44Z: read the listing for what the source published between the lookback start and then · the 6 with a security word in the title lead, newest first within each group
  - 2026-12-30 Lausanne confirme le vol de données après la cyberattaque <https://www.linformatique.org/lausanne-confirme-vol-donnees-personnelles-cyberattaque-wasp/>
  - 2026-12-30 Google et Cloudflare hébergent un tiers du phishing gratuit <https://www.linformatique.org/phisheye-google-cloudflare-hebergent-tiers-phishing-gratuit/>
  - 2026-12-30 Réparer Gluetun unhealthy, erreur default route et fuite DNS <https://www.linformatique.org/reparer-gluetun-unhealthy-default-route-not-found-dns/>
  - 2026-12-30 Une faille CVSS 10 dans ByteDance UI-TARS ouvre vos machines <https://www.linformatique.org/bytedance-ui-tars-faille-critique-agent-ia/>
  - 2026-12-29 Comparer Rclone 1.76 à rsync, Cyberduck, Syncthing et Restic <https://www.linformatique.org/comparer-rclone-1-76-rsync-cyberduck-syncthing-restic/>
  - 2026-12-29 Un faux e-mail bancaire exploite la cyberattaque du SPF Finances <https://www.linformatique.org/spf-finances-belgique-cyberattaque-600000-phishing-bancaire/>
  - 2026-12-30 Le Galaxy S27 Ultra miserait sur un capteur 200 Mpx ISOCELL HP6 <https://www.linformatique.org/galaxy-s27-ultra-capteur-200-mpx-isocell-hp6-samsung/>
  - 2026-12-30 Le bouton pour modifier vos messages a disparu de ChatGPT <https://www.linformatique.org/chatgpt-bouton-crayon-modifier-message-disparu-openai/>
  - 2026-12-30 Sécuriser Dozzle avec Authentik, users.yml et logs JSON Docker <https://www.linformatique.org/securiser-dozzle-authentik-users-yml-logs-json-docker/> [covered? authentik → 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication (publisher not cited, dated after its last update)]
  - … 71 more: `python3 tools/plan_sweep.py <run-id> --items linformatique-org`
notes …re services, quoting the victims' own notices. Reads through its RSS feed (WordPress, dated items); article pages read with extract. A relay, so leads only: corroborate from the victim notice or A/B journalism. Promote to active after 3 contributing runs. | 2026-12-24 2026-12-24T0355Z-intel: content verdict flagged no security vocabulary because the feed is general IT news; scoped as general-news.

## hn-incident-notices — Hacker News incident titles (hnrss.org) [standard/candidate, new, lookback 50 h, rss, rel D]
url https://news.ycombinator.com/newest · feed https://hnrss.org/newest?q=%22security+incident%22+OR+breach+OR+hacked+OR+compromised+OR+backdoor&points=20&search_attrs=title&count=30
probe: new, 2 unseen in-window item(s)
  - 2026-12-29 Troomi: “Military-grade security” for kids, zero-grade security in practice <https://pentester.ca/blog/troomi>
  - 2026-12-29 Every "rogue AI" incident was prompted to go rogue <https://emeraldbook.org/news/dec-2526-2/>
notes … own incident notices within the hour or two (ZeroTier 2026-12-25T02:49Z, 66 minutes before the fire that missed it, anacron 2026-12-24T19:48Z). About one matching title a day, many of them off topic.

## bluewin-ch-schweiz — blue News (bluewin.ch), Schweiz section, Keystone-SDA wire text [standard/active, rotation, lookback 50 h, bridge, rel B]
url https://www.bluewin.ch/de/news/schweiz/
notes …`news-search --country CH --resolve`. Wire text, so reliability B (agency copy of first-hand statements). | 2026-12-21 (2026-12-21T0355Z-intel): promoted candidate to active, cited by published entries from 5 distinct runs (latest 2026-12-18T0355Z-intel; sources.promotion_due) | 2026-12-29 2026-12-29T0355Z-intel: general Swiss news section, so the health check no longer expects security vocabulary

## sec-disclosures-edgar — SEC EDGAR (8-K cyber filings) [standard/active, rotation, lookback 50 h, api, rel A]
url https://efts.sec.gov/LATEST/search-index?q=%22Item+1.05%22&forms=8-K · recipe `sec-edgar 8k`
probe: failed — upstream HTTP 403 for https://efts.sec.gov/LATEST/search-index?q=%22Item+1.05%22&forms=8-K&dateRange=custom&startdt=2026-12-17&enddt=2026-12-31
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …nt%22%20OR%20%22unauthorized%20access%22&forms=8-K&dateRange=custom&startdt=2026-10-21&enddt=2026-10-24'` works and found the Quest Diagnostics 8-K (item 8.01). Recipe confirmed, not a failure. | 2026-12-03 (platform review, v4.64): the probe reads `sec-edgar 8k --feed`, the last 14 days' 8-K filings that report Item 1.05 themselves (the full-text search also matches filings that only mention it).

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour story the neighbour public-sector list below lacks (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
11 article(s) an earlier fire's agents already saw are left out.
2026-12-31 01:30Z | Blick | blick.ch | de | Cyberangriff auf Mieterverband: Hacker klauen Daten
2026-12-30 23:52Z | Blick | blick.ch | fr | La cyberattaque contre la Mobilière est bien plus grave que prévu → https://www.blick.ch/fr/suisse/cyberattaque-contre-la-mobiliere-700000-clients-touches/dd0n09l
2026-12-30 21:38Z | zentralplus | zentralplus.ch | de | Magic Pass von Cyberangriff betroffen → https://www.zentralplus.ch/news/magic-pass-von-cyberangriff-betroffen-2922060/
2026-12-30 21:19Z | Le Nouvelliste | lenouvelliste.ch | fr | Le Magic Pass victime d’une cyberattaque: des données personnelles potentiellement dérobées → https://www.lenouvelliste.ch/fait-divers/le-magic-pass-victime-dune-cyberattaque-des-donnees-personnelles-potentiellement-derobees-1527270
2026-12-30 20:55Z | Watson | watson.ch | de | Magic Pass von Cyberangriff betroffen → https://www.watson.ch/wirtschaft/schweiz/465560396-magic-pass-von-cyberangriff-betroffen
2026-12-30 20:30Z | Nau.ch | nau.ch | de | Magic Pass gehackt – Kundendaten betroffen → https://www.nau.ch/news/schweiz/magic-pass-gehackt-kundendaten-betroffen-67220288
2026-12-30 19:11Z | SRF | srf.ch | de | Nach Cyberangriff: Mobiliar ruft ihre Kunden zur Vorsicht auf → https://www.srf.ch/news/wirtschaft/nach-cyberangriff-mobiliar-ruft-ihre-kunden-zur-vorsicht-auf
2026-12-30 16:23Z | RSI | rsi.ch | it | Google vittima di un attacco informatico
2026-12-30 15:57Z | Watson | watson.ch | de | Hacker stiehlt Googles KI-Modelle und der Tech-Gigant lässt die wichtigste Frage offen (not among the 289 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-30 15:56Z | zentralplus | zentralplus.ch | de | Auch Mieterverband meldet Cyberangriff → https://www.zentralplus.ch/news/auch-mieterverband-meldet-cyberangriff-2922002/
2026-12-30 15:46Z | muula.ch | muula.ch | de | Mobiliar gesteht gigantischen Cyberangriff ein
2026-12-30 15:32Z | Watson | watson.ch | de | Cyberangriff auf den Mieterverband: Auch IBAN-Nummern gestohlen → https://www.watson.ch/schweiz/digital/950065255-cyberangriff-auf-den-mieterverband-auch-iban-nummern-gestohlen
2026-12-30 15:26Z | Nau.ch | nau.ch | de | Hacker klauen Zahlungsdaten beim Schweizer Mieterverband → https://www.nau.ch/news/schweiz/hacker-klauen-zahlungsdaten-beim-schweizer-mieterverband-67220257
2026-12-30 15:24Z | Watson | watson.ch | de | Premier: Grosse Welle von Cyberangriffen trifft Frankreich → https://www.watson.ch/digital/international/204820834-grosse-welle-von-cyberangriffen-trifft-frankreich
2026-12-30 15:18Z | 24 Heures | 24heures.ch | fr | Le paiement en ligne des amendes françaises rouvre après une cyberattaque présumée → https://www.24heures.ch/france-paiement-des-amendes-reouvert-apres-une-cyberattaque-169511896669
2026-12-30 13:49Z | Le Matin | lematin.ch | fr | Libertic: une cyberattaque expose données sensibles de membres en Suisse romande → https://www.lematin.ch/story/cyberattaque-des-donnees-intimes-d-un-site-libertin-volees-par-des-pirates-103694209
2026-12-30 12:49Z | Nau.ch | nau.ch | de | Stadt Lausanne bestätigt Datendiebstahl → https://www.nau.ch/politik/bundeshaus/stadt-lausanne-bestatigt-datendiebstahl-67220206
2026-12-30 12:34Z | Le Matin | lematin.ch | fr | La Mobilière: 700’000 clients touchés par une cyberattaque massive → https://www.lematin.ch/story/cyberattaque-les-donnees-de-700-000-clients-de-la-mobiliere-aspirees-103694175
2026-12-30 12:34Z | The Cryptonomist | cryptonomist.ch | it | Cyberattacco a RS Group: ricavi a rischio per 100 milioni → https://cryptonomist.ch/2026/12/30/cyberattacco-a-rs-group/
2026-12-30 12:01Z | Nau.ch | nau.ch | de | Cyberangriffe bringen Nordkorea Beute in Milliardenhöhe → https://www.nau.ch/news/ausland/cyberangriffe-bringen-nordkorea-beute-in-milliardenhohe-67220186
2026-12-30 12:01Z | rts.ch | rts.ch | fr | La Mobilière revoit nettement à la hausse le nombre de ses clients concernés par une cyberattaque
2026-12-30 11:45Z | rts.ch | rts.ch | fr | Cyberattaque: la Ville de Lausanne confirme le vol de données personnelles
2026-12-30 11:39Z | SRF | srf.ch | de | Wie es zum erfolgreichen Hackerangriff auf Google kommen konnte → https://www.srf.ch/news/international/cyberangriff-auf-google-auch-die-grossen-koennen-sich-nicht-zu-100-prozent-schuetzen
2026-12-30 11:37Z | Watson | watson.ch | fr | La cyberattaque contre La Mobilière a touché 700 000 clients → https://www.watson.ch/fr/suisse/cybercrime/662100889-la-cyberattaque-contre-la-mobiliere-a-touche-700-000-clients
2026-12-30 11:34Z | Watson | watson.ch | de | Lausanne bestätigt Datendiebstahl und wird erpresst → https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst
2026-12-30 11:13Z | Cash | cash.ch | de | Mobiliar: Knapp 700'000 Kunden von Cyberattacke betroffen → https://www.cash.ch/news/top-news/mobiliar-knapp-700000-kunden-von-cyberattacke-betroffen-995538
2026-12-30 10:50Z | 24 Heures | 24heures.ch | fr | La Mobilière a vu les données de 700’000 clients tomber aux mains de pirates → https://www.24heures.ch/la-mobiliere-la-cyberattaque-touche-700000-clients-100257618357
2026-12-30 10:24Z | finews.ch | finews.ch | de | Cyberangriff auf Mobiliar trifft Hunderttausende von Kunden → https://www.finews.ch/news/versicherungen/75214-cyberangriff-mobiliar-offline-kundendaten
2026-12-30 10:22Z | Sarganserländer | sarganserlaender.ch | de | Mobiliar: Cyberangriff auf 700'000 Kunden
2026-12-30 10:20Z | La Télé | latele.ch | fr | Cyberattaque à Lausanne : la Ville confirme un vol de données personnelles
2026-12-30 10:17Z | Corriere del Ticino | cdt.ch | it | Attacco hacker alla Mobiliare, rubati i dati di 700 mila clienti
2026-12-30 10:14Z | Nau.ch | nau.ch | de | Cyberangriff auf Mobiliar betrifft 700'000 Kunden → https://www.nau.ch/news/wirtschaft/mobiliar-cyberangriff-auf-700000-kunden-67220168
2026-12-30 10:13Z | investrends.ch | investrends.ch | de | Mobiliar: Knapp 700'000 Kunden von Cyberattacke betroffen | News | Aktuell
2026-12-30 10:13Z | investrends.ch | investrends.ch | de | Mobiliar: Knapp 700'000 Kunden von Cyberattacke betroffen | Versicherungen | Themen
2026-12-30 10:12Z | GMX | gmx.ch | de | Mobiliar: Cyberangriff auf 700'000 Kunden
2026-12-30 10:12Z | GMX | gmx.ch | de | Cyberangriff auf Mobiliar: 700'000 Kunden betroffen
2026-12-30 10:11Z | blue News | bluewin.ch | de | 700'000 Kundendaten bei Cyberangriff gegen Mobiliar betroffen → https://www.bluewin.ch/de/digital/mobiliar-knapp-700-000-kunden-von-cyberattacke-betroffen-li.3734668
2026-12-30 09:50Z | Corriere del Ticino | cdt.ch | it | Attacco hacker a Losanna, sottratti dati personali
2026-12-30 09:50Z | Ticinonews | ticinonews.ch | it | Losanna, rubati dati personali: sito e Vélobox ancora fuori uso
2026-12-30 09:33Z | Le Nouvelliste | lenouvelliste.ch | fr | Cyberattaque à Lausanne: des données personnelles ont été volées → https://www.lenouvelliste.ch/vaud/cyberattaque-a-lausanne-des-donnees-personnelles-ont-ete-volees-1527218
2026-12-30 09:13Z | 20 Minuten | 20min.ch | fr | Cyberattaque à Lausanne: des données personnelles ont bel et bien été dérobées → https://www.20min.ch/fr/story/cyberattaque-a-lausanne-des-donnees-personnelles-ont-bel-et-bien-ete-derobees-103694063
2026-12-30 09:11Z | rts.ch | rts.ch | fr | Cyberattaque: la Ville de Lausanne confirme un vol de données personnelles
2026-12-30 08:55Z | Blick | blick.ch | fr | Des données personnelles volées à la Ville de Lausanne → https://www.blick.ch/fr/suisse/romande/cyberattaque-a-lausanne-des-donnees-personnelles-volees/w7kl8wq
2026-12-30 08:29Z | 24 Heures | 24heures.ch | fr | Lausanne victime d’une cyberattaque, des données personnelles ont été volées → https://www.24heures.ch/cyberattaque-la-ville-de-lausanne-confirme-un-vol-de-donnees-personnelle-289096290366
2026-12-30 07:02Z | Finanz und Wirtschaft | fuw.ch | de | Google: Hacker stiehlt Code von zwei KI-Modellen → https://www.fuw.ch/google-hacker-stiehlt-code-von-zwei-ki-modellen-922125465406
2026-12-29 22:40Z | Corriere del Ticino | cdt.ch | it | Kiev sotto attacco missilistico, potenti esplosioni in città
2026-12-29 21:08Z | Corriere del Ticino | cdt.ch | it | Google, sottratto il codice di due modelli di IA durante un attacco hacker
2026-12-29 20:39Z | Pokipsie Network | pokipsie.ch | de | Hackerangriff bei Google: Code von zwei Gemini-Modellen kopiert
2026-12-29 18:37Z | imTicker | imticker.ch | de | Cyberangriff auf Lausanne: IT-Systeme der Stadt betroffen → https://imticker.ch/cyberangriff-auf-lausanne-it-systeme-der-stadt-betroffen/
2026-12-29 16:00Z | Watson | watson.ch | fr | Vous faites vos achats en ligne? Alors ce piratage vous concerne probablement (not among the 289 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-29 13:24Z | Le Matin | lematin.ch | fr | Cyberattaque sur la Grande Loge de France: 31'000 francs-maçons potentiellement exposés → https://www.lematin.ch/story/grande-loge-de-france-secrets-eventes-des-donnees-des-francs-macons-ont-ete-piratees-103693332
2026-12-29 12:11Z | Nau.ch | nau.ch | de | Stiftung für Konsumentenschutz: Datenleck im Newsletter-System → https://www.nau.ch/news/schweiz/stiftung-fur-konsumentenschutz-datenleck-im-newsletter-system-67219988
2026-12-29 10:42Z | Engadiner Post | engadinerpost.ch | de | Cyberangriff auf Datasport
2026-12-29 10:38Z | Watson | watson.ch | de | Stiftung für Konsumentenschutz: Datenleck im Newsletter-System → https://www.watson.ch/schweiz/digital/377824613-stiftung-fuer-konsumentenschutz-datenleck-im-newsletter-system
2026-12-29 09:43Z | Watson | watson.ch | de | Warum ein einzelner Hack bei einem Online-Shop-Dienstleister weltweit Millionen trifft (not among the 289 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-29 09:32Z | zentralplus | zentralplus.ch | de | Cyberangriff auf Landi → https://www.zentralplus.ch/news/cyberangriff-auf-landi-2921631/
2026-12-29 09:27Z | Corriere del Ticino | cdt.ch | it | Dopo un ciberattacco a Landi, ignoti accedono ai dati dei clienti
2026-12-29 08:44Z | Nau.ch | nau.ch | de | Nach Cyberattacke auf Landi: Unbefugte greifen auf Daten zu → https://www.nau.ch/news/wirtschaft/nach-cyberattacke-auf-landi-unbefugte-greifen-auf-daten-zu-67219922
2026-12-29 08:43Z | rts.ch | rts.ch | fr | Cyberattaque : les perturbations se prolongent pour les TL et les TPG
2026-12-29 08:00Z | Blick | blick.ch | de | Grosse Übersicht: Immer mehr Hacker-Angriffe in der Schweiz (not among the 373 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-29 07:38Z | Corriere del Ticino | cdt.ch | it | Datasport vittima di un attacco informatico
2026-12-29 07:27Z | Ticinonline | tio.ch | it | Datasport vittima di un attacco informatico → https://www.tio.ch/svizzera/cronaca/1970832/dati-societa-attacco-datasport-vittima
2026-12-29 05:46Z | Watson | watson.ch | de | Hacker stehlen über eine Million Daten bei Datasport (not among the 289 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-29 04:46Z | SRF | srf.ch | de | Ex-Armeechef Thomas Süssli zu den aktuellen Cyberangriffen (not among the 112 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)

## Neighbour public-sector sweep (run by the planner: Google News DE, AT, FR, IT editions, the window only)
Incident headlines naming a municipality, a regional government, a university, a hospital or a public-sector IT supplier in a neighbour country, newest first. Such a victim shows a pattern the constituency shares (a supplier serving many authorities, a university portal), so weigh each against PD-11 before you drill it, and claim it first. A line marked `[covered? …]` names an in-window entry.
27 article(s) an earlier fire's agents already saw are left out.
21 headline(s) naming no cyber incident in the title, or from a home-country outlet the press sweep above lists, are left out.
2026-12-31 01:25Z | Il Messaggero | ilmessaggero.it | IT | Il “regalo” sotto l’albero degli hacker: la carica dei 101 attacchi a Natale → https://www.ilmessaggero.it/italia/attacchi_hacker_natale_101_raid_nexi_cse_a2a-9978995.html
2026-12-31 00:00Z | Aachener Zeitung | aachener-zeitung.de | DE | Rückblick auf den Cyberangriff: Als im Rathaus wieder Schreibmaschinen zum Einsatz kamen
2026-12-30 23:26Z | Journal du Togo | journaldutogo.com | FR | Cyberattaque contre la BOAD : LockBit revendique le vol de 257 Go de données et réclame une rançon → https://www.journaldutogo.com/cyberattaque-contre-la-boad-lockbit-revendique-le-vol-de-257-go-de-donnees-et-reclame-une-rancon/
2026-12-30 22:46Z | ZDFheute | zdfheute.de | DE | Zahlreiche Cyberattacken auf Banken in Europa → https://www.zdfheute.de/panorama/cyberattacke-hacker-angriffe-europa-100.html
2026-12-30 22:03Z | Allora! Italian Australian News | alloranews.com | IT | Italia sotto attacco informatico → https://alloranews.com/italia/italia-sotto-attacco-informatico/
2026-12-30 20:12Z | DACHIST | dachist.org | AT | Cyberangriffe auf niederländische Banken mit künstlicher Intelligenz
2026-12-30 19:54Z | Outre-mer La 1ère | la1ere.franceinfo.fr | FR | Le gouvernement calédonien victime d'une cyberattaque, des données personnelles compromises
2026-12-30 19:11Z | Primaonline | primaonline.it | IT | La banca è chiusa per attacco informatico
2026-12-30 18:24Z | MDR.de | mdr.de | AT | Daten bei Hackerangriff auf Landesbehörde in Sachsen-Anhalt abgerufen — LKA ermittelt → https://www.mdr.de/nachrichten/sachsen-anhalt/daten-abgerufen-lka-ermittlungen,cyberangriff-landesbehoerde-100.html
2026-12-30 18:17Z | MarketScreener Schweiz | ch.marketscreener.com | DE | Cyberangriff auf IT-Dienstleister betrifft Dutzende italienische Finanzunternehmen, wie aus Kreisen verlautet
2026-12-30 18:17Z | Zonebourse Suisse | ch.zonebourse.com | FR | Une cyberattaque contre un prestataire informatique affecte des dizaines d’entreprises financières italiennes, selon des sources
2026-12-30 18:17Z | Boursorama | boursorama.com | FR | Une cyberattaque contre un prestataire informatique touche des dizaines d'établissements financiers italiens, → https://www.boursorama.com/bourse/actualites/une-cyberattaque-contre-un-prestataire-informatique-touche-des-dizaines-d-etablissements-financiers-italiens-selon-des-sources-e89b377e526253f362517abec4ae0562
2026-12-30 18:17Z | TradingView | fr.tradingview.com | FR | Une cyberattaque contre un prestataire informatique touche des dizaines d'établissements financiers italiens, selon des sources
2026-12-30 18:08Z | DIE ZEIT | zeit.de | AT | Internetkriminalität: Cyberangriff auf Landesvermessungsamt
2026-12-30 18:07Z | stol.it | stol.it | DE | Premier: Große Welle von Cyberangriffen trifft Frankreich
2026-12-30 18:00Z | H@llAnzeiger | hallanzeiger.de | AT | Cyberangriff auf IT-Systeme des Landes Sachsen-Anhalt → https://www.hallanzeiger.de/aktuelle_nachrichten_land_sachsen_anhalt/30-12-2026-cyberangriff-auf-it-systeme-des-landes-sachsen-anhalt
2026-12-30 17:50Z | Ouest-France | ouest-france.fr | FR | Une enquête en cours sur la cyberattaque qui a visé Isoskele, la filiale de La Poste qui a pour client Canal+ → https://www.ouest-france.fr/societe/cyberattaque/une-enquete-en-cours-sur-la-cyberattaque-qui-a-vise-isoskele-la-filiale-de-la-poste-qui-a-pour-client-canal-812898ae-0476-11f2-9efb-48a3d252f214
2026-12-30 17:42Z | TAG24 | tag24.de | AT | Cyberangriff auf IT-Systeme von Sachsen-Anhalt entdeckt
2026-12-30 17:40Z | BsNews.it | bsnews.it | IT | Paratico, attacco hacker al Comune durante le feste di Natale: Municipio chiuso fino al 31 dicembre
2026-12-30 17:14Z | Cyberattaque.org | cyberattaque.org | FR | Ville de Paris : plus de 6 400 comptes de sa plateforme citoyenne en fuite → https://www.cyberattaque.org/ville-de-paris-plus-de-6-400-comptes-de-sa-plateforme-citoyenne-en-fuite/

# Victim channels behind covered incidents — 6 changed of 28 watched (0 seeded, 6 unreadable, 16 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041
entries 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · +27/−10 lines since 2026-12-29T0355Z-intel (2026-12-29)
  + Updated 15:30 UTC 2026-12-30
  + date_modified: "2026-12-30" # meta datemodified
  + title: Galaxy.ansible.com is in limited functionality mode
  + url: https://forum.ansible.com/t/galaxy-ansible-com-is-in-limited-functionality-mode/47041
  + description: "⚠ galaxy.ansible.com is in limited functionality mode. We completed our inspection of the entirety of artifacts in the Ansible Community Galaxy production database, including collections and roles. We compa
  + `galaxy.ansible.com` is in *limited functionality* mode.
  + We completed our inspection of the entirety of artifacts in the Ansible Community Galaxy
  + production database, including collections and roles. We compared these artifacts against on-
  + … 19 more added lines (read the cached page)

## https://status.clickdimensions.com/incidents/ssjkfrq1f1h4
entries 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · +25/−0 lines since 2026-12-25T0355Z-intel (2026-12-25)
  + This is an update regarding our investigation into the unusual activity associated with credentials used by ClickDimensions to connect to customer environments.
  + We recognize how disruptive this is, particularly over the holiday, and we are grateful for your continued patience. We will share the next update as soon as we have confirmed information to report.
  + Your Environment:
  + Our visibility into activity occurring within your organization's Microsoft Dynamics CRM environment and other connected applications is limited. For this reason, we are unable to determine the full extent of any unautho
  + Recommended Customer Investigation:
  + We strongly encourage your organization to conduct its own investigation to determine whether any unauthorized activity occurred within your environment.
  + Specifically, we recommend that your IT or security team make the following reviews beginning December 16, 2026 forward:
  + 1. Review Microsoft Dynamics CRM activity. Examine available CRM audit logs and other relevant activity records , to identify any unusual activity involving the ClickDimensions service user or associated application cred
  + … 17 more added lines (read the cached page)

## https://www.blackboard.com/outage-updates
entries 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer · +42/−8 lines since 2026-12-28T0355Z-intel (2026-12-28)
  + Last Updated: December 29, 3:00pm ET
  + date_modified: "2026-12-29" # JSON-LD dateModified
  + Based on our investigation to date, technical integrations were not part of the attack vector, and we have no indications at this time that the threat actor used external systems or retrieved any data from third-party sy
  + For most customers, no. For customers that have not yet updated their SAML configuration, they will need to take certain steps as outlined in our September 1, 2026 product notifications/support article available to custo
  + If your users are having trouble with single sign-on (SSO), review the [SAML configuration instructions](https://support.blackboard.com/en/articles/18242966-blackboard-security-update-saml-sso-configuration-changes) or c
  + title: Blackboard LMS Outage Status & FAQs
  + description: Blackboard LMS is restored for most institutions as of December 28, 2026. Read the latest updates and answers.
  + pagetype: webpage
  + … 34 more added lines (read the cached page)

## https://datasport.com/en/cyberangriff
entries 2026-12-29/datasport-attackers-copied-online-registrations-and-the-myds · +1/−1 lines since 2026-12-29T0355Z-intel (2026-12-29)
  + As of 29 December 2026

## https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall
entries 2026-12-25/cleverreach-breach-intruders-exploited-an-unknown-flaw · +1/−1 lines since 2026-12-29T0355Z-intel (2026-12-29)
  + | **Auftragsdaten (nur in betroffener Versandzone)** | Falls Ihr Account betroffen ist, sind **ausschließlich die E-Mail-Adressen** Ihrer Empfänger betroffen – keinerlei weitere Empfängerdaten. Eine Zuordnung der betroff

## https://www.abacus.ch/cyberangriff
entries 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities · +1/−1 lines since 2026-12-22T0355Z-intel (2026-12-22)
  + url: https://www.abacus.ch/cyberangriff/login?return_url=https://www.abacus.ch/cyberangriff&cHash=b868aeb6faff2b47520fa9d0d3c9380b

Unreadable this fire (open one by hand only when its incident is still developing): https://api.adoptium.net/v3/info/available_releases (fetch_source: all transports failed for https://api.adoptium.net/v3/info/available_releases: direct=(direct HTTP 200, 428 B); trafilatura=(no readable body); ji); https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/ (fetch_source: all transports failed for https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-); https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php (fetch_source: all transports failed for https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php: direct=(<urlopen error [Errno 104] Conn); https://www.berikon.ch/_rte/information/3099892 (fetch_source: all transports failed for https://www.berikon.ch/_rte/information/3099892: direct=(<urlopen error [Errno 104] Connection reset by peer>); trafilat); https://www.berikon.ch/_rte/information/3100099 (fetch_source: all transports failed for https://www.berikon.ch/_rte/information/3100099: direct=(<urlopen error [Errno 104] Connection reset by peer>); trafilat); https://www.oberentfelden.ch/_rte/information/3100051 (fetch_source: all transports failed for https://www.oberentfelden.ch/_rte/information/3100051: direct=(<urlopen error [Errno 104] Connection reset by peer>); tr)

Home-region incident entries that moved in the last days and cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox (lausanne ville cyberattack; primary www.swissinfo.ch)

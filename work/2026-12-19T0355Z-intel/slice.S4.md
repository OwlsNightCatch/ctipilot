# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 11 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 9 unseen in-window item(s)
  - 2026-12-18 Quest Diagnostics breach exposes health data of 2.45 million patients <https://www.bleepingcomputer.com/news/security/quest-diagnostics-breach-exposes-health-data-of-245-million-patients/>
  - 2026-12-18 FreshBooks takes accounting platform offline after security threat <https://www.bleepingcomputer.com/news/security/freshbooks-takes-accounting-platform-offline-after-security-threat/>
  - 2026-12-18 Polish energy giants hit by cyberattacks disrupting gas station sales <https://www.bleepingcomputer.com/news/security/polish-energy-giants-hit-by-cyberattacks-disrupting-gas-station-sales/>
  - 2026-12-18 Side-channel attack could leak 1Password vault data to any site <https://www.bleepingcomputer.com/news/security/side-channel-attack-could-leak-1password-vault-data-to-any-site/>
  - 2026-12-18 Chatbots Are Your Frontline and Your Biggest Risk <https://www.bleepingcomputer.com/news/security/chatbots-are-your-frontline-and-your-biggest-risk/>
  - 2026-12-18 New Barracuda ESG vulnerability exploited in zero-day attacks <https://www.bleepingcomputer.com/news/security/barracuda-patches-security-gateway-zero-day-exploited-in-attacks/>
  - 2026-12-18 Deloitte data breach exposed info of nearly 390,000 employees <https://www.bleepingcomputer.com/news/security/deloitte-breach-exposed-payroll-data-of-nearly-390-000-employees/>
  - 2026-12-18 SonicWall warns of critical SMA1000 flaw targeted in attacks <https://www.bleepingcomputer.com/news/security/sonicwall-warns-of-critical-sma1000-flaw-targeted-in-attacks/>
  - 2026-12-18 1Password links November security breach to fake job interview <https://www.bleepingcomputer.com/news/security/1password-links-november-security-breach-to-fake-job-interview/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cnil-fr — CNIL France [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.cnil.fr/fr/actualites · feed https://www.cnil.fr/rss · recipe `url --direct https://www.cnil.fr/fr/actualites`
probe: new, 2 unseen in-window item(s)
  - 2026-12-18 Revoir le webinaire - La procédure de sanction simplifiée <https://www.cnil.fr/fr/webinaire-sanction-simplifiee>
  - 2026-12-18 Actualité du CEPD : avis sur les données d’infractions pénales et approbation des critères de certification « sous-traitant » de la CNIL <https://www.cnil.fr/fr/cepd-avis-donnees-infractions-penales>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-18 Brave Search adds AI planning boards with encrypted sharing <https://cyberinsider.com/brave-ask-boards-ai-planning-feature/>
  - 2026-12-18 New open-source tool sends encrypted messages offline using sound <https://cyberinsider.com/undertone-offline-encrypted-messaging-sound/>
  - 2026-12-18 Candiru targeted WeChat users with zero-click Android exploit <https://cyberinsider.com/wechat-android-zero-click-badfriend-candiru-spyware/>
  - 2026-12-18 1Password autofill flaw lets websites see users’ email addresses <https://cyberinsider.com/1password-browser-extension-autofill-data-leak/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-18 US State Department takes some systems offline following ‘potential security incident,’ internal memo shows <https://databreaches.net/2026/12/18/us-state-department-takes-some-systems-offline-following-potential-security-incident-internal-memo-shows/>
  - 2026-12-18 AT&T pays $59M to settle lawsuits over data breaches after hackers took 39M Social Security numbers and call logs <https://databreaches.net/2026/12/18/att-pays-59m-to-settle-lawsuits-over-data-breaches-after-hackers-took-39m-social-security-numbers-and-call-logs/>
  - 2026-12-18 Woolworths cyberattack: online shopping shut until 2027 after A$180 million sales hit <https://databreaches.net/2026/12/18/woolworths-cyberattack-online-shopping-shut-until-2027-after-a180-million-sales-hit/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 23 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-18 Nation Informatique & Azaccessoires (via Arobases) <https://frenchbreaches.com/alertes/nation-informatique-azaccessoires-via-arobases-mxsvlvcmiiel7nij0yd>
  - 2026-12-19 Grand Albigeois (via GESBAC) <https://frenchbreaches.com/alertes/grand-albigeois-via-gesbac-mxtsv0txh52u20mzvag>
  - 2026-12-19 Le Creuset (via Yotpo) <https://frenchbreaches.com/alertes/le-creuset-via-yotpo-mxtss6rlybdo846l0g>
  - 2026-12-19 Zoomalia <https://frenchbreaches.com/alertes/zoomalia-mxtpregho7pz3w7ihyg>
  - 2026-12-19 Cycletyres (via Yotpo) <https://frenchbreaches.com/alertes/cycletyres-via-yotpo-mxtmlxk4sq1zl4lod8j>
  - 2026-12-19 Lecyclo (via Yotpo) <https://frenchbreaches.com/alertes/lecyclo-via-yotpo-mxtmf66ght9mnydtyec>
  - 2026-12-18 Les Sables d'Olonne Agglomération (via GESBAC) <https://frenchbreaches.com/alertes/les-sables-d-olonne-agglom-ration-via-gesbac-mxtlc2uqiwbdgz44li>
  - 2026-12-18 SPF Finances (Belgique) <https://frenchbreaches.com/alertes/spf-finances-belgique-mxtc8fk7j2wpx9dy>
  - 2026-12-18 Nalo <https://frenchbreaches.com/alertes/nalo-mxtb6avrstm4akwfezm>
  - 2026-12-18 Xpollens (Bitstack) <https://frenchbreaches.com/alertes/xpollens-bitstack-mxt9gazik090a77vm3q>
  - 2026-12-18 TDAH France <https://frenchbreaches.com/alertes/tdah-france-mxt7whp2ipfpbrx41kh>
  - 2026-12-18 Passage du désir (via Yotpo) <https://frenchbreaches.com/alertes/passage-du-d-sir-via-yotpo-mxt3sv36t5iehn9n>
  - … 11 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-18T14:35Z: read the listing for what the source published between the lookback start and then
  - 2026-12-19 Zoomalia : fuite de données touchant les clients de l'animalerie en ligne <https://fuitesinfos.fr/article/2026-12-18-zoomalia>
  - 2026-12-18 Passage du Désir : fuite de données touchant les clients via Yotpo <https://fuitesinfos.fr/article/2026-12-18-passage-du-desir>
  - 2026-12-18 Nalo : fuite de données par un formulaire de contact du site <https://fuitesinfos.fr/article/2026-12-11-nalo>
  - 2026-12-18 Paymium : fuite de données chez son prestataire Powens <https://fuitesinfos.fr/article/2026-12-18-paymium>
  - 2026-12-18 TDAH France : fuite de données revendiquée portant sur 55 782 lignes <https://fuitesinfos.fr/article/2026-12-18-tdah-france>
  - 2026-12-18 Xpollens : fuite de données touchant des utilisateurs de Bitstack <https://fuitesinfos.fr/article/2026-12-18-xpollens>
  - 2026-12-18 Lycée Jean Moulin de Béziers : fuite revendiquée de 1 843 fichiers <https://fuitesinfos.fr/article/2026-12-18-lycee-jean-moulin-de-beziers>
  - 2026-12-18 Flaconi : fuite de données après le piratage de son prestataire Yotpo <https://fuitesinfos.fr/article/2026-12-18-flaconi>
  - 2026-12-18 Direction générale de la cohésion sociale : fuite de données sur des signalements <https://fuitesinfos.fr/article/2026-12-18-direction-generale-de-la-cohesion-sociale>
  - 2026-12-18 IKEA : fuite de données chez le prestataire qui gère ses avis clients <https://fuitesinfos.fr/article/2026-12-18-ikea>
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-19 Sicherheits-News zum 19.12.2026 <https://borncity.com/blog/2026/12/19/sicherheits-news-zum-19-12-2026/>
  - 2026-12-18 Risiko Kreditkartenbetrug aus vermutetem Datenabfluss (ein Fall aus Nov. 2025) <https://borncity.com/blog/2026/12/19/eine-hotelbuchung-mit-mutmasslichem-datenabfluss-aus-nov-2025/>
  - 2026-12-18 Reisebuchungen: Sicherheitsvorfälle bei Booking.com, Feratel, OBS, Hostelworld, Club Med <https://borncity.com/blog/2026/12/18/reisebuchungen-sicherheitsvorfaelle-bei-booking-com-feratel-osb-hostelworld/>
  - 2026-12-18 Windows 11: Noch ein Boot-Loop-(VBS)-Problem? (Dez. 2026) <https://borncity.com/blog/2026/12/18/windows-11-noch-ein-boot-loop-vbs-problem-dez-2026/>
  - 2026-12-18 Sicherheits-News zum 18.12.2026 – der helle Wahnsinn <https://borncity.com/blog/2026/12/18/sicherheits-news-zum-18-12-2026-der-helle-wahnsinn/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/`
probe: new, 5 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  LIVE SVIZZERA 18 ore Hacker in azione: presa di mira anche GastroSuisse <https://www.tio.ch/svizzera/attualita/1969381/attacco-gastrosuisse-clienti-associazione-invita>
  -  LIVE CRONACA 21 ore Attacco hacker sotto Natale: buoni Rituals bloccati e maxi furto dati su Galaxus <https://www.tio.ch/dal-mondo/cronaca/1969345/dati-gruppo-regalo-aver-rituals-attacco-galaxus-record-sottratto-azienda>
  -  carabinieri <https://www.tio.ch/temi/carabinieri>
  -  polizia <https://www.tio.ch/temi/polizia>
  -  CONSIGLIO DEGLI STATI <https://www.tio.ch/temi/consiglio-degli-stati>
notes …set so the planner probes this record mechanically, tested live: the topic page's links read as an undated sitemap: after the first read only new links show, every article of the topic being on point.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 6 unseen in-window item(s)
  - 2026-12-18 Le laboratoire d’IA de Salesforce parie sur l’amélioration auto-récursive <https://www.lemagit.fr/actualites/366656095/Le-laboratoire-dIA-de-Salesforce-parie-sur-lamelioration-auto-recursive>
  - 2026-12-18 CetraFS, un stockage pour Proxmox équivalant à VMFS pour VMware <https://www.lemagit.fr/actualites/366655948/CetraFS-un-stockage-pour-Proxmox-equivalant-a-VMFS-pour-VMware>
  - 2026-12-18 IAM : 6 tendances à surveiller en 2027 <https://www.lemagit.fr/actualites/366655947/IAM-6-tendances-a-surveiller-en-2027>
  - 2026-12-18 Cyberhebdo du 18 décembre 2026 : le secteur de l’énergie polonais dans la tourmente <https://www.lemagit.fr/actualites/366656093/Cyberhebdo-du-18-decembre-2026>
  - 2026-12-18 Avec Mistral 5 Flash et Nano, Mistral AI s’affiche en expert de l’optimisation des LLM <https://www.lemagit.fr/actualites/366656112/Avec-Mistral-5-Flash-et-Nano-Mistral-AI-saffiche-en-expert-de-loptimisation-des-LLM>
  - 2026-12-18 SOC : si l’IA prend le boulot des L1, qui forme les futurs analystes seniors ? <https://www.lemagit.fr/dessin/SOC-si-lIA-prend-le-boulot-des-L1-qui-forme-les-futurs-analystes-seniors>
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 8 unseen in-window item(s)
  - 2026-12-18 Majorité numérique France et Royaume-Uni : amende Reddit et interdiction aux moins de 16 ans <https://www.dpo-partage.fr/majorite-numerique-france-royaume-uni-reddit-ico-16-ans/>
  - 2026-12-18 Transfert de données hors UE : l’EDPS encadre les dérogations le 17 décembre 2026 <https://www.dpo-partage.fr/transfert-donnees-hors-ue-edps-derogations-article-49/>
  - 2026-12-18 Charte RGPD sous-traitant : pourquoi la refuser quand vous êtes responsable de traitement <https://www.dpo-partage.fr/charte-rgpd-sous-traitant-responsable-de-traitement/>
  - 2026-12-18 Dictée vocale IA et RGPD : ce que Claude Quick Write envoie aux serveurs d’Anthropic en décembre 2026 <https://www.dpo-partage.fr/dictee-vocale-ia-rgpd-claude-quick-write/>
  - 2026-12-18 Lunettes connectées RGPD et patchs vocaux IA : ce que les entreprises doivent encadrer dès décembre 2026 <https://www.dpo-partage.fr/lunettes-connectees-rgpd-patch-vocal-ia-entreprise/>
  - 2026-12-18 Charte IA prestataire : pourquoi elle ne remplace pas un avenant article 28 RGPD quand une agence connecte une IA à votre CRM <https://www.dpo-partage.fr/charte-ia-prestataire-avenant-article-28-rgpd-crm/>
  - 2026-12-18 Destructeur de document norme RGPD : faut-il remplacer un broyeur P-4 après les tests de reconstitution par IA de décembre 2026 ? <https://www.dpo-partage.fr/destructeur-de-document-norme-rgpd-p4-p5-ia/>
  - 2026-12-18 Faille sécurité VPN Cisco CVE-2026-131524 : pourquoi le correctif du 16 décembre 2026 ne suffit pas au regard du RGPD <https://www.dpo-partage.fr/faille-securite-vpn-cisco-cve-2026-131524-rgpd/> [covered? CVE-2026-131524 → 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap (publisher not cited, dated after its last update)]
notes …t; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## ico-uk — UK ICO breach notifications [standard/active, rotation, lookback 26 h, api, rel A]
url https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/ · recipe `ico 1 --feed`, probed as `ico 1 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: failed — ico: upstream HTTP 403 for https://ico.org.uk/api/search
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes … API (25 dated items a page, about five weeks), and the planner probes it. Item pages read with extract. | 2026-12-13 2026-12-13 platform review, later: the ico recipe reads both listings through the API by default, news and blogs plus the enforcement actions (reprimands and notices to public bodies among them), merged by date. ico-uk enforcement falls back to the same API while the sitemap fails.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
82 article(s) an earlier fire's agents already saw are left out.
2026-12-19 01:54Z | Nau.ch | nau.ch | de | Bei Cyberangriff auf Uni Basel 54'000 Personendatensätze gestohlen → https://www.nau.ch/politik/bundeshaus/bei-cyberangriff-auf-uni-basel-54000-personendatensatze-gestohlen-67217571
2026-12-19 00:03Z | Blick | blick.ch | de | Grosse Übersicht: Immer mehr Hacker-Angriffe in der Schweiz (not among the 496 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-18 19:25Z | OnlineReports | onlinereports.ch | de | Cyberangriff auf Uni Basel: Hacker stehlen 54'000 Datensätze → https://onlinereports.ch/a/cyberangriff-auf-uni-basel-hacker-stehlen-54-000-datensaetze
2026-12-18 19:20Z | 20 Minuten | 20min.ch | de | Cyberangriff auf Aleno: Rund 18'700 Gästedaten von Restaurants erbeutet → https://www.20min.ch/story/cyberangriff-auf-aleno-daten-von-restaurantgaesten-erbeutet-nun-ist-das-ausmass-bekannt-103687996
2026-12-18 19:06Z | Obwaldner Zeitung | obwaldnerzeitung.ch | de | Transa meldet mutmasslichen Hackerangriff: Kundendaten könnten betroffen sein
2026-12-18 19:06Z | Luzerner Zeitung | luzernerzeitung.ch | de | Transa meldet mutmasslichen Hackerangriff: Kundendaten könnten betroffen sein
2026-12-18 18:51Z | Basler Zeitung | bazonline.ch | de | Angriff auf Forschungsportal: Cyberangriff auf die Uni Basel: Hacker erbeuten Daten von 54’000 Personen (not among the 39 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-18 18:48Z | Blick | blick.ch | fr | L'université de Bâle touchée par une cyberattaque → https://www.blick.ch/fr/suisse/universite-de-bale-54000-enregistrements-derobes/1jcmdlk
2026-12-18 18:48Z | Watson | watson.ch | fr | Cette université suisse a été victime d'une cyberattaque → https://www.watson.ch/fr/suisse/universite/193206444-cette-universite-suisse-a-ete-victime-d-une-cyberattaque
2026-12-18 18:47Z | SWI swissinfo.ch | swissinfo.ch | it | Uni Basilea: rubati 54’000 dati personali in attacco informatico → https://www.swissinfo.ch/ita/uni-basilea%3a-rubati-54%27000-dati-personali-in-attacco-informatico/92570104
2026-12-18 18:47Z | blue News | bluewin.ch | it | Rubati 54'000 dati personali in un attacco informatico all'Università di Basilea → https://www.bluewin.ch/it/attualita/svizzera/rubati-54-000-dati-personali-in-un-attacco-informatico-all-universita-di-basilea-li.3719645
2026-12-18 18:42Z | 20 Minuten | 20min.ch | fr | Cyberattaques: Vaud appelle les PME à se préparer face aux menaces croissantes → https://www.20min.ch/fr/story/vaud-face-aux-cyberattaques-le-canton-veut-proteger-ses-entreprises-103687625
2026-12-18 18:38Z | Blick | blick.ch | de | «Tausende Betroffene»: aleno AG bezieht Stellung → https://www.blick.ch/schweiz/cyberangriffe-systembetreiberin-aleno-bezieht-stellung/4mtcz5t
2026-12-18 18:07Z | Blick | blick.ch | fr | Des données personnelles de clients des TL ont été volées → https://www.blick.ch/fr/suisse/romande/tl-des-donnees-de-clients-ont-ete-volees/d5g1z2n
2026-12-18 17:00Z | 24 Heures | 24heures.ch | fr | Cyberattaque contre les TL à Lausanne, vos données ont-elles été volées ? → https://www.24heures.ch/tl-des-donnees-personnelles-volees-lors-de-la-cyberattaque-866908182534 [covered? cyberattaque contre les tl → 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack (publisher not cited, dated after its last update)]
2026-12-18 16:32Z | blue News | bluewin.ch | fr | Cyberattaque aux tl : des données clients ont été volées → https://www.bluewin.ch/fr/infos/suisse/cyberattaque-au-tl-des-donn-es-clients-ont-t-vol-es-li.3719530
2026-12-18 16:32Z | Watson | watson.ch | fr | Cyberattaque contre les TL: des données ont été volées → https://www.watson.ch/fr/suisse/vaud/498471396-cyberattaque-contre-les-tl-des-donnees-ont-ete-volees [covered? cyberattaque contre les tl → 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack (publisher not cited, dated after its last update)]
2026-12-18 16:31Z | Plattform J | plattformj.ch | de | Erneuter Cyberangriff bei Partner - Hacker erpressen Galaxus mit 450'000 erbeuteten Kundendaten
2026-12-18 16:30Z | Le Matin | lematin.ch | fr | Cyberattaque chez TL: données personnelles de clients dérobées → https://www.lematin.ch/story/lausanne-des-donnees-personnelles-des-clients-des-tl-volees-103687929
2026-12-18 16:13Z | Tages-Anzeiger | tagesanzeiger.ch | de | 101 Angriffe in zwei Wochen: «Wir erleben den Anfang eines neuen Zeitalters» (not among the 212 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-18 16:12Z | 20 Minuten | 20min.ch | fr | Cyberattaque des TL: des données personnelles de clients dérobées → https://www.20min.ch/fr/story/vaud-des-donnees-personnelles-volees-lors-d-une-cyberattaque-des-tl-103687923
2026-12-18 15:52Z | Watson | watson.ch | fr | Les cyberattaques explosent en Suisse: voici les entreprises touchées → https://www.watson.ch/fr/suisse/economie/719224247-voici-tous-les-cas-confirmes-de-cyberattaques-en-suisse-en-2026
2026-12-18 15:49Z | Rhône FM | rhonefm.ch | fr | Royaume-Uni: année record en vue pour les cyberattaques
2026-12-18 15:45Z | rts.ch | rts.ch | fr | Galaxus victime de chantage après le vol de 450'000 données
2026-12-18 15:38Z | 20 Minuten | 20min.ch | de | Cyberangriffe vor Weihnachten: Experte sieht hinter dem Zeitpunkt Kalkül → https://www.20min.ch/story/hunderte-vorfaelle-cyberangriffe-kurz-vor-weihnachten-das-ist-kalkuel-103687868
2026-12-18 15:31Z | bz Basel | bzbasel.ch | de | Hackerangriffe auf Schweizer Firmen häufen sich
2026-12-18 15:31Z | Solothurner Zeitung | solothurnerzeitung.ch | de | Hackerangriffe auf Schweizer Firmen häufen sich
2026-12-18 15:31Z | Oltner Tagblatt | oltnertagblatt.ch | de | Hackerangriffe auf Schweizer Firmen häufen sich
2026-12-18 15:31Z | Luzerner Zeitung | luzernerzeitung.ch | de | Hackerangriffe auf Schweizer Firmen häufen sich
2026-12-18 14:27Z | 24 Heures | 24heures.ch | fr | L’État de Vaud s’organise pour mieux se protéger contre les cyberattaques dopées à l’IA (not among the 177 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-18 14:16Z | Inside IT | inside-it.ch | de | Cyberangriff auf Gastro-Reservationssystem Aleno → https://www.inside-it.ch/cyberangriff-auf-gastro-reservationssystem-aleno-20261218
2026-12-18 14:11Z | Le Temps | letemps.ch | de | Der Hackerangriff auf Nestlé erreicht mit den ersten Klagen in den USA eine neue Dimension (not among the 426 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-18 14:04Z | Le Nouvelliste | lenouvelliste.ch | fr | Comment se protéger des cyberattaques? → https://www.lenouvelliste.ch/suisse/comment-se-proteger-des-cyberattaques-1526133
2026-12-18 13:48Z | La Liberté | laliberte.ch | fr | Cyberattaque. Galaxus victime de chantage par des cybercriminels → https://www.laliberte.ch/articles/economie/galaxus-victime-de-chantage-par-des-cybercriminels-1510206
2026-12-18 13:45Z | Le Temps | letemps.ch | fr | Vaud présente son plan contre les cyberattaques → https://www.letemps.ch/cyber/cybersecurite/vaud-presente-son-plan-contre-les-cyberattaques
2026-12-18 13:36Z | Leman bleu | lemanbleu.ch | fr | Galaxus victime de chantage par des cybercriminels
2026-12-18 12:44Z | 20 Minuten | 20min.ch | de | Zoo Zürich: Gäste erhalten nach Aleno-Hack Phishing-Nachrichten → https://www.20min.ch/story/cyberangriff-auf-aleno-einzelne-zoogaeste-haben-bereits-betrueger-nachrichten-erhalten-103687706
2026-12-18 12:32Z | Badener Tagblatt | badenertagblatt.ch | de | Gefälschte Reservationsmails: Zwei Badener Lokale warnen ihre Gäste
2026-12-18 12:15Z | Le Matin | lematin.ch | fr | Cyberattaque chez Digitec Galaxus: le géant tente de rassurer → https://www.lematin.ch/story/cyberattaque-des-pirates-menacent-digitec-galaxus-de-divulguer-des-donnees-103687708
2026-12-18 12:09Z | Watson | watson.ch | de | Kaum eine Woche ohne Hackerangriff – alle bestätigten Fälle im Überblick → https://www.watson.ch/schweiz/digital/701688514-cyberangriffe-2026-alle-bestaetigten-hackerangriffe-in-der-schweiz
2026-12-18 12:02Z | zentralplus | zentralplus.ch | de | Datenklau in der Gastro: Die Warnung kam spät (not among the 111 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-18 11:33Z | Watson | watson.ch | de | Cyberangriffe auf die Schweiz: Digitec Galaxus bestätigt Datendiebstahl → https://www.watson.ch/wirtschaft/schweiz/984206371-cyberangriffe-auf-die-schweiz-digitec-galaxus-bestaetigt-datendiebstahl
2026-12-18 11:22Z | Watson | watson.ch | de | Christoph Blocher wegen Lungenentzündung im Spital → https://www.watson.ch/schweiz/gesundheit/687991111-christoph-blocher-wegen-lungenentzuendung-im-spital
2026-12-18 11:18Z | The Cryptonomist | cryptonomist.ch | it | Data breach di Ledger: dettagli sul furto di dati → https://cryptonomist.ch/2026/12/18/data-breach-di-ledger/
2026-12-18 10:52Z | Blick | blick.ch | fr | Plus personne n'est à l'abri des cyberattaques en Suisse → https://www.blick.ch/fr/suisse/cyberattaques-les-pme-restaurants-et-hotels-plus-a-labri/l67s01j

# Victim channels behind covered incidents — 3 changed of 13 watched (0 seeded, 0 unreadable, 8 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/
entries 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · +26/−27 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + - **Follow the recommended upgrade sequence.** Update your System Manager incrementally according to the [installation guide]. Do not skip required intermediate versions, as this may result in unexpected system behavior.
  + Title: AK-SM800A Software Package Release 5.5.2 | Important Information Before Upgrading
  + *
  + [Apps](https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/ "Apps")
  + MyApps
  + - errorMessages.notLoggedIn
  + # AK-SM800A Software Package Release 5.5.2 | Important Information Before Upgrading
  + **Important:** Before installing software release 5.5.2, please review the following requirements to ensure a successful upgrade and minimize potential operational disruptions.
  + … 18 more added lines (read the cached page)

## https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/zerobytes-a-l-origine-du-vol-de-donnees-du-fisc-revendique-un-piratage-de-donnees-visant-l-education-nationale-fin-juillet_8152235.html
entries 2026-08-15/france-dgfip-tax-authority-credential-intrusion · +0/−6 lines since 2026-12-18T0355Z-intel (2026-12-18)

## https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten
entries 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · +1/−1 lines since 2026-12-18T0355Z-intel (2026-12-18)
  + ## Stand: 18.12.2026

Re-rendered (re-seeded, not compared): https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20 (2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix); https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04 (2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix)

Home-region incident entries of the last 72 h that cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long (swiss wastewater plant office network compromise)
- 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting (btee awhm developer hosting intrusion)
- 2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms (axpo cyberattack)
- 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack (transports publics lausannois cyberattack)
- 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data (sig geneve customer data theft)
- 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based (ti m cyberattack)

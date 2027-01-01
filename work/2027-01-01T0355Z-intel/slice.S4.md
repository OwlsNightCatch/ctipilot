# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Which outages without an attacker clear PD-11(c) as your definition states it? Return who rules out an attack and as of when, the start and end, and what the public could not use. Suppliers of the attack surface (the definition's § Attack surface duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, attack surface) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, with the neighbour public-sector list the planner runs beside it, then `news-search` for a named lead, `--country` for a neighbour story that list lacks, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 17 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 5 unseen in-window item(s)
  - 2026-12-31 Virginia declares state of emergency over escalating AI cyberattacks <https://www.bleepingcomputer.com/news/security/virginia-declares-state-of-emergency-over-escalating-ai-cyberattacks/>
  - 2026-12-31 Anthropic confirms failed cyberattacks amid Google AI breach <https://www.bleepingcomputer.com/news/security/anthropic-confirms-failed-cyberattacks-amid-google-ai-breach/>
  - 2026-12-31 Vail Resorts data breach exposed personal info of 8.9 million guests <https://www.bleepingcomputer.com/news/security/vail-resorts-data-breach-exposed-personal-info-of-89-million-guests/>
  - 2026-12-31 Zoho confirms data breach after hackers compromise employee accounts <https://www.bleepingcomputer.com/news/security/zoho-confirms-data-breach-after-hackers-compromise-employee-accounts/>
  - 2026-12-31 New Vim flaw allows Linux, macOS command execution when opening files <https://www.bleepingcomputer.com/news/security/vim-flaw-lets-a-crafted-text-file-run-commands-when-opened/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 5 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items cyberinsider` lists them)
  - 2026-12-31 Germany passes bill requiring ISPs to retain IP addresses for three months <https://cyberinsider.com/germany-mandates-three-month-ip-address-retention/>
  - 2026-12-31 Zoho discloses customer data breach after employee accounts compromised <https://cyberinsider.com/zoho-data-breach-exposes-customer-records/>
  - 2026-12-31 US deprecates P-256 and Ed25519 cryptography over AI security risks <https://cyberinsider.com/nist-accelerates-post-quantum-cryptography-transition/>
  - 2026-12-28 Matrix experiments with fully metadata-private messaging <https://cyberinsider.com/matrix-tachyon-messaging-metadata-privacy/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Anthropic caught fingerprinting Claude Desktop users’ computers <https://cyberinsider.com/anthropic-claude-desktop-device-fingerprinting/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 5 unseen in-window item(s), 5 triaged and dropped by an earlier fire (`--items databreaches-net` lists them)
  - 2026-12-31 Intruder Breached Mistral AI’s Vibe Sandboxes, Exposure of Customer Code and Secrets Unresolved <https://databreaches.net/2026/12/31/intruder-breached-mistral-ais-vibe-sandboxes-exposure-of-customer-code-and-secrets-unresolved/>
  - 2026-12-31 Update your Claude install to kill Anthropic’s data theft <https://databreaches.net/2026/12/31/update-your-claude-install-to-kill-anthropics-data-theft/>
  - 2026-12-31 France prosecutors say suspect same hacker behind holiday cyberattacks <https://databreaches.net/2026/12/31/france-prosecutors-say-suspect-same-hacker-behind-holiday-cyberattacks/>
  - 2026-12-31 Attorney General James Secures $1.2 Million from PowerSchool after 2024 Data Breach <https://databreaches.net/2026/12/31/attorney-general-james-secures-1-2-million-from-powerschool-after-2024-data-breach/>
  - 2026-12-31 ARTEX Cyberattack Disrupts IT Systems at 28 Orlando Health Hospitals <https://databreaches.net/2026/12/31/artex-cyberattack-disrupts-it-systems-at-28-orlando-health-hospitals/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`, probed as `ransomware-live claims --country CH --count 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-31 everest claims health and life AG (CH, Healthcare) <https://www.ransomware.live/id/aGVhbHRoIGFuZCBsaWZlIEFHQGV2ZXJlc3Q=>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## sec-disclosures-edgar — SEC EDGAR (8-K cyber filings) [standard/active, new, lookback 26 h, api, rel A]
url https://efts.sec.gov/LATEST/search-index?q=%22Item+1.05%22&forms=8-K · recipe `sec-edgar 8k`
probe: new, 1 unseen in-window item(s)
  - 2026-12-29 Alphabet Inc. (GOOG, GOOGL, GOOGM, GOOGN) (CIK 0001652044): 8-K Items 1.05 <https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …-12-03 (platform review, v4.64): the probe reads `sec-edgar 8k --feed`, the last 14 days' 8-K filings that report Item 1.05 themselves (the full-text search also matches filings that only mention it).

## troyhunt — Troy Hunt — Have I Been Pwned [standard/active, new, lookback 26 h, rss, rel B]
url https://www.troyhunt.com/ · feed https://feeds.feedburner.com/TroyHunt
probe: new, 1 unseen in-window item(s)
  - 2026-12-31 Weekly Update 536: live with Scott Helme from a cabin in the Norwegian mountains <https://www.troyhunt.com/weekly-update-536/>
notes …admiralty audit: B — original first-hand breach research (HIBP), high reputation; weekly video roundups are low IOC/TTP density but that does not lower the source-reliability letter. No status change.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 15 unseen in-window item(s)
  - 2027-01-01 Goudwisselkantoor <https://frenchbreaches.com/alertes/goudwisselkantoor-piratage-acheteurs-or-adresses-cambriolage-myc8d8ds6x3oo0mc2dl>
  - 2026-12-31 Argen-Co <https://frenchbreaches.com/alertes/argen-co-des-cartes-d-identite-et-des-iban-exposes-en-ligne-myc5avzw1epp8dbt2o>
  - 2026-12-31 Thrustmaster (Guillemot Corporation) <https://frenchbreaches.com/alertes/thrustmaster-piratage-67462-comptes-clients-rancon-myc58mkwxjvxdbff35a>
  - 2026-12-31 Ville de Bourges <https://frenchbreaches.com/alertes/bourges-cyberattaque-site-mairie-laurent-nunez-myc4h9nmkr9ijcdclch>
  - 2026-12-31 Jeunes sapeurs-pompiers de Suippes <https://frenchbreaches.com/alertes/jsp-suippes-piratage-revendication-donnees-mineurs-mybquqct9b3thn8cav>
  - 2026-12-31 Fitness Park (via Resamania) <https://frenchbreaches.com/alertes/fitness-park-cyberattaque-resamania-decembre-2026-mybpc4pi7n211nro7s9>
  - 2026-12-31 Alptis Assurances <https://frenchbreaches.com/alertes/alptis-cyberattaque-donnees-sante-bancaires-mybntx1w3qcywr5l>
  - 2026-12-31 Properstar <https://frenchbreaches.com/alertes/properstar-cyberattaque-donnees-immobilieres-mybnewa9fpvv90jx>
  - 2026-12-31 Ixina <https://frenchbreaches.com/alertes/ixina-cyberattaque-donnees-clients-commandes-paiements-mybl353tlw4kzvdo26>
  - 2026-12-31 France Titres (ANTS) <https://frenchbreaches.com/alertes/france-titres-ants-piratage-permis-conduire-120-millions-mybjuaygp32c67he>
  - 2026-12-31 L’École nationale de l’aviation civile (ENAC) <https://frenchbreaches.com/alertes/enac-aviation-civile-cyberattaque-flatchr-fuite-donnees-mybiiqn8gdxvy3a2>
  - 2026-12-31 Galeries Lafayette <https://frenchbreaches.com/alertes/galeries-lafayette-incident-securite-donnees-clients-mybhlcbo478erbfd>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-31T13:13Z: read the listing for what the source published between the lookback start and then
  - 2027-01-01 Plaud : fuite de données touchant des enregistrements de clients <https://fuitesinfos.fr/article/2026-12-31-plaud>
  - 2026-12-31 Grande Loge Nationale Française : son nom dans une fuite revendiquée <https://fuitesinfos.fr/article/2026-12-31-grande-loge-nationale-francaise>
  - 2026-12-31 Fitness Park : fuite de données d'adhérents après une cyberattaque chez Resamania <https://fuitesinfos.fr/article/2026-12-31-fitness-park>
  - 2026-12-31 Jeunes sapeurs-pompiers de Suippes : fuite revendiquée, environ 466 personnes concernées <https://fuitesinfos.fr/article/2026-12-31-jeunes-sapeurs-pompiers-de-suippes>
  - 2026-12-31 Service (useservice.app) : fuite revendiquée visant des clients de restaurants <https://fuitesinfos.fr/article/2026-12-31-service-useservice-app>
  - 2026-12-31 Alptis Assurances : fuite de données de santé et numéros de Sécurité sociale <https://fuitesinfos.fr/article/2026-12-31-alptis-assurances>
  - 2026-12-31 Galeries Lafayette : incident de sécurité sur les commandes en ligne <https://fuitesinfos.fr/article/2026-12-31-galeries-lafayette>
  - 2026-12-31 Ixina France : cyberattaque contre un serveur contenant des données de clients <https://fuitesinfos.fr/article/2026-12-29-ixina-france>
  - 2026-12-31 Ville de Rochefort : fuite de données sur les forfaits de post-stationnement <https://fuitesinfos.fr/article/2026-12-30-ville-de-rochefort>
  - 2026-12-31 Cyberattaque de France Titres : 120 millions de lignes revendiquées sur les permis de conduire <https://fuitesinfos.fr/article/2026-12-31-france-titres-ants>
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 29 unseen in-window item(s), 12 triaged and dropped by an earlier fire (`--items next-ink` lists them) · the 4 with a security word in the title lead, newest first within each group
  - 2026-12-31 [Màj] Parcoursup et ANTS (encore) piratés : nous avons analysé les données publiées <https://next.ink/276421/parcoursup-encore-pirate-nous-avons-analyse-les-300-mo-de-donnees-publiees/>
  - 2026-12-31 ☕️ Après Mistral et Google, Anthropic dans le viseur des pirates <https://next.ink/brief-article/apres-mistral-et-google-anthropic-dans-le-viseur-des-pirates/>
  - 2026-12-28 ☕️ Nouvelle fuite de données à Bercy, cette fois au service de consultation du plan cadastral <https://next.ink/brief-article/nouvelle-fuite-de-donnees-a-bercy-cette-fois-au-service-de-consultation-du-plan-cadastral/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 ☕️ Mistral AI a été brièvement piraté : des sandboxes Vibe touchées <https://next.ink/brief-article/mistral-ai-a-ete-brievement-pirate-des-sandboxes-vibe-touchees/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-31 Toute l’équipe de Next vous souhaite une excellente année 2027 ! <https://next.ink/276099/toute-lequipe-de-next-vous-souhaite-une-excellente-annee-2027/>
  - 2026-12-31 Les États-Unis interdisent les paris sur la guerre et la mort <https://next.ink/276487/les-etats-unis-interdisent-les-paris-sur-la-guerre-et-la-mort/>
  - 2026-12-31 Sur Spotify, les « artistes » IA ont perdu des millions d’auditeurs <https://next.ink/276471/sur-spotify-les-artistes-ia-ont-perdu-des-millions-dauditeurs/>
  - … 22 more: `python3 tools/plan_sweep.py <run-id> --items next-ink`
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-31 Elster-Phishing mit Steuererklärung wieder im Anflug (Dez. 2026) <https://borncity.com/blog/2027/01/01/elster-phishing-mit-steuererklaerung-wieder-im-anflug-dez-2026/>
  - 2026-12-31 Ein gutes neues Jahr 2027 <https://borncity.com/blog/2027/01/01/ein-gutes-neues-jahr-2027/>
  - 2026-12-31 Tschö mit "ö" für 2026, ein Danke, und ein Blick auf 2027 <https://borncity.com/blog/2026/12/31/tschoe-mit-oe-fuer-2026-ein-danke-und-ein-blick-auf-2027/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/ --match /[0-9]{6,}/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  LIVE SVIZZERA 19 ore Attacco informatico all'Associazione inquilini: sottratti dati personali <https://www.tio.ch/svizzera/cronaca/1971192/svizzera-dati-informazioni-inquilini-attacco-associazione-soci>
notes … topic tags and section pages that the probe printed as new items. The recipe now keeps article paths only (`--match /[0-9]{6,}/`, a seven-digit article id), undated, compared with the last fire read.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 6 unseen in-window item(s)
  - 2026-12-31 Genève: la Ville annule le feu d’artifice du réveillon <https://www.tdg.ch/geneve-la-ville-annule-le-feu-dartifice-du-reveillon-110479166357>
  - 2026-12-31 Restauration: Genève commémore le départ des troupes de 1813 <https://www.tdg.ch/restauration-geneve-commemore-le-depart-des-troupes-de-1813-610048025134>
  - 2026-12-31 IMAD: quatre prestations à domicile augmentent dès janvier <https://www.tdg.ch/imad-quatre-prestations-a-domicile-augmentent-des-janvier-437931483709>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 7 unseen in-window item(s), 9 triaged and dropped by an earlier fire (`--items lemagit` lists them)
  - 2026-12-31 Agents IA en production : les trois grandes erreurs à éviter, selon OpenAI <https://www.lemagit.fr/conseil/Agents-IA-en-production-les-trois-grandes-erreurs-a-eviter-selon-OpenAI>
  - 2026-12-31 Cybersécurité : comment l’IA a changé la donne en 2026 <https://www.lemagit.fr/essentialguide/Cybersecurite-comment-lIA-a-change-la-donne-en-2026>
  - 2026-12-31 Salaires : combien a rapporté l’IA en 2026 ? <https://www.lemagit.fr/actualites/366656252/Salaires-combien-a-rapporte-lIA-en-2026>
  - 2026-12-31 Puces IA : Broadcom et OCI s’adonnent aussi aux financements circulaires <https://www.lemagit.fr/actualites/366656031/Puces-AI-Broadcom-et-OCI-sadonnent-aussi-aux-financements-circulaires>
  - 2026-12-31 Stockage : le Fibre Channel se met au RDMA pour rester dans la course <https://www.lemagit.fr/actualites/366656180/Stockage-le-Fibre-Channel-se-met-au-RDMA-pour-rester-dans-la-course>
  - 2026-12-28 2026, l’année des véritables débuts de l’inférence locale <https://www.lemagit.fr/tribune/2026-lannee-des-veritables-debuts-de-linference-locale> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 SecNumCloud : France 2030 met 75 millions € pour développer les services d’IA « de confiance » <https://www.lemagit.fr/actualites/366656165/SecNumCloud-France-2030-met-75-millions-pour-developper-les-services-dIA> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 48 unseen in-window item(s) · the feed reaches back only to 2026-12-31T08:20Z: read the listing for what the source published between the lookback start and then · the 14 with a security word in the title lead, newest first within each group
  - 2027-01-01 Incident de cybersécurité chez Plaud : vérifications des entreprises qui enregistrent leurs réunions, au 1er janvier 2027 <https://www.dpo-partage.fr/plaud-incident-cybersecurite-enregistrements-transcriptions-verifications/>
  - 2026-12-31 Clause de confidentialité prestataire : sécuriser les interventions dans les locaux et revoir ses contrats en 2027 <https://www.dpo-partage.fr/clause-de-confidentialite-prestataire-locaux/>
  - 2026-12-31 Ixina France : données clients potentiellement exposées, vérifications des entreprises et franchisés en décembre 2026 <https://www.dpo-partage.fr/ixina-donnees-clients-potentiellement-exposees-serveur-prestataire-verifications/>
  - 2026-12-31 France Titres : le ministère de l’Intérieur confirme une compromission de données, ce que vérifient les auto-écoles et les employeurs <https://www.dpo-partage.fr/revendication-france-titres-intrusion-permis-conduire-verifications/>
  - 2026-12-31 Revendication de Chimera visant Nation Informatique et AZaccessoires : vérifications des entreprises au 31 décembre 2026 <https://www.dpo-partage.fr/revendication-chimera-nation-informatique-azaccessoires-verifications-entreprises/>
  - 2026-12-31 Réservations Club Med : accès non autorisé aux données clients, vérifications des voyageurs et entreprises <https://www.dpo-partage.fr/club-med-acces-non-autorise-reservations-verifications/>
  - 2026-12-31 Données clients Passage du Désir : détail des commandes concerné chez Yotpo, vérifications des entreprises <https://www.dpo-partage.fr/passage-du-desir-donnees-clients-yotpo-verifications-entreprises/>
  - 2026-12-31 Données clients Bitstack potentiellement exposées chez Xpollens : vérifications des entreprises <https://www.dpo-partage.fr/bitstack-donnees-clients-potentiellement-exposees-xpollens-verifications/>
  - 2026-12-31 Données clients Lecyclo exposées chez Yotpo : vérifications des entreprises au 31 décembre 2026 <https://www.dpo-partage.fr/lecyclo-donnees-clients-exposees-yotpo-verifications-entreprises/>
  - 2026-12-31 Données clients Cycletyres exposées chez Yotpo : vérifications des entreprises au 31 décembre 2026 <https://www.dpo-partage.fr/cycletyres-donnees-clients-exposees-yotpo-verifications-entreprises/>
  - 2026-12-31 Fuite données sous-traitant SaaS : piloter ses prestataires après Yotpo et Flatchr <https://www.dpo-partage.fr/fuite-donnees-sous-traitant-saas-piloter-prestataires-rgpd/>
  - 2026-12-31 Magic Pass : accès de tiers à des données clients, vérifications des CSE et stations au 31 décembre 2026 <https://www.dpo-partage.fr/magic-pass-acces-donnees-clients-verifications/>
  - … 36 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …Added 2026-12-06T0355Z-intel: French data-protection practitioners' write-ups that link a victim's own channels and say what the notice leaves unpublished and what a customer does first; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## linformatique-org — Linformatique.org [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.linformatique.org · feed https://www.linformatique.org/feed/
probe: new, 43 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-31 Magic Pass confirme une cyberattaque et un risque de phishing <https://www.linformatique.org/magic-pass-cyberattaque-donnees-clients-risque-phishing/>
  - 2026-12-31 Asus corrige la faille CVE-2026-137719 sur 239 anciens PC portables <https://www.linformatique.org/asus-faille-cve-2026-137719-239-modeles-correctif-outil/>
  - 2026-12-31 Le malware P7 cible les iPhone via des logos Nike et Telegram <https://www.linformatique.org/malware-p7-iphone-2000-sites-logos-nike-telegram/>
  - 2026-12-31 Boris Cherny décrit l’entrée dans la singularité logicielle <https://www.linformatique.org/boris-cherny-claude-code-singularite-logicielle-ia/>
  - 2026-12-31 The Blood of Dawnwalker était déjà conçu comme une saga complète <https://www.linformatique.org/blood-of-dawnwalker-rebel-wolves-saga-suite/>
  - 2026-12-31 Zenless Zone Zero 3.5 arrive le 13 janvier 2027 avec deux agents <https://www.linformatique.org/zenless-zone-zero-3-5-in-our-times-13-janvier-2027/>
  - … 37 more: `python3 tools/plan_sweep.py <run-id> --items linformatique-org`
notes …ournalism. Promote to active after 3 contributing runs. | 2026-12-24 2026-12-24T0355Z-intel: content verdict flagged no security vocabulary because the feed is general IT news; scoped as general-news.

## bluewin-ch-schweiz — blue News (bluewin.ch), Schweiz section, Keystone-SDA wire text [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.bluewin.ch/de/news/schweiz/
notes …`news-search --country CH --resolve`. Wire text, so reliability B (agency copy of first-hand statements). | 2026-12-21 (2026-12-21T0355Z-intel): promoted candidate to active, cited by published entries from 5 distinct runs (latest 2026-12-18T0355Z-intel; sources.promotion_due) | 2026-12-29 2026-12-29T0355Z-intel: general Swiss news section, so the health check no longer expects security vocabulary

## hn-incident-notices — Hacker News incident titles (hnrss.org) [standard/candidate, rotation, lookback 26 h, rss, rel D]
url https://news.ycombinator.com/newest · feed https://hnrss.org/newest?q=%22security+incident%22+OR+breach+OR+hacked+OR+compromised+OR+backdoor&points=20&search_attrs=title&count=30
probe: failed — feed unreadable via both transports: direct=(upstream HTTP 502); jina=(reader proxy failed for https://hnrss.org/newest?q=%22security+incident%22+OR+breach+OR+hacked+OR+compromised+OR+backdoor&points=20&search_a)
notes …Discovery lead only, hence reliability D: never cite this feed or a Hacker News thread, cite the vendor page the title links. Added by the 2026-12-25 platform review: it links vendors' own incident notices within the hour or two (ZeroTier 2026-12-25T02:49Z, 66 minutes before the fire that missed it, anacron 2026-12-24T19:48Z). About one matching title a day, many of them off topic.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour story the neighbour public-sector list below lacks (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
32 article(s) an earlier fire's agents already saw are left out.
2027-01-01 01:18Z | Blick | blick.ch | fr | Assura: l'application et les comptes clients sont bloqués
2026-12-31 21:17Z | Blick | blick.ch | fr | Face au record de cyberattaques, la Confédération conseille de garder du cash chez soi → https://www.blick.ch/fr/economie/cyberattaques-combien-dargent-liquide-faut-il-garder-chez-soi/gms2szk
2026-12-31 17:00Z | Le Temps | letemps.ch | fr | Stéphane Duguin: «C’est extrêmement pervers, le citoyen devient insensible au vol de ses données personnelles → https://www.letemps.ch/cyber/cybersecurite/stephane-duguin-c-est-extremement-pervers-le-citoyen-devient-insensible-au-vol-de-ses-donnees-personnelles
2026-12-31 16:14Z | Blick | blick.ch | fr | Au tour de l'ASLOCA de subir une cyberattaque → https://www.blick.ch/fr/suisse/au-tour-de-lasloca-de-subir-une-cyberattaque/2mrc08g
2026-12-31 16:04Z | Wil24 | wil24.ch | de | Hacker hatten Zugriff auf Daten von 700’000 Mobiliar-Kunden
2026-12-31 15:56Z | blue News | bluewin.ch | fr | Cyberattaque en Australie: perte de 1 milliard pour Woolworths → https://www.bluewin.ch/fr/infos/monde/cyberattaque-en-australie-perte-de-1-milliard-pour-woolworths-li.3735384
2026-12-31 14:13Z | Le Matin | lematin.ch | fr | Cyberattaque chez TUI: des données de passeport et bancaires piratées → https://www.lematin.ch/story/cyberattaque-le-voyagiste-tui-s-est-fait-voler-des-donnees-de-passeport-103694741
2026-12-31 14:12Z | 24 Heures | 24heures.ch | fr | Membres de l’Asloca: vos données ont peut-être été volées lors d’une cyberattaque → https://www.24heures.ch/asloca-piratage-et-donnees-volees-au-sein-de-lorganisme-841783422856
2026-12-31 13:15Z | Züriunterland24 | zueriunterland24.ch | de | Hacker hatten Zugriff auf Daten von 700’000 Mobiliar-Kunden
2026-12-31 12:59Z | 24 Heures | 24heures.ch | fr | Après la cyberattaque, la Ville de Lausanne toujours privée de site web → https://www.24heures.ch/cyberattaque-la-ville-de-lausanne-toujours-privee-de-site-web-804316052100
2026-12-31 12:32Z | Watson | watson.ch | de | Unbefugte Zugriffe bei Immobilienportal Properstar – Namen und Passwörter betroffen → https://www.watson.ch/wirtschaft/schweiz/984206371-cyberangriffe-auf-die-schweiz-immobilienportal-properstar-betroffen
2026-12-31 12:25Z | zentralplus | zentralplus.ch | de | Run auf Tickets des Pergamonmuseums → https://www.zentralplus.ch/news/run-auf-tickets-des-pergamonmuseums-2922176/
2026-12-31 11:27Z | Berner Zeitung | bernerzeitung.ch | de | Cyberangriff auf Magic Pass – zahlreiche Kundendaten gestohlen → https://www.bernerzeitung.ch/magic-pass-cyberangriff-auf-kundendaten-der-bergbahnen-705302640282
2026-12-31 11:12Z | Nau.ch | nau.ch | de | KI-gestützte Hackerangriffe treffen mehrere europäische Banken → https://www.nau.ch/news/europa/ki-gestutzte-hackerangriffe-treffen-mehrere-europaische-banken-67220481
2026-12-31 11:08Z | 24 Heures | 24heures.ch | fr | Les TL refusent de racheter les données volées de leurs clients → https://www.24heures.ch/cyberattaque-les-tl-ont-refuse-de-payer-pour-leurs-donnees-volees-688840255233
2026-12-31 11:02Z | Le Temps | letemps.ch | de | Cyberangriff auf Magic Pass: Kundendaten gestohlen → https://www.letemps.ch/de/cyber/cyberangriff-auf-magic-pass-kundendaten-gestohlen
2026-12-31 11:00Z | Rhône FM | rhonefm.ch | fr | Le Magic Pass victime d'une cyberattaque
2026-12-31 09:05Z | Radio LFM | lfm.ch | fr | Cyberattaque en Australie: perte de 1 milliard pour Woolworth ... → https://www.lfm.ch/actualite/international/cyberattaque-en-australie-perte-de-1-milliard-pour-woolworths/
2026-12-31 08:41Z | laRegione | laregione.ch | it | Gli hacker ‘scardinano’ il sito dell'Associazione inquilini → https://www.laregione.ch/svizzera/svizzera/1971194/gli-hacker-scardinano-il-sito-dell-associazione-inquilini
2026-12-31 08:27Z | Ticinonline | tio.ch | it | Attacco informatico all'Associazione inquilini: sottratti dati personali → https://www.tio.ch/svizzera/cronaca/1971192/svizzera-dati-informazioni-inquilini-attacco-associazione-soci
2026-12-31 07:56Z | 24 Heures | 24heures.ch | fr | Malgré la cyberattaque aux TL, rien ne peut arrêter ces vieilles bornes d’horaires (not among the 131 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-31 07:50Z | Le Temps | letemps.ch | de | Mieterverband Opfer eines Cyberangriffs: Mitgliederdaten in der Deutsch- und der Westschweiz gestohlen → https://www.letemps.ch/de/cyber/mieterverband-opfer-eines-cyberangriffs-mitgliederdaten-in-der-deutsch-und-der-westschweiz-gestohlen
2026-12-31 07:32Z | www.mobilityblog.ch | mobilityblog.ch | de | Datenleck bei NS-Lieferant trifft Bewerbende → https://www.mobilityblog.ch/datenleck-ns-lieferant-trifft/
2026-12-31 07:27Z | NZZ | nzz.ch | de | Mehr Cyberangriffe in Europa: Transa Opfer eines KI-gestützten Hacks (not among the 220 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-31 07:25Z | zentralplus | zentralplus.ch | de | Magic Pass gehackt – Kundendaten in Gefahr → https://www.zentralplus.ch/news/magic-pass-gehackt-kundendaten-in-gefahr-2922076/
2026-12-31 07:17Z | Leman bleu | lemanbleu.ch | fr | L’ASLOCA victime d’une cyberattaque, des données de locataires dérobées
2026-12-31 07:01Z | 20 Minuten | 20min.ch | fr | Olga Evstratova recherchée pour cyberattaques en Suisse et Allemagne → https://www.20min.ch/fr/story/cyberattaques-en-suisse-cette-jeune-hackeuse-russe-est-activement-recherchee-103694630
2026-12-31 07:00Z | DCOD Cybersécurité | dcod.ch | fr | Fuites de données : 12 vols de données majeurs du 31 décembre 2026 (dont Yazio) → https://dcod.ch/2026/12/31/fuites-de-donnees-31-decembre-2026/
2026-12-31 06:42Z | Le Temps | letemps.ch | fr | Cyberattaque contre Magic Pass: des données de clients volées → https://www.letemps.ch/cyber/cyberattaque-contre-magic-pass-des-donnees-de-clients-volees
2026-12-31 06:08Z | Cash | cash.ch | de | Insider: KI-Firma Anthropic hat Hackerangriff abgewehrt → https://www.cash.ch/news/top-news/insider-ki-firma-anthropic-hat-hackerangriff-abgewehrt-995626
2026-12-31 06:07Z | Watson | watson.ch | de | Logitech wurde gehackt – Ransomware-Bande Clop droht mit Leak (not among the 292 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-31 05:40Z | Watson | watson.ch | fr | Une cyberattaque bien placée a coûté très cher à ce magasin australien → https://www.watson.ch/fr/international/australie/696152602-une-cyberattaque-bien-placee-a-coute-tres-cher-a-woolworths
2026-12-31 04:15Z | Le Temps | letemps.ch | fr | Après le vol de code chez Google, Anthropic à son tour visé par une attaque... à laquelle il résiste → https://www.letemps.ch/cyber/apres-le-vol-de-code-chez-google-anthropic-a-son-tour-vise-par-une-attaque-a-laquelle-il-resiste
2026-12-31 03:59Z | Rhône FM | rhonefm.ch | fr | Cyberattaque en Australie: perte de 1 milliard pour Woolworths
2026-12-31 03:59Z | La Télé | latele.ch | fr | Cyberattaque : Woolworths estime son manque à gagner à 1 milliard AUD → https://latele.ch/articles/cyberattaque-en-australie-perte-de-1-milliard-pour-woolworths
2027-01-01 03:42Z | Fuites Infos | fuitesinfos.fr | fr | Plaud : fuite de données touchant des enregistrements de clients → https://fuitesinfos.fr/article/2026-12-31-plaud
2027-01-01 03:19Z | ici.fr | ici.fr | fr | Le site de la ville de Bourges piraté, le hacker qui revendique le piratage a déjà attaqué plusieurs sites de l'État
2027-01-01 02:14Z | Vietnam.vn | vietnam.vn | de | Frankreich hat nach einem Cyberangriff die Online-Dokumentenausstellung bis zum 4. Januar vorübergehend ausgesetzt.
2027-01-01 01:48Z | Vietnam.vn | vietnam.vn | it | In seguito a un attacco informatico, la Francia ha sospeso temporaneamente i servizi di rilascio di documenti online fino al 4 gennaio.
2027-01-01 01:32Z | Le Monde.fr | lemonde.fr | fr | Cyberattaques en série contre les services publics : le gouvernement annonce une réunion de crise lundi → https://www.lemonde.fr/pixels/article/2027/01/01/cyberattaques-en-serie-contre-les-services-publics-le-gouvernement-annonce-une-reunion-de-crise-lundi_6827110_4408996.html
2027-01-01 00:54Z | Kapitalmarktexperten | kapitalmarktexperten.de | de | Datadog Aktie: Datenleck bei Partner → https://www.kapitalmarktexperten.de/datadog-aktie-datenleck-bei-partner/
2027-01-01 00:50Z | 20 Minutes | 20minutes.fr | fr | Le site de la ville de Bourges piraté, le hacker 0xRuby interpelle Nuñez → https://www.20minutes.fr/high-tech/4272983-20270101-cyberattaque-site-ville-bourges-pirate-hacker-0xruby-interpelle-laurent-nunez?at_medium=display&at_campaign=149
2027-01-01 00:40Z | FrenchBreaches | frenchbreaches.com | fr | Des pirates réclament 15 millions de dollars à Stryker, un géant qui équipe les hôpitaux français → https://frenchbreaches.com/blog/stryker-cyberattaque-piratage-hopitaux-equipements-medicaux
2027-01-01 00:34Z | Virgule.lu | virgule.lu | fr | Cyberattaques: le site data.public.lu mis hors ligne, la Spuerkeess désactive aussi certains services en ligne
2027-01-01 00:06Z | FrenchBreaches | frenchbreaches.com | fr | Police, justice, trains, supermarchés : un seul piratage touche plusieurs géants néerlandais → https://frenchbreaches.com/blog/piratage-ubeeo-police-justice-trains-recrutement-pays-bas

## Neighbour public-sector sweep (run by the planner: Google News DE, AT, FR, IT editions, the window only)
Incident headlines naming a municipality, a regional government, a university, a hospital or a public-sector IT supplier in a neighbour country, newest first. Such a victim shows a pattern the constituency shares (a supplier serving many authorities, a university portal), so weigh each against PD-11 before you drill it, and claim it first. A line marked `[covered? …]` names an in-window entry.
25 article(s) an earlier fire's agents already saw are left out.
23 headline(s) naming no cyber incident in the title, or from a home-country outlet the press sweep above lists, are left out.
2027-01-01 00:22Z | Nessma TV | nessma.tv | FR | La Virginie décrète l’état d’urgence face aux cyberattaques
2027-01-01 00:16Z | Économie Matin | economiematin.fr | FR | Pays-Bas : une cyberattaque contre un logiciel de recrutement touche la police, la justice et les chemins de fer → https://www.economiematin.fr/ubeeo-cyberattaque-recrutement-pays-bas-police-justice-trains
2026-12-31 23:48Z | Cyberattaque.org | cyberattaque.org | FR | Cyberattaque de Plaud : des conversations audio compromises → https://www.cyberattaque.org/cyberattaque-de-plaud-des-enregistrements-audio-et-des-conversations-confidentielles-compromis/
2026-12-31 23:35Z | Cyberattaque.org | cyberattaque.org | FR | Le hacker 0xRuby pirate Bourges pour provoquer le ministre de l’Intérieur → https://www.cyberattaque.org/le-hacker-0xruby-pirate-bourges-pour-provoquer-le-ministre-de-linterieur/
2026-12-31 23:30Z | AD HOC NEWS | ad-hoc-news.de | DE | Brandenburger Landtag: Mutmaßlicher Cyberangriff legt drei Dienste lahm
2026-12-31 22:18Z | KarloBag.eu | karlobag.eu | FR | Cyberattaque: les systèmes de Circle Health Group perturbés
2026-12-31 22:05Z | FrenchBreaches | frenchbreaches.com | FR | Bourges : son site municipal piraté, Laurent Nuñez pris à partie → https://frenchbreaches.com/alertes/bourges-cyberattaque-site-mairie-laurent-nunez-myc4h9nmkr9ijcdclch
2026-12-31 20:45Z | stol.it | stol.it | AT | Cyberangriff: Land nimmt Bürgerportal vorsorglich vom Netz
2026-12-31 20:18Z | Notizie.it | notizie.it | IT | Attacco hacker alla Regione Toscana, disservizi anche nella sanità
2026-12-31 19:45Z | RaiNews | rainews.it | IT | Attacco informatico alla Regione: disservizi in sanità
2026-12-31 19:27Z | OglioPoNews | oglioponews.it | IT | Roma Servizi per la Mobilità: "Sito sotto attacco informatico"
2026-12-31 19:23Z | MeteoWeb | meteoweb.eu | IT | Attacco hacker alla Regione Toscana, disservizi anche nella sanità: scattano le procedure di sicurezza → https://www.meteoweb.eu/2026/12/attacco-hacker-alla-regione-toscana-disservizi-anche-nella-sanita-scattano-le-procedure-di-sicurezza/1002021934/
2026-12-31 19:19Z | Zazoom Social News | zazoom.it | IT | Toscana attacco informatico a servizi (not among the 400 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-31 19:19Z | Zazoom Social News | zazoom.it | IT | Regione Toscana | attacco hacker disservizi informatici anche nella sanità (not among the 400 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-31 19:12Z | ToscanainDiretta | toscanaindiretta.it | IT | Attacco hacker ai sistemi digitali della Toscana: in tilt i servizi sanitari
2026-12-31 19:08Z | La Firenze che Vorrei | lafirenzechevorrei.it | IT | Attacco informatico alla Regione Toscana: disservizi in sanità e portali in tilt. Problemi anche per le banche
2026-12-31 19:07Z | RaiNews | rainews.it | IT | Toscana, attacco informatico a servizi
2026-12-31 19:06Z | Firenze Post | firenzepost.it | IT | Regione Toscana: attacco hacker, disservizi informatici anche nella sanità → https://www.firenzepost.it/2026/12/31/regione-toscana-attacco-hacker-disservizi-informatici-anche-nella-sanita/

# Victim channels behind covered incidents — 4 changed of 27 watched (0 seeded, 2 unreadable, 21 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://datasport.com/en/cyberangriff
entries 2026-12-29/datasport-attackers-copied-online-registrations-and-the-myds · +1/−1 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + As of 31 December 2026

## https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041
entries 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · +2/−2 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + 22 Likes
  + 13 Likes

## https://status.zerotier.com/api/posts/PEAUZTB
entries 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be · +1/−1 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + Our investigation into the December 21 security incident is ongoing and our support team is working directly with customers. We will post updates here as our investigation progresses. Below are responses to common questi

## https://www.abacus.ch/cyberangriff
entries 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities · +1/−1 lines since 2026-12-31T0355Z-intel (2026-12-31)
  + url: https://www.abacus.ch/cyberangriff/login?return_url=https%3A%2F%2Fwww.abacus.ch%2Fcyberangriff&cHash=b868aeb6faff2b47520fa9d0d3c9380b

Unreadable this fire (open one by hand only when its incident is still developing): https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/ (fetch_source: all transports failed for https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-); https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php (fetch_source: all transports failed for https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php: direct=(<urlopen error [Errno 104] Conn)

Home-region incident entries that moved in the last days and cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-29/city-of-lausanne-detected-a-cyberattack-website-and-velobox (lausanne ville cyberattack; primary www.swissinfo.ch)
- 2026-12-31/mobiliar-raises-data-exposure-to-nearly-700-000-customers (mobiliar cyberattack; primary www.cash.ch)

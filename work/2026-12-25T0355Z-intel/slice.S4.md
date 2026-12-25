# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, with the neighbour public-sector list the planner runs beside it (v4.151), then `news-search` for a named lead, `--country` for a neighbour story that list lacks, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 13 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 5 unseen in-window item(s)
  - 2026-12-24 Singapore healthcare data breach impacts 1.1 million people <https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/>
  - 2026-12-24 KFC Japan warns of data breach affecting up to 17.45 million customers <https://www.bleepingcomputer.com/news/security/kfc-japan-warns-of-data-breach-affecting-up-to-1745-million-customers/>
  - 2026-12-24 PaperCut NG, MF servers targeted in AI-assisted zero-day attacks <https://www.bleepingcomputer.com/news/security/papercut-ng-mf-servers-targeted-in-ai-assisted-zero-day-attacks/>
  - 2026-12-24 Microsoft shares mitigations for unpatched Windows SMB flaw <https://www.bleepingcomputer.com/news/security/microsoft-shares-mitigations-for-unpatched-windows-smb-flaw/>
  - 2026-12-24 MongoDB warns of critical flaw enabling admin password resets <https://www.bleepingcomputer.com/news/security/critical-mongodb-ops-manager-flaw-lets-hackers-reset-admin-passwords/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-24 Dutch court bans Meta smart glasses sales due to privacy violations <https://cyberinsider.com/netherlands-bans-meta-smart-glasses-over-privacy-risks/>
  - 2026-12-24 Six Chrome extensions target the Steam accounts of Rust players <https://cyberinsider.com/malicious-rust-chrome-extensions-steal-steam-cookies/>
  - 2026-12-24 KFC Japan warns of data breach potentially affecting 17.45 million customers <https://cyberinsider.com/kfc-japan-data-breach-17-million-members/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-24 How Hackers Are Stealing Your Deepest Secrets and AI is Helping <https://databreaches.net/2026/12/24/how-hackers-are-stealing-your-deepest-secrets-and-ai-is-helping/>
  - 2026-12-24 Singapore Health Group Investigates Cyberattack <https://databreaches.net/2026/12/24/singapore-health-group-investigates-cyberattack/>
  - 2026-12-24 Melbourne Dental Clinic patients warned after two former staff steal private data <https://databreaches.net/2026/12/24/melbourne-dental-clinic-patients-warned-after-two-former-staff-steal-private-data/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 26 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items frenchbreaches` lists them)
  - 2026-12-25 SUEZ <https://frenchbreaches.com/alertes/suez-cyberattaque-piratage-17-sites-eau-france-my2cqsirax8e1yqzv8h>
  - 2026-12-25 Regard Caméra (FIFFH / CitéCiné) <https://frenchbreaches.com/alertes/regard-camera-fiffh-citecine-piratage-festivals-cinema-my2b3uqqgskdib1oo84>
  - 2026-12-25 Ville de Lyon (via Flowbird) <https://frenchbreaches.com/alertes/ville-lyon-cyberattaque-fuite-donnees-stationnement-my2a9qjkswalpefoafn>
  - 2026-12-25 DiviaMobilités (Keolis Dijon Multimodalité) <https://frenchbreaches.com/alertes/diviamobilites-dijon-cyberattaque-fuite-donnees-stationnement-my2a6r7u7opztfx2sw6>
  - 2026-12-24 TotalEnergies Belgique <https://frenchbreaches.com/alertes/totalenergies-belgique-cyberattaque-fuite-donnees-clients-my20iavgshy0f8u2>
  - 2026-12-24 Isautier <https://frenchbreaches.com/alertes/isautier-cyberattaque-piratage-vol-donnees-reunion-my1vz4ykg7k5wakz>
  - 2026-12-24 ZenFacture <https://frenchbreaches.com/alertes/zenfacture-cyberattaque-fuite-donnees-bancaires-entreprises-belgique-my1vv09g0whpjzup>
  - 2026-12-24 Darrois Villey Maillot Brochie <https://frenchbreaches.com/alertes/darrois-cabinet-avocats-cyberattaque-piratage-documents-confidentiels-my1u511sdvd8qem64up>
  - 2026-12-24 Clickeat <https://frenchbreaches.com/alertes/click-eat-piratage-fuite-donnees-clients-restaurants-commandes-mxy3lykyuso7wimiii>
  - 2026-12-24 GL events <https://frenchbreaches.com/alertes/gl-events-cyberattaque-fuite-donnees-clients-my1ri8r0nvdj2jlvguj>
  - 2026-12-24 Heymondo <https://frenchbreaches.com/alertes/heymondo-cyberattaque-fuite-donnees-passeports-clients-my1rccwmdhvwumattme>
  - 2026-12-24 Audiophonics <https://frenchbreaches.com/alertes/audiophonics-cyberattaque-fuite-donnees-clients-my1qxqkrnho3cmicc6>
  - … 14 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-24T18:57Z: read the listing for what the source published between the lookback start and then
  - 2026-12-25 DiviaMobilités : fuite de données des comptes de stationnement à Dijon <https://fuitesinfos.fr/article/2026-12-25-diviamobilites>
  - 2026-12-25 Ville de Lyon : cyberattaque chez le prestataire du stationnement <https://fuitesinfos.fr/article/2026-12-24-ville-de-lyon>
  - 2026-12-24 Groupe Isautier : fuite de données après une cyberattaque à La Réunion <https://fuitesinfos.fr/article/2026-12-23-groupe-isautier>
  - 2026-12-24 Cegid : problème de sécurité sur deux plateformes de services bancaires <https://fuitesinfos.fr/article/2026-12-22-cegid>
  - 2026-12-24 CNSMD de Lyon : fuite de données revendiquée visant les candidats aux concours <https://fuitesinfos.fr/article/2026-12-23-conservatoire-national-superieur-de-musique-et-de-danse-de-l>
  - 2026-12-24 Emobility Shop : fuite de données revendiquée visant environ 24 000 utilisateurs <https://fuitesinfos.fr/article/2026-12-23-emobility-shop>
  - 2026-12-24 MATY : fuite de données revendiquée visant 1 981 291 personnes <https://fuitesinfos.fr/article/2026-12-24-maty>
  - 2026-12-24 Clickeat : fuite de données revendiquée visant 974 035 consommateurs <https://fuitesinfos.fr/article/2026-12-24-clickeat>
  - 2026-12-24 NetWalkerStore : fuite de données après le piratage de son hébergeur <https://fuitesinfos.fr/article/2026-12-23-netwalkerstore>
  - 2026-12-24 Audiophonics.fr : cyberattaque et commandes de clients copiées <https://fuitesinfos.fr/article/2026-12-24-audiophonics-fr>
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 8 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-24 Cyberattaques : au Canada comme en Europe, les autorités conseillent de garder du cash <https://next.ink/275647/cyberattaques-au-canada-comme-en-europe-les-autorites-conseillent-de-garder-du-liquide/>
  - 2026-12-24 Next vous souhaite un joyeux réveillon de Noël ! <https://next.ink/275626/next-vous-souhaite-un-joyeux-reveillon-de-noel/>
  - 2026-12-24 La quantification à l’épreuve : on a testé 12 versions de Qwen4-35B-A3B, de BF16 à Q1 <https://next.ink/275542/la-quantification-a-lepreuve-on-a-teste-12-versions-de-qwen4-35b-a3b-de-bf16-a-q1/>
  - 2026-12-24 Pays-Bas : la justice interdit à Meta de vendre ses lunettes connectées <https://next.ink/275629/pays-bas-la-justice-interdit-a-meta-de-vendre-ses-lunettes-connectees/>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items next-ink`
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 9 unseen in-window item(s)
  - 2026-12-25 Update zu Vorfällen bei Hanseatic Bank, easybank und mehr <https://borncity.com/blog/2026/12/25/update-zu-vorfaellen-bei-hanseatic-bank-easybank-und-mehr/>
  - 2026-12-24 SoftMaker FreeOffice 2026 als 64-Bit-Version erschienen <https://borncity.com/blog/2026/12/25/softmaker-freeoffice-2026-als-64-bit-version-erschienen/>
  - 2026-12-24 EU Digital Fairness Act bringt Recht auf menschlichen Support <https://borncity.com/blog/2026/12/25/eu-digital-fairness-act-bringt-recht-auf-menschlichen-support/>
  - 2026-12-24 Sicherheitsvorfall bei Cleverreach mit Datenabfluss <https://borncity.com/blog/2026/12/24/sicherheitsvorfall-bei-cleverreach-mit-datenabfluss/>
  - 2026-12-24 Sicherheitsvorfälle bei NoSpamProxy und SEPPMail (zum 23.12.2026) <https://borncity.com/blog/2026/12/24/sicherheitsvorfaelle-bei-nospamproxy-und-seppmail-zum-23-12-2026/>
  - 2026-12-24 Windows 11/Server 2022/2025: CVE-2026-126983 in SMB 3.1.1 <https://borncity.com/blog/2026/12/24/windows-11-server-2022-2025-cve-2026-126983-in-smb-3-1-1/>
  - 2026-12-24 Fünf Sicherheitslücken in Proxmox VE (Dez. 2026) <https://borncity.com/blog/2026/12/24/fuenf-sicherheitsluecken-in-proxmox-ve/> [covered? proxmox ve → 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest (publisher not cited, dated after its last update); proxmox ve → 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw (publisher not cited, dated after its last update)]
  - 2026-12-24 Sicherheits-News – Sammelbeitrag zum 24.12.2026 <https://borncity.com/blog/2026/12/24/sicherheits-news-sammelbeitrag-zum-24-12-2026/>
  - 2026-12-24 Habt ihr FRITZ!OX 8.55 schon erhalten bzw. installiert? <https://borncity.com/blog/2026/12/24/habt-ihr-fritzox-8-55-schon-erhalten/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/ --match /[0-9]{6,}/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  LIVE SVIZZERA 20 ore Interdiscount è vittima di un attacco informatico <https://www.tio.ch/svizzera/economia/1970350/attacco-interdiscount-incidente-informazioni-consegna>
notes … topic tags and section pages that the probe printed as new items. The recipe now keeps article paths only (`--match /[0-9]{6,}/`, a seven-digit article id), undated, compared with the last fire read.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 10 unseen in-window item(s)
  - 2026-12-24 Négoce: les PME genevoises peinent à trouver des financements <https://www.tdg.ch/negoce-les-pme-genevoises-peinent-a-trouver-des-financements-125618912888>
  - 2026-12-24 Maturité gymnasiale: des collégiens lancent une pétition <https://www.tdg.ch/maturite-gymnasiale-des-collegiens-lancent-une-petition-824686074413>
  - 2026-12-24 Genève Aéroport: fini le «parking express» gratuit au P2 <https://www.tdg.ch/geneve-aeroport-fini-le-parking-express-gratuit-au-p2-421278057490>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-24 DataEnclave : VAST Data met l’informatique confidentielle au service des fournisseurs de LLM <https://www.lemagit.fr/actualites/366656118/DataEnclave-VAST-met-linformatique-confidentielle-au-service-des-fournisseurs-de-LLM>
  - 2026-12-24 IA responsable : l'agence Lucie certifiera les projets vertueux dès 2027 <https://www.lemagit.fr/actualites/366656196/IA-responsable-lagence-Lucie-certifiera-les-projets-dIA-vertueux-des-2027>
  - 2026-12-24 2027 : la SaaSpocalypse s’éloigne pour les éditeurs <https://www.lemagit.fr/actualites/366656010/2027-la-SaaSpocalypse-seloigne-pour-les-editeurs-francais>
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 48 unseen in-window item(s) · the feed reaches back only to 2026-12-24T04:29Z: read the listing for what the source published between the lookback start and then · the 28 with a security word in the title lead, newest first within each group
  - 2026-12-24 Cyberattaque Regard Caméra (FIFFH) : le groupe Vexy Ransomware revendique l’association le 24 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-regard-camera-fiffh-vexy-ransomware-decembre-2026/>
  - 2026-12-24 Fuite de données CleverReach : accès confirmé aux comptes, clés DKIM et jetons OAuth dès le 22 décembre 2026 <https://www.dpo-partage.fr/fuite-de-donnees-cleverreach-cles-dkim-jetons-oauth-decembre-2026-rgpd/>
  - 2026-12-24 Fuite de données Clickeat : 1,6 million de commandes et 1 038 restaurants revendiqués par Chimera le 24 décembre 2026 <https://www.dpo-partage.fr/fuite-de-donnees-clickeat-revendication-chimera-decembre-2026-restaurants-rgpd/>
  - 2026-12-24 Fuite de données GL events : l’Espace Client piraté, le groupe confirme un vol de coordonnées professionnelles <https://www.dpo-partage.fr/fuite-de-donnees-gl-events-espace-client-decembre-2026-rgpd/>
  - 2026-12-24 Cyberattaque Darrois Villey Maillot Brochier : le groupe Anubis revendique une violation de données le 24 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-darrois-villey-maillot-brochier-anubis-decembre-2026-rgpd/>
  - 2026-12-24 Fuite de données MaQuestionMedicale : 158 463 personnes et 279 comptes pharmacies revendiqués le 24 décembre 2026 <https://www.dpo-partage.fr/fuite-de-donnees-maquestionmedicale-revendication-decembre-2026-pharmacies-rgpd/>
  - 2026-12-24 Fuite de données Audiophonics : clients et entreprises exposés après l’intrusion du 21 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-audiophonics-clients-entreprises-que-faire/>
  - 2026-12-24 Fuite de données NetWalkerStore : ce que doivent faire les entreprises clientes, au 24 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-netwalkerstore-prestataire-clients-entreprises-que-faire/>
  - 2026-12-24 Fuite de données MATY revendiquée : près de 2 millions de clients visés, au 24 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-maty-revendiquee-clients-que-faire/>
  - 2026-12-24 Fuite de données Amendes.gouv.fr revendiquée : 2,7 millions d’amendes (ANTAI / DGFiP) exposées, au 24 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-amendes-gouv-fr-antai-revendiquee-que-faire/> [covered? dgfip → 2026-08-15/france-dgfip-tax-authority-credential-intrusion (publisher not cited, dated after its last update)]
  - 2026-12-24 Cyberattaque Kaliti : identifiants et e-mails d’acquéreurs exposés, que faire au 24 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-kaliti-immobilier-donnees-acquereurs-rgpd/>
  - 2026-12-24 Fuite Experience CRM : réservations d’hôtels exposées et arnaques WhatsApp, au 24 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-experience-crm-hotels-arnaque-whatsapp-rgpd/>
  - … 36 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …Added 2026-12-06T0355Z-intel: French data-protection practitioners' write-ups that link a victim's own channels and say what the notice leaves unpublished and what a customer does first; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## linformatique-org — Linformatique.org [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.linformatique.org · feed https://www.linformatique.org/feed/
probe: new, 41 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-24 Un audit METR révèle les failles de suivi des agents d’Anthropic <https://www.linformatique.org/audit-metr-anthropic-failles-surveillance-agents-ia-rids/>
  - 2026-12-24 Des agences canadiennes manquent de billets après une alerte cyber <https://www.linformatique.org/canada-agences-bancaires-penurie-billets-alerte-cyberattaque-ottawa/>
  - 2026-12-24 BitMine réunit Coinbase, Kraken et BNY pour sécuriser Ethereum <https://www.linformatique.org/ethereum-bitmine-coinbase-kraken-bny-risque-quantique/>
  - 2026-12-24 Nintendo prend 70 % de PUX pour muscler ses outils de développement <https://www.linformatique.org/nintendo-acquisition-nouveau-studio-developpement/>
  - 2026-12-24 Sauvegarder, mettre à jour et réparer Paperless-ngx sur NAS <https://www.linformatique.org/sauvegarder-mettre-a-jour-reparer-paperless-ngx-nas-docker/>
  - … 36 more: `python3 tools/plan_sweep.py <run-id> --items linformatique-org`
notes …ournalism. Promote to active after 3 contributing runs. | 2026-12-24 2026-12-24T0355Z-intel: content verdict flagged no security vocabulary because the feed is general IT news; scoped as general-news.

## bluewin-ch-schweiz — blue News (bluewin.ch), Schweiz section, Keystone-SDA wire text [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.bluewin.ch/de/news/schweiz/
notes …e section page is a navigation shell and the host serves no RSS (the usual feed paths answer 404), so discovery is through `news-search --country CH --resolve`. Wire text, so reliability B (agency copy of first-hand statements). | 2026-12-21 (2026-12-21T0355Z-intel): promoted candidate to active, cited by published entries from 5 distinct runs (latest 2026-12-18T0355Z-intel; sources.promotion_due)

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour story the neighbour public-sector list below lacks (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
88 article(s) an earlier fire's agents already saw are left out.
2026-12-24 22:08Z | Watson | watson.ch | de | Cyberangriff: Online-Shops McDrogerie und Benu.ch melden Datenabfluss → https://www.watson.ch/wirtschaft/schweiz/496618544-online-shops-mcdrogerie-und-benu-ch-melden-datenabfluss
2026-12-24 20:51Z | Watson | watson.ch | fr | Pharmacies en ligne: Encore une cyberattaque en Suisse → https://www.watson.ch/fr/suisse/technologie/576815854-pharmacies-en-ligne-encore-une-cyberattaque-en-suisse
2026-12-24 20:18Z | Watson | watson.ch | fr | Le ministère français de l'Intérieur a été ciblé par une cyberattaque → https://www.watson.ch/fr/international/technologie/482997866-le-ministere-francais-de-l-interieur-a-ete-cible-par-une-cyberattaque
2026-12-24 20:11Z | Nau.ch | nau.ch | de | Online-Shops McDrogerie und Benu.ch melden Datenabfluss → https://www.nau.ch/news/schweiz/online-shops-mcdrogerie-und-benuch-melden-datenabfluss-67219239
2026-12-24 20:09Z | blue News | bluewin.ch | fr | McDrogerie et Benu.ch victimes d'une fuite de données → https://www.bluewin.ch/fr/tech-et-digital/mcdrogerie-et-benu-ch-victimes-d-une-fuite-de-donn-es-li.3727844
2026-12-24 19:45Z | Blick | blick.ch | fr | Comment éviter les arnaques lors de vos réservations de vacances? → https://www.blick.ch/fr/suisse/cyberattaques-les-hotels-suisses-vises-par-des-pirates/62mfh8h
2026-12-24 16:48Z | imTicker | imticker.ch | de | Südkorea: Datenleck betrifft vertrauliche Militärdokumente → https://imticker.ch/suedkorea-datenleck-betrifft-vertrauliche-militaerdokumente/
2026-12-24 16:29Z | Watson | watson.ch | fr | Cyberattaques: ce partenaire des CFF a été piraté à son tour → https://www.watson.ch/fr/suisse/voyage/311858197-cyberattaques-partenaire-des-cff-railaway-a-ete-pirate
2026-12-24 16:02Z | Le Temps | letemps.ch | fr | En vidéo – La BCE conseille de garder du cash chez soi, face à l’explosion de cyberattaques contre les banques → https://www.letemps.ch/videos/actualite/en-video-la-bce-conseille-de-garder-du-cash-chez-soi-face-a-l-explosion-de-cyberattaques-contre-les-banques
2026-12-24 16:02Z | zentralplus | zentralplus.ch | de | Cyberangriff auf SBB-Freizeitangebot → https://www.zentralplus.ch/news/cyberangriff-auf-sbb-freizeitangebot-2921146/
2026-12-24 15:45Z | Aargauer Zeitung | aargauerzeitung.ch | de | Cyberangriff: Kundendaten der Technischen Betriebe Oberentfelden gestohlen
2026-12-24 15:21Z | Plattform J | plattformj.ch | de | Nächste Cyberattacke - Datenleck bei RailAway trifft rund 31'000 Kunden
2026-12-24 15:00Z | Nau.ch | nau.ch | de | Datenleck bei RailAway trifft rund 31'000 Kunden → https://www.nau.ch/news/schweiz/datenleck-bei-railaway-trifft-rund-31000-kunden-67219219
2026-12-24 14:51Z | SWI swissinfo.ch | swissinfo.ch | de | Datenleck bei RailAway trifft rund 31’000 Kunden → https://www.swissinfo.ch/ger/datenleck-bei-railaway-trifft-rund-31%27000-kunden/92593997
2026-12-24 14:31Z | Aarau24 | aarau24.ch | de | Cyberangriff in Oberentfelden: Kundendaten gestohlen – Gemeinde warnt an Heiligabend
2026-12-24 11:07Z | Der Schweizer Bauer | schweizerbauer.ch | de | Cyberangriff auf dbmilch – Datenabfluss möglich
2026-12-24 10:01Z | 24 Heures | 24heures.ch | fr | Interdiscount et Adecco touchés: les cyberattaques se multiplient en Suisse → https://www.24heures.ch/cyberattaques-interdiscount-et-adecco-victimes-dun-piratage-119950406817
2026-12-24 09:40Z | Le Temps | letemps.ch | fr | Face aux cyberattaques, la Banque centrale européenne recommande de garder de l'argent liquide chez soi en cas de panne bancaire (not among the 302 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-24 09:27Z | Blick | blick.ch | fr | Coop: Cyberattaque chez Interdiscount, des données clients compromises → https://www.blick.ch/fr/suisse/coop-cyberattaque-chez-interdiscount-des-donnees-clients-compromises/w5361nx
2026-12-24 08:44Z | zentralplus | zentralplus.ch | de | Cyberangriff auf Interdiscount → https://www.zentralplus.ch/news/cyberangriff-auf-interdiscount-2920960/
2026-12-24 08:27Z | bz Basel | bzbasel.ch | de | Cyberangst über Weihnachten: Kantone drosseln Online-Dienste
2026-12-24 08:27Z | Zuger Zeitung | zugerzeitung.ch | de | Cyberangst über Weihnachten: Kantone drosseln Online-Dienste
2026-12-24 08:05Z | Tages-Anzeiger | tagesanzeiger.ch | de | Cyberangriff in Kilchberg: Haben Kriminelle auch Patientendaten gestohlen? (not among the 128 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-24 08:02Z | Nau.ch | nau.ch | de | Cyberattacke trifft Interdiscount – Kundendaten geklaut → https://www.nau.ch/news/schweiz/cyberattacke-trifft-interdiscount-kundendaten-geklaut-67219132
2026-12-24 07:49Z | travelnews.ch | travelnews.ch | de | Noch ein Tourismusbetrieb wurde gehackt
2026-12-24 07:40Z | Ticinonline | tio.ch | it | Interdiscount è vittima di un attacco informatico → https://www.tio.ch/svizzera/economia/1970350/attacco-interdiscount-incidente-informazioni-consegna
2026-12-24 07:36Z | Watson | watson.ch | de | Cyberangriffe in der Schweiz: Interdiscount ebenfalls Opfer von Angriff → https://www.watson.ch/wirtschaft/schweiz/984206371-cyberangriffe-auf-die-schweiz-interdiscount-opfer-von-angriff
2026-12-24 07:33Z | bluewin.ch | bluewin.ch | de | Interdiscount ist Opfer einer Cyberattacke → https://www.bluewin.ch/de/news/wirtschaft/interdiscount-ist-opfer-einer-cyberattacke-li.3727350
2026-12-24 07:31Z | SWI swissinfo.ch | swissinfo.ch | de | Interdiscount ist Opfer einer Cyberattacke → https://www.swissinfo.ch/ger/interdiscount-ist-opfer-einer-cyberattacke/92591928
2026-12-24 07:00Z | DCOD Cybersécurité | dcod.ch | fr | Fuites de données : 12 vols de données majeurs du 24 décembre 2026 (dont Abbott)
2026-12-25 03:46Z | Hassan KOHEN | kohenavocats.com | fr | Enfant accusé du piratage de l'ENT ou d'avoir modifié ses notes : contester les poursuites et l'exclusion → https://kohenavocats.com/enfant-accuse-piratage-ent-notes-modifiees-contester-poursuites-exclusion/
2026-12-25 03:42Z | Zinfos974 | zinfos974.com | fr | Cyberattaque présumée : le paiement en ligne des contraventions suspendu
2026-12-25 03:03Z | French Breaches | frenchbreaches.com | fr | Piratage d’Amendes.gouv.fr : l’ANSSI confirme la compromission, la piste du prestataire se précise → https://frenchbreaches.com/blog/piratage-antai-confirmation-anssi-enquete-judiciaire
2026-12-25 02:26Z | 재경일보 | news.jkn.co.kr | de | Mutmaßlicher Clop-Hacker nach 5 Jahren an Südkorea ausgeliefert → https://news.jkn.co.kr/editions/german/post/1195428
2026-12-25 02:20Z | French Breaches | frenchbreaches.com | fr | Cyberattaque chez SUEZ : de nombreux services d'eau suspendus en France, voici les villes concernées → https://frenchbreaches.com/blog/cyberattaque-suez-liste-villes-sites-eau-concernes
2026-12-25 02:01Z | FrenchBreaches | frenchbreaches.com | fr | Piratage de SUEZ : au moins 24 services d'eau suspendus en France → https://frenchbreaches.com/alertes/suez-cyberattaque-piratage-17-sites-eau-france-my2cqsirax8e1yqzv8h
2026-12-25 01:58Z | Vietnam.vn | vietnam.vn | de | Der französische Präsident telefonierte nach dem Cyberangriff auf intelligente Kühlschränke mit dem iranischen Präsidenten.
2026-12-25 01:42Z | Fuites Infos | fuitesinfos.fr | fr | DiviaMobilités : fuite de données des comptes de stationnement à Dijon → https://fuitesinfos.fr/article/2026-12-25-diviamobilites
2026-12-25 01:42Z | Fuites Infos | fuitesinfos.fr | fr | Ville de Lyon : cyberattaque chez le prestataire du stationnement → https://fuitesinfos.fr/article/2026-12-24-ville-de-lyon
2026-12-25 01:21Z | FrenchBreaches | frenchbreaches.com | fr | Regard Caméra : deux festivals de cinéma visés par un pirate → https://frenchbreaches.com/alertes/regard-camera-fiffh-citecine-piratage-festivals-cinema-my2b3uqqgskdib1oo84
2026-12-25 01:04Z | www.dropnews.it | dropnews.it | it | A2A, sito e app MyA2A non funzionano: attacco informatico, servizi temporaneamente offline
2026-12-25 01:00Z | Que Choisir | quechoisir.org | fr | Cadeaux connectés – Les bons réflexes pour limiter les risques de piratage → https://www.quechoisir.org/actualite-cadeaux-connectes-les-bons-reflexes-pour-limiter-les-risques-de-piratage-n180488/
2026-12-25 00:57Z | FrenchBreaches | frenchbreaches.com | fr | Ville de Lyon : les données des automobilistes compromises → https://frenchbreaches.com/alertes/ville-lyon-cyberattaque-fuite-donnees-stationnement-my2a9qjkswalpefoafn
2026-12-25 00:46Z | Cyberattaque.org | cyberattaque.org | fr | Dijon : DiviaMobilités confirme le vol de données personnelles des automobilistes → https://www.cyberattaque.org/dijon-diviamobilites-confirme-le-vol-de-donnees-personnelles-des-automobilistes/
2026-12-25 00:46Z | KarloBag.eu | karlobag.eu | de | Cyberangriff: New World und Pak'nSave schalten Websites ab

## Neighbour public-sector sweep (run by the planner: Google News DE, AT, FR, IT editions, the window only)
Incident headlines naming a municipality, a regional government, a university, a hospital or a public-sector IT supplier in a neighbour country, newest first. Such a victim shows a pattern the constituency shares (a supplier serving many authorities, a university portal), so weigh each against PD-11 before you drill it, and claim it first. A line marked `[covered? …]` names an in-window entry.
71 article(s) an earlier fire's agents already saw are left out.
18 headline(s) naming no cyber incident in the title, or from a home-country outlet the press sweep above lists, are left out.
2026-12-25 00:19Z | Cryptopolitan | cryptopolitan.com | DE | KI-gestützte Cyberangriffe könnten 2027 größere Schäden anrichten, warnen Sicherheitsexperten
2026-12-24 23:48Z | FrenchBreaches | frenchbreaches.com | FR | Dijon : piratage de DiviaMobilités, des données dérobées → https://frenchbreaches.com/alertes/diviamobilites-dijon-cyberattaque-fuite-donnees-stationnement-my2a6r7u7opztfx2sw6
2026-12-24 22:58Z | Head Topics | fr.headtopics.com | FR | Cyberattaque présumée : le site Antai suspendu, alerte du ministère de l'Intérieur
2026-12-24 22:43Z | Head Topics | fr.headtopics.com | FR | L'Antai suspendu après une suspicion de cyberattaque le 24 décembre
2026-12-24 21:15Z | fr.qz.com | fr.qz.com | FR | Xerox et Kodak se mobilisent alors que les cyberattaques ravivent les sauvegardes analogiques.
2026-12-24 21:09Z | globaloilshock.com | globaloilshock.com | AT | Cyberangriff aktuell in Deutschland: belegte Fälle, Stand 24.12.2026
2026-12-24 20:30Z | CEO Economy | ceoeconomy.com | FR | Endesa révèle une seconde violation de données en 2026 après une attaque visant un prestataire informatique exposant des données clients (not among the 35 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-24 19:33Z | Cyberattaque.org | cyberattaque.org | FR | Spendesk victime d’une cyberattaque : les données financières des entreprises menacées → https://www.cyberattaque.org/spendesk-victime-dune-cyberattaque-les-donnees-bancaires-et-financieres-des-entreprises-menacees/
2026-12-24 18:44Z | Orange Actualités | actu.orange.fr | FR | Le ministère de l'Intérieur a été la cible d'une cyberattaque, touchant une vingtaine de comptes de messagerie, une enquête a été ouverte
2026-12-24 18:13Z | FrenchBreaches | frenchbreaches.com | FR | ZenFacture piraté : les données bancaires d’entreprises menacées → https://frenchbreaches.com/alertes/zenfacture-cyberattaque-fuite-donnees-bancaires-entreprises-belgique-my1vv09g0whpjzup
2026-12-24 16:50Z | ToscanaMediaNews.it | toscanamedianews.it | IT | Attacco hacker al sito del Comune
2026-12-24 16:15Z | Reportpistoia | reportpistoia.com | IT | Attacco hacker al sito del Comune di Prato, di nuovo accessibile dopo l’intervento dei tecnici → https://www.reportpistoia.com/attacco-hacker-al-sito-del-comune-di-prato-di-nuovo-accessibile-dopo-lintervento-dei-tecnici/
2026-12-24 15:43Z | CB News | cbnews.fr | FR | Cyberattaque de la CCIJP : la chronologie des faits → https://www.cbnews.fr/medias/cyberattaque-ccijp-chronologie-faits
2026-12-24 15:13Z | ANSA | ansa.it | IT | Attacco hacker oscura temporaneamente il sito del Comune di Prato (not among the 60 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-24 14:08Z | Lyon people | lyonpeople.com | FR | cyber attaque Mairie Lyon 2026
2026-12-24 13:56Z | FrenchBreaches | frenchbreaches.com | FR | Samsung piraté : fuite de données des clients du Benelux → https://frenchbreaches.com/alertes/samsung-benelux-piratage-fuite-donnees-clients-galaxy-s25-my1mlvu97ob1bi6l8fi
2026-12-24 13:30Z | mallorca-services.es | mallorca-services.es | DE | Verlängerte Fristen nach Cyberangriff bei der DGT → https://www.mallorca-services.es/verlaengerte-fristen-nach-cyberangriff-bei-der-dgt/?utm_source=rss&utm_medium=rss&utm_campaign=verlaengerte-fristen-nach-cyberangriff-bei-der-dgt
2026-12-24 13:28Z | L'essentiel | lessentiel.lu | DE | Frankreichs Innenministerium stoppt System nach Cyberalarm → https://www.lessentiel.lu/de/story/regierungssysteme-frankreichs-innenministerium-stoppt-system-nach-cyberalarm-103691521
2026-12-24 11:59Z | Vietnam.vn | vietnam.vn | DE | Singapurs Gesundheitssektor wurde von einem Cyberangriff getroffen, bei dem möglicherweise Daten von 1,1 Millionen Menschen offengelegt wurden.

# Victim channels behind covered incidents — 3 changed of 20 watched (0 seeded, 4 unreadable, 13 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://status.clickdimensions.com/incidents/ssjkfrq1f1h4
entries 2026-12-22/clickdimensions-click-takes-its-dynamics-365-add-on-offline · +1/−0 lines since 2026-12-24T0355Z-intel (2026-12-24)
  + Our teams are continuing to investigate the issue affecting the Click platform. Services remain temporarily offline while this work continues. There is no change to our previously communicated guidance, and the recommend

## https://status.ivanticloud.com/incidents/7s1snlgcr914
entries 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · +17/−5 lines since 2026-12-24T0355Z-intel (2026-12-24)
  + <meta name="issued" content="1798170696">
  + <form id="subscribe-form-email" action="/subscriptions/new-email" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="Ifsj6SiUxxqDuRoME1WBA_2SAC6gm-4zlJ3Zh-xsOONI
  + <form id="subscribe-form-sms" action="/subscriptions/new-sms" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="x5GWZSpnAYcNFm5YiXNVQfB3mIqJVH5NRmMr63QpQVaugmi_
  + <form id="subscribe-form-webhook" action="/subscriptions/webhook.json" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="4exN8tLvBva6M96BT0RPyogibFgwFwJWZns-Rjk
  + Posted <span class="ago" data-datetime-unix="1798168127000"></span>Dec <var data-var='date'>25</var>, <var data-var='year'>2026</var> - <var data-var='time'>03:08</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798155216000"></span>Dec <var data-var='date'>24</var>, <var data-var='year'>2026</var> - <var data-var='time'>23:33</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798142775000"></span>Dec <var data-var='date'>24</var>, <var data-var='year'>2026</var> - <var data-var='time'>20:06</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798138592000"></span>Dec <var data-var='date'>24</var>, <var data-var='year'>2026</var> - <var data-var='time'>18:56</var> UTC
  + … 9 more added lines (read the cached page)

## https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/zerobytes-a-l-origine-du-vol-de-donnees-du-fisc-revendique-un-piratage-de-donnees-visant-l-education-nationale-fin-juillet_8152235.html
entries 2026-08-15/france-dgfip-tax-authority-credential-intrusion · +6/−0 lines since 2026-12-24T0355Z-intel (2026-12-24)
  + -
  + audio La cryptographie sur un fil : est-elle menacée par l'IA ?
  + Le syndicat mixte Gironde numérique visé par une cyberattaque, les pirates revendiquent le vol de plus de 200 000 fichiers
  + Trois hommes mis en examen dans l'enquête sur Brixhub, un moteur de recherche illicite qui revend des données personnelles volées
  + "On a eu un sous-investissement en cybersécurité pendant des années", explique un spécialiste après le piratage du CHU de Bordeaux
  + Les données de près de quatre millions de personnes concernées par le piratage du CHU de Bordeaux fin novembre

Unreadable this fire (open one by hand only when its incident is still developing): https://pksoftech.ch/de/newsreader/Information-zum-Cyberangriff-auf-die-PKSoftechAG (396 characters); https://www.abacus.ch/cyberangriff (396 characters); https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php (fetch_source: all transports failed for https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php: direct=(refused: cannot resolve 'www.be); https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/ (fetch_source: all transports failed for https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/: direct=(d)

Home-region incident entries of the last 72 h that cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application (vaudoise assurances cyberattack; primary www.bluewin.ch)

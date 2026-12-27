# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Which outages without an attacker clear PD-11(c) as your definition states it? Return who rules out an attack and as of when, the start and end, and what the public could not use. Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, with the neighbour public-sector list the planner runs beside it, then `news-search` for a named lead, `--country` for a neighbour story that list lacks, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 11 records (window 168 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 168 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 5 unseen in-window item(s), 27 triaged and dropped by an earlier fire (`--items databreaches-net` lists them)
  - 2026-12-27 Computer Crime Penalties: Maximum Prison Terms for Hacking by Country <https://databreaches.net/2026/12/27/computer-crime-penalties-maximum-prison-terms-for-hacking-by-country/>
  - 2026-12-27 Research data at several Chinese universities lost forever to ransomware, emergency campus notice says <https://databreaches.net/2026/12/27/research-data-at-several-chinese-universities-lost-forever-to-ransomware-emergency-campus-notice-says/>
  - 2026-12-27 Orlando Health confirms disruption caused by AI-powered ARTEX cyberattack <https://databreaches.net/2026/12/27/orlando-health-confirms-disruption-caused-by-ai-powered-artex-cyberattack/>
  - 2026-12-27 Rajasthan: More than 120 government websites shut over cyber attack threat <https://databreaches.net/2026/12/27/rajasthan-more-than-120-government-websites-shut-over-cyber-attack-threat/>
  - 2026-12-27 Cyberattack disrupts access to Springer Nature publications worldwide <https://databreaches.net/2026/12/27/cyberattack-disrupts-access-to-springer-nature-publications-worldwide/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## kommunaler-notbetrieb-de — kommunaler-notbetrieb.de [standard/candidate, new, lookback 168 h, bridge, rel D]
url https://kommunaler-notbetrieb.de/ · feed https://kommunaler-notbetrieb.de/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-23 Gemeindeverwaltung Waldbronn <https://kommunaler-notbetrieb.de/2026/12/23/gemeindeverwaltung-waldbronn/>
  - 2026-12-22 Kreisverwaltung Dachau <https://kommunaler-notbetrieb.de/2026/12/22/kreisverwaltung-dachau/>
  - 2026-12-22 Stadtverwaltung Bebra <https://kommunaler-notbetrieb.de/2026/12/22/stadtverwaltung-bebra/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 168 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 22 unseen in-window item(s), 38 triaged and dropped by an earlier fire (`--items frenchbreaches` lists them) · the feed reaches back only to 2026-12-23T20:53Z: read the listing for what the source published between the lookback start and then
  - 2026-12-27 Sephora <https://frenchbreaches.com/alertes/sephora-cyberattaque-fuite-donnees-clients-francais-my5uczv7yj8g6026i9a>
  - 2026-12-26 Essor de la Gendarmerie (via OPPER) <https://frenchbreaches.com/alertes/essor-gendarmerie-opper-cyberattaque-fuite-donnees-abonnes-my4c4dg5b0nqbdf3yu>
  - 2026-12-26 Zurich Assurances <https://frenchbreaches.com/alertes/zurich-assurances-japon-piratage-fuite-donnees-1-5-million-my4bd0b5yz4vqjjbtvr>
  - 2026-12-26 Mouvement Réformateur (MR) <https://frenchbreaches.com/alertes/mouvement-reformateur-mr-piratage-fuite-donnees-belgique-my4b6wncw6rdcx4i5a>
  - 2026-12-26 BENU.ch et McDrogerie.ch (via Health & Life) <https://frenchbreaches.com/alertes/benu-mcdrogerie-cyberattaque-piratage-pharmacies-suisse-my4b54gm1zrj9j6m0r9>
  - 2026-12-26 Roland Berger <https://frenchbreaches.com/alertes/roland-berger-cyberattaque-piratage-cabinet-conseil-etat-francais-my4b1xlsuw7pow9ui2>
  - 2026-12-26 La ville de Gravelines <https://frenchbreaches.com/alertes/gravelines-cyberattaque-piratage-fuite-donnees-billetterie-my4agbth7d5kur1a7oc>
  - 2026-12-26 KLM (Air France-KLM) <https://frenchbreaches.com/alertes/klm-air-france-cyberattaque-piratage-fuite-donnees-salaries-my3wqk5vrg1tizmtlvj>
  - 2026-12-24 NetWalkerStore <https://frenchbreaches.com/alertes/netwalkerstore-cyberattaque-fuite-donnees-clients-my1pwwxlj5p6syexp9>
  - 2026-12-24 MATY <https://frenchbreaches.com/alertes/maty-piratage-bijouterie-fuite-donnees-2-millions-clients-my1pgkn8izx1iz5j>
  - 2026-12-24 Amendes.gouv.fr (DGFiP / ANTAI) <https://frenchbreaches.com/alertes/amendes-gouv-fr-antai-piratage-fuite-donnees-contraventions-my1nmgwwq8p34lcet4>
  - 2026-12-24 Interdiscount (Groupe Coop) <https://frenchbreaches.com/alertes/interdiscount-coop-cyberattaque-fuite-donnees-clients-suisse-my1mnjpc0qie463etm8>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes … search (see tio-ch-attacco-informatico recipe). | 2026-12-02 (platform review, from the 2026-12-02T0355Z-intel recipe notes): alert pages now meet an anti-bot interstitial on extract and the raw bridge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 168 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 2 unseen in-window item(s), 8 triaged and dropped by an earlier fire (`--items fuitesinfos` lists them) · the feed reaches back only to 2026-12-26T11:49Z: read the listing for what the source published between the lookback start and then
  - 2026-12-27 Manière De Voir : fuite de données clients après le piratage de Yotpo <https://fuitesinfos.fr/article/2026-12-24-maniere-de-voir>
  - 2026-12-27 Mistral AI : cyberattaque sur Vibe, des utilisateurs prévenus 50 jours après <https://fuitesinfos.fr/article/2026-12-24-mistral-ai>
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## next-ink — Next (next.ink) [standard/candidate, new, lookback 168 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 14 unseen in-window item(s), 31 triaged and dropped by an earlier fire (`--items next-ink` lists them)
  - 2026-12-24 Mistral AI lance Discovery, un laboratoire de recherche scientifique inspiré des Bell Labs <https://next.ink/275393/mistral-ai-lance-discovery-un-laboratoire-de-recherche-scientifique-inspire-des-bell-labs/>
  - 2026-12-24 IA générative : la quantification des LLM expliquée simplement, avec Qwen4-35B-A3B <https://next.ink/275480/ia-generative-la-quantification-des-llm-expliquee-simplement-avec-qwen4-35b-a3b/>
  - 2026-12-24 Un Mac Classic passe deux ans sur un toit au Canada et il fonctionne toujours <https://next.ink/275476/un-mac-classic-passe-deux-ans-sur-un-toit-au-canada-et-il-fonctionne-toujours/>
  - … 11 more: `python3 tools/plan_sweep.py <run-id> --items next-ink`
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 168 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 1 unseen in-window item(s), 2 already cited, 30 triaged and dropped by an earlier fire (`--items borncity` lists them)
  - 2026-12-24 Sicherheits-News – Sammelbeitrag zum 25.12.2026 <https://borncity.com/blog/2026/12/25/sicherheits-news-sammelbeitrag-zum-25-12-2026/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 168 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 3 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items tdg-ch-geneve` lists them)
  - 2026-12-27 Négoce: Genève face au défi des recettes fiscales fluctuantes <https://www.tdg.ch/negoce-geneve-face-au-defi-des-recettes-fiscales-fluctuantes-520031132841>
  - 2026-12-26 Genève: onze ouvrages ferroviaires entrent au patrimoine <https://www.tdg.ch/geneve-onze-ouvrages-ferroviaires-entrent-au-patrimoine-964210447682>
  - 2026-12-25 Genève: un motard de 19 ans meurt dans un accident à Hermance <https://www.tdg.ch/geneve-un-motard-de-19-ans-meurt-dans-un-accident-a-hermance-479837616895>
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 168 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 5 unseen in-window item(s), 11 triaged and dropped by an earlier fire (`--items lemagit` lists them)
  - 2026-12-21 Le jeudi où la Pologne a frôlé la panne sèche <https://www.lemagit.fr/actualites/366656023/Le-jeudi-ou-la-Pologne-a-frole-la-panne-seche>
  - 2026-12-21 Barracuda, Cisco, SonicWall, SAP NetWeaver... la valse des vulnérabilités critiques se poursuit <https://www.lemagit.fr/actualites/366656065/Barracuda-Cisco-SonicWall-SAP-NetWeaver-la-valse-des-vulnerabilites-critiques-se-poursuit> [covered? netweaver → 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows (publisher not cited, dated after its last update)]
  - 2026-12-21 Des agents IA poètes, philosophes, parents et mariés : OpenAI décrit un incident ubuesque <https://www.lemagit.fr/actualites/366655986/Des-agents-IA-poetes-philosophes-parents-et-maries-OpenAI-decrit-un-incident-ubuesque>
  - 2026-12-21 Pernod Ricard passe ses agents IA à l’alambic <https://www.lemagit.fr/actualites/366656099/Pernod-Ricard-passe-ses-agents-IA-a-lalambic>
  - 2026-12-21 Serveurs : la virtualisation de la RAM sur SSD s’impose <https://www.lemagit.fr/actualites/366656076/Serveurs-la-virtualisation-de-la-RAM-sur-SSD-simpose>
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 168 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 36 unseen in-window item(s), 12 triaged and dropped by an earlier fire (`--items dpo-partage` lists them) · the feed reaches back only to 2026-12-26T15:01Z: read the listing for what the source published between the lookback start and then · the 10 with a security word in the title lead, newest first within each group
  - 2026-12-27 Incident Sephora : données clients compromises chez un prestataire, que vérifier <https://www.dpo-partage.fr/incident-sephora-prestataire-donnees-clients-compromises/>
  - 2026-12-27 Sous-traitants RH RGPD : les prestataires oubliés du registre après la fuite KLM du 24 décembre 2026 <https://www.dpo-partage.fr/sous-traitants-rh-rgpd-registre-traitements/>
  - 2026-12-27 Cyberattaque du W3C : mots de passe hachés et fiches membres copiés, que vérifier <https://www.dpo-partage.fr/w3c-cyberattaque-mots-de-passe-haches-fiches-membres/>
  - 2026-12-26 Fuite de données Bitcoin Bazar via TransFret Nord revendiquée : environ 5 100 dossiers clients au 26 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-bitcoin-bazar-transfret-nord-revendiquee-decembre-2026/>
  - 2026-12-26 Fuite de données Adient revendiquée par Eclipse : environ 415 Go de données RH, que vérifier au 26 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-adient-revendiquee-eclipse-decembre-2026/> [covered? eclipse → 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed (publisher not cited, dated after its last update)]
  - 2026-12-26 Fuite de données La Poste Mobile via INFFLUX : coordonnées et commandes exposées, que vérifier au 26 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-la-poste-mobile-infflux-decembre-2026/>
  - 2026-12-26 Fuite de données Blackstore revendiquée : plus de 102 000 enregistrements signalés au 26 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-blackstore-revendiquee-decembre-2026/>
  - 2026-12-26 Cyberattaque TAKKT AG : fuite de 1,3 To revendiquée par SilentVault <https://www.dpo-partage.fr/cyberattaque-takkt-ag-fuite-revendiquee-silentvault-decembre-2026/>
  - 2026-12-26 Cyberattaque BWI Group : fuite de 8,3 To revendiquée par SilentVault <https://www.dpo-partage.fr/cyberattaque-bwi-group-fuite-revendiquee-silentvault-decembre-2026/>
  - 2026-12-26 Cyberattaque Conduent Incorporated : fuite revendiquée par Falcon <https://www.dpo-partage.fr/cyberattaque-conduent-fuite-revendiquee-falcon-decembre-2026/>
  - 2026-12-27 DPO groupe : ce qui change pour un cabinet de conseil, une holding ou des filiales <https://www.dpo-partage.fr/dpo-groupe-conseil-holding-filiales/>
  - 2026-12-27 Flipboard DPO PARTAGE : comment s’abonner au magazine de veille RGPD <https://www.dpo-partage.fr/suivre-dpo-partage-flipboard-veille-rgpd/>
  - … 24 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …Added 2026-12-06T0355Z-intel: French data-protection practitioners' write-ups that link a victim's own channels and say what the notice leaves unpublished and what a customer does first; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## linformatique-org — Linformatique.org [standard/candidate, new, lookback 168 h, rss, rel C]
url https://www.linformatique.org · feed https://www.linformatique.org/feed/
probe: new, 71 unseen in-window item(s), 9 triaged and dropped by an earlier fire (`--items linformatique-org` lists them) · the feed reaches back only to 2026-12-26T08:30Z: read the listing for what the source published between the lookback start and then · the 4 with a security word in the title lead, newest first within each group
  - 2026-12-27 Des hackers ciblent les yachts de luxe et leurs propriétaires <https://www.linformatique.org/cyberattaques-yachts-luxe-chantage-cameras-courtiers-monaco/>
  - 2026-12-27 Le Galaxy S27 Ultra fuite avec cinq coloris et une sortie tôt <https://www.linformatique.org/galaxy-s27-ultra-cinq-coloris-aqua-blue-raspberry-fevrier-2027/>
  - 2026-12-27 Le cabinet d’avocat de Sarkozy et Durov subit une cyberattaque <https://www.linformatique.org/cabinet-avocat-sarkozy-durov-cyberattaque/>
  - 2026-12-27 Un coffret d’accessoires Marvel Rivals fuite déjà sur Switch 2 <https://www.linformatique.org/marvel-rivals-switch-2-accessoire-fuite/>
  - 2026-12-27 Les Plaisirs d’Hiver veulent encadrer les affiches IA <https://www.linformatique.org/plaisirs-hiver-bruxelles-encadrement-affiches-ia-chalets-2027/>
  - 2026-12-27 Les boutons haptiques Project Bongo relancés pour l’iPhone 20 <https://www.linformatique.org/iphone-20-pro-boutons-haptiques-solid-state-project-bongo-apple/>
  - 2026-12-27 WhatsApp active son chiffrement post-quantique face aux risques <https://www.linformatique.org/whatsapp-chiffrement-post-quantique-hybride-messages-deploiement/>
  - … 64 more: `python3 tools/plan_sweep.py <run-id> --items linformatique-org`
notes …re services, quoting the victims' own notices. Reads through its RSS feed (WordPress, dated items); article pages read with extract. A relay, so leads only: corroborate from the victim notice or A/B journalism. Promote to active after 3 contributing runs. | 2026-12-24 2026-12-24T0355Z-intel: content verdict flagged no security vocabulary because the feed is general IT news; scoped as general-news.

## hn-incident-notices — Hacker News incident titles (hnrss.org) [standard/candidate, new, lookback 168 h, rss, rel D]
url https://news.ycombinator.com/newest · feed https://hnrss.org/newest?q=%22security+incident%22+OR+breach+OR+hacked+OR+compromised+OR+backdoor&points=20&search_attrs=title&count=30
probe: new, 16 unseen in-window item(s), 1 already cited
  - 2026-12-27 Popular Torrent Site EZTV Hacked, TV Shows Replaced with Windows Malware <https://torrentfreak.com/popular-torrent-site-eztv-hacked-tv-shows-replaced-with-windows-malware/>
  - 2026-12-26 Global Blackboard service outage due to security incident <https://status.blackboard.com/incidents/c35ypdd8l8zq>
  - 2026-12-26 We are investigating a security incident affecting the Gem platform <https://status.gem.com>
  - 2026-12-26 Ask HN: Why are phone networks not compromised yet? <https://news.ycombinator.com/item?id=51061126>
  - 2026-12-26 London's facial recognition cameras blur the lines between security and privacy <https://www.cnn.com/2026/12/24/europe/london-facial-recognition-cameras-surveillance-intl-gbr>
  - 2026-12-25 Recreation of the EIM-1 wedding alignment incident <https://heartofthelake.art/>
  - 2026-12-25 Found a backdoor on my NixOS laptop <https://discourse.nixos.org/t/found-a-backdoor-on-my-nixos-laptop-disguised-as-a-nix-update-service/80793>
  - 2026-12-25 KFC Japan breach exposes up to 17.45M app accounts <https://japan.kfc.co.jp/news_release/8208>
  - 2026-12-25 Zerotier Data Security Incident <https://status.zerotier.com/posts/details/PEAUZTB> [covered? zerotier → 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be (publisher cited, older than its last update)]
  - 2026-12-24 Backdoor in upstream anacron since Dec 2025 <https://www.openwall.com/lists/oss-security/2026/12/24/12>
  - 2026-12-23 Tell HN: You can't use Claude to improve your SaaS security <https://news.ycombinator.com/item?id=51028412>
  - 2026-12-23 No human or AI has collected our security bounty yet <https://blog.okturtles.org/2026/12/chelonia-bounty/>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items hn-incident-notices`
notes … own incident notices within the hour or two (ZeroTier 2026-12-25T02:49Z, 66 minutes before the fire that missed it, anacron 2026-12-24T19:48Z). About one matching title a day, many of them off topic.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour story the neighbour public-sector list below lacks (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
222 article(s) an earlier fire's agents already saw are left out.
2026-12-27 13:27Z | Le Temps | letemps.ch | fr | En vidéo – La BCE conseille de garder du cash chez soi, face à l’explosion des cyberattaques contre les banques
2026-12-27 07:54Z | 24 Heures | 24heures.ch | fr | Avec les cyberattaques, faut-il garder du cash à la maison? → https://www.24heures.ch/cyberattaques-faut-il-garder-du-cash-a-la-maison-956505240429
2026-12-24 20:12Z | Radio LFM | lfm.ch | fr | McDrogerie et Benu.ch victimes d'une fuite de données → https://www.lfm.ch/actualite/suisse/mcdrogerie-et-benu-ch-victimes-dune-fuite-de-donnees/
2026-12-24 16:01Z | blue News | bluewin.ch | it | Violazione dati del sito RailAway, coinvolti circa 31'000 clienti [covered? railaway → 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner (older than its last update)]
2026-12-24 12:21Z | Blick | blick.ch | fr | France: Le ministère de l’Intérieur victime d'une cyberattaque (not among the 312 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-24 06:14Z | Corriere del Ticino | cdt.ch | it | «Dopo un attacco yemenita brucia un impianto di gas in Arabia Saudita»
2026-12-23 18:31Z | Nau.ch | nau.ch | de | Datendiebstahl bei der Sanatorium Kilchberg AG → https://www.nau.ch/news/schweiz/datendiebstahl-bei-der-sanatorium-kilchberg-ag-67218953
2026-12-23 13:03Z | blue News | bluewin.ch | it | Hacker contro Visilab: rubati dati clienti, in alcuni casi sanitari
2026-12-23 12:56Z | Corriere del Ticino | cdt.ch | it | Hacker contro Visilab: rubati i dati, in alcuni casi anche sanitari, dei clienti
2026-12-23 10:59Z | BärnerBär | baernerbaer.ch | de | Die Bergbahnen Zermatt sind gehackt worden
2026-12-23 09:14Z | Luzerner Zeitung | luzernerzeitung.ch | de | Axpo meldet Datendiebstahl nach Cyberangriff
2026-12-22 18:11Z | Tages-Anzeiger | tagesanzeiger.ch | de | IT-Panne legt Genfer Unispital lahm: «Wir arbeiten mit Stift und Papier»
2026-12-22 16:01Z | blue News | bluewin.ch | it | Anche Vaudoise colpita dagli hacker con l’intelligenza artificiale, rubati dati personali
2026-12-22 14:52Z | Corriere del Ticino | cdt.ch | it | Gli hacker colpiscono anche Ikea, rubati i dati di 723 mila clienti svizzeri
2026-12-21 11:52Z | Leman bleu | lemanbleu.ch | fr | Galaxus: fuite de données moins importante qu'initialement estimée
2026-12-20 17:38Z | Bilanz | bilanz.ch | de | Cyber-Alarm in der Schweiz – niemand ist mehr sicher!
2026-12-27 14:14Z | VOL.AT | vol.at | de | Hackerangriff auf Cloud-Anbieter: FPÖ-Newsletter-Adressen könnten betroffen sein
2026-12-27 13:57Z | Kleine Zeitung | kleinezeitung.at | de | FPÖ-Newsletter von Hackerangriff betroffen: Warnung für Abonnenten → https://www.kleinezeitung.at/artikel/41578790/fpoe-newsletter-von-hackerangriff-betroffen
2026-12-27 13:42Z | 5 Minuten | 5min.at | de | Hackerangriff auf Cloud-Dienst: Was das für FPÖ-Newsletter-Leser heißt → https://www.5min.at/oesterreich/5202612271442/hackerangriff-auf-cloud-dienst-was-das-fuer-fpoe-newsletter-leser-heisst/
2026-12-27 13:41Z | ORF | orf.at | de | FPÖ indirekt Opfer von Hackerangriff → https://orf.at/stories/3452142/
2026-12-27 13:32Z | Kronen Zeitung | krone.at | de | Behörden verständigt - FPÖ warnt nach Hackerangriff Newsletter-Abonnenten → https://www.krone.at/4426615
2026-12-27 13:09Z | 24 heures au benin | 24haubenin.info | fr | La BOAD confirme un incident de type rançongiciel et une fuite de données → https://www.24haubenin.info/?La-BOAD-confirme-un-incident-de-type-rancongiciel-et-une-fuite-de-donnees
2026-12-27 12:51Z | RaiNews | rainews.it | it | Attacco hacker a Nexi, allarme pagamenti digitali. Come evitare le truffe
2026-12-27 12:43Z | French Breaches | frenchbreaches.com | fr | Sephora : une fuite de données touche des clients français → https://frenchbreaches.com/alertes/sephora-cyberattaque-fuite-donnees-clients-francais-my5uczv7yj8g6026i9a
2026-12-27 12:43Z | i24NEWS | i24news.tv | fr | Cryptomonnaies : Coinbase victime d'un piratage, plus de 80 millions de dollars auraient été dérobés
2026-12-27 12:07Z | Alliancy | alliancy.fr | fr | Webinaire | Reprendre en main la menace DDoS à l'ère de l'IA
2026-12-27 11:43Z | AD HOC NEWS | ad-hoc-news.de | de | Malaysia: Cyberwarnstufe Waspada gilt seit dem 24. Dezember
2026-12-27 11:42Z | Il Messaggero | ilmessaggero.it | it | Nexi, attacco hacker: rubati dati delle carte e codici di sicurezza. Ecco quali
2026-12-27 11:28Z | Demócrata | democrata.es | it | Un cyberattacco tramite un fornitore esterno mette in allerta ADT, la società di allarmi: quali dati sono a rischio → https://www.democrata.es/it/attualita/un-cyberattacco-tramite-un-fornitore-esterno-mette-in-allerta-adt-la-societa-di-allarmi-quali-dati-sono-a-rischio/
2026-12-27 11:03Z | Clubic.com | clubic.com | fr | Le site de torrents EZTV a été piraté et ses liens de séries TV mènent à un malware pour Windows → https://www.clubic.com/actualite-645838-eztv-pirate-torrents-series-malware-windows.html
2026-12-27 10:37Z | Linformatique.org | linformatique.org | fr | Le cabinet d’avocat de Sarkozy et Durov subit une cyberattaque → https://www.linformatique.org/cabinet-avocat-sarkozy-durov-cyberattaque/
2026-12-27 10:10Z | OrcaRouter | orcarouter.ai | de | Orlando Health Artex Cyberangriff: Was die Unterlagen sagen
2026-12-27 10:10Z | TecnoAndroid | tecnoandroid.it | it | W3C, furto di dati: rubati email, password e codice sorgente → https://www.tecnoandroid.it/news/w3c-furto-di-dati-rubati-email-password-e-codice-sorgente-2040335/
2026-12-27 09:56Z | Financial Afrik | financialafrik.com | fr | BOAD : la Banque confirme une cyberattaque par rançongiciel → https://www.financialafrik.com/2026/12/27/boad-cyberattaque-rancongiciel-divulgation-donnees/
2026-12-27 09:38Z | QuiFinanza | quifinanza.it | it | Attacco informatico a Nexi, rubati dati delle carte: cosa devono fare gli utenti → https://quifinanza.it/attualita/attacco-hacker-nexi/1029363/
2026-12-27 09:24Z | Vietnam.vn | vietnam.vn | de | Eine Reihe schwerwiegender Cyberangriffe in Indien und Neuseeland. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-27 09:21Z | Vietnam.vn | vietnam.vn | fr | Une série de cyberattaques graves en Inde et en Nouvelle-Zélande. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-27 08:27Z | KarloBag.eu | karlobag.eu | de | Electrolux-Datenleck: 18.000 Kunden möglicherweise betroffen
2026-12-27 08:27Z | Notebookcheck | notebookcheck.com | de | HelloFresh-Datenleck nach KI-Angriff: Was Kunden jetzt tun sollten → https://www.notebookcheck.com/HelloFresh-Datenleck-nach-KI-Angriff-Was-Kunden-jetzt-tun-sollten.1489215.0.html
2026-12-27 08:09Z | Avi-Go | avi-go.com | de | Kein bekannter Hackerangriff auf die Flugsteuerung eines Verkehrsflugzeugs; FAA-Vorgaben schotten Passagiernetze ab, während GPS-Spoofing als dokumentierte Bedrohung aufkommt (not among the 93 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-27 07:47Z | RTBF | rtbf.be | fr | Cyberattaques : garder de l’argent liquide chez soi, oui mais combien ? Et avec quels risques
2026-12-27 07:45Z | LeccoToday | leccotoday.it | it | Attacco a Nexi, rubati i dati delle carte: cosa fare
2026-12-27 07:34Z | Cyberattaque.org | cyberattaque.org | fr | HelloFresh confirme une cyberattaque : 12 millions de données revendiquées → https://www.cyberattaque.org/hellofresh-confirme-une-cyberattaque-12-millions-de-donnees-revendiquee/
2026-12-27 07:18Z | PRP Channel | prpchannel.com | it | Elite Semiconductor conferma fuga dati dopo cyberattacco HYBRID THREAT → https://www.prpchannel.com/elite-semiconductor-fuga-dati-cyberattacco/
2026-12-27 07:08Z | MarketScreener Italia | it.marketscreener.com | it | Electrolux: l'attacco informatico ai negozi online australiani potrebbe riguardare 18.000 clienti

## Neighbour public-sector sweep (run by the planner: Google News DE, AT, FR, IT editions, the window only)
Incident headlines naming a municipality, a regional government, a university, a hospital or a public-sector IT supplier in a neighbour country, newest first. Such a victim shows a pattern the constituency shares (a supplier serving many authorities, a university portal), so weigh each against PD-11 before you drill it, and claim it first. A line marked `[covered? …]` names an in-window entry.
143 article(s) an earlier fire's agents already saw are left out.
11 headline(s) naming no cyber incident in the title, or from a home-country outlet the press sweep above lists, are left out.
2026-12-27 12:20Z | Vietnam.vn | vietnam.vn | IT | Il fallito attacco a Pokrovsk provocò la morte e il ferimento di 350 soldati.
2026-12-27 10:48Z | Le Vif | levif.be | FR | Le blocus des étudiants perturbé après une cyberattaque: cette université belge n'exclut pas un report des examens
2026-12-27 10:25Z | Vietnam.vn | vietnam.vn | IT | Il numero di agenti di attacco informatico basati sull'intelligenza artificiale ha raggiunto quota 8.000. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-27 10:10Z | OrcaRouter | orcarouter.ai | FR | Cyberattaque d'Orlando Health Artex : ce que disent les documents
2026-12-27 10:10Z | OrcaRouter | orcarouter.ai | IT | Attacco informatico a Orlando Health Artex: cosa dicono i documenti
2026-12-27 09:41Z | Var Actu | varactu.fr | FR | Cartes d’identité, données personnelles : la mairie de La Ciotat victime d’une cyberattaque → https://www.varactu.fr/cartes-didentite-donnees-personnelles-la-mairie-de-la-ciotat-victime-dune-cyberattaque-a-noel/
2026-12-27 07:00Z | 7sur7.be | 7sur7.be | FR | Cyberattaque contre Blackboard: l’UAntwerpen remet les enregistrements de cours en ligne → https://www.7sur7.be/belgique/cyberattaque-contre-blackboard-luantwerpen-remet-les-enregistrements-de-cours-en-ligne~a5e7cba8/
2026-12-27 05:00Z | Sumikai | sumikai.com | DE | Cyberangriff gefährdet persönliche Daten von Hunderttausenden Menschen in Japan → https://sumikai.com/nachrichten-aus-japan/cyberangriff-gefaehrdet-persoenliche-daten-von-hunderttausenden-menschen-in-japan-385355/
2026-12-26 13:05Z | BresciaToday | bresciatoday.it | IT | A2A, sito e app inaccessibili: tentato attacco informatico
2026-12-26 12:54Z | Sudinfo | sudinfo.be | FR | Nouvelle cyberattaque qui touche les étudiants belges en plein blocus : le début des examens pourrait être reporté pour certains universitaires ! → https://www.sudinfo.be/id1245412/article/2026-12-26/nouvelle-cyberattaque-qui-touche-les-etudiants-belges-en-plein-blocus-le-debut
2026-12-26 12:37Z | 7sur7.be | 7sur7.be | FR | Blackboard, plateforme utilisée par de nombreuses universités et Hautes écoles, visée par une cyberattaque → https://www.7sur7.be/belgique/blackboard-plateforme-utilisee-par-de-nombreuses-universites-et-hautes-ecoles-visee-par-une-cyberattaque~a5254480/
2026-12-26 12:15Z | Clubic.com | clubic.com | FR | Le stationnement résidentiel de Lyon a subi une cyberattaque qui a compromis des données personnelles, mais aucune donnée bancaire → https://www.clubic.com/actualite-645811-lyon-stationnement-residentiel-cyberattaque-prestataire-mot-de-passe.html
2026-12-26 11:21Z | French Breaches | frenchbreaches.com | FR | La Banque centrale du Luxembourg victime d’une cyberattaque chez un prestataire, des données clients exposées → https://frenchbreaches.com/blog/banque-centrale-luxembourg-cyberattaque-fuite-donnees-clients
2026-12-26 10:38Z | French Breaches | frenchbreaches.com | FR | Gravelines piratée : huit services municipaux victimes → https://frenchbreaches.com/alertes/gravelines-cyberattaque-piratage-fuite-donnees-billetterie-my4agbth7d5kur1a7oc
2026-12-26 10:13Z | La Provence | laprovence.com | FR | Le site de la mairie de La Ciotat victime d'une cyberattaque ce 25 décembre, 6 millions de données impactées → https://www.laprovence.com/article/societe/165443721483714/le-site-de-la-mairie-de-la-ciotat-cyberattaque-ce-25-decembre-6-millions-de-donnees-seraient-impactees
2026-12-26 09:32Z | Cyber Security 360 | cybersecurity360.it | IT | Attacco informatico a Nexi: perché il furto dei CVV è rilevante → https://www.cybersecurity360.it/nuove-minacce/attacco-informatico-a-nexi-perche-il-furto-dei-cvv-e-rilevante/
2026-12-26 09:00Z | Lyon Mag | lyonmag.com | FR | Lyon : cyberattaque contre le service de stationnement de la Ville, des données personnelles volées → https://www.lyonmag.com/article/155644/lyon-cyberattaque-contre-service-stationnement-ville-donnees-personnelles-volees
2026-12-26 07:23Z | Cyberattaque.org | cyberattaque.org | FR | La Ciotat : des cartes d’identité exposées après une cyberattaque → https://www.cyberattaque.org/cyberattaque-a-la-ciotat-des-cartes-didentite-et-les-donnees-des-habitants-exposees/
2026-12-26 05:21Z | Vietnam.vn | vietnam.vn | IT | Il sistema è stato attaccato da malware e l'ospedale Nguyen Tri Phuong ha emesso 3 notifiche.
2026-12-25 14:00Z | SWR | swr.de | DE | Cyberangriff auf Hochschulservicezentrum, das andere zu IT-Sicherheit und Datenschutz berät

# Victim channels behind covered incidents — 1 changed of 23 watched (0 seeded, 5 unreadable, 17 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://status.ivanticloud.com/incidents/7s1snlgcr914
entries 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · +14/−5 lines since 2026-12-27T0355Z-intel (2026-12-27)
  + <meta name="issued" content="1798381122">
  + <form id="subscribe-form-email" action="/subscriptions/new-email" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="8ZwtL5xL9YbqmrhZSXOpa--kHQ3szgCfAu5riQp-vLfX
  + <form id="subscribe-form-sms" action="/subscriptions/new-sms" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="-mF4pq_cy-d3PfTw6Mo81p5xP1TpXW1IdG-Fn8EPAlDcEZVU
  + <form id="subscribe-form-webhook" action="/subscriptions/webhook.json" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="0u0zzwvKSTFWSogSoCF5MhIx8MtPkn3vwHuUas_
  + Posted <span class="ago" data-datetime-unix="1798374200000"></span>Dec <var data-var='date'>27</var>, <var data-var='year'>2026</var> - <var data-var='time'>12:23</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798369788000"></span>Dec <var data-var='date'>27</var>, <var data-var='year'>2026</var> - <var data-var='time'>11:09</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798366224000"></span>Dec <var data-var='date'>27</var>, <var data-var='year'>2026</var> - <var data-var='time'>10:10</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798362453000"></span>Dec <var data-var='date'>27</var>, <var data-var='year'>2026</var> - <var data-var='time'>09:07</var> UTC
  + … 6 more added lines (read the cached page)

Unreadable this fire (open one by hand only when its incident is still developing): https://api.adoptium.net/v3/info/available_releases (fetch_source: all transports failed for https://api.adoptium.net/v3/info/available_releases: direct=(direct HTTP 200, 428 B); trafilatura=(no readable body); ji); https://pksoftech.ch/de/newsreader/Information-zum-Cyberangriff-auf-die-PKSoftechAG (396 characters); https://ww2.sig-ge.ch/vol-donnees (fetch_source: all transports failed for https://ww2.sig-ge.ch/vol-donnees: direct=(<urlopen error [Errno 104] Connection reset by peer>); trafilatura=(no readab); https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php (fetch_source: all transports failed for https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php: direct=(<urlopen error [Errno 104] Conn); https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/ (fetch_source: all transports failed for https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/: direct=(d)

Home-region incident entries that moved in the last days and cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions (dbmilch tsm database intrusion; primary www.tsmsolutions.ch)
- 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner (railaway webshop data theft; primary www.swissinfo.ch)

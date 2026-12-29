# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, and which outages hit its public bodies or critical services, as your slice's authority and regional press records report them? The planner's home-country press sweep closing `slice.S4.md` is S4's alone: leave its headlines to S4, use `news-search` in DE/FR/IT only for a named lead or a term your own records raise, and claim a story before you drill it. Which dated events of the coming weeks change the home region's threat (a vote, a summit, an international council, in Switzerland the WEF each January), and did an authority publish a threat advisory for one? The advisory is the item, never the event alone, and an event the threat model lacks goes back as a `threat-model` line (the definition's § Your slice). What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

## Threat model tasks
The organization's own questions for this domain, asked before anything else. Your sweep answers most of them: match what you read against them, then run one or two targeted searches for each that is still open. An item that answers one names it (`requirements: [<id>]`) and still stands on its own facts. A finding too thin for an item goes into your ledger notes as a lead, title and URL. A question asked for the first time may look back 30 days, and what lies before the window is a lead and no item. Every question leaves its id in your findings file: in an item's `requirements`, in the note of its lead, or as `<id>: nothing found, searched <what>`. One you did not get to is `<id>: not searched, <why>`. A question without a trace counts as printed, not as asked, and the next fire carries it again.
- **EVT-2027-wef-davos** (medium, until 2027-01-22, last asked 2026-12-28, look back to it): World Economic Forum Annual Meeting 2027 in Davos-Klosters: what did an authority, a researcher or a victim publish about threats around it? Test: (1) Hacktivists overload Swiss authority, transport or tourism websites around the meeting. (2) Fraudulent messages imitate registration, accommodation or travel arrangements for the meeting.

# Slice S2 — 36 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 8 unseen in-window item(s)
  - 2026-12-28 Geheimdienstreform ist „Träume für autoritäre Regierungen“: Klagen angekündigt <https://www.heise.de/news/Geheimdienstreform-ist-Traum-fuer-autoritaere-Regierungen-Klagen-angekuendigt-11572792.html>
  - 2026-12-28 Datenleck beim 40C3: Mailinglisten-Archive veröffentlicht <https://www.heise.de/news/Datenleck-beim-40C3-Mailinglisten-Archive-veroeffentlicht-11572768.html>
  - 2026-12-28 Root-Zugriff auf Starlink: Hacker knacken Satellitenschüssel <https://www.heise.de/news/40C3-Erfolgreicher-Root-Zugriff-auf-Starlink-Nutzerterminal-demonstriert-11572662.html>
  - 2026-12-28 Google: Maßnahmen sollen Gemini-Modelle am Knacken von Verschlüsselung hindern <https://www.heise.de/news/Google-Massnahmen-sollen-Gemini-Modelle-am-Knacken-von-Verschluesselung-hindern-11572674.html>
  - 2026-12-28 Unbefugter Zugriff auf Mistral-Sandboxes: API-Schlüssel in Gefahr <https://www.heise.de/news/Mistral-bestaetigt-Cyberangriff-auf-isolierte-Cloud-Umgebungen-von-Vibe-11572604.html>
  - 2026-12-28 40C3: Unsichere eID-Wallets, Router-Bugs und DSGVO-Aushöhlung <https://www.heise.de/news/40C3-Unsichere-eID-Wallets-Router-Bugs-und-DSGVO-Aushoehlung-11572385.html>
  - 2026-12-28 40C3: Warum ein geknackter Bahnfunk noch keinen Zug steuert <https://www.heise.de/news/40C3-Warum-ein-geknackter-Bahnfunk-noch-keinen-Zug-steuert-11572289.html>
  - 2026-12-28 40C3: Forscher zeigt Weitergabe und Diebstahl von Identitäten bei d-you <https://www.heise.de/news/40C3-Forscher-zeigt-Weitergabe-und-Diebstahl-von-Identitaeten-bei-d-you-11572305.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Museumsreif? Der rote Korrekturstift <https://www.inside-it.ch/museumsreif-der-rote-korrekturstift-20261221>
notes …-12-18 platform review: `extract <article>` returns the full article (v4.144 appends the __NEXT_DATA__ text the paywall view cuts). Do not use `url --direct`: it prints thousands of characters of CSS.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.bacs.admin.ch/de/medienmitteilungen --prefix https://www.bacs.admin.ch/de/nsb?id=`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 26 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 5 unseen in-window item(s)
  - 2026-12-28 Papercut-SMTP: disponibile PoC per lo sfruttamento della CVE-2026-160657 <https://www.acn.gov.it/portale/w/papercut-smtp-disponibile-poc-per-lo-sfruttamento-della-cve-2026-160657> [covered? papercut → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, dated after its last update); papercut → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
  - 2026-12-28 Rilevate vulnerabilità in PostgreSQL <https://www.acn.gov.it/portale/w/rilevate-vulnerabilita-in-postgresql-1>
  - 2026-12-28 Operational Summary - novembre 2026 <https://www.acn.gov.it/portale/w/operational-summary-novembre-2026>
  - 2026-12-28 Risolte vulnerabilità in strongSwan <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-strongswan>
  - 2026-12-28 Aggiornamenti di sicurezza per prodotti MongoDB <https://www.acn.gov.it/portale/w/aggiornamenti-di-sicurezza-per-prodotti-mongodb-10> [covered? mongodb → 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password (publisher not cited, dated after its last update)]
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 26 h, webfetch, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 11 unseen in-window item(s)
  - 2026-12-29 Mr.Bricolage : les habitudes d’achat de ses clients exposées lors d’une cyberattaque <https://www.cyberattaque.org/mr-bricolage-les-habitudes-dachat-de-ses-clients-exposees-lors-dune-cyberattaque/>
  - 2026-12-28 Cyberattaque : Sephora confirme une fuite de données concernant ses clients français <https://www.cyberattaque.org/cyberattaque-sephora-confirme-une-fuite-de-donnees-concernant-ses-clients-francais/>
  - 2026-12-28 Magnolia.fr confirme une cyberattaque : des dossiers d’assurance de prêts immobiliers compromis <https://www.cyberattaque.org/magnolia-fr-confirme-une-cyberattaque-des-dossiers-dassurance-de-prets-immobiliers-compromis/>
  - 2026-12-28 Le cadastre français de nouveau piraté : Bercy confirme un vol de données <https://www.cyberattaque.org/le-cadastre-francais-de-nouveau-pirate-bercy-confirme-un-vol-de-donnees/>
  - 2026-12-28 Le quotidien suisse Le Temps confirme une cyberattaque <https://www.cyberattaque.org/le-quotidien-suisse-le-temps-confirme-une-cyberattaque/>
  - 2026-12-28 Halo2Shell : une faille critique contraint Halo à couper sa plateforme <https://www.cyberattaque.org/halo2shell-une-faille-critique-contraint-halo-a-couper-sa-plateforme/>
  - 2026-12-28 Suisse : la ville de Lausanne visée par une revendication de cyberattaque <https://www.cyberattaque.org/suisse-la-ville-de-lausanne-visee-par-une-revendication-de-cyberattaque/>
  - 2026-12-28 Le prestataire informatique XEFI dans le viseur d’un nouveau groupe de hackers <https://www.cyberattaque.org/le-prestataire-informatique-xefi-dans-le-viseur-dun-nouveau-groupe-de-hackers/>
  - 2026-12-28 Dataiku : l’IA française confrontée à une nouvelle cyberattaque <https://www.cyberattaque.org/dataiku-lia-francaise-confrontee-a-une-nouvelle-cyberattaque/>
  - 2026-12-28 Pexip : une faille critique dans un logiciel de visioconférence utilisé par des banques et administrations françaises <https://www.cyberattaque.org/pexip-faille-critique-cve-2026-138599/> [covered? CVE-2026-138599 → 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws (publisher not cited, dated after its last update)]
  - 2026-12-28 Twimmo : 1,2 million de données immobilières en fuite <https://www.cyberattaque.org/twimmo-12-million-de-donnees-immobilieres-en-fuite/>
notes … of 2026-12-12 and 2026-12-13, French incident news, current and on topic. | 2026-12-18 2026-12-18: WebFetch of the feed works (10 items of 2026-12-17); in-container transports reset, recipe unchanged

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-28 Pourquoi les chatbots IA sont de mauvais conseillers médicaux <https://dcod.ch/2026/12/28/chatbots-ia-conseillers-medicaux/>
  - 2026-12-28 Ce que le Cyber Resilience Act impose aux fabricants en 2027 <https://dcod.ch/2026/12/28/cyber-resilience-act-obligations-fabricants/>
  - 2026-12-28 Failles & zero-day : 12 vulnérabilités critiques du 28 décembre 2026 (dont ServiceNow AI Platform) <https://dcod.ch/2026/12/28/failles-zero-day-28-decembre-2026/> [covered? servicenow ai platform → 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-28 L’Expresso cyber du 28 décembre 2026 <https://dcod.ch/2026/12/28/expresso-28-decembre-2026/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 26 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-28 XEFI visé par le groupe de hackers WASP, qui menace de publier des données <https://www.lemondeinformatique.fr/cybersecurite-conformite/xefi-vise-par-le-groupe-de-hackers-wasp-qui-menace-de-publier-des-donnees>
  - 2026-12-28 PaperCut NG et MF : des attaques assistées par IA exploitent plusieurs failles <https://www.lemondeinformatique.fr/cybersecurite-conformite/papercut-ng-et-mf-des-attaques-assistees-par-ia-exploitent-plusieurs-failles> [covered? papercut ng → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, dated after its last update); papercut ng → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
  - 2026-12-28 WhatsApp renforce son chiffrement avec une protection contre les futures attaques quantiques <https://www.lemondeinformatique.fr/cybersecurite-conformite/whatsapp-renforce-son-chiffrement-avec-une-protection-contre-les-futures-attaques-quantiques>
  - 2026-12-28 Cyberattaques de Noël : les accès aux SI et les prestataires en première ligne <https://www.lemondeinformatique.fr/cybersecurite-conformite/cyberattaques-de-noel-les-acces-aux-si-et-les-prestataires-en-premiere-ligne>
  - 2026-12-28 Semi-conducteurs : Donald Trump s'apprête à renforcer les restrictions américaines sur les exportations de puces vers la Chine <https://www.lemondeinformatique.fr/cybersecurite-conformite/semi-conducteurs-donald-trump-s-apprete-a-renforcer-les-restrictions-americaines-sur-les-exportations-de-puces-vers-la-chine>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-28T13:40Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-28 Guest passport details stolen in cyberattack Utrecht-based Bastion Hotels chain <https://nltimes.nl/2026/12/28/guest-passport-details-stolen-cyberattack-utrecht-based-bastion-hotels-chain>
  - 2026-12-28 Duindorp and Scheveningen build massive beach bonfires ahead of New Year's Eve <https://nltimes.nl/2026/12/28/duindorp-scheveningen-build-massive-beach-bonfires-ahead-new-years-eve>
  - 2026-12-28 Police seize 400 kilos of illegal fireworks at Nuenen factory, arrest Vught man <https://nltimes.nl/2026/12/28/police-seize-400-kilos-illegal-fireworks-nuenen-factory-arrest-vught-man>
  - 2026-12-28 Canned vegetables and fruit juice may become more expensive due to water tax <https://nltimes.nl/2026/12/28/canned-vegetables-fruit-juice-may-become-expensive-due-water-tax>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## oneconsult-ch — OneConsult [standard/active, new, lookback 26 h, rss, rel B]
url https://www.oneconsult.com/en/blog/ · feed https://www.oneconsult.com/en/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 DFIR, Simple: The Break-Glass Card for the First Hours <https://www.oneconsult.com/en/blog/incident-response/dfir-simple-break-glass-card/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## senthorus-ch — Senthorus SOC Research Blog [standard/candidate, new, lookback 26 h, rss, rel C]
url https://blog.senthorus.ch · feed https://blog.senthorus.ch/index.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Cybersecurity Week in Review: December 14–20, 2026 <https://blog.senthorus.ch/posts/weekly_reviews/28_12_2026/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## zataz — ZATAZ.COM [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-28 Avantages Jeunes : 1,8 million de fiches revendiquées <https://www.zataz.com/avantages-jeunes-18-million-de-fiches-revendiquees/>
  - 2026-12-28 Wasp : un nouveau groupe de rançonneurs entre en scène <https://www.zataz.com/wasp-un-nouveau-groupe-de-ranconneurs-entre-en-scene/>
  - 2026-12-28 Coinbase piraté, 45 millions de données à vendre <https://www.zataz.com/coinbase-pirate-45-millions-de-donnees-a-vendre/>
  - 2026-12-28 Cyberattaque : les aéroports de la Côte d’Azur touchés <https://www.zataz.com/cyberattaque-les-aeroports-de-la-cote-dazur-touches/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 7 unseen in-window item(s)
  - 2026-12-28 Starlink-Terminals gehackt: Wiener Studenten kassieren 100.000 US-Dollar Prämie <https://www.golem.de/news/starlink-terminals-gehackt-wiener-studenten-kassieren-100-000-us-dollar-praemie-2612-216783.html>
  - 2026-12-28 6G-Technik ISAC: Der Mobilfunkmast als Auge des Mordor <https://www.golem.de/news/6g-technik-isac-der-mobilfunkmast-als-auge-des-mordor-2612-216777.html>
  - 2026-12-28 Hintertür in Debian und Ubuntu: Google findet ein Jahr alte Lücke in Anacron <https://www.golem.de/news/hintertuer-in-debian-und-ubuntu-google-findet-ein-jahr-alte-luecke-in-anacron-2612-216772.html> [covered? debian → 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december (publisher not cited, dated after its last update); ubuntu → 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root (publisher not cited, dated after its last update)]
  - 2026-12-28 KI: Mistral erleidet Hackerangriff auf Sandboxes von Kunden <https://www.golem.de/news/ki-mistral-erleidet-hackerangriff-auf-sandboxes-von-kunden-2612-216771.html>
  - 2026-12-28 Hackerangriff: Coinbase verliert 80 Millionen Dollar in Kryptowährungen <https://www.golem.de/news/hackerangriff-coinbase-verliert-80-millionen-dollar-in-kryptowaehrungen-2612-216769.html>
  - 2026-12-28 Playstation 5: Sonys Pläne zum KI-Training mit Nutzerdaten erregen Kritik <https://www.golem.de/news/playstation-5-sonys-plaene-zum-ki-training-mit-nutzerdaten-erregen-kritik-2612-216766.html>
  - 2026-12-28 Windows, MacOS: Anthropic gibt zu, Trojaner in Claude Desktop eingebaut zu haben <https://www.golem.de/news/windows-macos-anthropic-gibt-zu-trojaner-in-claude-desktop-eingebaut-zu-haben-2612-216765.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## nzz-technologie — NZZ Technologie [standard/active, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 PODCAST «NZZ AKZENT» - KI-Boom in der Schweiz: Das hat Anthropic in Zürich vor <https://www.nzz.ch/podcast/akzent/ki-boom-in-der-schweiz-das-hat-anthropic-in-zuerich-vor-ld.10100470>
notes …e, dated and current checks. | 2026-12-24 (2026-12-24T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-11-25T0356Z-intel; sources.promotion_due)

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 10 unseen in-window item(s)
  - 2026-12-28 Claude Desktop cachait un module capable de scanner votre PC, Anthropic le retire <https://www.it-connect.fr/claude-desktop-umber-finch-module-cache/>
  - 2026-12-28 Vim : un simple fichier texte peut exécuter des commandes à votre insu (CVE-2026-160591) <https://www.it-connect.fr/vim-faille-cve-2026-160591-fichier-texte/>
  - 2026-12-28 Cyberattaque chez Mistral AI : le code et les secrets d’utilisateurs de Vibe potentiellement exposés <https://www.it-connect.fr/cyberattaque-mistral-ai-vibe/>
  - 2026-12-28 Proxmox Backup Server (PBS) : le guide complet pour sauvegarder Proxmox VE <https://www.it-connect.fr/tuto-proxmox-backup-server/> [covered? proxmox ve → 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw (publisher not cited, dated after its last update); proxmox ve → 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest (publisher not cited, dated after its last update)]
  - 2026-12-28 Microsoft Teams : vous pouvez enfin choisir les extensions de fichiers à bloquer <https://www.it-connect.fr/microsoft-teams-extensions-fichiers-bloquees/> [covered? microsoft teams → 2026-12-16/bacs-week-50-two-ceo-fraud-attempts-through-microsoft-teams (publisher not cited, dated after its last update)]
  - 2026-12-28 CachyOS Server Edition est disponible : des images prêtes à l’emploi pour Proxmox et le cloud <https://www.it-connect.fr/cachyos-server-edition-images-proxmox-cloud/> [covered? proxmox → 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw (publisher not cited, dated after its last update); proxmox → 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest (publisher not cited, dated after its last update)]
  - 2026-12-28 Adminer : cette faille critique permet d’exécuter du code depuis la page de connexion <https://www.it-connect.fr/faille-critique-adminer-6-3-4/> [covered? adminer → 2026-12-26/adminer-unauthenticated-remote-code-execution-through (publisher not cited, dated after its last update)]
  - 2026-12-28 Calendrier de l’Avent 2026 : le récap’ des 24 outils open source à découvrir <https://www.it-connect.fr/calendrier-avent-2026-24-outils-open-source/>
  - 2026-12-28 Home Assistant Installer : l’outil officiel pour créer votre serveur domotique <https://www.it-connect.fr/home-assistant-installer-application-officielle/>
  - 2026-12-28 authentik (CVE-2026-160086) : des exploits circulent, avez-vous installé le correctif de novembre ? <https://www.it-connect.fr/faille-authentik-cve-2026-160086/> [covered? CVE-2026-160086 → 2026-12-26/cve-2026-160086-and-cve-2026-160087-authentik-authentication (publisher not cited, dated after its last update)]
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 7 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-28 Une cyberattaque touche la Ville de Lausanne, le site du journal Le Temps aussi visé <https://www.rts.ch/info/regions/vaud/2026/article/lausanne-et-le-temps-vises-par-une-cyberattaque-29460689.html?rts_source=rss_t>
  - 2026-12-28 Les HUG lancent un appel aux dons de sang face à la baisse de fin d'année <https://www.rts.ch/info/regions/geneve/2026/article/hug-appel-aux-dons-de-sang-face-a-la-baisse-de-fin-d-annee-29454604.html?rts_source=rss_t>
  - 2026-12-28 La Liberté, La Gruyère et La Broye Hebdo fusionnent leurs rédactions dès le 1er janvier <https://www.rts.ch/info/regions/fribourg/2026/article/la-liberte-la-gruyere-et-la-broye-hebdo-fusionnent-leurs-redactions-29460578.html?rts_source=rss_t>
  - 2026-12-28 De la publicité pour une organisation anti-avortement distribuée à la maternité de Bienne <https://www.rts.ch/info/regions/berne/2026/article/bienne-de-la-publicite-anti-avortement-a-la-maternite-29460454.html?rts_source=rss_t>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 4 unseen in-window item(s)
  - 2026-12-28 So hat sich der Geldcast seit 2020 entwickelt <https://www.swissinfo.ch/ger/various/so-hat-sich-der-geldcast-seit-2020-entwickelt/92604039?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-28 Studie belegt Nutzen von Therapien mit psychedelischen Substanzen <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/studie-belegt-nutzen-von-therapien-mit-psychedelischen-substanzen/92581837?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-28 Was das Internationale Genf 2027 erwartet <https://www.swissinfo.ch/ger/internationales-genf/was-das-internationale-genf-2027-erwartet/92579195?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items swissinfo-ger`
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 137 unseen in-window item(s) · the 5 with a security word in the title lead, newest first within each group
  - 2026-12-28 "Le Temps" Opfer eines Cyberangriffs auf ihre Website <https://www.cash.ch/news/le-temps-opfer-eines-cyberangriffs-auf-ihre-website-995227>
  - 2026-12-28 Springer Nature fährt Systeme nach möglichem Cyberangriff herunter <https://www.cash.ch/news/springer-nature-fahrt-systeme-nach-moglichem-cyberangriff-herunter-995103>
  - 2026-12-28 Finma-Präsidentin warnt vor wachsenden Cyberrisiken durch KI <https://www.cash.ch/news/top-news/finma-prasidentin-warnt-vor-wachsenden-cyberrisiken-durch-ki-995061>
  - 2026-12-28 Swisscom sieht sich mit einer Flut von Cyberangriffen konfrontiert <https://www.cash.ch/news/top-news/swisscom-sieht-sich-mit-einer-flut-von-cyberangriffen-konfrontiert-995030>
  - 2026-12-28 Datenleck bei Samsung nach Hackerangriff auf Zulieferer <https://www.cash.ch/news/top-news/datenleck-bei-samsung-nach-hackerangriff-auf-zulieferer-995017>
  - 2026-12-28 UN-Sicherheitsrat setzt Sondersitzung zu Kuba an <https://www.cash.ch/news/un-sicherheitsrat-setzt-sondersitzung-zu-kuba-an-995263>
  - 2026-12-28 Aktien New York Schluss: Etwas Unsicherheit im Techsektor <https://www.cash.ch/news/aktien-new-york-schluss-etwas-unsicherheit-im-techsektor-995262>
  - 2026-12-28 Kubas Präsident: USA wollen Kuba 'vernichten' <https://www.cash.ch/news/kubas-prasident-usa-wollen-kuba-vernichten-995260>
  - … 129 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen · recipe `sitemap https://www.bs.ch/medienmitteilungen --prefix https://www.bs.ch/medienmitteilungen/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Bildveröffentlichung zur Identifizierung einer verstorbenen Frau Justiz- und Sicherheitsdepartement Trotz intensiver Ermittlungen konnte eine am 7. Dezember 2026 aus dem Rhein geborgene Frau bisher ni <https://www.bs.ch/medienmitteilungen/jsd/2026-bildveroeffentlichung-zur-identifizierung-einer-verstorbenen-frau>
  -  Tiefbauamt entsorgt Weihnachtsbäume kostenlos Bau- und Verkehrsdepartement Das Bau- und Verkehrsdepartement holt bis Ende Januar 2027 Weihnachtsbäume, Tannäste und Adventskränze kostenlos mit der Kehr <https://www.bs.ch/medienmitteilungen/bvd/2026-tiefbauamt-entsorgt-weihnachtsbaeume-kostenlos>
notes …ct` per item (S2). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the listing's release links read as an undated sitemap (24 items).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 4 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Von Außengrenze bis Zahnklinik: das durchbuchstabierte Jahr 2026. Welche Begriffe haben die Brandenburger Politik geprägt? Was bleibt? Ein alphabetischer, nicht ganz vollständiger, aber erhellender Rü <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-2026-rueckblick-polit-abc.html>
  -  Rück- und Ausblick Brandenburger Landespolitik: Diese Fragen ergeben sich aus 2026 <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-rueckblick-bsw-spd-cdu-afd-ausblick-2027-fragen-neues-jahr.html>
  -  Demo in Berlin-Mitte Hunderte protestieren vor US-Botschaft gegen Angriff auf Kuba <https://www.rbb24.de/politik/beitrag/2026/12/berlin-us-botschaft-demonstration-gegen-angriff-kuba.html>
  -  Oberspreewald-Lausitz Lübbenaus Bürgermeister Helmut Wenzel überraschend gestorben <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-luebbenau-buergermeister-helmut-wenzel-gestorben.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 45 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-28 Land- en tuinbouworganisatie Inagro uit Roeselare meldt cyberincident <https://vrtnws.be/p.43pWjQYYv>
  - 2026-12-28 Vandalen saboteren lichtjeswandeling in Herentals: verlichting valt meermaals uit <https://vrtnws.be/p.KK8P1O4ka>
  - 2026-12-28 "Prikactie om regime weg te krijgen": 5 vragen over "volledig illegale" Amerikaanse aanval op Cuba <https://vrtnws.be/p.xZYeM8A7N>
  - 2026-12-28 Cinema Palace in Brussel ontruimd: oproep voor gaslek blijkt vals alarm <https://vrtnws.be/p.Yb5WO0A14>
  - 2026-12-28 Franse jongen van 17 omgekomen bij botsing met vrachtwagen op N8 in Alveringem <https://vrtnws.be/p.QAbMLxa49>
  - … 40 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 3 unseen in-window item(s)
  - 2026-12-28 Stadt Lausanne Opfer eines Cyberangriffs – Krisenstab einberufen <https://www.watson.ch/wirtschaft/schweiz/984206371-cyberangriffe-auf-die-schweiz-stadt-lausanne-betroffen>
  - 2026-12-28 Swisscom sieht sich mit einer Flut von Cyberangriffen konfrontiert <https://www.watson.ch/wirtschaft/digital/508524032-swisscom-sieht-sich-mit-einer-flut-von-cyberangriffen-konfrontiert>
  - 2026-12-28 Grosse watson-Umfrage: So verändert KI den Arbeitsalltag in der Schweiz <https://www.watson.ch/wirtschaft/schweiz/483183044-watson-umfrage-zeigt-so-viele-menschen-nutzen-ki-bei-der-arbeit>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-28 Mieter löscht Balkonbrand in Basel <https://onlinereports.ch/a/mieter-loescht-balkonbrand-in-basel>
  - 2026-12-28 Nach dem Spiel ist vor dem Spiel <https://onlinereports.ch/a/kolumne-alles-mit-scharf-nach-dem-spiel-ist-vor-dem-spiel>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 6 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Camorino Chiude un altro storico ristorante: «Momenti che rimarranno custoditi nei nostri cuori» <https://www.cdt.ch/news/ticino/chiude-un-altro-storico-ristorante-momenti-che-rimarranno-custoditi-nei-nostri-cuori-448212>
  -  Bellinzona «Mi preoccupa che non ci sia ancora una caserma all’altezza» <https://www.cdt.ch/news/ticino/mi-preoccupa-che-non-ci-sia-ancora-una-caserma-allaltezza-448166>
  -  Locarno La Città amplia l’area di svago nei propri territori sul Piano <https://www.cdt.ch/news/ticino/la-citta-amplia-larea-di-svago-nei-propri-territori-sul-piano-448167>
  -  La storia Il rispetto per il lutto e il dolore: la capacità di sorridere alla vita <https://www.cdt.ch/news/ticino/il-rispetto-per-il-lutto-e-il-dolore-la-capacita-di-sorridere-alla-vita-448176>
  -  Buone feste con... «Togli il bene più prezioso»: la procuratrice e il Natale <https://www.cdt.ch/news/ticino/togli-il-bene-piu-prezioso-la-procuratrice-e-il-natale-448318>
  -  L'anniversario Da due redattori in un Ticino diviso a un futuro ancora tutto da scrivere <https://www.cdt.ch/news/ticino/da-due-redattori-in-un-ticino-diviso-a-un-futuro-ancora-tutto-da-scrivere-448181>
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 146 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: failed — upstream HTTP 473
notes …18 platform review: kept. HTTP 473 on 2026-12-18 after a good read on 2026-12-17, a transient refusal, so the record stays a candidate. | 2026-12-20 S2 on the 12-20 fire: ag.ch answers HTTP 473 on every transport, the canton's own status for unavailability, and its notice says its applications are unavailable over the holidays. Not a fetch defect: re-probe from 2027-01-05 before changing anything.

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 49 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## asd-acsc-alerts — ASD's Australian Cyber Security Centre (cyber.gov.au), alerts and advisories [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.cyber.gov.au/alerts-and-advisories · recipe `extract https://www.cyber.gov.au/alerts-and-advisories`
notes … the Australian government-sector incidents of this fire (Tasmania, Attorney-General's Department) had no vector, so nothing published from it yet. | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-10-09T0255Z-intel; sources.promotion_due)

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 26 h, rss, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …set on the in-container transport, the intermittent drop recorded since 2026-10-31); an immediate --only re-probe answered, so no demotion and no recipe change. | 2026-12-28 2026-12-28T0355Z-intel: the feed recipe reset the direct connection twice and the reader pool is empty; items were read with WebFetch. Intermittent transport fault, not content death, so not demoted; re-probe at the next fire.

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 26 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

## edpb — European Data Protection Board [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.edpb.europa.eu/news/news_en · feed https://www.edpb.europa.eu/rss.xml
probe: failed — feed unreadable via both transports: direct=(https://www.edpb.europa.eu/rss.xml serves an HTML page, not a feed); jina=(reader proxy failed: key …d_WRtz: balance exhausted (HTTP 402); key …3M7yQg: balance exhausted (HTTP )
notes … the page header; `url https://www.edpb.europa.eu/news/news_en` returns the dated items. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-11-26). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## govcert-at — GovCERT Austria [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.govcert.gv.at/en/
notes …-tier source 'cert-at'. fetch_method corrected to webfetch. Not demoted: a content-model correction, not a transport failure. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## latele-ch — La Télé (latele.ch) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://latele.ch/articles
notes …Added 2026-12-12T0356Z-intel: carries Keystone-ATS dispatches and the canton of Neuchâtel's own statements (Neuchâtel shutdown 2026-12-09 and follow-ups); article pages read with extract, some headline URLs do not resolve through news-resolve. | 2026-12-13 general-news regional press: the listing has no security vocabulary by design, scope set to general-news (2026-12-13 health sweep)

## lupa-cz — Lupa.cz (Czech IT and security trade press) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://www.lupa.cz/aktuality/ · recipe `extract https://www.lupa.cz/aktuality/`
notes …ntry, since the DIA notice it replaced returns 404. Peer-government incident coverage for central Europe, Czech-language article pages read with extract. | 2026-12-13 general-news Czech IT trade press: the content check finds no security vocabulary on the listing, so the scope is general-news (2026-12-13 health sweep) | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract

## Home-country press sweep
The planner's incident-headline sweep of the home country's press closes `slice.S4.md` and is S4's alone: leave its headlines to S4. Use your own `news-search` for a named lead or a term your records raise, and claim a story before you drill it.

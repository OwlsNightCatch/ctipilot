# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, and which outages hit its public bodies or critical services, as your slice's authority and regional press records report them? The planner's home-country press sweep closing `slice.S4.md` is S4's alone: leave its headlines to S4, use `news-search` in DE/FR/IT only for a named lead or a term your own records raise, and claim a story before you drill it. Which dated events of the coming weeks change the home region's threat (a vote, a summit, an international council, in Switzerland the WEF each January), and did an authority publish a threat advisory for one? The advisory is the item, never the event alone, and an event the threat model lacks goes back as a `threat-model` line (the definition's § Your slice). What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

## Threat model tasks
The organization's own questions for this domain, asked before anything else. Your sweep answers most of them: match what you read against them, then run one or two targeted searches for each that is still open. An item that answers one names it (`requirements: [<id>]`) and still stands on its own facts. A finding too thin for an item goes into your ledger notes as a lead, title and URL. A question asked for the first time may look back 30 days, and what lies before the window is a lead and no item. Every question leaves its id in your findings file: in an item's `requirements`, in the note of its lead, or as `<id>: nothing found, searched <what>`. One you did not get to is `<id>: not searched, <why>`. A question without a trace counts as printed, not as asked, and the next fire carries it again.
- **EVT-2027-wef-davos** (medium, until 2027-01-22, last asked 2027-01-01, look back to it): World Economic Forum Annual Meeting 2027 in Davos-Klosters: what did an authority, a researcher or a victim publish about threats around it? Test: (1) Hacktivists overload Swiss authority, transport or tourism websites around the meeting. (2) Fraudulent messages imitate registration, accommodation or travel arrangements for the meeting.

# Slice S2 — 31 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 2 unseen in-window item(s)
  - 2027-01-01 Cyberangriff auf französische Ausweisbehörde <https://www.heise.de/news/Cyberangriff-auf-franzoesische-Auweisbehoerde-11574219.html>
  - 2027-01-01 Claude: Anthropic schickte Chattitel jahrelang an Betrugsschutzdienst Sift <https://www.heise.de/news/Claude-Anthropic-schickte-Chattitel-jahrelang-an-Betrugsschutzdienst-Sift-11574149.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-30

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.bacs.admin.ch/de/medienmitteilungen --prefix https://www.bacs.admin.ch/de/nsb?id=`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 26 h, webfetch, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 10 unseen in-window item(s)
  - 2027-01-01 Sellsy confirme une cyberattaque et suspend sa plateforme pendant quatre jours <https://www.cyberattaque.org/sellsy-confirme-une-cyberattaque-et-suspend-sa-plateforme-pendant-quatre-jours/>
  - 2027-01-01 Cyberattaque du ministère du Logement : 13,3 millions de personnes revendiquées <https://www.cyberattaque.org/cyberattaque-du-ministere-du-logement-133-millions-de-personnes-revendiquees/>
  - 2027-01-01 Cyberattaque chez Accor : les réservations des clients du géant hôtelier exposées <https://www.cyberattaque.org/cyberattaque-chez-accor-les-reservations-des-clients-du-geant-hotelier-exposees/>
  - 2027-01-01 VINCI Autoroutes : des données de fournisseurs dérobées après une cyberattaque <https://www.cyberattaque.org/vinci-autoroutes-des-donnees-de-fournisseurs-derobees-apres-une-cyberattaque/>
  - 2027-01-01 Michelin confirme une cyberattaque et isole une partie de ses systèmes informatiques <https://www.cyberattaque.org/michelin-confirme-une-cyberattaque-et-isole-une-partie-de-ses-systemes-informatiques/>
  - 2027-01-01 Clementine.fr : une possible cyberattaque inquiète les clients du cabinet comptable <https://www.cyberattaque.org/clementine-fr-une-possible-cyberattaque-inquiete-les-clients-du-cabinet-comptable/>
  - 2027-01-01 Zapier révèle une cyberattaque qui a duré près de quatre mois <https://www.cyberattaque.org/zapier-revele-une-cyberattaque-qui-a-dure-pres-de-quatre-mois/>
  - 2027-01-01 JCDecaux touché par une cyberattaque, cinq sociétés du groupe concernées <https://www.cyberattaque.org/jcdecaux-touche-par-une-cyberattaque-cinq-societes-du-groupe-concernees/>
  - 2027-01-01 CEVA Logistics : 7,5 millions d’enregistrements revendiqués chez une filiale de CMA CGM <https://www.cyberattaque.org/ceva-logistics-75-millions-denregistrements-revendiques-chez-une-filiale-de-cma-cgm/>
  - 2027-01-01 Kumulus Vape victime d’une cyberattaque après l’exploitation de deux failles PrestaShop <https://www.cyberattaque.org/kumulus-vape-victime-dune-cyberattaque-apres-lexploitation-de-deux-failles-prestashop/>
notes … of 2026-12-12 and 2026-12-13, French incident news, current and on topic. | 2026-12-18 2026-12-18: WebFetch of the feed works (10 items of 2026-12-17); in-container transports reset, recipe unchanged

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 5 unseen in-window item(s)
  - 2027-01-01 6% des adultes utilisent l’IA générative chaque jour au travail <https://dcod.ch/2027/01/01/ocde-ia-generative-travail/>
  - 2027-01-01 DCOD renforce son Observatoire cybersécurité suisse en 2027 <https://dcod.ch/2027/01/01/bonne-annee-2027-nouveautes-dcod/>
  - 2027-01-01 Anthropic supprime un module espion dans Claude Desktop <https://dcod.ch/2027/01/01/anthropic-claude-desktop-collecte-donnees/>
  - 2027-01-01 Expresso 1.1 : Une faille perturbe temporairement GitHub Actions <https://dcod.ch/2027/01/01/expresso-1-janvier-2027/>
  - 2027-01-01 Cybercriminalité : 10 coups de filet et sanctions du 1er janvier 2027 (dont INTERPOL) <https://dcod.ch/2027/01/01/cybercriminalite-1-janvier-2027/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## ncsc-ie — NCSC Ireland [standard/active, new, lookback 26 h, rss, rel A]
url https://www.ncsc.gov.ie/news/ · feed https://www.ncsc.gov.ie/news/alerts.rss
probe: new, 1 unseen in-window item(s)
  - 2027-01-01 Vulnerability in Apple iOS 27 (CVE-2026-132519) <https://www.ncsc.gov.ie/pdfs/2701010234_CVE-2026-132519.pdf> [covered? CVE-2026-132519 → 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors (publisher not cited, older than its last update)] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2027-01-01T11:58Z: read the listing for what the source published between the lookback start and then
  - 2027-01-01 Fireworks still worsened air quality this New Year's despite improvements <https://nltimes.nl/2027/01/01/fireworks-still-worsened-air-quality-new-years-despite-improvements>
  - 2027-01-01 Person found dead at holiday home on Ameland; Suspect arrested <https://nltimes.nl/2027/01/01/person-found-dead-holiday-home-ameland-suspect-arrested>
  - 2027-01-01 Burn centers faced pressure on New Year's as more hospitals sought medical advice <https://nltimes.nl/2027/01/01/burn-centers-faced-pressure-new-years-hospitals-sought-medical-advice>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, new, lookback 26 h, webfetch, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-21 Zweiter Standort des Bundesamtes für Verfassungsschutz erhält EMAS-Zertifizierung <https://www.verfassungsschutz.de/SharedDocs/kurzmeldungen/DE/2026/2026-12-21-emas-zertifikat.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-21 Umwelterklärung 2026 <https://www.verfassungsschutz.de/SharedDocs/publikationen/DE/allgemein/umwelterklaerung-2026.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …m 2026-12-21). | 2027-01-01 2027-01-01T0355Z-intel: container gets HTTP 400, WebFetch reads the feed (newest item 2026-12-21); source_health now classes a 400 on a webfetch record as walled, not gone.

## anssi-cyber-gouv-actualites — ANSSI (cyber.gouv.fr actualités) [standard/active, new, lookback 26 h, bridge, rel A]
url https://cyber.gouv.fr/actualites/ · recipe `sitemap https://cyber.gouv.fr/sitemap.xml --prefix https://cyber.gouv.fr/actualites/`
probe: new, 3 unseen in-window item(s) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-29 transition post quantique lanssi et ses partenaires du g7 publient un appel a action <https://cyber.gouv.fr/actualites/transition-post-quantique-lanssi-et-ses-partenaires-du-g7-publient-un-appel-a-action/> [listed before: its lastmod moved, not a new post] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 g7 bilan du groupe de travail <https://cyber.gouv.fr/actualites/g7-bilan-du-groupe-de-travail/> [listed before: its lastmod moved, not a new post] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 courbes elliptiques et transition post quantique <https://cyber.gouv.fr/actualites/courbes-elliptiques-et-transition-post-quantique/> [listed before: its lastmod moved, not a new post] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …d source_health reads the same listing | 2026-12-31 an article page that answers an Incapsula challenge to the direct reader opened whole in the preinstalled browser (Playwright, no login, no captcha)

## europol-newsroom — Europol newsroom [standard/active, new, lookback 26 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 3 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging, 1 already cited
  -  How Europe tracks down its wanted fugitives <https://www.europol.europa.eu/media-press/newsroom/news/how-europe-tracks-down-its-wanted-fugitives>
  -  Beyond money laundering: Europol exposes the financial architecture of organised crime <https://www.europol.europa.eu/media-press/newsroom/news/beyond-money-laundering-europol-exposes-financial-architecture-of-organised-crime>
  -  One security in focus: Europol announces its 2026 photo competition winner <https://www.europol.europa.eu/media-press/newsroom/news/one-security-in-focus-europol-announces-its-2026-photo-competition-winner>
notes …re a script shell on every transport now, and `extract <item URL>` reads the page through Europol's own CMS API (cms/api/node?url=<path>): title, dates, lead, body, countries. No reader credit needed.

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 1 unseen in-window item(s)
  - 2027-01-01 NSA: US-Behörden wollen verbreitete Kryptografieverfahren schneller abschaffen <https://www.golem.de/news/nsa-us-behoerden-wollen-verbreitete-kryptografieverfahren-schneller-abschaffen-2701-216861.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 30 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2027-01-01 Cyberangriffe und Datenlecks – Logistikkonzern Kühne+Nagel meldet Cyberangriff <https://www.srf.ch/news/wirtschaft/cyberangriffe-und-datenlecks-logistikkonzern-kuehne-nagel-meldet-cyberangriff>
  - 2027-01-02 Krieg im Nahen Osten – USA und Israel: Militäroperation gegen den Iran gestartet <https://www.srf.ch/news/international/nahost/krieg-im-nahen-osten-usa-und-israel-militaeroperation-gegen-den-iran-gestartet>
  - 2027-01-01 Krieg in der Ukraine – Die Neujahrs-Waffenruhe ist offiziell beendet <https://www.srf.ch/news/international/ukraine/krieg-in-der-ukraine-die-neujahrs-waffenruhe-ist-offiziell-beendet>
  - 2027-01-01 Tragödie von Crans-Montana – Der Gedenktag zur Brandkatastrophe im Rückblick <https://www.srf.ch/news/schweiz/tragoedie-von-crans-montana-der-gedenktag-zur-brandkatastrophe-im-rueckblick>
  - … 26 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## it-connect — IT-Connect (it-connect.fr) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 4 unseen in-window item(s)
  - 2027-01-01 Vos conversations avec Claude n’étaient pas si privées : leurs titres partaient chez un prestataire <https://www.it-connect.fr/claude-titres-conversations-sift-anthropic/>
  - 2027-01-01 Caisse d’Épargne, Banque Populaire : des IBAN de pros potentiellement exposés suite à une cyberattaque <https://www.it-connect.fr/caisse-epargne-banque-populaire-ipaidthat-iban/>
  - 2027-01-01 d0wnp0ur : ce kit de piratage cible les iPhone sous iOS 27 pour voler les cookies <https://www.it-connect.fr/d0wnp0ur-kit-exploitation-ios-27-iphone/> [covered? d0wnp0ur → 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors (publisher not cited, dated after its last update)]
  - 2027-01-01 Nuclei piégé par les agents IA de son propre éditeur : un voleur d’identifiants dans les templates officiels <https://www.it-connect.fr/nuclei-templates-agents-ia-projectdiscovery/>
notes …>`. (2026-10-03T0404Z-intel) | 2026-12-29 (2026-12-29T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-29T0355Z-intel; sources.promotion_due)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 2 unseen in-window item(s)
  - 2027-01-01 Une journée chargée en émotions en mémoire des 41 victimes de l'incendie de Crans-Montana <https://www.rts.ch/info/regions/valais/2027/minute-par-minute/29461263.html?rts_source=rss_t>
  - 2027-01-01 La Chaux-de-Fonds lance en fête son année de Capitale culturelle suisse <https://www.rts.ch/info/culture/2027/article/la-chaux-de-fonds-lance-son-annee-de-capitale-culturelle-2027-29463834.html?rts_source=rss_t>
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 1 unseen in-window item(s)
  - 2027-01-01 Ignazio Cassis und sein Tessin: Voller Einsatz, wenig Dank <https://www.swissinfo.ch/ger/aussenpolitik/ignazio-cassis-und-sein-tessin-voller-einsatz-wenig-dank/92589439?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 8 unseen in-window item(s)
  - 2027-01-01 Norweger kaufen immer mehr chinesische E-Autos - Marktanteil mehr als 20 Prozent <https://www.cash.ch/news/top-news/norweger-kaufen-immer-mehr-chinesische-e-autos-marktanteil-mehr-als-20-prozent-995753>
  - 2027-01-01 Bei SBB, Post und Swiss stehen 2027 Entscheide über Lohnrunde an <https://www.cash.ch/news/top-news/bei-sbb-post-und-swiss-stehen-2027-entscheide-uber-lohnrunde-an-995751>
  - 2027-01-01 Flüssigerdgas aus Russland darf nicht mehr in EU kommen <https://www.cash.ch/news/top-news/flussigerdgas-aus-russland-darf-nicht-mehr-in-eu-kommen-995748>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen · recipe `sitemap https://www.bs.ch/medienmitteilungen --prefix https://www.bs.ch/medienmitteilungen/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Sturm über Basel-Stadt: 73 Dispositionen der Rettung Basel-Stadt Justiz- und Sicherheitsdepartement Ein heftiger Sturm hat heute in Basel-Stadt für erhebliche Schäden und Verkehrsstörungen gesorgt. Di <https://www.bs.ch/medienmitteilungen/jsd/2027-sturm-ueber-basel-stadt-73-dispositionen-der-rettung-basel-stadt>
  -  Ereignisreiche Silvesternacht für die Blaulichtorganisationen Justiz- und Sicherheitsdepartement Die Berufsfeuerwehr und die Sanität der Rettung Basel-Stadt sowie die Kantonspolizei Basel-Stadt waren <https://www.bs.ch/medienmitteilungen/jsd/2027-ereignisreiche-silvesternacht-fuer-die-blaulichtorganisationen>
notes …ct` per item (S2). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the listing's release links read as an undated sitemap (24 items).

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 2 unseen in-window item(s)
  - 2027-01-01 Wohnung nach Balkonbrand unbewohnbar <https://onlinereports.ch/a/feuer-an-neujahr-in-allschwil-wohnung-nach-balkonbrand-unbewohnbar>
  - 2027-01-01 Beat Schlatter: «Malen, Leiden, Sterben» <https://onlinereports.ch/a/buechercheck-beat-schlatter-malen-leiden-sterben>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 11 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  La storia «Sarai sempre con noi»: gli amici ricordano Sofia <https://www.cdt.ch/news/ticino/sarai-sempre-con-noi-gli-amici-ricordano-sofia-448652>
  -  Il dramma Capodanno di sangue a Mezzovico: coppia morta in strada e un arresto a Olgiate <https://www.cdt.ch/news/ticino/capodanno-di-sangue-a-mezzovico-coppia-morta-in-strada-e-un-arresto-a-olgiate-448643>
  -  Prevenzione Ecco dove saranno i radar della prossima settimana in Ticino <https://www.cdt.ch/news/ticino/ecco-dove-saranno-i-radar-della-prossima-settimana-in-ticino-448647>
  -  Primo dell'anno Legami che fanno crescere nel futuro di Lugano <https://www.cdt.ch/news/ticino/legami-che-fanno-crescere-nel-futuro-di-lugano-448645>
  -  Luganese Mezzovico, i precedenti: un tentato assassinio e un tentato omicidio in centro a Lugano <https://www.cdt.ch/news/ticino/mezzovico-i-precedenti-un-tentato-assassinio-e-un-tentato-omicidio-in-centro-a-lugano-448640>
  -  Nascite Benvenuta Elodie, la prima nata in Ticino nel 2027 <https://www.cdt.ch/news/ticino/benvenuta-elodie-la-prima-nata-in-ticino-nel-2027-448641>
  -  Ticino Donna e uomo morti a Mezzovico, una persona è ricercata <https://www.cdt.ch/news/ticino/donna-e-uomo-morti-a-mezzovico-una-persona-e-ricercata-448629>
  -  Confine In Italia scatta l'aumento dei pedaggi autostradali, da oggi +2,1% <https://www.cdt.ch/news/ticino/in-italia-scatta-laumento-dei-pedaggi-autostradali-da-oggi-21-448621>
  -  Luganese Mezzovico, due morti nella notte di Capodanno <https://www.cdt.ch/news/ticino/mezzovico-due-morti-nella-notte-di-capodanno-448612>
  -  Eventi Il Corpo Volontari Luganesi presente in forze alla Cerimonia di Capodanno della Città <https://www.cdt.ch/news/ticino/il-corpo-volontari-luganesi-presente-in-forze-alla-cerimonia-di-capodanno-della-citta-448668>
  -  Il retroscena Mezzovico, il presunto autore fermato a Olgiate Comasco <https://www.cdt.ch/news/ticino/mezzovico-il-presunto-autore-fermato-a-olgiate-comasco-448654>
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 242 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: failed — upstream HTTP 473
notes … a fetch defect: re-probe from 2027-01-05 before changing anything. | 2026-12-31 2026-12-31T0355Z-intel: HTTP 473 on every transport, the canton says its applications are unavailable over the holidays. Re-probe from 2027-01-05 before any demotion. | 2027-01-01 2027-01-01T0355Z-intel: HTTP 473 again, the canton's holiday unavailability. Re-probe from 2027-01-05 before any recipe change or demotion.

## asd-acsc-alerts — ASD's Australian Cyber Security Centre (cyber.gov.au), alerts and advisories [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.cyber.gov.au/alerts-and-advisories · recipe `extract https://www.cyber.gov.au/alerts-and-advisories`
notes … the Australian government-sector incidents of this fire (Tasmania, Attorney-General's Department) had no vector, so nothing published from it yet. | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-10-09T0255Z-intel; sources.promotion_due)

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 26 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

## edpb — European Data Protection Board [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.edpb.europa.eu/news/news_en · feed https://www.edpb.europa.eu/rss.xml
probe: failed — feed unreadable via both transports: direct=(https://www.edpb.europa.eu/rss.xml serves an HTML page, not a feed); jina=(reader proxy failed: key …BL1ygD: balance exhausted (HTTP 402); key …EE3cck: balance exhausted (HTTP )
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

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press closes `slice.S4.md` and is S4's alone: leave its headlines to S4. Use your own `news-search` for a named lead or a term your records raise, and claim a story before you drill it.

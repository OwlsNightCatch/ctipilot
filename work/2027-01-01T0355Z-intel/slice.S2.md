# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, and which outages hit its public bodies or critical services, as your slice's authority and regional press records report them? The planner's home-country press sweep closing `slice.S4.md` is S4's alone: leave its headlines to S4, use `news-search` in DE/FR/IT only for a named lead or a term your own records raise, and claim a story before you drill it. Which dated events of the coming weeks change the home region's threat (a vote, a summit, an international council, in Switzerland the WEF each January), and did an authority publish a threat advisory for one? The advisory is the item, never the event alone, and an event the threat model lacks goes back as a `threat-model` line (the definition's § Your slice). What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

## Threat model tasks
The organization's own questions for this domain, asked before anything else. Your sweep answers most of them: match what you read against them, then run one or two targeted searches for each that is still open. An item that answers one names it (`requirements: [<id>]`) and still stands on its own facts. A finding too thin for an item goes into your ledger notes as a lead, title and URL. A question asked for the first time may look back 30 days, and what lies before the window is a lead and no item. Every question leaves its id in your findings file: in an item's `requirements`, in the note of its lead, or as `<id>: nothing found, searched <what>`. One you did not get to is `<id>: not searched, <why>`. A question without a trace counts as printed, not as asked, and the next fire carries it again.
- **EVT-2027-wef-davos** (medium, until 2027-01-22, last asked 2026-12-31, look back to it): World Economic Forum Annual Meeting 2027 in Davos-Klosters: what did an authority, a researcher or a victim publish about threats around it? Test: (1) Hacktivists overload Swiss authority, transport or tourism websites around the meeting. (2) Fraudulent messages imitate registration, accommodation or travel arrangements for the meeting.

# Slice S2 — 35 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items heise-sec` lists them)
  - 2026-12-31 heise wünscht einen guten Rutsch und ein gesundes neues Jahr 2027! <https://www.heise.de/news/heise-wuenscht-einen-guten-Rutsch-und-ein-gesundes-neues-Jahr-2027-11557781.html>
  - 2026-12-31 NIST verkürzt Fristen: Aus für P-256 und Ed25519 bereits Ende 2027 <https://www.heise.de/news/Post-Quanten-Migration-US-Behoerden-legen-Reihenfolge-und-Fristen-fest-11573969.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 1 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items inside-it-ch` lists them)
  - 2026-12-28 Museumsreif? Der rote Korrekturstift <https://www.inside-it.ch/museumsreif-der-rote-korrekturstift-20261221> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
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
probe: new, 8 unseen in-window item(s), 5 triaged and dropped by an earlier fire (`--items csirt-acn-it` lists them)
  - 2026-12-31 Risolte vulnerabilità in prodotti Ubiquiti <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-ubiquiti-3>
  - 2026-12-31 Risolte vulnerabilità in Vim <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-vim>
  - 2026-12-31 Risolte vulnerabilità in prodotti Siemens <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-siemens>
  - 2026-12-28 Papercut-SMTP: disponibile PoC per lo sfruttamento della CVE-2026-160657 <https://www.acn.gov.it/portale/w/papercut-smtp-disponibile-poc-per-lo-sfruttamento-della-cve-2026-160657> [covered? papercut → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, older than its last update); papercut → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, older than its last update)] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Rilevate vulnerabilità in PostgreSQL <https://www.acn.gov.it/portale/w/rilevate-vulnerabilita-in-postgresql-1> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Operational Summary - novembre 2026 <https://www.acn.gov.it/portale/w/operational-summary-novembre-2026> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Risolte vulnerabilità in strongSwan <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-strongswan> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Aggiornamenti di sicurezza per prodotti MongoDB <https://www.acn.gov.it/portale/w/aggiornamenti-di-sicurezza-per-prodotti-mongodb-10> [covered? mongodb → 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password (publisher not cited, dated after its last update)] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 26 h, webfetch, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 17 unseen in-window item(s) · the 15 with a security word in the title lead, newest first within each group
  - 2027-01-01 Datadog, géant de la surveillance informatique, frappé par une cyberattaque <https://www.cyberattaque.org/datadog-geant-de-la-surveillance-informatique-frappe-par-une-cyberattaque/>
  - 2026-12-31 Cyberattaque de Plaud : des enregistrements audio et des conversations confidentielles compromis <https://www.cyberattaque.org/cyberattaque-de-plaud-des-enregistrements-audio-et-des-conversations-confidentielles-compromis/>
  - 2026-12-31 Le hacker 0xRuby pirate Bourges pour provoquer le ministre de l’Intérieur <https://www.cyberattaque.org/le-hacker-0xruby-pirate-bourges-pour-provoquer-le-ministre-de-linterieur/>
  - 2026-12-31 Marne : les données personnelles de jeunes sapeurs-pompiers en fuite <https://www.cyberattaque.org/marne-les-donnees-personnelles-de-jeunes-sapeurs-pompiers-en-fuite/>
  - 2026-12-31 Cyberattaque de Suez : les utilisateurs de « Tout Sur Mon Eau » alertés d’un risque de fuite de données <https://www.cyberattaque.org/cyberattaque-de-suez-les-utilisateurs-de-tout-sur-mon-eau-alertes-dun-risque-de-fuite-de-donnees/>
  - 2026-12-31 Fitness Park victime d’une nouvelle cyberattaque : les habitudes des adhérents exposées <https://www.cyberattaque.org/fitness-park-victime-dune-nouvelle-cyberattaque-les-habitudes-des-adherents-exposees/>
  - 2026-12-31 Galeries Lafayette : les historiques d’achats des clients en fuite <https://www.cyberattaque.org/galeries-lafayette-les-historiques-dachats-des-clients-en-fuite/>
  - 2026-12-31 Alptis : des données de santé et bancaires dérobées après une cyberattaque <https://www.cyberattaque.org/alptis-des-donnees-de-sante-et-bancaires-derobees-apres-une-cyberattaque/>
  - 2026-12-31 Cyberattaque de l’ANTS : 120 millions d’enregistrements revendiqués <https://www.cyberattaque.org/cyberattaque-de-lants-120-millions-denregistrements-revendiques/>
  - 2026-12-31 La Banque Populaire alerte ses clients après une cyberattaque <https://www.cyberattaque.org/la-banque-populaire-alerte-ses-clients-apres-une-cyberattaque/>
  - 2026-12-31 ANTS : une nouvelle cyberattaque confirmée, les demandes de permis de conduire suspendues <https://www.cyberattaque.org/ants-une-nouvelle-cyberattaque-confirmee-les-demandes-de-permis-de-conduire-suspendues/>
  - 2026-12-31 Suisse : Magic Pass victime d’une cyberattaque, les données des skieurs compromises <https://www.cyberattaque.org/suisse-magic-pass-victime-dune-cyberattaque-les-donnees-des-skieurs-compromises/>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items cyberattaque-org`
notes … of 2026-12-12 and 2026-12-13, French incident news, current and on topic. | 2026-12-18 2026-12-18: WebFetch of the feed works (10 items of 2026-12-17); in-container transports reset, recipe unchanged

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-31 La Suisse lance sa stratégie des données en 17 objectifs <https://dcod.ch/2026/12/31/strategie-donnees-administration-federale/>
  - 2026-12-31 SpaceX reconnaît avoir bridé le réseau des drones ukrainiens <https://dcod.ch/2026/12/31/spacex-starshield-drones-ukraine/>
  - 2026-12-31 Ce que change la stratégie Suisse numérique 2027 <https://dcod.ch/2026/12/31/suisse-numerique-digital-first-e-id/>
  - 2026-12-31 Fuites de données : 12 vols de données majeurs du 31 décembre 2026 (dont Yazio) <https://dcod.ch/2026/12/31/fuites-de-donnees-31-decembre-2026/>
  - 2026-12-31 Expresso 31.12 : Un malware vole les données de milliers d’iPhone <https://dcod.ch/2026/12/31/expresso-31-decembre-2026/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 26 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 26 unseen in-window item(s), 12 triaged and dropped by an earlier fire (`--items le-monde-info` lists them) · the 8 with a security word in the title lead, newest first within each group
  - 2026-12-31 WhatsApp bloquera dès janvier 2027 l'accès à sa messagerie sur les iPhone vulnérables <https://www.lemondeinformatique.fr/cybersecurite-conformite/whatsapp-bloquera-des-janvier-2027-l-acces-a-sa-messagerie-sur-les-iphone-vulnerables>
  - 2026-12-31 Faille de sécurité sur 239 modèles de PC portables Asus : le constructeur revoit ses consignes <https://www.lemondeinformatique.fr/cybersecurite-conformite/faille-de-securite-sur-239-modeles-de-pc-portables-asus-le-constructeur-revoit-ses-consignes>
  - 2026-12-31 Linux : une faille de glibc permet à un utilisateur local d'obtenir les privilèges root <https://www.lemondeinformatique.fr/cybersecurite-conformite/linux-une-faille-de-glibc-permet-a-un-utilisateur-local-d-obtenir-les-privileges-root>
  - 2026-12-31 Après le piratage de Gemini, Reuters révèle des tentatives d'intrusion chez Anthropic <https://www.lemondeinformatique.fr/cybersecurite-conformite/apres-le-piratage-de-gemini-reuters-revele-des-tentatives-d-intrusion-chez-anthropic>
  - 2026-12-28 XEFI visé par le groupe de hackers WASP, qui menace de publier des données <https://www.lemondeinformatique.fr/cybersecurite-conformite/xefi-vise-par-le-groupe-de-hackers-wasp-qui-menace-de-publier-des-donnees> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 PaperCut NG et MF : des attaques assistées par IA exploitent plusieurs failles <https://www.lemondeinformatique.fr/cybersecurite-conformite/papercut-ng-et-mf-des-attaques-assistees-par-ia-exploitent-plusieurs-failles> [covered? papercut ng → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, older than its last update); papercut ng → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, older than its last update)] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 WhatsApp renforce son chiffrement avec une protection contre les futures attaques quantiques <https://www.lemondeinformatique.fr/cybersecurite-conformite/whatsapp-renforce-son-chiffrement-avec-une-protection-contre-les-futures-attaques-quantiques> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Cyberattaques de Noël : les accès aux SI et les prestataires en première ligne <https://www.lemondeinformatique.fr/cybersecurite-conformite/cyberattaques-de-noel-les-acces-aux-si-et-les-prestataires-en-premiere-ligne> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-31 IA vocale : 2027, l'année du passage à l'échelle dans les entreprises <https://www.lemondeinformatique.fr/donnees-ia/ia-vocale-2027-l-annee-du-passage-a-l-echelle-dans-les-entreprises>
  - 2026-12-31 Sur Android, Gemini pourrait poursuivre les conversations hors ligne avec Gemma 4 <https://www.lemondeinformatique.fr/donnees-ia/sur-android-gemini-pourrait-poursuivre-les-conversations-hors-ligne-avec-gemma-4>
  - 2026-12-31 Cryptographie post-quantique : la NSA liste les algorithmes à remplacer en priorité <https://www.lemondeinformatique.fr/cybersecurite-conformite/cryptographie-post-quantique-la-nsa-liste-les-algorithmes-a-remplacer-en-priorite>
  - 2026-12-31 Cryptographie post-quantique : Thales anticipe trois à quatre ans de renouvellement des HSM <https://www.lemondeinformatique.fr/cybersecurite-conformite/cryptographie-post-quantique-thales-anticipe-trois-a-quatre-ans-de-renouvellement-des-hsm>
  - … 14 more: `python3 tools/plan_sweep.py <run-id> --items le-monde-info`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-31T14:30Z: read the listing for what the source published between the lookback start and then · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-31 Job applicants' personal details exposed in hack affecting more Dutch organizations <https://nltimes.nl/2026/12/31/job-applicants-personal-details-exposed-hack-affecting-dutch-organizations>
  - 2026-12-31 Dutch central bank sees no wider payment disruptions despite bank cyberattacks <https://nltimes.nl/2026/12/31/dutch-central-bank-sees-wider-payment-disruptions-despite-bank-cyberattacks>
  - 2026-12-31 NOS to broadcast Vienna New Year's concert despite 4-country ban over Russian conductor <https://nltimes.nl/2026/12/31/nos-broadcast-vienna-new-years-concert-despite-4-country-ban-russian-conductor>
  - 2026-12-31 Amsterdam residents get special bags to collect used oliebollen frying oil <https://nltimes.nl/2026/12/31/amsterdam-residents-get-special-bags-collect-used-oliebollen-frying-oil>
  - 2026-12-31 Beekse Bergen places memorial bench for zookeeper killed in panther attack <https://nltimes.nl/2026/12/31/beekse-bergen-places-memorial-bench-zookeeper-killed-panther-attack>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## zataz — ZATAZ.COM [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 1 unseen in-window item(s), 9 triaged and dropped by an earlier fire (`--items zataz` lists them)
  - 2026-12-30 Crypto.com, 2,9 millions d’adresses électroniques à vendre <https://www.zataz.com/crypto-com-29-millions-dadresses-electroniques-a-vendre/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 14 unseen in-window item(s), 12 triaged and dropped by an earlier fire (`--items golem-security` lists them) · the 6 with a security word in the title lead, newest first within each group
  - 2026-12-28 Starlink-Terminals gehackt: Wiener Studenten kassieren 100.000 US-Dollar Prämie <https://www.golem.de/news/starlink-terminals-gehackt-wiener-studenten-kassieren-100-000-us-dollar-praemie-2612-216783.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 KI: Mistral erleidet Hackerangriff auf Sandboxes von Kunden <https://www.golem.de/news/ki-mistral-erleidet-hackerangriff-auf-sandboxes-von-kunden-2612-216771.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Hackerangriff: Coinbase verliert 80 Millionen Dollar in Kryptowährungen <https://www.golem.de/news/hackerangriff-coinbase-verliert-80-millionen-dollar-in-kryptowaehrungen-2612-216769.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Windows, MacOS: Anthropic gibt zu, Trojaner in Claude Desktop eingebaut zu haben <https://www.golem.de/news/windows-macos-anthropic-gibt-zu-trojaner-in-claude-desktop-eingebaut-zu-haben-2612-216765.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-26 Datenpanne: Newsletter-Versender Cleverreach gehackt <https://www.golem.de/news/datenpanne-newsletter-versender-cleverreach-gehackt-2612-216737.html> [covered? cleverreach → 2026-12-25/cleverreach-breach-intruders-exploited-an-unknown-flaw (publisher not cited, older than its last update)] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-26 (g+) WebGPU und Datenschutz: Wie die Grafikkarte zum Fingerabdruck wird <https://www.golem.de/news/webgpu-und-datenschutz-wie-die-grafikkarte-zum-fingerabdruck-wird-2612-216688.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-31 Südkorea: Nordkorea soll Kryptowerte für sieben Milliarden US-Dollar erbeutet haben <https://www.golem.de/news/suedkorea-nordkorea-soll-kryptowerte-fuer-sieben-milliarden-us-dollar-erbeutet-haben-2612-216857.html>
  - 2026-12-31 Anzeige: Microsoft 365 nach dem Zero-Trust-Prinzip absichern <https://www.golem.de/news/anzeige-microsoft-365-nach-dem-zero-trust-prinzip-absichern-2612-216808.html>
  - 2026-12-28 6G-Technik ISAC: Der Mobilfunkmast als Auge des Mordor <https://www.golem.de/news/6g-technik-isac-der-mobilfunkmast-als-auge-des-mordor-2612-216777.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Hintertür in Debian und Ubuntu: Google findet ein Jahr alte Lücke in Anacron <https://www.golem.de/news/hintertuer-in-debian-und-ubuntu-google-findet-ein-jahr-alte-luecke-in-anacron-2612-216772.html> [covered? debian → 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december (publisher not cited, dated after its last update); ubuntu → 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root (publisher not cited, dated after its last update)] [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Playstation 5: Sonys Pläne zum KI-Training mit Nutzerdaten erregen Kritik <https://www.golem.de/news/playstation-5-sonys-plaene-zum-ki-training-mit-nutzerdaten-erregen-kritik-2612-216766.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 Eudi-Wallet D-You: Wie sich digitale Identitäten stehlen lassen <https://www.golem.de/news/eudi-wallet-d-you-wie-sich-digitale-identitaeten-stehlen-lassen-2612-216754.html> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items golem-security`
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-31 Souveraineté cloud: connaître ses dépendances pour mieux les maîtriser <https://www.ictjournal.ch/news/2026-12-31/souverainete-cloud-connaitre-ses-dependances-pour-mieux-les-maitriser>
notes …. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## nzz-technologie — NZZ Technologie [standard/active, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 5 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items nzz-technologie` lists them)
  - 2026-12-31 PODCAST «NZZ AKZENT» - Cyberangriffe: Wie Kriminelle mit unserer Identität Geld verdienen <https://www.nzz.ch/podcast/akzent/cyberangriffe-wie-kriminelle-mit-unserer-identitaet-geld-verdienen-ld.10104641>
  - 2026-12-30 Weihnachtseinbrecher bei Google: Was der Diebstahl von Gemini-Code für die KI-Branche bedeutet <https://www.nzz.ch/wissenschaft/weihnachtseinbrecher-bei-google-was-der-diebstahl-von-gemini-code-fuer-die-ki-branche-bedeutet-ld.10104424> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-28 PODCAST «NZZ AKZENT» - KI-Boom in der Schweiz: Das hat Anthropic in Zürich vor <https://www.nzz.ch/podcast/akzent/ki-boom-in-der-schweiz-das-hat-anthropic-in-zuerich-vor-ld.10100470> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-27 Sich selbst verbessernde KI soll laut Anthropic und Open AI bald eine «Intelligenzexplosion» herbeiführen. Was davon zu halten ist <https://www.nzz.ch/wissenschaft/75-erleben-wir-2027-die-entstehung-einer-mit-bewusstsein-ausgestatteten-superintelligenz-ld.10095501> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items nzz-technologie`
notes …e, dated and current checks. | 2026-12-24 (2026-12-24T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-11-25T0356Z-intel; sources.promotion_due)

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 2 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items news-admin-ch` lists them)
  - 2026-12-31 OSZE: Teilnehmerstaaten sichern Vorsitzfolge bis 2030 <https://www.admin.ch/de/newnsb/5tliHMhfQ2Zz> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
  - 2026-12-31 Bundesratsfoto 2027: Verbindungen, welche die Schweiz ausmachen <https://www.admin.ch/de/newnsb/D0gNT1yWHpkt> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …6-12-18 2026-12-18: listing page renders titles only; the release id is in the raw HTML (url subcommand), href /de/newnsb/<id>, then extract https://www.admin.ch/de/newnsb/<id> reads the release whole

## it-connect — IT-Connect (it-connect.fr) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 8 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items it-connect` lists them)
  - 2026-12-31 Grok 5 débarque en bêta : l’IA d’Elon Musk peut-elle rivaliser avec Claude et GPT ? <https://www.it-connect.fr/grok-5-beta-ia-elon-musk/>
  - 2026-12-31 GitHub Actions au ralenti ? GitHub corrigeait en urgence une faille de sécurité ! <https://www.it-connect.fr/github-actions-faille-corrigee-perturbations/>
  - 2026-12-31 Parcoursup : le site d’information piraté, 2 millions d’enregistrements publiés par 0xRuby <https://www.it-connect.fr/parcoursup-piratage-site-information-decembre-2026/>
  - 2026-12-31 TP-Link Omada : une faille critique permet d’exécuter du code à distance sur le contrôleur <https://www.it-connect.fr/tp-link-omada-controller-faille-cve-2026-126502/>
  - 2026-12-31 UniFi OS : cette faille critique permet de contourner l’authentification (CVE-2026-162357) <https://www.it-connect.fr/unifi-os-faille-critique-cve-2026-162357/> [covered? CVE-2026-162357 → 2026-12-31/cve-2026-162357-and-two-9-6-flaws-ubiquiti-unifi-os (publisher not cited, dated after its last update)]
  - 2026-12-31 Faille du touchpad ASUS : non, il ne faut pas abandonner 239 modèles de PC portables <https://www.it-connect.fr/asus-faille-touchpad-cve-2026-137719/>
  - 2026-12-31 ConfusedTCP : 48 minutes suffisent pour faire planter un serveur Linux à distance <https://www.it-connect.fr/confusedtcp-cve-2026-157840-faille-noyau-linux/>
  - 2026-12-30 pyclishot : de belles captures de terminal pour vos docs et vos réseaux sociaux <https://www.it-connect.fr/pyclishot-capture-terminal-linux/> [listed late: the feed did not hold it at the last fire, so it lies in your lookback, whatever its date]
notes …>`. (2026-10-03T0404Z-intel) | 2026-12-29 (2026-12-29T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-29T0355Z-intel; sources.promotion_due)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 6 unseen in-window item(s)
  - 2026-12-31 Un an après le drame, le chef des pompiers de Crans-Montana annonce sa démission <https://www.rts.ch/info/regions/valais/2026/article/crans-montana-le-chef-des-pompiers-demissionne-un-an-apres-l-incendie-29463376.html?rts_source=rss_t>
  - 2026-12-31 Un an après le drame du Constellation, la Suisse rend hommage aux victimes de Crans-Montana <https://www.rts.ch/info/regions/valais/2026/minute-par-minute/29461263.html?rts_source=rss_t>
  - 2026-12-31 La Ville de Genève annule la fête du Réveillon sur les quais ainsi que le feu d'artifice <https://www.rts.ch/info/regions/geneve/2026/article/alerte-tempete-geneve-annule-le-reveillon-et-le-feu-d-artifice-29463332.html?rts_source=rss_t>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 64 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-31 Insider: KI-Firma Anthropic hat Hackerangriff abgewehrt <https://www.cash.ch/news/top-news/insider-ki-firma-anthropic-hat-hackerangriff-abgewehrt-995626>
  - 2026-12-31 Australische Supermarktkette Woolworths mit hohen Einbussen nach Cyberangriff <https://www.cash.ch/news/australische-supermarktkette-woolworths-mit-hohen-einbussen-nach-cyberangriff-995624>
  - 2026-12-31 Die Tops und Flops im Nasdaq 100 im Jahr 2026 <https://www.cash.ch/news/die-tops-und-flops-im-nasdaq-100-im-jahr-2026-995709>
  - 2026-12-31 Die Tops und Flops im Dow 2026 <https://www.cash.ch/news/die-tops-und-flops-im-dow-2026-995708>
  - 2026-12-31 Aktien New York Schluss: Verluste am letzten Handelstag <https://www.cash.ch/news/aktien-new-york-schluss-verluste-am-letzten-handelstag-995706>
  - … 59 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Der Brandenburger Landtag ist möglicherweise Ziel eines Hackerangriffs geworden. Nach Hinweisen eines Dienstleisters des Parlaments wurden Anwendungen abschaltet. <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-it-landtag-cyberangriff-dienste-offline.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 2 unseen in-window item(s)
  - 2026-12-31 Xi lobt Chinas Fortschritte bei künstlicher Intelligenz <https://www.watson.ch/digital/international/169224381-xi-lobt-chinas-fortschritte-bei-kuenstlicher-intelligenz>
  - 2026-12-31 Unbefugte Zugriffe bei Immobilienportal Properstar – Namen und Passwörter betroffen <https://www.watson.ch/wirtschaft/schweiz/984206371-cyberangriffe-auf-die-schweiz-immobilienportal-properstar-betroffen>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 8 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items onlinereports-ch` lists them)
  - 2026-12-31 Garagenbetrieb gerät in Vollbrand – eine Person verletzt <https://onlinereports.ch/a/aescher-garagenbetrieb-geraet-in-vollbrand-eine-person-verletzt>
  - 2026-12-31 Auto fährt in Kurve geradeaus und prallt gegen Verkehrsschild <https://onlinereports.ch/a/auto-faehrt-in-kurve-geradeaus-und-prallt-gegen-verkehrsschild>
  - 2026-12-31 Hugo Wick leistete Pionierarbeit in der Schweizer Klimapolitik <https://onlinereports.ch/a/basler-klimapolitiker-hugo-wick-91-jaehrig-gestorben>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items onlinereports-ch`
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 8 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  1. gennaio Buon anno: un 2027 tra ponti da costruire e memoria <https://www.cdt.ch/news/ticino/buon-anno-un-2027-tra-ponti-da-costruire-e-memoria-448582>
  -  Cantone Lugano, ristoranti pieni in centro città per il cenone di Capodanno <https://www.cdt.ch/news/ticino/lugano-ristoranti-pieni-in-centro-citta-per-il-cenone-di-capodanno-448481>
  -  sviluppi Sotto l'albero a Cureglia ancora volantini e polemiche <https://www.cdt.ch/news/ticino/sotto-lalbero-a-cureglia-ancora-volantini-e-polemiche-448482>
  -  Retrospettiva Il 2026 del Mendrisiotto? Calmo solo in apparenza <https://www.cdt.ch/news/ticino/il-2026-del-mendrisiotto-calmo-solo-in-apparenza-448494>
  -  Il caso Officine, con l'incarico diretto «si evitano ritardi e costi in più» <https://www.cdt.ch/news/ticino/officine-con-lincarico-diretto-si-evitano-ritardi-e-costi-in-piu-448456>
  -  Buone feste con... Carobbio, il primo Natale da nonna tra libri e neve <https://www.cdt.ch/news/ticino/carobbio-il-primo-natale-da-nonna-tra-libri-e-neve-448505>
  -  Buone feste con... «Si può ripartire anche dai momenti più bui della vita» <https://www.cdt.ch/news/ticino/si-puo-ripartire-anche-dai-momenti-piu-bui-della-vita-448575>
  -  Il caso Mendrisio, disdette al cenone di Capodanno: «E il rispetto?» <https://www.cdt.ch/news/ticino/mendrisio-disdette-al-cenone-di-capodanno-e-il-rispetto-448571>
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 61 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items 20min-ch` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-31 Christina Hänni: Auf der Intensivstation wollte jemand ein Foto – «Sag mal, hackt's?» <https://www.20min.ch/story/christina-haenni-auf-der-intensivstation-wollte-jemand-ein-foto-sag-mal-hackt-s-103694828>
  - 2027-01-01 Tschugger-Film: David Constantin dreht «Tigerblood» in Sion und Mumbai <https://www.20min.ch/story/tschugger-film-david-constantin-dreht-tigerblood-in-sion-und-mumbai-103658790>
  - 2027-01-01 Gesellschaft: Schweizer wünschen sich mehr Nachhaltigkeit und Zusammenarbeit <https://www.20min.ch/story/hoffnungsbarometer-gesundheit-und-frieden-das-wuenschen-sich-schweizer-fuer-2027-103694897>
  - 2027-01-01 Winterwandern in der Schweiz: Fünf Ausflugstipps ohne Ski und Gedränge <https://www.20min.ch/story/ausflugstipps-schweiz-keine-lust-auf-ueberfuellte-skigebiete-ab-auf-diese-wanderwege-103693735>
  - … 57 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## ncsc-nl-nieuws — NCSC-NL news (ncsc.nl/nieuws) [standard/active, new, lookback 29 h, bridge, rel A]
url https://www.ncsc.nl/nieuws · feed https://www.ncsc.nl/sitemap.xml · recipe `sitemap https://www.ncsc.nl/sitemap.xml`
probe: new, 4 unseen in-window item(s), 2 already cited (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-31 tools <https://www.ncsc.nl/tools>
  - 2026-12-31 updaten quiz <https://www.ncsc.nl/tools/updaten-quiz>
  - 2026-12-31 bonusvragen updaten quiz <https://www.ncsc.nl/tools/bonusvragen-updaten-quiz>
  - 2026-12-31 valt mijn organisatie onder de cyberbeveiligingswet nis2 <https://www.ncsc.nl/cyberbeveiligingswet-nis2/valt-mijn-organisatie-onder-de-cyberbeveiligingswet-nis2>
notes …sitemap, read with extract. | 2026-12-31 (2026-12-31T0355Z-intel): promoted candidate to active, cited by published entries from 46 distinct runs (latest 2026-12-31T0355Z-intel; sources.promotion_due)

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 218 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: failed — upstream HTTP 473
notes …wers HTTP 473 on every transport, the canton's own status for unavailability, and its notice says its applications are unavailable over the holidays. Not a fetch defect: re-probe from 2027-01-05 before changing anything. | 2026-12-31 2026-12-31T0355Z-intel: HTTP 473 on every transport, the canton says its applications are unavailable over the holidays. Re-probe from 2027-01-05 before any demotion.

## asd-acsc-alerts — ASD's Australian Cyber Security Centre (cyber.gov.au), alerts and advisories [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.cyber.gov.au/alerts-and-advisories · recipe `extract https://www.cyber.gov.au/alerts-and-advisories`
notes … the Australian government-sector incidents of this fire (Tasmania, Attorney-General's Department) had no vector, so nothing published from it yet. | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-10-09T0255Z-intel; sources.promotion_due)

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 26 h, webfetch, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml
probe: failed — feed unreadable: direct=(Connection reset by peer), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …tch. Intermittent transport fault, not content death, so not demoted; re-probe at the next fire. | 2026-12-29 2026-12-29T0355Z-intel: direct transport resets or answers HTTP 400, WebFetch reads the feed (tested twice, newest item 2026-12-21), so fetch_method is webfetch | 2026-12-31 2026-12-31T0355Z-intel: direct transport resets from the container; WebFetch reads the RSS (newest item 2026-12-21).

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

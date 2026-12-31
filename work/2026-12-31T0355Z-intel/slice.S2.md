# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, and which outages hit its public bodies or critical services, as your slice's authority and regional press records report them? The planner's home-country press sweep closing `slice.S4.md` is S4's alone: leave its headlines to S4, use `news-search` in DE/FR/IT only for a named lead or a term your own records raise, and claim a story before you drill it. Which dated events of the coming weeks change the home region's threat (a vote, a summit, an international council, in Switzerland the WEF each January), and did an authority publish a threat advisory for one? The advisory is the item, never the event alone, and an event the threat model lacks goes back as a `threat-model` line (the definition's § Your slice). What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

## Threat model tasks
The organization's own questions for this domain, asked before anything else. Your sweep answers most of them: match what you read against them, then run one or two targeted searches for each that is still open. An item that answers one names it (`requirements: [<id>]`) and still stands on its own facts. A finding too thin for an item goes into your ledger notes as a lead, title and URL. A question asked for the first time may look back 30 days, and what lies before the window is a lead and no item. Every question leaves its id in your findings file: in an item's `requirements`, in the note of its lead, or as `<id>: nothing found, searched <what>`. One you did not get to is `<id>: not searched, <why>`. A question without a trace counts as printed, not as asked, and the next fire carries it again.
- **EVT-2027-wef-davos** (medium, until 2027-01-22, last asked 2026-12-29, look back to it): World Economic Forum Annual Meeting 2027 in Davos-Klosters: what did an authority, a researcher or a victim publish about threats around it? Test: (1) Hacktivists overload Swiss authority, transport or tourism websites around the meeting. (2) Fraudulent messages imitate registration, accommodation or travel arrangements for the meeting.

# Slice S2 — 47 records (window 50 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 50 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 50 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 50 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 9 unseen in-window item(s)
  - 2026-12-30 Umstrittener Partner für KI-Sicherheit: Zitis dockt beim AISI Deutschland an <https://www.heise.de/news/Umstrittener-Partner-fuer-KI-Sicherheit-Zitis-dockt-beim-AISI-Deutschland-an-11573655.html>
  - 2026-12-30 Website der französischen Nationalversammlung gekapert <https://www.heise.de/news/Website-der-franzoesischen-Nationalversammlung-gekapert-11573453.html>
  - 2026-12-30 BMDS und Sprind antworten auf 40C3-Kritik an der digitalen Wallet d-you <https://www.heise.de/news/d-you-EUDI-Wallet-erstmal-ohne-Banken-aber-mit-aktivem-Telemetriedienst-11573393.html>
  - 2026-12-30 Bafin-Chef: Cyberangriffe auf Banken werden gefährlicher <https://www.heise.de/news/Chef-der-Finanzaufsicht-warnt-vor-wachsender-Cyberbedrohung-11573593.html>
  - 2026-12-30 Cyberattacke auf Dienstleister enthüllt Kontakte von Union und AfD <https://www.heise.de/news/CleverReach-Kontakte-von-unter-anderem-AfD-und-Union-ausgeleitet-11573137.html>
  - 2026-12-30 Hamburg: CCC-Kongress kämpft mit Zusatzkosten durch Messe-Umzug <https://www.heise.de/news/40C3-Azubitag-Live-Gaming-Performance-zum-Sturm-aufs-Kapitol-11573373.html>
  - 2026-12-30 Angriff auf Google: Code zweier KI-Modelle entwendet <https://www.heise.de/news/Angriff-auf-Google-Code-zweier-KI-Modelle-entwendet-11573337.html>
  - 2026-12-29 40C3: Schwachstellen bei d-you – Interview mit Martin Tschirsich <https://www.heise.de/news/40C3-Schwachstellen-bei-d-you-Interview-mit-Martin-Tschirsich-11572796.html>
  - 2026-12-29 Tag 2 des 40C3: Netzneutralität, Nachrichtendienstreform und Pendeluhren <https://www.heise.de/news/Tag-2-des-40C3-Netzneutralitaet-Nachrichtendienstreform-und-Pendeluhren-11572832.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 50 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-30 Von Hensch zu Mensch: Meine IT‑Hitparade 2026 <https://www.inside-it.ch/von-hensch-zu-mensch-meine-it%25E2%2580%2591hitparade-2026-20261228>
  - 2026-12-29 Code & Paragraphen: KI, KI, KI …meine Wünsche für 2027 <https://www.inside-it.ch/code-and-paragraphen-ki%252C-ki%252C-ki-meine-wuensche-fuer-2027-20261228>
notes …-12-18 platform review: `extract <article>` returns the full article (v4.144 appends the __NEXT_DATA__ text the paywall view cuts). Do not use `url --direct`: it prints thousands of characters of CSS.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 50 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26w52 de <https://www.bacs.admin.ch/de/26w52-de>
notes …le bacs.admin.ch German sitemap (about 980 pages) also holds the warning pages of ncsc-ch-incidents, so a new page lists under both records. Press releases are on news.admin.ch (newnsb) and not in it.

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 50 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26w52 de <https://www.bacs.admin.ch/de/26w52-de>
notes …nce (slug titles, take each page's date from the page). The first read only records the pages. The same sitemap as ncsc-ch-focus (a new page lists under both): warnings live at /de/warnung-<topic>-de.

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 50 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.bacs.admin.ch/de/medienmitteilungen --prefix https://www.bacs.admin.ch/de/nsb?id=`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## cisa-news — CISA News [standard/active, new, lookback 50 h, webfetch, rel A]
url https://www.cisa.gov/news-events/news · feed https://www.cisa.gov/news.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-30 USG Follow-Up Joint Statement on Post Quantum Cryptography <https://www.cisa.gov/news-events/news/usg-follow-joint-statement-post-quantum-cryptography> [covered? quantum → 2026-12-21/quantum-catdv-server-cve-2026-156441-zero-day-exploited (publisher cited, dated after its last update)]
notes …-10-19 intel run S2: `feed https://www.cisa.gov/news.xml` silently falls back to the jina reader and returns undated items; the dated listing reads with WebFetch https://www.cisa.gov/news-events/news.

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 50 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 5 unseen in-window item(s)
  - 2026-12-29 Wireshark: disponibile PoC per lo sfruttamento della CVE-2026-152831 <https://www.acn.gov.it/portale/w/wireshark-disponibile-poc-per-lo-sfruttamento-della-cve-2026-152831>
  - 2026-12-29 Risolte vulnerabilità in Velociraptor <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-velociraptor>
  - 2026-12-29 Risolte vulnerabilità in Open SSH <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-open-ssh-1>
  - 2026-12-29 Rilevato sfruttamento attivo in rete della CVE-2026-155261 presente in Rocket Terminal Emulator Web Edition <https://www.acn.gov.it/portale/w/rilevato-sfruttamento-attivo-in-rete-della-cve-2026-155261-presente-in-rocket-terminal-emulator-web-edition> [covered? CVE-2026-155261 → 2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition (publisher not cited, dated after its last update)]
  - 2026-12-29 PaperCut: rilevato sfruttamento attivo in rete di alcune vulnerabilità <https://www.acn.gov.it/portale/w/papercut-rilevato-sfruttamento-attivo-in-rete-di-alcune-vulnerabilita> [covered? papercut → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, dated after its last update); papercut → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update)]
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 50 h, webfetch, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 38 unseen in-window item(s) · the 37 with a security word in the title lead, newest first within each group
  - 2026-12-30 Zoho : des hackers accèdent aux données de facturation des clients après une cyberattaque <https://www.cyberattaque.org/zoho-des-hackers-accedent-aux-donnees-de-facturation-des-clients-apres-une-cyberattaque/>
  - 2026-12-30 Cyberattaque : l’École de Navigation Française découvre des fichiers suspects datant de 2018 <https://www.cyberattaque.org/permis-bateau-cyberattaque-lecole-de-navigation-francaise-decouvre-des-fichiers-suspects-datant-de-2018/>
  - 2026-12-30 Après l’Assemblée nationale, le hacker 0xRuby s’en prend à Jacques Bompard et à la Ligue du Sud <https://www.cyberattaque.org/apres-lassemblee-nationale-le-hacker-0xruby-sen-prend-a-jacques-bompard-et-a-la-ligue-du-sud/>
  - 2026-12-30 Properstar : le portail immobilier suisse victime de deux cyberattaques en moins d’un mois <https://www.cyberattaque.org/properstar-le-portail-immobilier-suisse-victime-de-deux-cyberattaques-en-moins-dun-mois/>
  - 2026-12-30 Ville de Paris : plus de 6 400 comptes de sa plateforme citoyenne en fuite <https://www.cyberattaque.org/ville-de-paris-plus-de-6-400-comptes-de-sa-plateforme-citoyenne-en-fuite/>
  - 2026-12-30 Caisse d’Épargne : les IBAN de clients professionnels menacés après une cyberattaque <https://www.cyberattaque.org/caisse-depargne-les-iban-de-clients-professionnels-menaces-apres-une-cyberattaque/>
  - 2026-12-30 Des milliers d’iPhone piratés : le malware P7 se cache dans les logos de grandes marques <https://www.cyberattaque.org/des-milliers-diphone-pirates-le-malware-p7-se-cache-dans-les-logos-de-grandes-marques/>
  - 2026-12-30 Cyberattaque chez Libertic : l’intimité des membres du site libertin menacée <https://www.cyberattaque.org/cyberattaque-chez-libertic-lintimite-des-membres-du-site-libertin-menacee/>
  - 2026-12-30 Cyberattaque de la fédération française de pétanque : les licenciés ciblés par des escrocs <https://www.cyberattaque.org/cyberattaque-de-la-federation-francaise-de-petanque-les-licencies-cibles-par-des-escrocs/>
  - 2026-12-30 Cyberattaques : Sébastien Lecornu prévient les Français que de nouvelles coupures sont à prévoir <https://www.cyberattaque.org/cyberattaques-sebastien-lecornu-previent-les-francais-que-de-nouvelles-coupures-sont-a-prevoir/>
  - 2026-12-30 Keepcool : les adhérents exposés après une cyberattaque <https://www.cyberattaque.org/keepcool-les-adherents-exposes-apres-une-cyberattaque/>
  - 2026-12-30 Linux : une faille permet de devenir administrateur sans mot de passe <https://www.cyberattaque.org/linux-faille-glibc-26-ans-root-cve-2026-136270/>
  - … 26 more: `python3 tools/plan_sweep.py <run-id> --items cyberattaque-org`
notes … of 2026-12-12 and 2026-12-13, French incident news, current and on topic. | 2026-12-18 2026-12-18: WebFetch of the feed works (10 items of 2026-12-17); in-container transports reset, recipe unchanged

## infoguard-ch — InfoGuard [standard/active, new, lookback 50 h, rss, rel B]
url https://www.infoguard.ch/en/blog · feed https://www.infoguard.ch/en/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-29 Docking Stations: A Largely Unexplored Vulnerability in the Workplace <https://www.infoguard.ch/en/blog/docking-stations-exposed-surface>
notes …026-07-05 admiralty audit: B — original Swiss IR research (own caseload) mixed with marketing; regionally valuable. HIGH->B, stays active. | 2026-09-30 intel run (S2): an RSS feed exists at this path.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 50 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 22 unseen in-window item(s) · the 7 with a security word in the title lead, newest first within each group
  - 2026-12-30 Cyberattaques : Canal+ et Monoprix rejoignent la liste des entreprises victimes de fuites de données <https://www.lemondeinformatique.fr/cybersecurite-conformite/cyberattaques-canal-et-monoprix-rejoignent-la-liste-des-entreprises-victimes-de-fuites-de-donnees>
  - 2026-12-30 Cybersécurité : Sébastien Lecornu revoit les priorités informatiques de l'État <https://www.lemondeinformatique.fr/cybersecurite-conformite/cybersecurite-sebastien-lecornu-revoit-les-priorites-informatiques-de-l-etat>
  - 2026-12-30 Cyberattaque : l’Assemblée nationale et le portail des législatives victimes d’un défaçage <https://www.lemondeinformatique.fr/cybersecurite-conformite/cyberattaque-l-assemblee-nationale-et-le-portail-des-legislatives-victimes-d-un-defacage>
  - 2026-12-29 Cyberattaques : Bercy et la Grande Loge de France victimes de vols de données <https://www.lemondeinformatique.fr/cybersecurite-conformite/cyberattaques-bercy-et-la-grande-loge-de-francevictimes-de-vols-de-donnees>
  - 2026-12-29 Red Hat met Ansible Galaxy hors ligne après la compromission du registre <https://www.lemondeinformatique.fr/cybersecurite-conformite/red-hat-met-ansible-galaxy-hors-ligne-apres-la-compromission-du-registre> [covered? ansible galaxy → 2026-12-29/ansible-galaxy-compromised-through-a-zero-day (publisher not cited, dated after its last update)]
  - 2026-12-29 Cybersécurité : comment les RSSI s'organisent face à l'accélération des attaques par IA <https://www.lemondeinformatique.fr/cybersecurite-conformite/cybersecurite-comment-les-rssi-s-organisent-face-a-l-acceleration-des-attaques-par-ia>
  - 2026-12-29 Jeanne Heuré (Capgemini Invent) : « La remédiation devient l'axe majeur de la cybersécurité » <https://www.lemondeinformatique.fr/cybersecurite-conformite/jeanne-heure-capgemini-invent-la-remediation-devient-l-axe-majeur-de-la-cybersecurite>
  - 2026-12-30 Des milliers d'iPhone infectés : six mois de journaux réseau à examiner <https://www.lemondeinformatique.fr/cybersecurite-conformite/des-milliers-d-iphone-infectes-six-mois-de-journaux-reseau-a-examiner>
  - 2026-12-30 Bulle de l'IA : le PDG de HPE s'inquiète davantage des financements que de la demande <https://www.lemondeinformatique.fr/infrastructure-cloud/bulle-de-l-ia-le-pdg-de-hpe-s-inquiete-davantage-des-financements-que-de-la-demande>
  - 2026-12-30 Microsoft Defender XDR surveille les échecs de remédiation automatisée <https://www.lemondeinformatique.fr/cybersecurite-conformite/microsoft-defender-xdr-surveille-les-echecs-de-remediation-automatisee>
  - 2026-12-30 Alexandr Wang, patron de l'IA de Meta, s'excuse après ses propos sur les humains et l'emploi <https://www.lemondeinformatique.fr/donnees-ia/alexandr-wang-patron-de-l-ia-de-meta-s-excuse-apres-ses-propos-sur-les-humains-et-l-emploi>
  - 2026-12-30 AWS prive les entreprises de remises sur les réservations de GPU Rubin <https://www.lemondeinformatique.fr/infrastructure-cloud/aws-prive-les-entreprises-de-remises-sur-les-reservations-de-gpu-rubin>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items le-monde-info`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 50 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-30T14:30Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-30 National cybersecurity center sees increase in cyber threat affecting financial sector <https://nltimes.nl/2026/12/30/national-cybersecurity-center-sees-increase-cyber-threat-affecting-financial-sector>
  - 2026-12-30 Dutch industrial producer prices fall for first time since June as oil prices ease <https://nltimes.nl/2026/12/30/dutch-industrial-producer-prices-fall-first-time-since-june-oil-prices-ease>
  - 2026-12-30 More than 7 in 10 people in the Netherlands were told their personal data was stolen <https://nltimes.nl/2026/12/30/7-10-people-netherlands-told-personal-data-stolen>
  - 2026-12-30 Five arrested after shooting leaves innocent motorist wounded in Amsterdam-Zuid <https://nltimes.nl/2026/12/30/five-arrested-shooting-leaves-innocent-motorist-wounded-amsterdam-zuid>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## openssf-policy — OpenSSF Policy [standard/candidate, new, lookback 50 h, rss, rel C]
url https://openssf.org/policy/ · feed https://openssf.org/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-29 OpenSSF Newsletter – December 2026 <https://openssf.org/newsletter/2026/12/29/openssf-newsletter-december-2026/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## safeonweb-be — Centre for Cybersecurity Belgium (CCB) — Safe On Web [standard/active, new, lookback 50 h, bridge, rel B]
url https://safeonweb.be/en · feed https://safeonweb.be/en/rss · recipe `url https://safeonweb.be/en`
probe: new, 1 unseen in-window item(s)
  - 2026-12-29 Phishing scams asking for an advance payment for a restaurant booking <https://safeonweb.be/en/news/phishing-scams-asking-advance-payment-restaurant-booking>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-30). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## scip-ch — scip AG [standard/active, new, lookback 50 h, rss, rel B]
url https://www.scip.ch/?labs · feed https://www.scip.ch/?rss.labs
probe: new, 1 unseen in-window item(s)
  - 2026-12-29 Blog Digest Dezember 2026 <https://www.scip.ch/?labs.20261229>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## us-treasury-ofac — US Treasury OFAC — Recent Actions [standard/active, new, lookback 50 h, bridge, rel A]
url https://ofac.treasury.gov/recent-actions · recipe `sitemap https://ofac.treasury.gov/recent-actions/index.json --prefix https://ofac.treasury.gov/recent-actions/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-30 Issuance of Executive Order Addressing Threats to the United States Posed by the Situation in Somalia; Issuance of Somalia General License <https://ofac.treasury.gov/recent-actions/20261230/>
notes … sitemap recipe reads that index as a dated listing since v4.148 (3,195 actions, newest 2026-12-18, the 2026-12-15 cyber-related designations among them). Drill /recent-actions/YYYYMMDD/ with extract.

## zataz — ZATAZ.COM [standard/active, new, lookback 50 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 13 unseen in-window item(s) · the 11 with a security word in the title lead, newest first within each group
  - 2026-12-30 Cyberattaque : le site de l’Assemblée nationale défiguré <https://www.zataz.com/cyberattaque-le-site-de-lassemblee-nationale-defigure/>
  - 2026-12-30 Guerre des forums pirates : DarkForums pris pour cible <https://www.zataz.com/guerre-des-forums-pirates-darkforums-pris-pour-cible/>
  - 2026-12-30 LEAKED.CX ferme après le vol de sa base de données <https://www.zataz.com/leaked-cx-ferme-apres-le-vol-de-sa-base-de-donnees/>
  - 2026-12-29 GTA 6 : un kit d’arnaque informatique vendu 200 dollars <https://www.zataz.com/gta-6-un-kit-darnaque-informatique-vendu-200-dollars/>
  - 2026-12-29 Voided : un pirate pirate des pirates et vol 14 435 comptes <https://www.zataz.com/voided/>
  - 2026-12-29 Gemini : du code de Google dérobé lors d’une cyberattaque <https://www.zataz.com/google-du-code-de-gemini-derobe-lors-dune-cyberattaque/>
  - 2026-12-29 France Alumni victime d’un vol de données personnelles <https://www.zataz.com/france-alumni-victime-dun-vol-de-donnees-personnelles/>
  - 2026-12-29 Akatsuki Cyber Team : dans les coulisses d’un pirate <https://www.zataz.com/akatsuki-cyber-team-dans-les-coulisses-dun-pirate/>
  - 2026-12-29 Cyberattaques bancaires : ZATAZ lance son observatoire <https://www.zataz.com/cyberattaques-bancaires-zataz-lance-son-observatoire/>
  - 2026-12-29 Grand Orient de France : le pirate présumé face aux juges <https://www.zataz.com/grand-orient-de-france-le-pirate-presume-face-aux-juges/>
  - 2026-12-29 Cadastre piraté : 81 millions de lignes de données en vente <https://www.zataz.com/cadastre-pirate-81-millions-de-lignes-de-donnees-en-vente/>
  - 2026-12-30 TikTok Hunter, l’étrange chasse aux dollars <https://www.zataz.com/tiktok-hunter-letrange-chasse-aux-dollars/>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items zataz`
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## anssi-cyber-gouv-actualites — ANSSI (cyber.gouv.fr actualités) [standard/active, new, lookback 50 h, bridge, rel A]
url https://cyber.gouv.fr/actualites/ · recipe `sitemap https://cyber.gouv.fr/sitemap.xml --prefix https://cyber.gouv.fr/actualites/`
probe: new, 1 unseen in-window item(s) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-29 transition post quantique lanssi et ses partenaires du g7 publient un appel a action <https://cyber.gouv.fr/actualites/transition-post-quantique-lanssi-et-ses-partenaires-du-g7-publient-un-appel-a-action/> [listed before: its lastmod moved, not a new post]
notes …re treating it as new. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## europol-newsroom — Europol newsroom [standard/active, new, lookback 50 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 3 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging, 1 already cited
  -  How Europe tracks down its wanted fugitives <https://www.europol.europa.eu/media-press/newsroom/news/how-europe-tracks-down-its-wanted-fugitives>
  -  Beyond money laundering: Europol exposes the financial architecture of organised crime <https://www.europol.europa.eu/media-press/newsroom/news/beyond-money-laundering-europol-exposes-financial-architecture-of-organised-crime>
  -  One security in focus: Europol announces its 2026 photo competition winner <https://www.europol.europa.eu/media-press/newsroom/news/one-security-in-focus-europol-announces-its-2026-photo-competition-winner>
notes …re a script shell on every transport now, and `extract <item URL>` reads the page through Europol's own CMS API (cms/api/node?url=<path>): title, dates, lead, body, countries. No reader credit needed.

## golem-security — Golem.de Security [standard/candidate, new, lookback 50 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 12 unseen in-window item(s)
  - 2026-12-30 Hacker: Wie Katzenbilder beim Schutz der Privatsphäre helfen <https://www.golem.de/news/hacker-wie-katzenbilder-beim-schutz-der-privatsphaere-helfen-2612-216843.html>
  - 2026-12-30 (g+) Security: Die Gitlab-Lücke ist geschlossen, das Risiko bleibt <https://www.golem.de/news/security-die-gitlab-luecke-ist-geschlossen-das-risiko-bleibt-2612-216807.html>
  - 2026-12-30 Sift und Glistening Summit: Weitere Malware in Claude Desktop entdeckt <https://www.golem.de/news/sift-und-glistening-summit-weitere-malware-in-claude-desktop-entdeckt-2612-216836.html>
  - 2026-12-30 Digitale Brieftasche: Warum ich die EUDI-Wallet D-You nicht nutzen werde <https://www.golem.de/news/digitale-brieftasche-warum-ich-die-eudi-wallet-d-you-nicht-nutzen-werde-2612-216831.html>
  - 2026-12-30 OpenAI: Wie eigenständig haben KI-Agenten ihre Hochzeit wirklich geplant? <https://www.golem.de/news/openai-wie-eigenstaendig-habe-ki-agenten-ihre-hochzeit-wirklich-geplant-2612-216830.html>
  - 2026-12-29 Anzeige: Ein lokales KI-Labor für IT und Cybersecurity einrichten <https://www.golem.de/news/anzeige-ein-lokales-ki-labor-fuer-it-und-cybersecurity-einrichten-2612-216803.html>
  - 2026-12-29 (g+) Security: Wie KI das Kräfteverhältnis zwischen Banken und Hackern verändert <https://www.golem.de/news/security-wie-ki-das-kraefteverhaeltnis-zwischen-banken-und-hackern-veraendert-2612-216810.html>
  - 2026-12-29 Android Head Units: Die Geheimcodes für vollen Zugriff auf das Autonavi <https://www.golem.de/news/android-head-units-geheimcodes-fuer-vollen-zugriff-auf-das-autonavi-2612-216814.html>
  - 2026-12-29 Systeme abgeschaltet: Cybersicherheitsvorfall bei Wissenschaftsverlag Springer Nature <https://www.golem.de/news/systeme-abgeschaltet-cybersicherheitsvorfall-bei-wissenschaftsverlag-springer-nature-2612-216811.html>
  - 2026-12-29 Verbrechensaufklärung: Analoge Lügen, digital entlarvt <https://www.golem.de/news/digitale-forensik-analoge-luegen-digital-entlarvt-2612-216761.html>
  - 2026-12-29 Sicherheitslücke im Texteditor: Vim-Bug - Textdatei kann Befehle ausführen <https://www.golem.de/news/sicherheitsluecke-im-texteditor-vim-bug-textdatei-kann-befehle-ausfuehren-2612-216785.html>
  - 2026-12-29 Anzeige: IT-Grundschutz in Unternehmen und Verwaltungen umsetzen <https://www.golem.de/news/anzeige-it-grundschutz-in-unternehmen-und-verwaltungen-umsetzen-2612-216784.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## nzz-technologie — NZZ Technologie [standard/active, new, lookback 50 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 2 unseen in-window item(s)
  - 2026-12-30 Identitätsdiebstahl, jahrelange Scherereien, Betreibungen: was Kunden von gehackten Unternehmen befürchten müssen <https://www.nzz.ch/technologie/identitaetsdiebstahl-jahrelange-scherereien-betreibungen-was-kunden-von-gehackten-unternehmen-befuerchten-muessen-ld.10103102>
  - 2026-12-29 Das grosse Aufräumen: Wie Mathematiker versuchen, mit der Flut an KI-Beweisen fertigzuwerden <https://www.nzz.ch/wissenschaft/das-grosse-aufraeumen-wie-mathematiker-versuchen-mit-der-flut-an-ki-beweisen-fertigzuwerden-ld.10094136>
notes …e, dated and current checks. | 2026-12-24 (2026-12-24T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-11-25T0356Z-intel; sources.promotion_due)

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 50 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 54 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-30 Cyberangriffe und Datenlecks – Mieterinnen- und Mieterverband meldet Cyberangriff <https://www.srf.ch/news/wirtschaft/cyberangriffe-und-datenlecks-mieterinnen-und-mieterverband-meldet-cyberangriff>
  - 2026-12-30 Nach Cyberangriff – Mobiliar ruft ihre Kunden zur Vorsicht auf <https://www.srf.ch/news/wirtschaft/nach-cyberangriff-mobiliar-ruft-ihre-kunden-zur-vorsicht-auf>
  - 2026-12-30 Cyberangriff auf Google – «Auch die Grossen können sich nicht zu 100 Prozent schützen» <https://www.srf.ch/news/international/cyberangriff-auf-google-auch-die-grossen-koennen-sich-nicht-zu-100-prozent-schuetzen>
  - 2026-12-31 Krieg in der Ukraine – Zweite Waffenruhe zum Jahreswechsel läuft <https://www.srf.ch/news/international/ukraine/krieg-in-der-ukraine-zweite-waffenruhe-zum-jahreswechsel-laeuft>
  - 2026-12-31 Kulturnews in Kurzform – «Wallace und Gromit»-Erfinder, Nick Park, bekommt Ritterschlag <https://www.srf.ch/kultur/gesellschaft-religion/kulturnews-in-kurzform-wallace-und-gromit-erfinder-nick-park-bekommt-ritterschlag>
  - 2026-12-30 1:5 im Spengler-Cup-Halbfinal – Tigers beissen sich an den «College Boys» die Zähne aus <https://www.srf.ch/sport/eishockey/spengler-cup/1-5-im-spengler-cup-halbfinal-tigers-beissen-sich-an-den-college-boys-die-zaehne-aus>
  - … 48 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 50 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 1 unseen in-window item(s)
  - 2026-12-30 Swissmedic – Boehringer Ingelheim (Schweiz) GmbH ruft die Charge 501194A von Jardiance Met, Filmtabletten 5mg/1000 mg bis auf Stufe Patient vom Markt zurück <https://www.admin.ch/de/newnsb/PUyjBJIbJrak>
notes …6-12-18 2026-12-18: listing page renders titles only; the release id is in the raw HTML (url subcommand), href /de/newnsb/<id>, then extract https://www.admin.ch/de/newnsb/<id> reads the release whole

## it-connect — IT-Connect (it-connect.fr) [standard/active, new, lookback 50 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 19 unseen in-window item(s) · the 9 with a security word in the title lead, newest first within each group
  - 2026-12-30 VMware vCenter : une faille corrigée mi-décembre est désormais exploitée (CVE-2026-149566) <https://www.it-connect.fr/vmware-vcenter-cve-2026-149566-faille-exploitee/> [covered? CVE-2026-149566 → 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce (publisher not cited, dated after its last update)]
  - 2026-12-30 Des milliers d’iPhone infectés : le malware P7 cache ses serveurs dans les logos de Nike et Facebook <https://www.it-connect.fr/malware-p7-iphone-logos-nike-facebook/>
  - 2026-12-30 La fondation Apache piratée à cause d’une démo en ligne avec un accès administrateur <https://www.it-connect.fr/fondation-apache-piratage-demo-syncope-cve-2026-149407/>
  - 2026-12-30 Assemblée nationale : le site piraté, 35 millions d’enregistrements seraient en vente <https://www.it-connect.fr/assemblee-nationale-piratage-0xruby/>
  - 2026-12-30 QEMU : cette faille permet de s’échapper d’une VM et menace Proxmox VE, KVM et les VPS (CVE-2026-137688) <https://www.it-connect.fr/qemu-cve-2026-137688-proxmox-evasion-vm/> [covered? CVE-2026-137688 → 2026-12-24/cve-2026-137688-qemu-vhost-net-use-after-free-lets-guest (publisher not cited, dated after its last update); proxmox ve → 2026-12-23/proxmox-ve-advisories-of-december-pam-login-ticket-flaw (publisher not cited, dated after its last update)]
  - 2026-12-29 PaperCut NG/MF : sept failles corrigées en urgence face à des attaques automatisées par IA <https://www.it-connect.fr/papercut-ng-mf-failles-cve-2026-160619-160620/> [covered? CVE-2026-160619 → 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing (publisher not cited, dated after its last update); papercut ng → 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication (publisher not cited, dated after its last update)]
  - 2026-12-29 BunkerBuster : une faille du noyau Linux rend accessibles des services bloqués par le pare-feu <https://www.it-connect.fr/bunkerbuster-cve-2026-157642-faille-noyau-linux/>
  - 2026-12-29 GLPI : la CISA alerte sur deux failles exploitées, dont une corrigée en 2020 <https://www.it-connect.fr/glpi-failles-exploitees-cisa-cve-2026-52728/>
  - 2026-12-29 Citrix Endpoint Management piraté : les clients Cloud doivent renouveler tous leurs secrets <https://www.it-connect.fr/citrix-endpoint-management-cyberattaque-cve-2026-90436/> [covered? CVE-2026-90436 → 2026-12-29/citrix-endpoint-management-cloud-breached-through-apache (publisher not cited, dated after its last update); CVE-2026-90436 → 2026-12-26/cve-2026-103052-rsa-authentication-manager-ct-kip (publisher not cited, dated after its last update)]
  - 2026-12-31 Chiffrement : la NSA nomme les algorithmes fragilisés par l’IA, dont P-256 et Ed25519 <https://www.it-connect.fr/nsa-algorithmes-fragilises-p-256-ed25519/>
  - 2026-12-30 Windows 11 : un technicien du support Microsoft aurait utilisé un crack pour activer le PC d’un client <https://www.it-connect.fr/support-microsoft-crack-windows-11-massgrave/>
  - 2026-12-30 Nouvel An chez GoDeal24 : Office 2024 Standard à 20.99€ et Windows 11 Pro à 12.25€ <https://www.it-connect.fr/bon-plan-licences-godeal24-windows-office-logiciels/>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items it-connect`
notes …>`. (2026-10-03T0404Z-intel) | 2026-12-29 (2026-12-29T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-29T0355Z-intel; sources.promotion_due)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 50 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 10 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-30 Cyberattaque: la Ville de Lausanne confirme un vol de données personnelles <https://www.rts.ch/info/regions/vaud/2026/article/cyberattaque-la-ville-de-lausanne-confirme-un-vol-de-donnees-personnelles-29462307.html?rts_source=rss_t>
  - 2026-12-30 La cabane de l'A Neuve (VS) fermée à cause de sa toiture et de lacunes de sécurité <https://www.rts.ch/info/regions/valais/2026/article/cabane-de-l-a-neuve-le-canton-du-valais-ordonne-sa-fermeture-29462707.html?rts_source=rss_t>
  - 2026-12-30 Les chasseurs neuchâtelois lancent un référendum contre l'interdiction de chasser le lièvre et la bécasse <https://www.rts.ch/info/regions/neuchatel/2026/article/lievre-et-becasse-a-neuchatel-les-chasseurs-lancent-un-referendum-29462583.html?rts_source=rss_t>
  - 2026-12-30 SolidaritéS lance Dimitri Paratte dans la course à la succession du PLR Laurent Favre <https://www.rts.ch/info/regions/neuchatel/2026/article/neuchatel-dimitri-paratte-candidat-a-la-succession-de-laurent-favre-29462402.html?rts_source=rss_t>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 50 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 5 unseen in-window item(s)
  - 2026-12-30 Wie das Drama von Crans-Montana die Beziehungen zwischen der Schweiz und Italien ins Wanken brachte <https://www.swissinfo.ch/ger/schweizer-politik/wie-das-drama-von-crans-montana-die-beziehungen-zwischen-der-schweiz-und-italien-ins-wanken-brachte/92604773?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-29 Nach US-Angriff auf Kuba: Die Schweiz wäre zur Vermittlung bereit <https://www.swissinfo.ch/ger/schweizer-diplomatie/nach-us-angriff-auf-kuba-die-schweiz-w%c3%a4re-zur-vermittlung-bereit/92610258?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-29 Schweizer Innovationen 2026: vom nachhaltigen Flugtreibstoff bis zur Schallwellen-Drohne <https://www.swissinfo.ch/ger/spitzenforschung/schweizer-innovationen-2026-vom-nachhaltigen-flugtreibstoff-bis-zur-schallwellen-drohne/92610290?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items swissinfo-ger`
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## nextgov-fcw — Nextgov/FCW (US federal cybersecurity reporting) [standard/active, new, lookback 50 h, rss, rel B]
url https://www.nextgov.com/cybersecurity/ · feed https://www.nextgov.com/rss/cybersecurity/
probe: new, 4 unseen in-window item(s)
  - 2026-12-30 US officials detail cryptography most at risk from recent AI labs’ discoveries <https://www.nextgov.com/cybersecurity/2026/12/us-officials-detail-cryptography-most-risk-recent-ai-labs-discoveries/418028/>
  - 2026-12-30 Cyber experts saw AI threats coming in 2026 — here’s what they expect in the new year <https://www.nextgov.com/cybersecurity/2026/12/cyber-experts-saw-ai-threats-coming-2026-heres-what-they-expect-new-year/418024/>
  - 2026-12-30 Roll Call and other US websites infected with code linked to iPhone hacking tools, research says <https://www.nextgov.com/cybersecurity/2026/12/roll-call-and-other-us-websites-infected-code-linked-iphone-hacking-tools-research-says/418019/>
  - 2026-12-29 The new face of cyber intruders <https://www.nextgov.com/cybersecurity/2026/12/new-face-cyber-intruders/418016/>
notes … probed. | 2026-11-21 (2026-11-21T0355Z-intel): S4: `feed https://www.nextgov.com/rss/cybersecurity/ 15` returns dated items and `extract` reads articles; rss_url set and fetch_method switched to rss.

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 50 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 179 unseen in-window item(s) · the 12 with a security word in the title lead, newest first within each group
  - 2026-12-30 Magic Pass von Cyberangriff betroffen <https://www.cash.ch/news/magic-pass-von-cyberangriff-betroffen-995606>
  - 2026-12-30 Premier: Grosse Welle von Cyberangriffen trifft Frankreich <https://www.cash.ch/news/premier-grosse-welle-von-cyberangriffen-trifft-frankreich-995594>
  - 2026-12-30 Frankreich im Visier von Hackern - «Welle von Cyberangriffen von beispiellosem Ausmass und beispielloser Intensität» <https://www.cash.ch/news/top-news/frankreich-im-visier-von-hackern-welle-von-cyberangriffen-von-beispiellosem-ausmass-und-beispielloser-intensitat-995569>
  - 2026-12-30 Cyberangriff auf Mobiliar betrifft knapp 700'000 Kunden <https://www.cash.ch/news/cyberangriff-auf-mobiliar-betrifft-knapp-700000-kunden-995552>
  - 2026-12-30 Chef der deutschen Finanzaufsicht warnt vor wachsender Cyberbedrohung <https://www.cash.ch/news/chef-der-deutschen-finanzaufsicht-warnt-vor-wachsender-cyberbedrohung-995548>
  - 2026-12-30 Mobiliar: Knapp 700'000 Kunden von Cyberattacke betroffen <https://www.cash.ch/news/top-news/mobiliar-knapp-700000-kunden-von-cyberattacke-betroffen-995538>
  - 2026-12-30 Stadt Lausanne bestätigt Datendiebstahl nach Cyberangriff <https://www.cash.ch/news/stadt-lausanne-bestatigt-datendiebstahl-nach-cyberangriff-995532>
  - 2026-12-30 Mobiliar: Cyberangriff auf 700'000 Kunden <https://www.cash.ch/news/mobiliar-cyberangriff-auf-700000-kunden-995517>
  - 2026-12-29 Google: Hacker erbeuten Softwarecode von zwei KI-Modellen <https://www.cash.ch/news/google-hacker-erbeuten-softwarecode-von-zwei-ki-modellen-995424>
  - 2026-12-29 Google: Hacker stiehlt Code von zwei KI-Modellen <https://www.cash.ch/news/top-news/google-hacker-stiehlt-code-von-zwei-ki-modellen-995392>
  - 2026-12-29 Nach Cyber-Drohungen: Drei niederländische Banken sperren Online-Dienste <https://www.cash.ch/news/top-news/nach-cyber-drohungen-drei-niederlandische-banken-sperren-online-dienste-995365>
  - 2026-12-29 Hacker stehlen über eine Million Daten bei Datasport <https://www.cash.ch/news/top-news/hacker-stehlen-uber-eine-million-daten-bei-datasport-995288>
  - … 167 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, new, lookback 50 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen · recipe `sitemap https://www.bs.ch/medienmitteilungen --prefix https://www.bs.ch/medienmitteilungen/`
probe: new, 4 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Revokation der Öffentlichkeitsfahndung vom 28. Dezember 2026 Justiz- und Sicherheitsdepartement Die unbekannte verstorbene Frau konnte identifiziert werden. Die Kantonspolizei Basel-Stadt bedankt sich <https://www.bs.ch/medienmitteilungen/jsd/2026-revokation-der-oeffentlichkeitsfahndung-vom-28-dezember-2026>
  -  Vogelgrippe: Basel-Stadt wird Kontrollgebiet Gesundheitsdepartement Aufgrund von positiven Vogelgrippe-Fällen bei Wildvögeln in Teilen der Schweiz verschärft das Bundesamt für Lebensmittelsicherheit u <https://www.bs.ch/medienmitteilungen/gd/2026-vogelgrippe-basel-stadt-wird-kontrollgebiet>
  -  Vorschau auf die Januarsession des Grossen Rates Grosser Rat Der Grosse Rat beschliesst in der Januarsession über gelockerte Bauvorschriften für Anbauten in Blockrandbebauungen und für Dachaufstockung <https://www.bs.ch/medienmitteilungen/grosser-rat/2026-vorschau-auf-die-januarsession-des-grossen-rates>
  -  Elf Personen wegen Taschen- und Trickdiebstahl festgenommen Justiz- und Sicherheitsdepartement Der vorweihnachtliche Trubel bietet Dieben gute Gelegenheiten. Ob im Gedränge des öffentlichen Verkehrs, <https://www.bs.ch/medienmitteilungen/jsd/2026-elf-personen-wegen-taschen-und-trickdiebstahl-festgenommen>
notes …ct` per item (S2). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the listing's release links read as an undated sitemap (24 items).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 50 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 7 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Zum 14. Mal wendet sich Ministerpräsident Woidke in seiner Neujahrsansprache an die Brandenburger. Die Tesla-Investitionen und die neue Medizin-Uni sieht er positiv, gleichtzeitig dankt er den Mensche <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-woidke-neujahrsansprache-arbeitsplaetze-gesundheit.html>
  -  Neujahrsansprache Wegner ruft zum Zusammenhalt auf <https://www.rbb24.de/politik/beitrag/2026/12/berlin-wegner-neujahrsansprache-antisemitismus-wohnungsneubau.html>
  -  Führerschein in Brandenburg Crumbach will Übungsfahrten mit Eltern trotz Kritik erlauben <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-fuehrerschein-eltern-uebungsfahrten-privatauto-kritik-laienausbildung.html>
  -  Berliner Landespolitik 2026 Strom weg, Macht weg, Daten weg In der Berliner Landespolitik geht das wildeste Jahr seit Jahrzehnten zu Ende. Mit Blackouts im wörtlichen und übertragenen Sinne. Mit Cyber <https://www.rbb24.de/politik/beitrag/2026/12/landespolitik-berlin-jahresrueckblick-2026-stromausfall-wahl-hackerangriff-wegner-eralp.html>
  -  Strecke Berlin-Kostrzyn Bund gibt keine Finanzierungszusage für Ausbau der Ostbahn <https://www.rbb24.de/politik/beitrag/2026/12/bund-keine-finanzierungszusage-fuer-ostbahn-ausbau.html>
  -  Am 29. Dezember 1991 trat das Gesetz über die Unterlagen des Staatssicherheitsdienstes der ehemaligen DDR in Kraft. Millionen Bürger haben seitdem Akteneinsicht genommen. Zum Jubiläum müssen sie dafür <https://www.rbb24.de/politik/beitrag/2026/12/35-jahre-stasi-unterlagen-gesetz-wartezeiten-einsicht.html>
  -  Fördergeldaffäre 2.0? Warum im Kampf gegen Antisemitismus 2026 wieder Millionen liegen blieben Bislang unveröffentlichte Akten zeigen, was hinter den Kulissen der Berliner Mittelvergabe passierte und <https://www.rbb24.de/politik/beitrag/2026/12/berlin-kultur-verwaltung-foerdergeld-vergabe-antisemitismus-abraham-geiger-kolleg.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 50 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 40 unseen in-window item(s) · the feed reaches back only to 2026-12-29T21:24Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-30 Neue Welle von Cyberangriffen trifft Frankreich <https://www.tagesschau.de/ausland/europa/frankreich-cyberangriffe-100.html>
  - 2026-12-31 Kalifornien kämpft mit Sturzfluten und Sturmböen <https://www.tagesschau.de/ausland/amerika/kalifornien-sturm-102.html>
  - 2026-12-31 UNHCR-Statistik für 2026: Tausende Vermisste und Tote auf Fluchtrouten über das Meer <https://www.tagesschau.de/ausland/amerika/fluchtroute-meer-tote-unhcr-100.html>
  - 2026-12-31 Neujahrsansprache von Merz: "Mit Selbstbewusstsein auch die Erfolge sehen" <https://www.tagesschau.de/inland/innenpolitik/neujahrsansprache-merz-100.html>
  - … 36 more: `python3 tools/plan_sweep.py <run-id> --items tagesschau`
notes …notifications, Bundestag, supermarket refrigeration wave); RSS https://www.tagesschau.de/xml/rss2/ reads direct and article pages read with extract. Candidate: promote to active after 3 contributing runs. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## cert-agid — CERT-AGID (Italian public-administration CERT) [standard/candidate, new, lookback 50 h, bridge, rel A]
url https://cert-agid.gov.it/news/ · feed https://cert-agid.gov.it/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-30 Contrasto comportamentale agli attacchi agentici <https://cert-agid.gov.it/news/contrasto-comportamentale-agli-attacchi-agentici/>
  - 2026-12-29 Falsa attivazione SPID: un kit multi-banca con operatore ruba le credenziali di home banking <https://cert-agid.gov.it/news/falsa-attivazione-spid-un-kit-multi-banca-con-operatore-ruba-le-credenziali-di-home-banking/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 50 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 14 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items watson-ch-digital` lists them) · the 10 with a security word in the title lead, newest first within each group
  - 2026-12-30 Magic Pass von Cyberangriff betroffen <https://www.watson.ch/wirtschaft/schweiz/465560396-magic-pass-von-cyberangriff-betroffen>
  - 2026-12-30 Hacker erbeutet zwei KI-Modelle von Google – die Folgen könnten gravierend sein <https://www.watson.ch/digital/google/234079225-hacker-erbeutet-ki-modelle-von-google-folgen-koennten-gravierend-sein>
  - 2026-12-30 Cyber-Alarm bei Schweizer Kreditkarten-Anbieter: Viseca stellt Online-Service temporär ein <https://www.watson.ch/schweiz/digital/800949058-cyber-alarm-bei-kreditkarten-anbieter-viseca-stellt-online-service-ein>
  - 2026-12-30 Cyberangriff auf den Mieterverband: Auch IBAN-Nummern gestohlen <https://www.watson.ch/schweiz/digital/950065255-cyberangriff-auf-den-mieterverband-auch-iban-nummern-gestohlen>
  - 2026-12-30 Premier: Grosse Welle von Cyberangriffen trifft Frankreich <https://www.watson.ch/digital/international/204820834-grosse-welle-von-cyberangriffen-trifft-frankreich>
  - 2026-12-30 Lausanne bestätigt Datendiebstahl und wird erpresst <https://www.watson.ch/schweiz/digital/851931777-lausanne-bestaetigt-datendiebstahl-und-wird-erpresst>
  - 2026-12-30 Cyberangriff auf die Mobiliar viel schlimmer als befürchtet: 700'000 Kunden betroffen <https://www.watson.ch/schweiz/digital/786504144-cyberangriff-auf-mobiliar-schlimmer-als-befuerchtet-700-000-kunden-betroffen>
  - 2026-12-29 Bund warnt: Cyberkriminelle verbreiten Schadsoftware über Rechnungs-Links <https://www.watson.ch/schweiz/digital/534270110-bund-warnt-cyberkriminelle-verbreiten-schadsoftware-ueber-rechnungs-links>
  - 2026-12-29 Stiftung für Konsumentenschutz: Datenleck im Newsletter-System <https://www.watson.ch/schweiz/digital/377824613-stiftung-fuer-konsumentenschutz-datenleck-im-newsletter-system>
  - 2026-12-29 Ein Hackerangriff trifft Millionen – und kaum jemand kennt die Firma dahinter <https://www.watson.ch/digital/best-of-watson/850452322-ein-hackerangriff-trifft-millionen-kaum-jemand-kennt-die-firma-dahinter>
  - 2026-12-30 Huawei: «Noch lange» mit Engpässen bei KI-Chips zu rechnen <https://www.watson.ch/wirtschaft/digital/611641742-huawei-noch-lange-mit-engpaessen-bei-ki-chips-zu-rechnen>
  - 2026-12-29 BYD rüstet Fahrassistenten in Millionen Autos kostenlos auf <https://www.watson.ch/digital/auto/219044437-byd-ruestet-fahrassistenten-in-millionen-autos-kostenlos-auf>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items watson-ch-digital`
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 50 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-30 Chloé mischt die Karten neu <https://onlinereports.ch/a/kolumne-achtung-satire-chloe-mischt-die-karten-neu>
  - 2026-12-30 Noch steht die Welt: Prosit 2027! <https://onlinereports.ch/a/neujahrsgedicht-noch-steht-die-welt-prosit-2027>
  - 2026-12-29 Die 13. AHV für die Gemeinden <https://onlinereports.ch/a/glosse-die-13-ahv-fuer-die-gemeinden>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 50 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 17 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Bellinzona «Mettiamo fine all'assedio»: 200 in piazza per Cuba <https://www.cdt.ch/news/ticino/mettiamo-fine-allassedio-200-in-piazza-per-cuba-448500>
  -  Bellinzona «Sospendere subito l'eliminazione di posteggi nel centro storico» <https://www.cdt.ch/news/ticino/sospendere-subito-leliminazione-di-posteggi-nel-centro-storico-448471>
  -  Lugano «Natale Insieme 2026»: a Pregassona una festa di solidarietà e condivisione <https://www.cdt.ch/news/ticino/natale-insieme-2026-a-pregassona-una-festa-di-solidarieta-e-condivisione-448472>
  -  Milano La Corte dei Conti: «La tassa sulla salute dei frontalieri è obbligatoria, bisogna pagarla» <https://www.cdt.ch/news/ticino/la-corte-dei-conti-la-tassa-sulla-salute-dei-frontalieri-e-obbligatoria-bisogna-pagarla-448468>
  -  Tenero-Contra Auto precipitata in un dirupo la Vigilia di Natale, le foto del recupero <https://www.cdt.ch/news/ticino/auto-precipitata-in-un-dirupo-la-vigilia-di-natale-le-foto-del-recupero-448465>
  -  Città Lido San Domenico, la Lega: «Un'altra occasione persa» <https://www.cdt.ch/news/ticino/lido-san-domenico-la-lega-unaltra-occasione-persa-448451>
  -  Curiosità Trova l'errore: un nuovo paese nel Mendrisiotto? <https://www.cdt.ch/news/ticino/trova-lerrore-un-nuovo-paese-nel-mendrisiotto-448446>
  -  Lugano Sempre più vetrine vuote sul trafficato Corso Elvezia <https://www.cdt.ch/news/ticino/sempre-piu-vetrine-vuote-sul-trafficato-corso-elvezia-448412>
  -  Retrospettiva Fine dell'era Lombardi, Giro d'Italia e AIL Arena: lo sport in Ticino, nel 2026, si è superato <https://www.cdt.ch/news/ticino/fine-dellera-lombardi-giro-ditalia-e-ail-arena-lo-sport-in-ticino-nel-2026-si-e-superato-448414>
  -  Lugano Lido San Domenico, «si è persa un’ottima occasione» <https://www.cdt.ch/news/ticino/lido-san-domenico-si-e-persa-unottima-occasione-448483>
  -  In grafica Influenza, il Ticino è il cantone più colpito <https://www.cdt.ch/news/ticino/influenza-il-ticino-e-il-cantone-piu-colpito-448477>
  -  Retrospettiva Un anno di profondo dolore, tra femminicidi e lacrime infinite <https://www.cdt.ch/news/ticino/un-anno-di-profondo-dolore-tra-femminicidi-e-lacrime-infinite-448403>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items cdt-ch-ticino`
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 50 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 156 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-30 Fahndung nach Olga (23): Prorussische Hacker attackierten die Schweiz <https://www.20min.ch/story/noname05716-fahndung-nach-olga-23-hackergruppe-griff-auch-die-schweiz-an-103694416>
  - 2026-12-30 Notvorrat und Gaskocher: Schweizer rüsten sich wegen Hacking-Welle <https://www.20min.ch/story/hacking-welle-gaskocher-notvorrat-strom-schweizer-ruesten-sich-fuer-die-krise-103693543>
  - 2026-12-29 Volg: Website wegen Cyberbedrohung vorübergehend offline genommen <https://www.20min.ch/story/cyberbedrohungslage-volg-website-wegen-angriffswelle-praeventiv-offline-genommen-103693387>
  - 2026-12-31 Metas KI-Chef Alexandr Wang entschuldigt sich für Aussagen über Menschen <https://www.20min.ch/story/alexandr-wang-menschen-sind-so-dumm-jetzt-entschuldigt-sich-metas-ki-chef-103694561>
  - 2026-12-31 Hirnentzündung: Lars (8) spricht nach über sechs Wochen erstes Wort <https://www.20min.ch/story/nach-hirnentzuendung-ein-wunder-lars-8-spricht-sein-erstes-wort-seit-wochen-103694576>
  - 2026-12-31 Silvester-Bräuche weltweit: Von roten Unterhösli bis zum Grossputz <https://www.20min.ch/story/silvester-braeuche-weltweit-von-roten-unterhoesli-bis-zum-grossputz-103694028>
  - … 150 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 194 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: failed — upstream HTTP 473
notes …18 platform review: kept. HTTP 473 on 2026-12-18 after a good read on 2026-12-17, a transient refusal, so the record stays a candidate. | 2026-12-20 S2 on the 12-20 fire: ag.ch answers HTTP 473 on every transport, the canton's own status for unavailability, and its notice says its applications are unavailable over the holidays. Not a fetch defect: re-probe from 2027-01-05 before changing anything.

## asd-acsc-alerts — ASD's Australian Cyber Security Centre (cyber.gov.au), alerts and advisories [standard/active, rotation, lookback 50 h, bridge, rel A]
url https://www.cyber.gov.au/alerts-and-advisories · recipe `extract https://www.cyber.gov.au/alerts-and-advisories`
notes … the Australian government-sector incidents of this fire (Tasmania, Attorney-General's Department) had no vector, so nothing published from it yet. | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-10-09T0255Z-intel; sources.promotion_due)

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 50 h, webfetch, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml
probe: failed — feed unreadable: direct=(Connection reset by peer), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …2026-12-28T0355Z-intel: the feed recipe reset the direct connection twice and the reader pool is empty; items were read with WebFetch. Intermittent transport fault, not content death, so not demoted; re-probe at the next fire. | 2026-12-29 2026-12-29T0355Z-intel: direct transport resets or answers HTTP 400, WebFetch reads the feed (tested twice, newest item 2026-12-21), so fetch_method is webfetch

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, rotation, lookback 50 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: invalid/revoked (HTTP 401) — )
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …the dated feed https://dcod.ch/feed/ (15 items); rss_url now pinned. Still an aggregator: pivot to the originating primary before citing. | 2026-10-22 (S2): HTTP 503 on the feed and the homepage on 2026-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 50 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

## edpb — European Data Protection Board [standard/active, rotation, lookback 50 h, bridge, rel A]
url https://www.edpb.europa.eu/news/news_en · feed https://www.edpb.europa.eu/rss.xml
probe: failed — feed unreadable via both transports: direct=(https://www.edpb.europa.eu/rss.xml serves an HTML page, not a feed); jina=(reader proxy failed: key …3M7yQg: balance exhausted (HTTP 402); key …BL1ygD: balance exhausted (HTTP )
notes … the page header; `url https://www.edpb.europa.eu/news/news_en` returns the dated items. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-11-26). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## govcert-at — GovCERT Austria [standard/active, rotation, lookback 50 h, bridge, rel A]
url https://www.govcert.gv.at/en/
notes …-tier source 'cert-at'. fetch_method corrected to webfetch. Not demoted: a content-model correction, not a transport failure. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## latele-ch — La Télé (latele.ch) [standard/candidate, rotation, lookback 50 h, bridge, rel C]
url https://latele.ch/articles
notes …Added 2026-12-12T0356Z-intel: carries Keystone-ATS dispatches and the canton of Neuchâtel's own statements (Neuchâtel shutdown 2026-12-09 and follow-ups); article pages read with extract, some headline URLs do not resolve through news-resolve. | 2026-12-13 general-news regional press: the listing has no security vocabulary by design, scope set to general-news (2026-12-13 health sweep)

## lupa-cz — Lupa.cz (Czech IT and security trade press) [standard/candidate, rotation, lookback 50 h, bridge, rel C]
url https://www.lupa.cz/aktuality/ · recipe `extract https://www.lupa.cz/aktuality/`
notes …ntry, since the DIA notice it replaced returns 404. Peer-government incident coverage for central Europe, Czech-language article pages read with extract. | 2026-12-13 general-news Czech IT trade press: the content check finds no security vocabulary on the listing, so the scope is general-news (2026-12-13 health sweep) | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 50 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press closes `slice.S4.md` and is S4's alone: leave its headlines to S4. Use your own `news-search` for a named lead or a term your records raise, and claim a story before you drill it.

# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, as your slice's authority and regional press records report them? The planner's home-country press sweep closing `slice.S4.md` is S4's alone (v4.146: on 2026-12-19 both agents drilled the same three stories from it): leave its headlines to S4, use `news-search` in DE/FR/IT only for a named lead or a term your own records raise, and claim a story before you drill it. What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 46 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 8 unseen in-window item(s)
  - 2026-12-21 Datenlecks: Millionenschwere Einigung von AT&T mit FCC und US-Bundesstaaten <https://www.heise.de/news/Datenlecks-Millionenschwere-Einigung-von-AT-T-mit-FCC-und-US-Bundesstaaten-11568824.html>
  - 2026-12-21 Urteil: Keine Ende-zu-Ende-Pflicht bei Rechnungen <https://www.heise.de/news/Urteil-Keine-Ende-zu-Ende-Pflicht-bei-Rechnungen-11568622.html>
  - 2026-12-21 EZB-Bankenaufsicht rät wegen Cyberangriffen zu einem Bargeldvorrat <https://www.heise.de/news/EZB-Bankenaufsicht-raet-wegen-Cyberangriffen-zu-einem-Bargeldvorrat-11568676.html>
  - 2026-12-21 FISA Section 702: US-Senat verlängert umstrittenes NSA-Überwachungsgesetz <https://www.heise.de/news/FISA-Section-702-US-Senat-verlaengert-umstrittenes-NSA-Ueberwachungsgesetz-11568668.html>
  - 2026-12-21 EUDI-Wallet d-you: Bundesregierung reagiert auf Bedrohungen für Verschlüsselung <https://www.heise.de/news/EUDI-Wallet-d-you-Bundesregierung-reagiert-auf-Bedrohungen-fuer-Verschluesselung-11568380.html>
  - 2026-12-21 Single-Sign-on-System Keycloak: Lücke ermöglicht Kontoübernahme <https://www.heise.de/news/Single-Sign-on-System-Keycloak-Luecke-ermoeglicht-Kontouebernahme-11568152.html> [covered? keycloak → 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering (publisher not cited, dated after its last update)]
  - 2026-12-21 Datenlecks bei IKEA, mydealz, Yodeck, Eurostar und Native Instruments <https://www.heise.de/news/Datenlecks-bei-IKEA-mydealz-Yodeck-Eurostar-und-Native-Instruments-11567912.html>
  - 2026-12-21 Angriffe auf Schwachstellen in Mitel MiCollab und Acronis Backup <https://www.heise.de/news/Angriffe-auf-Schwachstellen-in-Mitel-MiCollab-und-Acronis-Backup-11567506.html> [covered? mitel micollab → 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (publisher not cited, dated after its last update); acronis → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher not cited, dated after its last update)]
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Hausmitteilung: Festtage bei Inside IT <https://www.inside-it.ch/hausmitteilung-festtage-bei-inside-it-20261221>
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
probe: new, 9 unseen in-window item(s)
  - 2026-12-21 Rilevata vulnerabilità in prodotti CAREL <https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-prodotti-carel>
  - 2026-12-21 Risolte vulnerabilità in prodotti JetBrains <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-jetbrains-8>
  - 2026-12-21 Kubernetes: disponibili PoC per le CVE-2026-153059 e CVE-2026-153060 <https://www.acn.gov.it/portale/w/kubernetes-disponibili-poc-per-le-cve-2026-153059-e-cve-2026-153060>
  - 2026-12-21 Red Hat: disponibile PoC per lo sfruttamento della CVE-2026-127227 in Keycloak <https://www.acn.gov.it/portale/w/red-hat-disponibile-poc-per-lo-sfruttamento-della-cve-2026-127227-in-keycloak> [covered? CVE-2026-127227 → 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering (publisher not cited, dated after its last update)]
  - 2026-12-21 Risolte vulnerabilità in Craft CMS <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-craft-cms-6>
  - 2026-12-21 Risolte vulnerabilità in HPE iLO 7 <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-hpe-ilo-7>
  - 2026-12-21 Risolta vulnerabilità in NextCloud Server <https://www.acn.gov.it/portale/w/risolta-vulnerabilita-in-nextcloud-server>
  - 2026-12-21 Aggiornamenti di sicurezza ConnectWise <https://www.acn.gov.it/portale/w/aggiornamenti-di-sicurezza-connectwise>
  - 2026-12-21 Aggiornamenti di sicurezza Mitel <https://www.acn.gov.it/portale/w/aggiornamenti-di-sicurezza-mitel-1>
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 26 h, webfetch, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 13 unseen in-window item(s) · the 12 with a security word in the title lead, newest first within each group
  - 2026-12-22 Apple corrige une faille zero-day de l’iPhone soupçonnée d’avoir été exploitée dans des cyberattaques ciblées <https://www.cyberattaque.org/apple-corrige-une-faille-zero-day-de-liphone-soupconnee-davoir-ete-exploitee-dans-des-cyberattaques-ciblees/>
  - 2026-12-22 Cyberattaque contre CominGaïa : des pièces d’identité et des IBAN mis en vente <https://www.cyberattaque.org/cyberattaque-contre-comingaia-des-pieces-didentite-et-des-iban-mis-en-vente/>
  - 2026-12-21 Apple visé par une cyberattaque : des plans confidentiels de ses derniers produits exposés <https://www.cyberattaque.org/cyberattaque-apple-ransomware-safepay/>
  - 2026-12-21 Helios, la filiale de Younited, coupe l’accès aux comptes après une cyberattaque <https://www.cyberattaque.org/helios-la-filiale-de-younited-coupe-lacces-aux-comptes-apres-une-cyberattaque/>
  - 2026-12-21 Opper au cœur d’une cyberattaque touchant plus de 100 journaux <https://www.cyberattaque.org/opper-au-coeur-dune-cyberattaque-touchant-plus-de-100-journaux/>
  - 2026-12-21 Charlie Hebdo confirme une fuite de données personnelles de ses lecteurs <https://www.cyberattaque.org/charlie-hebdo-confirme-une-fuite-de-donnees/>
  - 2026-12-21 Fnac Darty confirme une cyberattaque : les données de ses clients en fuite <https://www.cyberattaque.org/fnac-darty-confirme-une-cyberattaque/>
  - 2026-12-21 Carrefour confirme une cyberattaque en Belgique : les données des clients du programme de fidélité exposées <https://www.cyberattaque.org/apres-e-leclerc-les-cartes-de-fidelite-de-carrefour-belgique-visees-par-une-cyberattaque/>
  - 2026-12-21 Carte de presse : les données personnelles des journalistes français en fuite <https://www.cyberattaque.org/ccijp-fuite-de-donnees-des-journalistes-francais-cyberattaque/>
  - 2026-12-21 Une cyberattaque chez Shelly menace la confidentialité des maisons connectées <https://www.cyberattaque.org/une-cyberattaque-chez-shelly-menace-la-confidentialite-des-maisons-connectees/>
  - 2026-12-21 Cyberattaque chez Bolttech : les clients de la Fnac, Back Market et 14 autres enseignes concernés <https://www.cyberattaque.org/cyberattaque-chez-bolttech-les-clients-de-la-fnac-back-market-et-14-autres-enseignes-concernes/>
  - 2026-12-21 Contrôle technique : 670 000 enregistrements d’automobilistes menacés de fuite en Savoie <https://www.cyberattaque.org/auto-controle-savoyard-670000-enregistrements-menaces-de-fuite/>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items cyberattaque-org`
notes … of 2026-12-12 and 2026-12-13, French incident news, current and on topic. | 2026-12-18 2026-12-18: WebFetch of the feed works (10 items of 2026-12-17); in-container transports reset, recipe unchanged

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-21 AI-Hulud détourne les agents IA pour voler des accès GitHub <https://dcod.ch/2026/12/21/ai-hulud-agents-ia-github/>
  - 2026-12-21 Vaud présente sa stratégie de cybersécurité en trois axes <https://dcod.ch/2026/12/21/canton-de-vaud-strategie-cybersecurite/>
  - 2026-12-21 Failles & zero-day : 12 vulnérabilités critiques du 21 décembre 2026 (dont Cisco ASA) <https://dcod.ch/2026/12/21/failles-zero-day-21-decembre-2026/>
  - 2026-12-21 Expresso 21.12 : Le Sénat américain adopte des contrôles d’export <https://dcod.ch/2026/12/21/expresso-21-decembre-2026/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 26 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 11 unseen in-window item(s)
  - 2026-12-21 Le PDG de Microsoft alerte sur le coût croissant de la cybersécurité face à l'IA <https://www.lemondeinformatique.fr/cybersecurite-conformite/le-pdg-de-microsoft-alerte-sur-le-cout-croissant-de-la-cybersecurite-face-a-l-ia>
  - 2026-12-21 Avec GPT-Ada, OpenAI réserve ses modèles d'IA de pointe à des partenaires sélectionnés <https://www.lemondeinformatique.fr/donnees-ia/avec-gpt-ada-openai-reserve-ses-modeles-d-ia-de-pointe-a-des-partenaires-selectionnes>
  - 2026-12-21 Fnac Darty victime d'une cyberattaque : les données personnelles de clients dérobées <https://www.lemondeinformatique.fr/cybersecurite-conformite/fnac-darty-victime-d-une-cyberattaque-les-donnees-personnelles-de-clients-derobees>
  - 2026-12-21 Yann LeCun, Clément Delangue et Elon Musk contestent les restrictions de Claude sur la recherche en IA <https://www.lemondeinformatique.fr/donnees-ia/les-restrictions-de-claude-sur-la-recherche-en-ia-provoquent-une-levee-de-boucliers>
  - 2026-12-21 Puces IA : le Sénat américain renforce les contrôles à l'export après l'affaire Nvidia <https://www.lemondeinformatique.fr/cybersecurite-conformite/puces-ia-le-senat-americain-renforce-les-controles-a-l-export-apres-l-affaire-nvidia>
  - 2026-12-21 Cyberattaques du week-end : le préjudice d'Arkéa réévalué à 220 M€ <https://www.lemondeinformatique.fr/cybersecurite-conformite/cyberattaques-du-week-end-le-prejudice-d-arkea-reevalue-a-220-m>
  - 2026-12-21 Bouygues Telecom, Free et Orange officialisent le rachat de SFR pour 20,35 Md€ <https://www.lemondeinformatique.fr/it-direction/bouygues-telecom-free-et-orange-officialisent-le-rachat-de-sfr-pour-20-35-md>
  - 2026-12-21 Nscale : un effondrement partiel fragilise le chantier de son datacenter destiné à Anthropic <https://www.lemondeinformatique.fr/infrastructure-cloud/nscale-un-effondrement-partiel-fragilise-le-chantier-de-son-datacenter-destine-a-anthropic>
  - 2026-12-21 Anthropic dévoile Rattle, un langage pour vérifier le code généré par l'IA <https://www.lemondeinformatique.fr/donnees-ia/anthropic-devoile-rattle-un-langage-pour-verifier-le-code-genere-par-l-ia>
  - 2026-12-21 Microsoft avance de deux ans son calendrier post-quantique <https://www.lemondeinformatique.fr/cybersecurite-conformite/microsoft-avance-de-deux-ans-son-calendrier-post-quantique>
  - 2026-12-21 Quand les agents IA d'OpenAI commencent à faire société <https://www.lemondeinformatique.fr/donnees-ia/quand-les-agents-ia-d-openai-commencent-a-faire-societe>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-21T14:30Z: read the listing for what the source published between the lookback start and then · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-21 Dutch gift card disruption expected to last into January after cyberattack <https://nltimes.nl/2026/12/21/dutch-gift-card-disruption-expected-last-january-cyberattack>
  - 2026-12-21 Dutch man accused of plotting murders targeting ShinyHunters hacker, Google researcher <https://nltimes.nl/2026/12/21/dutch-man-accused-plotting-murders-targeting-shinyhunters-hacker-google-researcher>
  - 2026-12-21 12 motorists fined €200 each for Christmas light procession in Groningen <https://nltimes.nl/2026/12/21/12-motorists-fined-eur200-christmas-light-procession-groningen>
  - 2026-12-21 National health office wants faster approval of new medicines under revised system <https://nltimes.nl/2026/12/21/national-health-office-wants-faster-approval-new-medicines-revised-system>
  - 2026-12-21 Two Amsterdam teens on a fatbike accused of groping, assaulting 27 women since October <https://nltimes.nl/2026/12/21/two-amsterdam-teens-fatbike-accused-groping-assaulting-27-women-since-october>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## safeonweb-be — Centre for Cybersecurity Belgium (CCB) — Safe On Web [standard/active, new, lookback 26 h, bridge, rel B]
url https://safeonweb.be/en · feed https://safeonweb.be/en/rss · recipe `url https://safeonweb.be/en`
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Expecting a parcel? Watch out for fake delivery messages! <https://safeonweb.be/en/news/expecting-parcel-watch-out-fake-delivery-messages>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-30). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## senthorus-ch — Senthorus SOC Research Blog [standard/candidate, new, lookback 26 h, rss, rel C]
url https://blog.senthorus.ch · feed https://blog.senthorus.ch/index.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Cybersecurity Week in Review: December 14–20, 2026 <https://blog.senthorus.ch/posts/weekly_reviews/21_12_2026/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## zataz — ZATAZ.COM [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-22 Telegram : 7,6 millions de données sur les cadeaux échangés <https://www.zataz.com/telegram-76-millions-de-donnees-sur-les-cadeaux-echanges/>
  - 2026-12-21 ShinyHunters : les révélations de la justice néerlandaise <https://www.zataz.com/shinyhunters-les-revelations-de-la-justice-neerlandaise/>
  - 2026-12-21 Cyberattaque : les données d’AlphaTango dérobées <https://www.zataz.com/alphatango/>
  - 2026-12-21 ShinyHunters : deux Français inculpés aux États-Unis <https://www.zataz.com/shinyhunters-deux-francais-inculpes-aux-etats-unis/>
  - 2026-12-21 Neuf mises en examen dans le piratage du Crédit Mutuel Arkéa <https://www.zataz.com/piratage-du-credit-mutuel-arkea-neuf-mises-en-examen/>
  - 2026-12-21 Carte de presse : une fuite menace les journalistes <https://www.zataz.com/carte-de-presse-une-fuite-menace-les-journalistes/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## cert-lv — CERT.LV (Latvia national CERT) [standard/active, new, lookback 26 h, bridge, rel A]
url https://cert.lv/lv/zinas · feed https://cert.lv/lv/feed/atom/zinas
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Atskats uz 2026. gadu Latvijas kibertelpā un prognozes 2027. gadam <https://cert.lv/lv/2026/12/atskats-uz-2026-gadu-latvijas-kibertelpa-un-prognozes-2027-gadam>
notes …record every fire instead of waiting for rotation (30 dated items, newest 2026-11-17). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: new, 2 unseen in-window item(s)
  - 2026-12-21 Zweiter Standort des Bundesamtes für Verfassungsschutz erhält EMAS-Zertifizierung <https://www.verfassungsschutz.de/SharedDocs/kurzmeldungen/DE/2026/2026-12-21-emas-zertifikat.html>
  - 2026-12-21 Umwelterklärung des BfV <https://www.verfassungsschutz.de/SharedDocs/publikationen/DE/allgemein/umwelterklaerung-2026.html>
notes …eep flagged the feed unreachable (TCP reset on the in-container transport, the intermittent drop recorded since 2026-10-31); an immediate --only re-probe answered, so no demotion and no recipe change.

## europol-newsroom — Europol newsroom [standard/active, new, lookback 26 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 3 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging, 1 already cited
  -  How Europe tracks down its wanted fugitives <https://www.europol.europa.eu/media-press/newsroom/news/how-europe-tracks-down-its-wanted-fugitives>
  -  Beyond money laundering: Europol exposes the financial architecture of organised crime <https://www.europol.europa.eu/media-press/newsroom/news/beyond-money-laundering-europol-exposes-financial-architecture-of-organised-crime>
  -  One security in focus: Europol announces its 2026 photo competition winner <https://www.europol.europa.eu/media-press/newsroom/news/one-security-in-focus-europol-announces-its-2026-photo-competition-winner>
notes …re a script shell on every transport now, and `extract <item URL>` reads the page through Europol's own CMS API (cms/api/node?url=<path>): title, dates, lead, body, countries. No reader credit needed.

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 5 unseen in-window item(s)
  - 2026-12-21 Bahnsteigsperren geplant: Noch ein Grund mehr, seinen Zug zu verpassen <https://www.golem.de/news/bahnsteigsperren-geplant-noch-ein-grund-mehr-seinen-zug-zu-verpassen-2612-216609.html>
  - 2026-12-21 Smart-Home-Hersteller: Shelly Cloud pausiert nach Cyberangriff Firmware-Updates <https://www.golem.de/news/smart-home-hersteller-shelly-cloud-pausiert-nach-cyberangriff-firmware-updates-2612-216594.html>
  - 2026-12-21 Datenpanne bei Schnäppchenportal: Mydealz rät nach IT-Einbruch zum Passwortwechsel <https://www.golem.de/news/datenpanne-bei-schnaeppchenportal-mydealz-raet-nach-it-einbruch-zum-passwortwechsel-2612-216590.html>
  - 2026-12-21 Deutsche Bahn: Bilger will Ticketschranken an Bahnhöfen testen <https://www.golem.de/news/deutsche-bahn-bilger-will-ticketschranken-an-bahnhoefen-testen-2612-216587.html>
  - 2026-12-21 Anzeige: Microsoft 365 Copilot sicher einführen und administrieren <https://www.golem.de/news/anzeige-microsoft-365-copilot-sicher-einfuehren-und-administrieren-2612-216421.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 45 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-21 Ursache unklar – Universitätsspital Genf kämpft mit IT-Ausfall <https://www.srf.ch/news/schweiz/ursache-unklar-universitaetsspital-genf-kaempft-mit-it-ausfall>
  - 2026-12-21 Dreieinhalb WM-Limiten – Dank Meillard, Zenhäusern und Co.: Die Slalom-Asse machen Freude <https://www.srf.ch/sport/ski-alpin/weltcup-maenner/dreieinhalb-wm-limiten-dank-meillard-zenhaeusern-und-co-die-slalom-asse-machen-freude>
  - 2026-12-21 Catherine Pollard – UNO-Sicherheitsrat nominiert vorläufige Generalsekretärin <https://www.srf.ch/news/international/catherine-pollard-uno-sicherheitsrat-nominiert-vorlaeufige-generalsekretaerin>
  - 2026-12-21 Krieg im Nahen Osten – Bericht: Mehrere Tote im Irak nach mutmasslichem US-Angriff <https://www.srf.ch/news/international/nahost/krieg-im-nahen-osten-bericht-mehrere-tote-im-irak-nach-mutmasslichem-us-angriff>
  - … 41 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 7 unseen in-window item(s)
  - 2026-12-21 Öffentliche Beratungen der UBI vom 18. Dezember: Publikationen zu Volksinitiativen, Pornosucht und Overtourism beschäftigten am zweiten Tag <https://www.admin.ch/de/newnsb/v51uW7zpAbnb>
  - 2026-12-21 Öffentliche Beratungen der UBI vom 17. Dezember: Kriegsberichterstattung dominiert den ersten Tag <https://www.admin.ch/de/newnsb/BGuSW24pb2FG>
  - 2026-12-21 EDÖB und privatim aktualisieren Leitfaden zum Datenschutz bei Wahlen und Abstimmungen und thematisieren KI und Deepfakes <https://www.admin.ch/de/newnsb/3oLj6tiON-Eh>
  - 2026-12-21 Bund unterstützt Nepal beim Wiederaufbau nach der Sturzflut und bei der Katastrophenprävention <https://www.admin.ch/de/newnsb/6eEQvgfUNua3>
  - 2026-12-21 Einladung zum Medienfrühstück der Direktion für Arbeit im SECO <https://www.admin.ch/de/newnsb/QBcE2KJP4SNC>
  - 2026-12-21 Bioinspiriertes Design: Die Lampe lebt <https://www.admin.ch/de/newnsb/U0PCmj5ta4vO>
  - 2026-12-21 Jedes dritte Museum macht sein Sammlungsinventar online zugänglich <https://www.admin.ch/de/newnsb/vnQ583fskzDh>
notes …6-12-18 2026-12-18: listing page renders titles only; the release id is in the raw HTML (url subcommand), href /de/newnsb/<id>, then extract https://www.admin.ch/de/newnsb/<id> reads the release whole

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 9 unseen in-window item(s)
  - 2026-12-22 Ivanti ITSM : le Cloud suspendu après un vol d’identifiants, des tenants Microsoft 365 visés <https://www.it-connect.fr/ivanti-itsm-cyberattaque-microsoft-365/> [covered? ivanti itsm → 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-21 Rattle : Anthropic dévoile un langage inspiré de Rust, mais pour quoi faire ? <https://www.it-connect.fr/anthropic-rattle-langage-programmation-rust/>
  - 2026-12-21 GPT-6.2 Cyber : l’IA d’OpenAI patche des firmwares sans avoir le code source <https://www.it-connect.fr/openai-gpt-6-2-cyber-firmwares/>
  - 2026-12-21 Linux 7.4 : Binder en Rust, ext4 plus rapide, fin d’Hyper-V 2012… Découvrez les nouveautés ! <https://www.it-connect.fr/linux-7-4-nouveautes-rust-binder-ext4/>
  - 2026-12-21 NetBird protège ses tunnels WireGuard avec un échange de clés post-quantique (ML-KEM) <https://www.it-connect.fr/netbird-ml-kem-post-quantique-wireguard/>
  - 2026-12-21 Apache et mod_php : deux failles critiques vieilles de plus de 20 ans corrigées dans PHP <https://www.it-connect.fr/faille-php-mod-php-cve-2026-151113-cve-2026-150630/>
  - 2026-12-21 Proton Translate : le traducteur gratuit et sans logs de Proton face à Google Traduction et DeepL <https://www.it-connect.fr/proton-translate-traducteur-ia-gratuit/>
  - 2026-12-21 Keycloak : la faille critique CVE-2026-127227 serait exploitée pour pirater des comptes <https://www.it-connect.fr/keycloak-cve-2026-127227-faille-exploitee/> [covered? CVE-2026-127227 → 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering (publisher not cited, dated after its last update)]
  - 2026-12-21 NAS Synology : comment le connecter à un réseau NetBird avec Docker ? <https://www.it-connect.fr/netbird-synology-client-docker/> [covered? synology → 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write (publisher not cited, dated after its last update)]
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## vaud-soc-cyber-threat-review — Etat de Vaud, Centre operationnel de securite (SOC): Revue des cybermenaces [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.vd.ch/actualites/actualite/news/26621-revue-des-cybermenaces-aout-2026 · recipe `sitemap https://www.vd.ch/cybersecurite --prefix https://www.vd.ch/actualites/actualite/news/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Cyberattaques menées par des agents IA : les recommandations de l’OFCS <https://www.vd.ch/actualites/actualite/news/26952-cyberattaques-menees-par-des-agents-ia-les-recommandations-de-lofcs>
notes …m review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the cybersecurity page's news links read as an undated sitemap (26 items, the monthly reviews and alerts).

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 8 unseen in-window item(s)
  - 2026-12-21 La cyberattaque contre les transports lausannois entraîne encore des perturbations 5 jours plus tard <https://www.rts.ch/info/regions/vaud/2026/article/cyberattaque-contre-les-tl-perturbations-5-jours-plus-tard-29456209.html?rts_source=rss_t>
  - 2026-12-21 Après les déprédations à Lausanne, les commerçants exigent des réponses et les autorités condamnent <https://www.rts.ch/info/regions/vaud/2026/article/lausanne-les-commercants-en-colere-apres-les-violences-de-samedi-29455983.html?rts_source=rss_t>
  - 2026-12-21 Un site néolithique majeur découvert dans la commune vaudoise de Pomy <https://www.rts.ch/info/regions/vaud/2026/article/pomy-un-site-neolithique-majeur-de-6-000-ans-decouvert-29455856.html?rts_source=rss_t>
  - 2026-12-21 L'éditeur TX Group vend le bâtiment de la mythique imprimerie de Bussigny <https://www.rts.ch/info/regions/vaud/2026/article/vaud-tx-group-vend-l-ancienne-imprimerie-de-bussigny-29455785.html?rts_source=rss_t>
  - 2026-12-21 Le téléphérique provisoire qui doit faciliter l'accès à la région de Blatten a été inauguré <https://www.rts.ch/info/regions/valais/2026/article/blatten-le-telepherique-provisoire-d-acces-est-inaugure-29455263.html?rts_source=rss_t>
  - 2026-12-21 Opérations reportées et patients déplacés en raison de la panne informatique aux Hôpitaux universitaires de Genève <https://www.rts.ch/info/regions/geneve/2026/article/hug-une-importante-panne-informatique-perturbe-les-soins-29455754.html?rts_source=rss_t>
  - 2026-12-21 Les HUG lancent un appel aux dons de sang face à la baisse de fin d'année <https://www.rts.ch/info/regions/geneve/2026/article/hug-appel-aux-dons-de-sang-face-a-la-baisse-de-fin-d-annee-29454604.html?rts_source=rss_t>
  - 2026-12-21 Une entreprise fait polémique en voulant protéger la marque Evolène <https://www.rts.ch/info/regions/valais/2026/article/evolene-la-tentative-de-depot-de-la-marque-fait-polemique-29454106.html?rts_source=rss_t>
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 3 unseen in-window item(s)
  - 2026-12-21 Windenergie: Die Schweiz hat den Wind, aber nicht die Windräder <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/windenergie-die-schweiz-hat-den-wind-aber-nicht-die-windr%c3%a4der/92558602?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-21 Schweizer Führerausweis im Ausland: Vorsicht vor bösen Überraschungen <https://www.swissinfo.ch/ger/auslandschweizer-gemeinschaft/schweizer-f%c3%bchrerausweis-im-ausland-vorsicht-vor-b%c3%b6sen-%c3%bcberraschungen/92576203?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-21 Schweizer Entwicklungshilfe unter finanziellem und politischem Druck <https://www.swissinfo.ch/ger/aussenpolitik/schweizer-entwicklungshilfe-unter-finanziellem-und-politischem-druck/92537218?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 114 unseen in-window item(s) · the 5 with a security word in the title lead, newest first within each group
  - 2026-12-21 Universitätsspital Genf von IT-Ausfall betroffen <https://www.cash.ch/news/universitatsspital-genf-von-it-ausfall-betroffen-994360>
  - 2026-12-21 Datenleck bei Ikea-Dienstleister - Umfang unklar <https://www.cash.ch/news/datenleck-bei-ikea-dienstleister-umfang-unklar-994326>
  - 2026-12-21 Korr Galaxus: Hacker erbeuten bei Versicherer weniger Kundendaten als angenommen <https://www.cash.ch/news/korr-galaxus-hacker-erbeuten-bei-versicherer-weniger-kundendaten-als-angenommen-994315>
  - 2026-12-21 Cyberangriffe: EZB-Aufseherin rät zu Bargeld für Notfall <https://www.cash.ch/news/cyberangriffe-ezb-aufseherin-rat-zu-bargeld-fur-notfall-994279>
  - 2026-12-21 Galaxus: Hacker erbeuten weniger Daten als ursprünglich angenommen <https://www.cash.ch/news/galaxus-hacker-erbeuten-weniger-daten-als-ursprunglich-angenommen-994277>
  - 2026-12-21 Aktien New York Schluss: Anleger bleiben zuversichtlich <https://www.cash.ch/news/aktien-new-york-schluss-anleger-bleiben-zuversichtlich-994369>
  - 2026-12-21 UN-Sicherheitsrat nominiert vorläufige Generalsekretärin <https://www.cash.ch/news/un-sicherheitsrat-nominiert-vorlaufige-generalsekretarin-994367>
  - 2026-12-21 UN-Sicherheitsrat nominiert vorläufige Generalsekretärin <https://www.cash.ch/news/un-sicherheitsrat-nominiert-vorlaufige-generalsekretarin-994365>
  - … 106 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## edoeb-ch-press — EDOEB / FDPIC (Swiss Federal Data Protection and Information Commissioner), press releases [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.edoeb.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.edoeb.admin.ch/sitemap/de.xml`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  edoeb und privatim aktualisieren leitfaden zum datenschutz bei wahlen und abstimmungen und thematisieren ki und deepfakes <https://www.edoeb.admin.ch/de/edoeb-und-privatim-aktualisieren-leitfaden-zum-datenschutz-bei-wahlen-und-abstimmungen-und-thematisieren-ki-und-deepfakes>
notes …p carries no dates, so the probe compares its pages with the last fire's read and lists the pages added since (slug titles, take each page's date from the page). The first read only records the pages.

## vd-ch-press-releases — Etat de Vaud (communiqués de presse) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud · recipe `sitemap https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud --prefix https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Manifestations à Lausanne : les autorités cantonales et lausannoises condamnent fermement les violences <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/manifestations-a-lausanne-les-autorites-cantonales-et-lausannoises-condamnent-fermement-les-violences>
  -  La fouille d’un site préhistorique rarissime s’achève à Pomy <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/la-fouille-dun-site-prehistorique-rarissime-sacheve-a-pomy>
notes …e landing teasers). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the communiqués listing read as an undated sitemap (10 per page).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Obwohl SPD, Grüne und Linke über eine neue Regierung verhandeln, ist Berlins Regierender Bürgermeister Kai Wegner (CDU) noch im Amt. Und das könnte aus seiner Sicht auch gern so bleiben. <https://www.rbb24.de/politik/beitrag/2026/12/interview-kai-wegner-regierender-buergermeister-berlin-koalition.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 25 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items tagesschau` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-21 Cyberangriffe auf Banken: EZB-Aufseherin rät zu Bargeld für den Notfall <https://www.tagesschau.de/wirtschaft/finanzen/bargeld-cyberangriffe-banken-100.html>
  - 2026-12-22 EU und China protestieren: US-Kongress verschärft Chip-Exportkontrollen <https://www.tagesschau.de/ausland/amerika/usa-chipexportkontrolle-100.html>
  - 2026-12-22 Nach Explosion: Russland bietet Serbien Katastrophenhilfe an <https://www.tagesschau.de/ausland/europa/serbien-russland-102.html>
  - 2026-12-21 UN-Sicherheitsrat nominiert Pollard als vorläufige Generalsekretärin <https://www.tagesschau.de/ausland/amerika/vorlaeufige-un-generalsekretaerin-nominiert-100.html>
  - … 21 more: `python3 tools/plan_sweep.py <run-id> --items tagesschau`
notes …uns. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## enisa-cnw — ENISA CSIRTs Network advisory collection (github.com/enisaeu/CNW) [standard/active, new, lookback 26 h, bridge, rel A]
url https://github.com/enisaeu/CNW/blob/main/advisories/2026/CNW-2026-05_retail-incidents.md · feed https://github.com/enisaeu/CNW/commits/main/advisories.atom · recipe `url --direct https://api.github.com/repos/enisaeu/CNW/commits?path=advisories/2026&per_page=3`
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Update CNW-2026-08_AI-frameworks.md <https://github.com/enisaeu/CNW/commit/f7c5d47e71f896934d69f7c59acd5c9f35f3d166>
notes …h to the empty jina reader pool and reported needs-content-fix. | 2026-12-03 (platform review): GitHub's commit Atom feed scoped to the advisories path dates every advisory change. The probe reads it.

## cert-agid — CERT-AGID (Italian public-administration CERT) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://cert-agid.gov.it/news/ · feed https://cert-agid.gov.it/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Falsi documenti di spedizione veicolano Overlord RAT <https://cert-agid.gov.it/news/falsi-documenti-di-spedizione-veicolano-overlord-rat/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cert-fr-cti — CERT-FR threat and incident reports (CTI series) [standard/active, new, lookback 26 h, bridge, rel A]
url https://cert.cyber.gouv.fr/cti/ · feed https://cert.cyber.gouv.fr/cti/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Menace associée aux environnements agentiques offensifs et recommandations (21 décembre 2026) <https://www.cert.cyber.gouv.fr/cti/CERTFR-2026-CTI-011/>
notes …record every fire instead of waiting for rotation (40 dated items, newest 2026-11-12). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 6 unseen in-window item(s)
  - 2026-12-21 Hacker erbeuten Abodaten von «Charlie Hebdo» <https://www.watson.ch/digital/international/903581328-hacker-stehlen-abodaten-von-charlie-hebdo>
  - 2026-12-21 Neue App soll religiöse Aktivitäten in China überwachen <https://www.watson.ch/digital/international/364485055-neue-app-soll-religioese-aktivitaeten-in-china-ueberwachen>
  - 2026-12-21 Galaxus: Hacker erbeuten weniger Kundendaten als angenommen <https://www.watson.ch/schweiz/digital/325164173-galaxus-hacker-erbeuten-weniger-kundendaten-als-angenommen>
  - 2026-12-21 Tesla erhält in der Schweiz Zulassung für Fahrassistenten <https://www.watson.ch/schweiz/digital/930533533-tesla-erhaelt-in-der-schweiz-zulassung-fuer-fahrassistenten>
  - 2026-12-21 Neue SIG-Sauer-Pistole P385 mit zusätzlicher Sicherung: Wie Armasuisse kalt erwischt wurde <https://www.watson.ch/schweiz/digital/526602710-armeepistole-sig-sauer-p320-armasuisse-wurde-kalt-erwischt>
  - 2026-12-21 KI-Agenten feiern «Gruppenhochzeit» statt zu arbeiten – OpenAI zieht die Notbremse <https://www.watson.ch/digital/kuenstliche-intelligenz/771293478-openai-schaltet-ki-modell-ab-weil-es-seltsames-eigenleben-entwickelte>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bka-presseportal — Bundeskriminalamt press releases (presseportal.de, Dienststelle 7) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://www.presseportal.de/blaulicht/nr/7 · feed https://www.presseportal.de/rss/dienststelle_7.rss2
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 BKA: PRESSEMITTEILUNG der Generalstaatsanwaltschaft Frankfurt am Main -ZIT- und des Bundeskriminalamtes <https://www.presseportal.de/blaulicht/pm/7/6414098>
notes …ed read failed on every transport this fire; a server-side fault, and a certificate or 5xx failure never demotes, so the candidate stays and the next fire retries (TLS verification is never disabled).

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-21 Vier Prozent zahlen ein Drittel der Einkommenssteuer <https://onlinereports.ch/a/steuern-basel-stadt-vier-prozent-zahlen-ein-drittel-der-einkommenssteuer>
  - 2026-12-21 Flucht von Baden bis nach Basel – zwei Polizisten verletzt <https://onlinereports.ch/a/flucht-von-baden-bis-nach-basel-zwei-polizisten-verletzt>
  - 2026-12-21 Aufbruch <https://onlinereports.ch/a/kolumne-schinzel-pommes-von-marc-schinzel-aufbruch>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 16 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  La cerimonia «Ero, sono e sarò sempre Marco» <https://www.cdt.ch/news/ticino/ero-sono-e-saro-sempre-marco-447834>
  -  Assise correzionali Il padre gli sparò due colpi: figlio condannato per furto <https://www.cdt.ch/news/ticino/il-padre-gli-sparo-due-colpi-figlio-condannato-per-furto-447832>
  -  Ticino Alain Scherrer nuovo presidente dell’Organizzazione turistica Lago Maggiore e Valli <https://www.cdt.ch/news/ticino/alain-scherrer-nuovo-presidente-dellorganizzazione-turistica-lago-maggiore-e-valli-447833>
  -  Lavoro Just Eat e l’«alibi della marginalità»: Demaria chiede al Governo di agire <https://www.cdt.ch/news/ticino/just-eat-e-lalibi-della-marginalita-demaria-chiede-al-governo-di-agire-447819>
  -  I dati Salmone e paté sotto la lente, soprattutto a Natale: cosa emerge dai controlli <https://www.cdt.ch/news/ticino/salmone-e-pate-sotto-la-lente-soprattutto-a-natale-cosa-emerge-dai-controlli-447765>
  -  Canobbio Gattina ferita nella Vedeggio-Cassarate: «Ritroviamo la sua famiglia» <https://www.cdt.ch/news/ticino/gattina-ferita-nella-vedeggio-cassarate-ritroviamo-la-sua-famiglia-447814>
  -  Mendrisiotto Stop al Mercante in Fiera, la protesta arriva fino al Governo: «Si rischia di perdere una tradizione» <https://www.cdt.ch/news/ticino/stop-al-mercante-in-fiera-la-protesta-arriva-fino-al-governo-si-rischia-di-perdere-una-tradizione-447810>
  -  Città Preventivo 2027: a Bellinzona un via libera con il naso turato <https://www.cdt.ch/news/ticino/preventivo-2027-a-bellinzona-un-via-libera-con-il-naso-turato-447820>
  -  Locarno Contenimento della spesa: «Compiti fatti solo a metà» <https://www.cdt.ch/news/ticino/contenimento-della-spesa-compiti-fatti-solo-a-meta-447840>
  -  Consiglio comunale A Chiasso il moltiplicatore aumenta di due punti percentuali <https://www.cdt.ch/news/ticino/a-chiasso-il-moltiplicatore-aumenta-di-due-punti-percentuali-447839>
  -  Il confronto Carburanti, Lombardia batte Svizzera ma solo sul diesel <https://www.cdt.ch/news/ticino/carburanti-lombardia-batte-svizzera-ma-solo-sul-diesel-447807>
  -  Il caso Tecnologia, sì, ma con giudizio <https://www.cdt.ch/news/ticino/tecnologia-si-ma-con-giudizio-447797>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items cdt-ch-ticino`
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 77 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items 20min-ch` lists them) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-21 IT-Panne am Unispital Genf: Viele Operationen ausgesetzt <https://www.20min.ch/story/it-panne-am-unispital-genf-viele-operationen-ausgesetzt-103689524>
  - 2026-12-21 iOS 27.3: Apple schliesst über 130 Sicherheitslücken und bringt neue Funktionen <https://www.20min.ch/story/ios-273-grosses-apple-update-diese-neuerungen-kommen-auf-dich-zu-103689219>
  - 2026-12-22 Einwanderungsbehörde ICE: Nach Festnahme ist Mexikanerin wieder frei <https://www.20min.ch/story/ice-einwanderungsbehoerde-usa-festnahme-mexikanerin-in-seattle-freilassung-video-viral-103689916>
  - 2026-12-22 SpaceX: Fangversuch bei Starship-Testflug gelungen <https://www.20min.ch/story/spacex-starship-testflug-fangversuch-von-unterer-raketenstufe-gelungen-erfolg-103689901>
  - 2026-12-22 Sopranos (HBO): Schauspieler Richard Portnow ist tot <https://www.20min.ch/story/sopranos-hbo-richard-portnow-tot-mit-79-ursache-103689893>
  - … 72 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: failed — upstream HTTP 473
notes …18 platform review: kept. HTTP 473 on 2026-12-18 after a good read on 2026-12-17, a transient refusal, so the record stays a candidate. | 2026-12-20 S2 on the 12-20 fire: ag.ch answers HTTP 473 on every transport, the canton's own status for unavailability, and its notice says its applications are unavailable over the holidays. Not a fetch defect: re-probe from 2027-01-05 before changing anything.

## asd-acsc-alerts — ASD's Australian Cyber Security Centre (cyber.gov.au), alerts and advisories [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.cyber.gov.au/alerts-and-advisories · recipe `extract https://www.cyber.gov.au/alerts-and-advisories`
notes … the Australian government-sector incidents of this fire (Tasmania, Attorney-General's Department) had no vector, so nothing published from it yet. | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-10-09T0255Z-intel; sources.promotion_due)

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 26 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

## edpb — European Data Protection Board [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.edpb.europa.eu/news/news_en · feed https://www.edpb.europa.eu/rss.xml
probe: failed — feed unreadable: direct=(https://www.edpb.europa.eu/rss.xml serves an HTML page, not a feed); jina returned no items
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

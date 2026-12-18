# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (the planner's press sweep closing `slice.S4.md` first, then `news-search` in DE/FR/IT for a named lead or a term it lacks)? What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 49 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-07 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 8 unseen in-window item(s)
  - 2026-12-17 Datenlecks bei Flaconi, Douglas, Hostelworld und weiteren <https://www.heise.de/news/Datenlecks-bei-Flaconi-Douglas-Hostelworld-und-weiteren-11565288.html>
  - 2026-12-17 Nach Ionos-Angriff: Betroffene Ärzte fürchten Identitätsmissbrauch <https://www.heise.de/news/Nach-Ionos-Angriff-Betroffene-Aerzte-fuerchten-Identitaetsmissbrauch-11559846.html>
  - 2026-12-17 Ransomware im Gesundheitswesen: Mehr Verschlüsselung, längere Ausfälle <https://www.heise.de/news/Ransomware-im-Gesundheitswesen-Mehr-Verschluesselung-laengere-Ausfaelle-11565168.html>
  - 2026-12-17 Neun Fritzboxen erhalten FritzOS 8.55 <https://www.heise.de/news/Neun-Fritzboxen-erhalten-FritzOS-8-55-11564926.html>
  - 2026-12-17 Monatliches PHP-Update: Kritische Sicherheitslücken in untypischen Setups <https://www.heise.de/news/PHP-Updates-stopfen-kritische-Luecken-fuer-untypische-Installationen-11564326.html>
  - 2026-12-17 TeamViewer: Lücken ermöglichen Rechteausweitung und Schreiben von Dateien <https://www.heise.de/news/TeamViewer-Luecken-ermoeglichen-Rechteausweitung-und-Schreiben-von-Dateien-11564156.html> [covered? teamviewer → 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution (publisher not cited, dated after its last update)]
  - 2026-12-17 Gemini Titanium: Googles neue Cyber-KI findet 140 unbekannte Chromium-Lücken <https://www.heise.de/news/Gemini-Titanium-Googles-neue-Cyber-KI-findet-140-unbekannte-Chromium-Luecken-11564194.html>
  - 2026-12-17 Angriffe auf 22 Lücken etwa in Cisco ASA, FortiWeb, Veeam und SAP <https://www.heise.de/news/Angriffe-auf-22-Luecken-etwa-in-Cisco-ASA-FortiWeb-Veeam-und-SAP-11563882.html> [covered? fortiweb → 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path (publisher not cited, dated after its last update)]
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 10 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-17 Lausanner Verkehrsbetriebe von Cyberangriff ausgebremst <https://www.inside-it.ch/lausanner-verkehrsbetriebe-von-cyberangriff-ausgebremst-20261217>
  - 2026-12-17 Axpo fällt Cyberangreifern zum Opfer <https://www.inside-it.ch/axpo-faellt-cyberangreifern-zum-opfer-20261217>
  - 2026-12-17 Berner Kantonalbank investiert 200 Millionen in IT <https://www.inside-it.ch/berner-kantonalbank-investiert-200-millionen-in-it-20261217>
  - 2026-12-17 KI-gestützter Angriff trifft Ti&m <https://www.inside-it.ch/ki-gestuetzter-angriff-trifft-tiandm-20261217>
  - 2026-12-17 Salesforce eröffnet neue Schweizer Büros <https://www.inside-it.ch/salesforce-eroeffnet-neue-schweizer-bueros-20261217>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items inside-it-ch`
notes …NEXT_DATA__ JSON. | 2026-11-07 run 2026-11-07T0256Z-intel: article bodies come from `url --direct <article>` (full text in the embedded __NEXT_DATA__ JSON); `extract` cuts the body off at the paywall.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  food supply roundtable 27 <https://www.bacs.admin.ch/de/food-supply-roundtable-27>
notes …le bacs.admin.ch German sitemap (about 980 pages) also holds the warning pages of ncsc-ch-incidents, so a new page lists under both records. Press releases are on news.admin.ch (newnsb) and not in it.

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  food supply roundtable 27 <https://www.bacs.admin.ch/de/food-supply-roundtable-27>
notes …nce (slug titles, take each page's date from the page). The first read only records the pages. The same sitemap as ncsc-ch-focus (a new page lists under both): warnings live at /de/warnung-<topic>-de.

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.bacs.admin.ch/de/medienmitteilungen --prefix https://www.bacs.admin.ch/de/nsb?id=`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## ccn-cert-es — CCN-CERT (Spain) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://www.ccn.cni.es/es/actualidad-ccn · feed https://www.ccn.cni.es/es/actualidad-ccn?format=feed&type=atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 CPSMED, nuevo Catálogo de Productos y Servicios Médicos Conectados del Centro Criptológico Nacional <https://www.ccn.cni.es/es/actualidad-ccn/1428-cpsmed-nuevo-catalogo-de-productos-y-servicios-medicos-conectados-del-centro-criptologico-nacional>
notes … cadence ~2 in Sept 2026 (AL 08/26 15 Sep, AL 09/26 28 Sep) with other CCN news in between; CERT-only content on the challenged host (technical reports, IA) stays reader-only. (2026-09-29T2134Z-audit)

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 26 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 8 unseen in-window item(s)
  - 2026-12-17 Agenti di IA: potenziali rischi per gli ambienti di sviluppo software e l’integrità del codice sorgente <https://www.acn.gov.it/portale/w/agenti-di-ia-potenziali-rischi-per-gli-ambienti-di-sviluppo-software-e-l-integrita-del-codice-sorgente>
  - 2026-12-17 Ledger: sanata vulnerabilità nella generazione delle firme crittografiche <https://www.acn.gov.it/portale/w/ledger-sanata-vulnerabilita-nella-generazione-delle-firme-crittografiche>
  - 2026-12-17 OnlyOffice: rilevato sfruttamento in rete della CVE-2026-142119 <https://www.acn.gov.it/portale/w/onlyoffice-rilevato-sfruttamento-in-rete-della-cve-2026-142119> [covered? CVE-2026-142119 → 2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-17 Aggiornamenti per prodotti Siemens <https://www.acn.gov.it/portale/w/aggiornamenti-per-prodotti-siemens-32>
  - 2026-12-17 Risolte vulnerabilità in Progress MOVEit Transfer <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-progress-moveit-transfer-1>
  - 2026-12-17 Risolte vulnerabilità in WatchGuard Agent per Windows <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-watchguard-agent-per-windows>
  - 2026-12-17 Risolte vulnerabilità in prodotti SonicWall <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-sonicwall-3>
  - 2026-12-17 Cisco: rilevato sfruttamento in rete della CVE-2026-131524 <https://www.acn.gov.it/portale/w/cisco-rilevato-sfruttamento-in-rete-della-cve-2026-131524> [covered? CVE-2026-131524 → 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap (publisher not cited, dated after its last update)]
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-17 Kimi K3.1 Pro égale Claude Mythos, Qwen4-35B-A3B tourne sur laptop <https://dcod.ch/2026/12/17/kimi-k3-1-pro-claude-mythos-qwen4-35b-a3b/>
  - 2026-12-17 ARTEX alimente des attaques automatisées par IA plus rapides <https://dcod.ch/2026/12/17/artex-attaques-automatisees-ia-exposition/>
  - 2026-12-17 Fuites de données : 11 vols de données majeurs du 17 décembre 2026 (dont DoorDash) <https://dcod.ch/2026/12/17/fuites-de-donnees-17-decembre-2026/>
  - 2026-12-17 Expresso 17.12 : Un wiper UEFI vise une société israélienne <https://dcod.ch/2026/12/17/expresso-17-decembre-2026/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 26 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 25 unseen in-window item(s) · the 8 with a security word in the title lead, newest first within each group
  - 2026-12-17 PHP corrige cinq failles critiques dans ses versions 8.2 à 8.6 <https://www.lemondeinformatique.fr/cybersecurite-conformite/php-corrige-cinq-failles-critiques-dans-ses-versions-8-2-a-8-6>
  - 2026-12-17 Pare-feu Cisco : le CERT-FR alerte sur une vulnérabilité critique activement exploitée <https://www.lemondeinformatique.fr/cybersecurite-conformite/pare-feu-cisco-le-cert-fr-alerte-sur-une-vulnerabilite-critique-activement-exploitee>
  - 2026-12-17 I-Tracing mise sur l'IA agentique pour accélérer la qualification des vulnérabilités critiques <https://www.lemondeinformatique.fr/cybersecurite-conformite/i-tracing-mise-sur-l-ia-agentique-pour-accelerer-la-qualification-des-vulnerabilites-critiques>
  - 2026-12-17 Une faille critique dans les pare-feux Cisco activement exploitée <https://www.lemondeinformatique.fr/cybersecurite-conformite/une-faille-critique-dans-les-pare-feux-cisco-activement-exploitee>
  - 2026-12-17 PHP prépare de nouveaux correctifs pour des failles critiques <https://www.lemondeinformatique.fr/cybersecurite-conformite/php-prepare-de-nouveaux-correctifs-pour-des-failles-critiques>
  - 2026-12-17 Avec Gemini Titanium, Google muscle son arsenal de cyberdéfense <https://www.lemondeinformatique.fr/donnees-ia/avec-gemini-titanium-google-muscle-son-arsenal-de-cyberdefense>
  - 2026-12-17 NemesIIS : un ver automatise les attaques contre les serveurs Microsoft IIS <https://www.lemondeinformatique.fr/cybersecurite-conformite/nemesiis-un-ver-automatise-les-attaques-contre-les-serveurs-microsoft-iis> [covered? microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw (publisher not cited, dated after its last update); nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
  - 2026-12-17 Anthropic, OpenAI et Meta mettent au jour un réseau de recrutement militaire russe exploitant l'IA <https://www.lemondeinformatique.fr/cybersecurite-conformite/anthropic-openai-et-meta-mettent-au-jour-un-reseau-de-recrutement-militaire-russe-exploitant-l-ia>
  - 2026-12-17 Cohere lance North Code, une plateforme de développement assisté par IA sous contrôle des entreprises <https://www.lemondeinformatique.fr/donnees-ia/cohere-lance-north-code-une-plateforme-de-developpement-assiste-par-ia-sous-controle-des-entreprises>
  - 2026-12-17 Perplexity dévoile Hydra 1 Flash, un modèle ouvert conçu pour la recherche web multi-agents <https://www.lemondeinformatique.fr/donnees-ia/perplexity-devoile-hydra-1-flash-un-modele-ouvert-concu-pour-la-recherche-web-multi-agents>
  - 2026-12-17 Anthropic s'associe à Arm pour permettre aux agents IA de piloter des équipements physiques <https://www.lemondeinformatique.fr/donnees-ia/anthropic-s-associe-a-arm-pour-permettre-aux-agents-ia-de-piloter-des-equipements-physiques>
  - 2026-12-17 Pénurie de mémoire : 50 millions de smartphones pourraient intégrer des puces recyclées en 2027 <https://www.lemondeinformatique.fr/it-direction/penurie-de-memoire-50-millions-de-smartphones-pourraient-integrer-des-puces-recyclees-en-2027>
  - … 13 more: `python3 tools/plan_sweep.py <run-id> --items le-monde-info`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ncsc-ie — NCSC Ireland [standard/active, new, lookback 26 h, rss, rel A]
url https://www.ncsc.gov.ie/news/ · feed https://www.ncsc.gov.ie/news/alerts.rss
probe: new, 3 unseen in-window item(s)
  - 2026-12-17 Critical Vulnerability in Barracuda ESG (CVE-2026-151754) <https://www.ncsc.gov.ie/pdfs/2612170301_CVE-2026-151754.pdf> [covered? CVE-2026-151754 → 2026-12-17/cve-2026-151754-barracuda-email-security-gateway (publisher not cited, older than its last update)]
  - 2026-12-17 Critical Vulnerability in Oracle Database Server (CVE-2026-127507) <https://www.ncsc.gov.ie/pdfs/2612170302_CVE-2026-127507.pdf> [covered? CVE-2026-127507 → 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves (publisher not cited, older than its last update)]
  - 2026-12-17 Critical Vulnerability in Oracle Database Server (CVE-2026-127507) <https://www.ncsc.gov.ie/pdfs/2612170302_CVE-2026-127507.pdf> [covered? CVE-2026-127507 → 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves (publisher not cited, older than its last update)]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 9 unseen in-window item(s)
  - 2026-12-17 ChatGPT übernimmt die Steuerung von Mac-Apps - auch per Sprache <https://www.netzwoche.ch/news/2026-12-17/chatgpt-uebernimmt-die-steuerung-von-mac-apps-auch-per-sprache>
  - 2026-12-17 E-Health-Anbieter Nexus übernimmt Voicepoint <https://www.netzwoche.ch/news/2026-12-17/e-health-anbieter-nexus-uebernimmt-voicepoint>
  - 2026-12-17 Dieser Hai schwimmt gegen den Strom <https://www.netzwoche.ch/netzwitzig/2026-12-17/dieser-hai-schwimmt-gegen-den-strom>
  - 2026-12-17 Cyberangriff trifft Energiekonzern Axpo <https://www.netzwoche.ch/news/2026-12-17/cyberangriff-trifft-energiekonzern-axpo>
  - 2026-12-17 Mehr gemeldete Cyberangriffe denn je - KI-Agenten verschärfen die Lage <https://www.netzwoche.ch/news/2026-12-17/mehr-gemeldete-cyberangriffe-denn-je-ki-agenten-verschaerfen-die-lage>
  - 2026-12-17 So bringen Unternehmen den KI-Arbeitsplatz vom Pilotprojekt in den Betrieb <https://www.netzwoche.ch/news/2026-12-17/so-bringen-unternehmen-den-ki-arbeitsplatz-vom-pilotprojekt-in-den-betrieb>
  - 2026-12-17 Generative KI treibt die Arbeitslosigkeit in der Schweiz weiter in die Höhe <https://www.netzwoche.ch/news/2026-12-17/generative-ki-treibt-die-arbeitslosigkeit-in-der-schweiz-weiter-in-die-hoehe>
  - 2026-12-17 Broadcom schränkt den Zugang zur Wissensdatenbank von VMware ein <https://www.netzwoche.ch/news/2026-12-17/broadcom-schraenkt-den-zugang-zur-wissensdatenbank-von-vmware-ein>
  - 2026-12-17 Update: Komitee reicht Internet-Initiative beim Bund ein <https://www.netzwoche.ch/news/2026-12-17/update-komitee-reicht-internet-initiative-beim-bund-ein>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-17T16:10Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-17 Booking.com customers' passport and ID details may have been exposed in data breach <https://nltimes.nl/2026/12/17/bookingcom-customers-passport-details-may-exposed-data-breach>
  - 2026-12-17 FC Twente beat Kairat to reach Conference League last 16 after dramatic final night <https://nltimes.nl/2026/12/17/fc-twente-beat-kairat-reach-conference-league-last-16-dramatic-final-night>
  - 2026-12-17 Ajax miss out on UEFA Conference League top eight after late home defeat to Getafe <https://nltimes.nl/2026/12/17/ajax-miss-uefa-conference-league-top-eight-late-home-defeat-getafe>
  - 2026-12-17 Founders of bankrupt, controversial au pair agency plan to launch new firm <https://nltimes.nl/2026/12/17/founders-bankrupt-controversial-au-pair-agency-plan-launch-new-firm>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## scip-ch — scip AG [standard/active, new, lookback 26 h, rss, rel B]
url https://www.scip.ch/?labs · feed https://www.scip.ch/?rss.labs
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 scip Cybersecurity Forecast - Voraussagen für 2027 <https://www.scip.ch/?labs.20261217>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.swisscybersecurity.net/ · feed https://www.swisscybersecurity.net/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-17 Dieser Hai schwimmt gegen den Strom <https://www.swisscybersecurity.net/netzwitzig/2026-12-17/dieser-hai-schwimmt-gegen-den-strom>
  - 2026-12-17 Cyberangriff trifft Energiekonzern Axpo <https://www.swisscybersecurity.net/news/2026-12-17/cyberangriff-trifft-energiekonzern-axpo>
  - 2026-12-17 Mehr gemeldete Cyberangriffe denn je - KI-Agenten verschärfen die Lage <https://www.swisscybersecurity.net/news/2026-12-17/mehr-gemeldete-cyberangriffe-denn-je-ki-agenten-verschaerfen-die-lage>
  - 2026-12-17 So bringen Unternehmen den KI-Arbeitsplatz vom Pilotprojekt in den Betrieb <https://www.swisscybersecurity.net/news/2026-12-17/so-bringen-unternehmen-den-ki-arbeitsplatz-vom-pilotprojekt-in-den-betrieb>
  - 2026-12-17 Update: Komitee reicht Internet-Initiative beim Bund ein <https://www.swisscybersecurity.net/news/2026-03-04/diese-volksinitiative-will-digitale-plattformen-zu-mehr-verantwortung-verpflichten>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## us-treasury-ofac — US Treasury OFAC — Recent Actions [standard/active, new, lookback 26 h, bridge, rel A]
url https://ofac.treasury.gov/recent-actions · recipe `sitemap https://ofac.treasury.gov/recent-actions --prefix https://ofac.treasury.gov/recent-actions/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Venezuela-related Designation Removal <https://ofac.treasury.gov/recent-actions/20261217>
notes …orm review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the recent-actions listing read as an undated sitemap (15 actions per page). Its rss.xml stops in April.

## zataz — ZATAZ.COM [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-17 Belgique : Cloudflare et OpenDNS arrêtent leurs DNS publics <https://www.zataz.com/belgique-cloudflare-et-opendns-arretent-leurs-dns-publics/>
  - 2026-12-17 NIS 2 : ce qui va changer pour les victimes de cyberattaques. Questions à la Députée Marie-Agnès Poussier-Winsback <https://www.zataz.com/nis2-victimes-cyberattaques/>
  - 2026-12-17 Ce que l’IA change dans le métier d’expert en cybersécurité <https://www.zataz.com/expert-cybersecurite-intelligence-artificielle/>
  - 2026-12-17 Vestiaire Collective : fuite de données d’anciens clients <https://www.zataz.com/vestiaire-collective-fuite-de-donnees-danciens-clients/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## anssi-cyber-gouv-actualites — ANSSI (cyber.gouv.fr actualités) [standard/active, new, lookback 49 h, bridge, rel A]
url https://cyber.gouv.fr/actualites/ · recipe `sitemap https://cyber.gouv.fr/sitemap.xml --prefix https://cyber.gouv.fr/actualites/`
probe: new, 2 unseen in-window item(s) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-17 declaration anssi acn <https://cyber.gouv.fr/actualites/declaration-anssi-acn/> [listed before: its lastmod moved, not a new post]
  - 2026-12-16 mise a jour referentiel pris <https://cyber.gouv.fr/actualites/mise-a-jour-referentiel-pris/> [listed before: its lastmod moved, not a new post]
notes …re treating it as new. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## cybercrimepolice-ch — cybercrimepolice.ch (Swiss cantonal police warning platform) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://www.cybercrimepolice.ch/de/ · feed https://cybercrimepolice.ch/de/rss-feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-17 Angebliche Bestätigungen von Tischreservationen führen zu Kreditkarten-Phishing <https://cybercrimepolice.ch/de/faelle/angebliche-bestaetigung-von-tischreservationen-fuehren-zu-kreditkarten-phishing>
notes …e/rss-feed 12` gives exact pubDates and `extract https://cybercrimepolice.ch/de/faelle` a dated listing; it carried the first police statement on the PK Softech incident, used in the 2026-10-09 entry.

## europol-newsroom — Europol newsroom [standard/active, new, lookback 26 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 1 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging, 1 triaged and dropped by an earlier fire (`--items europol-newsroom` lists them)
  -  How Europe tracks down its wanted fugitives <https://www.europol.europa.eu/media-press/newsroom/news/how-europe-tracks-down-its-wanted-fugitives>
notes …l --direct <item>` and its datePublished give them. | 2026-11-16 (intel): recipe confirmed. Item dates come from `url --direct <item URL>` (datePublished); the body is in window.SERVER_DATA node.body.

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 11 unseen in-window item(s)
  - 2026-12-17 Schwachstellensuche mit KI: Airbus zählt 65 besonders kritische Sicherheitslücken <https://www.golem.de/news/schwachstellensuche-mit-ki-airbus-zaehlt-65-besonders-kritische-sicherheitsluecken-2612-216524.html>
  - 2026-12-17 Anzeige: Cyber Resilience Act in der Produktentwicklung umsetzen <https://www.golem.de/news/anzeige-cyber-resilience-act-in-der-produktentwicklung-umsetzen-2612-216408.html>
  - 2026-12-17 KI: Ex-Mitarbeiter werfen OpenAI und Anthropic Abstriche bei der Sicherheit vor <https://www.golem.de/news/ki-ex-mitarbeiter-werfen-openai-und-anthropic-abstriche-bei-der-sicherheit-vor-2612-216507.html>
  - 2026-12-17 Mit Linux-Exploits: Android-Malware macht sich heimlich selbst zum Admin <https://www.golem.de/news/ghostbroker-android-malware-verschafft-sich-mit-linux-exploits-root-zugriff-2612-216504.html>
  - 2026-12-17 (g+) Container-Sicherheit im Praxistest: Wie Fortigate den Datenverkehr zwischen Containern ... <https://www.golem.de/news/container-sicherheit-im-praxistest-wie-fortigate-den-datenverkehr-zwischen-containern-absichert-2612-216452.html>
  - 2026-12-17 IRL-Livestreams: Wenn die Bloßstellung von Passanten zum Geschäftsmodell wird <https://www.golem.de/news/irl-livestreams-wenn-die-blossstellung-von-passanten-zum-geschaeftsmodell-wird-2612-216443.html>
  - 2026-12-17 Dirty Wrap: Linux-Lücke verleiht innerhalb von Sekunden Root-Zugriff <https://www.golem.de/news/dirty-wrap-acht-jahre-alte-root-luecke-im-tls-modul-des-linux-kernels-entdeckt-2612-216493.html>
  - 2026-12-17 Gemini Titanium: Googles neue Security-KI soll Astra und Fable schlagen <https://www.golem.de/news/gemini-titanium-googles-neue-security-ki-soll-astra-und-fable-schlagen-2612-216492.html>
  - 2026-12-17 Oracle24Shell: 24 Jahre alte Sicherheitslücke gefährdet Oracle-Datenbankserver <https://www.golem.de/news/oracle24shell-24-jahre-alte-sicherheitsluecke-gefaehrdet-oracle-datenbankserver-2612-216483.html>
  - 2026-12-17 Gemini für Kinder: Google zahlt 1 Milliarde US-Dollar Rekordstrafe <https://www.golem.de/news/gemini-fuer-kinder-google-zahlt-1-milliarde-us-dollar-rekordstrafe-2612-216479.html>
  - 2026-12-17 Patches kommen: PHP Foundation warnt vor kritischen PHP-Lücken <https://www.golem.de/news/patches-kommen-php-foundation-warnt-vor-kritischen-php-luecken-2612-216476.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-17 En bref: Omega, Axpo, Swica… nouvelle série noire sur le front cyber suisse <https://www.ictjournal.ch/news/2026-12-17/en-bref-omega-axpo-swica-nouvelle-serie-noire-sur-le-front-cyber-suisse>
  - 2026-12-17 IA en entreprise: comment passer du pilote à la production <https://www.ictjournal.ch/articles/2026-12-17/ia-en-entreprise-comment-passer-du-pilote-a-la-production>
  - 2026-12-17 Record de cyberattaques signalées en Suisse, les agents IA aggravent la menace <https://www.ictjournal.ch/news/2026-12-17/record-de-cyberattaques-signalees-en-suisse-les-agents-ia-aggravent-la-menace>
  - 2026-12-17 Forrester anticipe une redistribution des dépenses IT sous l’effet de l’IA <https://www.ictjournal.ch/etudes/2026-12-17/forrester-anticipe-une-redistribution-des-depenses-it-sous-leffet-de-lia>
  - 2026-12-17 La CIO de Hublot va prendre la tête de l’IT de l’EPFL <https://www.ictjournal.ch/news/2026-12-17/la-cio-de-hublot-va-prendre-la-tete-de-lit-de-lepfl>
notes …. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 49 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items srf-news` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-17 Anstieg wegen KI-Agenten – Cybervorfälle bei kritischer Infrastruktur auf Rekordhoch <https://www.srf.ch/news/wirtschaft/anstieg-wegen-ki-agenten-cybervorfaelle-bei-kritischer-infrastruktur-auf-rekordhoch>
  - 2026-12-17 Conference League – Auch dank Goalie-Flop: Lugano siegt und steht im Achtelfinal <https://www.srf.ch/sport/fussball/conference-league/conference-league-auch-dank-goalie-flop-lugano-siegt-und-steht-im-achtelfinal>
  - 2026-12-17 5. Niederlage im 6. Spiel – 1:4 in Sofia: Thuns Europacup-Reise endet bei ZSKA <https://www.srf.ch/sport/fussball/conference-league/5-niederlage-im-6-spiel-1-4-in-sofia-thuns-europacup-reise-endet-bei-zska>
  - 2026-12-17 Krieg im Nahen Osten – Nepal verlangt Aufklärung zum Tod von UNO-Friedenssoldaten <https://www.srf.ch/news/international/nahost/krieg-im-nahen-osten-nepal-verlangt-aufklaerung-zum-tod-von-uno-friedenssoldaten>
  - … 45 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 13 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-17 Die Bundesanwaltschaft erhebt Anklage gegen zwei russische Staatsangehörige, die im Verdacht stehen, der Ransomware-Gruppe «8Base» anzugehören <https://www.admin.ch/de/newnsb/VaLWfFh2UncK>
  - 2026-12-17 Bodengestützte Luftverteidigung mittlerer Reichweite: Verträge für zusätzliche Feuereinheiten unterzeichnet <https://www.admin.ch/de/newnsb/1CnKTpY2K4Eh>
  - 2026-12-17 Ukraine: Bund unterstützt in Kyjiw Reparatur von beschädigten Wasser- und Energieinfrastrukturen <https://www.admin.ch/de/newnsb/xzjl3r-rMewd>
  - 2026-12-17 Austausch zwischen der Schweiz und China zur Zusammenarbeit in Wissenschaft und Technologie <https://www.admin.ch/de/newnsb/zuKpH7hNjU6D>
  - 2026-12-17 Verzugszinssatz soll in laufenden Betreibungen unverändert bleiben <https://www.admin.ch/de/newnsb/xxP8fZNUgKmo>
  - 2026-12-17 Lumpy-Skin-Krankheit: Sömmerung in Frankreich 2027 unter Auflagen erlaubt <https://www.admin.ch/de/newnsb/o5XzH5FX0-BZ>
  - 2026-12-17 Publikationshinweis: Schweiz unterzeichnet bilaterale Luftverkehrsabkommen mit Mosambik und Eswatini <https://www.admin.ch/de/newnsb/BfADW-KeS14a>
  - 2026-12-17 ESTI – Therabody, Inc. ruft Theragun G4PRO Charger wegen Brandgefahr zurück <https://www.admin.ch/de/newnsb/fq-mELiawUt2>
  - 2026-12-17 Asylstatistik November 2026 <https://www.admin.ch/de/newnsb/e2ExafJJXAcR>
  - 2026-12-17 Konjunkturprognose: Leichte Aufhellung der Aussichten <https://www.admin.ch/de/newnsb/ndCQVoGHmtSD>
  - 2026-12-17 BFU – SRAM ruft ROCKSHOX ZEB Federgabeln wegen Sturzgefahr zurück <https://www.admin.ch/de/newnsb/Td1nhGawcpkq>
  - 2026-12-17 Die Baupreise sind im Oktober 2026 um 1,2% gestiegen <https://www.admin.ch/de/newnsb/GUiZxZY3QCXe>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items news-admin-ch`
notes …e not cyber items, so content_scope is general-news. | 2026-12-02 2026-12-02 (intel run): promoted candidate to active, sources.promotion_due (cited by published entries from at least 3 distinct runs)

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-17 FortiWeb : la faille critique CVE-2026-142383 est exploitée pour créer des comptes admins pirates <https://www.it-connect.fr/fortiweb-cve-2026-142383-faille-exploitee/> [covered? CVE-2026-142383 → 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path (publisher not cited, dated after its last update)]
  - 2026-12-17 SkillSpector : auditer la sécurité des skills de vos agents IA avant de les installer <https://www.it-connect.fr/skillspector-auditer-securite-skills-agents-ia/>
  - 2026-12-17 Oracle24Shell : cette faille vieille de 24 ans permet de prendre le contrôle d’un serveur Oracle Database <https://www.it-connect.fr/oracle24shell-cve-2026-127507-oracle-database/> [covered? CVE-2026-127507 → 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves (publisher not cited, dated after its last update)]
  - 2026-12-17 GPT-6.3 Astra a deviné des codes d’iPhone sans voir l’écran, en suivant les mouvements du pouce <https://www.it-connect.fr/gpt-6-3-astra-code-iphone-video/>
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 12 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-17 La police genevoise sensibilise les seniors contre les cyberescroqueries <https://www.rts.ch/info/regions/geneve/2026/article/la-police-genevoise-sensibilise-les-seniors-contre-les-cyberescroqueries-29451771.html?rts_source=rss_t>
  - 2026-12-17 Le Bureau du Grand Conseil autorise une nouvelle enquête pénale contre Valérie Dittli <https://www.rts.ch/info/regions/vaud/2026/article/valerie-dittli-le-bureau-du-grand-conseil-vaudois-autorise-une-nouvelle-enquete-penale-29451940.html?rts_source=rss_t>
  - 2026-12-17 Le Tessin fête Ignazio Cassis et Marco Chiesa à Bellinzone lors d'une journée historique <https://www.rts.ch/info/regions/autres-cantons/2026/article/tessin-ignazio-cassis-et-marco-chiesa-fetes-a-bellinzone-29451521.html?rts_source=rss_t>
  - 2026-12-17 Faute de repreneur, les journaux gratuits GHI et Lausanne Cités tirent la prise <https://www.rts.ch/info/economie/2026/article/ghi-et-lausanne-cites-arret-definitif-de-deux-journaux-gratuits-29451229.html?rts_source=rss_t>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 4 unseen in-window item(s)
  - 2026-12-17 Philippe Nantermod: «Die Auslandschweizer wären die ersten, die unter dem Scheitern der Bilateralen III leiden würden» <https://www.swissinfo.ch/ger/schweizer-politik/philippe-nantermod-die-auslandschweizer-w%c3%a4ren-die-ersten-die-unter-dem-scheitern-der-bilateralen-iii-leiden-w%c3%bcrden/92562121?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-17 Wie verbringen Sie als Auslandschweizer oder Auslandschweizerin die Festtage? <https://www.swissinfo.ch/ger/auslandschweizer-gemeinschaft/wie-verbringen-sie-als-auslandschweizer-oder-auslandschweizerin-die-festtage/92555053?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-17 Themenseite «Klimawandel» offline: Hat die World Meteorological Organisation in Genf ihre Kommunikation geändert? <https://www.swissinfo.ch/ger/genfer-organisationen/themenseite-klimawandel-offline-hat-die-world-meteorological-organisation-in-genf-ihre-kommunikation-ge%c3%a4ndert/92551993?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items swissinfo-ger`
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 162 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-17 Rumäniens Geheimdienst: Russische Sabotageversuche vereitelt <https://www.cash.ch/news/rumaniens-geheimdienst-russische-sabotageversuche-vereitelt-993778>
  - 2026-12-17 Finnland warnt vor russischer Spionage über Messenger <https://www.cash.ch/news/finnland-warnt-vor-russischer-spionage-uber-messenger-993655>
  - 2026-12-17 Teslas Cybercab-Robotaxi verirrt sich in Fussgänger-Promenade <https://www.cash.ch/news/top-news/teslas-cybercab-robotaxi-verirrt-sich-in-fussganger-promenade-993485>
  - 2026-12-17 Chiphersteller Micron verdient dank KI-Boom glänzend - Wachstum bleibt hoch <https://www.cash.ch/news/chiphersteller-micron-verdient-dank-ki-boom-glanzend-wachstum-bleibt-hoch-993783>
  - 2026-12-17 Venezuelas Ex-Staatschef Maduro fordert erneut Einstellung von US-Verfahren <https://www.cash.ch/news/venezuelas-ex-staatschef-maduro-fordert-erneut-einstellung-von-us-verfahren-993782>
  - 2026-12-17 Machtkampf bei Vail: Konzern will umstrittene Stimmen berücksichtigen lassen <https://www.cash.ch/news/machtkampf-bei-vail-konzern-will-umstrittene-stimmen-berucksichtigen-lassen-993781>
  - … 156 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen · recipe `sitemap https://www.bs.ch/medienmitteilungen --prefix https://www.bs.ch/medienmitteilungen/`
probe: new, 4 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Brandfall Staatsanwaltschaft Am Donnerstag, 17. Dezember 2026, circa 06.50 Uhr hat die Berufsfeuerwehr der Rettung Basel-Stadt zu einem Brand an den Meret Oppenheim-Platz ausrücken müssen. Dort stand <https://www.bs.ch/medienmitteilungen/2026-brandfall-25>
  -  S-Bahn-Ausbau in Riehen: Gemeinderat und Regierung verzichten auf Variante mit Tunnel Regierungsrat Künftig soll die S-Bahn zwischen Basel und Lörrach viermal pro Stunde verkehren. Dieses Angebot ist <https://www.bs.ch/medienmitteilungen/2026-s-bahn-ausbau-riehen-gemeinderat-und-regierung-verzichten-auf-variante-mit-tunnel>
  -  Weihnachtsfeier auf dem Friedhof am Hörnli an Heiligabend Bau- und Verkehrsdepartement Die traditionelle öffentliche Weihnachtsfeier auf dem Friedhof am Hörnli lädt wieder an Heiligabend zu einem Mome <https://www.bs.ch/medienmitteilungen/bvd/2026-weihnachtsfeier-auf-dem-friedhof-am-hoernli-heiligabend>
  -  Basel verbindet: Massnahmen gegen Einsamkeit Gesundheitsdepartement Vor den Festtagen lanciert das Gesundheitsdepartement die Plattform «Basel verbindet» gegen Einsamkeit. Sie bündelt bestehende Angeb <https://www.bs.ch/medienmitteilungen/gd/2026-basel-verbindet-massnahmen-gegen-einsamkeit>
notes …ct` per item (S2). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the listing's release links read as an undated sitemap (24 items).

## vd-ch-press-releases — Etat de Vaud (communiqués de presse) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud · recipe `sitemap https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud --prefix https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Le Conseil d’État prend acte des observations de la COGES dont certaines sont déjà mises en œuvre <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/le-conseil-detat-prend-acte-des-observations-de-la-coges-dont-certaines-sont-deja-mises-en-oeuvre>
  -  Rapport spécifique de la COGES sur le bouclier fiscal : accumulation de lacunes et dilution des responsabilités <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/rapport-specifique-de-la-coges-sur-le-bouclier-fiscal-accumulation-de-lacunes-et-dilution-des-responsabilites>
notes …e landing teasers). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the communiqués listing read as an undated sitemap (10 per page).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 9 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Linke, Grüne und SPD wollen den Zugang zum Gymnasium erleichtern. Künftig sollen für die Gymnasialempfehlung alle Schulfächer zählen. Die Änderungen könnten ab dem Schuljahr 2028/29 gelten. <https://www.rbb24.de/politik/beitrag/2026/11/berlin-rgr-koalitionsverhandlungen-aenderungen-aufnahmeverfahren-gymnasien.html>
  -  Offener Brief Prominente fordern schnelle Prüfung eines AfD-Verbotsantrages <https://www.rbb24.de/politik/beitrag/2026/12/afd-verbot-offener-brief-daniel-bruehl-hape-kerkeling-bela-b-kuet-kroemer-Armin-rohde.html>
  -  Berlin Christoph Keller ist neuer Bezirksbürgermeister von Mitte <https://www.rbb24.de/politik/beitrag/2026/12/berlin-mitte-bvv-christoph-keller-neuer-bezirksbuergermeister.html>
  -  Zusatzkosten von 39 Millionen Euro Mitarbeitende von Berliner Hochschulen bekommen Hauptstadtzulage <https://www.rbb24.de/politik/beitrag/2026/12/berlin-hochschulen-mitarbeiter-hauptstadtzulage-senat-kosten.html>
  -  Ex-Verkehrsminister Andreas Scheuer ist wegen Falschaussage im Untersuchungsausschuss zur gescheiterten Pkw-Maut verurteilt worden. Er und sein früherer Staatssekretär erhielten jeweils sechs Monate H <https://www.rbb24.de/politik/beitrag/2026/12/andreas-scheuer-ex-bundesverkehrsminister-geldstrafe-vorwurf-falschaussage-gericht.html>
  -  Kompakt-Variante Neue Haupt-Feuerwache in Neuruppin wird kleiner und günstiger <https://www.rbb24.de/politik/beitrag/2026/12/neuruppin-neubau-feuerwehr-wache-planung-kosten-kleiner-guenstiger.html>
  -  Strecke Berlin-Kostrzyn Ostbahn soll Teil des militärischen Verkehrsnetzes werden <https://www.rbb24.de/politik/beitrag/2026/12/ostbahn-berlin-brandenburg-polen-militaerisches-verkehrsnetz.html>
  -  Tourismus Brandenburg an der Havel führt Übernachtungssteuer ein <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-havel-steuer-gast-tourist-uebernachtung.html>
  -  Der Brandenburger Landtag verabschiedet diese Woche einen Doppelhaushalt, der es in sich hat. Er ist so groß ist wie noch nie in der Geschichte des Landes. Wer gewinnt, wer verliert? <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-doppelhaushalt-gewinner-verlierer-analyse-finanzen.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 40 unseen in-window item(s) · the feed reaches back only to 2026-12-17T06:00Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-17 Betreiber von Online-Drogenhandel im Darknet muss in Haft <https://www.tagesschau.de/inland/gesellschaft/haftstrafe-fuer-betreiber-von-drogenhandel-darknet-100.html>
  - 2026-12-18 Bundestag schließt Lücke bei Rentenausgleich nach Scheidung <https://www.tagesschau.de/inland/innenpolitik/rentenausgleich-scheidung-bundestag-100.html>
  - 2026-12-18 Initiative von zehn Bundesländern: Bundesrat berät über AfD-Prüfverfahren <https://www.tagesschau.de/inland/innenpolitik/bundesrat-afd-100.html>
  - 2026-12-18 Bundeswehr: Wehrübung für Reservisten zukünftig verpflichtend <https://www.tagesschau.de/inland/innenpolitik/reservisten-wehruebungen-100.html>
  - … 36 more: `python3 tools/plan_sweep.py <run-id> --items tagesschau`
notes …notifications, Bundestag, supermarket refrigeration wave); RSS https://www.tagesschau.de/xml/rss2/ reads direct and article pages read with extract. Candidate: promote to active after 3 contributing runs. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## vd-grand-conseil — Etat de Vaud, Grand Conseil (session agendas) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/seance-gc/1033714 · recipe `sitemap https://www.vd.ch/gc/seances-du-grand-conseil --prefix https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Séance du Grand Conseil du mardi 22 décembre 2026 <https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/seance-gc/1033724>
notes …2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the session listing read as an undated sitemap (257 detail-seance links, newest first).

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 7 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items watson-ch-digital` lists them)
  - 2026-12-17 Digitec Galaxus angeblich gehackt – 450'000 Datensätze stehen auf dem Spiel <https://www.watson.ch/schweiz/digital/788846764-digitec-galaxus-angeblich-gehackt-daten-von-450-000-nutzern-gestohlen>
  - 2026-12-17 Bis 669 Kilometer auf dem Papier – so weit kommt Peugeots E-5008 im Winter wirklich <https://www.watson.ch/digital/reviews/942836672-bis-669-km-nach-wltp-so-weit-kommt-peugeots-e-5008-im-winter-wirklich>
  - 2026-12-17 Reservations-System von tausenden Restaurants und Gastrobetrieben gehackt – mit Folgen <https://www.watson.ch/digital/analyse/877245601-gefaehrliche-phishing-welle-betrifft-schweizer-gastrobetriebe-und-kunden>
  - 2026-12-17 Zürcher Regierung will kein Verbot von Smart Glasses <https://www.watson.ch/schweiz/digital/450940495-zuercher-regierung-will-kein-verbot-von-smart-glasses>
  - 2026-12-17 «Apfelsaft naturtrüb» zu langer Haftstrafe verurteilt – wegen Drogenhandel im Darknet <https://www.watson.ch/digital/drogen/742650752-darknet-drogenplattform-archetyp-market-9-jahre-haft-fuer-betreiber>
  - 2026-12-17 EU verhängt Milliardenstrafe gegen TikTok <https://www.watson.ch/digital/eu/917133584-eu-verhaengt-milliardenstrafe-gegen-tiktok>
  - 2026-12-17 In diesem Land kaufen 98 % der Privatkunden ein E-Auto und wir meinen nicht Norwegen <https://www.watson.ch/digital/auto/823215067-in-daenemark-kaufen-98-prozent-der-privatkunden-ein-e-auto>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss · recipe `sitemap https://polizeiticker.ch/news-sitemap.xml`
probe: new, 31 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-17 Schweiz – Anklage gegen zwei mutmassliche «8Base»-Hacker <https://polizeiticker.ch/artikel/schweiz-anklage-gegen-zwei-mutmassliche-8base-hacker-298097>
  - 2026-12-17 Rückruf von Theragun Ladegeräten wegen Brandgefahr <https://polizeiticker.ch/artikel/rueckruf-von-theragun-ladegeraeten-wegen-brandgefahr-298119>
  - 2026-12-17 Freienbach SZ – Polizei entdeckt Deliktsgut bei Autokontrolle <https://polizeiticker.ch/artikel/freienbach-sz-polizei-entdeckt-deliktsgut-bei-autokontrolle-298107>
  - 2026-12-17 Kanton St.Gallen – Fünf Einbruchsdelikte und eine Festnahme <https://polizeiticker.ch/artikel/kanton-stgallen-fuenf-einbruchsdelikte-und-eine-festnahme-298105>
  - … 27 more: `python3 tools/plan_sweep.py <run-id> --items polizeiticker-ch`
notes …2-06 category news added: a relay of every canton's communiques, so the planner's press rules (security headlines first, three others, quiet past 15 with none) apply to it like the other general press

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 5 unseen in-window item(s)
  - 2026-12-17 Der Kampf um die Bilateralen III hat das Potenzial zur Staatskrise <https://onlinereports.ch/a/der-kampf-um-die-bilateralen-iii-hat-das-potenzial-zur-staatskrise>
  - 2026-12-17 SP-Doyen Fritz Epple 101-jährig gestorben <https://onlinereports.ch/a/sp-doyen-fritz-epple-101-jaehrig-gestorben>
  - 2026-12-17 Tunnel vom Tisch, Doppelspur auf Eis <https://onlinereports.ch/a/s-bahn-ausbau-in-riehen-der-tunnel-ist-vom-tisch>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items onlinereports-ch`
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 16 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  In aula Una maxi multa e un milione da restituire per anni di tasse non pagate <https://www.cdt.ch/news/ticino/una-maxi-multa-e-un-milione-da-restituire-per-anni-di-tasse-non-pagate-447524>
  -  Gli appuntamenti Marco Chiesa e Ignazio Cassis, la data da segnare è il 1. gennaio <https://www.cdt.ch/news/ticino/marco-chiesa-e-ignazio-cassis-la-data-da-segnare-e-il-1-gennaio-447543>
  -  L'intervista Marco Chiesa: «Io porto il Canton Ticino a Berna» <https://www.cdt.ch/news/ticino/marco-chiesa-io-porto-il-canton-ticino-a-berna-447526>
  -  L'intervista Ignazio Cassis con gli occhi lucidi: «Non basterebbero mille vite» <https://www.cdt.ch/news/ticino/ignazio-cassis-con-gli-occhi-lucidi-non-basterebbero-mille-vite-447513>
  -  Meteo Maltempo in Ticino, allerta neve e pioggia fino a domenica <https://www.cdt.ch/news/ticino/maltempo-in-ticino-allerta-neve-e-pioggia-fino-a-domenica-447493>
  -  Giustizia Nove milioni persi al casinò? Serve una perizia <https://www.cdt.ch/news/ticino/nove-milioni-persi-al-casino-serve-una-perizia-447475>
  -  Bilancio Più risorse da dedicare al territorio per accrescerne il potenziale <https://www.cdt.ch/news/ticino/piu-risorse-da-dedicare-al-territorio-per-accrescerne-il-potenziale-447544>
  -  La giornata Ignazio Cassis commosso fino alle lacrime, Marco Chiesa emozionato sul palco di Bellinzona <https://www.cdt.ch/news/ticino/ignazio-cassis-commosso-fino-alle-lacrime-marco-chiesa-emozionato-sul-palco-di-bellinzona-447451>
  -  Leventina Ritom, la centrale riparte tre mesi dopo l'esplosione <https://www.cdt.ch/news/ticino/ritom-la-centrale-riparte-tre-mesi-dopo-lesplosione-447449>
  -  Novità Geely e Farizon arrivano a Giubiasco <https://www.cdt.ch/news/ticino/geely-e-farizon-arrivano-a-giubiasco-447446>
  -  Lo scenario ITA Airways punta su Malpensa, concorrenza «in casa» per Swiss? <https://www.cdt.ch/news/ticino/ita-airways-punta-su-malpensa-concorrenza-in-casa-per-swiss-447441>
  -  Sotto la lente Slitta l'apertura delle scuole nel comparto Bosciorina <https://www.cdt.ch/news/ticino/slitta-lapertura-delle-scuole-nel-comparto-bosciorina-447426>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items cdt-ch-ticino`
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 86 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items 20min-ch` lists them) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-17 Cyberangriffe mit KI: Experte erwartet Ausfälle kritischer Infrastruktur <https://www.20min.ch/story/cybersecurity-experte-werden-bald-erste-ausfaelle-kritischer-infrastruktur-sehen-103687254>
  - 2026-12-17 Hacker-Angriffe auf Schweizer Firmen: Bundesanwaltschaft klagt zwei Russen an <https://www.20min.ch/story/cyberkriminalitaet-hacker-angriffe-auf-schweizer-firmen-bund-klagt-zwei-russen-an-103687273>
  - 2026-12-17 Aleno gehackt: Reservationssystem von Restaurants Opfer eines Cyberangriffs <https://www.20min.ch/story/cyberangriff-achtung-betrugsfalle-gastro-reservationssystem-gehackt-103686923>
  - 2026-12-18 Kristina Errington: Familienhund greift Influencerin im Gesicht an <https://www.20min.ch/story/nach-biss-im-spital-nicht-wiederzuerkennen-familienhund-greift-influencerin-an-103687440>
  - 2026-12-18 Kanye West trägt Gürtel im Stil des Appenzeller Chüeligurts <https://www.20min.ch/story/an-geburtstagsfeier-kanye-ganz-urchig-rapper-zeigt-sich-mit-appenzeller-chueeligurt-103687430>
  - 2026-12-18 Speed-Team der Frauen: Suter will auch von den Jungen profitieren <https://www.20min.ch/story/corinne-suter-ich-muss-von-den-jungen-profitieren-nicht-nur-sie-von-mir-103687413>
  - … 80 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: failed — upstream HTTP 473
notes …iff before extracting any. | 2026-12-02 2026-12-02 (2026-12-02T2329Z-intel, S2): the export sitemap is 4.8 MB with every row twice; never print it, parse loc and lastmod with python and sort by lastmod. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the export XML reads as a lastmod sitemap, each release titled from its ?mm= slug.

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.ots.at/ · recipe `extract https://www.ots.at/presseaussendung/OTS_20260930_OTS0034/wien-datensicherheit-hat-hohen-stellenwert-sicherheitsluecke-umgehend-geschlossen`
notes … newest releases (about 3 h), so a 168 h lookback sweep is impossible through it. | 2026-11-03 (S2): the feed holds only about 3 h of releases, so a 145 h lookback is impossible, and the sampled content is party-political press releases; consider retiring. | 2026-11-25 intel fire (v4.25): the feed holds only hours to about 1.5 days, so a 146 to 168 h lookback cannot be swept; retirement candidate.

## asd-acsc-alerts — ASD's Australian Cyber Security Centre (cyber.gov.au), alerts and advisories [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.cyber.gov.au/alerts-and-advisories · recipe `extract https://www.cyber.gov.au/alerts-and-advisories`
notes … the Australian government-sector incidents of this fire (Tasmania, Attorney-General's Department) had no vector, so nothing published from it yet. | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-10-09T0255Z-intel; sources.promotion_due)

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 26 h, rss, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …change 8 times; the intermittent in-container TLS drop recorded since 2026-10-31, a transport block that never demotes; no recipe change. | 2026-12-15 2026-12-15 (2026-12-15T0355Z-intel): the daily sweep flagged the feed unreachable (TCP reset on the in-container transport, the intermittent drop recorded since 2026-10-31); an immediate --only re-probe answered, so no demotion and no recipe change.

## cyberattaque-org — Cyberattaque.org [standard/active, rotation, lookback 26 h, webfetch, rel C, health webfetch-only: read it with `WebFetch`]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: failed — feed unreadable: direct=(Connection reset by peer), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …r older posts. | 2026-12-11 2026-12-11 (2026-12-11T0355Z-intel): the feed and every article page reset the connection on url --direct and fail on extract; WebFetch with the outbound-links template reads the feed and article pages, so fetch_method is webfetch. | 2026-12-13 2026-12-13 audit: WebFetch read the feed: eight items of 2026-12-12 and 2026-12-13, French incident news, current and on topic.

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

## intrinsec — Intrinsec [standard/active, rotation, lookback 26 h, rss, rel B]
url https://www.intrinsec.com/blog/ · feed https://www.intrinsec.com/feed/
probe: failed — feed unreadable: direct=(upstream HTTP 503); jina returned no items
notes …tra-id/), not under /blog/.. AVOID: Don't assume article URLs live under /blog/{slug} — they're root-level slugs. Some posts are in French; content is bilingual.. | 2026-07-05 admiralty audit: B — original European CTI research (bilingual FR/EN); root-level article slugs. HIGH->B, stays active. | 2026-10-04: S2 verified the dated feed https://www.intrinsec.com/feed/ (10 items); rss_url now pinned.

## latele-ch — La Télé (latele.ch) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://latele.ch/articles
notes …Added 2026-12-12T0356Z-intel: carries Keystone-ATS dispatches and the canton of Neuchâtel's own statements (Neuchâtel shutdown 2026-12-09 and follow-ups); article pages read with extract, some headline URLs do not resolve through news-resolve. | 2026-12-13 general-news regional press: the listing has no security vocabulary by design, scope set to general-news (2026-12-13 health sweep)

## Home-country press sweep
The planner's incident-headline sweep of the home country's press is in `slice.S4.md` § Home-country press sweep: read it for public-body, authority and policy stories before your own `news-search`, and claim a story before you drill it.

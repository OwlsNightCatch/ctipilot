# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (the planner's press sweep closing `slice.S4.md` first, then `news-search` in DE/FR/IT for a named lead or a term it lacks)? What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 49 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-18 joint statement on the increased level of cyber threat activities across the union <https://www.enisa.europa.eu/news/joint-statement-on-the-increased-level-of-cyber-threat-activities-across-the-union>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 11 unseen in-window item(s)
  - 2026-12-18 Viele Lücken, erste Exploits: Apple-Nutzer sollten dringend patchen <https://www.heise.de/news/Viele-Luecken-erste-Exploits-Apple-Nutzer-sollten-dringend-patchen-11566672.html>
  - 2026-12-18 Hackerangriff trifft Polens Energiekonzern Orlen in mehreren Ländern <https://www.heise.de/news/Cyberangriff-auf-Mineraloelkonzern-Orlen-stoert-Kartenzahlungen-11566595.html>
  - 2026-12-18 Quishing-Masche: Betrüger verschicken gefälschte apoBank-Schreiben <https://www.heise.de/news/Einschreiben-Quishing-Ausgekluegelte-Betrugsmaschen-zielen-auf-apoBank-Kunden-11563567.html>
  - 2026-12-18 Südkorea will Strafmaß für Cyberattacken verdoppeln <https://www.heise.de/news/Suedkorea-will-Strafmass-fuer-Cyberattacken-verdoppeln-11566412.html>
  - 2026-12-18 IPFire zeigt, wo es im Netzwerk hakt <https://www.heise.de/news/Firewall-Distribution-IPFire-bekommt-neues-Netzwerk-Monitoring-11566223.html>
  - 2026-12-18 Windows-Update-Fehler „0x800f081f“: Reparatur oder Überinstallation empfohlen <https://www.heise.de/news/Windows-Update-Fehler-0x800f081f-Reparatur-oder-Ueberinstallation-empfohlen-11566169.html>
  - 2026-12-18 systemd lernt Rust und sichert Festplatten doppelt ab <https://www.heise.de/news/systemd-263-Doppelt-haelt-besser-auch-beim-Entsperren-11566031.html>
  - 2026-12-18 Anonymisierendes Linux Tails 7.19.1 schließt Sicherheitslücken <https://www.heise.de/news/Anonymisierendes-Linux-Tails-7-19-1-schliesst-Sicherheitsluecken-11566079.html>
  - 2026-12-18 Linux-Lücke „Dirty Wrap“ ermöglicht Rechteausweitung <https://www.heise.de/news/Dirty-Wrap-Linux-Luecke-verschafft-Root-Rechte-11565544.html>
  - 2026-12-18 VMware: Angreifer können aus virtuellen Maschinen ausbrechen <https://www.heise.de/news/VMware-Angreifer-koennen-aus-virtuellen-Maschinen-ausbrechen-11565586.html>
  - 2026-12-18 Angriffe auf Barracuda ESG, Drupal, PingAM und SonicWall <https://www.heise.de/news/Angriffe-auf-Barracuda-ESG-Drupal-PingAM-und-SonicWall-11565434.html> [covered? pingam → 2026-12-18/cve-2026-133146-ping-identity-pingam-a-registered-username (publisher not cited, dated after its last update); drupal → 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access (publisher not cited, dated after its last update)]
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 13 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-18 Cyberangriff auf Gastro-Reservationssystem Aleno <https://www.inside-it.ch/cyberangriff-auf-gastro-reservationssystem-aleno-20261218>
  - 2026-12-18 Galaxus meldet Cyberangriff auf Servicepartner <https://www.inside-it.ch/galaxus-meldet-cyberangriff-auf-servicepartner-20261218>
  - 2026-12-18 Gründer und CEO sprechen über iWays Zukunft <https://www.inside-it.ch/gruender-und-ceo-sprechen-ueber-iways-zukunft-20261218>
  - 2026-12-18 Bund vergibt Red-Hat-Aufträge für 49 Millionen <https://www.inside-it.ch/bund-vergibt-red-hat-auftraege-fuer-49-millionen-20261218>
  - 2026-12-18 Skyguide ernennt neuen CTO <https://www.inside-it.ch/skyguide-ernennt-neuen-cto-20261218>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items inside-it-ch`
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

## ccn-cert-es — CCN-CERT (Spain) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://www.ccn.cni.es/es/actualidad-ccn · feed https://www.ccn.cni.es/es/actualidad-ccn?format=feed&type=atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 CPSOT, nuevo Catálogo de Productos de Seguridad para Entornos OT <https://www.ccn.cni.es/es/actualidad-ccn/1430-cpsot-nuevo-catalogo-de-productos-de-seguridad-para-entornos-ot>
notes … cadence ~2 in Sept 2026 (AL 08/26 15 Sep, AL 09/26 28 Sep) with other CCN news in between; CERT-only content on the challenged host (technical reports, IA) stays reader-only. (2026-09-29T2134Z-audit)

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 26 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 11 unseen in-window item(s)
  - 2026-12-18 Aggiornamenti di sicurezza per LibreOffice <https://www.acn.gov.it/portale/w/aggiornamenti-di-sicurezza-per-libreoffice-4>
  - 2026-12-18 Vulnerabilità in prodotti VMware <https://www.acn.gov.it/portale/w/vulnerabilita-in-prodotti-vmware-10>
  - 2026-12-18 Risolte vulnerabilità in ServiceNow AI Platform <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-servicenow-ai-platform>
  - 2026-12-18 Risolte vulnerabilità in Google Chrome <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-google-chrome-91>
  - 2026-12-18 Aggiornamenti di sicurezza Tenable <https://www.acn.gov.it/portale/w/aggiornamenti-di-sicurezza-tenable-4>
  - 2026-12-18 Claris FileMaker Server: rilevato sfruttamento attivo della CVE-2026-86934 <https://www.acn.gov.it/portale/w/claris-filemaker-server-rilevato-sfruttamento-attivo-della-cve-2026-86934> [covered? CVE-2026-86934 → 2026-12-18/cve-2026-86934-claris-filemaker-server-web-publishing-engine (publisher not cited, dated after its last update)]
  - 2026-12-18 Risolte vulnerabilità in PHP <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-php-1>
  - 2026-12-18 Node.js: rilevata vulnerabilità critica <https://www.acn.gov.it/portale/w/node.js-rilevata-vulnerabilita-critica>
  - 2026-12-18 SonicWall: segnalati possibili tentativi di sfruttamento della CVE-2026-152654 <https://www.acn.gov.it/portale/w/sonicwall-segnalati-possibili-tentativi-di-sfruttamento-della-cve-2026-152654> [covered? CVE-2026-152654 → 2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api (publisher not cited, dated after its last update)]
  - 2026-12-18 Barracuda Email Security Gateway: rilevato sfruttamento in rete della CVE-2026-151754 <https://www.acn.gov.it/portale/w/barracuda-email-security-gateway-rilevato-sfruttamento-in-rete-della-cve-2026-151754> [covered? CVE-2026-151754 → 2026-12-17/cve-2026-151754-barracuda-email-security-gateway (publisher not cited, dated after its last update)]
  - 2026-12-18 Drupal: rilevato sfruttamento in rete della CVE-2026-154269 <https://www.acn.gov.it/portale/w/drupal-rilevato-sfruttamento-in-rete-della-cve-2026-154269> [covered? CVE-2026-154269 → 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access (publisher not cited, dated after its last update)]
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 26 h, webfetch, rel C, health webfetch-only: read it with `WebFetch`]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-18T05:01Z: read the listing for what the source published between the lookback start and then
  - 2026-12-18 Belgique : le fisc victime d’une nouvelle cyberattaque, des données personnelles et bancaires dérobées <https://www.cyberattaque.org/belgique-le-fisc-victime-dune-nouvelle-cyberattaque-des-donnees-personnelles-et-bancaires-derobees/>
  - 2026-12-18 Bitstack : les IBAN et soldes de comptes de ses clients menacés après un incident chez Xpollens <https://www.cyberattaque.org/bitstack-les-iban-et-soldes-de-comptes-de-ses-clients-menaces-apres-un-incident-chez-xpollens/>
  - 2026-12-18 Passage du Désir : les achats intimes de ses clients exposés après une cyberattaque <https://www.cyberattaque.org/passage-du-desir-les-achats-intimes-de-ses-clients-exposes-apres-une-cyberattaque/>
  - 2026-12-18 IKEA : une cyberattaque mondiale menace les données de ses clients <https://www.cyberattaque.org/ikea-une-cyberattaque-mondiale-menace-les-donnees-de-ses-clients/>
  - 2026-12-18 Cyberattaque au ministère de la Santé : des signalements sensibles exposés <https://www.cyberattaque.org/cyberattaque-au-ministere-de-la-sante-des-signalements-sensibles-exposes/>
  - 2026-12-18 alwaysdata : l’intégralité des données hébergées exposée après une cyberattaque <https://www.cyberattaque.org/alwaysdata-lintegralite-des-donnees-hebergees-exposee-apres-une-cyberattaque/>
  - 2026-12-18 Leocare : les données personnelles de ses assurés dérobés lors d’une cyberattaque <https://www.cyberattaque.org/leocare-les-donnees-personnelles-de-ses-assures-derobes-lors-dune-cyberattaque/>
  - 2026-12-18 Cyberattaque au Club Med : les hackers exploitent déjà les données de réservation des clients <https://www.cyberattaque.org/cyberattaque-au-club-med-les-hackers-exploitent-deja-les-donnees-de-reservation-des-clients/>
  - 2026-12-18 Enseignement catholique : des milliers de CV et diplômes en fuite <https://www.cyberattaque.org/enseignement-catholique-des-milliers-de-cv-et-diplomes-en-fuite/>
  - 2026-12-18 Laboratoires Texinfine : près de 28 000 comptes clients en fuite après une cyberattaque <https://www.cyberattaque.org/laboratoires-texinfine-pres-de-28-000-comptes-clients-en-fuite-apres-une-cyberattaque/>
notes …-direct and fail on extract; WebFetch with the outbound-links template reads the feed and article pages, so fetch_method is webfetch. | 2026-12-13 2026-12-13 audit: WebFetch read the feed: eight items of 2026-12-12 and 2026-12-13, French incident news, current and on topic. | 2026-12-18 2026-12-18: WebFetch of the feed works (10 items of 2026-12-17); in-container transports reset, recipe unchanged

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-18 Cybercriminalité : 8 coups de filet et sanctions du 18 décembre 2026 (dont Chaos) <https://dcod.ch/2026/12/18/cybercriminalite-18-decembre-2026/>
  - 2026-12-18 Expresso 18.12 : PHP publiera des correctifs critiques jeudi <https://dcod.ch/2026/12/18/expresso-18-decembre-2026/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## infoguard-ch — InfoGuard [standard/active, new, lookback 26 h, rss, rel B]
url https://www.infoguard.ch/en/blog · feed https://www.infoguard.ch/en/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Post-Quantum Cryptography: How to Plan a Structured Migration <https://www.infoguard.ch/en/blog/structured-pqc-migration>
notes …026-07-05 admiralty audit: B — original Swiss IR research (own caseload) mixed with marketing; regionally valuable. HIGH->B, stays active. | 2026-09-30 intel run (S2): an RSS feed exists at this path.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 26 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 15 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-18 VMware : trois failles critiques permettent de s'échapper d'une machine virtuelle <https://www.lemondeinformatique.fr/infrastructure-cloud/vmware-trois-failles-critiques-permettent-de-s-echapper-d-une-machine-virtuelle>
  - 2026-12-18 Mistral 5 Nano et Flash : Mistral AI s'attaque aux coûts d'inférence avec Nvidia <https://www.lemondeinformatique.fr/donnees-ia/mistral-5-nano-et-flash-mistral-ai-s-attaque-aux-couts-d-inference-avec-nvidia>
  - 2026-12-18 Google lance Gemini Helium, un modèle taillé pour les architectures multi-agents <https://www.lemondeinformatique.fr/donnees-ia/google-lance-gemini-helium-un-modele-taille-pour-les-architectures-multi-agents>
  - 2026-12-18 Qualcomm confirme des suppressions de postes dans le monde et chez Alphawave <https://www.lemondeinformatique.fr/it-direction/qualcomm-confirme-des-suppressions-de-postes-dans-le-monde-et-chez-alphawave>
  - 2026-12-18 Nvidia renforce la surveillance des utilisateurs de ses puces chez les fournisseurs cloud <https://www.lemondeinformatique.fr/cybersecurite-conformite/nvidia-renforce-la-surveillance-des-utilisateurs-de-ses-puces-chez-les-fournisseurs-cloud>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items le-monde-info`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ncc-research — NCC Group Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.nccgroup.com/research-blog/ · recipe `sitemap https://www.nccgroup.com/research-blog/ --prefix https://www.nccgroup.com/research/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  midimorphosis exploiting a windows 11 privilege escalation vulnerability with a teensy usb device <https://www.nccgroup.com/research/midimorphosis-exploiting-a-windows-11-privilege-escalation-vulnerability-with-a-teensy-usb-device/>
notes …ed exists, so the probe reads the research-blog listing page as an undated sitemap (v4.68: links under /research/, compared with the last fire's read). Prompted by the 2026-12-06T0355Z-intel retro R5.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 10 unseen in-window item(s)
  - 2026-12-18 Samsung übernimmt US-Kühlspezialisten Modexus für 14,5 Milliarden US-Dollar <https://www.netzwoche.ch/news/2026-12-18/samsung-uebernimmt-us-kuehlspezialisten-modexus-fuer-145-milliarden-us-dollar>
  - 2026-12-18 Zwischen ­Investitionsoffensive und pragmatischer Skalierung <https://www.netzwoche.ch/news/2026-12-18/zwischen-investitionsoffensive-und-pragmatischer-skalierung>
  - 2026-12-18 Hackergruppe droht Digitec Galaxus mit Veröffentlichung von Kundendaten <https://www.netzwoche.ch/news/2026-12-18/hackergruppe-droht-digitec-galaxus-mit-veroeffentlichung-von-kundendaten-0>
  - 2026-12-18 Die Redaktion macht Winterpause <https://www.netzwoche.ch/news/2026-12-18/die-redaktion-macht-winterpause>
  - 2026-12-18 Cyberangriff trifft Lausanner Verkehrsbetriebe <https://www.netzwoche.ch/news/2026-12-18/cyberangriff-trifft-lausanner-verkehrsbetriebe>
  - 2026-12-18 Salesforce eröffnet neue Büros in Zürich und Lausanne <https://www.netzwoche.ch/news/2026-12-18/salesforce-eroeffnet-neue-bueros-in-zuerich-und-lausanne>
  - 2026-12-18 Dinner for One - ein Klassiker <https://www.netzwoche.ch/netzwitzig/2026-12-18/dinner-for-one-ein-klassiker>
  - 2026-12-18 Hublot-CIO übernimmt IT-Leitung der EPFL <https://www.netzwoche.ch/news/2026-12-18/hublot-cio-uebernimmt-it-leitung-der-epfl>
  - 2026-12-18 FFHS lanciert Studienrichtungen für KI-Agenten und Robotik <https://www.netzwoche.ch/news/2026-12-18/ffhs-lanciert-studienrichtungen-fuer-ki-agenten-und-robotik>
  - 2026-12-18 Skyguide ernennt neuen CTO <https://www.netzwoche.ch/news/2026-12-18/skyguide-ernennt-neuen-cto>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-18T14:30Z: read the listing for what the source published between the lookback start and then
  - 2026-12-18 Fire departments boost staffing, urge residents to limit 112 calls on New Year's Eve <https://nltimes.nl/2026/12/18/fire-departments-boost-staffing-urge-residents-limit-112-calls-new-years-eve>
  - 2026-12-18 Poultry company fined €25,000, ordered to repay €450,000 after human trafficking probe <https://nltimes.nl/2026/12/18/poultry-company-fined-eur25000-ordered-repay-eur450000-human-trafficking-probe>
  - 2026-12-18 17-year-old alleges assault by three officers after Morocco World Cup match <https://nltimes.nl/2026/12/18/17-year-old-alleges-assault-three-officers-morocco-world-cup-match>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## sekoia — Sekoia.io blog [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sekoia.com/blog · feed https://www.sekoia.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 G7 SME Cybersecurity: Fewer Questionnaires, More Defense <https://www.sekoia.com/blog/stop-sending-smes-questionnaires-help-them-defend-themselves>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.swisscybersecurity.net/ · feed https://www.swisscybersecurity.net/rss.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-18 Hackergruppe droht Digitec Galaxus mit Veröffentlichung von Kundendaten <https://www.swisscybersecurity.net/news/2026-12-18/hackergruppe-droht-digitec-galaxus-mit-veroeffentlichung-von-kundendaten>
  - 2026-12-18 Die Redaktion macht Winterpause <https://www.swisscybersecurity.net/news/2026-12-18/die-redaktion-macht-winterpause>
  - 2026-12-18 Cyberangriff trifft Lausanner Verkehrsbetriebe <https://www.swisscybersecurity.net/news/2026-12-18/cyberangriff-trifft-lausanner-verkehrsbetriebe>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## zataz — ZATAZ.COM [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-18 Booking.com : alerte sur les données d’identité <https://www.zataz.com/booking-com-alerte-sur-les-donnees-didentite/>
  - 2026-12-18 Alerte ZATAZ : attention à la fausse mise à jour Ledger <https://www.zataz.com/alerte-zataz-attention-a-la-fausse-mise-a-jour-ledger/>
  - 2026-12-18 Paiement en ligne : cloisonner pour mieux se protéger <https://www.zataz.com/paiement-en-ligne-cloisonner-pour-mieux-se-proteger/>
  - 2026-12-18 Cormeilles-en-Parisis : Majin diffuse 225 979 documents <https://www.zataz.com/cormeilles-en-parisis-majin-diffuse-225-979-documents/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## anssi-cyber-gouv-actualites — ANSSI (cyber.gouv.fr actualités) [standard/active, new, lookback 26 h, bridge, rel A]
url https://cyber.gouv.fr/actualites/ · recipe `sitemap https://cyber.gouv.fr/sitemap.xml --prefix https://cyber.gouv.fr/actualites/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-18 courbes elliptiques et transition post quantique <https://cyber.gouv.fr/actualites/courbes-elliptiques-et-transition-post-quantique/>
notes …re treating it as new. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 7 unseen in-window item(s)
  - 2026-12-18 Internetkontrolle: Russland könnte mobiles Surfen per VPN verteuern <https://www.golem.de/news/internetkontrolle-russland-koennte-mobiles-surfen-per-vpn-verteuern-2612-216563.html>
  - 2026-12-18 Vertrauliche Beweismittel und KI: Gericht untersagt Codex-Zugriff auf Airbnb-Akten <https://www.golem.de/news/vertrauliche-beweismittel-und-ki-gericht-untersagt-codex-zugriff-auf-airbnb-akten-2612-216544.html>
  - 2026-12-18 Broadcom warnt: Kritische VMware-Lücken ermöglichen VM-Ausbruch <https://www.golem.de/news/vm-ausbruch-moeglich-broadcom-warnt-vor-kritischen-vmware-luecken-2612-216536.html>
  - 2026-12-18 OpenAI: OpenAIs neues Modell soll PINs aus Videos erraten können <https://www.golem.de/news/openai-openais-neues-modell-soll-pins-aus-videos-erraten-koennen-2612-216533.html>
  - 2026-12-18 Nach Update-Panne: Microsoft rät zur Neuinstallation von Windows 11 <https://www.golem.de/news/nach-update-panne-microsoft-raet-zur-neuinstallation-von-windows-11-2612-216532.html>
  - 2026-12-18 US-Gesetz gegen China-Technik: Was auf Mercedes, BMW und VW zukommt <https://www.golem.de/news/us-gesetz-gegen-china-technik-was-auf-mercedes-bmw-und-vw-zukommt-2612-216527.html>
  - 2026-12-18 Anzeige: Ein eigenes KI-Labor für IT und Cybersecurity aufbauen <https://www.golem.de/news/anzeige-ein-eigenes-ki-labor-fuer-it-und-cybersecurity-aufbauen-2612-216409.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-18 La rédaction d’ICTjournal vous souhaite de très belles fêtes! <https://www.ictjournal.ch/news/2026-12-18/la-redaction-dictjournal-vous-souhaite-de-tres-belles-fetes>
  - 2026-12-18 Quels salaires IT sont attendus en Suisse en 2027? <https://www.ictjournal.ch/etudes/2026-12-18/quels-salaires-it-sont-attendus-en-suisse-en-2027>
  - 2026-12-18 Une année de rachats et d’expansion pour le secteur IT romand <https://www.ictjournal.ch/articles/2026-12-18/une-annee-de-rachats-et-dexpansion-pour-le-secteur-it-romand>
  - 2026-12-18 Ces dix responsables IT ont accepté de nouvelles responsabilités en 2026 <https://www.ictjournal.ch/articles/2026-12-18/ces-dix-responsables-it-ont-accepte-de-nouvelles-responsabilites-en-2026>
notes …. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 3 unseen in-window item(s)
  - 2026-12-18 Forscher gegen Geheimdienste: Eine alte Konfrontation entflammt wegen KI erneut <https://www.nzz.ch/wissenschaft/forscher-gegen-geheimdienste-der-crypto-war-beginnt-erneut-ld.10091755>
  - 2026-12-18 PODCAST «NZZ QUANTENSPRUNG» - KI-Agenten: Diese persönlichen Assistenten gehen einkaufen, bauen Websites, koordinieren Termine <https://www.nzz.ch/podcast/ki-agenten-von-meta-und-openai-so-erleichtern-muse-und-dots-den-alltag-ld.10091743>
  - 2026-12-18 In der Operation «Legoland» helfen europäische Geheimdienste der Ukraine – mit Zieldaten und Cyberangriffen <https://www.nzz.ch/pro/in-der-operation-legoland-helfen-europaeische-geheimdienste-der-ukraine-mit-zieldaten-und-cyberangriffen-ld.10095299>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 49 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-18 Cyberangriffe und Datenlecks – Erneuter Datendiebstahl bei Galaxus-Servicepartner <https://www.srf.ch/news/wirtschaft/cyberangriffe-und-datenlecks-erneuter-datendiebstahl-bei-galaxus-servicepartner>
  - 2026-12-18 Cyberangriffe in der Schweiz – Gehackt: Das ist im Ernstfall wichtig <https://www.srf.ch/news/ratgeber/cyberangriffe-in-der-schweiz-gehackt-das-ist-im-ernstfall-wichtig>
  - 2026-12-18 Datensicherheit 1985 – Vier Einsen genügten: Als Hacker die Schweiz knackten <https://www.srf.ch/radio-srf-musikwelle/datensicherheit-1985-vier-einsen-genuegten-als-hacker-die-schweiz-knackten>
  - 2026-12-19 «Arena» zu Bundesfinanzen – Rüstungsfonds und Budget 2027: «Arena»-Gäste schenken sich nichts <https://www.srf.ch/news/schweiz/arena-zu-bundesfinanzen-ruestungsfonds-und-budget-2027-arena-gaeste-schenken-sich-nichts>
  - 2026-12-18 National League am Freitag – Bern zwingt auch ZSC in die Knie – Lugano schlägt Zug <https://www.srf.ch/sport/eishockey/national-league/national-league-am-freitag-bern-zwingt-auch-zsc-in-die-knie-lugano-schlaegt-zug>
  - 2026-12-18 Tötung von Versicherungschef – US-Gericht verurteilt Luigi Mangione zu 35 Jahren Haft <https://www.srf.ch/news/international/toetung-von-versicherungschef-us-gericht-verurteilt-luigi-mangione-zu-35-jahren-haft>
  - … 43 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 27 unseen in-window item(s)
  - 2026-12-18 Inkrafttreten der revidierten Maschinenverordnung und erleichterter Zugang zum EU-Markt <https://www.admin.ch/de/newnsb/iuDswIxO0THw>
  - 2026-12-18 Simon Geissbühler wird neuer Staatssekretär des EDA <https://www.admin.ch/de/newnsb/--6RrGDHHlVW>
  - 2026-12-18 Bundesrat nimmt Stellung zu geplanten Gesetzesänderungen für parlamentarische Untersuchungskommissionen <https://www.admin.ch/de/newnsb/yJKjQpbgu5oQ>
  - 2026-12-18 Atomwaffenverbots-Initiative: Bundesrat empfiehlt Ablehnung <https://www.admin.ch/de/newnsb/XqUCgMlxokb3>
  - 2026-12-18 Entflechtung 27: Bund und Kantone starten zweite Projektphase <https://www.admin.ch/de/newnsb/vvAUJUs36oYU>
  - 2026-12-18 SNB: Bundesrat bestätigt das Direktorium und wählt ein neues Mitglied des Bankrats <https://www.admin.ch/de/newnsb/4K-ls1PrLDTt>
  - 2026-12-18 Eidgenössische Medienkommission: Patrick Mülhauser übernimmt das Präsidium <https://www.admin.ch/de/newnsb/sCyUcug0qZsP>
  - 2026-12-18 Bundesrat verabschiedet Bericht zu den Auswirkungen des USAID-Rückzugs auf die internationale Zusammenarbeit der Schweiz <https://www.admin.ch/de/newnsb/BVPulmXOzOGg>
  - 2026-12-18 Christina Gut Sjöberg wird stellvertretende Direktorin des Bundesamts für Lebensmittelsicherheit und Veterinärwesen <https://www.admin.ch/de/newnsb/ivZAla5gLsZ9>
  - 2026-12-18 Die AHV-Leistungen zur Förderung des Verbleibs zu Hause sind ausreichend <https://www.admin.ch/de/newnsb/-opIXVn0LyxB>
  - 2026-12-18 Die Bundesverwaltung legt eine einheitliche Datenstrategie fest <https://www.admin.ch/de/newnsb/3OvmZI0ptnz9>
  - 2026-12-18 Bergsturz Blatten: Bundesrat will die Gemeinde mit einer ausserordentlichen Bundeshilfe unterstützen <https://www.admin.ch/de/newnsb/TzM5U7mAX3VN>
  - … 15 more: `python3 tools/plan_sweep.py <run-id> --items news-admin-ch`
notes …6-12-18 2026-12-18: listing page renders titles only; the release id is in the raw HTML (url subcommand), href /de/newnsb/<id>, then extract https://www.admin.ch/de/newnsb/<id> reads the release whole

## transluce — Transluce (agent-activity research) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://transluce.org/agent-activity · recipe `sitemap https://transluce.org/sitemap.xml`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-18 department of labor compromise <https://transluce.org/investigations/department-of-labor-compromise>
notes …thing by the next audit. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the sitemap lists 71 pages with lastmod (newest 2026-12-05).

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 8 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-18 Le canton de Vaud présente son plan contre les cyberattaques <https://www.rts.ch/info/regions/vaud/2026/article/cybersecurite-vaud-presente-son-plan-contre-les-cyberattaques-29452646.html?rts_source=rss_t>
  - 2026-12-18 Les hôteliers genevois demandent plus de sécurité autour de la gare Cornavin <https://www.rts.ch/info/regions/geneve/2026/article/quai-9-et-gare-cornavin-les-hoteliers-reclament-de-la-securite-29452854.html?rts_source=rss_t>
  - 2026-12-18 Après une année sans budget, le canton de Genève en met un sous toit pour 2027 <https://www.rts.ch/info/regions/geneve/2026/article/le-canton-de-geneve-se-dote-d-un-budget-pour-2027-29453056.html?rts_source=rss_t>
  - 2026-12-18 De riches familles chinoises sont les véritables propriétaires de Leclanché, qui ne paye plus ses employés <https://www.rts.ch/info/regions/vaud/2026/article/leclanche-une-riche-famille-chinoise-controle-le-groupe-dans-l-ombre-29451939.html?rts_source=rss_t>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 3 unseen in-window item(s)
  - 2026-12-18 So viele Milliarden Steuern zahlen US-Konzerne in der Schweiz <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/so-viele-milliarden-steuern-zahlen-us-konzerne-in-der-schweiz/92546886?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-18 EU-Verträge: Schon das Parlament stösst an seine Grenzen – und das Volk? <https://www.swissinfo.ch/ger/schweizer-politik/eu-vertr%c3%a4ge-schon-das-parlament-st%c3%b6sst-an-seine-grenzen-und-das-volk/92556405?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-18 In den Tiefen, in denen Smartphones entstehen: Julian Charrière und die Rohstoffwirtschaft <https://www.swissinfo.ch/ger/kultur/in-den-tiefen-in-denen-smartphones-entstehen-julian-charri%c3%a8re-und-die-rohstoffwirtschaft/92519075?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## nextgov-fcw — Nextgov/FCW (US federal cybersecurity reporting) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.nextgov.com/cybersecurity/ · feed https://www.nextgov.com/rss/cybersecurity/
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Over 100 .gov domains lack full anti-spoofing protections, Wyden says <https://www.nextgov.com/cybersecurity/2026/12/over-100-gov-domains-lack-full-anti-spoofing-protections-wyden-says/417902/>
notes … probed. | 2026-11-21 (2026-11-21T0355Z-intel): S4: `feed https://www.nextgov.com/rss/cybersecurity/ 15` returns dated items and `extract` reads articles; rss_url set and fetch_method switched to rss.

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 138 unseen in-window item(s) · the 4 with a security word in the title lead, newest first within each group
  - 2026-12-18 Galaxus bestätigt Datendiebstahl bei Servicepartner <https://www.cash.ch/news/galaxus-bestatigt-datendiebstahl-bei-servicepartner-994039>
  - 2026-12-18 Gastrosuisse warnt nach Cyberangriff vor Betrugsmails <https://www.cash.ch/news/gastrosuisse-warnt-nach-cyberangriff-vor-betrugsmails-993919>
  - 2026-12-18 Galaxus bestätigt Datendiebstahl bei Servicepartner <https://www.cash.ch/news/galaxus-bestatigt-datendiebstahl-bei-servicepartner-993882>
  - 2026-12-18 Galaxus bestätigt Datendiebstahl bei Servicepartner <https://www.cash.ch/news/galaxus-bestatigt-datendiebstahl-bei-servicepartner-993868>
  - 2026-12-18 Aktien New York Schluss: Anleger greifen vor dem Wochenende weiter zu <https://www.cash.ch/news/aktien-new-york-schluss-anleger-greifen-vor-dem-wochenende-weiter-zu-994079>
  - 2026-12-18 Devisen: Euro gibt weiter nach <https://www.cash.ch/news/devisen-euro-gibt-weiter-nach-994073>
  - 2026-12-18 USA setzen Megaspeed Indonesien wegen Nvidia-Affäre auf schwarze Liste <https://www.cash.ch/news/usa-setzen-megaspeed-indonesien-wegen-nvidia-affare-auf-schwarze-liste-994072>
  - … 131 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## vd-ch-press-releases — Etat de Vaud (communiqués de presse) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud · recipe `sitemap https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud --prefix https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Vaud adopte une stratégie de cybersécurité pour accompagner tout le canton <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/vaud-adopte-une-strategie-de-cybersecurite-pour-accompagner-tout-le-canton>
notes …e landing teasers). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the communiqués listing read as an undated sitemap (10 per page).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 9 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Die AfD will sieben Medienstaatsverträge kündigen – darunter die von rbb und ZDF. Im Brandenburger Landtag entbrannte eine hitzige Debatte. SPD und CDU lehnten den Vorstoß ab. <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-kuendigung-rundfunk-staatsvertraege-oerr-afd-antrag-keine-mehrheit.html>
  -  Zustimmung von Berlin und Brandenburg Bundesrat fordert Arbeitsgruppe zur Prüfung eines AfD-Verbots <https://www.rbb24.de/politik/beitrag/2026/12/bundesrat-afd-pruefung-parteiverbot-demokratie.html>
  -  Doppel-Etat 2027/28 Brandenburger Landtag beschließt Rekord-Haushalt <https://www.rbb24.de/politik/beitrag/2026/12/brandenburger-landtag-beschliesst-doppelhaushalt.html>
  -  Neues Gewalthilfegesetz in Brandenburg "Frauenhäuser müssen ungefähr die Hälfte der Frauen wegschicken" Die Länder sind verpflichtet, Frauen Schutz vor Gewalt zu bieten. Der Bedarf sei groß, sagen Fac <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-gewalthilfegesetz-haeusliche-gewalt-bik-nord-neuruppin-landtag.html>
  -  Grenzregion Slubice lehnt gemeinsamen Zweckverband mit Frankfurt (Oder) ab <https://www.rbb24.de/politik/beitrag/2026/12/slubice-frankfurt-oder-zweckverband-ablehnung-grenzregion-eu.html>
  -  Im Sommer 2025 hat die Bundesregierung einen Vertreter der Taliban in die afghanische Botschaft in Berlin-Grunewald gelassen. Inzwischen macht der "Mullah" dort offenbar, was er will – im Namen des "I <https://www.rbb24.de/politik/beitrag/2026/12/berlin-grunewald-afghanische-botschaft-taliban-emirat.html>
  -  AfD-Antrag Brandenburg stimmt gegen Kündigung des Rundfunkstaatsvertrags <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-stimmt-gegen-kuendigung-rundfunkstaatsvertrag.html>
  -  Gewalthilfegesetz Land Brandenburg übernimmt Verantwortung für Frauenhilfe <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-frauenhaeuser-afd-sachsen-anhalt.html>
  -  Interview Opferbeauftragter Roland Weber "Wir versuchen, so lange wie notwendig für die Betroffenen da zu sein" Zehn Jahre nach dem Attentat auf dem Berliner Breitscheidplatz spricht der Opferbeauftra <https://www.rbb24.de/politik/beitrag/2026/12/roland-weber-opferbeauftragter-berlin-breitscheidplatz.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 36 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items tagesschau` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-18 Sabotage-Urteile: Reichen die Gesetze gegen "Wegwerfagenten"? <https://www.tagesschau.de/investigativ/ndr-wdr/urteile-wegwerfagenten-100.html>
  - 2026-12-19 Kollision an Bahnübergang: Zwei Tote bei ICE-Unfall in Brandenburg <https://www.tagesschau.de/inland/innenpolitik/bahn-ice-unfall-100.html>
  - 2026-12-19 35 Jahre Haft für Luigi Mangione nach Mord an US-Krankenversicherungschef <https://www.tagesschau.de/ausland/amerika/luigi-mangione-haft-100.html>
  - 2026-12-19 Tschentscher: "Ein starkes Signal an Dobrindt und die Regierung" <https://www.tagesschau.de/inland/innenpolitik/tschentscher-afd-tagesthemen-100.html>
  - … 32 more: `python3 tools/plan_sweep.py <run-id> --items tagesschau`
notes …uns. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## cert-agid — CERT-AGID (Italian public-administration CERT) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://cert-agid.gov.it/news/ · feed https://cert-agid.gov.it/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-18 Sintesi riepilogativa delle campagne malevole nella settimana del 12 – 18 Dicembre <https://cert-agid.gov.it/news/sintesi-riepilogativa-delle-campagne-malevole-nella-settimana-del-12-18-dicembre/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 49 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-18 Persoonsgegevens van 600.000 Belgen gestolen bij cyberaanval op FOD Financiën <https://vrtnws.be/p.y31D3VbWa>
  - 2026-12-18 Donald Trump wil Kim Jong Un in 2027 opnieuw ontmoeten, vertelt hij aan journalisten <https://vrtnws.be/p.43pBXQlQo>
  - 2026-12-18 Parlement in Frankrijk keurt begroting goed, regering overleeft 14 vertrouwensstemmingen <https://vrtnws.be/p.nwvxBPA8Z>
  - 2026-12-18 425 maanden of ruim 35 jaar cel: Luigi Mangione kent zijn (eerste) straf voor moord op CEO UnitedHealthcare <https://vrtnws.be/p.WkjpQ4XGK>
  - … 45 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 7 unseen in-window item(s)
  - 2026-12-18 Was Privatpersonen gegen Cyberangriffe tun können <https://www.watson.ch/digital/datenschutz/992191683-was-privatpersonen-gegen-cyberangriffe-tun-koennen>
  - 2026-12-18 Nächster Angriff: Hacker greifen auch bei Transa auf Kundendaten zu <https://www.watson.ch/schweiz/digital/357588854-auch-transa-gehackt-moeglicherweise-sind-kundendaten-abgeflossen>
  - 2026-12-18 Norwegen will Altersgrenze für soziale Medien einführen <https://www.watson.ch/digital/international/233205563-norwegen-will-altersgrenze-fuer-soziale-medien-einfuehren>
  - 2026-12-18 Das lukrative Geschäft mit gefälschten Google-Bewertungen <https://www.watson.ch/schweiz/digital/968762193-das-geschaeft-mit-gefaelschten-google-bewertungen>
  - 2026-12-18 Kaum eine Woche ohne Hackerangriff – alle bestätigten Fälle im Überblick <https://www.watson.ch/schweiz/digital/701688514-cyberangriffe-2026-alle-bestaetigten-hackerangriffe-in-der-schweiz>
  - 2026-12-18 Cyberangriffe auf die Schweiz: Digitec Galaxus bestätigt Datendiebstahl <https://www.watson.ch/wirtschaft/schweiz/984206371-cyberangriffe-auf-die-schweiz-digitec-galaxus-bestaetigt-datendiebstahl>
  - 2026-12-18 Digitec Galaxus bestätigt Datendiebstahl bei Servicepartner für Geräteversicherungen <https://www.watson.ch/digital/datenschutz/564989948-digitec-galaxus-bestaetigt-datendiebstahl-bei-servicepartner>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 4 unseen in-window item(s)
  - 2026-12-18 Hacker stehlen 54'000 Datensätze <https://onlinereports.ch/a/cyberangriff-auf-uni-basel-hacker-stehlen-54-000-datensaetze>
  - 2026-12-18 Regierung meldet Zustimmung – Gemeinderat dementiert <https://onlinereports.ch/a/tramhaltestelle-riehen-dorf-riehener-gemeinderat-widerspricht-kanton>
  - 2026-12-18 Gabriel Nigon gibt nach knapp zwei Jahren das LDP-Präsidium ab <https://onlinereports.ch/a/gabriel-nigon-gibt-nach-knapp-zwei-jahren-das-ldp-praesidium-ab>
  - 2026-12-18 «In der Regel, aber nicht immer, beginnt die Krankheit mit explosionsartigem Erbrechen und/oder Durchfall.» <https://onlinereports.ch/a/gelesen-gedacht-amt-fuer-gesundheit-bl-explosionsartiges-erbrechen>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 19 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Ticino I radar non vanno in vacanza, neanche a Natale <https://www.cdt.ch/news/ticino/i-radar-non-vanno-in-vacanza-neanche-a-natale-447636>
  -  Ticino DISTI volta pagina: Bernasconi presidente, Padlina vice <https://www.cdt.ch/news/ticino/disti-volta-pagina-bernasconi-presidente-padlina-vice-447632>
  -  In grafica Covid, in Ticino il doppio dei casi della media svizzera <https://www.cdt.ch/news/ticino/covid-in-ticino-il-doppio-dei-casi-della-media-svizzera-447630>
  -  Sport Regazzi: «Per la squadra unica di basket resta tanto da chiarire» <https://www.cdt.ch/news/ticino/regazzi-per-la-squadra-unica-di-basket-resta-tanto-da-chiarire-447621>
  -  Turismo San Bernardino, riaprono l’Hotel Ravizza e la Residenza Albarella <https://www.cdt.ch/news/ticino/san-bernardino-riaprono-lhotel-ravizza-e-la-residenza-albarella-447616>
  -  Aggregazione Il Basso Mendrisiotto ha firmato il suo futuro <https://www.cdt.ch/news/ticino/il-basso-mendrisiotto-ha-firmato-il-suo-futuro-447609>
  -  Luganese Interruzione di energia elettrica nel Malcantone, oggi il ripristino della linea <https://www.cdt.ch/news/ticino/interruzione-di-energia-elettrica-nel-malcantone-oggi-il-ripristino-della-linea-447610>
  -  Formazione Centro Studi Villa Negroni, premiati i migliori tra 143 diplomati <https://www.cdt.ch/news/ticino/centro-studi-villa-negroni-premiati-i-migliori-tra-143-diplomati-447608>
  -  L'intervista Care Team Ticino: «Le persone sono sempre più disposte a chiedere aiuto» <https://www.cdt.ch/news/ticino/care-team-ticino-le-persone-sono-sempre-piu-disposte-a-chiedere-aiuto-447622>
  -  Lugano Corteo dei tifosi belgi a Molino Nuovo, Campana: «Tutto come da programma, era inutile intasare la stazione» <https://www.cdt.ch/news/ticino/corteo-dei-tifosi-belgi-a-molino-nuovo-campana-tutto-come-da-programma-era-inutile-intasare-la-stazione-447582>
  -  Premiazione Vetrine di Natale a Bellinzona: vince Nuova Eclisse <https://www.cdt.ch/news/ticino/vetrine-di-natale-a-bellinzona-vince-nuova-eclisse-447596>
  -  La reazione Navigazione sul Lago Maggiore, il sindacato SEV: «Il Governo non affondi il progetto con le Fart» <https://www.cdt.ch/news/ticino/navigazione-sul-lago-maggiore-il-sindacato-sev-il-governo-non-affondi-il-progetto-con-le-fart-447584>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items cdt-ch-ticino`
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 76 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items 20min-ch` lists them) · the 4 with a security word in the title lead, newest first within each group
  - 2026-12-18 Cyberangriff auf Aleno: Rund 18'700 Gästedaten von Restaurants erbeutet <https://www.20min.ch/story/cyberangriff-auf-aleno-daten-von-restaurantgaesten-erbeutet-nun-ist-das-ausmass-bekannt-103687996>
  - 2026-12-18 Cyberangriffe vor Weihnachten: Experte sieht hinter dem Zeitpunkt Kalkül <https://www.20min.ch/story/hunderte-vorfaelle-cyberangriffe-kurz-vor-weihnachten-das-ist-kalkuel-103687868>
  - 2026-12-18 Zoo Zürich: Gäste erhalten nach Aleno-Hack Phishing-Nachrichten <https://www.20min.ch/story/cyberangriff-auf-aleno-einzelne-zoogaeste-haben-bereits-betrueger-nachrichten-erhalten-103687706>
  - 2026-12-18 Gemini Titanium – so leistungsfähig ist Googles neue Cyber-KI <https://www.20min.ch/story/gemini-titanium-mit-googles-neuster-ki-ueber-100-sicherheitsluecken-entdeckt-103687524>
  - 2026-12-19 Botox und Filler: Schweizer Dermatologe steigt nach 20 Jahren aus <https://www.20min.ch/story/botox-und-filler-schweizer-dermatologe-steigt-nach-20-jahren-aus-103685402>
  - 2026-12-19 Iris Stalzer: Tochter soll Psychiaterin das Motiv für Attacke erklärt haben <https://www.20min.ch/story/70-stichverletzungen-angriff-auf-iris-stalzer-tochter-soll-motiv-offenbart-haben-103688091>
  - 2026-12-19 Fabienne Wenger: Bernerin (20) feiert Weltcup-Debüt in St. Moritz <https://www.20min.ch/story/fabienne-wenger-stoeck-underi-und-hue-bernerin-20-erfuellt-sich-weltcuptraum-103687604>
  - … 69 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 50 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: failed — upstream HTTP 473
notes …, parse loc and lastmod with python and sort by lastmod. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the export XML reads as a lastmod sitemap, each release titled from its ?mm= slug. | 2026-12-18 platform review: kept. HTTP 473 on 2026-12-18 after a good read on 2026-12-17, a transient refusal, so the record stays a candidate.

## lupa-cz — Lupa.cz (Czech IT and security trade press) [standard/candidate, rotation, lookback 50 h, bridge, rel C]
url https://www.lupa.cz/aktuality/ · recipe `extract https://www.lupa.cz/aktuality/`
notes …ntry, since the DIA notice it replaced returns 404. Peer-government incident coverage for central Europe, Czech-language article pages read with extract. | 2026-12-13 general-news Czech IT trade press: the content check finds no security vocabulary on the listing, so the scope is general-news (2026-12-13 health sweep) | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract

## parlament-ch-odata — Swiss Parliament web service (Curia Vista business items, OData) [standard/candidate, rotation, lookback 50 h, bridge, rel A]
url https://ws.parlament.ch/odata.svc/Business · recipe `url --direct https://ws.parlament.ch/odata.svc/Business?$filter=Language%20eq%20'DE'%20and%20substringof('Cyber',Title)&$orderby=SubmissionDate%20desc&$top=5&$format=json&$select=Title,SubmissionDate,BusinessShortNumber`
notes …oot answers the probe with nothing readable. | 2026-12-03 (platform review): one affair's status, status date and texts: url --direct "https://ws.parlament.ch/odata.svc/Business?$filter=ID%20eq%20<AffairId>%20and%20Language%20eq%20'DE'&$format=json" (from the demoted duplicate parlament-ch-curia-vista-odata, 2026-10-03T0404Z-intel). A $select clause on that query timed out, the plain filter works.

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 50 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## asd-acsc-alerts — ASD's Australian Cyber Security Centre (cyber.gov.au), alerts and advisories [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.cyber.gov.au/alerts-and-advisories · recipe `extract https://www.cyber.gov.au/alerts-and-advisories`
notes … the Australian government-sector incidents of this fire (Tasmania, Attorney-General's Department) had no vector, so nothing published from it yet. | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-10-09T0255Z-intel; sources.promotion_due)

## cert-eu-blog — CERT-EU blog (AI agent security experiments) [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://cert.europa.eu/blog · recipe `sitemap https://cert.europa.eu/blog --prefix https://cert.europa.eu/blog/`
probe: failed — upstream HTTP 502
notes …after 3 contributing runs. | 2026-11-05 (promotion): cited by published entries from 10 distinct runs (digest sources.promotion_due), promoted candidate to active. | 2026-12-06 health_cmd: no blog feed and no sitemap (both 404), so the probe reads the blog listing page as an undated sitemap (v4.68: 32 post links, compared with the last fire's read). Prompted by the 2026-12-06T0355Z-intel retro R5.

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

## Home-country press sweep
The planner's incident-headline sweep of the home country's press is in `slice.S4.md` § Home-country press sweep: read it for public-body, authority and policy stories before your own `news-search`, and claim a story before you drill it.

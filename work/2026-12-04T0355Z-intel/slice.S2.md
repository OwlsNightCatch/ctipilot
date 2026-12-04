# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (`news-search` in DE/FR/IT)? What changed in the obligations landscape per the standing policy watch in your brief (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 47 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-19

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-03 enisa becomes top level root in the global cve program <https://www.enisa.europa.eu/news/enisa-becomes-top-level-root-in-the-global-cve-program>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 9 unseen in-window item(s)
  - 2026-12-03 AWS Continuum prüft Softwarepakete und erfasst KI-Agenten <https://www.heise.de/news/AWS-Continuum-prueft-Softwarepakete-und-erfasst-KI-Agenten-11548121.html>
  - 2026-12-03 Neue Schutzfunktionen für Pixel- und weitere Android-Smartphones <https://www.heise.de/news/Android-17-QPR2-Google-baut-Sicherheitsfunktionen-aus-11547868.html>
  - 2026-12-03 JetBrains TeamCity: Angreifer können durch Lücke Builds manipulieren <https://www.heise.de/news/JetBrains-TeamCity-Angreifer-koennen-durch-Luecke-Builds-manipulieren-11547802.html>
  - 2026-12-03 „Ältere Versionen“: Auch Telegram-Chef warnte vor iOS-Malware <https://www.heise.de/news/Aeltere-Versionen-Auch-Telegram-Chef-warnte-vor-iOS-Malware-11547732.html>
  - 2026-12-03 Fritz: KI liefert 5000 Funde in FritzOS <https://www.heise.de/news/Fritz-KI-liefert-5000-Funde-in-FritzOS-11547647.html>
  - 2026-12-03 Post-Quanten-Kryptografie: NSA und BSI drängen zum Umstieg <https://www.heise.de/news/NSA-warnt-vor-KI-Entdeckungen-Militaer-soll-sofort-auf-Post-Quanten-umsteigen-11547147.html>
  - 2026-12-03 Kommunen im Visier von Cyberattacken – Lage bleibt angespannt <https://www.heise.de/news/Cyberangriffe-auf-Kommunen-Wie-Staedte-ihre-IT-schuetzen-11547314.html>
  - 2026-12-03 Synology stopft Lücken in Central Management System und Secure SignIn <https://www.heise.de/news/Synology-stopft-Luecken-in-Central-Management-System-und-Secure-SignIn-11547178.html>
  - 2026-12-03 Dobrindt sieht „Schattenfront“ mitten durch Deutschland und Europa <https://www.heise.de/news/Dobrindt-Staatliche-Akteure-hinter-Angriffen-auf-Supermaerkte-moeglich-11547067.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 9 unseen in-window item(s)
  - 2026-12-03 Salt, Sunrise und Swisscom nehmen an Mobilfunkauktion teil <https://www.inside-it.ch/salt%252C-sunrise-und-swisscom-nehmen-an-mobilfunkauktion-teil-20261203>
  - 2026-12-03 Tech-Konzerne mahnen stärkere Verschlüsselung an <https://www.inside-it.ch/tech-konzerne-mahnen-staerkere-verschluesselung-an-20261203>
  - 2026-12-03 Bacs will Cyberresilienz von Schweizer Firmen stärken <https://www.inside-it.ch/bacs-will-cyberresilienz-von-schweizer-firmen-staerken-20261203>
  - 2026-12-03 SAP-Fachkräfte nicht bereit für die KI-Zukunft <https://www.inside-it.ch/sap-fachkraefte-nicht-bereit-fuer-die-ki-zukunft-20261203>
  - 2026-12-03 Citysoftnet führt zu Fehlzahlungen von über 280'000 Franken <https://www.inside-it.ch/citysoftnet-fuehrt-zu-fehlzahlungen-von-ueber-280000-franken-20261203>
  - 2026-12-03 Kanton Thurgau rekrutiert KI-Assistenten <https://www.inside-it.ch/kanton-thurgau-rekrutiert-ki-assistenten-20261203>
  - 2026-12-03 Fenaco braucht neue Leitung IT <https://www.inside-it.ch/fenaco-braucht-neue-leitung-it-20261203>
  - 2026-12-03 Aargau will KI-Eingaben an Gerichten bremsen <https://www.inside-it.ch/aargau-will-ki-eingaben-an-gerichten-bremsen-20261203>
  - 2026-12-03 Bund beschafft Oracle-Support für 0 Franken <https://www.inside-it.ch/bund-beschafft-oracle-support-fuer-0-franken-20261203>
notes …NEXT_DATA__ JSON. | 2026-11-07 run 2026-11-07T0256Z-intel: article bodies come from `url --direct <article>` (full text in the embedded __NEXT_DATA__ JSON); `extract` cuts the body off at the paywall.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: baseline — first read of a sitemap without dates: its 984 pages are recorded, and the next fire's probe lists the pages added since
notes …s no dates, so the probe compares its pages with the last fire's read and lists the pages added since (slug titles, take each page's date from the page). The first read only records the pages. The whole bacs.admin.ch German sitemap (about 980 pages) also holds the warning pages of ncsc-ch-incidents, so a new page lists under both records. Press releases are on news.admin.ch (newnsb) and not in it.

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: baseline — first read of a sitemap without dates: its 984 pages are recorded, and the next fire's probe lists the pages added since
notes …again (earlier note said they had vanished). | 2026-12-03 (platform review, v4.63): the sitemap carries no dates, so the probe compares its pages with the last fire's read and lists the pages added since (slug titles, take each page's date from the page). The first read only records the pages. The same sitemap as ncsc-ch-focus (a new page lists under both): warnings live at /de/warnung-<topic>-de.

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen
notes …026-11-05. | 2026-12-03 (platform review, v4.64): every BACS press release is also an item of the federal news feed (news-admin-ch, author 'Bundesamt für Cybersicherheit BACS', the same newnsb ids as this listing), so the planner's probe of that feed lists a new release with its date. The feed's keyword parameter filters nothing (an empty result for 'Cyber'), so this record keeps its listing read.

## ccn-cert-es — CCN-CERT (Spain) [standard/candidate, new, lookback 42 h, rss, rel A]
url https://www.ccn.cni.es/es/actualidad-ccn · feed https://www.ccn.cni.es/es/actualidad-ccn?format=feed&type=atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 El CCN publica una nueva guía que ofrece una visión integral del Esquema Nacional de Seguridad y su proyección internacional <https://www.ccn.cni.es/es/actualidad-ccn/1417-el-ccn-publica-una-nueva-guia-que-ofrece-una-vision-integral-del-esquema-nacional-de-seguridad-y-su-proyeccion-internacional>
notes … cadence ~2 in Sept 2026 (AL 08/26 15 Sep, AL 09/26 28 Sep) with other CCN news in between; CERT-only content on the challenged host (technical reports, IA) stays reader-only. (2026-09-29T2134Z-audit)

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 37 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 11 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items csirt-acn-it` lists them)
  - 2026-12-03 Risolte vulnerabilità in IBM Langflow OSS <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-ibm-langflow-oss>
  - 2026-12-03 Sanate vulnerabilità in TeamViewer <https://www.acn.gov.it/portale/w/sanate-vulnerabilita-in-teamviewer>
  - 2026-12-03 Risolte vulnerabilità HPE Networking Central On-Premises <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-hpe-networking-central-on-premises>
  - 2026-12-03 Aggiornamenti di sicurezza per prodotti Synology <https://www.acn.gov.it/portale/w/aggiornamenti-di-sicurezza-per-prodotti-synology-9>
  - 2026-12-03 Risolte vulnerabilità in Fortra GoAnywhere MFT <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-fortra-goanywhere-mft-1>
  - 2026-12-03 vBulletin: disponibile PoC per lo sfruttamento della CVE-2026-137330 <https://www.acn.gov.it/portale/w/vbulletin-disponibile-poc-per-lo-sfruttamento-della-cve-2026-137330>
  - 2026-12-03 Risolte vulnerabilità in prodotti JetBrains <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-jetbrains-6>
  - 2026-12-03 Risolte vulnerabilità in ManageEngine ADManager Plus <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-manageengine-admanager-plus>
  - 2026-12-03 Risolte vulnerabilità in prodotti Advantech <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-advantech>
  - 2026-12-03 Risolte vulnerabilità in WatchGuard Endpoint Security <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-watchguard-endpoint-security>
  - 2026-12-03 Django: disponibile PoC per la CVE-2026‑124827 <https://www.acn.gov.it/portale/w/django-disponibile-poc-per-la-cve-2026-124827>
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 30 h, bridge, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 6 unseen in-window item(s)
  - 2026-12-03 Cormeilles-en-Parisis : une cyberattaque frappe la mairie, une rançon exigée <https://www.cyberattaque.org/cormeilles-en-parisis-une-cyberattaque-frappe-la-mairie-une-rancon-exigee/>
  - 2026-12-03 Primagaz confirme une fuite de données de ses clients après la cyberattaque de Maileva <https://www.cyberattaque.org/primagaz-confirme-une-fuite-de-donnees-de-ses-clients-apres-la-cyberattaque-de-maileva/>
  - 2026-12-03 Lodgify : une cyberattaque frappe un acteur majeur des logiciels de réservation touristique <https://www.cyberattaque.org/lodgify-une-cyberattaque-frappe-un-acteur-majeur-des-logiciels-de-reservation-touristique/>
  - 2026-12-03 Socram Banque : une cyberattaque expose les données bancaires et financières de ses clients <https://www.cyberattaque.org/socram-banque-une-cyberattaque-expose-les-donnees-bancaires-et-financieres-de-ses-clients/>
  - 2026-12-03 IONOS victime d’une cyberattaque : ses infrastructures françaises perturbées <https://www.cyberattaque.org/ionos-victime-dune-cyberattaque-ses-infrastructures-francaises-perturbees/>
  - 2026-12-03 Sécurité mondiale : la NSA et huit géants de la tech appellent à accélérer le remplacement des systèmes de chiffrement <https://www.cyberattaque.org/la-nsa-demande-une-transition-immediate-vers-la-cryptographie-post-quantique/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 38 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-03 Des chercheurs récoltent des données sensibles via no-reply <https://dcod.ch/2026/12/03/donnees-sensibles-via-no-reply/>
  - 2026-12-03 Il faut maintenant surveiller les agents IA en temps réel <https://dcod.ch/2026/12/03/surveiller-agents-ia-en-temps-reel/>
  - 2026-12-03 Fuites de données : 10 vols de données majeurs du 3 décembre 2026 (dont Commission européenne) <https://dcod.ch/2026/12/03/fuites-de-donnees-10-vols-de-donnees-majeurs-du-3-decembre-2026-dont-commission-europeenne/>
  - 2026-12-03 Expresso 3.12 : HPE corrige des identifiants codés en dur <https://dcod.ch/2026/12/03/expresso-3-12-hpe-corrige-des-identifiants-codes-en-dur/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## kudelski-security — Kudelski Security Research [standard/active, new, lookback 50 h, bridge, rel B]
url https://kudelskisecurity.com/research-blog · recipe `sitemap https://kudelskisecurity.com/sitemap.xml --prefix https://kudelskisecurity.com/research/`
probe: new, 3 unseen in-window item(s), 1 already cited (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-02 drupal core access bypass allows site takeover via the installer <https://kudelskisecurity.com/research/drupal-core-access-bypass-allows-site-takeover-via-the-installer>
  - 2026-12-02 sandboxing coding agents <https://kudelskisecurity.com/research/sandboxing-coding-agents>
  - 2026-12-02 vmware vcenter authentication bypass in vmware directory service critical <https://kudelskisecurity.com/research/vmware-vcenter-authentication-bypass-in-vmware-directory-service---critical>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 37 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 6 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items le-monde-info` lists them)
  - 2026-12-03 La NSA et huit géants de la tech pressent les entreprises de passer à la cryptographie post-quantique <https://www.lemondeinformatique.fr/cybersecurite-conformite/cryptographie-post-quantique-la-nsa-presse-les-organisations-d-accelerer-leur-migration>
  - 2026-12-03 70 acteurs européens veulent bâtir une alternative à Google Workspace <https://www.lemondeinformatique.fr/donnees-ia/70-acteurs-europeens-veulent-batir-une-alternative-a-google-workspace>
  - 2026-12-03 NVIDIA : INC Ransom revendique le vol de 650 Go de données <https://www.lemondeinformatique.fr/cybersecurite-conformite/nvidia-inc-ransom-revendique-le-vol-de-650-go-de-donnees>
  - 2026-12-03 Mike Haley (Autodesk) : au-delà des LLM, le défi de l’IA appliquée au monde physique <https://www.lemondeinformatique.fr/donnees-ia/mike-haley-autodesk-l-ia-doit-comprendre-le-monde-physique-pour-avoir-un-veritable-impact>
  - 2026-12-03 Snowflake investit plusieurs milliards de dollars dans Azure pour accélérer l'IA agentique <https://www.lemondeinformatique.fr/donnees-ia/snowflake-investit-plusieurs-milliards-de-dollars-dans-azure-pour-accelerer-l-ia-agentique>
  - 2026-12-03 SFEIR prend le contrôle de Tech.Rocks <https://www.lemondeinformatique.fr/applications-developpement/sfeir-prend-le-controle-de-tech-rocks>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 11 unseen in-window item(s)
  - 2026-12-03 KI dürfte kaum mehr Jobs schaffen als vernichten <https://www.netzwoche.ch/news/2026-12-03/ki-duerfte-kaum-mehr-jobs-schaffen-als-vernichten>
  - 2026-12-03 Darum setzt AWS für die Entwicklung einer Cybersecurity-Lösung auf KI-Agenten <https://www.netzwoche.ch/news/2026-12-03/darum-setzt-aws-fuer-die-entwicklung-einer-cybersecurity-loesung-auf-ki-agenten>
  - 2026-12-03 Schweizer Bevölkerung misstraut KI - gibt ihr trotzdem sensible Daten preis <https://www.netzwoche.ch/news/2026-12-03/schweizer-bevoelkerung-misstraut-ki-gibt-ihr-trotzdem-sensible-daten-preis>
  - 2026-12-03 Mit Eichhörnchen ist nicht zu spassen <https://www.netzwoche.ch/netzwitzig/2026-12-03/mit-eichhoernchen-ist-nicht-zu-spassen>
  - 2026-12-03 Update: Bundesanwaltschaft vergibt Auftrag für Juris-Ersatz an Logobject <https://www.netzwoche.ch/news/2026-06-11/bundesanwaltschaft-passt-it-projekt-corelink-an>
  - 2026-12-03 Kapo Zürich warnt vor gefälschter Hostpoint-Umfrage <https://www.netzwoche.ch/news/2026-12-03/kapo-zuerich-warnt-vor-gefaelschter-hostpoint-umfrage>
  - 2026-12-03 Angreifer dringen in Softwareablage von Avaloq ein <https://www.netzwoche.ch/news/2026-12-03/angreifer-dringen-in-softwareablage-von-avaloq-ein>
  - 2026-12-03 NSA drängt auf raschen Wechsel zur Post-Quanten-Kryptografie <https://www.netzwoche.ch/news/2026-12-03/nsa-draengt-auf-raschen-wechsel-zur-post-quanten-kryptografie>
  - 2026-12-03 Infomaniak erhöht Public-Cloud-Preise <https://www.netzwoche.ch/news/2026-12-03/infomaniak-erhoeht-public-cloud-preise>
  - 2026-12-03 Update: pCloud bestätigt Zugriff auf verschlüsselte Passworttresore <https://www.netzwoche.ch/news/2026-11-30/hacker-greifen-passwortmanager-von-pcloud-an>
  - 2026-12-03 AWS rüstet sich für KI-Agenten als neue Superuser <https://www.netzwoche.ch/news/2026-12-03/aws-ruestet-sich-fuer-ki-agenten-als-neue-superuser>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-03T15:20Z: read the listing for what the source published between the lookback start and then
  - 2026-12-03 Amateur clubs RKAV Volendam and Purmersteijn reach Dutch Cup last 32 <https://nltimes.nl/2026/12/03/amateur-clubs-rkav-volendam-purmersteijn-reach-dutch-cup-last-32>
  - 2026-12-03 Safety Board: cracks in collapsed Valkenburg tower went unrecognised as safety risk <https://nltimes.nl/2026/12/03/safety-board-cracks-collapsed-valkenburg-tower-went-unrecognised-safety-risk>
  - 2026-12-03 Court overturns government ban on penalty payments for delayed asylum decisions <https://nltimes.nl/2026/12/03/court-overturns-government-ban-penalty-payments-delayed-asylum-decisions>
  - 2026-12-03 Advocacy group urges reporting after suspected homophobic assaults linked to dating app <https://nltimes.nl/2026/12/03/advocacy-group-urges-reporting-suspected-homophobic-assaults-linked-dating-app>
  - 2026-12-03 Dutch man arrested in Japan and extradited to U.S. over online child abuse charges <https://nltimes.nl/2026/12/03/dutch-man-arrested-japan-extradited-us-online-child-abuse-charges>
  - 2026-12-03 Airline conglomerate Air France-KLM changes its name to Aravel Group <https://nltimes.nl/2026/12/03/airline-conglomerate-air-france-klm-changes-its-name-aravel-group>
  - 2026-12-03 Air France-KLM to change parent company name to Aravel Group <https://nltimes.nl/2026/12/03/air-france-klm-change-parent-company-name-aravel-group>
  - 2026-12-03 Dutch group sues government over abrupt end of solar net metering <https://nltimes.nl/2026/12/03/dutch-group-sues-government-abrupt-end-solar-net-metering>
  - 2026-12-03 Woman found dead in Amsterdam bathtub likely drowned, second autopsy finds <https://nltimes.nl/2026/12/03/woman-found-dead-amsterdam-bathtub-likely-drowned-second-autopsy-finds>
  - 2026-12-03 KLM stops flying to Belgrade over U.S. sanctions on Russian oil companies <https://nltimes.nl/2026/12/03/klm-stops-flying-belgrade-us-sanctions-russian-oil-companies>
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## oneconsult-ch — OneConsult [standard/active, new, lookback 42 h, rss, rel B]
url https://www.oneconsult.com/en/blog/ · feed https://www.oneconsult.com/en/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Anthropic Red Team Access: Oneconsult Approved for the Cyber Verification Program (CVP) <https://www.oneconsult.com/en/blog/penetration-testing/red-team-access-anthropic/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, new, lookback 37 h, rss, rel C]
url https://www.swisscybersecurity.net/ · feed https://www.swisscybersecurity.net/rss.xml
probe: new, 7 unseen in-window item(s)
  - 2026-12-03 Wenn Prävention nicht mehr reicht: Resilienz wird zum strategischen Muss <https://www.swisscybersecurity.net/news/2026-12-03/wenn-praevention-nicht-mehr-reicht-resilienz-wird-zum-strategischen-muss>
  - 2026-12-03 Darum setzt AWS für die Entwicklung einer Cybersecurity-Lösung auf KI-Agenten <https://www.swisscybersecurity.net/news/2026-12-03/darum-setzt-aws-fuer-die-entwicklung-einer-cybersecurity-loesung-auf-ki-agenten>
  - 2026-12-03 Mit Eichhörnchen ist nicht zu spassen <https://www.swisscybersecurity.net/netzwitzig/2026-12-03/mit-eichhoernchen-ist-nicht-zu-spassen>
  - 2026-12-03 Kapo Zürich warnt vor gefälschter Hostpoint-Umfrage <https://www.swisscybersecurity.net/news/2026-12-03/kapo-zuerich-warnt-vor-gefaelschter-hostpoint-umfrage>
  - 2026-12-03 Angreifer dringen in Softwareablage von Avaloq ein <https://www.swisscybersecurity.net/news/2026-12-03/angreifer-dringen-in-softwareablage-von-avaloq-ein>
  - 2026-12-03 NSA drängt auf raschen Wechsel zur Post-Quanten-Kryptografie <https://www.swisscybersecurity.net/news/2026-12-03/nsa-draengt-auf-raschen-wechsel-zur-post-quanten-kryptografie>
  - 2026-12-03 Update: pCloud bestätigt Zugriff auf verschlüsselte Passworttresore <https://www.swisscybersecurity.net/news/2026-11-30/hacker-greifen-passwortmanager-von-pcloud-an>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## zataz — ZATAZ.COM [standard/active, new, lookback 30 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Cyberattaque à la BRED : une fuite de données confirmée <https://www.zataz.com/cyberattaque-a-la-bred-une-fuite-de-donnees-confirmee/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## cert-lv — CERT.LV (Latvia national CERT) [standard/active, new, lookback 40 h, bridge, rel A]
url https://cert.lv/lv/zinas · feed https://cert.lv/lv/feed/atom/zinas
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Ziemeļvalstis un Baltijas valstis turpina sadarbību kiberdrošības jomā <https://cert.lv/lv/2026/12/ziemelvalstis-un-baltijas-valstis-turpina-sadarbibu-kiberdrosibas-joma>
notes …record every fire instead of waiting for rotation (30 dated items, newest 2026-11-17). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## anssi-cyber-gouv-actualites — ANSSI (cyber.gouv.fr actualités) [standard/active, new, lookback 73 h, bridge, rel A]
url https://cyber.gouv.fr/actualites/ · recipe `sitemap https://cyber.gouv.fr/sitemap.xml --prefix https://cyber.gouv.fr/actualites/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-03 resultats enquete maturite beneficiaires open source <https://cyber.gouv.fr/actualites/resultats-enquete-maturite-beneficiaires-open-source/>
notes …re treating it as new. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## europol-newsroom — Europol newsroom [standard/active, new, lookback 30 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 2 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging, 1 triaged and dropped by an earlier fire (`--items europol-newsroom` lists them)
  -  The Council of the EU appoints Mr Jürgen Ebner as new Executive Director of Europol <https://www.europol.europa.eu/media-press/newsroom/news/council-of-eu-appoints-mr-jurgen-ebner-new-executive-director-of-europol>
  -  Bulgarian-led Europol taskforce leads to 136 arrests for migrant smuggling across the Eastern Balkans <https://www.europol.europa.eu/media-press/newsroom/news/bulgarian-led-europol-taskforce-leads-to-136-arrests-for-migrant-smuggling-across-eastern-balkans>
notes …l --direct <item>` and its datePublished give them. | 2026-11-16 (intel): recipe confirmed. Item dates come from `url --direct <item URL>` (datePublished); the body is in window.SERVER_DATA node.body.

## golem-security — Golem.de Security [standard/candidate, new, lookback 35 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 6 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items golem-security` lists them)
  - 2026-12-03 KI-Angriffskampagne: Hacker stehlen Zugangsdaten von über 400 Organisationen <https://www.golem.de/news/ki-angriffskampagne-hacker-stehlen-zugangsdaten-von-ueber-400-organisationen-2612-215970.html>
  - 2026-12-03 Nach Rekord-Hack: Binance schickt 23.444 Bitcoin-Transaktionen an Krypto-Hacker <https://www.golem.de/news/nach-rekord-hack-binance-schickt-23-444-bitcoin-transaktionen-an-krypto-hacker-2612-215959.html>
  - 2026-12-03 Cyberangriff trifft Kalorienzähler: Datenpanne bei Ernährungs-App Yazio <https://www.golem.de/news/cyberangriff-trifft-kalorienzaehler-datenpanne-bei-ernaehrungs-app-yazio-2612-215949.html>
  - 2026-12-03 Post-Quanten-Kryptografie: NSA drängt auf neue Verschlüsselung <https://www.golem.de/news/post-quanten-kryptografie-nsa-draengt-auf-neue-verschluesselung-2612-215944.html>
  - 2026-12-03 Anzeige: Microsoft Purview: Sensible Unternehmensdaten schützen <https://www.golem.de/news/anzeige-microsoft-purview-sensible-unternehmensdaten-schuetzen-2612-215884.html>
  - 2026-12-03 Eckpunkte beschlossen: Wirtschaft erhält ihre zentrale Datenschutzbehörde <https://www.golem.de/news/eckpunkte-beschlossen-datenschutz-fuer-unternehmen-soll-zentralisiert-werden-2612-215942.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 37 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: new, 5 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items ictjournal-ch` lists them)
  - 2026-12-03 Cryptographie: la NSA exhorte les organisations à anticiper la menace quantique <https://www.ictjournal.ch/news/2026-12-03/cryptographie-la-nsa-exhorte-les-organisations-a-anticiper-la-menace-quantique>
  - 2026-12-03 A l’EPFL, un agent IA fait progresser l’informatique distribuée <https://www.ictjournal.ch/news/2026-12-03/a-lepfl-un-agent-ia-fait-progresser-linformatique-distribuee>
  - 2026-12-03 Les études sur les LLM vieillissent vite <https://www.ictjournal.ch/etudes/2026-12-03/les-etudes-sur-les-llm-vieillissent-vite>
  - 2026-12-03 AWS lance de nouveaux outils pour fiabiliser et sécuriser les agents IA <https://www.ictjournal.ch/news/2026-12-03/aws-lance-de-nouveaux-outils-pour-fiabiliser-et-securiser-les-agents-ia>
  - 2026-12-03 Stéphane Ganzer prend la tête de la Conférence latine des directeurs du numérique <https://www.ictjournal.ch/news/2026-12-03/stephane-ganzer-prend-la-tete-de-la-conference-latine-des-directeurs-du-numerique>
notes …. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 42 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 ERKLÄRT - Dringende Warnung des amerikanischen Geheimdienstes: Haben KI-Unternehmen die moderne Verschlüsselung geknackt? Die wichtigsten Fragen und Antworten <https://www.nzz.ch/technologie/us-geheimdienst-warnt-ki-koennte-moderne-verschluesselung-gefaehrden-ld.10081853>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 44 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-03 Bob-Weltcup in Innsbruck – Vogt sieht durchaus Potenzial für einzelne Exploits <https://www.srf.ch/sport/mehr-sport/bob/bob-weltcup-in-innsbruck-vogt-sieht-durchaus-potenzial-fuer-einzelne-exploits>
  - 2026-12-03 Wegen Fällen von Cybermobbing – Luzerner Gemeinde verbietet Handys jetzt sogar auf dem Schulweg <https://www.srf.ch/news/schweiz/wegen-faellen-von-cybermobbing-luzerner-gemeinde-verbietet-handys-jetzt-sogar-auf-dem-schulweg>
  - 2026-12-03 E-Banking, Mails, Passwörter – Durchbricht die KI die Sicherheitsschranken im Netz? <https://www.srf.ch/news/wirtschaft/e-banking-mails-passwoerter-durchbricht-die-ki-die-sicherheitsschranken-im-netz>
  - 2026-12-04 Urteil wegen Vergewaltigung – Russell Brand zieht Urteil weiter <https://www.srf.ch/news/urteil-wegen-vergewaltigung-russell-brand-zieht-urteil-weiter>
  - 2026-12-03 Start in die Handball-EM – Junges Schweizer Team vor schwieriger Hauptrunden-Mission <https://www.srf.ch/sport/mehr-sport/handball/start-in-die-handball-em-junges-schweizer-team-vor-schwieriger-hauptrunden-mission>
  - 2026-12-03 Letzter Cup-Achtelfinal – Servette sorgt früh für klare Verhältnisse und ist weiter <https://www.srf.ch/sport/fussball/schweizer-cup/letzter-cup-achtelfinal-servette-sorgt-frueh-fuer-klare-verhaeltnisse-und-ist-weiter>
  - 2026-12-03 Nvidia-Affäre – Was wusste Huang und welche Rolle spielt Trump? <https://www.srf.ch/news/international/nvidia-affaere-was-wusste-huang-und-welche-rolle-spielt-trump>
  - 2026-12-03 OSZE-Ministertreffen – Österreichs Aussenministerin: «Die OSZE ist unendlich wertvoll» <https://www.srf.ch/news/international/osze-ministertreffen-oesterreichs-aussenministerin-die-osze-ist-unendlich-wertvoll>
  - 2026-12-03 OSZE-Treffen – EU-Aussenbeauftragte: «Russen zeigen keine Anzeichen für Frieden» <https://www.srf.ch/news/international/osze-treffen-eu-aussenbeauftragte-russen-zeigen-keine-anzeichen-fuer-frieden>
  - 2026-12-03 Anhörung im US-Senat – Huang: Nichts Vertrauliches an chinesische Geliebte verraten <https://www.srf.ch/news/international/anhoerung-im-us-senat-huang-nichts-vertrauliches-an-chinesische-geliebte-verraten>
  - 2026-12-03 Lugano im Ausnahmezustand – «Wenn der Mut fehlt, wird die OSZE-Konferenz kaum etwas bewirken» <https://www.srf.ch/news/schweiz/lugano-im-ausnahmezustand-wenn-der-mut-fehlt-wird-die-osze-konferenz-kaum-etwas-bewirken>
  - 2026-12-03 Krieg im Nahen Osten – Hilfe für Gaza – Guterres fordert Israel zum Handeln auf <https://www.srf.ch/news/international/nahost/krieg-im-nahen-osten-hilfe-fuer-gaza-guterres-fordert-israel-zum-handeln-auf>
  - … 32 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 42 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 15 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items news-admin-ch` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-03 Zur Stärkung der Cyberresilienz: BACS stellt zwei neue Methoden für Organisationen zur Verfügung <https://www.admin.ch/de/newnsb/cjWYnPBtLxvd>
  - 2026-12-03 Bundesrat Beat Jans am Treffen der EU-Innenminister in Brüssel <https://www.admin.ch/de/newnsb/mjaBCLvqxFfp>
  - 2026-12-03 Swiss Federal Laboratories als Dach der Forschungsanstalten im ETH-Bereich <https://www.admin.ch/de/newnsb/tuzUi5wNC7i8>
  - 2026-12-03 15 Professorinnen und Professoren an den beiden ETH ernannt <https://www.admin.ch/de/newnsb/rImnwFbFGFqR>
  - 2026-12-03 Staatssekretärin Martina Hirayama an der Choose Europe Conference in München <https://www.admin.ch/de/newnsb/IdJ8N0reuVQ9>
  - 2026-12-03 Internationale Studie: Schweizer Bevölkerung beurteilt die Gesundheitsversorgung mehrheitlich positiv <https://www.admin.ch/de/newnsb/rFWhOgtWd5lS>
  - 2026-12-03 Öffentliche Warnung: Listerien in Rauchlachsprodukten, verkauft bei Manor <https://www.admin.ch/de/newnsb/XOtInOpS75hr>
  - 2026-12-03 OSZE-Medienmitteilung: Eröffnung des 33. OSZE-Ministerrats <https://www.admin.ch/de/newnsb/Rz-wYwaaSYKt>
  - 2026-12-03 Schweiz tritt internationaler Innovationsplattform Mission Innovation bei <https://www.admin.ch/de/newnsb/gXb7lFdBlfQz>
  - 2026-12-03 Zivilluftfahrt: BAZL eröffnet neues Zentrum für Theorieprüfungen in Tenero <https://www.admin.ch/de/newnsb/eG1-UX9h4XZh>
  - 2026-12-03 swisstopo stärkt die geodätische Lieferkette als Grundlage für die moderne Gesellschaft <https://www.admin.ch/de/newnsb/Q8o1jNpinuEf>
  - 2026-12-03 PFAS-Untersuchung von pflanzlichen Lebensmitteln: Erste Ergebnisse liegen vor <https://www.admin.ch/de/newnsb/YKFtBKHDkeDG>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items news-admin-ch`
notes …e not cyber items, so content_scope is general-news. | 2026-12-02 2026-12-02 (intel run): promoted candidate to active, sources.promotion_due (cited by published entries from at least 3 distinct runs)

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 33 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 4 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items it-connect` lists them)
  - 2026-12-03 PhoneBox : transformer un vieux smartphone Android en dashboard tactile pour votre PC <https://www.it-connect.fr/tuto-phonebox-transformer-un-appareil-android-en-dashboard-tactile-pc/>
  - 2026-12-03 pCloud Pass : les pirates ont bien accédé aux coffres-forts chiffrés des utilisateurs <https://www.it-connect.fr/pcloud-pass-coffres-forts-chiffres-pirates/>
  - 2026-12-03 Chiffrement : alertée par des labos d’IA, la NSA demande d’accélérer le passage au post-quantique <https://www.it-connect.fr/nsa-post-quantique-ia-decouvertes-chiffrement/>
  - 2026-12-03 Microsoft Store : de fausses applications 2FA et IA cachaient une porte dérobée <https://www.it-connect.fr/microsoft-store-fausses-applications-2fa-porte-derobee/>
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 30 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 8 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items rts-info-regions-rss` lists them)
  - 2026-12-03 Un développeur genevois recrée Genève en 3D avec l'IA <https://www.rts.ch/info/regions/geneve/2026/article/un-developpeur-genevois-recree-geneve-en-3d-grace-a-l-ia-29433963.html?rts_source=rss_t>
  - 2026-12-03 Génocide en Birmanie: comment Genève a contribué à l’arrêt de la Cour internationale de justice <https://www.rts.ch/info/regions/geneve/2026/article/genocide-au-myanmar-comment-l-onu-a-geneve-a-aide-la-cij-29435461.html?rts_source=rss_t>
  - 2026-12-03 Le procès de l'effondrement des marches de la Tour de Moron s'est ouvert à Bienne <https://www.rts.ch/info/regions/berne/2026/article/tour-de-moron-le-proces-des-marches-effondrees-s-ouvre-29436654.html?rts_source=rss_t>
  - 2026-12-03 A Genève, la redistribution des millions de la Loterie Romande manque de contrôles et de surveillance <https://www.rts.ch/info/regions/geneve/2026/article/loterie-romande-a-geneve-les-millions-manquent-de-controles-29436442.html?rts_source=rss_t>
  - 2026-12-03 Le canton de Fribourg veut mieux sécuriser les activités de loisirs en forêt <https://www.rts.ch/info/regions/fribourg/2026/article/loisirs-en-foret-fribourg-renforce-la-securite-des-visiteurs-29436403.html?rts_source=rss_t>
  - 2026-12-03 Pourquoi Genève n'a-t-elle pas plus de conseillers fédéraux? <https://www.rts.ch/info/regions/geneve/2026/article/conseil-federal-pourquoi-geneve-a-t-elle-si-peu-d-elus-29436087.html?rts_source=rss_t>
  - 2026-12-03 Michaël Buffat est révoqué du conseil d'administration de l'Etablissement cantonal d'assurance <https://www.rts.ch/info/regions/vaud/2026/article/michael-buffat-revoque-de-l-eca-par-le-conseil-d-etat-vaudois-29436516.html?rts_source=rss_t>
  - 2026-12-03 Les photos des victimes de Crans-Montana pourront finalement rester devant Le Constellation <https://www.rts.ch/info/regions/valais/2026/article/les-photos-des-victimes-de-crans-montana-pourront-finalement-etre-exposees-devant-le-constellation-29436294.html?rts_source=rss_t>
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## privatim-ch — privatim (Konferenz der schweizerischen Datenschutzbeauftragten) [standard/candidate, new, lookback 122 h, rss, rel A]
url https://www.privatim.ch/de/ · feed https://www.privatim.ch/de/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-03 Vernehmlassung zur Agrarpolitik ab 2030 (AP30+): <https://www.privatim.ch/de/vernehmlassung-zur-agrarpolitik-ab-2030-ap30/>
  - 2026-12-03 Vernehmlassung zur Totalrevision der Verordnung über die Videoüberwachung im öffentlichen Verkehr (VüV-ÖV): <https://www.privatim.ch/de/vernehmlassung-zur-totalrevision-der-verordnung-ueber-die-videoueberwachung-im-oeffentlichen-verkehr-vuev-oev/>
notes …tim.ch/de/feed/ reads directly with dates (ten items, newest 2026-10-13, the same as WebFetch's listing), so the record reads through its feed and the health check judges it from inside the container.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 39 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items tagesschau` lists them) · the feed reaches back only to 2026-12-03T05:01Z: read the listing for what the source published between the lookback start and then · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-03 Angriffe auf Kiew am Tag: "Das hat ein Ziel: Panik auszulösen" <https://www.tagesschau.de/ausland/europa/angriffe-ukraine-144.html>
  - 2026-12-03 Nach Angriff in Kiew: Bundesregierung bestellt russischen Botschafter ein <https://www.tagesschau.de/ausland/europa/angriff-deutsche-botschaft-kiew-100.html>
  - 2026-12-03 Zahl der Todesopfer nach jüngsten Angriffen auf Ukraine gestiegen <https://www.tagesschau.de/ausland/europa/ukraine-angriffe-russland-todesopfer-100.html>
  - 2026-12-04 Internationale Truppe in Gaza kurz vor erstem Einsatz <https://www.tagesschau.de/ausland/asien/gaza-internationale-friedenstruppe-100.html>
  - 2026-12-03 Nvidia-Chef Huang räumt Wissen über Chip-Umleitung nach China ein <https://www.tagesschau.de/wirtschaft/unternehmen/nvidia-chef-anhoerung-us-senat-100.html>
  - 2026-12-03 Chipherstellung: EU alarmiert über US-"Zwang" zu Exportbeschränkungen <https://www.tagesschau.de/ausland/europa/eu-chiphersteller-usa-100.html>
  - 2026-12-03 Wadephul: Russland hat Beschädigung der Botschaft bewusst in Kauf genommen <https://www.tagesschau.de/ausland/europa/wadephul-angriff-botschaft-kiew-100.html>
  - 2026-12-03 Sachsen-Anhalt: SPD und Grüne wollen Grimm-Benne als Ministerpräsidentin <https://www.tagesschau.de/inland/innenpolitik/sachsen-anhalt-wahl-ministerpraesidenten-100.html>
  - 2026-12-03 Marktbericht: DAX-Erholung gerät ins Stocken <https://www.tagesschau.de/wirtschaft/finanzen/marktberichte/marktbericht-dax-dow-geldanlage-178.html>
  - 2026-12-03 Bundesgericht: Nachweis über Masernimpfung für Schulkinder verpflichtend <https://www.tagesschau.de/wissen/gesundheit/masern-impfnachweis-pflicht-100.html>
  - 2026-12-03 ARD-DeutschlandTrend: Viele befürchten, im Alter nicht gut abgesichert zu sein <https://www.tagesschau.de/inland/deutschlandtrend/deutschlandtrend-dezember-104.html>
  - 2026-12-03 Zahl der Milliardäre laut Großbank UBS weltweit auf Rekordhoch <https://www.tagesschau.de/wirtschaft/weltwirtschaft/zahl-milliardaere-rekordhoch-100.html>
  - … 27 more: `python3 tools/plan_sweep.py <run-id> --items tagesschau`
notes …notifications, Bundestag, supermarket refrigeration wave); RSS https://www.tagesschau.de/xml/rss2/ reads direct and article pages read with extract. Candidate: promote to active after 3 contributing runs. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## cert-agid — CERT-AGID (Italian public-administration CERT) [standard/candidate, new, lookback 73 h, bridge, rel A]
url https://cert-agid.gov.it/news/ · feed https://cert-agid.gov.it/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 False richieste di documenti riservati via PEC a nome della Procura di Roma <https://cert-agid.gov.it/news/false-richieste-di-documenti-riservati-via-pec-a-nome-della-procura-di-roma/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 30 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 44 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-03 Syrische ex-generaal die vervolgd wordt voor beruchte gifgasaanval in Ghouta is overgeleverd aan Frankrijk <https://vrtnws.be/p.ew4mQynoM>
  - 2026-12-03 Voorwaardelijke straf voor man die flamingo steelt en meeneemt naar zijn hotelkamer in Las Vegas <https://vrtnws.be/p.pAxl1Oxad>
  - 2026-12-03 "Het leven speelt zich af in cafés": horecasector vraagt Vooruit om beleid te wijzigen <https://vrtnws.be/p.M9mBW4mba>
  - 2026-12-03 NASA-medewerker die wiel van maanrover steelt en op Facebook Marketplace plaatst, riskeert 231.000 euro boete en 10 jaar cel <https://vrtnws.be/p.LNWBEWvEp>
  - 2026-12-03 Na chaotische dag in de Wetstraat groeit binnen de regering kritiek op premier De Wever: "Vooral op zijn rol als manager" <https://vrtnws.be/p.0Yp67l3YE>
  - 2026-12-03 Jan Annemans werd blind, maar wint nu Lion-Francoutprijs als oprichter van scheepvaartmuseum Baasrode: "Een bekroning" <https://vrtnws.be/p.BlYEv7QB4>
  - 2026-12-03 Sint-Jobkerk in Sint-Niklaas wordt ook gemeenschapscentrum voor Puiveldenaars <https://vrtnws.be/p.VLNBWjD0A>
  - 2026-12-03 Fransman aangehouden na achtervolging van Nederland tot file op Antwerpse ring: 103 kilo MDMA in zijn auto gevonden <https://vrtnws.be/p.QAbBoZD4p>
  - 2026-12-03 Geetbets vernieuwt website en lanceert fotowedstrijd: winnende foto krijgt plek op startpagina <https://vrtnws.be/p.11pyJPjnJ>
  - 2026-12-03 College van deskundigen moet nagaan of spookrijdster die dodelijk ongeval veroorzaakte in Ieper toerekeningsvatbaar was <https://vrtnws.be/p.6Kp7JVvnW>
  - 2026-12-03 Verschillende verdachten opgepakt na dodelijke schietpartij in Oelegem <https://vrtnws.be/p.vLle3aK1p>
  - 2026-12-03 Speelplein, moestuinen en straatfitness: heraanleg Maximiliaanpark in Noordwijk Brussel van start gegaan <https://vrtnws.be/p.0Yp6waNyQ>
  - … 32 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 33 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 4 unseen in-window item(s)
  - 2026-12-03 Cyberattacke auf Roche: 3 Millionen Patientinnen und Patienten könnten betroffen sein <https://www.watson.ch/schweiz/digital/100520335-pharma-cyberattacke-gegen-roche-trifft-potenziell-3-millionen-patienten>
  - 2026-12-03 Bitcoin fällt auf tiefsten Stand seit zwei Jahren <https://www.watson.ch/digital/bitcoin/767091431-bitcoin-faellt-auf-tiefsten-stand-seit-zwei-jahren>
  - 2026-12-03 Grosse US-Techkonzerne fordern raschen Wechsel bei Verschlüsselung – das steckt dahinter <https://www.watson.ch/digital/amazon/662263455-grosse-us-techkonzerne-fordern-raschen-wechsel-bei-verschluesselung>
  - 2026-12-03 Klicken statt kaufen: Der Reiz simulierter Shoppingseiten <https://www.watson.ch/digital/leben/185043131-shopping-als-dopamin-kick-warum-junge-suedkoreaner-in-fake-shops-stoebern>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bka-presseportal — Bundeskriminalamt press releases (presseportal.de, Dienststelle 7) [standard/candidate, new, lookback 168 h, rss, rel A]
url https://www.presseportal.de/blaulicht/nr/7 · feed https://www.presseportal.de/rss/dienststelle_7.rss2
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 BKA: Cyberermittler erzielen schweren Schlag gegen den Geldwäschedienst "SEVA" <https://www.presseportal.de/blaulicht/pm/7/6403431>
notes …ed read failed on every transport this fire; a server-side fault, and a certificate or 5xx failure never demotes, so the candidate stays and the next fire retries (TLS verification is never disabled).

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss · recipe `sitemap https://polizeiticker.ch/news-sitemap.xml`
probe: new, 32 unseen in-window item(s) — 32 pages carry the lastmod 2026-12-03, a site-wide re-save rather than 32 new posts: take each post's date from the listing page before triaging
  - 2026-12-03 Bern BE – Ein Verletzter nach Kollision von zwei Velos <https://polizeiticker.ch/artikel/bern-be-ein-verletzter-nach-kollision-von-zwei-velos-296841>
  - 2026-12-03 Emmental-Oberaargau – Verstärkte Kontrollen gegen Einbrüche <https://polizeiticker.ch/artikel/emmental-oberaargau-verstaerkte-kontrollen-gegen-einbrueche-296839>
  - 2026-12-03 Hettlingen ZH – Tandemfahrer bei Kollision mit Auto verletzt <https://polizeiticker.ch/artikel/hettlingen-zh-tandemfahrer-bei-kollision-mit-auto-verletzt-296837>
  - … 29 more: `python3 tools/plan_sweep.py <run-id> --items polizeiticker-ch`
notes …nd current is the check). | 2026-12-03 probe and health read the news sitemap (two days, about 50 dated and titled items): the feed holds 20 items, about twelve hours, so every probe came back partial

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 35 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 5 unseen in-window item(s)
  - 2026-12-03 Der Ruf des Baselbiets nach Gleichberechtigung verhallt chancenlos <https://onlinereports.ch/a/der-ruf-des-baselbiets-nach-gleichberechtigung-verhallt-chancenlos>
  - 2026-12-03 Von Hertenstein zu Eric Nussbaumer <https://onlinereports.ch/a/europa-debatte-von-hertenstein-zu-eric-nussbaumer>
  - 2026-12-03 Polizei markiert Präsenz vor Basler Schulen <https://onlinereports.ch/a/nach-beunruhigenden-meldungen-polizei-markiert-praesenz-vor-basler-schulen>
  - 2026-12-03 Basel braucht weniger Energie <https://onlinereports.ch/a/basel-braucht-weniger-energie>
  - 2026-12-03 RückSpiegel: Volksstimme über Amtszeitbeschränkung im Baselbiet <https://onlinereports.ch/a/rueckspiegel-volksstimme-zitiert-onlinereports-bei-amtszeitbeschraenkung>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-press — BSI (Bundesamt fuer Sicherheit in der Informationstechnik) Pressemitteilungen [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/pressemitteilungen_node.html · feed https://www.bsi.bund.de/SiteGlobals/Functions/RSSFeed/RSSNewsfeed/RSSNewsfeed_Presse_Veranstaltungen.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 BSI rät zu zügigem und konsequentem Umstieg auf quantensichere Kryptografie <https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html>
notes …which extract reads cleanly. | 2026-12-03 (platform review): the BSI press and events feed carries every press release with its date, so the probe reads it. Most releases are consumer awareness items.

## edoeb-ch-press — EDOEB / FDPIC (Swiss Federal Data Protection and Information Commissioner), press releases [standard/candidate, rotation, lookback 40 h, bridge, rel A]
url https://www.edoeb.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.edoeb.admin.ch/sitemap/de.xml`
probe: baseline — first read of a sitemap without dates: its 305 pages are recorded, and the next fire's probe lists the pages added since
notes …that releases a few items per quarter; the admin.ch news listing (edoeb.admin.ch/de/newnsb) carries all Confederation items and is not EDOEB-specific. | 2026-12-03 (platform review, v4.63): the sitemap carries no dates, so the probe compares its pages with the last fire's read and lists the pages added since (slug titles, take each page's date from the page). The first read only records the pages.

## govcert-at — GovCERT Austria [standard/active, rotation, lookback 37 h, bridge, rel A]
url https://www.govcert.gv.at/en/
notes …-tier source 'cert-at'. fetch_method corrected to webfetch. Not demoted: a content-model correction, not a transport failure. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ncc-research — NCC Group Research [standard/active, rotation, lookback 50 h, bridge, rel B]
url https://www.nccgroup.com/research-blog/
notes …h-blog/.. | 2026-07-05 admiralty audit: B (HIGH->B) status active->active — original consultancy research lab, first-hand technical research; bridge listing live and drillable, WebFetch still 403s (Akamai). No change to status. | 2026-10-17 (2026-10-17T0256Z-intel): S2: `url https://www.nccgroup.com/research-blog/` lists /research/<slug>/ links without dates; extract of each item carries the date.

## parlament-ch-odata — Swiss Parliament web service (Curia Vista business items, OData) [standard/candidate, rotation, lookback 40 h, bridge, rel A]
url https://ws.parlament.ch/odata.svc/Business · recipe `url --direct https://ws.parlament.ch/odata.svc/Business?$filter=Language%20eq%20'DE'%20and%20substringof('Cyber',Title)&$orderby=SubmissionDate%20desc&$top=5&$format=json&$select=Title,SubmissionDate,BusinessShortNumber`
notes …oot answers the probe with nothing readable. | 2026-12-03 (platform review): one affair's status, status date and texts: url --direct "https://ws.parlament.ch/odata.svc/Business?$filter=ID%20eq%20<AffairId>%20and%20Language%20eq%20'DE'&$format=json" (from the demoted duplicate parlament-ch-curia-vista-odata, 2026-10-03T0404Z-intel). A $select clause on that query timed out, the plain filter works.

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 38 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, rotation, lookback 40 h, bridge, rel B]
url https://www.rbb24.de/politik/
notes …lin Senate-department disclosures (EDR licences for 5 percent of devices, BSI warning history, Berlin-CERT responsibility chain) from the victims' own written answers; covers German state and municipal administration incidents. No RSS link surfaced on the article page; `extract <article URL>` reads articles in full, the politics listing needs drilling. Candidate: promote after 3 contributing runs.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, rotation, lookback 37 h, bridge, rel B]
url https://www.swissinfo.ch/ger/
notes …s://www.swissinfo.ch/ger/alle-news-in-kuerze/`; the home page returns no article hrefs. | 2026-11-06 (S4): `url --direct https://www.swissinfo.ch/ger/` lists Keystone-SDA headlines with hrefs and `extract` reads each article. | 2026-11-12 (S2): neither listing carries dates; the dated cash.ch news sitemap (https://www.cash.ch/sitemap-news.xml) is the working route to the same Keystone-SDA stories.

## transluce — Transluce (agent-activity research) [standard/candidate, rotation, lookback 42 h, bridge, rel B]
url https://transluce.org/agent-activity
notes …er posts; not a feed, candidate for the next lifecycle review. | 2026-11-24 intel fire (v4.25): AI-oversight lab, not a CTI blog: it publishes rarely and its security-relevant reports (agent activity on urlquery, 2026-09-23) are standalone pages; the site root carries no dated listing. max_staleness_days set to 150; keep as candidate, judge for demotion if it contributes nothing by the next audit.

## us-treasury-ofac — US Treasury OFAC — Recent Actions [standard/active, rotation, lookback 40 h, bridge, rel A]
url https://ofac.treasury.gov/recent-actions
notes …N paginates). The health check's 'irrelevant' flag is a vocabulary false positive on a whole-of-sanctions listing (content_scope general-news). For cyber-only discovery use the site filter https://ofac.treasury.gov/recent-actions?search_api_fulltext=cyber&ra_year=<YYYY> (2026 so far: Feb 24, Mar 13, Apr 23, Jul 13, Aug 24), then drill /recent-actions/YYYYMMDD with extract. (2026-09-29T2134Z-audit)

## vaud-soc-cyber-threat-review — Etat de Vaud, Centre operationnel de securite (SOC): Revue des cybermenaces [standard/candidate, rotation, lookback 38 h, bridge, rel B]
url https://www.vd.ch/actualites/actualite/news/26621-revue-des-cybermenaces-aout-2026
notes …S2): Recipe improvement: `extract https://www.vd.ch/cybersecurite` (trafilatura-direct, no reader) lists the canton's cyber items newest first (26733 CYBER26 exercise 2026-10-28, 26720 PHP, 26703 Ivanti, 26702 September review); the record's August-edition URL is a single news page. | 2026-11-09 intel run: `extract https://www.vd.ch/cybersecurite` lists items newest first (newest then 26768) (S2).

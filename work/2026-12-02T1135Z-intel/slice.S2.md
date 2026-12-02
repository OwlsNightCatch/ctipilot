# Slice S2 — 37 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, unseen by any entry: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 24 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-19

## enisa — ENISA [essential/active, essential, lookback 24 h, webfetch, rel A]
url https://www.enisa.europa.eu/news
notes …ecipe available. No in-window item recovered. | 2026-09-30 intel run: `extract` on /news now returns the featured-news block. | 2026-10-02 (2026-10-02T0404Z-intel): the /news listing is undated; per-item dates need `extract` on each article (frontmatter date), one fetch per item. | 2026-10-17 (2026-10-17T0256Z-intel): S2: extract returns the news listing, and extract of each item carries its date.

## heise-sec — heise Security [essential/active, essential, lookback 24 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-02 Kritische Codeschmuggel-Lücke in WordPress-Plugin WP Rocket wird attackiert <https://www.heise.de/news/Kritische-Codeschmuggel-Luecke-in-WordPress-Plugin-WP-Rocket-wird-attackiert-11545323.html>
  - 2026-12-02 Cyberangriffe auf Kanadas Regierung: Portal für Waffenexporte betroffen <https://www.heise.de/news/Cyberangriffe-auf-Kanadas-Regierung-Portal-fuer-Waffenexporte-betroffen-11545275.html>
  - 2026-12-01 Drogen-Frühwarnsystem: „Wer auf die letzte Gewissheit wartet, warnt zu spät“ <https://www.heise.de/hintergrund/Drogen-Fruehwarnsystem-Wer-auf-die-letzte-Gewissheit-wartet-warnt-zu-spaet-11542697.html>
  - 2026-12-01 „Cyber Manual Movement“: Handbuchhöllen-Verhinderungsinitiative gegründet <https://www.heise.de/news/CRA-Pflicht-2027-Neuer-Verein-entwickelt-Vorlagen-fuer-Sicherheitsanleitungen-11544488.html>
  - 2026-12-01 Drogerie dm: Datenleck gibt Kundendaten bei Dienstleister preis <https://www.heise.de/news/Datenleck-bei-dm-Dienstleister-fuer-Produktbewertungen-11544556.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 24 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-02 Brugg: Was das IT-Outsourcing bisher gebracht hat <https://www.inside-it.ch/brugg-was-das-it-outsourcing-bisher-gebracht-hat-20261202>
  - 2026-12-02 AWS will KI-Agenten von der Leine lassen <https://www.inside-it.ch/aws-will-ki-agenten-von-der-leine-lassen-20261202>
  - 2026-12-01 Bund gibt Einblicke in die Arbeit der Parlaments-KI <https://www.inside-it.ch/bund-gibt-einblicke-in-die-arbeit-der-parlaments-ki-20261201>
  - 2026-12-01 Petra Jantzer leitet neu Accenture Schweiz <https://www.inside-it.ch/petra-jantzer-leitet-neu-accenture-schweiz-20261201>
  - 2026-12-01 Cloudflight bekommt Schweizer Doppelspitze <https://www.inside-it.ch/cloudflight-bekommt-schweizer-doppelspitze-20261201>
notes …NEXT_DATA__ JSON. | 2026-11-07 run 2026-11-07T0256Z-intel: article bodies come from `url --direct <article>` (full text in the embedded __NEXT_DATA__ JSON); `extract` cuts the body off at the paywall.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus
notes …im-fokus|aktuelle-vorfaelle>`, split on `class="card card--default card--clickable`; the card__title regex returns titles again (earlier note said they had vanished). | 2026-11-25 intel fire (v4.25): bacs.admin.ch "im-fokus" and the card-split recipe (`url --direct` plus tag-stripping; slugs /de/26-<topic>-de and /de/26wNN-de) remain valid; the BACS AI-agent publication of 2026-11-24 came from it.

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle
notes …re no longer in class="card__title" on the listing; take hrefs and dates from `url --direct`, then `extract` each href for title and body. | 2026-11-15: recipe confirmed: `url --direct https://www.bacs.admin.ch/de/<medienmitteilungen|im-fokus|aktuelle-vorfaelle>`, split on `class="card card--default card--clickable`; the card__title regex returns titles again (earlier note said they had vanished).

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen
notes …e>`, split on `class="card card--default card--clickable`; the card__title regex returns titles again (earlier note said they had vanished). | 2026-11-23 run (2026-11-23T0355Z-intel): BACS listing recipe confirmed by S2: `url --direct https://www.bacs.admin.ch/de/<medienmitteilungen|im-fokus|aktuelle-vorfaelle>`, split on the card class, date in meta-info__item; newest Medienmitteilung 2026-11-05.

## ccn-cert-es — CCN-CERT (Spain) [standard/candidate, new, lookback 57 h, rss, rel A]
url https://www.ccn.cni.es/es/actualidad-ccn · feed https://www.ccn.cni.es/es/actualidad-ccn?format=feed&type=atom
probe: new, 2 unseen in-window item(s)
  - 2026-12-02 El Centro Criptológico Nacional publica una nueva guía para el uso seguro de la inteligencia artificial en el marco del ENS <https://www.ccn.cni.es/es/actualidad-ccn/1416-el-centro-criptologico-nacional-publica-una-nueva-guia-para-el-uso-seguro-de-la-inteligencia-artificial-en-el-marco-del-ens>
  - 2026-12-01 Las XX Jornadas STIC cierran con más de 11.300 asistentes y la advertencia sobre los desafíos que plantearán la inteligencia artificial y la amenaza cuántica en 2027 <https://www.ccn.cni.es/es/actualidad-ccn/1415-las-xx-jornadas-stic-cierran-con-mas-de-11-300-asistentes-y-la-advertencia-sobre-los-desafios-que-plantearan-la-inteligencia-artificial-y-la-amenaza-cuantica-en-2027>
notes … cadence ~2 in Sept 2026 (AL 08/26 15 Sep, AL 09/26 28 Sep) with other CCN news in between; CERT-only content on the challenged host (technical reports, IA) stays reader-only. (2026-09-29T2134Z-audit)

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 24 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 9 unseen in-window item(s)
  - 2026-12-02 Rilevata vulnerabilità in Exim <https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-exim-3>
  - 2026-12-02 Risolta vulnerabilità in Joomla! <https://www.acn.gov.it/portale/w/risolta-vulnerabilita-in-joomla->
  - 2026-12-02 Risolte vulnerabilità in Google Chrome <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-google-chrome-88>
  - 2026-12-02 Vulnerabilità in prodotti ASUS <https://www.acn.gov.it/portale/w/vulnerabilita-in-prodotti-asus-9>
  - 2026-12-02 Adobe: aggiornamenti di sicurezza <https://www.acn.gov.it/portale/w/adobe-aggiornamenti-di-sicurezza-29>
  - 2026-12-02 Risolte vulnerabilità in Kibana e Filebeat <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-kibana-e-filebeat>
  - 2026-12-02 Risolte vulnerabilità in Autodesk Fusion <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-autodesk-fusion>
  - 2026-12-01 Sangoma: aggiornamenti di sicurezza per NSC Session Border Controller <https://www.acn.gov.it/portale/w/sangoma-aggiornamenti-di-sicurezza-per-nsc-session-border-controller>
  - 2026-12-01 Disponibili PoC per lo sfruttamento di 5 vulnerabilità in prodotti axios <https://www.acn.gov.it/portale/w/disponibili-poc-per-lo-sfruttamento-di-5-vulnerabilita-in-prodotti-axios>
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 24 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-02 La Commission européenne propose le Quantum Act et un fonds de 50 milliards d’euros <https://dcod.ch/2026/12/02/commission-europeenne-quantum-act/>
  - 2026-12-02 IA et cybersécurité : 12 actualités clés du 2 décembre 2026 (dont ARTEX) <https://dcod.ch/2026/12/02/ia-et-cybersecurite-12-actualites-cles-du-2-decembre-2026-dont-artex/>
  - 2026-12-02 Expresso du 2 décembre : Docker corrige une faille des sandboxes <https://dcod.ch/2026/12/02/expresso-du-2-decembre-docker-corrige-une-faille-des-sandboxes/>
  - 2026-12-01 Les États-Unis soupçonnent l’Iran d’attaquer des navires <https://dcod.ch/2026/12/01/soupcon-iran-attaques-navires/>
  - 2026-12-01 New York interdit des prix variables selon les clients <https://dcod.ch/2026/12/01/new-york-interdit-les-prix-variables/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## ec-digital-strategy-newsroom — European Commission — Shaping Europe's Digital Future [standard/active, new, lookback 33 h, rss, rel A]
url https://digital-strategy.ec.europa.eu/en/news · feed https://digital-strategy.ec.europa.eu/en/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-02 EU ban on AI ‘nudification' apps starts to apply <https://digital-strategy.ec.europa.eu/en/news/eu-ban-ai-nudification-apps-starts-apply>
  - 2026-12-02 Consultation on the draft guidelines on prohibited practices for AI systems generating non-consensual intimate material and child sexual abuse material <https://digital-strategy.ec.europa.eu/en/consultations/consultation-draft-guidelines-prohibited-practices-ai-systems-generating-non-consensual-intimate>
notes …s/source_health.py. | 2026-11-02 intel run (S2): `feed https://digital-strategy.ec.europa.eu/en/rss.xml 15` returns ten dated items; content is general digital policy (DSA, AI Act), nothing to change.

## google-tag — Google Threat Analysis Group (TAG) [standard/active, new, lookback 57 h, rss, rel B]
url https://blog.google/security/ · feed https://blog.google/security/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-01 New advanced security and scam protection features for Android <https://blog.google/security/new-android-security-features-dec-2026/>
notes … product-security posts (Chrome, Android, the 2026-10-06 ccTLD registry hijack an entry cites), while TAG and Mandiant threat-actor research ships on the GTIG feed. Folding it would drop that content.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 33 h, webfetch, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 20 unseen in-window item(s)
  - 2026-12-02 KI fordert die Kryptologie heraus <https://www.netzwoche.ch/news/2026-12-02/ki-fordert-die-kryptologie-heraus>
  - 2026-12-02 Tiere auf Trampolinen gab es auch vor KI schon <https://www.netzwoche.ch/netzwitzig/2026-12-02/tiere-auf-trampolinen-gab-es-auch-vor-ki-schon>
  - 2026-12-02 KI-Agenten greifen zehn Schweizer Institutionen an <https://www.netzwoche.ch/news/2026-12-02/ki-agenten-greifen-zehn-schweizer-institutionen-an>
  - 2026-12-02 AWS lanciert Tools für vertrauenswürdige KI-Agenten <https://www.netzwoche.ch/news/2026-12-02/aws-lanciert-tools-fuer-vertrauenswuerdige-ki-agenten>
  - 2026-12-02 Bestenlisten der erfolgreichsten App-Dienstleister <https://www.netzwoche.ch/news/2026-12-02/bestenlisten-der-erfolgreichsten-app-dienstleister>
  - 2026-12-02 Studie fordert klare Regeln für staatliches Social Scoring <https://www.netzwoche.ch/news/2026-12-02/studie-fordert-klare-regeln-fuer-staatliches-social-scoring>
  - 2026-12-02 Betrüger nutzen Microsoft-Logins für Schneeball-Phishing <https://www.netzwoche.ch/news/2026-12-02/betrueger-nutzen-microsoft-logins-fuer-schneeball-phishing>
  - 2026-12-02 Die neue Netzwoche und das Cloud & Managed Services sind da <https://www.netzwoche.ch/news/2026-12-02/die-neue-netzwoche-und-das-cloud-managed-services-sind-da>
  - 2026-12-02 Update: Basler Finanzdepartement wehrt sich gegen Stopp der VPN-Auslagerung <https://www.netzwoche.ch/news/2026-11-26/basler-datenschutzbeauftragte-untersagt-vpn-auslagerung-an-us-amerikanischen>
  - 2026-12-02 So will der neue AWS-Schweiz-Chef den KI-Einsatz vorantreiben <https://www.netzwoche.ch/interviews/2026-12-02/so-will-der-neue-aws-schweiz-chef-den-ki-einsatz-vorantreiben>
  - 2026-12-02 So viel Fanarbeit steckt in der FCSG-App <https://www.netzwoche.ch/interviews/2026-12-02/so-viel-fanarbeit-steckt-in-der-fcsg-app>
  - 2026-12-02 So wurde FCSG zum Master of Swiss Apps 2026 <https://www.netzwoche.ch/interviews/2026-12-02/so-wurde-fcsg-zum-master-of-swiss-apps-2026>
  - … 8 more in work/<run-id>/probe.json
notes …/www.netzwoche.ch/tags/cyberangriff` lists the newest Swiss cyber items (/news/<date>/<slug> hrefs) without a feed and `extract <article>` reads the body; WebFetch is no longer needed for the listing.

## nl-times — NL Times [standard/active, new, lookback 24 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: undated, 8 unseen in-window item(s)
  -  Cop sentenced to community service for using excessive force at anniversary party <https://nltimes.nl/2026/12/02/cop-sentenced-community-service-using-excessive-force-anniversary-party>
  -  Oefelt dentist losing patients in droves after hosting neo-Nazi cage fight <https://nltimes.nl/2026/12/02/oefelt-dentist-losing-patients-droves-hosting-neo-nazi-cage-fight>
  -  Municipalities making victims of domestic violence jump through hoops for social housing <https://nltimes.nl/2026/12/02/municipalities-making-victims-domestic-violence-jump-hoops-social-housing>
  -  Apeldoorn man accused of extorting €50,000 by slut-shaming students seeking housing <https://nltimes.nl/2026/12/02/apeldoorn-man-accused-extorting-eur50000-slut-shaming-students-seeking-housing>
  -  Dutch treasury gettint €106 million from mega fine Googal paid to EU <https://nltimes.nl/2026/12/02/dutch-treasury-gettint-eur106-million-mega-fine-googal-paid-eu>
  -  School allowed to expel child, 14, over mother’s misbehavior: appeals court <https://nltimes.nl/2026/12/02/school-allowed-expel-child-14-mothers-misbehavior-appeals-court>
  -  Blood bank Sanquin increasingly disgarding donated blood because of Ozempig <https://nltimes.nl/2026/12/02/blood-bank-sanquin-increasingly-disgarding-donated-blood-ozempig>
  -  Nudify apps banned in EU from today, but Netherlands not enforcing rules yet <https://nltimes.nl/2026/12/02/nudify-apps-banned-eu-today-netherlands-enforcing-rules-yet>
notes …s -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## zataz — ZATAZ.COM [standard/active, new, lookback 168 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 7 unseen in-window item(s)
  - 2026-11-30 Grenoble : un accès à un pare-feu Fortinet mis en vente <https://www.zataz.com/grenoble-un-acces-a-un-pare-feu-fortinet-mis-en-vente/>
  - 2026-11-30 Cyberattaque en Tchéquie : trois services publics suspendus <https://www.zataz.com/cyberattaque-en-tchequie-trois-services-publics-suspendus/>
  - 2026-11-30 CHU de Bordeaux : le pirate diffuse les données volées <https://www.zataz.com/chu-de-bordeaux-le-pirate-diffuse-les-donnees-volees/>
  - 2026-11-30 Cyberattaque à la DSAC, fuite de données de paiement <https://www.zataz.com/cyberattaque-a-la-dsac-fuite-de-donnees-de-paiement/>
  - 2026-11-30 Alabama, le portail des retraites coupé par précaution <https://www.zataz.com/alabama-le-portail-des-retraites-coupe-par-precaution/>
  - 2026-11-30 Identité numérique : l’atelier ZATAZ avec 3 600 élèves <https://www.zataz.com/identite-numerique-latelier-zataz-avec-3-600-eleves/>
  - 2026-11-25 Skimming en Alsace, des cartes bancaires piégées à la pompe <https://www.zataz.com/skimming-en-alsace-des-cartes-bancaires-piegees-a-la-pompe/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## europol-newsroom — Europol newsroom [standard/active, new, lookback 81 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 8 unseen in-window item(s)
  -  Two convicted child sexual offenders arrested thanks to EU Most Wanted campaign <https://www.europol.europa.eu/media-press/newsroom/news/two-convicted-child-sexual-offenders-arrested-thanks-to-eu-most-wanted-campaign>
  -  19 arrested in EUR 153 million fuel fraud crackdown <https://www.europol.europa.eu/media-press/newsroom/news/19-arrested-in-eur-153-million-fuel-fraud-crackdown>
  -  Operation OPSON XV dismantles food fraud networks, seizing EUR 79 million in counterfeit products <https://www.europol.europa.eu/media-press/newsroom/news/operation-opson-xv-dismantles-food-fraud-networks-seizing-eur-79-million-in-counterfeit-products>
  -  Law enforcement follow crypto money trail behind billion-euro illegal streaming industry <https://www.europol.europa.eu/media-press/newsroom/news/law-enforcement-follow-crypto-money-trail-behind-billion-euro-illegal-streaming-industry>
  -  Over 70 women identified as victims of trafficking network operating across nine European countries <https://www.europol.europa.eu/media-press/newsroom/news/over-70-women-identified-victims-of-trafficking-network-operating-across-nine-european-countries>
  -  Law enforcement dismantle cocaine network from Ecuador to Europe <https://www.europol.europa.eu/media-press/newsroom/news/law-enforcement-dismantle-cocaine-network-ecuador-to-europe>
  -  354 dark web vendors and buyers arrested in Europol-coordinated global crackdown <https://www.europol.europa.eu/media-press/newsroom/news/354-dark-web-vendors-and-buyers-arrested-in-europol-coordinated-global-crackdown>
  -  6.4 million victim datasets secured in international operation against malware networks <https://www.europol.europa.eu/media-press/newsroom/news/64-million-victim-datasets-secured-in-international-operation-against-malware-networks>
notes …l --direct <item>` and its datePublished give them. | 2026-11-16 (intel): recipe confirmed. Item dates come from `url --direct <item URL>` (datePublished); the body is in window.SERVER_DATA node.body.

## golem-security — Golem.de Security [standard/candidate, new, lookback 153 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 25 unseen in-window item(s)
  - 2026-12-02 Whatsapp warnt: Malware-Attacken auf iPhones beobachtet <https://www.golem.de/news/whatsapp-warnt-malware-attacken-auf-iphones-beobachtet-2612-215890.html>
  - 2026-12-02 Anzeige: Security Incidents: Im Ernstfall richtig reagieren <https://www.golem.de/news/anzeige-security-incidents-im-ernstfall-richtig-reagieren-2612-215881.html>
  - 2026-12-01 Datenschutz: Google entkoppelt Suchverlauf und KI-Training <https://www.golem.de/news/google-suchhistorie-laesst-sich-behalten-daten-werden-nicht-an-ki-training-weitergegeben-2612-215867.html>
  - 2026-12-01 Kernel-Lücke USB2Shell: Linux-Systeme per USB-Stick kompromittierbar <https://www.golem.de/news/usb2shell-ueber-kernel-luecke-lassen-sich-linux-systeme-per-usb-stick-kapern-2612-215852.html>
  - 2026-12-01 Entwicklungspause angekündigt: Anthropic knackt theoretisch Verschlüsselung für das Quantenzeitalter <https://www.golem.de/news/entwicklungspause-angekuendigt-anthropic-knackt-verschluesselung-fuer-das-quantenzeitalter-2612-215838.html>
  - 2026-11-30 (g+) Security: Kann KI Verschlüsselung knacken? <https://www.golem.de/news/security-kann-ki-verschluesselung-knacken-2611-215827.html>
  - 2026-11-30 Datenräume für digitale Souveränität: Wie Kommunen unabhängiger von US-Clouds werden <https://www.golem.de/news/datenraeume-fuer-digitale-souveraenitaet-wie-kommunen-unabhaengiger-von-us-clouds-werden-2611-215219.html>
  - 2026-11-30 Hugendubel acht Tage offline: E-Books können wieder mit der Tolino-Cloud verwendet werden <https://www.golem.de/news/hugendubel-acht-tage-offline-e-books-koennen-wieder-mit-der-tolino-cloud-verwendet-werden-2611-215797.html>
  - 2026-11-30 Nordkorea: ChatGPT-ähnlicher KI-Assistent warnt vor unerlaubten Fragen <https://www.golem.de/news/nordkorea-chatgpt-aehnlicher-ki-assistent-warnt-vor-unerlaubten-fragen-2611-215795.html>
  - 2026-11-30 Passwortmanager: Verdächtige Anmeldungen bei pCloud Pass verunsichern Nutzer <https://www.golem.de/news/passwortmanager-verdaechtige-anmeldungen-bei-pcloud-pass-verunsichern-nutzer-2611-215794.html>
  - 2026-11-29 Carplay Ultra: BMW will Daten und Displays selbst kontrollieren <https://www.golem.de/news/carplay-ultra-bmw-will-daten-und-displays-selbst-kontrollieren-2611-215787.html>
  - 2026-11-29 Websicherheit: An Silvester verlieren viele Wordpress-Sites PHP-Support <https://www.golem.de/news/websicherheit-an-silvester-verlieren-viele-wordpress-sites-php-support-2611-215784.html>
  - … 13 more in work/<run-id>/probe.json
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 105 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: new, 16 unseen in-window item(s)
  - 2026-12-02 Les projets des CIO suisses pour 2027 <https://www.ictjournal.ch/etudes/2026-12-02/les-projets-des-cio-suisses-pour-2027>
  - 2026-12-02 Double édition d’ICTjournal pour clôturer 2026: les priorités des CIO et notre hors-série cloud <https://www.ictjournal.ch/news/2026-12-02/double-edition-dictjournal-pour-cloturer-2026-les-priorites-des-cio-et-notre-hors>
  - 2026-12-01 Anthropic retarde son prochain modèle et plaide pour un ralentissement du développement de l’IA <https://www.ictjournal.ch/news/2026-12-01/anthropic-retarde-son-prochain-modele-et-plaide-pour-un-ralentissement-du>
  - 2026-12-01 TA-SWISS préconise d'encadrer le scoring social en Suisse <https://www.ictjournal.ch/news/2026-12-01/ta-swiss-preconise-dencadrer-le-scoring-social-en-suisse>
  - 2026-12-01 Deichmann, maison mère de Dosenbach, victime d’une fuite de données <https://www.ictjournal.ch/news/2026-12-01/deichmann-maison-mere-de-dosenbach-victime-dune-fuite-de-donnees>
  - 2026-12-01 Accenture nomme une nouvelle directrice pour la Suisse <https://www.ictjournal.ch/news/2026-12-01/accenture-nomme-une-nouvelle-directrice-pour-la-suisse>
  - 2026-12-01 Nvidia prévoit d’étendre ses activités à Zurich <https://www.ictjournal.ch/news/2026-12-01/nvidia-prevoit-detendre-ses-activites-a-zurich>
  - 2026-11-30 Des données clients des TPG compromises via leur boutique en ligne <https://www.ictjournal.ch/news/2026-11-30/des-donnees-clients-des-tpg-compromises-via-leur-boutique-en-ligne>
  - 2026-11-30 La Confédération lance un appel d’offres pour connecter son IT à Starlink et OneWeb <https://www.ictjournal.ch/news/2026-11-30/la-confederation-lance-un-appel-doffres-pour-connecter-son-it-a-starlink-et-oneweb>
  - 2026-11-30 Accessibilité web: aucun des 25 sites suisses évalués en profondeur n’obtient une bonne note <https://www.ictjournal.ch/etudes/2026-11-30/accessibilite-web-aucun-des-25-sites-suisses-evalues-en-profondeur-nobtient-une>
  - 2026-11-30 Anthropic transforme des outils Claude en applications Mac et Windows <https://www.ictjournal.ch/news/2026-11-30/anthropic-transforme-des-outils-claude-en-applications-mac-et-windows>
  - 2026-11-30 L’EPFL et le CSEM créent une infrastructure commune pour les semi-conducteurs <https://www.ictjournal.ch/news/2026-11-30/lepfl-et-le-csem-creent-une-infrastructure-commune-pour-les-semi-conducteurs>
  - … 4 more in work/<run-id>/probe.json
notes …. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 129 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 5 unseen in-window item(s)
  - 2026-12-02 KI lernt gerade, sich selbst zu verbessern. Kommt nun die «Intelligenzexplosion»? <https://www.nzz.ch/technologie/ki-lernt-gerade-sich-selbst-zu-verbessern-kommt-nun-die-intelligenzexplosion-ld.10079654>
  - 2026-12-01 INTERVIEW - «Es könnte jeden Tag oder jede Woche so weit sein», sagt der Informatiker Scott Aaronson über den nächsten grossen Durchbruch in der Mathematik <https://www.nzz.ch/wissenschaft/es-fuehlt-sich-an-als-lebten-wir-in-einer-science-fiction-geschichte-sagt-der-informatiker-scott-aaronson-ueber-die-umwaelzung-der-mathematik-durch-ki-ld.10077823>
  - 2026-12-01 Hat Anthropic die Verschlüsselung geknackt, die uns vor Quantencomputern schützen sollte? <https://www.nzz.ch/wissenschaft/sichere-verschluesselung-alle-haben-angst-vor-dem-quantencomputer-aber-ist-ki-die-akutere-bedrohung-ld.10078428>
  - 2026-11-28 «Wir haben heute schon Technologien, die weltweit einmalig sind», sagt der Entwickler von Pseudosatelliten <https://www.nzz.ch/wissenschaft/wir-haben-heute-schon-technologien-die-weltweit-einmalig-sind-sagt-der-entwickler-von-pseudosatelliten-ld.10041505>
  - 2026-11-27 Das Jahrhundertgenie, das die Riemannsche Vermutung mit KI gelöst haben will <https://www.nzz.ch/wissenschaft/jahrhundertgenie-wer-ist-der-anthropic-mathematiker-der-die-riemannsche-vermutung-mit-ki-geloest-haben-will-ld.10072159>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 33 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 25 unseen in-window item(s)
  - 2026-12-02 Staatsverweigerer vor Gericht – Er entführte Betreibungsbeamten und bedrohte ihn mit dem Tod <https://www.srf.ch/news/schweiz/staatsverweigerer-vor-gericht-er-entfuehrte-betreibungsbeamten-und-bedrohte-ihn-mit-dem-tod>
  - 2026-12-02 Neu im Kino – «You Can See Everything»: Können diese Augen lügen? <https://www.srf.ch/kultur/film-serien/neu-im-kino-you-can-see-everything-koennen-diese-augen-luegen>
  - 2026-12-02 Kein Hijab an der Schule – Kopftuchverbot in Österreich – der erste Praxistest <https://www.srf.ch/news/international/kein-hijab-an-der-schule-kopftuchverbot-in-oesterreich-der-erste-praxistest>
  - 2026-12-02 In der Abschiedssaison – Auf der Suche nach Toren: Owetschkins ungewohnte Flaute <https://www.srf.ch/sport/eishockey/nhl/in-der-abschiedssaison-auf-der-suche-nach-toren-owetschkins-ungewohnte-flaute>
  - 2026-12-02 Nordkorea und China – Kim Jong Un reist zu Xi Jinping – warum gerade jetzt? <https://www.srf.ch/news/international/nordkorea-und-china-kim-jong-un-reist-zu-xi-jinping-warum-gerade-jetzt>
  - 2026-12-02 Nach exakt 100 Spielen – Aarau-Trainer Iacopetta muss nach Cup-Pleite gehen <https://www.srf.ch/sport/fussball/challenge-league/nach-exakt-100-spielen-aarau-trainer-iacopetta-muss-nach-cup-pleite-gehen>
  - 2026-12-02 Bundesratswahl vom 9. Dezember – Umfrage: Zwei Drittel wollen Alternative zu Aeschi und Graber <https://www.srf.ch/news/schweiz/bundesratswahl-vom-9-dezember-umfrage-zwei-drittel-wollen-alternative-zu-aeschi-und-graber>
  - 2026-12-02 Wintersession des Parlaments – Parlament genehmigt 200-Millionen-Beitrag an Winterspiele 2038 <https://www.srf.ch/news/schweiz/wintersession-des-parlaments-parlament-genehmigt-200-millionen-beitrag-an-winterspiele-2038>
  - 2026-12-02 Risikomonitor der Finma – Mehr Wachstum, höhere Zinsen – und neue Risiken durch KI <https://www.srf.ch/news/schweiz/risikomonitor-der-finma-mehr-wachstum-hoehere-zinsen-und-neue-risiken-durch-ki>
  - 2026-12-02 Umfahrungsstrasse Emmental – Wenn die Traditionsgärtnerei der Strasse weichen muss <https://www.srf.ch/news/schweiz/umfahrungsstrasse-emmental-wenn-die-traditionsgaertnerei-der-strasse-weichen-muss>
  - 2026-12-02 Kulturnews in Kurzform – Otello an der Scala erstmals ohne schwarze Schminke <https://www.srf.ch/kultur/gesellschaft-religion/kulturnews-in-kurzform-otello-an-der-scala-erstmals-ohne-schwarze-schminke>
  - 2026-12-02 Krieg in der Ukraine – Nächtliche Angriffe fordern Tote und Verletzte auf beiden Seiten <https://www.srf.ch/news/international/ukraine/krieg-in-der-ukraine-naechtliche-angriffe-fordern-tote-und-verletzte-auf-beiden-seiten-1>
  - … 13 more in work/<run-id>/probe.json
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/candidate, new, lookback 33 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 10 unseen in-window item(s)
  - 2026-12-02 Mehr meldepflichtige Berufsarten für das Jahr 2027 <https://www.admin.ch/de/newnsb/a5AQDNSsYMcx>
  - 2026-12-02 Die Konsumentenpreise sind im November um 0,3% gefallen <https://www.admin.ch/de/newnsb/ahdpI2kd9Lw7>
  - 2026-12-01 Schienengüterverkehr: BAV verlangt möglichst rasche Umsetzung der europäischen Sicherheitsmassnahmen <https://www.admin.ch/de/newnsb/0T2Pp11wivQu>
  - 2026-12-01 Swiss CommUNITY Day on Data 2026: Brücken zwischen Geoinformation und Daten schlagen, um mehr zu erreichen <https://www.admin.ch/de/newnsb/fh6V67Y49g4z>
  - 2026-12-01 Schweizer KMU: Finanzierung funktioniert <https://www.admin.ch/de/newnsb/1r0WLKqWgBg8>
  - 2026-12-01 Lebensmittelindustrie reduziert Kinderwerbung für ungesunde Produkte <https://www.admin.ch/de/newnsb/QmGWsFqjBGLn>
  - 2026-12-01 KLV-Revision: Grundversicherung vergütet künftig mehr Leistungen von Hebammen <https://www.admin.ch/de/newnsb/3ZOEN3CQNT5R>
  - 2026-12-01 Simulationsspiele zur Lösung komplexer Probleme: Spielerisch zum Ziel <https://www.admin.ch/de/newnsb/LSp9KU2JxkOH>
  - 2026-12-01 Bachrevitalisierungen wirken – und können noch wirkungsvoller werden <https://www.admin.ch/de/newnsb/E8LixR1GBObD>
  - 2026-12-01 Hypothekarischer Referenzzinssatz bei Mietverhältnissen bleibt bei 1,25 Prozent <https://www.admin.ch/de/newnsb/1EQUzdyTB18f>
notes …newnsb/<id>: read them with WebFetch (it returned title, dateline and lead verbatim) or with extract while a reader key has credit. Most releases are not cyber items, so content_scope is general-news.

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 168 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 15 unseen in-window item(s)
  - 2026-12-02 Fuite de données ARTE : 577 000 adresses e-mail exposées, vérifiez si vous êtes concerné <https://www.it-connect.fr/arte-fuite-donnees-educarte-have-i-been-pwned/>
  - 2026-12-02 Sync-in 2.7 : l’envoi par blocs règle le problème des gros fichiers derrière un reverse proxy ou Cloudflare <https://www.it-connect.fr/sync-in-2-7-envoi-par-blocs/>
  - 2026-12-02 WAPT 2.7 : du ProxyCache à la prise en charge du RBAC, découvrez les nouveautés <https://www.it-connect.fr/wapt-2-7-nouveautes-rbac-entra-id-proxycache/>
  - 2026-12-02 NFS2ROOT (CVE-2026-99362) : cette faille du noyau Linux vieille de 12 ans offre un accès root à distance <https://www.it-connect.fr/nfs2root-cve-2026-99362-faille-noyau-linux-root-distance/>
  - 2026-12-01 Kyber Galaxy : Nvidia et SpaceX veulent mettre un système IA de 72 GPU en orbite en 2027 <https://www.it-connect.fr/kyber-galaxy-nvidia-spacex-data-center-orbite/>
  - 2026-12-01 Google fait marche arrière : votre historique ne servira plus forcément à entraîner son IA <https://www.it-connect.fr/google-historique-recherche-entrainement-ia/>
  - 2026-12-01 AppControl 2.0 : j’ai testé la nouvelle version du remplaçant du Gestionnaire des tâches de Windows <https://www.it-connect.fr/appcontrol-2-0-test-nouveautes/>
  - 2026-12-01 Hetzner Inference API : des modèles d’IA open-weight hébergés en Europe, facturés au token <https://www.it-connect.fr/hetzner-inference-api-ia-europe/>
  - 2026-12-01 Tor Browser : deux failles enchaînées pouvaient révéler votre véritable adresse IP en un clic <https://www.it-connect.fr/tor-browser-faille-adresse-ip-cve-2026-92027/>
  - 2026-12-01 Fin du SMS et des questions secrètes dans Entra ID : comment préparer le SSPR avant 2027 ? <https://www.it-connect.fr/entra-id-fin-sms-questions-securite-sspr/>
  - 2026-12-01 Google Authenticator : la version 5.2.2 plante sur iOS 27, Google a publié un correctif <https://www.it-connect.fr/google-authenticator-ios-27-plantage-version-5-2-3/>
  - 2026-12-01 IA : le guide pour débuter avec les outils de codage agentique <https://www.it-connect.fr/ia-llm-guide-debuter-avec-les-outils-de-codage-agentique/>
  - … 3 more in work/<run-id>/probe.json
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 81 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 25 unseen in-window item(s)
  - 2026-12-02 Lausanne ferme le Grand-Pont aux voitures dès le 16 janvier <https://www.rts.ch/info/regions/vaud/2026/article/lausanne-ferme-le-grand-pont-aux-voitures-des-le-16-janvier-29435128.html?rts_source=rss_t>
  - 2026-12-02 A Berne, les musiques sortent des clichés folkloriques à travers l'exposition 'Voix des Alpes' <https://www.rts.ch/info/culture/arts-visuels/2026/article/folklore-suisse-l-exposition-voix-des-alpes-bouscule-les-cliches-29428513.html?rts_source=rss_t>
  - 2026-12-02 Les méthodes d'interpellations après une manifestation de jeunes à Lausanne suscitent des critiques <https://www.rts.ch/info/regions/vaud/2026/article/lausanne-les-methodes-d-interpellation-de-la-police-critiquees-29434846.html?rts_source=rss_t>
  - 2026-12-01 Le pape confirme l'excommunication de six évêques de Saint-Pie X <https://www.rts.ch/info/regions/valais/2026/article/saint-pie-x-le-pape-confirme-l-excommunication-de-6-eveques-29434423.html?rts_source=rss_t>
  - 2026-12-01 Neuchâtel adopte un budget 2027 déficitaire de plus de seize millions de francs <https://www.rts.ch/info/regions/neuchatel/2026/article/neuchatel-budget-2027-deficitaire-de-16-3-millions-de-francs-29434542.html?rts_source=rss_t>
  - 2026-12-01 Trois candidates en lice au second tour pour la Municipalité de Vevey <https://www.rts.ch/info/regions/vaud/2026/article/municipalite-de-vevey-trois-candidates-au-second-tour-29434467.html?rts_source=rss_t>
  - 2026-12-01 L'heure de parking gratuite à Fribourg réjouit les commerçants, mais son efficacité reste à prouver <https://www.rts.ch/info/regions/fribourg/2026/article/fribourg-la-1re-heure-de-parking-gratuite-coute-2-millions-29434124.html?rts_source=rss_t>
  - 2026-12-01 Aucun chef d'Etat étranger annoncé pour la cérémonie d'hommage aux victimes de Crans-Montana <https://www.rts.ch/info/regions/valais/2026/article/crans-montana-aucun-chef-d-etat-etranger-pour-l-hommage-29434036.html?rts_source=rss_t>
  - 2026-12-01 Franz Gertsch, le peintre qui a saisi l'esprit de son temps <https://www.rts.ch/info/culture/arts-visuels/2026/article/franz-gertsch-le-peintre-hyperrealiste-a-l-honneur-a-berne-29427286.html?rts_source=rss_t>
  - 2026-12-01 Pierre Maudet sera candidat à sa réélection au Conseil d'Etat genevois en 2028 <https://www.rts.ch/info/regions/geneve/2026/article/pierre-maudet-candidat-au-conseil-d-etat-genevois-en-2028-29434013.html?rts_source=rss_t>
  - 2026-12-01 A Zurich, une couronne de l'Avent XXL fait sensation sur le marché de Noël <https://www.rts.ch/info/regions/autres-cantons/2026/article/marche-de-noel-de-zurich-une-couronne-de-l-avent-xxl-29433354.html?rts_source=rss_t>
  - 2026-11-30 Le Tribunal fédéral interdit à une cave valaisanne d'appeler son mousseux Prosuisseco <https://www.rts.ch/info/regions/valais/2026/article/prosuisseco-la-justice-interdit-le-nom-du-mousseux-valaisan-29433192.html?rts_source=rss_t>
  - … 13 more in work/<run-id>/probe.json
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## nextgov-fcw — Nextgov/FCW (US federal cybersecurity reporting) [standard/active, new, lookback 168 h, rss, rel B]
url https://www.nextgov.com/cybersecurity/ · feed https://www.nextgov.com/rss/cybersecurity/
probe: new, 3 unseen in-window item(s)
  - 2026-12-01 Artex and other AI hacking tools are giving government defenders less time to react <https://www.nextgov.com/cybersecurity/2026/12/artex-and-other-ai-hacking-tools-are-giving-government-defenders-less-time-react/417500/>
  - 2026-12-01 Anthropic research raises questions about security of post-quantum encryption <https://www.nextgov.com/cybersecurity/2026/12/anthropic-research-raises-questions-about-security-post-quantum-encryption/417476/>
  - 2026-11-25 Treasury’s financial crimes bureau takes systems offline after hack <https://www.nextgov.com/cybersecurity/2026/11/treasurys-financial-crimes-bureau-takes-systems-offline-after-hack/417442/>
notes … probed. | 2026-11-21 (2026-11-21T0355Z-intel): S4: `feed https://www.nextgov.com/rss/cybersecurity/ 15` returns dated items and `extract` reads articles; rss_url set and fetch_method switched to rss.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 105 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 25 unseen in-window item(s)
  - 2026-12-02 Kabinett billigt "Gebäudetyp E" - Bauen soll wieder billiger werden <https://www.tagesschau.de/inland/innenpolitik/kabinett-gebaeudetyp-e-100.html>
  - 2026-12-02 Mehrere Tote bei russischem Angriff auf Busbahnhof in Charkiw <https://www.tagesschau.de/ausland/europa/ukraine-tote-busbahnhof-charkiw-100.html>
  - 2026-12-02 Ultras Dynamo - das steckt hinter der Razzia <https://www.tagesschau.de/investigativ/ndr/dynamo-dresden-ultras-razzia-100.html>
  - 2026-12-02 Marktbericht: DAX setzt Erholung fort <https://www.tagesschau.de/wirtschaft/finanzen/marktberichte/marktbericht-dax-nasdaq-nvidia-buffett-100.html>
  - 2026-12-02 EU-Gesetz: Verbot von KI für Nacktbilder tritt in Kraft <https://www.tagesschau.de/ausland/europa/ki-apps-verbot-100.html>
  - 2026-12-02 Wie sich die Länder auf eine AfD-Landesregierung vorbereiten <https://www.tagesschau.de/inland/innenpolitik/innenministerkonferenz-vorbereitung-auf-afd-regierung-100.html>
  - 2026-12-02 USA: John-Wayne-Flughafen nach Rassismusdebatte umbenannt <https://www.tagesschau.de/ausland/amerika/john-wayne-flughafen-umbennung-100.html>
  - 2026-12-02 Bundeskabinett berät über Spritpreisdeckel - wohl Einigung gefunden <https://www.tagesschau.de/inland/innenpolitik/bundeskabinett-spritpreisdeckel-102.html>
  - 2026-12-02 Lösung der Riemannschen Vermutung: Bedroht KI die Mathematik? <https://www.tagesschau.de/wissen/technologie/ki-mathematik-100.html>
  - 2026-12-02 US-Investor Buffett ist tot: Bodenständig - und sehr, sehr reich <https://www.tagesschau.de/wirtschaft/finanzen/buffett-nachruf-100.html>
  - 2026-12-02 Innenminister Dobrindt rechnet nicht mit generellem Böllerverbot <https://www.tagesschau.de/inland/innenpolitik/innenminister-dobrindt-boellerverbot-100.html>
  - 2026-12-02 US-Abgeordnete kritisieren Antworten des Nvidia-Chefs Huang <https://www.tagesschau.de/ausland/amerika/huang-anhoerung-100.html>
  - … 13 more in work/<run-id>/probe.json
notes …uns. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 168 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 25 unseen in-window item(s)
  - 2026-12-02 Krijgt elke asielzoeker met recht op opvang ook een plaats? In theorie wel, maar de praktijk is minder zeker <https://vrtnws.be/p.oLqVb3vO8>
  - 2026-12-02 'Superbelegger' Warren Buffett was inspiratiebron voor Belgische beleggers: "Wachten, wachten en dan toeslaan" <https://vrtnws.be/p.mRJak63Z8>
  - 2026-12-02 John Wayne Airport in Californië verwijdert Hollywoodster uit naam wegens racistische uitspraken <https://vrtnws.be/p.WkjGXY8XR>
  - 2026-12-02 Man (29) dood gevonden in kelder in Gent, zijn vrouw (31) gearresteerd op verdenking van moord <https://vrtnws.be/p.y31aRYK7B>
  - 2026-12-02 Kerstfestival in Dilbeek vraagt toegangsprijs om stijgende organisatiekosten te drukken <https://vrtnws.be/p.ZWKGKA7qW>
  - 2026-12-02 Brugge verhoogt restauratiepremie voor erfgoedwoningen tot 25.000 euro <https://vrtnws.be/p.43pKpNREo>
  - 2026-12-02 Gerechtelijk verleden voor zedenfeiten waar nu nog 4 loodzware cold cases bijkomen: dit weten we over Jean Claude Ledegen (73) <https://vrtnws.be/p.kQOaGQOeO>
  - 2026-12-02 Diepvriezers met haar, bloed en urine: VITO opent vernieuwde biobank met stalen van 11.000 mensen <https://vrtnws.be/p.OvkGXE8Mo>
  - 2026-12-02 Lichaam van vrouw (22) uit Kampenhout gevonden in Herent: ex-vriend (28) gearresteerd op verdenking van moord <https://vrtnws.be/p.LNWGW78kM>
  - 2026-12-02 Restauratie Sint-Michielskerk in Leuven kost 123.000 euro meer door verborgen problemen <https://vrtnws.be/p.APQ9XwDQw>
  - 2026-12-02 CM betaalt vanaf 2027 mee aan je abonnement op Strava en andere sportapps <https://vrtnws.be/p.lObabWMjq>
  - 2026-12-02 Persoon opgepakt in onderzoek naar zware brand in stadhuis van Namen <https://vrtnws.be/p.pAxaJjKm9>
  - … 13 more in work/<run-id>/probe.json
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 153 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss
probe: new, 20 unseen in-window item(s)
  - 2026-12-02 Ebikon LU – Unfall zwischen Lastwagen und Auto <https://polizeiticker.ch/artikel/ebikon-lu-unfall-zwischen-lastwagen-und-auto-296709>
  - 2026-12-02 Oberbipp BE – Frau verletzt Mann mit Stichwaffe <https://polizeiticker.ch/artikel/oberbipp-be-frau-verletzt-mann-mit-stichwaffe-296707>
  - 2026-12-02 Schenkon LU – Unfall auf A2 verursacht <https://polizeiticker.ch/artikel/schenkon-lu-unfall-auf-a2-verursacht-296703>
  - 2026-12-02 St. Erhard LU – Selbstunfall auf A2 fordert einen Verletzten <https://polizeiticker.ch/artikel/st-erhard-lu-selbstunfall-auf-a2-fordert-296701>
  - 2026-12-02 Salmsach TG – Unbekannter überfällt Volg-Laden und flüchtet <https://polizeiticker.ch/artikel/salmsach-tg-unbekannter-ueberfaellt-volg-laden-und-fluechtet-296699>
  - 2026-12-02 Dintikon AG – Überholmanöver endet mit Selbstunfall <https://polizeiticker.ch/artikel/dintikon-ag-ueberholmanoever-endet-mit-selbstunfall-296693>
  - 2026-12-02 Brugg AG – Casinobrücke und Tunnel Rosengarten werden saniert <https://polizeiticker.ch/artikel/brugg-ag-casinobruecke-und-tunnel-rosengarten-werden-saniert-296689>
  - 2026-12-02 Tiefencastel GR – Feuerwehr rettet Frau aus brennendem Haus <https://polizeiticker.ch/artikel/tiefencastel-gr-feuerwehr-rettet-frau-aus-brennendem-haus-296685>
  - 2026-12-02 Schönenwerd SO – Auto kracht bei Unfall gegen Baum <https://polizeiticker.ch/artikel/schoenenwerd-so-auto-kracht-bei-unfall-gegen-baum-296683>
  - 2026-12-02 Kanton Jura – Millionenverlust durch falsche Polizisten <https://polizeiticker.ch/artikel/kanton-jura-millionenverlust-durch-falsche-polizisten-296677>
  - 2026-12-02 Birmenstorf AG – Heftige Frontalkollision mit drei Verletzten <https://polizeiticker.ch/artikel/birmenstorf-ag-heftige-frontalkollision-mit-drei-verletzten-296679>
  - 2026-12-02 Granges-Paccot FR – Taschen- und Trickdiebe begehen 35 Taten <https://polizeiticker.ch/artikel/granges-paccot-fr-taschen-und-trickdiebe-begehen-35-taten-296675>
  - … 8 more in work/<run-id>/probe.json
notes …official text, reliability C. Added as a candidate. | 2026-11-20: relay of every canton's communiques, mostly non-cyber items, so content_scope general-news (readable, dated and current is the check).

## transluce — Transluce (agent-activity research) [standard/candidate, rotation, lookback 168 h, bridge, rel B]
url https://transluce.org/agent-activity
notes …er posts; not a feed, candidate for the next lifecycle review. | 2026-11-24 intel fire (v4.25): AI-oversight lab, not a CTI blog: it publishes rarely and its security-relevant reports (agent activity on urlquery, 2026-09-23) are standalone pages; the site root carries no dated listing. max_staleness_days set to 150; keep as candidate, judge for demotion if it contributes nothing by the next audit.

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, rotation, lookback 168 h, bridge, rel B]
url https://www.cash.ch/news · recipe `url https://www.cash.ch/sitemap-news.xml`
notes …eral news outlet: the news sitemap carries dated titles of which few are security-related, so the health check's relevance test does not apply (`content_scope: general-news`); filter slugs for cyber|hack|datenabfluss|ransomware|erpress as before. | 2026-10-26 (S2): The news sitemap is https://www.cash.ch/sitemap-news.xml (dated items with titles); https://www.cash.ch/sitemaps/news.xml returns 404.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, rotation, lookback 168 h, bridge, rel C]
url https://www.watson.ch/digital
notes … day (the Publica ransom statements of 2026-11-10) and runs its own Swiss cyber analyses; article bodies read cleanly with `extract`, the listing with `url --direct`. Reliability C: wire re-publisher plus own reporting. Candidate: promote to active after 3 contributing runs. | 2026-11-12: promoted to active, cited by published entries from at least three distinct runs (state digest promotion_due).

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, rotation, lookback 153 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen
notes …ontributing runs. | 2026-10-22 (main): content_scope: general-news, since the page is a general government press or audit listing whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope). | 2026-11-20 recipe: `extract` on the listing returns a CSS blob; use `url --direct`, regex href="(/medienmitteilungen/[^"]+)", then `extract` per item (S2).

## dsb-basel-stadt — Kanton Basel-Stadt, Datenschutzbeauftragte (news and binding instructions) [standard/candidate, rotation, lookback 157 h, bridge, rel A]
url https://www.bs.ch/datenschutzbeauftragte
notes …sting the bs-ch-medienmitteilungen record sweeps. Low cadence. FETCH: `url --direct https://www.bs.ch/datenschutzbeauftragte`, regex href="(/news/[^"]+)", then `extract` per item. | 2026-11-26 intel run: source_health read the department page as content with no security vocabulary (a data-protection authority); content_scope general-news so the probe judges readability and recency, not vocabulary.

## oneconsult-ch — OneConsult [standard/active, rotation, lookback 153 h, webfetch, rel B]
url https://www.oneconsult.com/en/blog/ · feed https://www.oneconsult.com/en/feed/
probe: failed — l (not a failure; the fetch continues)
fetch_source: feed unreadable for https://www.oneconsult.com/en/feed/: direct=(upstream HTTP 415 for https://www.oneconsu
notes …retries a feed record whose feed read failed, so the recipe stands. (2026-09-30T0634Z-audit) | 2026-11-24 intel fire (v4.25): the feed answers HTTP 415 and the HTML pages serve the 'One moment, please...' anti-bot reload page to every in-container transport; WebFetch with the outbound-links template reads the blog listing (dates as DD/MM/YYYY, newest 2026-11-12). fetch_method switched to webfetch.

## openssf-policy — OpenSSF Policy [standard/candidate, rotation, lookback 153 h, webfetch, rel C]
url https://openssf.org/policy/
notes …L (posts live under /policy/YYYY/MM/DD/ and /blog/YYYY/MM/DD/). AVOID: Low cadence + policy-not-threat content — only surfaces occasionally as cited-but-not-in-sources; do not expect operational vuln/TTP signal.. | 2026-07-05 admiralty audit: C — original but narrow policy/advocacy content, low operational CTI signal; stays candidate (niche, only surfaces occasionally as cited-but-not-in-sources).

## safeonweb-be — Centre for Cybersecurity Belgium (CCB) — Safe On Web [standard/active, rotation, lookback 153 h, bridge, rel B]
url https://safeonweb.be/en · recipe `url https://safeonweb.be/en`
notes …6T0356Z-intel): the health sweep still classes the page a shell; the whole host answers HTTP 500 on every path and language (/en, /nl, /fr, /en/news, /sitemap.xml via `url --direct`; `extract` and the reader get the same error page), so this is a server-side outage with nothing to repair in the recipe. Kept active, a 5xx never demotes; ccb-belgium carries the same publisher's advisories meanwhile.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, rotation, lookback 129 h, bridge, rel B]
url https://www.cdt.ch/news/ticino
notes …2026-11-21 added as a candidate: Carried the USI Lugano communique and the 2026-11-20 interview with USI's chief operating officer (8,000+ people warned, data classes); cdt.ch reads cleanly with `extract`. Italian; translate. | 2026-11-22 run 2026-11-22T0355Z-intel: content_scope set to general-news: a regional daily whose listing is legitimately mostly non-security.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, rotation, lookback 129 h, bridge, rel C]
url https://onlinereports.ch/
notes …hancellery statements and Basel-Stadt context while baselland.ch answers 403 on every transport (S2, S4). Feed URL not verified. Read with `fetch_source.py extract <URL>`. | 2026-11-28 intel fire (v4.25): source_health flagged needs-content-fix (no security vocabulary on the home page); the outlet is a regional news magazine used for Basel incident context, so content_scope is set to general-news.

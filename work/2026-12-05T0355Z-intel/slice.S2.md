# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (`news-search` in DE/FR/IT)? What changed in the obligations landscape per the standing policy watch in your brief (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 49 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-19

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-03 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 9 unseen in-window item(s)
  - 2026-12-04 Quantensichere Kryptografie: Projekte beschleunigen Umstieg <https://www.heise.de/news/Nach-NSA-Warnung-Zahlreiche-Projekte-beschleunigen-PQC-Migration-erheblich-11549890.html>
  - 2026-12-04 Datenabfluss bei Verivox: Persönliche Daten und IBANs entwendet <https://www.heise.de/news/Cyberangriff-auf-Verivox-Angreifer-erbeuten-auch-Bankverbindungen-11549882.html>
  - 2026-12-04 Zimbra: Kritische Lücke bleibt offen, Nginx-Lücken mit Update geschlossen <https://www.heise.de/news/Zimbra-Update-stopft-Nginx-Sicherheitslecks-laesst-kritische-Luecke-offen-11549549.html>
  - 2026-12-04 Angriffe auf Acronis Backup für cPanel/WHM und Plesk <https://www.heise.de/news/Angriffe-auf-Acronis-Backup-fuer-cPanel-WHM-und-Plesk-11549272.html>
  - 2026-12-04 iOS: Malware für mehrere Monate im App Store <https://www.heise.de/news/iOS-Malware-fuer-mehrere-Monate-im-App-Store-11545987.html>
  - 2026-12-04 Für Custom ROMs: Android 17 QPR2 im AOSP veröffentlicht <https://www.heise.de/news/Fuer-Custom-ROMs-Android-17-QPR2-im-AOSP-veroeffentlicht-11549216.html>
  - 2026-12-04 Nvidia: Ransomware-Gang will Geschäftsgeheimnisse abgezogen haben <https://www.heise.de/news/Ransomware-Bande-behauptet-Datenklau-bei-Nvidia-11548968.html>
  - 2026-12-04 Bankenverband warnt: KI macht Betrüger schneller <https://www.heise.de/news/Bankenverband-warnt-KI-macht-Betrueger-schneller-11548782.html>
  - 2026-12-04 KI-Forschung an Kryptografie: NSA hat OpenAI und Anthropic um Pause gebeten <https://www.heise.de/news/KI-Forschung-an-Kryptografie-NSA-hat-OpenAI-und-Anthropic-um-Pause-gebeten-11548772.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 7 unseen in-window item(s)
  - 2026-12-04 Bund will IT-Standards im Gesundheitswesen <https://www.inside-it.ch/bund-will-it-standards-im-gesundheitswesen-20261204>
  - 2026-12-04 BIT erneuert System für digitale Signaturen <https://www.inside-it.ch/bit-erneuert-system-fuer-digitale-signaturen-20261204>
  - 2026-12-04 Bundesrat definiert Digitalstrategie für 2027 <https://www.inside-it.ch/bundesrat-definiert-digitalstrategie-fuer-2027-20261204>
  - 2026-12-04 Aargau bremst automatische Fahrzeugfahndung <https://www.inside-it.ch/aargau-bremst-automatische-fahrzeugfahndung-20261204>
  - 2026-12-04 Dplan übernimmt Freiburger Net26 <https://www.inside-it.ch/dplan-uebernimmt-freiburger-net26-20261204>
  - 2026-12-04 Linux-Lücke gefährdet Firewalls <https://www.inside-it.ch/linux-luecke-gefaehrdet-firewalls-20261204>
  - 2026-12-04 Roche untersucht möglichen Datenabfluss <https://www.inside-it.ch/roche-untersucht-moeglichen-datenabfluss-20261204>
notes …NEXT_DATA__ JSON. | 2026-11-07 run 2026-11-07T0256Z-intel: article bodies come from `url --direct <article>` (full text in the embedded __NEXT_DATA__ JSON); `extract` cuts the body off at the paywall.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen
notes …026-11-05. | 2026-12-03 (platform review, v4.64): every BACS press release is also an item of the federal news feed (news-admin-ch, author 'Bundesamt für Cybersicherheit BACS', the same newnsb ids as this listing), so the planner's probe of that feed lists a new release with its date. The feed's keyword parameter filters nothing (an empty result for 'Cyber'), so this record keeps its listing read.

## ccn-cert-es — CCN-CERT (Spain) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://www.ccn.cni.es/es/actualidad-ccn · feed https://www.ccn.cni.es/es/actualidad-ccn?format=feed&type=atom
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 Los avances recientes en IA no cambian el riesgo actual, pero refuerzan la necesidad de planificar la transición a criptografía postcuántica <https://www.ccn.cni.es/es/actualidad-ccn/1419-el-ccn-pide-mantener-el-ritmo-de-la-transicion-postcuantica-los-avances-recientes-en-ia-no-cambian-el-riesgo-actual-pero-refuerzan-la-necesidad-de-planifica>
  - 2026-12-04 El Centro Criptológico Nacional incorpora 18 productos cualificados, 70 aprobados y un nuevo servicio al catálogo CPSTIC <https://www.ccn.cni.es/es/actualidad-ccn/1418-el-centro-criptologico-nacional-incorpora-18-productos-cualificados-70-aprobados-y-un-nuevo-servicio-al-catalogo-cpstic>
notes … cadence ~2 in Sept 2026 (AL 08/26 15 Sep, AL 09/26 28 Sep) with other CCN news in between; CERT-only content on the challenged host (technical reports, IA) stays reader-only. (2026-09-29T2134Z-audit)

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 26 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 9 unseen in-window item(s)
  - 2026-12-04 Risolte vulnerabilità in ManageEngine Applications Manager <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-manageengine-applications-manager>
  - 2026-12-04 Rilevata vulnerabilità in XWiki <https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-xwiki>
  - 2026-12-04 Microsoft: rilevato sfruttamento in rete della CVE-2026-139934 <https://www.acn.gov.it/portale/w/microsoft-rilevato-sfruttamento-in-rete-della-cve-2026-139934>
  - 2026-12-04 Risolta vulnerabilità in Grafana <https://www.acn.gov.it/portale/w/risolta-vulnerabilita-in-grafana-2>
  - 2026-12-04 Risolte vulnerabilità in MariaDB Server <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-mariadb-server>
  - 2026-12-04 CODESYS: disponibile PoC per lo sfruttamento della CVE-2026-127148 <https://www.acn.gov.it/portale/w/codesys-disponibile-poc-per-lo-sfruttamento-della-cve-2026-127148>
  - 2026-12-04 Rilevate vulnerabilità in prodotti MongoDB <https://www.acn.gov.it/portale/w/rilevate-vulnerabilita-in-prodotti-mongodb-7>
  - 2026-12-04 Rilevate vulnerabilità in prodotti Progress Telerik <https://www.acn.gov.it/portale/w/rilevate-vulnerabilita-in-prodotti-progress-telerik-3>
  - 2026-12-04 Acronis: rilevato sfruttamento in rete della CVE-2026-87887 <https://www.acn.gov.it/portale/w/acronis-rilevato-sfruttamento-in-rete-della-cve-2026-87887>
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 10 unseen in-window item(s)
  - 2026-12-04 Naolib : les transports nantais victimes d’une fuite de données <https://www.cyberattaque.org/naolib-les-transports-nantais-victimes-dune-fuite-de-donnees/>
  - 2026-12-04 Yazio : une cyberattaque expose le poids et les objectifs alimentaires de ses utilisateurs <https://www.cyberattaque.org/yazio-une-cyberattaque-expose-le-poids-et-les-objectifs-alimentaires-de-ses-utilisateurs/>
  - 2026-12-04 BrixHub : quatre personnes interpellées dans l’enquête sur le lookup de données personnelles volées <https://www.cyberattaque.org/brixhub-quatre-personnes-interpellees-dans-lenquete-sur-le-lookup-de-donnees-personnelles-volees/>
  - 2026-12-04 Opaline Santé : 203 562 professionnels de santé en fuite <https://www.cyberattaque.org/opaline-sante-203-562-professionnels-de-sante-en-fuite/>
  - 2026-12-04 Gironde Numérique : une fuite massive de 1,7 To revendiquée, des fichiers confidentiels diffusés <https://www.cyberattaque.org/gironde-un-pirate-revendique-le-vol-de-17-to-de-donnees-des-documents-administratifs-confidentiels-diffuses/>
  - 2026-12-04 FC Nantes : une fuite de données menace les utilisateurs de son application officielle <https://www.cyberattaque.org/fc-nantes-une-fuite-de-donnees-menace-les-utilisateurs-de-son-application-officielle/>
  - 2026-12-04 Thule : une cyberattaque expose les commandes de ses clients <https://www.cyberattaque.org/thule-une-cyberattaque-expose-les-commandes-de-ses-clients/>
  - 2026-12-04 Toyota France : un hacker menace de diffuser 15 000 enregistrements commerciaux liés à son réseau <https://www.cyberattaque.org/toyota-cyberattaque/>
  - 2026-12-04 PLC2SHELL : une faille critique menace les automates industriels à travers le monde <https://www.cyberattaque.org/plc2shell-faille-codesys-automates-industriels-cve-2026-127148/>
  - 2026-12-04 LovSuit : les conversations intimes de 25 000 utilisateurs dont des mineurs diffusées sur le darkweb <https://www.cyberattaque.org/lovsuit-les-conversations-intimes-de-25-000-utilisateurs-dont-des-mineurs-diffusees-sur-le-darkweb/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-04 Cybercriminalité : 11 coups de filet et sanctions du 4 décembre 2026 (dont FBI) <https://dcod.ch/2026/12/04/cybercriminalite-11-coups-de-filet-et-sanctions-du-4-decembre-2026-dont-fbi/>
  - 2026-12-04 Rumeurs sur le chiffrement : l’IA relance la course post-quantique <https://dcod.ch/2026/12/04/rumeurs-chiffrement-ia-post-quantique/>
  - 2026-12-04 Expresso 4.12 : Le Royaume-Uni interdit les paiements de rançon <https://dcod.ch/2026/12/04/expresso-4-12-le-royaume-uni-interdit-les-paiements-de-rancon/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## ec-digital-strategy-newsroom — European Commission — Shaping Europe's Digital Future [standard/active, new, lookback 59 h, rss, rel A]
url https://digital-strategy.ec.europa.eu/en/news · feed https://digital-strategy.ec.europa.eu/en/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Call for evidence on the Digital Services Act evaluation <https://digital-strategy.ec.europa.eu/en/consultations/call-evidence-digital-services-act-evaluation>
notes …s/source_health.py. | 2026-11-02 intel run (S2): `feed https://digital-strategy.ec.europa.eu/en/rss.xml 15` returns ten dated items; content is general digital policy (DSA, AI Act), nothing to change.

## google-tag — Google Threat Analysis Group (TAG) [standard/active, new, lookback 66 h, rss, rel B]
url https://blog.google/security/ · feed https://blog.google/security/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-03 Keeping HTTPS Connections Safe in Chrome <https://blog.google/security/keeping-https-connections-safe-in-chrome/>
notes … product-security posts (Chrome, Android, the 2026-10-06 ccTLD registry hijack an entry cites), while TAG and Mandiant threat-actor research ships on the GTIG feed. Folding it would drop that content.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 26 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 16 unseen in-window item(s) · the 4 with a security word in the title lead, newest first within each group
  - 2026-12-04 Cyberattaques en série, les systèmes IT sous pression <https://www.lemondeinformatique.fr/cybersecurite-conformite/cyberattaques-en-serie-les-systemes-it-sous-pression>
  - 2026-12-04 NIS 2 : la Bretagne mobilise ses experts cyber pour accompagner 1 700 établissements <https://www.lemondeinformatique.fr/cybersecurite-conformite/nis-2-la-bretagne-mobilise-ses-experts-cyber-pour-accompagner-1-700-etablissements>
  - 2026-12-04 AstraZeneca : des pirates revendiquent le vol de données de plus de 751 000 patients <https://www.lemondeinformatique.fr/cybersecurite-conformite/astrazeneca-des-pirates-revendiquent-le-vol-de-donnees-de-plus-de-751-000-patients>
  - 2026-12-04 Un agent autonome a tenté de pirater Perplexity pour dérober des identifiants cloud <https://www.lemondeinformatique.fr/cybersecurite-conformite/un-agent-autonome-a-tente-de-pirater-perplexity-pour-derober-des-identifiants-cloud>
  - 2026-12-04 IA et cryptographie : l’ANSII appelle à accélérer la transition post-quantique <https://www.lemondeinformatique.fr/cybersecurite-conformite/ia-et-cryptographie-l-anssi-maintient-le-cap-sur-2030>
  - 2026-12-04 Google accélère les échanges vocaux avec Gemini 4 Live et Live Translate <https://www.lemondeinformatique.fr/poste-travail/google-accelere-les-echanges-vocaux-avec-gemini-4-live-et-live-translate>
  - 2026-12-04 La NSA et les géants de la tech alertent sur l'avenir du chiffrement Internet <https://www.lemondeinformatique.fr/cybersecurite-conformite/la-nsa-et-les-geants-de-la-tech-alertent-sur-l-avenir-du-chiffrement-internet>
  - 2026-12-04 Julien Kopp (Deloitte) : « L’ère du tokenmaxxing, c’est fini » <https://www.lemondeinformatique.fr/it-direction/julien-kopp-deloitte-l-ere-du-tokenmaxxing-c-est-fini>
  - 2026-12-04 HPE Hybrid Cloud dépasse son budget trimestriel d'IA en seulement un mois <https://www.lemondeinformatique.fr/infrastructure-cloud/hpe-hybrid-cloud-depasse-son-budget-trimestriel-d-ia-en-seulement-un-mois>
  - 2026-12-04 IA agentique : Salesforce veut garder la main sur les processus métiers <https://www.lemondeinformatique.fr/donnees-ia/ia-agentique-salesforce-veut-garder-la-main-sur-les-processus-metiers>
  - 2026-12-04 Adopt AI : IBM et S3NS renforcent leur partenariat autour du cloud de confiance <https://www.lemondeinformatique.fr/infrastructure-cloud/adopt-ai-ibm-et-s3ns-renforcent-leur-partenariat-autour-du-cloud-de-confiance>
  - 2026-12-04 Bouygues Telecom et Ericsson dopent les débits 5G grâce à l'IA <https://www.lemondeinformatique.fr/infrastructure-cloud/bouygues-telecom-et-ericsson-dopent-les-debits-5g-grace-a-l-ia>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items le-monde-info`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ncsc-ie — NCSC Ireland [standard/active, new, lookback 74 h, rss, rel A]
url https://www.ncsc.gov.ie/news/ · feed https://www.ncsc.gov.ie/news/alerts.rss
probe: new, 2 unseen in-window item(s)
  - 2026-12-04 Critical Vulnerabilities in CODESYS (CVE-2026-127148) <https://www.ncsc.gov.ie/pdfs/2612040292_CVE-2026-127148.pdf>
  - 2026-12-04 Critical Vulnerability in JetBrains: TeamCity (CVE-2026-136858) <https://www.ncsc.gov.ie/pdfs/2612040288_CVE-2026-136858.pdf>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 9 unseen in-window item(s)
  - 2026-12-04 Bundesrat legt die digitalen Fokusthemen für 2027 fest <https://www.netzwoche.ch/news/2026-12-04/bundesrat-legt-die-digitalen-fokusthemen-fuer-2027-fest>
  - 2026-12-04 Dplan übernimmt IT-Bereich von Net26 <https://www.netzwoche.ch/news/2026-12-04/dplan-uebernimmt-it-bereich-von-net26>
  - 2026-12-04 Die Hölle hat jetzt einen Onlineshop <https://www.netzwoche.ch/netzwitzig/2026-12-04/die-hoelle-hat-jetzt-einen-onlineshop>
  - 2026-12-04 OpenAI lanciert Dots in der Schweiz <https://www.netzwoche.ch/news/2026-12-04/openai-lanciert-dots-in-der-schweiz>
  - 2026-12-04 EPFL optimiert mit einem KI-Agenten die Kommunikation in verteilten Systemen <https://www.netzwoche.ch/news/2026-12-04/epfl-optimiert-mit-einem-ki-agenten-die-kommunikation-in-verteilten-systemen>
  - 2026-12-04 BACS stellt neue Hilfsmittel zur Stärkung der Cyberresilienz bereit <https://www.netzwoche.ch/news/2026-12-04/bacs-stellt-neue-hilfsmittel-zur-staerkung-der-cyberresilienz-bereit>
  - 2026-12-04 Hackergruppe droht Roche mit Datenveröffentlichung <https://www.netzwoche.ch/news/2026-12-04/hackergruppe-droht-roche-mit-datenveroeffentlichung>
  - 2026-12-04 Cyberkriminelle schleusen eigene Geräte in Microsoft-Umgebungen ein <https://www.netzwoche.ch/news/2026-12-04/cyberkriminelle-schleusen-eigene-geraete-in-microsoft-umgebungen-ein>
  - 2026-12-04 Amazon lanciert Ergo und bringt Claude in die Rechenzentren seiner Kunden <https://www.netzwoche.ch/news/2026-12-04/amazon-lanciert-ergo-und-bringt-claude-in-die-rechenzentren-seiner-kunden>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-04T15:20Z: read the listing for what the source published between the lookback start and then
  - 2026-12-04 One-third of freelancers lack savings buffer or disability insurance, study finds <https://nltimes.nl/2026/12/04/one-third-freelancers-lack-savings-buffer-disability-insurance-study-finds>
  - 2026-12-04 Dutch defense industry set to more than double in size by 2035, ING says <https://nltimes.nl/2026/12/04/dutch-defense-industry-set-double-size-2035-ing-says>
  - 2026-12-04 Share of mothers in bottom income group falls from 18% to 11% as children age: Study <https://nltimes.nl/2026/12/04/share-mothers-bottom-income-group-falls-18-11-children-age-study>
  - 2026-12-04 36-year-old arrested after arson attacks at Tilburg station and car fires <https://nltimes.nl/2026/12/04/36-year-old-arrested-arson-attacks-tilburg-station-car-fires>
  - 2026-12-04 More than half of Dutch residents now use AI, survey finds <https://nltimes.nl/2026/12/04/half-dutch-residents-now-use-ai-survey-finds>
  - 2026-12-04 Dutch Cup draw sets up possible Ajax-Feyenoord clash and Eindhoven derby <https://nltimes.nl/2026/12/04/dutch-cup-draw-sets-possible-ajax-feyenoord-clash-eindhoven-derby>
  - 2026-12-04 Former footballer Quincy Promes to learn fate in drug and assault cases on December 23 <https://nltimes.nl/2026/12/04/former-footballer-quincy-promes-learn-fate-drug-assault-cases-december-23>
  - 2026-12-04 Dutch PM urges U.S. Congress to reject Match Act; Defending ASML is a “shared interest” <https://nltimes.nl/2026/12/04/dutch-pm-urges-us-congress-reject-match-act-defending-asml-shared-interest>
  - 2026-12-04 District heating costs to rise by nearly 29 percent for Dutch households in 2027 <https://nltimes.nl/2026/12/04/district-heating-costs-rise-nearly-29-percent-dutch-households-2027>
  - 2026-12-04 Dutch court convicts former ISIS security chief for role in Syria, sentenced to 12 years <https://nltimes.nl/2026/12/04/dutch-court-convicts-former-isis-security-chief-role-syria-sentenced-12-years>
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## openssf-policy — OpenSSF Policy [standard/candidate, new, lookback 66 h, rss, rel C]
url https://openssf.org/policy/ · feed https://openssf.org/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Apply Now: OpenSSF Winter – Spring 2027 Mentorship Opportunities <https://openssf.org/blog/2026/12/04/apply-now-openssf-winter-spring-2027-mentorship-opportunities/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.swisscybersecurity.net/ · feed https://www.swisscybersecurity.net/rss.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-04 Die Hölle hat jetzt einen Onlineshop <https://www.swisscybersecurity.net/netzwitzig/2026-12-04/die-hoelle-hat-jetzt-einen-onlineshop>
  - 2026-12-04 BACS stellt neue Hilfsmittel zur Stärkung der Cyberresilienz bereit <https://www.swisscybersecurity.net/news/2026-12-04/bacs-stellt-neue-hilfsmittel-zur-staerkung-der-cyberresilienz-bereit>
  - 2026-12-04 Hackergruppe droht Roche mit Datenveröffentlichung <https://www.swisscybersecurity.net/news/2026-12-04/hackergruppe-droht-roche-mit-datenveroeffentlichung>
  - 2026-12-04 Cyberkriminelle schleusen eigene Geräte in Microsoft-Umgebungen ein <https://www.swisscybersecurity.net/news/2026-12-04/cyberkriminelle-schleusen-eigene-geraete-in-microsoft-umgebungen-ein>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## zataz — ZATAZ.COM [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-04 Cyber actualités ZATAZ de la semaine <https://www.zataz.com/cyber-actualites-zataz-de-la-semaine/>
  - 2026-12-04 Chiffrement post-quantique : pourquoi accélérer ? <https://www.zataz.com/chiffrement-post-quantique-pourquoi-accelerer/>
  - 2026-12-04 Fuite de données : le champagne piraté avant Noël ? <https://www.zataz.com/fuite-de-donnees-le-champagne-pirate-avant-noel/>
  - 2026-12-04 BlackHatSect0r et DXQRTXX : la Belgique et le Canada dans le viseur <https://www.zataz.com/blackhatsect0r-et-dxqrtxx-la-belgique-et-le-canada-dans-le-viseur/>
  - 2026-12-04 L’UE sanctionne NoName057(16) et la Social Design Agency <https://www.zataz.com/lue-sanctionne-noname05716-et-la-social-design-agency/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## anssi-cyber-gouv-actualites — ANSSI (cyber.gouv.fr actualités) [standard/active, new, lookback 26 h, bridge, rel A]
url https://cyber.gouv.fr/actualites/ · recipe `sitemap https://cyber.gouv.fr/sitemap.xml --prefix https://cyber.gouv.fr/actualites/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-04 avis de lanssi sur avancees permises par lia et leur impact sur la cryptographie <https://cyber.gouv.fr/actualites/avis-de-lanssi-sur-avancees-permises-par-lia-et-leur-impact-sur-la-cryptographie/>
notes …re treating it as new. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## cybercrimepolice-ch — cybercrimepolice.ch (Swiss cantonal police warning platform) [standard/candidate, new, lookback 64 h, rss, rel A]
url https://www.cybercrimepolice.ch/de/ · feed https://cybercrimepolice.ch/de/rss-feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Gefälschte Hostpoint-Umfrage führt zu Kreditkarten-Phishing <https://cybercrimepolice.ch/de/faelle/gefaelschte-hostpoint-umfrage-fuehrt-zu-kreditkarten-phishing>
notes …e/rss-feed 12` gives exact pubDates and `extract https://cybercrimepolice.ch/de/faelle` a dated listing; it carried the first police statement on the PK Softech incident, used in the 2026-10-09 entry.

## europol-newsroom — Europol newsroom [standard/active, new, lookback 26 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 2 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging, 1 triaged and dropped by an earlier fire (`--items europol-newsroom` lists them)
  -  English Channel migrant smugglers on shore – 12 arrests across France, Germany, Netherlands and the UK <https://www.europol.europa.eu/media-press/newsroom/news/english-channel-migrant-smugglers-on-shore-12-arrests-across-france-germany-netherlands-uk>
  -  Fake carriers, real losses: organised crime exploits Europe's freight platforms <https://www.europol.europa.eu/media-press/newsroom/news/fake-carriers-real-losses-organised-crime-exploits-europes-freight-platforms>
notes …l --direct <item>` and its datePublished give them. | 2026-11-16 (intel): recipe confirmed. Item dates come from `url --direct <item URL>` (datePublished); the body is in window.SERVER_DATA node.body.

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 6 unseen in-window item(s)
  - 2026-12-04 Anzeige: Microsoft 365 Copilot sicher integrieren und administrieren <https://www.golem.de/news/anzeige-microsoft-365-copilot-sicher-integrieren-und-administrieren-2612-215887.html>
  - 2026-12-04 Cyberangriffe: Britischer KI-Minister schlägt Zweitkonto vor <https://www.golem.de/news/cyberangriffe-britischer-ki-minister-schlaegt-zweitkonto-vor-2612-216031.html>
  - 2026-12-04 Ask Me Anything am 15. Dezember: Wer bestimmt unsere digitale Zukunft? Fragt Markus Beckedahl! <https://www.golem.de/news/ask-me-anything-am-15-dezember-wer-bestimmt-unsere-digitale-zukunft-fragt-markus-beckedahl-2612-215974.html>
  - 2026-12-04 Über IPv6: 21 Jahre alte Linux-Lücke erlaubt Umgehung von Firewall-Regeln <https://www.golem.de/news/ueber-ipv6-21-jahre-alte-linux-luecke-erlaubt-umgehung-von-firewall-regeln-2612-216013.html>
  - 2026-12-04 Seva: BKA zerschlägt Geldwäschedienst mit Milliardenumsatz <https://www.golem.de/news/seva-bka-zerschlaegt-geldwaeschedienst-mit-milliardenumsatz-2612-216001.html>
  - 2026-12-04 Anzeige: KI-Governance: Künstliche Intelligenz kontrolliert einsetzen <https://www.golem.de/news/anzeige-ki-governance-kuenstliche-intelligenz-kontrolliert-einsetzen-2612-215886.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-04 En bref: Roche, Accenture et Foxconn ciblés par des hackers, intrusions chez Avaloq… <https://www.ictjournal.ch/news/2026-12-04/en-bref-roche-accenture-et-foxconn-cibles-par-des-hackers-intrusions-chez-avaloq>
  - 2026-12-04 Agents IA proactifs: les dots de ChatGPT débarquent en Suisse <https://www.ictjournal.ch/news/2026-12-04/agents-ia-proactifs-les-dots-de-chatgpt-debarquent-en-suisse>
  - 2026-12-04 Cyberattaques: l’OFCS propose deux outils d’aide à la préparation <https://www.ictjournal.ch/news/2026-12-04/cyberattaques-lofcs-propose-deux-outils-daide-a-la-preparation>
  - 2026-12-04 Infomaniak augmente les tarifs de son cloud public <https://www.ictjournal.ch/news/2026-12-04/infomaniak-augmente-les-tarifs-de-son-cloud-public>
  - 2026-12-04 Jensen Huang reconnaît l’existence d’un trafic de puces Nvidia vers la Chine <https://www.ictjournal.ch/news/2026-12-04/jensen-huang-reconnait-lexistence-dun-trafic-de-puces-nvidia-vers-la-chine>
notes …. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 3 unseen in-window item(s)
  - 2026-12-04 Was sind KI-Agenten? Was können sie? Und soll ich einem vertrauen? <https://www.nzz.ch/technologie/was-sind-ki-agenten-was-koennen-sie-und-soll-ich-einem-vertrauen-ld.10056257>
  - 2026-12-04 INTERVIEW - KI könnte bald jede Verschlüsselung knacken. Ein Experte erklärt, was die Warnung der Geheimdienste bedeutet <https://www.nzz.ch/wissenschaft/ki-koennte-bald-jede-verschluesselung-knacken-ein-experte-erklaert-was-die-warnung-der-geheimdienste-bedeutet-ld.10082254>
  - 2026-12-04 «Und dann ruft die KI bei meinem Buchhändler an»: ein Selbstversuch mit den KI-Assistenten von Meta und Open AI <https://www.nzz.ch/technologie/und-dann-ruft-die-ki-bei-meinem-buchhaendler-an-ein-selbstversuch-mit-den-ki-assistenten-von-meta-und-open-ai-ld.10060174>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 47 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items srf-news` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-04 Krieg gegen die Ukraine – Ukraine trotzt Angriffen auf Energieinfrastruktur <https://www.srf.ch/news/international/krieg-gegen-die-ukraine-ukraine-trotzt-angriffen-auf-energieinfrastruktur>
  - 2026-12-04 «Arena» zur Bundesratswahl – SVP-Dettling droht SP bei wilder Wahl mit Retourkutsche <https://www.srf.ch/news/schweiz/bundesratswahl/arena-zur-bundesratswahl-svp-dettling-droht-sp-bei-wilder-wahl-mit-retourkutsche>
  - 2026-12-04 Krieg im Nahen Osten – Israel: Bringen Zelte und Winterausrüstung in den Gazastreifen <https://www.srf.ch/news/international/nahost/krieg-im-nahen-osten-israel-bringen-zelte-und-winterausruestung-in-den-gazastreifen>
  - 2026-12-04 Krieg in der Ukraine – Kreml: Putin nimmt nicht an G20-Gipfel in den USA teil <https://www.srf.ch/news/international/ukraine/krieg-in-der-ukraine-kreml-putin-nimmt-nicht-an-g20-gipfel-in-den-usa-teil>
  - … 43 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 35 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-04 Bundesrat will UNO-Konvention gegen Cyberkriminalität unterzeichnen <https://www.admin.ch/de/newnsb/bFYtSUh25rPp>
  - 2026-12-04 Medienmitteilung OSZE-Ministerratskonferenz in Lugano: Armee hat ihren Auftrag erfüllt <https://www.admin.ch/de/newnsb/mFESXTwTaEci>
  - 2026-12-04 Treffen des OSZE-Ministerrats in Lugano: Bilanz und Aussichten zum Schweizer Vorsitz <https://www.admin.ch/de/newnsb/sgpfZSJft6f4>
  - 2026-12-04 In Kriegszeiten die Menschlichkeit bewahren: Ignazio Cassis setzt sich in Jordanien für die bessere Einhaltung des humanitären Völkerrechts ein <https://www.admin.ch/de/newnsb/5A6QUHfvn5cB>
  - 2026-12-04 Carine Simoes zur Stellvertretenden Direktorin des Bundesamtes für Wohnungswesen ernannt <https://www.admin.ch/de/newnsb/A0ZqKffYzARF>
  - 2026-12-04 Asylstrategie 2027: Die drei Staatsebenen ziehen Bilanz – Bundesrat legt Gesetzespaket vor <https://www.admin.ch/de/newnsb/cq2jPNX5-Uyy>
  - 2026-12-04 Jean-Nathanaël Karakash zum neuen Präsidenten der Aufsichtskommission der Arbeitslosenversicherung ernannt <https://www.admin.ch/de/newnsb/S8VcGMVYo9Gi>
  - 2026-12-04 Neue Botschafterinnen und Botschafter <https://www.admin.ch/de/newnsb/hrcIW6TgXXe0>
  - 2026-12-04 Bundesrat wählt Fabrizio Petrillo in den Verwaltungsrat der FINMA <https://www.admin.ch/de/newnsb/OpQ-k-wuhiVs>
  - 2026-12-04 Sichere mobile Kommunikation in Krisenlagen: Bund und Kantone verfolgen Synergien mit militärischer Infrastruktur <https://www.admin.ch/de/newnsb/-MTyv7GzKdG0>
  - 2026-12-04 Das Schweizerische Bundesarchiv neu mit einer Co-Direktion <https://www.admin.ch/de/newnsb/WErN918oCW9D>
  - 2026-12-04 Krankenversicherung: Bundesrat schlägt Anpassungsmechanismus für Mindestfranchise vor <https://www.admin.ch/de/newnsb/W1xCVeRHX8ZR>
  - … 23 more: `python3 tools/plan_sweep.py <run-id> --items news-admin-ch`
notes …e not cyber items, so content_scope is general-news. | 2026-12-02 2026-12-02 (intel run): promoted candidate to active, sources.promotion_due (cited by published entries from at least 3 distinct runs)

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-04 Certificats TLS : Chrome ne fera plus confiance aux autorités de certification en P-256 dès le 15 mars 2027 <https://www.it-connect.fr/chrome-certificats-tls-autorites-certification-p-256/>
  - 2026-12-04 Arke : l’alternative open source à l’Explorateur de Windows <https://www.it-connect.fr/arke-alternative-explorateur-fichiers-windows/>
  - 2026-12-04 Docker Desktop : l’hyperviseur maison Docker VMM passe en version finale sur Windows, Linux et Mac <https://www.it-connect.fr/docker-vmm-hyperviseur-docker-desktop/>
  - 2026-12-04 CVE-2026-139281 : cette faille du noyau Linux vieille de 21 ans permet de contourner le pare-feu en IPv6 <https://www.it-connect.fr/cve-2026-139281-faille-noyau-linux-netfilter-ipv6/>
  - 2026-12-04 PeerTube 9.0 : la plateforme vidéo open source peut désormais s’appuyer sur plusieurs serveurs <https://www.it-connect.fr/peertube-9-0-multi-noeuds-nouveautes/>
  - 2026-12-04 Proxmox Datacenter Manager 1.2 : dossiers, actions groupées, consoles… Découvrez les nouveautés ! <https://www.it-connect.fr/proxmox-datacenter-manager-1-2-nouveautes/>
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 8 unseen in-window item(s)
  - 2026-12-04 Douze ans de prison et placement thérapeutique pour l'"agresseur de Grindr" à Genève <https://www.rts.ch/info/regions/geneve/2026/article/geneve-12-ans-de-prison-pour-l-agresseur-de-grindr-29437979.html?rts_source=rss_t>
  - 2026-12-04 Le gouvernement vaudois saisit le Tribunal fédéral pour supprimer l'aide aux Ukrainiens sans permis S <https://www.rts.ch/info/regions/vaud/2026/article/vaud-saisit-le-tf-pour-supprimer-l-aide-aux-ukrainiens-sans-permis-s-29437845.html?rts_source=rss_t>
  - 2026-12-04 Le chantier souterrain de la gare Cornavin à Genève finalement décalé à 2031 <https://www.rts.ch/info/regions/geneve/2026/article/gare-cornavin-a-geneve-le-chantier-souterrain-decale-a-2031-29437822.html?rts_source=rss_t>
  - 2026-12-04 Une étude mesure les retombées économiques positives des gros événements vaudois <https://www.rts.ch/info/regions/vaud/2026/article/vaud-110-millions-de-retombees-pour-les-9-grands-festivals-29437770.html?rts_source=rss_t>
  - 2026-12-04 Le responsable de la Tour de Moron acquitté à Bienne dans le procès sur l'écroulement des escaliers <https://www.rts.ch/info/regions/berne/2026/article/tour-de-moron-le-responsable-acquitte-apres-l-effondrement-29437780.html?rts_source=rss_t>
  - 2026-12-04 La destruction de la gare historique de Morges au profit d'un immeuble divise <https://www.rts.ch/info/regions/vaud/2026/article/gare-de-morges-la-demolition-du-batiment-historique-divise-29437648.html?rts_source=rss_t>
  - 2026-12-04 Le tunnel de Riedberg, nouveau tronçon sur l'autoroute A9, ouvrira en décembre 2027 <https://www.rts.ch/info/regions/valais/2026/article/autoroute-a9-le-tunnel-de-riedberg-ouvrira-en-decembre-2027-29437468.html?rts_source=rss_t>
  - 2026-12-04 Quatre survivants de Crans-Montana racontent l'invisible combat de leur reconstruction <https://www.rts.ch/info/regions/valais/2026/article/incendie-de-montana-quatre-survivants-racontent-leur-reconstruction-29437006.html?rts_source=rss_t>
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## nextgov-fcw — Nextgov/FCW (US federal cybersecurity reporting) [standard/active, new, lookback 57 h, rss, rel B]
url https://www.nextgov.com/cybersecurity/ · feed https://www.nextgov.com/rss/cybersecurity/
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 FBI cyber chief wants companies to prepare now for quantum-resistant encryption <https://www.nextgov.com/cybersecurity/2026/12/fbi-cyber-chief-wants-companies-prepare-now-quantum-resistant-encryption/417575/>
notes … probed. | 2026-11-21 (2026-11-21T0355Z-intel): S4: `feed https://www.nextgov.com/rss/cybersecurity/ 15` returns dated items and `extract` reads articles; rss_url set and fetch_method switched to rss.

## edoeb-ch-press — EDOEB / FDPIC (Swiss Federal Data Protection and Information Commissioner), press releases [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.edoeb.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.edoeb.admin.ch/sitemap/de.xml`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  botschaft zur verbesserung des polizeilichen informationsaustauschs edoeb kritisiert abweichungen von der alternativen konkordatsloesung der kantone <https://www.edoeb.admin.ch/de/botschaft-zur-verbesserung-des-polizeilichen-informationsaustauschs-edoeb-kritisiert-abweichungen-von-der-alternativen-konkordatsloesung-der-kantone>
notes …p carries no dates, so the probe compares its pages with the last fire's read and lists the pages added since (slug titles, take each page's date from the page). The first read only records the pages.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 36 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items tagesschau` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-04 Spionage-Affäre um Nvidia-Chef:Trump geht auf Distanz zu Huang <https://www.tagesschau.de/ausland/amerika/trump-nvidia-huang-100.html>
  - 2026-12-05 US-Kampfflugzeug bei Straße von Hormus abgestürzt <https://www.tagesschau.de/ausland/asien/us-kampfflugzeug-hormus-100.html>
  - 2026-12-05 Kuba: Flugzeug wirft kritische Flugblätter über Havanna ab <https://www.tagesschau.de/ausland/amerika/kuba-flugblaetter-100.html>
  - 2026-12-05 Zweifel an Russlands Informationen nach Vorfall in Atomforschungsanlage <https://www.tagesschau.de/ausland/asien/russland-sarow-zwischenfall-100.html>
  - … 32 more: `python3 tools/plan_sweep.py <run-id> --items tagesschau`
notes …uns. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## cert-agid — CERT-AGID (Italian public-administration CERT) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://cert-agid.gov.it/news/ · feed https://cert-agid.gov.it/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Sintesi riepilogativa delle campagne malevole nella settimana del 28 Novembre – 4 Dicembre <https://cert-agid.gov.it/news/sintesi-riepilogativa-delle-campagne-malevole-nella-settimana-del-28-novembre-4-dicembre/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 4 unseen in-window item(s)
  - 2026-12-04 Kryptografie schützt unsere Daten – doch jetzt fordert KI sie heraus <https://www.watson.ch/wissen/digital/205252342-ki-koennte-unsere-geheimcodes-knacken-so-wollen-experten-das-verhindern>
  - 2026-12-04 Das waren im November die beliebtesten E-Autos der Schweiz – Rang 1 überrascht <https://www.watson.ch/schweiz/digital/399575996-das-sind-die-beliebtesten-e-autos-der-schweiz-rang-1-ueberrascht>
  - 2026-12-04 Jetzt geht es schnell: E-Autos verkaufen sich besser als Benzin-Autos in der EU <https://www.watson.ch/digital/auto/852190023-e-autos-verkaufen-sich-erstmals-besser-als-benzin-autos>
  - 2026-12-04 Musks zweifelhafte Prognose: Teslas sollen 2027 überall autonom fahren können <https://www.watson.ch/digital/strasse/366902833-musks-zweifelhafte-prognose-teslas-sollen-2027-ueberall-autonom-fahren>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss · recipe `sitemap https://polizeiticker.ch/news-sitemap.xml`
probe: new, 31 unseen in-window item(s)
  - 2026-12-04 Chur GR – Töfffahrer bei Kollision mit Lieferwagen verletzt <https://polizeiticker.ch/artikel/chur-gr-toefffahrer-bei-kollision-mit-lieferwagen-verletzt-296965>
  - 2026-12-04 Tessin – Geschwindigkeitskontrollen vom 7. bis 13. Dezember <https://polizeiticker.ch/artikel/tessin-geschwindigkeitskontrollen-vom-7-bis-13-dezember-296961>
  - 2026-12-04 Biel BE – Mutmasslicher Täter nach Raubversuch angehalten <https://polizeiticker.ch/artikel/biel-be-mutmasslicher-taeter-nach-raubversuch-angehalten-296955>
  - 2026-12-04 Zürich ZH – Vier Personen nach Wohnungseinbruch verhaftet <https://polizeiticker.ch/artikel/zuerich-zh-vier-personen-nach-wohnungseinbruch-verhaftet-296951>
  - 2026-12-04 Lugano TI – Positive Bilanz zur OSZE-Ministerkonferenz <https://polizeiticker.ch/artikel/lugano-ti-positive-bilanz-zur-osze-ministerkonferenz-296949>
  - 2026-12-04 Frauenfeld TG – Militärstrasse wegen Kranarbeiten gesperrt <https://polizeiticker.ch/artikel/frauenfeld-tg-militaerstrasse-wegen-kranarbeiten-gesperrt-296945>
  - 2026-12-04 Kriminelle stehlen Waren mit neuen Betrugsmaschen <https://polizeiticker.ch/artikel/kriminelle-stehlen-waren-mit-neuen-betrugsmaschen-296943>
  - 2026-12-04 Triesen FL – Einbruch in Wohnhaus <https://polizeiticker.ch/artikel/triesen-fl-einbruch-in-wohnhaus-296937>
  - 2026-12-04 Triesen FL – Ungesicherte Ladung bei Verkehrskontrolle entdeckt <https://polizeiticker.ch/artikel/triesen-fl-ungesicherte-ladung-bei-verkehrskontrolle-entdeckt-296931>
  - 2026-12-04 Neuchâtel – Ausschreitungen nach Fussballspiel <https://polizeiticker.ch/artikel/neuchatel-ausschreitungen-nach-fussballspiel-296925>
  - 2026-12-04 Schweiz – Neue Steuerregeln für Millionengewinne geplant <https://polizeiticker.ch/artikel/schweiz-neue-steuerregeln-fuer-millionengewinne-geplant-296919>
  - 2026-12-04 Flughafen Zürich – Eine Tonne Marihuana sichergestellt <https://polizeiticker.ch/artikel/flughafen-zuerich-eine-tonne-marihuana-sichergestellt-296917>
  - … 19 more: `python3 tools/plan_sweep.py <run-id> --items polizeiticker-ch`
notes …nd current is the check). | 2026-12-03 probe and health read the news sitemap (two days, about 50 dated and titled items): the feed holds 20 items, about twelve hours, so every probe came back partial

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-04 Elisabeth Schneider-Schneiter: «Europa ist in Basel keine Ideologie, sondern gelebter Alltag» <https://onlinereports.ch/a/europa-debatte-interview-mit-elisabeth-schneider-schneiter>
  - 2026-12-04 Wie viel Hallenbad kann sich Muttenz noch leisten? <https://onlinereports.ch/a/finanzkrise-wie-viel-hallenbad-kann-sich-muttenz-noch-leisten>
  - 2026-12-04 «Weil wir einen Seich gemacht hatten, und sie uns aber eine Chance gegeben wurde.» <https://onlinereports.ch/a/gelesen-gedacht-bz-vom-4-dezember-in-einem-interview-mit-vetter>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-press — BSI (Bundesamt fuer Sicherheit in der Informationstechnik) Pressemitteilungen [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/pressemitteilungen_node.html · feed https://www.bsi.bund.de/SiteGlobals/Functions/RSSFeed/RSSNewsfeed/RSSNewsfeed_Presse_Veranstaltungen.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Ein Jahr NIS-2-Umsetzung: Meilenstein auf dem Weg zur resilienten Cybernation Deutschland <https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261204_NIS2_resiliente-Cybernation.html>
notes …which extract reads cleanly. | 2026-12-03 (platform review): the BSI press and events feed carries every press release with its date, so the probe reads it. Most releases are consumer awareness items.

## finma-news — FINMA (Swiss Financial Market Supervisory Authority) news [standard/candidate, new, lookback 57 h, rss, rel A]
url https://www.finma.ch/de/news/ · feed https://www.finma.ch/de/rss/news/
probe: new, 1 unseen in-window item(s)
  - 2026-12-04 Bundesrat wählt neues Mitglied in den FINMA-Verwaltungsrat <https://www.finma.ch/de/news/2026/12/20261204-mm-wechsel-vr/>
notes …ance-sector incident, outsourcing and cyber-risk statements that cantonal banks and public-sector ICT chains inherit; most items are not cyber, so S2 triages titles only (S4 proposal, 2026-12-02 run).

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 54 h, rss, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …6-12-02 (2026-12-02T2329Z-intel, S2): extract and url --direct reset the connection and the jina pool answered 402; WebFetch of the feed URL returns the newest 10 items. | 2026-12-03 fetch_method webfetch → rss: the feed and its article pages read directly from the container (feed 3 items dated 2026-11-18/19, extract trafilatura-direct on the newest article). The 2026-12-03 HTTP 400 was transient.

## lab52 — Lab52 (S2 Grupo) [standard/active, rotation, lookback 61 h, rss, rel B]
url https://lab52.io/blog/ · feed https://lab52.io/blog/feed/
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: HTTP 422 — generate a n)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch. | 2026-12-03 (platform-review-k7x2): direct reads reset the connection from the container (they worked on 2026-12-02), and the reader's keys are nearly spent. When feed and extract both fail, read the listing with WebFetch (cti-research rung 4).

## vd-ch-press-releases — Etat de Vaud (communiqués de presse) [standard/candidate, rotation, lookback 62 h, bridge, rel A]
url https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud
notes …tes/communiques-de-presse-de-letat-de-vaud/detail/communique/<slug> hrefs, and `extract <detail URL>` returns the release with 'Publié le <date>'. No feed found. Candidate: promote after three contributing runs. | 2026-11-01: a cantonal press-release listing is legitimately mostly non-security, so content_scope is general-news (the health check found no security vocabulary on the landing teasers).

## vd-grand-conseil — Etat de Vaud, Grand Conseil (session agendas) [standard/candidate, rotation, lookback 61 h, bridge, rel A]
url https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/seance-gc/1033714
notes … cyber, DGNSI and incident vocabulary. Candidate: promote to active after 3 contributing runs. | 2026-11-16 (intel): `extract` of the sessions list drops hrefs; use `url --direct` and match the detail-seance links. | 2026-11-23 run (2026-11-23T0355Z-intel): the record URL is the 2026-11-03 session; `url --direct https://www.vd.ch/gc/seances-du-grand-conseil` lists detail-seance links newest first.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, rotation, lookback 53 h, bridge, rel C]
url https://www.20min.ch
notes …wiss wastewater-plant intrusion account; extract reads articles, news-search lines carry no URL even with --resolve, so discover through the news sitemap https://www.20min.ch/sitemaps/de/news.xml (url read, --grep on a keyword). | 2026-12-04 (2026-12-04T0355Z-intel): promoted candidate to active, cited by published entries from 6 distinct runs (latest 2026-10-13T0256Z-intel; sources.promotion_due)

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 49 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `--max-chars 100000 url --direct https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
notes …export sitemap the recipe uses, newest first with lastmod stamps, and content_scope is general-news because most releases are not cyber items. Grep the release slugs for cyber, hacker, daten or angriff before extracting any. | 2026-12-02 2026-12-02 (2026-12-02T2329Z-intel, S2): the export sitemap is 4.8 MB with every row twice; never print it, parse loc and lastmod with python and sort by lastmod.

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 49 h, bridge, rel A]
url https://www.ots.at/ · recipe `extract https://www.ots.at/presseaussendung/OTS_20260930_OTS0034/wien-datensicherheit-hat-hohen-stellenwert-sicherheitsluecke-umgehend-geschlossen`
notes … newest releases (about 3 h), so a 168 h lookback sweep is impossible through it. | 2026-11-03 (S2): the feed holds only about 3 h of releases, so a 145 h lookback is impossible, and the sampled content is party-political press releases; consider retiring. | 2026-11-25 intel fire (v4.25): the feed holds only hours to about 1.5 days, so a 146 to 168 h lookback cannot be swept; retirement candidate.

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, rotation, lookback 49 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen
notes …ontributing runs. | 2026-10-22 (main): content_scope: general-news, since the page is a general government press or audit listing whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope). | 2026-11-20 recipe: `extract` on the listing returns a CSS blob; use `url --direct`, regex href="(/medienmitteilungen/[^"]+)", then `extract` per item (S2).

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, rotation, lookback 49 h, bridge, rel B]
url https://www.cash.ch/news · recipe `url https://www.cash.ch/sitemap-news.xml`
notes …eral news outlet: the news sitemap carries dated titles of which few are security-related, so the health check's relevance test does not apply (`content_scope: general-news`); filter slugs for cyber|hack|datenabfluss|ransomware|erpress as before. | 2026-10-26 (S2): The news sitemap is https://www.cash.ch/sitemap-news.xml (dated items with titles); https://www.cash.ch/sitemaps/news.xml returns 404.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, rotation, lookback 49 h, bridge, rel B]
url https://www.cdt.ch/news/ticino
notes …2026-11-21 added as a candidate: Carried the USI Lugano communique and the 2026-11-20 interview with USI's chief operating officer (8,000+ people warned, data classes); cdt.ch reads cleanly with `extract`. Italian; translate. | 2026-11-22 run 2026-11-22T0355Z-intel: content_scope set to general-news: a regional daily whose listing is legitimately mostly non-security.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press is in `slice.S4.md` § Home-country press sweep: read it for public-body, authority and policy stories before your own `news-search`, and claim a story before you drill it.

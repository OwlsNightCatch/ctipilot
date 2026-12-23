# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, as your slice's authority and regional press records report them? The planner's home-country press sweep closing `slice.S4.md` is S4's alone (v4.146: on 2026-12-19 both agents drilled the same three stories from it): leave its headlines to S4, use `news-search` in DE/FR/IT only for a named lead or a term your own records raise, and claim a story before you drill it. What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 42 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 14 unseen in-window item(s) · the 7 with a security word in the title lead, newest first within each group
  - 2026-12-22 Afterbuy nach Cyberangriff: Neustart im Weihnachtsgeschäft <https://www.heise.de/news/Afterbuy-nach-Cyberangriff-Neustart-im-Weihnachtsgeschaeft-11569823.html>
  - 2026-12-22 OpenAI: GPT-6.2 Cyber findet und schließt Lücken auch ohne Quellcode <https://www.heise.de/news/OpenAI-GPT-6-2-Cyber-findet-und-schliesst-Luecken-auch-ohne-Quellcode-11569329.html>
  - 2026-12-22 Govee: Schwachstellen erlaubten Übernahme von 14,8 Millionen Nutzerkonten <https://www.heise.de/news/Govee-Schwachstellen-erlaubten-Uebernahme-von-14-8-Millionen-Nutzerkonten-11569273.html>
  - 2026-12-22 iOS 27.3.1, macOS 27.3.1 & weitere Updates verfügbar: Apple warnt vor Exploit <https://www.heise.de/news/Apple-gibt-iOS-27-3-1-und-weitere-Updates-raus-Patch-fuer-ausgenutzte-Luecke-11568892.html>
  - 2026-12-22 Samba: Passworthashes durch kritische Lücke abgreifbar <https://www.heise.de/news/Samba-Passworthashes-durch-kritische-Luecke-abgreifbar-11569004.html> [covered? samba → 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure (publisher not cited, dated after its last update)]
  - 2026-12-22 Ivanti stoppt IT-Service-Management-Cloud nach Cybervorfall <https://www.heise.de/news/Ivanti-stoppt-IT-Service-Management-Cloud-nach-Cybervorfall-11568976.html>
  - 2026-12-22 Wegen KI-Angriffen: Signal Iduna macht es vor – Systeme abgeschaltet <https://www.heise.de/news/Schutz-vor-Cyberangriffen-Unnoetige-Systeme-aus-Signal-Iduna-machts-vor-11568962.html>
  - 2026-12-22 Doxxing fast aller Journalisten Frankreichs, zurück bis 1945 <https://www.heise.de/news/Doxxing-fast-aller-Journalisten-Frankreichs-zurueck-bis-1945-11570119.html>
  - 2026-12-22 Digitale Brieftasche: BSI gibt grünes Licht für d-you – allerdings mit Auflagen <https://www.heise.de/news/Digitale-Brieftasche-BSI-gibt-gruenes-Licht-fuer-d-you-allerdings-mit-Auflagen-11569793.html>
  - 2026-12-22 Vorratsdatenspeicherung: Datenschützer kritisieren Bundestagsbeschluss scharf <https://www.heise.de/news/Vorratsdatenspeicherung-Datenschuetzer-kritisieren-Bundestagsbeschluss-scharf-11569667.html>
  - 2026-12-22 KI im Endpoint-Management: „Die Gegenseite hat die Tools, sie ist flexibel“ <https://www.heise.de/hintergrund/KI-im-Endpoint-Management-Die-Gegenseite-hat-die-Tools-sie-ist-flexibel-11568630.html>
  - 2026-12-22 Sicherheitsupdates: Angreifer können 2FA bei Nextcloud Server umgehen <https://www.heise.de/news/Sicherheitsupdates-Angreifer-koennen-2FA-bei-Nextcloud-Server-umgehen-11569054.html>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items heise-sec`
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Parldigi direkt: Ein Jahr im Zeichen von digitaler Souveränität und Open Source <https://www.inside-it.ch/parldigi-direkt-ein-jahr-im-zeichen-von-digitaler-souveraenitaet-und-open-source-20261221>
notes …-12-18 platform review: `extract <article>` returns the full article (v4.144 appends the __NEXT_DATA__ text the paywall view cuts). Do not use `url --direct`: it prints thousands of characters of CSS.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26w51 de <https://www.bacs.admin.ch/de/26w51-de>
notes …le bacs.admin.ch German sitemap (about 980 pages) also holds the warning pages of ncsc-ch-incidents, so a new page lists under both records. Press releases are on news.admin.ch (newnsb) and not in it.

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26w51 de <https://www.bacs.admin.ch/de/26w51-de>
notes …nce (slug titles, take each page's date from the page). The first read only records the pages. The same sitemap as ncsc-ch-focus (a new page lists under both): warnings live at /de/warnung-<topic>-de.

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.bacs.admin.ch/de/medienmitteilungen --prefix https://www.bacs.admin.ch/de/nsb?id=`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## ccn-cert-es — CCN-CERT (Spain) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://www.ccn.cni.es/es/actualidad-ccn · feed https://www.ccn.cni.es/es/actualidad-ccn?format=feed&type=atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Ya está disponible el vídeo de la inauguración de las XX Jornadas STIC, con la intervención del senador chileno Kenneth Pugh: “la soberanía digital no se pierde en una batalla, se pierde en una serie  <https://www.ccn.cni.es/es/actualidad-ccn/1431-ya-esta-disponible-el-video-de-la-inauguracion-de-las-xx-jornadas-stic>
notes … cadence ~2 in Sept 2026 (AL 08/26 15 Sep, AL 09/26 28 Sep) with other CCN news in between; CERT-only content on the challenged host (technical reports, IA) stays reader-only. (2026-09-29T2134Z-audit)

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 26 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 7 unseen in-window item(s)
  - 2026-12-22 Risolta vulnerabilità in XWiki <https://www.acn.gov.it/portale/w/risolta-vulnerabilita-in-xwiki>
  - 2026-12-22 Risolte vulnerabilità in TeamViewer <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-teamviewer> [covered? teamviewer → 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution (publisher not cited, dated after its last update)]
  - 2026-12-22 Risolta vulnerabilità in Samba <https://www.acn.gov.it/portale/w/risolta-vulnerabilita-in-samba> [covered? samba → 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure (publisher not cited, dated after its last update)]
  - 2026-12-22 Rilevate vulnerabilità in prodotti Trend Micro <https://www.acn.gov.it/portale/w/rilevate-vulnerabilita-in-prodotti-trend-micro>
  - 2026-12-22 Axios: disponibili PoC per lo sfruttamento di 4 vulnerabilità <https://www.acn.gov.it/portale/w/axios-disponibili-poc-per-lo-sfruttamento-di-4-vulnerabilita>
  - 2026-12-22 Apple: rilevato sfruttamento attivo della CVE-2026-145459 <https://www.acn.gov.it/portale/w/apple-rilevato-sfruttamento-attivo-della-cve-2026-145459> [covered? CVE-2026-145459 → 2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup (publisher not cited, dated after its last update)]
  - 2026-12-22 Risolte vulnerabilità in prodotti Ubiquiti <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-ubiquiti-2>
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 26 h, webfetch, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 11 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items cyberattaque-org` lists them)
  - 2026-12-22 Cyberattaque chez Enemat : les données fiscales des bénéficiaires de primes énergie exposées <https://www.cyberattaque.org/cyberattaque-chez-enemat-les-donnees-fiscales-des-beneficiaires-de-primes-energie-exposees/>
  - 2026-12-22 Screwfix alerte ses clients après une cyberattaque : les historiques de commandes exposés <https://www.cyberattaque.org/screwfix-alerte-ses-clients-apres-une-cyberattaque-les-historiques-de-commandes-exposes/>
  - 2026-12-22 Isoskèle, filiale de La Poste, visée par une cyberattaque : 500 Go de données revendiqués <https://www.cyberattaque.org/isoskele-filiale-de-la-poste-visee-par-une-cyberattaque-500-go-de-donnees-revendiques/>
  - 2026-12-22 Le W3C piraté : une faille critique dans le validateur HTML expose les coulisses du Web <https://www.cyberattaque.org/le-w3c-pirate-une-faille-critique-dans-le-validateur-html-expose-les-coulisses-du-web/>
  - 2026-12-22 Une cyberattaque chez Cegid perturbe les services bancaires des entreprises <https://www.cyberattaque.org/une-cyberattaque-chez-cegid-perturbe-les-services-bancaires-des-entreprises/>
  - 2026-12-22 Clarens Automobiles : premier distributeur Stellantis en France victime d’une cyberattaque <https://www.cyberattaque.org/clarens-automobiles-premier-distributeur-stellantis-en-france-victime-dune-cyberattaque/>
  - 2026-12-22 Télépéage : une cyberattaque cible les données bancaires des clients de Fulli <https://www.cyberattaque.org/telepeage-une-cyberattaque-cible-les-donnees-bancaires-des-clients-de-fulli/>
  - 2026-12-22 WordPress : Polylang, leader des extensions multilingues victime d’une cyberattaque <https://www.cyberattaque.org/wordpress-polylang-leader-des-extensions-multilingues-victime-dune-cyberattaque/>
  - 2026-12-22 Cyberattaque chez Interhome : les données de réservation des vacanciers en fuite <https://www.cyberattaque.org/cyberattaque-chez-interhome-les-donnees-de-reservation-des-vacanciers-en-fuite/>
  - 2026-12-22 Renault : les plaques d’immatriculation de ses clients exposées après une cyberattaque <https://www.cyberattaque.org/renault-les-plaques-dimmatriculation-de-ses-clients-exposees-apres-une-cyberattaque/>
  - 2026-12-22 Google Gemini exposait les titres des conversations privées de ses utilisateurs <https://www.cyberattaque.org/google-gemini-exposait-les-titres-des-conversations-privees-de-ses-utilisateurs/>
notes … of 2026-12-12 and 2026-12-13, French incident news, current and on topic. | 2026-12-18 2026-12-18: WebFetch of the feed works (10 items of 2026-12-17); in-container transports reset, recipe unchanged

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-22 GPT-6.3 Astra a-t-il des super-pouvoirs d’analyse des vidéos ? <https://dcod.ch/2026/12/22/gpt-6-3-astra-documents-dechiquetes-pin/>
  - 2026-12-22 La police frappe Akira, avec un rôle clé de la Suisse <https://dcod.ch/2026/12/22/akira-operation-suisse-serveurs-saisis/>
  - 2026-12-22 La justice suisse accuse deux membres présumés de 8Base <https://dcod.ch/2026/12/22/8base-phobos-mise-accusation-suisse/>
  - 2026-12-22 Cyberattaques : 12 piratages d’ampleur du 22 décembre 2026 (dont Corée du Nord) <https://dcod.ch/2026/12/22/cyberattaques-22-decembre-2026/>
  - 2026-12-22 Expresso 22.12 : Une fuite expose des données KYC Coinbase <https://dcod.ch/2026/12/22/expresso-22-decembre-2026/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## kudelski-security — Kudelski Security Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://kudelskisecurity.com/research-blog · recipe `sitemap https://kudelskisecurity.com/sitemap.xml --prefix https://kudelskisecurity.com/research/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-22 cisco secure firewall asa and ftd vpn web server heap overflow leading to unauthenticated rce <https://kudelskisecurity.com/research/cisco-secure-firewall-asa-and-ftd-vpn-web-server-heap-overflow-leading-to-unauthenticated-rce>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 26 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 16 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-22 Cyberattaques agentiques : les entreprises invitées à se préparer à une déconnexion d'Internet <https://www.lemondeinformatique.fr/cybersecurite-conformite/cyberattaques-agentiques-les-entreprises-invitees-a-se-preparer-a-une-deconnexion-d-internet>
  - 2026-12-22 OpenAI lance GPT-6.2 Cyber <https://www.lemondeinformatique.fr/donnees-ia/openai-lance-gpt-6-2-cyber>
  - 2026-12-22 CyberStrikeAI, le framework IA qui accélère les opérations des cybercriminels <https://www.lemondeinformatique.fr/cybersecurite-conformite/cyberstrikeai-le-framework-ia-qui-accelere-les-operations-des-cybercriminels>
  - 2026-12-22 ASML maintient sa montée en puissance industrielle malgré les restrictions américaines sur la Chine <https://www.lemondeinformatique.fr/infrastructure-cloud/asml-maintient-sa-montee-en-puissance-industrielle-malgre-les-restrictions-americaines-sur-la-chine>
  - 2026-12-22 Intel obtient des engagements d'achat de puces IA auprès des géants chinois <https://www.lemondeinformatique.fr/donnees-ia/intel-obtient-des-engagements-d-achat-de-puces-ia-aupres-des-geants-chinois>
  - 2026-12-22 Pasqal va déployer un ordinateur quantique de 140 qubits au Vietnam <https://www.lemondeinformatique.fr/donnees-ia/pasqal-va-deployer-un-ordinateur-quantique-de-140-qubits-au-vietnam>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items le-monde-info`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-22T14:30Z: read the listing for what the source published between the lookback start and then
  - 2026-12-22 Dutch police to prioritize safety over enforcing fireworks ban on New Year's Eve <https://nltimes.nl/2026/12/22/dutch-police-prioritize-safety-enforcing-fireworks-ban-new-years-eve>
  - 2026-12-22 Police renew hunt for Bulgarian man convicted over fatal robbery of German in 2022 <https://nltimes.nl/2026/12/22/police-renew-hunt-bulgarian-man-convicted-fatal-robbery-german-2022>
  - 2026-12-22 Dutch firefighters warn high-rise buildings lack adequate fire safety measures <https://nltimes.nl/2026/12/22/dutch-firefighters-warn-high-rise-buildings-lack-adequate-fire-safety-measures>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## safeonweb-be — Centre for Cybersecurity Belgium (CCB) — Safe On Web [standard/active, new, lookback 26 h, bridge, rel B]
url https://safeonweb.be/en · feed https://safeonweb.be/en/rss · recipe `url https://safeonweb.be/en`
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Toys connected to the internet? Don’t forget about security <https://safeonweb.be/en/news/toys-connected-internet-dont-forget-about-security>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-30). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sekoia — Sekoia.io blog [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sekoia.com/blog · feed https://www.sekoia.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Humans in the Loop, Agents on the Wire: AI in Cyber Operations <https://www.sekoia.com/blog/humans-in-the-loop-agents-on-the-wire-state-of-ai-in-cyber-operations>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 9 unseen in-window item(s)
  - 2026-12-22 D-you: BSI sorgt sich um Sicherheit der digitalen Brieftasche <https://www.golem.de/news/d-you-bsi-sorgt-sich-um-sicherheit-der-digitalen-brieftasche-2612-216680.html>
  - 2026-12-22 Bundesregierung: Jahrelanger Streit um Facebook-Fanseiten beigelegt <https://www.golem.de/news/bundesregierung-jahrelanger-streit-um-facebook-fanseiten-beigelegt-2612-216674.html>
  - 2026-12-22 Sicherheitsvorfall beim Bewertungsdienst: Caseking-Kundendaten bei Dienstleister Yotpo entwendet <https://www.golem.de/news/sicherheitsvorfall-beim-bewertungsdienst-caseking-kundendaten-bei-dienstleister-yotpo-entwendet-2612-216662.html>
  - 2026-12-22 Großbritannien: Mehr Cyberangriffe denn je, aber weniger Ransomware <https://www.golem.de/news/grossbritannien-mehr-cyberangriffe-denn-je-aber-weniger-ransomware-2612-216656.html>
  - 2026-12-22 Authentifizierung: Lücke in Nextcloud Server erlaubt Umgehung der 2FA <https://www.golem.de/news/authentifizierung-luecke-in-nextcloud-server-erlaubt-umgehung-der-2fa-2612-216646.html>
  - 2026-12-22 Limitierungen für Entwickler: Anthropic zieht die Leiter hinter sich hoch <https://www.golem.de/news/limitierungen-fuer-entwickler-anthropic-zieht-die-leiter-hinter-sich-hoch-2612-216621.html>
  - 2026-12-22 Apple warnt: Aktiv ausgenutzte iOS-Lücke gefährdet iPhones <https://www.golem.de/news/apple-warnt-aktiv-ausgenutzte-ios-luecke-gefaehrdet-iphones-2612-216633.html>
  - 2026-12-22 Meta: KI-Agenten machen jetzt untereinander Termine aus <https://www.golem.de/news/meta-ki-agenten-machen-jetzt-untereinander-termine-aus-2612-216632.html>
  - 2026-12-22 Anzeige: KI-Governance im Unternehmen aufbauen und Risiken bewerten <https://www.golem.de/news/anzeige-ki-governance-im-unternehmen-aufbauen-und-risiken-bewerten-2612-216424.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Gestohlene Personendaten, geknackte Verschlüsselung, unsicheres Internet: Ständig hören wir von Cyberattacken. Wie kommt es zu all diesen Vorfällen? <https://www.nzz.ch/technologie/cyberangriffe-5-wege-wie-ki-vorfaelle-beguenstigt-ld.10098672>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 48 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-22 Cyberangriffe und Datenlecks – Datenleck bei Ikea betrifft 723'000 Kunden in der Schweiz <https://www.srf.ch/news/wirtschaft/cyberangriffe-und-datenlecks-datenleck-bei-ikea-betrifft-723-000-kunden-in-der-schweiz>
  - 2026-12-23 Schauspieler und Regisseur – Clint Eastwood ist im Alter von 96 Jahren verstorben <https://www.srf.ch/news/schauspieler-und-regisseur-clint-eastwood-ist-im-alter-von-96-jahren-verstorben>
  - 2026-12-23 Krieg im Nahen Osten – US-Präsident Trump hat Gadi Eisenkot empfangen <https://www.srf.ch/news/international/nahost/krieg-im-nahen-osten-us-praesident-trump-hat-gadi-eisenkot-empfangen>
  - 2026-12-23 Krieg in der Ukraine – Mark Rutte: «Was die Ukraine braucht, ist dauerhafter Frieden» <https://www.srf.ch/news/international/ukraine/krieg-in-der-ukraine-mark-rutte-was-die-ukraine-braucht-ist-dauerhafter-frieden>
  - … 44 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 8 unseen in-window item(s)
  - 2026-12-22 Schlüsselübergabe im WBF – Marco Chiesa setzt auf Kontinuität und Stabilität <https://www.admin.ch/de/newnsb/qkT-jyJwdsaX>
  - 2026-12-22 Ukraine: Die Schweiz sichert Gaslieferungen für den Winter mit Garantie ab <https://www.admin.ch/de/newnsb/YyFw7kgv6NQ2>
  - 2026-12-22 Webauftritte der Bundesverwaltung: neue Funktionalitäten und aufgefrischtes Layout <https://www.admin.ch/de/newnsb/WChBI3uJKDQM>
  - 2026-12-22 Prüfung der Governance über das internationale Genf <https://www.admin.ch/de/newnsb/Scf6lMeeE9q3>
  - 2026-12-22 Bundesanwaltschaft klagt drei Personen wegen Geldautomaten-Sprengungen in der Ostschweiz an <https://www.admin.ch/de/newnsb/v2DUrFkZ8SZs>
  - 2026-12-22 Privatunternehmen in der Schweiz investierten 2025 erstmals mehr als 19 Milliarden Franken in F+E <https://www.admin.ch/de/newnsb/MING1L-lmCt9>
  - 2026-12-22 Roland A. Müller folgt auf Kurt Gfeller als Arbeitgebervertreter in der OAK BV <https://www.admin.ch/de/newnsb/X4l6Yev6NYOI>
  - 2026-12-22 Bodengestützte Luftverteidigung kleinerer Reichweite: armasuisse unterzeichnet Vertrag für acht Feuereinheiten Skyranger-35 <https://www.admin.ch/de/newnsb/G5VFTJHvxrBx>
notes …6-12-18 2026-12-18: listing page renders titles only; the release id is in the raw HTML (url subcommand), href /de/newnsb/<id>, then extract https://www.admin.ch/de/newnsb/<id> reads the release whole

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 12 unseen in-window item(s)
  - 2026-12-22 Proxmox VE : un simple accès à la console suffit pour prendre le contrôle de l’hyperviseur (CVE-2026-157312) <https://www.it-connect.fr/proxmox-ve-cve-2026-157312-console-acces-root/>
  - 2026-12-22 CCIJP : les adresses, photos et pseudos de journalistes dérobés lors d’une cyberattaque <https://www.it-connect.fr/ccijp-cyberattaque-fuite-donnees-journalistes/>
  - 2026-12-22 Test VZMORE iX9 Max : un mini PC Intel Core Ultra 9 par une marque prometteuse <https://www.it-connect.fr/test-vzmore-ix9-max/>
  - 2026-12-22 WhatsApp : Meta commence à déployer le chiffrement post-quantique pour vos messages <https://www.it-connect.fr/whatsapp-chiffrement-post-quantique/>
  - 2026-12-22 Licence Microsoft 365 Copilot : ce qui est inclus et ce qui est facturé en Copilot Credits <https://www.it-connect.fr/licence-microsoft-365-copilot-credits/>
  - 2026-12-22 OpenWrt : cette faille vieille de 13 ans permet de prendre le contrôle d’un routeur sans mot de passe <https://www.it-connect.fr/faille-openwrt-uhttpd-acces-root/>
  - 2026-12-22 Offres de Noël chez GoDeal24 : Office 2024 Standard à 20.99€ et Windows 11 Pro à 12.25€ <https://www.it-connect.fr/bon-plan-des-promos-sur-les-licences-office-2021-windows-10-et-windows-11/>
  - 2026-12-22 iOS 27.3.1 : Apple corrige une faille zero-day dans l’outil de sauvegarde de l’iPhone (CVE-2026-145459) <https://www.it-connect.fr/ios-27-3-1-faille-zero-day-cve-2026-145459/> [covered? CVE-2026-145459 → 2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup (publisher not cited, dated after its last update)]
  - 2026-12-22 Swaks : le couteau suisse pour tester un serveur SMTP en ligne de commande <https://www.it-connect.fr/swaks-tester-serveur-smtp/>
  - 2026-12-22 Komodo 2.4 passe au post-quantique : où en sont Portainer, Arcane et Dockhand ? <https://www.it-connect.fr/komodo-2-4-post-quantique-portainer-arcane-dockhand/>
  - 2026-12-22 Dirty Wrap (CVE-2026-145930) : cette faille Linux donne un accès root en une seconde <https://www.it-connect.fr/dirty-wrap-cve-2026-145930-faille-linux-root/> [covered? CVE-2026-145930 → 2026-12-17/dirty-wrap-cve-2026-145930-linux-ktls-page-cache-write-gives (publisher not cited, dated after its last update)]
  - 2026-12-22 GPT-6.3 Astra a aidé un étudiant à reconstituer les papiers broyés d’Epstein <https://www.it-connect.fr/gpt-6-3-astra-documents-broyeur-reconstitues/>
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 11 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-22 La panne informatique est résolue aux Hôpitaux universitaires de Genève <https://www.rts.ch/info/regions/geneve/2026/article/hug-la-panne-informatique-est-en-grande-partie-resolue-29456341.html?rts_source=rss_t>
  - 2026-12-22 La Corée du Nord menace de prendre le Japon pour cible à cause de son arsenal militaire <https://www.rts.ch/info/regions/berne/2026/article/coree-du-nord-pyongyang-menace-de-prendre-le-japon-pour-cible-29457300.html?rts_source=rss_t>
  - 2026-12-22 Beat Rieder ne briguera pas de nouveau mandat au Conseil des Etats en 2027 <https://www.rts.ch/info/regions/valais/2026/article/conseil-des-etats-beat-rieder-ne-se-representera-pas-en-2027-29457255.html?rts_source=rss_t>
  - 2026-12-22 Le PS vaudois veut exclure son député Sébastien Pedroli, condamné par la justice <https://www.rts.ch/info/regions/vaud/2026/article/ps-vaud-le-parti-veut-exclure-son-depute-sebastien-pedroli-29457162.html?rts_source=rss_t>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 Acht Schweizer Erfindungen und Durchbrüche, die 2026 herausragten <https://www.swissinfo.ch/ger/spitzenforschung/acht-schweizer-erfindungen-und-durchbr%c3%bcche-die-2026-herausragten/92547533?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## nextgov-fcw — Nextgov/FCW (US federal cybersecurity reporting) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.nextgov.com/cybersecurity/ · feed https://www.nextgov.com/rss/cybersecurity/
probe: new, 1 unseen in-window item(s)
  - 2026-12-22 FBI failed to track some searches of Americans’ data under contentious surveillance program, court says <https://www.nextgov.com/cybersecurity/2026/12/fbi-failed-track-some-searches-americans-data-under-contentious-surveillance-program-court-says/417967/>
notes … probed. | 2026-11-21 (2026-11-21T0355Z-intel): S4: `feed https://www.nextgov.com/rss/cybersecurity/ 15` returns dated items and `extract` reads articles; rss_url set and fetch_method switched to rss.

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 104 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-22 Axpo-Cyberangriff betrifft Daten von Mitarbeitenden und von polnischen Kunden <https://www.cash.ch/news/axpo-cyberangriff-betrifft-daten-von-mitarbeitenden-und-von-polnischen-kunden-994578> [covered? axpo cyberangriff → 2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms (publisher not cited, dated after its last update)]
  - 2026-12-22 Datenleck bei Ikea betrifft 723'000 Kunden in der Schweiz <https://www.cash.ch/news/datenleck-bei-ikea-betrifft-723000-kunden-in-der-schweiz-994540>
  - 2026-12-22 Vaudoise Versicherungen von Datendiebstahl betroffen <https://www.cash.ch/news/top-news/vaudoise-versicherungen-von-datendiebstahl-betroffen-994526>
  - 2026-12-22 Ballistische Raketen tauchen Kiew in Finsternis <https://www.cash.ch/news/ballistische-raketen-tauchen-kiew-in-finsternis-994583>
  - 2026-12-22 Migros schliesst sich europäischer Einkaufsallianz Everest an <https://www.cash.ch/news/migros-schliesst-sich-europaischer-einkaufsallianz-everest-an-994582>
  - 2026-12-22 Aktien New York Schluss: Erschwerte US-Chipexporte belasten Techwerte <https://www.cash.ch/news/aktien-new-york-schluss-erschwerte-us-chipexporte-belasten-techwerte-994581>
  - … 98 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen · recipe `sitemap https://www.bs.ch/medienmitteilungen --prefix https://www.bs.ch/medienmitteilungen/`
probe: new, 4 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Festnahme nach Einbruch Staatsanwaltschaft Am Dienstag, 22. Dezember 2026, circa 02.30 Uhr, ist es zu einem Einbruch in ein Restaurant an der Bachlettenstrasse gekommen. Die Kantonspolizei Basel-Stadt <https://www.bs.ch/medienmitteilungen/2026-festnahme-nach-einbruch-3>
  -  Festnahme nach Einbruch Staatsanwaltschaft Am Dienstag, 22. Dezember 2026, circa 02.40 Uhr, ist es zu einem Einbruchdiebstahl in ein Lebensmittelgeschäft an der Unteren Rebgasse gekommen. Die Kantonsp <https://www.bs.ch/medienmitteilungen/2026-festnahme-nach-einbruch-2>
  -  Kanton Basel-Stadt schränkt über die Festtage den Zugriff auf Online-Dienste aus dem Ausland ein Regierungsrat Der Kanton Basel-Stadt schränkt den Zugriff auf seine öffentlichen Online-Dienste und IT- <https://www.bs.ch/medienmitteilungen/2026-kanton-basel-stadt-schraenkt-ueber-die-festtage-den-zugriff-auf-online-dienste-aus-dem-ausland-ein>
  -  Masern: 73 Personen in beiden Basel in Quarantäne Gesundheitsdepartement Die Gesundheitsbehörden geben ein Update zu den Masernfällen. Bisher gibt es keine neuen Fälle. Da es jedoch bis zu drei Wochen <https://www.bs.ch/medienmitteilungen/gd/2026-masern-73-personen-beiden-basel-quarantaene>
notes …ct` per item (S2). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the listing's release links read as an undated sitemap (24 items).

## vd-ch-press-releases — Etat de Vaud (communiqués de presse) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud · recipe `sitemap https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud --prefix https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Le Gouvernement assure la continuité des prestations de l’Etat sur la base du budget 2026 <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/le-gouvernement-assure-la-continuite-des-prestations-de-letat-sur-la-base-du-budget-2026>
  -  Publication de la liste des districts en situation de pénurie de logements vacants <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/publication-de-la-liste-des-districts-en-situation-de-penurie-de-logements-vacants-1>
notes …e landing teasers). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the communiqués listing read as an undated sitemap (10 per page).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Cybersicherheit Brandenburg will Kommunen besser vor Hackerangriffen schützen <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-hackerangriffe-cybersicherheit-programm-kommunen.html>
  -  Infrastrukturministerium Brandenburg hat mehr Geld als im Vorjahr für Städtebau bereit gestellt <https://www.rbb24.de/politik/beitrag/2026/12/staedtebau-infrastruktur-brandenburg-crumbach.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## enisa-cnw — ENISA CSIRTs Network advisory collection (github.com/enisaeu/CNW) [standard/active, new, lookback 26 h, bridge, rel A]
url https://github.com/enisaeu/CNW/blob/main/advisories/2026/CNW-2026-05_retail-incidents.md · feed https://github.com/enisaeu/CNW/commits/main/advisories.atom · recipe `url --direct https://api.github.com/repos/enisaeu/CNW/commits?path=advisories/2026&per_page=3`
probe: new, 8 unseen in-window item(s)
  - 2026-12-22 Update CNW-2026-06_java4shell.md <https://github.com/enisaeu/CNW/commit/fb4eb5f803f720714a7af306dfa96b6f46c9ad9d>
  - 2026-12-22 Update CNW-2026-04_php.md <https://github.com/enisaeu/CNW/commit/085dbdd77391843ce4d065ce0de3b2ffbc2d0cc7>
  - 2026-12-22 Update CNW-2026-02_Fortibleed.md <https://github.com/enisaeu/CNW/commit/2166650af25b745e511940fb96b46426733e8fe5>
  - 2026-12-22 Update CNW-2026-01_Cisco-Catalyst-SD-WAN.md <https://github.com/enisaeu/CNW/commit/39530c8749467e988d5a9d1ec5d37a722003a5d5>
  - 2026-12-22 Update CNW-20XX-XX-template.md <https://github.com/enisaeu/CNW/commit/84053aebfe17afa0e940c56d04b654fb123fa13d>
  - 2026-12-22 Update CNW-2026-07_nemesiis.md <https://github.com/enisaeu/CNW/commit/1beca974a162533a3f73f8c7a364b479699c5c0f> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
  - 2026-12-22 Update CNW-2026-03_Citrix.md <https://github.com/enisaeu/CNW/commit/f4d72d0b8527d4c1c59706c614f284db179670f2>
  - 2026-12-22 Update CNW-2026-08_AI-frameworks.md <https://github.com/enisaeu/CNW/commit/099a3d6d27d21f20001a8f68433c8ac0cfc436e5>
notes …h to the empty jina reader pool and reported needs-content-fix. | 2026-12-03 (platform review): GitHub's commit Atom feed scoped to the advisories path dates every advisory change. The probe reads it.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 Betrüger verschicken Krypto-Mails über Newsletter-Dienst der SP <https://www.watson.ch/schweiz/digital/551654114-betrueger-verschicken-krypto-mails-ueber-newsletter-dienst-der-sp>
  - 2026-12-22 USA gehen bei KI-Chips auf Konfrontationskurs mit China und der EU <https://www.watson.ch/wirtschaft/digital/510178013-us-kongress-beschliesst-beschraenkungen-fuer-ki-chips-nach-china>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss · recipe `sitemap https://polizeiticker.ch/news-sitemap.xml`
probe: new, 27 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-22 Cyberkriminalität in der Schweiz – wie KI Betrug verändert <https://polizeiticker.ch/artikel/cyberkriminalitaet-in-der-schweiz-wie-ki-betrug-veraendert-298443>
  - 2026-12-22 Gondiswil BE – 65-Jähriger stirbt bei Arbeitsunfall auf Bauernhof <https://polizeiticker.ch/artikel/gondiswil-be-65-jaehriger-stirbt-bei-arbeitsunfall-auf-bauernhof-298525>
  - 2026-12-22 Berg TG – 74-jähriger Lenker verursacht Unfall auf Gegenfahrbahn <https://polizeiticker.ch/artikel/berg-tg-74-jaehriger-lenker-verursacht-unfall-auf-gegenfahrbahn-298521>
  - 2026-12-22 Pinienkerne von Rapunzel wegen Salmonellen zurückgerufen <https://polizeiticker.ch/artikel/pinienkerne-von-rapunzel-wegen-salmonellen-zurueckgerufen-298519>
  - … 23 more: `python3 tools/plan_sweep.py <run-id> --items polizeiticker-ch`
notes …2-06 category news added: a relay of every canton's communiques, so the planner's press rules (security headlines first, three others, quiet past 15 with none) apply to it like the other general press

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 5 unseen in-window item(s)
  - 2026-12-22 36-Jähriger nach Einbruch in Basler Restaurant festgenommen <https://onlinereports.ch/a/36-jaehriger-nach-einbruch-in-basler-restaurant-festgenommen>
  - 2026-12-22 Polizei nimmt 45-Jährigen fest <https://onlinereports.ch/a/einbruch-in-basler-lebensmittelgeschaeft-polizei-nimmt-45-jaehrigen-fest>
  - 2026-12-22 Beide Basel und Uni schränken Online-Zugriffe ein <https://onlinereports.ch/a/basel-stadt-schraenkt-online-zugriffe-aus-dem-ausland-ein>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items onlinereports-ch`
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 10 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Società Ormai soltanto un ticinese su due si professa cattolico <https://www.cdt.ch/news/ticino/ormai-soltanto-un-ticinese-su-due-si-professa-cattolico-447897>
  -  Politica Dopo la candidatura agli Stati, la rabbia e l'amarezza di Piccaluga <https://www.cdt.ch/news/ticino/dopo-la-candidatura-agli-stati-la-rabbia-e-lamarezza-di-piccaluga-447894>
  -  Incidente Tenero, auto si ribalta dopo aver centrato una colonnina SOS <https://www.cdt.ch/news/ticino/tenero-auto-si-ribalta-dopo-aver-centrato-una-colonnina-sos-447873>
  -  Casinò Kursaal Locarno, Stefano Lappe è il nuovo presidente <https://www.cdt.ch/news/ticino/kursaal-locarno-stefano-lappe-e-il-nuovo-presidente-447869>
  -  Primo gennaio Lugano dà il benvenuto al 2027 insieme alla popolazione <https://www.cdt.ch/news/ticino/lugano-da-il-benvenuto-al-2027-insieme-alla-popolazione-447866>
  -  Ticino Perde il controllo dell'auto e finisce nel giardino di una casa a Stabio <https://www.cdt.ch/news/ticino/perde-il-controllo-dellauto-e-finisce-nel-giardino-di-una-casa-a-stabio-447863>
  -  Truffa del falso nipote La curiosa storia dietro l’arresto di tre truffatori <https://www.cdt.ch/news/ticino/la-curiosa-storia-dietro-larresto-di-tre-truffatori-447830>
  -  Territorio Quel giorno del 1966 in cui il Ticino scoprì l’autostrada <https://www.cdt.ch/news/ticino/quel-giorno-del-1966-in-cui-il-ticino-scopri-lautostrada-447823>
  -  L'intervista «Mezzo secolo dopo siamo tornati all’inizio» <https://www.cdt.ch/news/ticino/mezzo-secolo-dopo-siamo-tornati-allinizio-447824>
  -  Lugano Contributi di centralità: «Non si può fare solo teoria» <https://www.cdt.ch/news/ticino/contributi-di-centralita-non-si-puo-fare-solo-teoria-447826>
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 29 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: failed — upstream HTTP 473
notes …18 platform review: kept. HTTP 473 on 2026-12-18 after a good read on 2026-12-17, a transient refusal, so the record stays a candidate. | 2026-12-20 S2 on the 12-20 fire: ag.ch answers HTTP 473 on every transport, the canton's own status for unavailability, and its notice says its applications are unavailable over the holidays. Not a fetch defect: re-probe from 2027-01-05 before changing anything.

## asd-acsc-alerts — ASD's Australian Cyber Security Centre (cyber.gov.au), alerts and advisories [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.cyber.gov.au/alerts-and-advisories · recipe `extract https://www.cyber.gov.au/alerts-and-advisories`
notes … the Australian government-sector incidents of this fire (Tasmania, Attorney-General's Department) had no vector, so nothing published from it yet. | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-10-09T0255Z-intel; sources.promotion_due)

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 26 h, rss, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …change 8 times; the intermittent in-container TLS drop recorded since 2026-10-31, a transport block that never demotes; no recipe change. | 2026-12-15 2026-12-15 (2026-12-15T0355Z-intel): the daily sweep flagged the feed unreachable (TCP reset on the in-container transport, the intermittent drop recorded since 2026-10-31); an immediate --only re-probe answered, so no demotion and no recipe change.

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

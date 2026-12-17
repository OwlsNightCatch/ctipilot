# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (the planner's press sweep closing `slice.S4.md` first, then `news-search` in DE/FR/IT for a named lead or a term it lacks)? What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 54 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-07 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 12 unseen in-window item(s)
  - 2026-12-16 Deutschlands Innenminister möchten IT-Sicherheitsforscher nicht mehr einsperren <https://www.heise.de/news/Hackerparagraph-Innenminister-wollen-Straffreiheit-fuer-IT-Sicherheitsforscher-11563738.html>
  - 2026-12-16 Verbreitung und Risiken von ECC mit 256 Bit <https://www.heise.de/news/Verbreitung-und-Risiken-von-ECC-mit-256-Bit-11556180.html>
  - 2026-12-16 Code-Diebstahl per Webcam: KI-Modell löst Diskussionen aus <https://www.heise.de/news/KI-soll-iPhone-Code-allein-aus-Tippbewegungen-erraten-11563561.html>
  - 2026-12-16 Datenabfluss bei Abrechnungsdienstleister im Gesundheitswesen <https://www.heise.de/news/Datenabfluss-bei-Abrechnungsdienstleister-im-Gesundheitswesen-11560623.html>
  - 2026-12-16 Sicherheitsexperte knackt Kopierschutz mit KI-Hilfe: HDCP 2.x entschlüsselt <https://www.heise.de/news/Sicherheitsexperte-knackt-Kopierschutz-mit-KI-Hilfe-HDCP-2-x-entschluesselt-11563248.html>
  - 2026-12-16 Oracle verteilt 305 Softwareflicken am Dezember-Patchday <https://www.heise.de/news/Oracle-Patchday-305-Sicherheitspatches-fuer-diverse-Programme-11562920.html>
  - 2026-12-16 N-central: Schadcode-Attacken auf verwaltete Windows-PCs möglich <https://www.heise.de/news/N-central-Schadcode-Attacken-auf-verwaltete-Windows-PCs-moeglich-11562934.html>
  - 2026-12-16 BSI zeigt Hinweis auf Schadsoftware auf betroffenen Geräten <https://www.heise.de/news/BSI-zeigt-Hinweis-auf-Schadsoftware-auf-betroffenen-Geraeten-11562778.html>
  - 2026-12-16 Australien: Leere Regale in Woolworths-Filialen, Onlineshopping gestoppt <https://www.heise.de/news/Woolworths-Cyberangriffe-leeren-die-Regale-in-australischen-Supermaerkten-11562748.html>
  - 2026-12-16 Monitoring-Software Nagios XI: Angreifer können auf Passworthashes zugreifen <https://www.heise.de/news/Monitoring-Software-Nagios-XI-Angreifer-koennen-auf-Passworthashes-zugreifen-11562631.html>
  - 2026-12-16 „NemesIIS“: Wurm verbreitet sich auf anfälligen IIS-Servern <https://www.heise.de/news/NemesIIS-Wurm-befaellt-anfaellige-IIS-Server-11562528.html>
  - 2026-12-16 Angriffe auf Lücken in OnlyOffice, NetScaler und vCenter <https://www.heise.de/news/Angriffe-auf-Luecken-in-OnlyOffice-NetScaler-und-vCenter-11562407.html> [covered? onlyoffice → 2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated (publisher not cited, dated after its last update); netscaler → 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical (publisher not cited, dated after its last update)]
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 10 unseen in-window item(s)
  - 2026-12-16 Gästedaten von Schweizer Hotels gestohlen <https://www.inside-it.ch/gaestedaten-von-schweizer-hotels-gestohlen-20261216>
  - 2026-12-16 Autonome Kleinbusse kurven 2027 durchs Furttal <https://www.inside-it.ch/autonome-kleinbusse-kurven-2027-durchs-furttal-20261216>
  - 2026-12-16 Centiel erhält Millionenauftrag für KI-Rechenzentrum <https://www.inside-it.ch/centiel-erhaelt-millionenauftrag-fuer-ki-rechenzentrum-20261216>
  - 2026-12-16 "Internet-Initiative" bei der Bundeskanzlei eingereicht <https://www.inside-it.ch/internet-initiative-bei-der-bundeskanzlei-eingereicht-20261216>
  - 2026-12-16 Digitalplattform bewährt sich in Truppenübung <https://www.inside-it.ch/digitalplattform-bewaehrt-sich-in-truppenuebung-20261216>
  - 2026-12-16 IT-Branche legt bei Firmengründungen deutlich zu <https://www.inside-it.ch/it-branche-legt-bei-firmengruendungen-deutlich-zu-20261216>
  - 2026-12-16 Cyberangriff trifft Galliker <https://www.inside-it.ch/cyberangriff-trifft-galliker-20261216>
  - 2026-12-16 Titlisbahnen melden Cyberangriff <https://www.inside-it.ch/titlisbahnen-melden-cyberangriff-20261216>
  - 2026-12-16 Hilfswerk Terre des hommes erleidet Datenabfluss <https://www.inside-it.ch/hilfswerk-terre-des-hommes-erleidet-datenabfluss-20261216>
  - 2026-12-16 Zürcher Gemeinderat will keine sensiblen Daten in M365 <https://www.inside-it.ch/zuercher-gemeinderat-will-keine-sensiblen-daten-in-m365-20261216>
notes …NEXT_DATA__ JSON. | 2026-11-07 run 2026-11-07T0256Z-intel: article bodies come from `url --direct <article>` (full text in the embedded __NEXT_DATA__ JSON); `extract` cuts the body off at the paywall.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26 ki agenten 2 de <https://www.bacs.admin.ch/de/26-ki-agenten-2-de>
notes …le bacs.admin.ch German sitemap (about 980 pages) also holds the warning pages of ncsc-ch-incidents, so a new page lists under both records. Press releases are on news.admin.ch (newnsb) and not in it.

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26 ki agenten 2 de <https://www.bacs.admin.ch/de/26-ki-agenten-2-de>
notes …nce (slug titles, take each page's date from the page). The first read only records the pages. The same sitemap as ncsc-ch-focus (a new page lists under both): warnings live at /de/warnung-<topic>-de.

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.bacs.admin.ch/de/medienmitteilungen --prefix https://www.bacs.admin.ch/de/nsb?id=`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## ccn-cert-es — CCN-CERT (Spain) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://www.ccn.cni.es/es/actualidad-ccn · feed https://www.ccn.cni.es/es/actualidad-ccn?format=feed&type=atom
probe: new, 2 unseen in-window item(s)
  - 2026-12-16 CCN-CERT AV 07/26 Actualización de seguridad para Oracle Database Server <https://www.ccn.cni.es/es/actualidad-ccn/1427-ccn-cert-av-07-26-actualizacion-de-seguridad-para-oracle-database-server>
  - 2026-12-16 Actualizada la taxonomía de referencia para productos y servicios de seguridad TIC <https://www.ccn.cni.es/es/actualidad-ccn/1426-actualizada-la-taxonomia-de-referencia-para-productos-y-servicios-de-seguridad-tic>
notes … cadence ~2 in Sept 2026 (AL 08/26 15 Sep, AL 09/26 28 Sep) with other CCN news in between; CERT-only content on the challenged host (technical reports, IA) stays reader-only. (2026-09-29T2134Z-audit)

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 26 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 7 unseen in-window item(s)
  - 2026-12-16 Risolte vulnerabilità in Apache Tomcat <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-apache-tomcat-1>
  - 2026-12-16 Risolta vulnerabilità in Mozilla Firefox <https://www.acn.gov.it/portale/w/risolta-vulnerabilita-in-mozilla-firefox-1>
  - 2026-12-16 Risolte vulnerabilità in prodotti Symfony <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-symfony>
  - 2026-12-16 Critical Patch Update di Oracle <https://www.acn.gov.it/portale/w/critical-patch-update-di-oracle-13>
  - 2026-12-16 Risolte vulnerabilità in Google Chrome <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-google-chrome-90>
  - 2026-12-16 Risolta vulnerabilità in prodotti Check Point <https://www.acn.gov.it/portale/w/risolta-vulnerabilita-in-prodotti-check-point-1>
  - 2026-12-16 Risolta vulnerabilità in N-central <https://www.acn.gov.it/portale/w/risolta-vulnerabilita-in-n-central>
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-16 Comment se protéger contre ARTEX et les attaques autonomes <https://dcod.ch/2026/12/16/se-proteger-contre-artex-attaques-autonomes/>
  - 2026-12-16 L’Europe prépare l’euro numérique et les portefeuilles UE <https://dcod.ch/2026/12/16/euro-numerique-portefeuilles-ue/>
  - 2026-12-16 IA et cybersécurité : 12 actualités clés du 16 décembre 2026 (dont Kimi K3.1 Pro) <https://dcod.ch/2026/12/16/ia-et-cybersecurite-16-decembre-2026/>
  - 2026-12-16 Expresso du 16 décembre : Des pirates détournent l’updater SerDia <https://dcod.ch/2026/12/16/expresso-16-decembre-2026/> [covered? serdia → 2026-12-15/deutz-serdia-updater-supply-chain-delivered-credential (publisher not cited, dated after its last update)]
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## ec-digital-strategy-newsroom — European Commission — Shaping Europe's Digital Future [standard/active, new, lookback 26 h, rss, rel A]
url https://digital-strategy.ec.europa.eu/en/news · feed https://digital-strategy.ec.europa.eu/en/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-16 AliExpress outlines corrective measures to terminate breaches of the Digital Services Act <https://digital-strategy.ec.europa.eu/en/news/aliexpress-outlines-corrective-measures-terminate-breaches-digital-services-act>
  - 2026-12-16 Guidelines on trusted flaggers under the Digital Services Act <https://digital-strategy.ec.europa.eu/en/library/guidelines-trusted-flaggers-under-digital-services-act>
notes …s/source_health.py. | 2026-11-02 intel run (S2): `feed https://digital-strategy.ec.europa.eu/en/rss.xml 15` returns ten dated items; content is general digital policy (DSA, AI Act), nothing to change.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 26 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 18 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-16 Oracle corrige une faille critique vieille de 24 ans dans Oracle Database <https://www.lemondeinformatique.fr/cybersecurite-conformite/oracle-corrige-une-faille-critique-vieille-de-24-ans-dans-oracle-database>
  - 2026-12-16 NIS 2 : la France adopte enfin son projet de loi sur la cybersécurité <https://www.lemondeinformatique.fr/it-direction/nis-2-la-france-adopte-enfin-son-projet-de-loi-sur-la-cybersecurite>
  - 2026-12-16 Floa : une fuite de données interne expose les IBAN de milliers de clients <https://www.lemondeinformatique.fr/cybersecurite-conformite/floa-une-fuite-de-donnees-interne-expose-les-iban-de-milliers-de-clients>
  - 2026-12-16 Apple sécurise la mémoire de ses modems avec un accord de 8,5 Md$ avec Micron <https://www.lemondeinformatique.fr/infrastructure-cloud/apple-securise-la-memoire-de-ses-modems-avec-un-accord-de-8-5-md-avec-micron>
  - 2026-12-16 Adobe lance un agent IA pour adapter le commerce en ligne aux assistants d'achat <https://www.lemondeinformatique.fr/donnees-ia/adobe-lance-un-agent-ia-pour-adapter-le-commerce-en-ligne-aux-assistants-d-achat>
  - 2026-12-16 IA en entreprise : 95 % des organisations l'adoptent, mais seules 10 % sont suffisamment protégées <https://www.lemondeinformatique.fr/donnees-ia/ia-en-entreprise-95-des-organisations-l-adoptent-mais-seules-10-sont-suffisamment-protegees>
  - … 12 more: `python3 tools/plan_sweep.py <run-id> --items le-monde-info`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ncc-research — NCC Group Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.nccgroup.com/research-blog/ · recipe `sitemap https://www.nccgroup.com/research-blog/ --prefix https://www.nccgroup.com/research/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  coinbase mpc pve ac rsa oaep core bn256 and bn t dkls security assessment <https://www.nccgroup.com/research/coinbase-mpc-pve-ac-rsa-oaep-core-bn256-and-bn_t-dkls-security-assessment/>
notes …ed exists, so the probe reads the research-blog listing page as an undated sitemap (v4.68: links under /research/, compared with the last fire's read). Prompted by the 2026-12-06T0355Z-intel retro R5.

## ncsc-ie — NCSC Ireland [standard/active, new, lookback 26 h, rss, rel A]
url https://www.ncsc.gov.ie/news/ · feed https://www.ncsc.gov.ie/news/alerts.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Critical Vulnerability in Cisco Secure Firewall Adaptive Security Appliance & Secure Firewall Threat Defense Software VPN Web Server (CVE-2026-131524) <https://www.ncsc.gov.ie/pdfs/2612160270_CVE-2026-131524.pdf>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 11 unseen in-window item(s)
  - 2026-12-16 IT-Branche bleibt Spitzenreiter bei Neugründungen <https://www.netzwoche.ch/news/2026-12-16/it-branche-bleibt-spitzenreiter-bei-neugruendungen>
  - 2026-12-16 Proton lanciert eigenen KI-Agenten für die Softwareentwicklung <https://www.netzwoche.ch/news/2026-12-16/proton-lanciert-eigenen-ki-agenten-fuer-die-softwareentwicklung>
  - 2026-12-16 Hacker erbeuten Daten von 4850 Feldschlösschen-Geschäftskunden <https://www.netzwoche.ch/news/2026-12-16/hacker-erbeuten-daten-von-4850-feldschloesschen-geschaeftskunden>
  - 2026-12-16 Migros Online ernennt neuen CEO <https://www.netzwoche.ch/news/2026-12-16/migros-online-ernennt-neuen-ceo>
  - 2026-12-16 Eine entspannte Reise durch die Entstehung von Zürich <https://www.netzwoche.ch/netzwitzig/2026-12-16/eine-entspannte-reise-durch-die-entstehung-von-zuerich>
  - 2026-12-16 EPFL und Anthropic machen die Modellwahl von KI-Anbietern überprüfbar <https://www.netzwoche.ch/news/2026-12-16/epfl-und-anthropic-machen-die-modellwahl-von-ki-anbietern-ueberpruefbar>
  - 2026-12-16 Update: Abacus kehrt nach Cyberangriff schrittweise zum Normalbetrieb zurück <https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff>
  - 2026-12-16 Update: Digitalisierungsplattform der Schweizer Armee besteht Praxistest <https://www.netzwoche.ch/news/2025-09-26/schweizer-armee-komplettiert-kernstueck-ihrer-neuen-digitalisierungsplattform>
  - 2026-12-16 Microsoft ändert Abrechnungsmodell für KI-Agenten <https://www.netzwoche.ch/news/2026-12-16/microsoft-aendert-abrechnungsmodell-fuer-ki-agenten>
  - 2026-12-16 Wie CISOs beim KI-Thema zum Enabler statt zum Neinsager werden <https://www.netzwoche.ch/news/2026-12-16/wie-cisos-beim-ki-thema-zum-enabler-statt-zum-neinsager-werden>
  - 2026-12-16 Universität Basel entwickelt KI-Sprachmodell für Mathematik und Code <https://www.netzwoche.ch/news/2026-12-16/universitaet-basel-entwickelt-ki-sprachmodell-fuer-mathematik-und-code>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-16T15:20Z: read the listing for what the source published between the lookback start and then
  - 2026-12-16 Former minister Micky Adriaansens narrowly wins VVD Senate candidate vote <https://nltimes.nl/2026/12/16/former-minister-micky-adriaansens-narrowly-wins-vvd-senate-candidate-vote>
  - 2026-12-16 New victims found after driving instructor convicted of raping 16-year-old student <https://nltimes.nl/2026/12/16/new-victims-found-driving-instructor-convicted-raping-16-year-old-student>
  - 2026-12-16 Dutch Prime Minister Rob Jetten reveals first child with fiancé is due in April <https://nltimes.nl/2026/12/16/dutch-prime-minister-rob-jetten-reveals-first-child-fiance-due-april>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## sekoia — Sekoia.io blog [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sekoia.com/blog · feed https://www.sekoia.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 France adopts NIS2: who controls your security operations? <https://www.sekoia.com/blog/nis2-is-now-law-in-france-the-real-question-is-who-controls-your-security-operations>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.swisscybersecurity.net/ · feed https://www.swisscybersecurity.net/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-16 Hacker erbeuten Daten von 4850 Feldschlösschen-Geschäftskunden <https://www.swisscybersecurity.net/news/2026-12-16/hacker-erbeuten-daten-von-4850-feldschloesschen-geschaeftskunden>
  - 2026-12-16 Eine entspannte Reise durch die Entstehung von Zürich <https://www.swisscybersecurity.net/netzwitzig/2026-12-16/eine-entspannte-reise-durch-die-entstehung-von-zuerich>
  - 2026-12-16 Update: Abacus kehrt nach Cyberangriff schrittweise zum Normalbetrieb zurück <https://www.swisscybersecurity.net/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff>
  - 2026-12-16 Update: Digitalisierungsplattform der Schweizer Armee besteht Praxistest <https://www.swisscybersecurity.net/news/2025-09-26/schweizer-armee-komplettiert-kernstueck-ihrer-neuen-digitalisierungsplattform>
  - 2026-12-16 Wie CISOs beim KI-Thema zum Enabler statt zum Neinsager werden <https://www.swisscybersecurity.net/news/2026-12-16/wie-cisos-beim-ki-thema-zum-enabler-statt-zum-neinsager-werden>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## us-treasury-ofac — US Treasury OFAC — Recent Actions [standard/active, new, lookback 26 h, bridge, rel A]
url https://ofac.treasury.gov/recent-actions · recipe `sitemap https://ofac.treasury.gov/recent-actions --prefix https://ofac.treasury.gov/recent-actions/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Counter Narcotics Designations; Counter Narcotics and North Korea Designations Removals <https://ofac.treasury.gov/recent-actions/20261216>
notes …orm review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the recent-actions listing read as an undated sitemap (15 actions per page). Its rss.xml stops in April.

## withsecure-labs — WithSecure Labs [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.withsecure.com/en/wp-json/wp/v2/lab_item?per_page=15&orderby=date&order=desc&_fields=date,modified,link,title · feed https://www.withsecure.com/en/feed/?post_type=lab_item
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 No honour among cryptojackers: How a macOS cryptojacking operation targeted a rival deployment <https://www.withsecure.com/en/resources-hub/w-labs/macos-cryptojacking-via-screensharing-rce/>
notes …27); max_staleness_days 120. (2026-09-29T2134Z-audit) | 2026-12-03 (platform review): the WordPress feed scoped to the lab_item post type lists W/Labs research dated, newest first. The probe reads it.

## anssi-cyber-gouv-actualites — ANSSI (cyber.gouv.fr actualités) [standard/active, new, lookback 26 h, bridge, rel A]
url https://cyber.gouv.fr/actualites/ · recipe `sitemap https://cyber.gouv.fr/sitemap.xml --prefix https://cyber.gouv.fr/actualites/`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-16 declaration anssi acn <https://cyber.gouv.fr/actualites/declaration-anssi-acn/>
  - 2026-12-16 mise a jour referentiel pris <https://cyber.gouv.fr/actualites/mise-a-jour-referentiel-pris/>
notes …re treating it as new. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## cybercrimepolice-ch — cybercrimepolice.ch (Swiss cantonal police warning platform) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://www.cybercrimepolice.ch/de/ · feed https://cybercrimepolice.ch/de/rss-feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 Phishing mit täuschend ähnlicher Microsoft-Domain <https://cybercrimepolice.ch/de/faelle/phishing-mit-tauschend-ahnlicher-microsoft-domain>
notes …e/rss-feed 12` gives exact pubDates and `extract https://cybercrimepolice.ch/de/faelle` a dated listing; it carried the first police statement on the PK Softech incident, used in the 2026-10-09 entry.

## europol-newsroom — Europol newsroom [standard/active, new, lookback 26 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 1 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging, 1 triaged and dropped by an earlier fire (`--items europol-newsroom` lists them)
  -  Beyond money laundering: Europol exposes the financial architecture of organised crime <https://www.europol.europa.eu/media-press/newsroom/news/beyond-money-laundering-europol-exposes-financial-architecture-of-organised-crime>
notes …l --direct <item>` and its datePublished give them. | 2026-11-16 (intel): recipe confirmed. Item dates come from `url --direct <item URL>` (datePublished); the body is in window.SERVER_DATA node.body.

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 5 unseen in-window item(s)
  - 2026-12-16 Sandbox-Ausbruch: Zero-Day-Exploit ermöglicht App-Datenklau unter iOS <https://www.golem.de/news/sandbox-ausbruch-zero-day-exploit-ermoeglicht-app-datenklau-unter-ios-2612-216441.html>
  - 2026-12-16 Hapag-Lloyds IT-Chef über Cloudumstieg: "Du kannst dir nicht erlauben, das auch nur für ... <https://www.golem.de/news/hapag-lloyds-it-chef-ueber-cloudumstieg-du-kannst-dir-nicht-erlauben-das-auch-nur-fuer-ein-paar-stunden-abzuschalten-2612-216405.html>
  - 2026-12-16 KI-gestützte Cyberangriffe: GPT-6 Cyber macht unterschätzte Sicherheitslücken deutlich gefährlicher <https://www.golem.de/news/ki-gestuetzte-cyberangriffe-gpt-6-cyber-macht-unterschaetzte-sicherheitsluecken-deutlich-gefaehrlicher-2612-216440.html>
  - 2026-12-16 Admin-Zugriff möglich: Kritische VMware-Lücke wird aktiv ausgenutzt <https://www.golem.de/news/admin-zugriff-moeglich-kritische-vmware-luecke-wird-aktiv-ausgenutzt-2612-216433.html>
  - 2026-12-16 Digitaler Führerschein: Autovermietungen warten auf die Eudi-Wallet <https://www.golem.de/news/digitaler-fuehrerschein-autovermietungen-warten-auf-die-eudi-wallet-2612-216427.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-16 Les transports publics lausannois à leur tour victimes d’une cyberattaque <https://www.ictjournal.ch/news/2026-12-16/les-transports-publics-lausannois-a-leur-tour-victimes-dune-cyberattaque>
  - 2026-12-16 Romande Energie: «Un énergéticien qui manque le virage digital risque de devenir le Kodak de l’énergie» <https://www.ictjournal.ch/interviews/2026-12-16/romande-energie-un-energeticien-qui-manque-le-virage-digital-risque-de>
  - 2026-12-16 Broadcom restreint l’accès à la base de connaissances de VMware <https://www.ictjournal.ch/news/2026-12-16/broadcom-restreint-lacces-a-la-base-de-connaissances-de-vmware>
  - 2026-12-16 Migros Online nomme un nouveau CEO <https://www.ictjournal.ch/news/2026-12-16/migros-online-nomme-un-nouveau-ceo>
  - 2026-12-16 Chômage en Suisse: l’impact de l’IA générative s’accentue <https://www.ictjournal.ch/etudes/2026-12-16/chomage-en-suisse-limpact-de-lia-generative-saccentue>
notes …. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 47 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-16 Hacker-Angriffe – Cyber-Chef des Bundes warnt vor automatisierten KI-Attacken <https://www.srf.ch/news/wirtschaft/hacker-angriffe-cyber-chef-des-bundes-warnt-vor-automatisierten-ki-attacken>
  - 2026-12-16 Massnahmen eingeleitet – Axpo von Cyberangriff betroffen – Stromversorgung läuft normal <https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal>
  - 2026-12-16 Datenleaks und Cyberattacken – «Und wieder flossen meine Daten ab» – was Hackerangriffe auslösen <https://www.srf.ch/news/gesellschaft/datenleaks-und-cyberattacken-und-wieder-flossen-meine-daten-ab-was-hackerangriffe-ausloesen>
  - 2026-12-17 Europäische Zentralbank – Spanier Hernández de Cos wird neuer EZB-Präsident <https://www.srf.ch/news/wirtschaft/europaeische-zentralbank-spanier-hernandez-de-cos-wird-neuer-ezb-praesident>
  - 2026-12-17 Schottland – Was die Energiewende für die Menschen in der Ölindustrie bedeutet <https://www.srf.ch/news/international/schottland-was-die-energiewende-fuer-die-menschen-in-der-oelindustrie-bedeutet>
  - 2026-12-17 National League am Mitwoch – Langnauer Festspiele in Davos – ZSC verliert erneut <https://www.srf.ch/sport/eishockey/national-league/national-league-am-mitwoch-langnauer-festspiele-in-davos-zsc-verliert-erneut>
  - … 41 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 5 unseen in-window item(s)
  - 2026-12-16 Bundespräsidium 2027: Ignazio Cassis reist für Feierlichkeiten ins Tessin <https://www.admin.ch/de/newnsb/zlemYXDQ8HKA>
  - 2026-12-16 Swissmedic – Farmaceutica Teofarma Suisse SA ruft die Charge 25044T von Benerva 300 mg Tabletten, Packung zu 100 bis auf Stufe Patient vom Markt zurück <https://www.admin.ch/de/newnsb/KjTjTI08FMsk>
  - 2026-12-16 Land- und Ernährungswirtschaft vereinbart gemeinsame Ziele für mehr Nachhaltigkeit <https://www.admin.ch/de/newnsb/BK6bC8ihP-MY>
  - 2026-12-16 KI-Agenten verändern die Cyberbedrohungslage: BACS ruft Unternehmen zu raschem Handeln auf <https://www.admin.ch/de/newnsb/e49tO-t4z6Nk>
  - 2026-12-16 Eidgenössische Kommission für Wohnungswesen setzt auf Kompromisse gegen Wohnungsknappheit <https://www.admin.ch/de/newnsb/kJt4Y4uq4utL>
notes …e not cyber items, so content_scope is general-news. | 2026-12-02 2026-12-02 (intel run): promoted candidate to active, sources.promotion_due (cited by published entries from at least 3 distinct runs)

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 11 unseen in-window item(s)
  - 2026-12-16 Portable Markdown : ce nouveau format open source veut concurrencer le PDF <https://www.it-connect.fr/portable-markdown-format-alternative-pdf/>
  - 2026-12-16 VirtualBox : le développement presque à l’arrêt, Oracle a-t-il abandonné son hyperviseur ? <https://www.it-connect.fr/virtualbox-oracle-developpement-ralenti/>
  - 2026-12-16 Sécurité Active Directory : 7 bonnes résolutions pour 2027 à mettre en œuvre dès maintenant <https://www.it-connect.fr/securite-active-directory-resolutions-2027/>
  - 2026-12-16 Bon plan Noël 2026 : jusqu’à 60 € de remise sur les serrures connectées WELOCK <https://www.it-connect.fr/bon-plan-welock-noel-nouvel-an-2026/>
  - 2026-12-16 Sysmon : Microsoft réécrit son outil de journalisation en Rust avec l’aide de l’IA <https://www.it-connect.fr/sysmon-15-3-rust-sysinternals/>
  - 2026-12-16 NIS 2 : la loi Résilience est définitivement adoptée, voici ce qui attend plus de 15 000 organisations <https://www.it-connect.fr/nis-2-loi-resilience-adoptee/>
  - 2026-12-16 Le top du mini-PC chez VZMORE : les offres de Noël jusqu’à -27 % sur l’iX9 Max et l’AX9 Max <https://www.it-connect.fr/bon-plan-vzmore-ix9-max-ax9-max-noel-2026/>
  - 2026-12-16 NemesIIS Autohunt : ce ver informatique pirate tout seul les serveurs IIS non patchés <https://www.it-connect.fr/nemesiis-autohunt-ver-serveurs-iis/>
  - 2026-12-16 Lyria 4 : Google veut faire de son IA un vrai producteur de musique <https://www.it-connect.fr/lyria-4-google-ia-musique/>
  - 2026-12-16 ONLYOFFICE Workspace : la faille CVE-2026-142119 est exploitée pour pirater les serveurs Linux <https://www.it-connect.fr/cve-2026-142119-onlyoffice-workspace-faille-exploitee/> [covered? CVE-2026-142119 → 2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-16 Alimentation d’un PC : pourquoi le nombre de watts ne suffit pas à dimensionner <https://www.it-connect.fr/alimentation-pc-watts-dimensionner/>
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 11 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-16 Fortes perturbations informatiques aux transports lausannois à la suite d'une cyberattaque <https://www.rts.ch/info/regions/vaud/2026/article/cyberattaque-aux-tl-le-reseau-lausannois-perturbe-29449907.html?rts_source=rss_t>
  - 2026-12-17 Le budget jurassien finalement positif après des coupes de dernière minute portées par la droite <https://www.rts.ch/info/regions/jura/2026/article/jura-le-parlement-adopte-un-budget-2027-beneficiaire-29450758.html?rts_source=rss_t>
  - 2026-12-16 Les partis bourgeois de la ville de Fribourg lancent un référendum contre les hausses d'impôts <https://www.rts.ch/info/regions/fribourg/2026/article/fribourg-les-partis-bourgeois-lancent-un-referendum-contre-les-hausses-d-impots-29450560.html?rts_source=rss_t>
  - 2026-12-16 Après seize mois de travaux de restauration, le phare des Pâquis a été inauguré <https://www.rts.ch/info/regions/geneve/2026/article/geneve-le-phare-des-paquis-inaugure-apres-16-mois-de-travaux-29450433.html?rts_source=rss_t>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 4 unseen in-window item(s)
  - 2026-12-16 EU sanktioniert Sportverbände – und verlangt dasselbe von Bern <https://www.swissinfo.ch/ger/aussenpolitik/eu-sanktioniert-sportverb%c3%a4nde-und-verlangt-dasselbe-von-bern/92542787?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-16 «Ich habe meine Eizellen gespendet, weil ich völlig pleite war» <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/ich-habe-meine-eizellen-gespendet-weil-ich-v%c3%b6llig-pleite-war/92545426?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-16 Schweizer Dokumentarfilm thematisiert Pazifismus in einer bulgarischen Waffenstadt <https://www.swissinfo.ch/ger/kultur/schweizer-dokumentarfilm-thematisiert-pazifismus-in-einer-bulgarischen-waffenstadt/92545488?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items swissinfo-ger`
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 164 unseen in-window item(s) · the 4 with a security word in the title lead, newest first within each group
  - 2026-12-16 Cyberangriff auf Axpo - Stromversorgung nicht beeinträchtigt <https://www.cash.ch/news/cyberangriff-auf-axpo-stromversorgung-nicht-beeintrachtigt-993430>
  - 2026-12-16 Axpo von Cyberangriff betroffen - Stromversorgung läuft normal <https://www.cash.ch/news/axpo-von-cyberangriff-betroffen-stromversorgung-lauft-normal-993414>
  - 2026-12-16 KI-Agenten verschärfen Cyberbedrohung in der Schweiz massiv <https://www.cash.ch/news/ki-agenten-verscharfen-cyberbedrohung-in-der-schweiz-massiv-993308>
  - 2026-12-16 Cyberangriffe mit KI-Agenten werden zum neuen Standard <https://www.cash.ch/news/cyberangriffe-mit-ki-agenten-werden-zum-neuen-standard-993285>
  - 2026-12-16 Google zahlt eine Milliarde Dollar wegen KI in Schulen <https://www.cash.ch/news/google-zahlt-eine-milliarde-dollar-wegen-ki-in-schulen-993464>
  - 2026-12-16 Batteriehersteller Leclanché beantragt Nachlassstundung <https://www.cash.ch/news/batteriehersteller-leclanche-beantragt-nachlassstundung-993463>
  - 2026-12-16 Le Pen würde Wahlkampf auch mit Fussfessel machen <https://www.cash.ch/news/le-pen-wurde-wahlkampf-auch-mit-fussfessel-machen-993462>
  - … 157 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen · recipe `sitemap https://www.bs.ch/medienmitteilungen --prefix https://www.bs.ch/medienmitteilungen/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Wechsel bei der Leitung der Geschäftsstelle Digitale Verwaltung des Kantons Basel-Stadt Finanzdepartement Patrick Frauchiger, CDO des Kantons Basel-Stadt, wird die Verwaltung per Ende März 2027 verlas <https://www.bs.ch/medienmitteilungen/fd/2026-wechsel-bei-der-leitung-der-geschaeftsstelle-digitale-verwaltung-des-kantons-basel-stadt>
  -  Ab dem 1. März gelten in der Sozialhilfe ein höherer Grundbedarf und höhere Mietgrenzwerte Departement für Wirtschaft, Soziales und Umwelt Per 1. März 2027 werden die kantonalen Unterstützungsrichtlin <https://www.bs.ch/medienmitteilungen/wsu/2026-ab-dem-1-maerz-gelten-der-sozialhilfe-ein-hoeherer-grundbedarf-und-hoehere-mietgrenzwerte>
notes …ct` per item (S2). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the listing's release links read as an undated sitemap (24 items).

## vd-ch-press-releases — Etat de Vaud (communiqués de presse) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud · recipe `sitemap https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud --prefix https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Polices vaudoises : le renouvellement du système d'information central est adjugé à LogObject <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/polices-vaudoises-le-renouvellement-du-systeme-dinformation-central-est-adjuge-a-logobject>
  -  Quatre solutions pour ne pas attendre aux urgences <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/quatre-solutions-pour-ne-pas-attendre-aux-urgences>
notes …e landing teasers). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the communiqués listing read as an undated sitemap (10 per page).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 8 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Brandenburgs Landtag verabschiedet für die Jahre 2027 und 2028 einen Rekordhaushalt - trotz Spardruck und Wirtschaftskrise. Noch nie wurde im Land so viel Geld ausgegeben. Noch nie war Brandenburg höh <https://www.rbb24.de/politik/beitrag/2026/12/neuer-haushalt-fuer-brandenburg.html>
  -  Berlin Linken-Kandidat Abed nicht zum Neuköllner Bürgermeister gewählt <https://www.rbb24.de/politik/beitrag/2026/12/neukoelln-bvv-linke-kandidat-abed-nicht-gewaehlt.html>
  -  Gesetz von Innenminister Dobrindt (CSU) Kritik aus Berlin am Anti-Vergesellschaftungs-Gesetz der Bundesregierung <https://www.rbb24.de/politik/beitrag/2026/12/berlin-kritik-investitionsschutzgesetz-vergesellschaftung.html>
  -  Interview AfD-Vorstoß zu Medienstaatsverträgen rbb-Intendantin: "Wir gucken darauf mit Sorge, aber auch mit Selbstbewusstsein" AfD und BSW wollen die Rundfunkstaatsverträge in Sachsen-Anhalt kündigen. <https://www.rbb24.de/politik/beitrag/2026/12/berlin-brandenburg-rundfunk-staatsvertrag-rbb-intendantin-demmer.html>
  -  Fast drei Monate nach Berlin-Wahl René Pérez Domínguez ist neuer Bürgermeister von Friedrichshain-Kreuzberg <https://www.rbb24.de/politik/beitrag/2026/12/berlin-rene-perez-dominguez-buergermeister-wahl-friedrichshain-kreuzberg.html>
  -  Silvester Großbeeren verbietet Böllern in dicht besiedelten Gemeindegebieten <https://www.rbb24.de/politik/beitrag/2026/12/silvester-grossbeeren-verbot-boeller-feuerwerk-knallwirkung-dicht-besiedelt.html>
  -  17 Polizisten verletzt Mehr als 130 Festnahmen rund um die Räumung in der Rigaer Straße 94 <https://www.rbb24.de/politik/beitrag/2026/12/berlin-rigaer94-raeumung-festnahmen-brand-sachbeschaedigung.html>
  -  Landtagsvotum für Kündigung Woidke kritisiert Entscheidung zu Medienstaatsverträgen in Sachsen-Anhalt <https://www.rbb24.de/politik/beitrag/2026/12/woidke-demmer-medienstaatsvertraege-sachsen-anhalt.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## cert-eu-blog — CERT-EU blog (AI agent security experiments) [standard/active, new, lookback 26 h, bridge, rel A]
url https://cert.europa.eu/blog · recipe `sitemap https://cert.europa.eu/blog --prefix https://cert.europa.eu/blog/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  AI-driven attacks are here. Close the doors before the break <https://cert.europa.eu/blog/close-the-doors-before-the-break>
notes …d and no sitemap (both 404), so the probe reads the blog listing page as an undated sitemap (v4.68: 32 post links, compared with the last fire's read). Prompted by the 2026-12-06T0355Z-intel retro R5.

## enisa-cnw — ENISA CSIRTs Network advisory collection (github.com/enisaeu/CNW) [standard/active, new, lookback 26 h, bridge, rel A]
url https://github.com/enisaeu/CNW/blob/main/advisories/2026/CNW-2026-05_retail-incidents.md · feed https://github.com/enisaeu/CNW/commits/main/advisories.atom · recipe `url --direct https://api.github.com/repos/enisaeu/CNW/commits?path=advisories/2026&per_page=3`
probe: new, 13 unseen in-window item(s) · the 5 with a security word in the title lead, newest first within each group
  - 2026-12-16 Update vulnerabilities list with additional CVEs <https://github.com/enisaeu/CNW/commit/c4cbf4a96eb10c9f3f07b979bc89aa5e00cd9063>
  - 2026-12-16 Revise vulnerability details in CNW-2026-07 advisory <https://github.com/enisaeu/CNW/commit/509962303d2fdcd0164f5e05ea10db985bce7f6c>
  - 2026-12-16 Add CVE-2026-105519 and update member alerts <https://github.com/enisaeu/CNW/commit/6c6825579381d840913a69ffc0d1cca351630a69> [covered? CVE-2026-105519 → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw (publisher not cited, dated after its last update)]
  - 2026-12-16 Create advisory for CVE-2026-142748 <https://github.com/enisaeu/CNW/commit/997b1d44d3f1d69d7fccf70d623c6e7137c6db92> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
  - 2026-12-16 Add vulnerability entry for NemesIIS <https://github.com/enisaeu/CNW/commit/4f26e6c63a07f2f00588a6cdc8b2e2d71ad747d0>
  - 2026-12-16 Update details on AI frameworks in advisory <https://github.com/enisaeu/CNW/commit/72914d0f19e5a6f72e288f043388f7642818274b>
  - 2026-12-16 Update security advisory links with new AI content <https://github.com/enisaeu/CNW/commit/8d4ab06479aeb73d6eac8975c7a33d4ba5b19747>
  - 2026-12-16 Update title and format of AI frameworks advisory <https://github.com/enisaeu/CNW/commit/15f37b355aac3351c673d9105164624d8ea11a74>
  - 2026-12-16 Update file paths in README for advisories <https://github.com/enisaeu/CNW/commit/d2a03cc664efe77d8b62fe83b45ed0d89741cad8>
  - 2026-12-16 Add entry for AI-driven attacks to README <https://github.com/enisaeu/CNW/commit/5c0a8d7c39eeaf2364e2618813e16ddc80c4d97e>
  - 2026-12-16 Add advisory on AI-driven attack frameworks <https://github.com/enisaeu/CNW/commit/df8830e84f58456cdc928147e93f863d0c692dac>
  - 2026-12-16 Revise CVE details and keywords in advisory <https://github.com/enisaeu/CNW/commit/272830a47d2bd4fd37c0cd6995311e1b06d5561e>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items enisa-cnw`
notes …h to the empty jina reader pool and reported needs-content-fix. | 2026-12-03 (platform review): GitHub's commit Atom feed scoped to the advisories path dates every advisory change. The probe reads it.

## cert-agid — CERT-AGID (Italian public-administration CERT) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://cert-agid.gov.it/news/ · feed https://cert-agid.gov.it/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 False convocazioni giudiziarie a nome della Polizia Postale e di Europol <https://cert-agid.gov.it/news/false-convocazioni-giudiziarie-a-nome-della-polizia-postale-e-di-europol/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: new, 6 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-16 zusaetzliche signale am boehlerknoten in unterkulm <https://www.ag.ch/de/medien/medienmitteilungen?mm=zusaetzliche-signale-am-boehlerknoten-in-unterkulm-e58adcfd-e222-4cbd-9685-971c76f64d8d_de>
  - 2026-12-16 oeffentliche auflage richtplananpassung festsetzung der vorhaben systemkraftwerk sisslerfeld i und ii <https://www.ag.ch/de/medien/medienmitteilungen?mm=oeffentliche-auflage-richtplananpassung-festsetzung-der-vorhaben-systemkraftwerk-sisslerfeld-i-und-ii-09d509d6-da8f-44e9-8b23-03a3050f4f63_de>
  - 2026-12-16 todesfall im zentralgefaengnis der justizvollzugsanstalt lenzburg <https://www.ag.ch/de/medien/medienmitteilungen?mm=todesfall-im-zentralgefaengnis-der-justizvollzugsanstalt-lenzburg-29c8f74c-f39a-4b20-88c9-1c64d4884d10_de>
  - 2026-12-16 regierungsraetin martina bircher ist zum zweiten mal mutter geworden <https://www.ag.ch/de/medien/medienmitteilungen?mm=regierungsraetin-martina-bircher-ist-zum-zweiten-mal-mutter-geworden-c26bc321-1d6d-431c-892f-ce6eb569ed6c_de>
  - 2026-12-16 baustelle aeussere luzernerstrasse in oftringen zofingen start der dritten bauetappe <https://www.ag.ch/de/medien/medienmitteilungen?mm=baustelle-aeussere-luzernerstrasse-in-oftringen-zofingen-start-der-dritten-bauetappe-25a3a882-327d-4929-9dc0-9533ee66806b_de>
  - 2026-12-16 medienmitteilungen <https://www.ag.ch/de/medien/medienmitteilungen?mm=gesamtverkehrskonzept-(gvk)-raum-baden-und-umgebung-umsetzungsorganisation-beschlossen-und-konstituiert-11849bbe-7712-42a4-8727-b55cf9abd72d_de>
notes …d. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the export XML reads as a lastmod sitemap, each release titled from its ?mm= slug.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 45 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-16 Na datalek bij recyclageparken: "Gevolgen voor Oost-Vlaamse gemeenten hadden beperkter kunnen" <https://vrtnws.be/p.LNW5aYw4E>
  - 2026-12-16 Burgemeester van Peer Steven Matheï wordt algemeen directeur van CM Vlaanderen <https://vrtnws.be/p.ew4vAW14M>
  - 2026-12-16 Tenor Zeger Vandersteene (86) uit Gent is overleden <https://vrtnws.be/p.lObKLAbGB>
  - 2026-12-16 Roos Vanotterdijk is sportvrouw van het jaar, Remco Evenepoel is sportman van het jaar <https://vrtnws.be/p.oLq6xpxwq>
  - … 41 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 9 unseen in-window item(s)
  - 2026-12-17 Hacker stehlen Gästedaten von Dolder Grand und weiteren Hotels <https://www.watson.ch/schweiz/digital/660328991-hackerangriff-auf-dolder-grand-in-zuerich-gaestedaten-gestohlen>
  - 2026-12-16 Wird die Online-Version von «GTA VI» zum neuen Roblox? <https://www.watson.ch/digital/leben/963693559-wird-gta-vi-zum-neuen-roblox>
  - 2026-12-16 Axpo von Cyberangriff betroffen – Stromversorgung läuft normal <https://www.watson.ch/wirtschaft/schweiz/326298761-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal>
  - 2026-12-16 Titlisbahnen bestätigen Cyberangriff <https://www.watson.ch/digital/datenschutz/191617342-titlisbahnen-von-cybervorfall-betroffen-online-ticketverkauf-offline>
  - 2026-12-16 Internet-Volksinitiative in Bern eingereicht – der Druck auf den Bundesrat wächst <https://www.watson.ch/schweiz/digital/338619145-internet-initiative-von-guido-fluri-bei-der-bundeskanzlei-eingereicht>
  - 2026-12-16 KI-Agenten überrollen die Cyberabwehr: Warum der Bund jetzt Alarm schlägt <https://www.watson.ch/wirtschaft/schweiz/399727997-ki-agenten-ueberrollen-cyberabwehr-warum-der-bund-jetzt-alarm-schlaegt>
  - 2026-12-16 Nvidia weist auf korrekte Aussprache des Firmennamens hin <https://www.watson.ch/digital/nvidia/258705324-das-ist-die-richtige-aussprache-von-nvidia>
  - 2026-12-16 Regale leer, Online-Shop down: Millionen Woolworths-Kunden von Cyberangriff betroffen <https://www.watson.ch/digital/australien/511012483-millionen-kunden-betroffen-detailhaendler-woolworths-ist-offline>
  - 2026-12-16 Nvidia-Chef Huang räumte weitere Affären mit Ausländerinnen ein <https://www.watson.ch/wirtschaft/digital/726360938-nvidias-jensen-huang-raeumte-weitere-affaeren-mit-auslaenderinnen-ein>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-16 Von 100 auf 97 Prozent: Baselland senkt die Einkommens-Steuern <https://onlinereports.ch/a/von-100-auf-97-prozent-baselland-senkt-die-einkommenssteuern>
  - 2026-12-16 IWB verabschieden sich von Wasserstoff-Plänen in Birsfelden <https://onlinereports.ch/a/iwb-verabschieden-sich-von-wasserstoff-plaenen-in-birsfelden>
  - 2026-12-16 Sattelzug durchbricht Leitplanke – stundenlange Verkehrsbehinderungen <https://onlinereports.ch/a/unfall-auf-a2-bei-arisdorf-sattelzug-durchbricht-leitplanke>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 15 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Leventina Grave incidente in scooter ad Anzonico: 45enne trasportato in elicottero all'ospedale <https://www.cdt.ch/news/ticino/grave-incidente-in-scooter-ad-anzonico-45enne-trasportato-in-elicottero-allospedale-447410>
  -  Assise criminali Abusi sulla figlia affidataria: starà dietro le sbarre per 11 anni <https://www.cdt.ch/news/ticino/abusi-sulla-figlia-affidataria-stara-dietro-le-sbarre-per-11-anni-447403>
  -  Berna Consiglio degli Stati, si vota l'11 aprile 2027 insieme alle cantonali <https://www.cdt.ch/news/ticino/consiglio-degli-stati-si-vota-l11-aprile-2027-insieme-alle-cantonali-447402>
  -  Lugano La socializzazione al primo posto <https://www.cdt.ch/news/ticino/la-socializzazione-al-primo-posto-447422>
  -  Le reazioni «Disinvestire nelle università è una scelta politica miope» <https://www.cdt.ch/news/ticino/disinvestire-nelle-universita-e-una-scelta-politica-miope-447413>
  -  Ticino Una serata dedicata agli eventi di crisi: «Soddisfatto dei riscontri ricevuti» <https://www.cdt.ch/news/ticino/una-serata-dedicata-agli-eventi-di-crisi-soddisfatto-dei-riscontri-ricevuti-447319>
  -  Ticino Dopo tre giorni, sì al preventivo borghese <https://www.cdt.ch/news/ticino/dopo-tre-giorni-si-al-preventivo-borghese-447390>
  -  Salute Covid e influenza, la doppia ondata non frena <https://www.cdt.ch/news/ticino/covid-e-influenza-la-doppia-ondata-non-frena-447398>
  -  Il caso Alta vigilanza, approvato un rapporto intermedio <https://www.cdt.ch/news/ticino/alta-vigilanza-approvato-un-rapporto-intermedio-447394>
  -  Berna Simone Gianini alla guida della Deputazione ticinese alle Camere <https://www.cdt.ch/news/ticino/simone-gianini-alla-guida-della-deputazione-ticinese-alle-camere-447386>
  -  Cinema Il film del ticinese Amos Sussigan selezionato nella shortlist per gli Oscar <https://www.cdt.ch/news/ticino/il-film-del-ticinese-amos-sussigan-selezionato-nella-shortlist-per-gli-oscar-447372>
  -  Wassen A piedi e ubriaco sull’A2, causa la chiusura del tunnel del Gottardo <https://www.cdt.ch/news/ticino/a-piedi-e-ubriaco-sulla2-causa-la-chiusura-del-tunnel-del-gottardo-447368>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items cdt-ch-ticino`
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## bsi-press — BSI (Bundesamt fuer Sicherheit in der Informationstechnik) Pressemitteilungen [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/pressemitteilungen_node.html · feed https://www.bsi.bund.de/SiteGlobals/Functions/RSSFeed/RSSNewsfeed/RSSNewsfeed_Presse_Veranstaltungen.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 BSI informiert Betroffene über Schadsoftware-Infektionen <https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/260316_BSI_informiert_Betroffene_Keenadu.html>
notes …which extract reads cleanly. | 2026-12-03 (platform review): the BSI press and events feed carries every press release with its date, so the probe reads it. Most releases are consumer awareness items.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 84 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items 20min-ch` lists them) · the 5 with a security word in the title lead, newest first within each group
  - 2026-12-16 Hacking-Welle bei Hotels: Betrüger nutzen gestohlene Buchungsdaten <https://www.20min.ch/story/scam-versuche-hacking-welle-trifft-tausende-hotels-das-musst-du-jetzt-wissen-103686546>
  - 2026-12-16 Hackerangriff auf Axpo: Grösster Stromversorger der Schweiz im Visier <https://www.20min.ch/story/hackerangriff-auf-axpo-groesster-stromversorger-der-schweiz-im-visier-103686501>
  - 2026-12-16 Schweiz: 101 meldepflichtige Cybervorfälle in zwei Wochen <https://www.20min.ch/story/schweiz-101-meldepflichtige-cybervorfaelle-in-zwei-wochen-103686331>
  - 2026-12-16 Phishing-Mail der Post: Betrüger kennen Namen und Adresse der Empfängerin <https://www.20min.ch/story/phishing-namen-und-adresse-stimmen-achtung-bei-diesen-post-mails-103684710>
  - 2026-12-16 Terre des hommes: Hacker erbeuten Daten von Schweizer Spendern <https://www.20min.ch/story/daten-von-spendern-hacker-greifen-kinderhilfswerk-terre-des-hommes-an-103686161>
  - 2026-12-17 Stefanie Grob will in St. Moritz nach Top-10-Platz in Beaver Creek nachlegen <https://www.20min.ch/story/stefanie-grob-beruehmt-als-skifahrerin-in-appenzell-kennen-wir-uns-eh-alle-103686666>
  - 2026-12-17 Kartonsammlung in Winterthur und Zell ZH: Strenge Regeln ärgern Anwohner <https://www.20min.ch/story/region-winterthur-regelung-ist-buenzlig-und-pingelig-kartonregime-aergert-anwohner-103686439>
  - 2026-12-17 Muai und Thomas: «The Show» zeichnet sympathischstes Paar der Schweiz aus <https://www.20min.ch/story/muai-und-thomas-the-show-zeichnet-sympathischstes-paar-der-schweiz-aus-103686873>
  - … 76 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 53 h, bridge, rel A]
url https://www.ots.at/ · recipe `extract https://www.ots.at/presseaussendung/OTS_20260930_OTS0034/wien-datensicherheit-hat-hohen-stellenwert-sicherheitsluecke-umgehend-geschlossen`
notes … newest releases (about 3 h), so a 168 h lookback sweep is impossible through it. | 2026-11-03 (S2): the feed holds only about 3 h of releases, so a 145 h lookback is impossible, and the sampled content is party-political press releases; consider retiring. | 2026-11-25 intel fire (v4.25): the feed holds only hours to about 1.5 days, so a 146 to 168 h lookback cannot be swept; retirement candidate.

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 49 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## asd-acsc-alerts — ASD's Australian Cyber Security Centre (cyber.gov.au), alerts and advisories [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.cyber.gov.au/alerts-and-advisories · recipe `extract https://www.cyber.gov.au/alerts-and-advisories`
notes … the Australian government-sector incidents of this fire (Tasmania, Attorney-General's Department) had no vector, so nothing published from it yet. | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-10-09T0255Z-intel; sources.promotion_due)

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

## latele-ch — La Télé (latele.ch) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://latele.ch/articles
notes …Added 2026-12-12T0356Z-intel: carries Keystone-ATS dispatches and the canton of Neuchâtel's own statements (Neuchâtel shutdown 2026-12-09 and follow-ups); article pages read with extract, some headline URLs do not resolve through news-resolve. | 2026-12-13 general-news regional press: the listing has no security vocabulary by design, scope set to general-news (2026-12-13 health sweep)

## lupa-cz — Lupa.cz (Czech IT and security trade press) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://www.lupa.cz/aktuality/ · recipe `extract https://www.lupa.cz/aktuality/`
notes …ntry, since the DIA notice it replaced returns 404. Peer-government incident coverage for central Europe, Czech-language article pages read with extract. | 2026-12-13 general-news Czech IT trade press: the content check finds no security vocabulary on the listing, so the scope is general-news (2026-12-13 health sweep) | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract

## parlament-ch-odata — Swiss Parliament web service (Curia Vista business items, OData) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://ws.parlament.ch/odata.svc/Business · recipe `url --direct https://ws.parlament.ch/odata.svc/Business?$filter=Language%20eq%20'DE'%20and%20substringof('Cyber',Title)&$orderby=SubmissionDate%20desc&$top=5&$format=json&$select=Title,SubmissionDate,BusinessShortNumber`
notes …oot answers the probe with nothing readable. | 2026-12-03 (platform review): one affair's status, status date and texts: url --direct "https://ws.parlament.ch/odata.svc/Business?$filter=ID%20eq%20<AffairId>%20and%20Language%20eq%20'DE'&$format=json" (from the demoted duplicate parlament-ch-curia-vista-odata, 2026-10-03T0404Z-intel). A $select clause on that query timed out, the plain filter works.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press is in `slice.S4.md` § Home-country press sweep: read it for public-body, authority and policy stories before your own `news-search`, and claim a story before you drill it.

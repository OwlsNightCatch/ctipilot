# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (the planner's press sweep closing `slice.S4.md` first, then `news-search` in DE/FR/IT for a named lead or a term it lacks)? What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 49 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-07 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 8 unseen in-window item(s)
  - 2026-12-11 Cyberangriffe in Griechenland: Millionen Bürger sollen Passwörter ändern <https://www.heise.de/news/Cyberangriffe-in-Griechenland-Millionen-Buerger-sollen-Passwoerter-aendern-11558340.html>
  - 2026-12-11 Terraform- und Vault-Nutzer: Was nach dem HashiCorp-Einbruch zu tun ist <https://www.heise.de/news/HashiCorp-Angreifer-kapern-Bot-Accounts-und-greifen-GitHub-Repositories-an-11558108.html> [covered? hashicorp → 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed]
  - 2026-12-11 Google knackt Bitcoin in 21 Sekunden – auf dem Papier <https://www.heise.de/news/Google-knackt-Bitcoin-in-21-Sekunden-auf-dem-Papier-11557804.html>
  - 2026-12-11 Samba-Sicherheitsupdate stopft gravierende Sicherheitslücken <https://www.heise.de/news/Sicherheitsreleases-Samba-Updates-stopfen-kritische-Sicherheitsluecke-11557639.html>
  - 2026-12-11 Sicherheitsforscher deckt Datenleck bei Reisepässen Prominenter auf <https://www.heise.de/news/Passdaten-von-Politikern-und-Promis-London-prueft-moegliches-Datenleck-11557767.html>
  - 2026-12-11 Angreifer attackieren FortiManager, IIS, PAN-OS und TeamCity <https://www.heise.de/news/Sicherheitsluecken-in-FortiManager-IIS-PAN-OS-und-TeamCity-attackiert-11557204.html> [covered? fortimanager → 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer; teamcity → 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858]
  - 2026-12-11 Jetzt anwenden: Weitere IIS-Lücke mit ungeplantem Windows-Update <https://www.heise.de/news/Admin-Sonderschichten-Weitere-IIS-Luecke-mit-ungeplantem-Windows-Update-11557012.html>
  - 2026-12-11 Auslegungssache 174: Wikipedia in der Verantwortung? <https://www.heise.de/hintergrund/Auslegungssache-174-Wikipedia-in-der-Verantwortung-11556375.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 6 unseen in-window item(s)
  - 2026-12-11 Dringliche Warnungen vor kritischer Microsoft-Lücke <https://www.inside-it.ch/dringliche-warnungen-vor-kritischer-microsoft-luecke-20261211>
  - 2026-12-11 Bern bekommt neue SAP-Berater <https://www.inside-it.ch/bern-bekommt-neue-sap-berater-20261211>
  - 2026-12-11 DaziT-Entwicklung verschlingt weiteres Geld <https://www.inside-it.ch/dazit-entwicklung-verschlingt-weiteres-geld-20261211>
  - 2026-12-11 Cyberangriff auf Bedag <https://www.inside-it.ch/cyberangriff-auf-bedag-20261211>
  - 2026-12-11 Datenabfluss bei der Mobiliar <https://www.inside-it.ch/datenabfluss-bei-der-mobiliar-20261211>
  - 2026-12-11 Basel-Land treibt KI-Einsatz in der Verwaltung voran <https://www.inside-it.ch/basel-land-treibt-ki-einsatz-in-der-verwaltung-voran-20261211>
notes …NEXT_DATA__ JSON. | 2026-11-07 run 2026-11-07T0256Z-intel: article bodies come from `url --direct <article>` (full text in the embedded __NEXT_DATA__ JSON); `extract` cuts the body off at the paywall.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26 e csc de <https://www.bacs.admin.ch/de/26-e-csc-de>
  -  26 rechtsgrundlagen bacs armee de <https://www.bacs.admin.ch/de/26-rechtsgrundlagen-bacs-armee-de>
notes …le bacs.admin.ch German sitemap (about 980 pages) also holds the warning pages of ncsc-ch-incidents, so a new page lists under both records. Press releases are on news.admin.ch (newnsb) and not in it.

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26 e csc de <https://www.bacs.admin.ch/de/26-e-csc-de>
  -  26 rechtsgrundlagen bacs armee de <https://www.bacs.admin.ch/de/26-rechtsgrundlagen-bacs-armee-de>
notes …nce (slug titles, take each page's date from the page). The first read only records the pages. The same sitemap as ncsc-ch-focus (a new page lists under both): warnings live at /de/warnung-<topic>-de.

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.bacs.admin.ch/de/medienmitteilungen --prefix https://www.bacs.admin.ch/de/nsb?id=`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## ccn-cert-es — CCN-CERT (Spain) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://www.ccn.cni.es/es/actualidad-ccn · feed https://www.ccn.cni.es/es/actualidad-ccn?format=feed&type=atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Nueva guía CCN-STIC sobre las medidas técnicas aplicables en la plataforma VMware Cloud para el manejo de información clasificada <https://www.ccn.cni.es/es/actualidad-ccn/1422-nueva-guia-ccn-stic-sobre-las-medidas-tecnicas-aplicables-en-la-plataforma-vmware-cloud-para-el-manejo-de-informacion-oclasificada>
notes … cadence ~2 in Sept 2026 (AL 08/26 15 Sep, AL 09/26 28 Sep) with other CCN news in between; CERT-only content on the challenged host (technical reports, IA) stays reader-only. (2026-09-29T2134Z-audit)

## compass-security — Compass Security Blog [standard/active, new, lookback 26 h, rss, rel B]
url https://blog.compass-security.com/ · feed https://blog.compass-security.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 IIS-Schwachstellen: Was nun? <https://blog.compass-security.com/2026/12/iis-schwachstellen-was-nun/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 26 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 11 unseen in-window item(s)
  - 2026-12-11 Risolta vulnerabilità in ISC Stork <https://www.acn.gov.it/portale/w/risolta-vulnerabilita-in-isc-stork>
  - 2026-12-11 Risolte vulnerabilità in Grafana <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-grafana-9>
  - 2026-12-11 Risolte vulnerabilità in XWiki <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-xwiki>
  - 2026-12-11 Risolte vulnerabilità in Citrix <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-citrix>
  - 2026-12-11 Rilevate vulnerabilità in Progress Kendo UI <https://www.acn.gov.it/portale/w/rilevate-vulnerabilita-in-progress-kendo-ui>
  - 2026-12-11 Risolte vulnerabilità in n8n <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-n8n-2>
  - 2026-12-11 Risolte vulnerabilità in pgAdmin <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-pgadmin-1>
  - 2026-12-11 Risolta vulnerabilità in Spring <https://www.acn.gov.it/portale/w/risolta-vulnerabilita-in-spring>
  - 2026-12-11 Sanata vulnerabilità in Craft CMS <https://www.acn.gov.it/portale/w/sanata-vulnerabilita-in-craft-cms>
  - 2026-12-11 Aggiornamenti di sicurezza per prodotti MongoDB <https://www.acn.gov.it/portale/w/aggiornamenti-di-sicurezza-per-prodotti-mongodb-8>
  - 2026-12-11 Risolte vulnerabilità in SolarWinds WHD <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-solarwinds-whd>
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-11 Les Britanniques invités à ouvrir deux comptes bancaires <https://dcod.ch/2026/12/11/les-britanniques-deux-comptes-bancaires/>
  - 2026-12-11 Cybercriminalité : 10 coups de filet et sanctions du 11 décembre 2026 (dont Silver Notice) <https://dcod.ch/2026/12/11/cybercriminalite-10-coups-de-filet-et-sanctions-du-11-decembre-2026-dont-silver-notice/>
  - 2026-12-11 Expresso 11.12 : Des attaquants exploitent la faille IIS NemesIIS <https://dcod.ch/2026/12/11/expresso-11-12-des-attaquants-exploitent-la-faille-iis-nemesiis/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 26 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 13 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-11 Microsoft publie un correctif d'urgence pour une faille exploitée dans IIS <https://www.lemondeinformatique.fr/cybersecurite-conformite/microsoft-publie-un-correctif-d-urgence-pour-une-faille-exploitee-dans-iis>
  - 2026-12-11 IA, budgets, cybersécurité : Tech.Rocks décrypte les défis des CTO pour 2027 <https://www.lemondeinformatique.fr/it-direction/ia-budgets-cybersecurite-tech-rocks-decrypte-les-defis-des-cto-pour-2027>
  - 2026-12-11 NIS 2 et DORA : un accord parlementaire débloque la transposition française <https://www.lemondeinformatique.fr/cybersecurite-conformite/nis-2-et-dora-un-accord-parlementaire-debloque-la-transposition-francaise>
  - 2026-12-11 Risques de l'IA : Dario Amodei critique les dirigeants de Meta et Nvidia <https://www.lemondeinformatique.fr/donnees-ia/risques-de-l-ia-dario-amodei-critique-les-dirigeants-de-meta-et-nvidia>
  - 2026-12-11 Cato Networks adapte son architecture de sécurité à l'essor des agents IA <https://www.lemondeinformatique.fr/donnees-ia/cato-networks-adapte-son-architecture-de-securite-a-l-essor-des-agents-ia>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items le-monde-info`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ncc-research — NCC Group Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.nccgroup.com/research-blog/ · recipe `sitemap https://www.nccgroup.com/research-blog/ --prefix https://www.nccgroup.com/research/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  defending your directory an expert guide to securing active directory against dcsync attacks <https://www.nccgroup.com/research/defending-your-directory-an-expert-guide-to-securing-active-directory-against-dcsync-attacks/>
notes …ed exists, so the probe reads the research-blog listing page as an undated sitemap (v4.68: links under /research/, compared with the last fire's read). Prompted by the 2026-12-06T0355Z-intel retro R5.

## ncsc-ie — NCSC Ireland [standard/active, new, lookback 26 h, rss, rel A]
url https://www.ncsc.gov.ie/news/ · feed https://www.ncsc.gov.ie/news/alerts.rss
probe: new, 3 unseen in-window item(s)
  - 2026-12-11 Critical Vulnerability in Ivanti ITSM (CVE-2026-131530) <https://www.ncsc.gov.ie/pdfs/2612110324_CVE-2026-126124.pdf> [covered? CVE-2026-131530 → 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated]
  - 2026-12-11 Vulnerability in Cisco Secure Email (CVE-2026-131530) <https://www.ncsc.gov.ie/pdfs/2612110249_CVE-2026-131530.pdf> [covered? CVE-2026-131530 → 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated]
  - 2026-12-11 Vulnerability in Palo Alto Networks PAN-OS (CVE-2026-0342) <https://www.ncsc.gov.ie/pdfs/2612110248_CVE-2026-0342.pdf> [covered? CVE-2026-0342 → 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 10 unseen in-window item(s)
  - 2026-12-11 Mobiliar sperrt Kundenportal und App nach Cyberangriff <https://www.netzwoche.ch/news/2026-12-11/mobiliar-sperrt-kundenportal-und-app-nach-cyberangriff>
  - 2026-12-11 Die Schweiz gehört in der medizinischen KI zur Weltspitze <https://www.netzwoche.ch/news/2026-12-11/die-schweiz-gehoert-in-der-medizinischen-ki-zur-weltspitze>
  - 2026-12-11 Cyberkriminelle greifen IT-Infrastruktur der Bedag an <https://www.netzwoche.ch/news/2026-12-11/cyberkriminelle-greifen-it-infrastruktur-der-bedag-an>
  - 2026-12-11 Stadt Bern beantragt 8 Millionen Franken für Microsoft-Lizenzen <https://www.netzwoche.ch/news/2026-12-11/stadt-bern-beantragt-8-millionen-franken-fuer-microsoft-lizenzen>
  - 2026-12-11 Die eine Freundin, die auch immer "broke" ist <https://www.netzwoche.ch/netzwitzig/2026-12-11/die-eine-freundin-die-auch-immer-broke-ist>
  - 2026-12-11 Update: EU verschärft Regeln für AWS und Microsoft Azure <https://www.netzwoche.ch/news/2025-11-18/eu-nimmt-marktmacht-von-us-cloud-giganten-unter-die-lupe>
  - 2026-12-11 Cyberkriminelle dringen in die Buchungsplattform der Rhätischen Bahn ein <https://www.netzwoche.ch/news/2026-12-11/cyberkriminelle-dringen-in-die-buchungsplattform-der-rhaetischen-bahn-ein>
  - 2026-12-11 Chocolatier Läderach meldet Abfluss von Kundendaten <https://www.netzwoche.ch/news/2026-12-11/chocolatier-laederach-meldet-abfluss-von-kundendaten>
  - 2026-12-11 Update: Abacus Research ringt weiter mit den Folgen eines Cyberangriffs <https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff>
  - 2026-12-11 So wurde FCSG zum Master of Swiss Apps 2026 <https://www.netzwoche.ch/interviews/2026-12-02/so-wurde-fcsg-zum-master-of-swiss-apps-2026>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-11T13:45Z: read the listing for what the source published between the lookback start and then
  - 2026-12-11 PSV keep faith with pregnant defender Melanie Bross in two-year extension <https://nltimes.nl/2026/12/11/psv-keep-faith-pregnant-defender-melanie-bross-two-year-extension>
  - 2026-12-11 Roermond to host Pink Saturday, national LGBTQIA+ pride event, again after 50 years <https://nltimes.nl/2026/12/11/roermond-host-pink-saturday-national-lgbtqia-pride-event-50-years>
  - 2026-12-11 Netherlands drawn against Japan, Mexico and Algeria at Women's World Cup <https://nltimes.nl/2026/12/11/netherlands-drawn-japan-mexico-algeria-womens-world-cup>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.swisscybersecurity.net/ · feed https://www.swisscybersecurity.net/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-11 Mobiliar sperrt Kundenportal und App nach Cyberangriff <https://www.swisscybersecurity.net/news/2026-12-11/mobiliar-sperrt-kundenportal-und-app-nach-cyberangriff>
  - 2026-12-11 Cyberkriminelle greifen IT-Infrastruktur der Bedag an <https://www.swisscybersecurity.net/news/2026-12-11/cyberkriminelle-greifen-it-infrastruktur-der-bedag-an>
  - 2026-12-11 Cyberkriminelle dringen in die Buchungsplattform der Rhätischen Bahn ein <https://www.swisscybersecurity.net/news/2026-12-11/cyberkriminelle-dringen-in-die-buchungsplattform-der-rhaetischen-bahn-ein>
  - 2026-12-11 Chocolatier Läderach meldet Abfluss von Kundendaten <https://www.swisscybersecurity.net/news/2026-12-11/chocolatier-laederach-meldet-abfluss-von-kundendaten>
  - 2026-12-11 Update: Abacus Research ringt weiter mit den Folgen eines Cyberangriffs <https://www.swisscybersecurity.net/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## withsecure-labs — WithSecure Labs [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.withsecure.com/en/wp-json/wp/v2/lab_item?per_page=15&orderby=date&order=desc&_fields=date,modified,link,title · feed https://www.withsecure.com/en/feed/?post_type=lab_item
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Critical vulnerabilities affecting Microsoft IIS and ASP.NET: NemesIIS (CVE-2026-142748) under mass exploitation, plus iis2bleed and CVE-2026-105519 <https://www.withsecure.com/en/resources-hub/w-labs/nemesiis/> [covered? CVE-2026-105519 → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw; CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
notes …27); max_staleness_days 120. (2026-09-29T2134Z-audit) | 2026-12-03 (platform review): the WordPress feed scoped to the lab_item post type lists W/Labs research dated, newest first. The probe reads it.

## zataz — ZATAZ.COM [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-11 Printemps et Le Five : des données personnelles en vente, par un pirate informatique ? <https://www.zataz.com/printemps-et-le-five-des-donnees-personnelles-en-vente-par-un-pirate-informatique/>
  - 2026-12-11 RuView détecte les mouvements par Wi-Fi, sans caméra <https://www.zataz.com/ruview-detecte-les-mouvements-par-wi-fi-sans-camera/>
  - 2026-12-11 Cyberattaques assistées par l’IA : la piste Artex <https://www.zataz.com/cyberattaques-assistees-par-lia-la-piste-artex/> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries; artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse]
  - 2026-12-11 Fuites à la DGFiP : six mois pour répondre à la CNIL <https://www.zataz.com/fuites-a-la-dgfip-six-mois-pour-repondre-a-la-cnil/> [covered? dgfip → 2026-08-15/france-dgfip-tax-authority-credential-intrusion]
  - 2026-12-11 Vshell, des serveurs pirates exposent leurs cibles <https://www.zataz.com/vshell-des-serveurs-pirates-exposent-leurs-cibles/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## cert-lv — CERT.LV (Latvia national CERT) [standard/active, new, lookback 26 h, bridge, rel A]
url https://cert.lv/lv/zinas · feed https://cert.lv/lv/feed/atom/zinas
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Trīs vienkāršas darbības, lai panāktu drošību tiešsaistē | OUCH! decembris 2026 <https://cert.lv/lv/2026/12/tris-vienkarsas-darbibas-lai-panaktu-drosibu-tiessaiste-ouch-decembris-2026>
notes …record every fire instead of waiting for rotation (30 dated items, newest 2026-11-17). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## europol-newsroom — Europol newsroom [standard/active, new, lookback 26 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 1 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging, 1 triaged and dropped by an earlier fire (`--items europol-newsroom` lists them)
  -  Europol leads major Referral Action Day against online hate speech across Europe <https://www.europol.europa.eu/media-press/newsroom/news/europol-leads-major-referral-action-day-against-online-hate-speech-across-europe>
notes …l --direct <item>` and its datePublished give them. | 2026-11-16 (intel): recipe confirmed. Item dates come from `url --direct <item URL>` (datePublished); the body is in window.SERVER_DATA node.body.

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 8 unseen in-window item(s)
  - 2026-12-11 Auch unter Android: Uralte Lücken im TCP/IP-Stack von Linux verleihen Root-Zugriff <https://www.golem.de/news/auch-unter-android-uralte-luecken-im-tcp-ip-stack-von-linux-verleihen-root-zugriff-2612-216282.html>
  - 2026-12-11 Nach Cyberangriffen auf Behörden: In den USA melden sich jetzt auch Tote arbeitslos <https://www.golem.de/news/nach-cyberangriffen-auf-us-behoerden-arbeitslosenantraege-verstorbener-stark-gestiegen-2612-216279.html>
  - 2026-12-11 Orjson: Python-Bibliothek mit 238 Millionen Downloads pro Monat ist angreifbar <https://www.golem.de/news/orjson-python-bibliothek-mit-238-millionen-downloads-pro-monat-ist-angreifbar-2612-216275.html>
  - 2026-12-11 KI und Quantencomputer: Was Bitcoin und Ethereum wirklich gefährlich werden könnte <https://www.golem.de/news/ki-und-quantencomputer-was-bitcoin-und-ethereum-wirklich-gefaehrlich-werden-koennte-2612-216137.html>
  - 2026-12-11 Neben NemesIIS: Weitere aktiv ausgenutzte IIS-Lücke gefährdet Windows-Server <https://www.golem.de/news/neben-nemesiis-weitere-aktiv-ausgenutzte-iis-luecke-gefaehrdet-windows-server-2612-216265.html>
  - 2026-12-11 Personal- und Kundendaten: DHL verzeichnet unbefugten Datenzugriff <https://www.golem.de/news/personal-und-kundendaten-dhl-verzeichnet-unbefugten-datenzugriff-2612-216255.html>
  - 2026-12-11 Anzeige: Microsoft 365 Copilot sicher integrieren und administrieren <https://www.golem.de/news/anzeige-microsoft-365-copilot-sicher-integrieren-und-administrieren-2612-216256.html>
  - 2026-12-11 Cyberangriff: Shinyhunters erbeutet beim FBI Daten von 100.000 Menschen <https://www.golem.de/news/cyberangriff-shinyhhnters-erbeutet-beim-fbi-daten-von-100-000-menschen-2612-216254.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-11 Les systèmes d’immigration de six pays exposaient des millions de passeports <https://www.ictjournal.ch/news/2026-12-11/les-systemes-dimmigration-de-six-pays-exposaient-des-millions-de-passeports>
  - 2026-12-11 En bref: Nestlé, Bedag, Helsana, Manor… la Suisse face à une déferlante de cyberincidents <https://www.ictjournal.ch/news/2026-12-11/en-bref-nestle-bedag-helsana-manor-la-suisse-face-a-une-deferlante-de>
  - 2026-12-11 Souveraineté numérique: les pistes et les limites de l’approche genevoise <https://www.ictjournal.ch/articles/2026-12-11/souverainete-numerique-les-pistes-et-les-limites-de-lapproche-genevoise>
  - 2026-12-11 Proton lance son propre agent IA de développement logiciel <https://www.ictjournal.ch/news/2026-12-11/proton-lance-son-propre-agent-ia-de-developpement-logiciel>
  - 2026-12-11 Fréquentation, hackathons, Apertus: le bilan des Swiss AI Weeks <https://www.ictjournal.ch/news/2026-12-11/frequentation-hackathons-apertus-le-bilan-des-swiss-ai-weeks>
notes …. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 2 unseen in-window item(s)
  - 2026-12-11 PODCAST «NZZ QUANTENSPRUNG» - Kryptokalypse Now: KI bedroht die Sicherheit unserer Bankdaten und E-Mails. Kann nur sie das Internet wieder sicher machen? <https://www.nzz.ch/podcast/kryptokalypse-now-ki-bedroht-die-sicherheit-unserer-bankdaten-und-e-mails-kann-nur-sie-das-internet-wieder-sicher-machen-ld.10086158>
  - 2026-12-11 Die Welle der automatischen Cyberangriffe mit KI ist am Anrollen. Die Abwehr müsse schneller werden, sagt der Experte an der Front <https://www.nzz.ch/pro/die-welle-der-automatischen-cyberangriffe-mit-ki-ist-am-anrollen-die-abwehr-muss-schneller-werden-sagt-der-experte-an-der-front-ld.10082155>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 42 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-11 Gegen Cyberangriffe – Schweizer Energiebranche gründet Cybersicherheitszentrum <https://www.srf.ch/news/schweiz/gegen-cyberangriffe-schweizer-energiebranche-gruendet-cybersicherheitszentrum>
  - 2026-12-11 «Präsidenten-Arena» – Parteispitzen streiten über Ticketsystem für Bundesrat <https://www.srf.ch/news/schweiz/bundesratswahl/praesidenten-arena-parteispitzen-streiten-ueber-ticketsystem-fuer-bundesrat>
  - 2026-12-11 Langlauf-Teamsprints in Davos – Grond/Riebli jubeln als 3. – auch Weber/Meier überzeugen <https://www.srf.ch/sport/mehr-sport/langlauf/langlauf-teamsprints-in-davos-grond-riebli-jubeln-als-3-auch-weber-meier-ueberzeugen>
  - 2026-12-11 EU Debatte – Zwischenfragen lähmen EU-Debatte, nun gibt es zwei Nachtschichten <https://www.srf.ch/news/schweiz/eu-debatte-zwischenfragen-laehmen-eu-debatte-nun-gibt-es-zwei-nachtschichten>
  - … 38 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 31 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-11 Schweizer Energieunternehmen gründen ein Energy Cyber Security Center <https://www.admin.ch/de/newnsb/E66TOLtw-BMI>
  - 2026-12-11 Datenschutzrecht stärken und Anerkennung des schweizerischen Schutzniveaus im Ausland sicherstellen <https://www.admin.ch/de/newnsb/8FPsG5rqN371>
  - 2026-12-11 Unterstützung des BACS durch die Armee bei Cybervorfällen: Bestehende Rechtsgrundlagen genügen <https://www.admin.ch/de/newnsb/1oSN7wl8OxwR>
  - 2026-12-11 Erste Sitzung runder Tisch zur Brandkatastrophe vom 1.&nbsp;Januar 2026: Teilnehmende bekräftigen Solidarität mit Opfern und Angehörigen <https://www.admin.ch/de/newnsb/OQy1d4efTE3A>
  - 2026-12-11 Schweiz weitet Sanktionsmassnahmen gegenüber Libyen aus <https://www.admin.ch/de/newnsb/t3b1AJLGojuQ>
  - 2026-12-11 Öffentliche Warnung: Chlorpyrifos in Express Bulgur & Quinoa der Marke Happy Harvest, verkauft bei ALDI SUISSE AG <https://www.admin.ch/de/newnsb/C0i1wvfClE9n>
  - 2026-12-11 Jon Domenic Parolini wird neuer Präsident der Stiftung Movetia <https://www.admin.ch/de/newnsb/zInsy5EDVAC4>
  - 2026-12-11 Bundesrat will Rahmenbedingungen für Lifesciences in der Schweiz stärken <https://www.admin.ch/de/newnsb/0Q2QcWi38vV6>
  - 2026-12-11 Ernennungen und Mutationen von Höheren Stabsoffizieren der Armee <https://www.admin.ch/de/newnsb/YyIfKfVqSAQz>
  - 2026-12-11 Bundesrat sucht zusätzliche Landwirtschaftsflächen für die Versorgung in schweren Mangellagen <https://www.admin.ch/de/newnsb/UbAOjVMSHKg2>
  - 2026-12-11 Aktualisiertes Leitbild «Kommunikation von Bundesrat und Bundesverwaltung» <https://www.admin.ch/de/newnsb/Ro3Y7a1pGi5q>
  - 2026-12-11 Bundesrat will Berggebiete unterstützen, um unerwünschte Entwicklungen im Wohnungsmarkt abzufedern <https://www.admin.ch/de/newnsb/lNVUM9Q8PLTH>
  - … 19 more: `python3 tools/plan_sweep.py <run-id> --items news-admin-ch`
notes …e not cyber items, so content_scope is general-news. | 2026-12-02 2026-12-02 (intel run): promoted candidate to active, sources.promotion_due (cited by published entries from at least 3 distinct runs)

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 8 unseen in-window item(s)
  - 2026-12-11 Cryptographie : comprendre RSA, les courbes elliptiques et le post-quantique <https://www.it-connect.fr/cryptographie-rsa-courbes-elliptiques-post-quantique/>
  - 2026-12-11 Hiren’s BootCD PE 2.0.0 : Secure Boot, pilotes, 102 outils… Découvrez les nouveautés ! <https://www.it-connect.fr/hirens-bootcd-pe-2-0-0-nouveautes/>
  - 2026-12-11 h2oodwink : une faille critique dans HTTP/2 permet de prendre le contrôle des serveurs Apache <https://www.it-connect.fr/h2oodwink-faille-apache-cve-2026-137827/>
  - 2026-12-11 Zorin OS 18.2 : Wine 11, polices compatibles Office, noyau Linux 7… Découvrez les nouveautés ! <https://www.it-connect.fr/zorin-os-18-2-nouveautes/>
  - 2026-12-11 Tuta Drive passe en bêta publique : le stockage en ligne chiffré et post-quantique de Tuta <https://www.it-connect.fr/tuta-drive-beta-publique-stockage-chiffre-post-quantique/>
  - 2026-12-11 Anthropic interdit d’utiliser Claude pour développer de nouvelles attaques contre le chiffrement <https://www.it-connect.fr/anthropic-claude-interdit-attaques-chiffrement/>
  - 2026-12-11 Piratage du FBI par ShinyHunters : au moins 100 000 personnes touchées, à cause d’un correctif oublié <https://www.it-connect.fr/piratage-fbi-shinyhunters-100000-victimes/>
  - 2026-12-11 IIS : Microsoft corrige en urgence une faille zero-day identifiée dans la foulée de NemesIIS <https://www.it-connect.fr/cve-2026-105519-iis-faille-zero-day-correctif-urgence/> [covered? CVE-2026-105519 → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw]
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## vaud-soc-cyber-threat-review — Etat de Vaud, Centre operationnel de securite (SOC): Revue des cybermenaces [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.vd.ch/actualites/actualite/news/26621-revue-des-cybermenaces-aout-2026 · recipe `sitemap https://www.vd.ch/cybersecurite --prefix https://www.vd.ch/actualites/actualite/news/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Microsoft IIS : nouvelle faille critique <https://www.vd.ch/actualites/actualite/news/26883-microsoft-iis-nouvelle-faille-critique> [covered? microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw]
  -  Microsoft IIS et .NET Framework : faille critique <https://www.vd.ch/actualites/actualite/news/26882-microsoft-iis-et-net-framework-faille-critique> [covered? microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw]
notes …m review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the cybersecurity page's news links read as an undated sitemap (26 items, the monthly reviews and alerts).

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 10 unseen in-window item(s)
  - 2026-12-11 L'établissement de détention fribourgeois sous enquête administrative <https://www.rts.ch/info/regions/fribourg/2026/article/fribourg-l-etablissement-de-detention-sous-enquete-administrative-29445809.html?rts_source=rss_t>
  - 2026-12-11 L'autorité de protection de l'enfant et de l'adulte gère des dossiers toujours plus nombreux et complexes <https://www.rts.ch/info/societe/2026/article/apea-les-cas-traites-augmentent-de-3-4-en-suisse-29445568.html?rts_source=rss_t>
  - 2026-12-11 Deux ex-employés du canton du Valais doivent être entendus par la police sur les contrôles du Constellation <https://www.rts.ch/info/regions/valais/2026/article/deux-ex-employes-du-canton-du-valais-doivent-etre-entendus-par-la-police-sur-les-controles-du-constellation-29445700.html?rts_source=rss_t>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 3 unseen in-window item(s)
  - 2026-12-11 Italien will dieses Schweizer Eisenbahnviadukt stilllegen <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/italien-will-dieses-schweizer-eisenbahnviadukt-stilllegen/92505768?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-11 Ich habe Apple und Google von meinem Smartphone verbannt – so ging es mir dabei <https://www.swissinfo.ch/ger/schweizer-ki/ich-habe-apple-und-google-von-meinem-smartphone-verbannt-so-ist-es-mir-ergangen/92518576?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-11 Wenn KI im diplomatischen Archiv der Schweiz stöbert <https://www.swissinfo.ch/ger/geschichte/wenn-ki-im-diplomatischen-archiv-der-schweiz-st%c3%b6bert/92498669?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## nextgov-fcw — Nextgov/FCW (US federal cybersecurity reporting) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.nextgov.com/cybersecurity/ · feed https://www.nextgov.com/rss/cybersecurity/
probe: new, 2 unseen in-window item(s)
  - 2026-12-11 National Park Service faces ‘active security incident’ and orders password reset <https://www.nextgov.com/cybersecurity/2026/12/national-park-service-faces-active-security-incident-and-orders-password-reset/417751/>
  - 2026-12-11 Trump gives civilian agencies 90 days to assess cyber risks on internet-facing systems <https://www.nextgov.com/cybersecurity/2026/12/trump-gives-civilian-agencies-90-days-assess-cyber-risks-internet-facing-systems/417749/>
notes … probed. | 2026-11-21 (2026-11-21T0355Z-intel): S4: `feed https://www.nextgov.com/rss/cybersecurity/ 15` returns dated items and `extract` reads articles; rss_url set and fetch_method switched to rss.

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 124 unseen in-window item(s) · the 5 with a security word in the title lead, newest first within each group
  - 2026-12-11 Schweizer Energiebranche gründet Cybersicherheitszentrum <https://www.cash.ch/news/schweizer-energiebranche-grundet-cybersicherheitszentrum-992386>
  - 2026-12-11 Berner Bedag Informatik Opfer eines Cyberangriffs <https://www.cash.ch/news/berner-bedag-informatik-opfer-eines-cyberangriffs-992378>
  - 2026-12-11 Berner Bedag Informatik Opfer eines Cyberangriffs <https://www.cash.ch/news/berner-bedag-informatik-opfer-eines-cyberangriffs-992346>
  - 2026-12-11 Mobiliar schränkt nach Cyberangriff digitale Kundendienste ein <https://www.cash.ch/news/top-news/mobiliar-schrankt-nach-cyberangriff-digitale-kundendienste-ein-992282>
  - 2026-12-11 Passdaten von Politikern und Promis: London prüft mögliches Datenleck <https://www.cash.ch/news/passdaten-von-politikern-und-promis-london-pruft-mogliches-datenleck-992267>
  - 2026-12-11 Aktien New York Schluss: Nasdaq erholt sich etwas - Dow schwächelt <https://www.cash.ch/news/aktien-new-york-schluss-nasdaq-erholt-sich-etwas-dow-schwachelt-992435>
  - 2026-12-11 Ukraine-Krieg: Auch Selenskyj unterstützt Waffenruhen <https://www.cash.ch/news/ukraine-krieg-auch-selenskyj-unterstutzt-waffenruhen-992434>
  - 2026-12-11 Selenskyj: Ukraine unterstützt Waffenruhen <https://www.cash.ch/news/selenskyj-ukraine-unterstutzt-waffenruhen-992433>
  - … 116 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen · recipe `sitemap https://www.bs.ch/medienmitteilungen --prefix https://www.bs.ch/medienmitteilungen/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Jahresschlussrapport der Kantonspolizei Basel-Stadt Justiz- und Sicherheitsdepartement Die Kantonspolizei Basel-Stadt blickt auf ein Jahr der operativen Stabilisierung und eines Kulturwandels zurück. <https://www.bs.ch/medienmitteilungen/jsd/2026-jahresschlussrapport-der-kantonspolizei-basel-stadt>
  -  Jahresfeier 2026 der Rettung Basel-Stadt Justiz- und Sicherheitsdepartement Die Rettung Basel-Stadt hat an ihrer traditionellen Jahresfeier am Donnerstagabend über hundert Mitarbeitende sowie Angehöri <https://www.bs.ch/medienmitteilungen/jsd/2026-jahresfeier-2026-der-rettung-basel-stadt>
notes …ct` per item (S2). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the listing's release links read as an undated sitemap (24 items).

## efk-ch — Swiss Federal Audit Office (EFK), audit reports and press releases [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.efk.admin.ch/ · feed https://www.efk.admin.ch/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Transparenz bei der Politikfinanzierung: Definitive Einnahmen für die Volksabstimmung vom 27. September 2026 liegen vor <https://www.efk.admin.ch/transparenz-bei-der-politikfinanzierung-definitive-einnahmen-fuer-die-volksabstimmung-vom-27-september-2026-liegen-vor/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-10-30). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## vd-ch-press-releases — Etat de Vaud (communiqués de presse) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud · recipe `sitemap https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud --prefix https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/`
probe: new, 3 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Le Canton de Vaud attribue quatorze bourses artistiques et trois soutiens pour la production et diffusion des arts scéniques <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/le-canton-de-vaud-attribue-quatorze-bourses-artistiques-et-trois-soutiens-pour-la-production-et-diffusion-des-arts-sceniques>
  -  Le Gouvernement distingue le Clos des Abbayes de la Ville de Lausanne, le Jomini pinot noir et le gruyère AOP de la Fromagerie de Corcelles-le-Jorat <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/le-gouvernement-distingue-le-clos-des-abbayes-de-la-ville-de-lausanne-le-jomini-pinot-noir-et-le-gruyere-aop-de-la-fromagerie-de-corcelles-le-jorat>
  -  Liaisons lacustres transfrontalières : une offre 2027 validée par la France <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/liaisons-lacustres-transfrontalieres-une-offre-2027-validee-par-la-france>
notes …e landing teasers). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the communiqués listing read as an undated sitemap (10 per page).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 5 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Die Berliner Verkehrsverwaltung will die Torstraße in Mitte umbauen und dafür mehr als 30 Bäume fällen. Dagegen gibt es nun einen Eilantrag beim Verwaltungsgericht. <https://www.rbb24.de/politik/beitrag/2026/12/berlin-mitte-torstrasse-eilantrag-baumfaellungen-umbau.html>
  -  BrandenburgTrend Zwei Drittel der Brandenburger für Feuerwerksverbot an Silvester <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-trend-dezember-boeller-verbot-silvester-feuerwerk.html>
  -  Exklusive Daten Abschiebehaft: Brandenburg fehlen Haftplätze und verlässliche Zahlen Exklusive Daten zeigen, wie viele Inhaftierungen es aus asyl- oder aufenthaltsrechtlichen Gründen in den letzten Ja <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-abschiebehaft-plaetze-zahlen-asyl-aufenthalt.html>
  -  Brandenburger Regierung Ex-Innenministerin Lange offiziell zur Chefin der Staatskanzlei ernannt <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-katrin-lange-ernennung-staatskanzlei-chefin.html>
  -  Berliner Regierungsviertel Zwölf Meter hoher Glasturm soll an polnische NS-Opfer erinnern <https://www.rbb24.de/politik/beitrag/2026/12/berlin-denkmal-opfer-polen-ns-regime-zweiter-weltkrieg-glasturm.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## cert-agid — CERT-AGID (Italian public-administration CERT) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://cert-agid.gov.it/news/ · feed https://cert-agid.gov.it/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-11 Sintesi riepilogativa delle campagne malevole nella settimana del 5 – 11 Dicembre <https://cert-agid.gov.it/news/sintesi-riepilogativa-delle-campagne-malevole-nella-settimana-del-5-11-dicembre/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: new, 2 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-11 bulletin zur regierungsratssitzung <https://www.ag.ch/de/medien/medienmitteilungen?mm=bulletin-zur-regierungsratssitzung-63c3c285-54ce-4d2a-96ef-fabb4a8143be_de>
  - 2026-12-11 bestandene anwaltspruefung <https://www.ag.ch/de/medien/medienmitteilungen?mm=bestandene-anwaltspruefung-e5c7095f-7084-43d1-880a-4c494e50f438_de>
notes …d. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the export XML reads as a lastmod sitemap, each release titled from its ?mm= slug.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 6 unseen in-window item(s)
  - 2026-12-11 KI-Angriffe auf US-Versicherungsportal – Maryland ruft Notstand aus <https://www.watson.ch/wirtschaft/digital/212262969-ki-angriffe-auf-us-versicherungsportal-maryland-ruft-notstand-aus>
  - 2026-12-11 Cyberangriff auf Mobiliar – über 10'000 Versicherte betroffen <https://www.watson.ch/wirtschaft/schweiz/413833802-cyberangriff-auf-mobiliar-ueber-10-000-versicherte-betroffen>
  - 2026-12-11 IT-Firma des Kantons Bern gehackt – das wissen wir über die Folgen <https://www.watson.ch/schweiz/digital/870934986-bedag-it-firma-des-kantons-bern-wird-opfer-eines-cyberangriffs>
  - 2026-12-11 Metas neuer KI-Agent Muse schlägt in Europa voll ein – und sorgt sogleich für rote Köpfe <https://www.watson.ch/digital/whatsapp/220566510-metas-muse-erobert-die-app-charts-im-sturm-und-nervt-alle-whatsapp-user>
  - 2026-12-11 «GTA 6» räumt bei den Game Awards ab <https://www.watson.ch/digital/games/944660258-gta-6-raeumt-bei-den-game-awards-ab>
  - 2026-12-11 Nvidia-Chef: Werden Chips zum Teil vermieten statt verkaufen <https://www.watson.ch/digital/international/611379495-jensen-huang-nvidia-chips-werden-zum-teil-vermietet-statt-verkauft>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss · recipe `sitemap https://polizeiticker.ch/news-sitemap.xml`
probe: new, 32 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-11 Neuenburg – Onlinedienste wegen Sicherheitslücken abgeschaltet <https://polizeiticker.ch/artikel/neuenburg-onlinedienste-wegen-sicherheitsluecken-abgeschaltet-297551>
  - 2026-12-11 Stein am Rhein SH – Diebstahl von Tresor und Flucht mit Ruderboot <https://polizeiticker.ch/artikel/stein-am-rhein-sh-diebstahl-von-tresor-und-flucht-mit-ruderboot-297583>
  - 2026-12-11 Malbun FL – Lawinendienst führt Lawinensprengungen durch <https://polizeiticker.ch/artikel/malbun-fl-lawinendienst-fuehrt-lawinensprengungen-durch-297581>
  - 2026-12-11 Tessin – Radarkontrollen vom 14. bis 20. Dezember <https://polizeiticker.ch/artikel/tessin-radarkontrollen-vom-14-bis-20-dezember-297579>
  - … 28 more: `python3 tools/plan_sweep.py <run-id> --items polizeiticker-ch`
notes …2-06 category news added: a relay of every canton's communiques, so the planner's press rules (security headlines first, three others, quiet past 15 with none) apply to it like the other general press

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-11 «SVP-Grossrat Felix Wehrli forderte daraufhin, dass Basel einen eigenen Wasserwerfer brauche.» <https://onlinereports.ch/a/gelesen-gedacht-bajour-im-newsletter-ueber-den-wasserwerfer>
  - 2026-12-11 Gezänk um Regierungskandidatur: Zimmermann verlässt Vorstand und Partei <https://onlinereports.ch/a/gezaenk-in-der-baselbieter-mitte-marcel-zimmermann-verlaesst-partei>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 15 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Finanze «Senza un vero progetto aggregativo Locarno chieda i contributi di centralità» <https://www.cdt.ch/news/ticino/senza-un-vero-progetto-aggregativo-locarno-chieda-i-contributi-di-centralita-446966>
  -  Processo Pesanti condanne per il sequestro conclusosi a coltellate <https://www.cdt.ch/news/ticino/pesanti-condanne-per-il-sequestro-conclusosi-a-coltellate-446990>
  -  Confine Ricercato in Ucraina per corruzione, arrestato sul treno Milano-Locarno <https://www.cdt.ch/news/ticino/ricercato-in-ucraina-per-corruzione-arrestato-sul-treno-milano-locarno-446983>
  -  Prodotti Aldi ritira «Express Bulgur & Quinoa» del marchio Happy Harvest <https://www.cdt.ch/news/ticino/aldi-ritira-express-bulgur-quinoa-del-marchio-happy-harvest-446982>
  -  Ticino Caso Zali, presidio a Lugano per la 52enne annegata nel lago <https://www.cdt.ch/news/ticino/caso-zali-presidio-a-lugano-per-la-52enne-annegata-nel-lago-446980>
  -  Curiosità A Cadenazzo nove elfi rispondono alle letterine per Babbo Natale <https://www.cdt.ch/news/ticino/a-cadenazzo-nove-elfi-rispondono-alle-letterine-per-babbo-natale-446973>
  -  Tech Cybercrime e intelligenza artificiale: una lotta sempre più impari <https://www.cdt.ch/news/ticino/cybercrime-e-intelligenza-artificiale-una-lotta-sempre-piu-impari-446972>
  -  Giustizia La Procura verso l’archiviazione dei procedimenti sul «caso Zali» <https://www.cdt.ch/news/ticino/la-procura-verso-larchiviazione-dei-procedimenti-sul-caso-zali-447006>
  -  Finanze «L'aumento del moltiplicatore dovrà essere l'ultima ratio» <https://www.cdt.ch/news/ticino/laumento-del-moltiplicatore-dovra-essere-lultima-ratio-446934>
  -  Le testimonianze «Il telefono continua a squillare, qui siamo come una famiglia» <https://www.cdt.ch/news/ticino/il-telefono-continua-a-squillare-qui-siamo-come-una-famiglia-446960>
  -  Curiosità Santa Lucia non è il giorno più corto: a Bellinzona il tramonto più precoce è oggi <https://www.cdt.ch/news/ticino/santa-lucia-non-e-il-giorno-piu-corto-a-bellinzona-il-tramonto-piu-precoce-e-oggi-446955>
  -  La reazione Caso Zali, la Lega: «Ma i danni chi li ripaga?» <https://www.cdt.ch/news/ticino/caso-zali-la-lega-ma-i-danni-chi-li-ripaga-446958>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items cdt-ch-ticino`
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.ots.at/ · recipe `extract https://www.ots.at/presseaussendung/OTS_20260930_OTS0034/wien-datensicherheit-hat-hohen-stellenwert-sicherheitsluecke-umgehend-geschlossen`
notes … newest releases (about 3 h), so a 168 h lookback sweep is impossible through it. | 2026-11-03 (S2): the feed holds only about 3 h of releases, so a 145 h lookback is impossible, and the sampled content is party-political press releases; consider retiring. | 2026-11-25 intel fire (v4.25): the feed holds only hours to about 1.5 days, so a 146 to 168 h lookback cannot be swept; retirement candidate.

## cyberattaque-org — Cyberattaque.org [standard/active, rotation, lookback 26 h, webfetch, rel C, health webfetch-only: read it with `WebFetch`]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: failed — feed unreadable: direct=(Connection reset by peer), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …tion (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-11 2026-12-11 (2026-12-11T0355Z-intel): the feed and every article page reset the connection on url --direct and fail on extract; WebFetch with the outbound-links template reads the feed and article pages, so fetch_method is webfetch.

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 26 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

## govcert-at — GovCERT Austria [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.govcert.gv.at/en/
notes …-tier source 'cert-at'. fetch_method corrected to webfetch. Not demoted: a content-model correction, not a transport failure. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## lab52 — Lab52 (S2 Grupo) [standard/active, rotation, lookback 26 h, rss, rel B]
url https://lab52.io/blog/ · feed https://lab52.io/blog/feed/
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: HTTP 422 — generate a n)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …4). | 2026-12-06 (2026-12-06T1406Z-audit) still unreachable on every transport: the container's direct reads reset and WebFetch gets HTTP 503 from the origin, as since 2026-12-03. Kept active because the outage is on the publisher's side; the next audit demotes it if the blog is still down, and until then a Lab52 report reaches the fires through the outlets that relay it (WebSearch site:lab52.io).

## parlament-ch-odata — Swiss Parliament web service (Curia Vista business items, OData) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://ws.parlament.ch/odata.svc/Business · recipe `url --direct https://ws.parlament.ch/odata.svc/Business?$filter=Language%20eq%20'DE'%20and%20substringof('Cyber',Title)&$orderby=SubmissionDate%20desc&$top=5&$format=json&$select=Title,SubmissionDate,BusinessShortNumber`
notes …oot answers the probe with nothing readable. | 2026-12-03 (platform review): one affair's status, status date and texts: url --direct "https://ws.parlament.ch/odata.svc/Business?$filter=ID%20eq%20<AffairId>%20and%20Language%20eq%20'DE'&$format=json" (from the demoted duplicate parlament-ch-curia-vista-odata, 2026-10-03T0404Z-intel). A $select clause on that query timed out, the plain filter works.

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press is in `slice.S4.md` § Home-country press sweep: read it for public-body, authority and policy stories before your own `news-search`, and claim a story before you drill it.

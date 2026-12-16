# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (the planner's press sweep closing `slice.S4.md` first, then `news-search` in DE/FR/IT for a named lead or a term it lacks)? What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 53 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-07 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 8 unseen in-window item(s)
  - 2026-12-15 EU-Abgeordnete nehmen Banken und Plattformen bei Zahlungsbetrug in die Pflicht <https://www.heise.de/news/EU-Parlament-beschliesst-neue-Regeln-gegen-Zahlungsbetrug-11562073.html>
  - 2026-12-15 Windows-Updates: Hotpatching-Maschinen erhalten ungeplantes Update <https://www.heise.de/news/Windows-Updates-Hotpatching-Maschinen-erhalten-ungeplantes-Update-11561474.html>
  - 2026-12-15 Angreifer fälschten über 100 Marken durch Exchange-Online-Spoofing-Lücke <https://www.heise.de/news/Angreifer-faelschten-ueber-100-Marken-durch-Exchange-Online-Spoofing-Luecke-11561019.html>
  - 2026-12-15 UEFI-Zwang: Microsoft wirft Legacy-BIOS-Unterstützung über Bord <https://www.heise.de/news/Microsoft-wirft-Legacy-BIOS-Unterstuetzung-ueber-Bord-11560829.html>
  - 2026-12-15 FreeBSD 15.2: 10 GBit/s mit Realtek – ohne Zusatzpaket <https://www.heise.de/news/FreeBSD-15-2-ist-da-11560817.html>
  - 2026-12-15 Microsoft verpennt Support-Ende und deinstalliert MS365-App-Updates <https://www.heise.de/news/Microsoft-verpennt-Support-Ende-und-deinstalliert-MS365-App-Updates-11560791.html>
  - 2026-12-15 Microsoft-Lücke: Angreifer dringen bei Atomforschern und NASA ein <https://www.heise.de/news/Microsoft-Luecke-Angreifer-dringen-bei-Atomforschern-und-NASA-ein-11560763.html>
  - 2026-12-15 300 Server offline: Schlag gegen Ransomwarebande Akira <https://www.heise.de/news/300-Server-offline-Schlag-gegen-Ransomwarebande-Akira-11560735.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 10 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-15 Bacs verzeichnet Rekord bei Meldungen zu Cyberangriffen <https://www.inside-it.ch/bacs-verzeichnet-rekord-bei-meldungen-zu-cyberangriffen-20261215>
  - 2026-12-15 Kantone nehmen nach Cyberangriff Fischerei- und Jagdverwaltung vom Netz <https://www.inside-it.ch/kantone-nehmen-nach-cyberangriff-fischerei-und-jagdverwaltung-vom-netz-20261215>
  - 2026-12-15 MS Direct holt neuen CTO <https://www.inside-it.ch/ms-direct-holt-neuen-cto-20261215>
  - 2026-12-15 Black Forest Labs kauft Zürcher Mimic Robotics <https://www.inside-it.ch/black-forest-labs-kauft-zuercher-mimic-robotics-20261215>
  - 2026-12-15 Basler Regierung nimmt Stellung zu Citysoftnet <https://www.inside-it.ch/basler-regierung-nimmt-stellung-zu-citysoftnet-20261215>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items inside-it-ch`
notes …NEXT_DATA__ JSON. | 2026-11-07 run 2026-11-07T0256Z-intel: article bodies come from `url --direct <article>` (full text in the embedded __NEXT_DATA__ JSON); `extract` cuts the body off at the paywall.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26w50 de <https://www.bacs.admin.ch/de/26w50-de>
notes …le bacs.admin.ch German sitemap (about 980 pages) also holds the warning pages of ncsc-ch-incidents, so a new page lists under both records. Press releases are on news.admin.ch (newnsb) and not in it.

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26w50 de <https://www.bacs.admin.ch/de/26w50-de>
notes …nce (slug titles, take each page's date from the page). The first read only records the pages. The same sitemap as ncsc-ch-focus (a new page lists under both): warnings live at /de/warnung-<topic>-de.

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.bacs.admin.ch/de/medienmitteilungen --prefix https://www.bacs.admin.ch/de/nsb?id=`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## ccn-cert-es — CCN-CERT (Spain) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://www.ccn.cni.es/es/actualidad-ccn · feed https://www.ccn.cni.es/es/actualidad-ccn?format=feed&type=atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 El CCN pone a disposición de la Administración pública y de las empresas nuevos recursos sobre acreditación de sistemas que manejan información clasificada <https://www.ccn.cni.es/es/actualidad-ccn/1425-el-ccn-pone-a-disposicion-de-la-administracion-publica-y-de-las-empresas-nuevos-recursos-sobre-acreditacion-de-sistemas-que-manejan-informacion-clasificada>
notes … cadence ~2 in Sept 2026 (AL 08/26 15 Sep, AL 09/26 28 Sep) with other CCN news in between; CERT-only content on the challenged host (technical reports, IA) stays reader-only. (2026-09-29T2134Z-audit)

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 26 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 8 unseen in-window item(s)
  - 2026-12-15 Risolte vulnerabilità in prodotti JetBrains <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-jetbrains-7> [covered? jetbrains → 2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858 (publisher not cited, dated after its last update)]
  - 2026-12-15 Risolta vulnerabilità in Veeam Recovery Orchestrator <https://www.acn.gov.it/portale/w/risolta-vulnerabilita-in-veeam-recovery-orchestrator>
  - 2026-12-15 Aggiornamenti di sicurezza Apple <https://www.acn.gov.it/portale/w/aggiornamenti-di-sicurezza-apple-23>
  - 2026-12-15 Risolte vulnerabilità in TYPO3 CMS <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-typo3-cms>
  - 2026-12-15 Risolte vulnerabilità in prodotti Progress <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-progress>
  - 2026-12-15 Risolte vulnerabilità in MIT Kerberos <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-mit-kerberos>
  - 2026-12-15 Risolte vulnerabilità in Apache Airflow e OFBiz <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-apache-airflow-e-ofbiz>
  - 2026-12-15 Risolte vulnerabilità in Trellix HX Console <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-trellix-hx-console>
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-15 Google Chrome bloque les clés P-256 dès mars 2027 <https://dcod.ch/2026/12/15/google-chrome-certificats-p256-mars-2027/>
  - 2026-12-15 Anthropic interdit d’utiliser Claude pour contourner le chiffrement <https://dcod.ch/2026/12/15/anthropic-claude-chiffrement-infrastructures/>
  - 2026-12-15 Cyberattaques : 12 piratages d’ampleur du 15 décembre 2026 (dont LG Energy Solution) <https://dcod.ch/2026/12/15/cyberattaques-15-decembre-2026/>
  - 2026-12-15 Expresso du 15 décembre : Europol cible le rançongiciel Akira <https://dcod.ch/2026/12/15/expresso-15-decembre-2026/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## kudelski-security — Kudelski Security Research [standard/active, new, lookback 26 h, bridge, rel B]
url https://kudelskisecurity.com/research-blog · recipe `sitemap https://kudelskisecurity.com/sitemap.xml --prefix https://kudelskisecurity.com/research/`
probe: new, 8 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-15 advisory microsoft exchange server critical xss zero day via owa md <https://kudelskisecurity.com/research/advisory---microsoft-exchange-server-critical-xss-zero-day-via-owa-md> [covered? microsoft exchange server → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693 (publisher not cited, dated after its last update)]
  - 2026-12-15 cisco secure email gateway anti spam engine code injection leading to unauthenticated rce <https://kudelskisecurity.com/research/cisco-secure-email-gateway-anti-spam-engine-code-injection-leading-to-unauthenticated-rce> [covered? cisco secure email gateway → 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-15 critical wp rocket plugin flaw allows unauthenticated remote code execution under active attack <https://kudelskisecurity.com/research/critical-wp-rocket-plugin-flaw-allows-unauthenticated-remote-code-execution-under-active-attack>
  - 2026-12-15 cve 2026 139281 linux kernel netfilter conntrack ipv6 fragment firewall bypass md <https://kudelskisecurity.com/research/cve-2026-139281-linux-kernel-netfilter-conntrack-ipv6-fragment-firewall-bypass-md>
  - 2026-12-15 f5 big ip apm vdi eval injection leading to unauthenticated rce <https://kudelskisecurity.com/research/f5-big-ip-apm-vdi-eval-injection-leading-to-unauthenticated-rce> [covered? f5 big ip → 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution (publisher not cited, dated after its last update)]
  - 2026-12-15 fortinet fortimanager and fortianalyzer unauthenticated code execution <https://kudelskisecurity.com/research/fortinet-fortimanager-and-fortianalyzer---unauthenticated-code-execution> [covered? fortinet fortimanager → 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer (publisher not cited, dated after its last update)]
  - 2026-12-15 iis2bleed <https://kudelskisecurity.com/research/iis2bleed>
  - 2026-12-15 nemesiis <https://kudelskisecurity.com/research/nemesiis>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 26 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 19 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-15 Cyberattaques contre 700 supermarchés : l'UE sanctionne une unité iranienne <https://www.lemondeinformatique.fr/cybersecurite-conformite/cyberattaques-contre-700-supermarches-l-ue-sanctionne-une-unite-iranienne>
  - 2026-12-15 iLovePDF victime d'une fuite de données après une intrusion <https://www.lemondeinformatique.fr/cybersecurite-conformite/ilovepdf-victime-d-une-fuite-de-donnees-apres-une-intrusion>
  - 2026-12-15 La cybersécurité reste un point faible des TPE-PME françaises <https://www.lemondeinformatique.fr/cybersecurite-conformite/la-cybersecurite-reste-un-point-faible-des-tpe-pme-francaises>
  - 2026-12-15 Proton lance Lumo Code, un agent IA open source pour les développeurs <https://www.lemondeinformatique.fr/poste-travail/proton-lance-lumo-code-un-agent-ia-open-source-pour-les-developpeurs>
  - 2026-12-15 Les puces mémoire attendues en baisse à partir de 2028 <https://www.lemondeinformatique.fr/infrastructure-cloud/les-puces-memoire-attendues-en-baisse-a-partir-de-2028>
  - 2026-12-15 Cloudflare veut rapprocher ses infrastructures des entreprises pour faire tourner les agents IA <https://www.lemondeinformatique.fr/donnees-ia/cloudflare-veut-rapprocher-ses-infrastructures-des-entreprises-pour-faire-tourner-les-agents-ia>
  - … 13 more: `python3 tools/plan_sweep.py <run-id> --items le-monde-info`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ncsc-ie — NCSC Ireland [standard/active, new, lookback 26 h, rss, rel A]
url https://www.ncsc.gov.ie/news/ · feed https://www.ncsc.gov.ie/news/alerts.rss
probe: new, 2 unseen in-window item(s)
  - 2026-12-15 Critical Vulnerability in DrayTek (CVE-2026-151937) <https://www.ncsc.gov.ie/pdfs/2612150283_CVE-2026-151937.pdf>
  - 2026-12-15 Critical Vulnerabilities in Trellix HX Console (CVE-2026-13403,CVE-2026-107101,CVE-2026-107105) <https://www.ncsc.gov.ie/pdfs/2612150220_Trellix_Multiple_CVEs.pdf>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 8 unseen in-window item(s), 1 already cited
  - 2026-12-15 Über 16'000 IIS-Dienste in der Schweiz im Internet erreichbar <https://www.netzwoche.ch/news/2026-12-15/ueber-16000-iis-dienste-in-der-schweiz-im-internet-erreichbar>
  - 2026-12-15 Black Forest Labs übernimmt Zürcher Robotik-Start-up Mimic Robotics <https://www.netzwoche.ch/news/2026-12-15/black-forest-labs-uebernimmt-zuercher-robotik-start-up-mimic-robotics>
  - 2026-12-15 Schweizer Behörden beteiligen sich an internationalem Schlag gegen Hackergruppe Akira <https://www.netzwoche.ch/news/2026-12-15/schweizer-behoerden-beteiligen-sich-an-internationalem-schlag-gegen-hackergruppe>
  - 2026-12-15 Stau auf der A-Pinguin <https://www.netzwoche.ch/netzwitzig/2026-12-15/stau-auf-der-a-pinguin>
  - 2026-12-15 Update: Ransomware-Gruppe veröffentlicht mutmassliche Nestlé-Daten <https://www.netzwoche.ch/news/2026-12-08/cyberkriminelle-nehmen-nestle-ins-visier>
  - 2026-12-15 ABB baut europäische Produktion für Rechenzentren und Elektrifizierung aus <https://www.netzwoche.ch/news/2026-12-15/abb-baut-europaeische-produktion-fuer-rechenzentren-und-elektrifizierung-aus>
  - 2026-12-15 Swica meldet IT-Sicherheitsvorfall <https://www.netzwoche.ch/news/2026-12-15/swica-meldet-it-sicherheitsvorfall>
  - 2026-12-15 Das sind die Pläne der Schweizer CIOs für 2027 <https://www.netzwoche.ch/news/2026-12-15/das-sind-die-plaene-der-schweizer-cios-fuer-2027>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-15T14:30Z: read the listing for what the source published between the lookback start and then
  - 2026-12-15 Dutch government sets aside €10 million to help households in hidden energy poverty <https://nltimes.nl/2026/12/15/dutch-government-sets-aside-eur10-million-help-households-hidden-energy-poverty>
  - 2026-12-15 Dutch Senate approves 2027 tax plan and revised Box 3 asset tax <https://nltimes.nl/2026/12/15/dutch-senate-approves-2027-tax-plan-revised-box-3-asset-tax>
  - 2026-12-15 Netherlands joins €2.5 billion European order for Patriot missiles <https://nltimes.nl/2026/12/15/netherlands-joins-eur25-billion-european-order-patriot-missiles>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## openssf-policy — OpenSSF Policy [standard/candidate, new, lookback 26 h, rss, rel C]
url https://openssf.org/policy/ · feed https://openssf.org/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-15 Why upstream-downstream collaboration is critical for the CRA to succeed | Tech Talk <https://openssf.org/policy/2026/12/15/why-upstream-downstream-collaboration-is-critical-for-the-cra-to-succeed-tech-talk/>
  - 2026-12-15 What’s in the SOSS? Podcast #79 – S3E31 2026 Year End Wrap Up: The Guest Who Changed Your Mind <https://openssf.org/podcast/2026/12/15/whats-in-the-soss-podcast-79-s3e31-2026-year-end-wrap-up-the-guest-who-changed-your-mind/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.swisscybersecurity.net/ · feed https://www.swisscybersecurity.net/rss.xml
probe: new, 5 unseen in-window item(s), 1 already cited
  - 2026-12-15 Über 16'000 IIS-Dienste in der Schweiz im Internet erreichbar <https://www.swisscybersecurity.net/news/2026-12-15/ueber-16000-iis-dienste-in-der-schweiz-im-internet-erreichbar>
  - 2026-12-15 Schweizer Behörden beteiligen sich an internationalem Schlag gegen Hackergruppe Akira <https://www.swisscybersecurity.net/news/2026-12-15/schweizer-behoerden-beteiligen-sich-an-internationalem-schlag-gegen-hackergruppe>
  - 2026-12-15 Stau auf der A-Pinguin <https://www.swisscybersecurity.net/netzwitzig/2026-12-15/stau-auf-der-a-pinguin>
  - 2026-12-15 Update: Ransomware-Gruppe veröffentlicht mutmassliche Nestlé-Daten <https://www.swisscybersecurity.net/news/2026-12-08/cyberkriminelle-nehmen-nestle-ins-visier>
  - 2026-12-15 Swica meldet IT-Sicherheitsvorfall <https://www.swisscybersecurity.net/news/2026-12-15/swica-meldet-it-sicherheitsvorfall>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## us-treasury-ofac — US Treasury OFAC — Recent Actions [standard/active, new, lookback 26 h, bridge, rel A]
url https://ofac.treasury.gov/recent-actions · recipe `sitemap https://ofac.treasury.gov/recent-actions --prefix https://ofac.treasury.gov/recent-actions/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Cyber-related Designations <https://ofac.treasury.gov/recent-actions/20261215>
notes …orm review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the recent-actions listing read as an undated sitemap (15 actions per page). Its rss.xml stops in April.

## zataz — ZATAZ.COM [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-15 Cyberattaques et cybercriminalité en 2026 dans le monde, le bilan d’une année noire <https://www.zataz.com/retrospective-2026-cybercriminalite/>
  - 2026-12-15 NIS2 et fuites de données : ce que change le texte <https://www.zataz.com/nis2-et-fuites-de-donnees-ce-que-change-le-texte/>
  - 2026-12-15 Une vidéo pornographique publiée sur l’ENT d’un collège <https://www.zataz.com/ecole-outil-video/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## anssi-cyber-gouv-actualites — ANSSI (cyber.gouv.fr actualités) [standard/active, new, lookback 26 h, bridge, rel A]
url https://cyber.gouv.fr/actualites/ · recipe `sitemap https://cyber.gouv.fr/sitemap.xml --prefix https://cyber.gouv.fr/actualites/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-15 appel a projets technologies cyber critiques <https://cyber.gouv.fr/actualites/appel-a-projets-technologies-cyber-critiques/>
notes …re treating it as new. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## europol-newsroom — Europol newsroom [standard/active, new, lookback 26 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 1 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging, 1 triaged and dropped by an earlier fire (`--items europol-newsroom` lists them)
  -  One security in focus: Europol announces its 2026 photo competition winner <https://www.europol.europa.eu/media-press/newsroom/news/one-security-in-focus-europol-announces-its-2026-photo-competition-winner>
notes …l --direct <item>` and its datePublished give them. | 2026-11-16 (intel): recipe confirmed. Item dates come from `url --direct <item URL>` (datePublished); the body is in window.SERVER_DATA node.body.

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 4 unseen in-window item(s)
  - 2026-12-15 Vodafone Ziggo: Zahlreiche Modems durch Cyberangriff dauerhaft zerstört <https://www.golem.de/news/vodafone-ziggo-zahlreiche-modems-durch-cyberangriff-dauerhaft-zerstoert-2612-216393.html>
  - 2026-12-15 Angriffe mit NemesIIS: Über 80 Windows-Server von US-Behörden kompromittiert <https://www.golem.de/news/angriffe-mit-nemesiis-ueber-80-windows-server-von-us-behoerden-kompromittiert-2612-216385.html>
  - 2026-12-15 Mailbird Next: Malware per Update an Windows-Systeme verteilt <https://www.golem.de/news/mailbird-next-malware-per-update-an-windows-systeme-verteilt-2612-216378.html>
  - 2026-12-15 Anzeige: KI-Souveränität zwischen Cloud und eigener Infrastruktur <https://www.golem.de/news/anzeige-ki-souveraenitaet-zwischen-cloud-und-eigener-infrastruktur-2612-216349.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-15 La fribourgeoise Beecy, du conseil de proximité aux applications métiers <https://www.ictjournal.ch/articles/2026-12-15/la-fribourgeoise-beecy-du-conseil-de-proximite-aux-applications-metiers>
  - 2026-12-15 ChatGPT prend le contrôle des applications sur Mac, y compris à la voix <https://www.ictjournal.ch/news/2026-12-15/chatgpt-prend-le-controle-des-applications-sur-mac-y-compris-a-la-voix>
  - 2026-12-15 La Suisse participe à une opération internationale contre le groupe Akira <https://www.ictjournal.ch/news/2026-12-15/la-suisse-participe-a-une-operation-internationale-contre-le-groupe-akira>
  - 2026-12-15 TVH Consulting renforce sa présence en Suisse en rachetant le genevois Delphisoft <https://www.ictjournal.ch/news/2026-12-15/tvh-consulting-renforce-sa-presence-en-suisse-en-rachetant-le-genevois-delphisoft>
  - 2026-12-15 Les fournisseurs d'énergie suisses unissent leurs forces contre les cybermenaces <https://www.ictjournal.ch/news/2026-12-15/les-fournisseurs-denergie-suisses-unissent-leurs-forces-contre-les-cybermenaces>
notes …. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Die Polizei geht in einer grossen Aktion gegen die berüchtigte Hackergruppe Akira vor. Auch dank der Schweiz kommt es zu einer Verhaftung <https://www.nzz.ch/schweiz/die-polizei-geht-in-einer-grossen-aktion-gegen-die-beruechtigte-hackergruppe-akira-vor-auch-dank-der-schweiz-kommt-es-zu-einer-verhaftung-ld.10092992>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 46 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-15 Zunehmender Einsatz von KI – Bund verzeichnet im November Rekord bei den Cyberangriffen <https://www.srf.ch/news/wirtschaft/zunehmender-einsatz-von-ki-bund-verzeichnet-im-november-rekord-bei-den-cyberangriffen>
  - 2026-12-15 Schlag gegen Cyber-Erpresser – Wer steckt hinter der Hackergruppe Akira? <https://www.srf.ch/news/international/schlag-gegen-cyber-erpresser-wer-steckt-hinter-der-hackergruppe-akira>
  - 2026-12-16 Fall Pretti – Nach tödlichen Schüssen in Minnesota: US-Beamter angeklagt <https://www.srf.ch/news/international/usa/fall-pretti-nach-toedlichen-schuessen-in-minnesota-us-beamter-angeklagt>
  - 2026-12-16 Krieg in der Ukraine – Bericht: Selenski bei Kriegsende bereit zum Rücktritt <https://www.srf.ch/news/international/ukraine/krieg-in-der-ukraine-bericht-selenski-bei-kriegsende-bereit-zum-ruecktritt>
  - 2026-12-15 Krieg im Nahen Osten – Israels neue Regierung und EU hoffen auf einen Neuanfang <https://www.srf.ch/news/international/nahost/krieg-im-nahen-osten-israels-neue-regierung-und-eu-hoffen-auf-einen-neuanfang>
  - … 41 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 10 unseen in-window item(s)
  - 2026-12-15 ESA-Rat auf Ministerebene legt den Kurs für die Zukunft der Weltraumexploration fest <https://www.admin.ch/de/newnsb/U8NlZ4h1glA2>
  - 2026-12-15 Übergabe der Beglaubigungsschreiben <https://www.admin.ch/de/newnsb/a4vpGU8tnECg>
  - 2026-12-15 Truppenübung bestätigt Funktionsfähigkeit der Neuen Digitalisierungsplattform <https://www.admin.ch/de/newnsb/tN0TC-1HjdG9>
  - 2026-12-15 F-35A-Beschaffung: Offset-Projekte stärken sicherheitsrelevante Technologien in der Schweiz <https://www.admin.ch/de/newnsb/TpNoKrEl6xvR>
  - 2026-12-15 Neuerungen im Strassenverkehr 2027 <https://www.admin.ch/de/newnsb/46uUvR4SByll>
  - 2026-12-15 Die Schweiz ist 2027 am EU-Programm Erasmus+ assoziiert <https://www.admin.ch/de/newnsb/QgsBY3QXtZfB>
  - 2026-12-15 Expertinnen und Experten aus EU- und NATO-Staaten sowie der Schweiz gemeinsam in einem Kurs zum Krisenmanagement <https://www.admin.ch/de/newnsb/JbEtyzqGGR9Z>
  - 2026-12-15 Reifenabrieb: Atmosphäre verteilt mehr Reifenpartikel als angenommen <https://www.admin.ch/de/newnsb/ZqUy9fkA2wFp>
  - 2026-12-15 Produzenten- und Importpreisindex steigt im November um 0,4% <https://www.admin.ch/de/newnsb/7ncq-RqsHac4>
  - 2026-12-15 terra cognita 42: Demokratie und Bürgerrechte in der Migrationsgesellschaft Schweiz <https://www.admin.ch/de/newnsb/hN5Ff65lLdap>
notes …e not cyber items, so content_scope is general-news. | 2026-12-02 2026-12-02 (intel run): promoted candidate to active, sources.promotion_due (cited by published entries from at least 3 distinct runs)

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-15 Synology DP340 : comment sauvegarder Proxmox VE avec ActiveProtect ? <https://www.it-connect.fr/synology-dp340-sauvegarde-proxmox-ve-activeprotect/> [covered? synology → 2026-11-22/synology-dsm-oauth-api-cve-2026-120382-unauth-file-write (publisher not cited, dated after its last update)]
  - 2026-12-15 Hotd0g : cette faille zero-day permet à une app iPhone d’accéder aux données des autres applications <https://www.it-connect.fr/hotd0g-faille-zero-day-ios-iphone/>
  - 2026-12-15 Microsoft Teams : Rusty Teams, le client open source qui tourne même sous Linux <https://www.it-connect.fr/rusty-teams-client-teams-open-source-rust/>
  - 2026-12-15 L’opération Dystopia frappe le ransomware Akira : plus de 300 serveurs saisis et un suspect arrêté <https://www.it-connect.fr/akira-ransomware-operation-dystopia/>
  - 2026-12-15 Faille Vite (CVE-2026-140097) : une porte dérobée cible les accès Claude Code et Codex <https://www.it-connect.fr/faille-vite-cve-2026-140097-porte-derobee-claude-code/> [covered? CVE-2026-140097 → 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads (publisher not cited, dated after its last update)]
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## transluce — Transluce (agent-activity research) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://transluce.org/agent-activity · recipe `sitemap https://transluce.org/sitemap.xml`
probe: new, 1 unseen in-window item(s) — an earlier fire's probe listed every unseen page: each lastmod moved on an old page, a revision or a re-save, so open one only where a revision would matter (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-15 barriers <https://transluce.org/barriers> [listed before: its lastmod moved, not a new post]
notes …thing by the next audit. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the sitemap lists 71 pages with lastmod (newest 2026-12-05).

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 13 unseen in-window item(s)
  - 2026-12-15 A Crans-Montana, 96 lieux ont été contrôlés après le drame du "Constellation" <https://www.rts.ch/info/regions/valais/2026/article/drame-du-constellation-96-lieux-controles-a-crans-montana-29449546.html?rts_source=rss_t>
  - 2026-12-15 Au CHUV, la baisse annoncée des subventions cantonales ravive la colère d'un personnel à bout <https://www.rts.ch/info/regions/vaud/2026/article/chuv-6-millions-de-subventions-en-moins-colere-du-personnel-29449353.html?rts_source=rss_t>
  - 2026-12-15 Les plus de 21'000 francs d'argent public pour fêter la cheffe de la police font jaser à Genève <https://www.rts.ch/info/regions/geneve/2026/article/geneve-21-000-francs-d-argent-public-pour-feter-la-cheffe-de-la-police-29449288.html?rts_source=rss_t>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 4 unseen in-window item(s)
  - 2026-12-15 Schweizer Kinderhilfe im Westjordanland stösst auf Blockaden und Gewalt <https://www.swissinfo.ch/ger/internationale-zusammenarbeit/schweizer-kinderhilfe-im-westjordanland-st%c3%b6sst-auf-blockaden-und-gewalt/92543920?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-15 Gute Leute statt Organigramme: Der engste Kreis der Bundesräte <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/gute-leute-statt-organigramme-der-engste-kreis-der-bundesr%c3%a4te/92538935?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-15 Warum ein Schweizer Friedensforum zwischen Armenien und Aserbaidschan nicht zustande kam <https://www.swissinfo.ch/ger/aussenpolitik/warum-ein-schweizer-friedensforum-zwischen-armenien-und-aserbaidschan-nicht-zustande-kam/92513950?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items swissinfo-ger`
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## nextgov-fcw — Nextgov/FCW (US federal cybersecurity reporting) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.nextgov.com/cybersecurity/ · feed https://www.nextgov.com/rss/cybersecurity/
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 DHS intelligence arm hunts for aging encryption as AI advances rattle officials <https://www.nextgov.com/cybersecurity/2026/12/dhs-intelligence-arm-hunts-aging-encryption-ai-advances-rattle-officials/417795/>
notes … probed. | 2026-11-21 (2026-11-21T0355Z-intel): S4: `feed https://www.nextgov.com/rss/cybersecurity/ 15` returns dated items and `extract` reads articles; rss_url set and fetch_method switched to rss.

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 151 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-15 Geleakter Britischer Botschafterbericht: Trump eher «angry bird» als «lame duck» <https://www.cash.ch/news/top-news/geleakter-britischer-botschafterbericht-trump-eher-angry-bird-als-lame-duck-993128>
  - 2026-12-15 Munich Re und Töchter fahren Systeme nach Hackerangriffen weiter hoch <https://www.cash.ch/news/munich-re-und-tochter-fahren-systeme-nach-hackerangriffen-weiter-hoch-993009>
  - 2026-12-16 Streit bei Skigebietbetreiber Vail: Ex-Disney-CEO scheitert vorerst <https://www.cash.ch/news/streit-bei-skigebietbetreiber-vail-ex-disney-ceo-scheitert-vorerst-993166>
  - 2026-12-15 Aktien New York Schluss: Jahresendverkauf geht weiter <https://www.cash.ch/news/aktien-new-york-schluss-jahresendverkauf-geht-weiter-993155>
  - 2026-12-15 Huang-Affäre belastet Nvidia weiter - Kurs halbiert seit Oktober <https://www.cash.ch/news/huang-affare-belastet-nvidia-weiter-kurs-halbiert-seit-oktober-993154>
  - … 146 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen · recipe `sitemap https://www.bs.ch/medienmitteilungen --prefix https://www.bs.ch/medienmitteilungen/`
probe: new, 7 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Drei Masernfälle in der Region Basel Gesundheitsdepartement In der Region Basel traten in den letzten Tagen drei Masernfälle auf. Eine kürzlich erkrankte Person hielt sich dabei in mehreren Spitälern <https://www.bs.ch/medienmitteilungen/gd/2026-drei-masernfaelle-der-region-basel>
  -  Massnahmenpaket zur Bekämpfung sexualisierter Gewalt Regierungsrat Der Regierungsrat unterbreitet dem Grossen Rat ein Massnahmenpaket zur Bekämpfung von sexualisierter Gewalt und beantragt dafür die B <https://www.bs.ch/medienmitteilungen/2026-massnahmenpaket-zur-bekaempfung-sexualisierter-gewalt>
  -  Aja Huber wird neue Leiterin des Bau- und Gastgewerbeinspektorats Bau- und Verkehrsdepartement Die Architektin Aja Huber übernimmt per 1. März 2027 die Leitung des Bau- und Gastgewerbeinspektorats (BG <https://www.bs.ch/medienmitteilungen/bvd/2026-aja-huber-wird-neue-leiterin-des-bau-und-gastgewerbeinspektorats>
  -  Kurzmitteilungen aus der Regierungsrats-Sitzung (Bulletin) Regierungsrat Der Regierungsrat hat … 15.12.2026 – 14:00 Uhr <https://www.bs.ch/medienmitteilungen/2026-kurzmitteilungen-aus-der-regierungsrats-sitzung-bulletin-35>
  -  Unterstützung durch den Swisslos-Fonds Regierungsrat Der Regierungsrat hat für verschiedene Projekte Swisslos-Fonds-Mittel in Höhe von insgesamt 533'000 Franken bewilligt. 15.12.2026 – 14:00 Uhr <https://www.bs.ch/medienmitteilungen/2026-unterstuetzung-durch-den-swisslos-fonds-26>
  -  Wiederholter Vandalismus am Notfalltreffpunkt Bruderholz Justiz- und Sicherheitsdepartement Innerhalb von sechs Wochen wurde der Elektrokasten der Notrufsäule am Notfalltreffpunkt Bruderholz an der Br <https://www.bs.ch/medienmitteilungen/jsd/2026-wiederholter-vandalismus-am-notfalltreffpunkt-bruderholz>
  -  Kanton erleichtert den frühzeitigen Umstieg von Gas auf Strom Regierungsrat Der Regierungsrat hat eine Teilrevision der Verordnung betreffend Entschädigungen und Beiträge aufgrund der Einstellung der <https://www.bs.ch/medienmitteilungen/2026-kanton-erleichtert-den-fruehzeitigen-umstieg-von-gas-auf-strom>
notes …ct` per item (S2). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the listing's release links read as an undated sitemap (24 items).

## vd-ch-press-releases — Etat de Vaud (communiqués de presse) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud · recipe `sitemap https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud --prefix https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Le Conseil d’Etat se félicite de l’ouverture d’un dialogue ciblé entre la Suisse et le Comité International Olympique <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/le-conseil-detat-se-felicite-de-louverture-dun-dialogue-cible-entre-la-suisse-et-le-comite-international-olympique>
  -  Elisa Dell’Ambrogio désignée future directrice de la Bibliothèque cantonale et universitaire – Lausanne <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/elisa-dellambrogio-designee-future-directrice-de-la-bibliotheque-cantonale-et-universitaire-lausanne>
notes …e landing teasers). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the communiqués listing read as an undated sitemap (10 per page).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 4 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Mit Traktoren durch Potsdam Biobauern protestieren gegen Förderungs-Stopp in Brandenburg <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-potsdam-bio-landwirte-protest.html>
  -  Umstrittener Umbau in Berlin-Mitte Baumfällungen in der Torstraße starten frühestens Mitte Februar <https://www.rbb24.de/politik/beitrag/2026/12/berlin-mitte-torstrasse-baumfaellungen-fruehestens-februar-2027.html>
  -  Oberverwaltungsgericht Berlin und Brandenburg richten Asyldokumentationsstelle ein <https://www.rbb24.de/politik/beitrag/2026/12/asyldokumentationsstelle-wird-eingerichtet.html>
  -  Ein Euro pro Nacht Neuruppin führt Abgabe für Übernachtungsgäste ein <https://www.rbb24.de/politik/beitrag/2026/12/neuruppin-ostprignitz-ruppin-tourismus-steuer-uebernachtung.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 32 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items tagesschau` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-15 Bedrohung durch Cybersabotage: Kommunen oft ungeschützt am Netz <https://www.tagesschau.de/investigativ/report-mainz/kommunen-cyberangriffe-100.html>
  - 2026-12-16 ICE-Beamter angeklagt, der tödliche Schüsse auf Alex Pretti abgab <https://www.tagesschau.de/ausland/amerika/ice-anklage-pretti-100.html>
  - 2026-12-16 Kuba will mehr als 700 Gefangene begnadigen <https://www.tagesschau.de/ausland/amerika/kuba-700-gefangene-begnadigung-100.html>
  - 2026-12-16 Krieg gegen die Ukraine: Selenskyj bietet Rücktritt an für Kriegsende <https://www.tagesschau.de/ausland/europa/selenskyj-rueckzug-kriegsende-100.html>
  - … 28 more: `python3 tools/plan_sweep.py <run-id> --items tagesschau`
notes …uns. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## cert-agid — CERT-AGID (Italian public-administration CERT) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://cert-agid.gov.it/news/ · feed https://cert-agid.gov.it/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Falsi solleciti di pagamento via PEC: allegati HTML per distribuire il malware Mintsloader su Windows <https://cert-agid.gov.it/news/falsi-solleciti-di-pagamento-via-pec-allegati-html-per-distribuire-il-malware-mintsloader-su-windows/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## vd-grand-conseil — Etat de Vaud, Grand Conseil (session agendas) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/seance-gc/1033714 · recipe `sitemap https://www.vd.ch/gc/seances-du-grand-conseil --prefix https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Séance du Grand Conseil du mercredi 16 décembre 2026 (sans fin si nécessaire) <https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/seance-gc/1033723>
notes …2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the session listing read as an undated sitemap (257 detail-seance links, newest first).

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 47 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-15 Man uit Hoegaarden veroordeeld voor verspreiden van kinderporno: beschuldigde beweert slachtoffer van hacking te zijn <https://vrtnws.be/p.aDelaLmJO>
  - 2026-12-15 Marc Coucke wil als 'sterkste schouder' meer bijdragen: "Maar dan wel voor de gewone man die meer van zijn loon overhoudt" <https://vrtnws.be/p.vLlQqZKox>
  - 2026-12-15 Wat kost de val van de regering België, en zal Europa ons land dwingen om te besparen? <https://vrtnws.be/p.11pD41aMq>
  - 2026-12-15 Anzegem gaat alle gemeentelijke diensten onderbrengen in vernieuwd Gemeentepunt <https://vrtnws.be/p.bDo0oOaN5>
  - … 43 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 9 unseen in-window item(s)
  - 2026-12-15 Das perfekte Weihnachtsgeschenk für Gamer? Der Evercade Nexus im Test <https://www.watson.ch/digital/reviews/754297403-der-evercade-nexus-im-hardware-test-so-gut-ist-der-neue-handheld>
  - 2026-12-15 iMessage-Probleme, ade? Swisscom schaltet SMS-Nachfolger RCS auch für iPhones frei <https://www.watson.ch/schweiz/digital/730239760-imessage-probleme-ade-swisscom-bringt-sms-nachfolger-rcs-fuer-iphones>
  - 2026-12-15 816 Mails gelöscht: Was passiert, wenn man dem neuen WhatsApp-Monster freie Hand lässt <https://www.watson.ch/digital/international/662155600-unser-test-zeigt-was-das-meta-fell-monster-kann-und-wie-man-es-loswird>
  - 2026-12-15 Neue Rekordwerte: Bund verzeichnete im November so viele Cyberangriffe wie noch nie <https://www.watson.ch/schweiz/digital/954375833-bund-verzeichnet-im-november-neuen-rekord-an-gemeldeten-cyberangriffen>
  - 2026-12-15 EU gibt grünes Licht für Teslas neues Fahrassistenzsystem <https://www.watson.ch/digital/eu/112691015-eu-gibt-gruenes-licht-fuer-teslas-neues-fahrassistenzsystem>
  - 2026-12-15 Diese neue OpenAI-Funktion bringt die Tech-Welt in Aufruhr <https://www.watson.ch/digital/international/989604876-openai-kann-nun-auch-computer-steuern>
  - 2026-12-15 Cyberangriff legt System für Fischerei und Jagd in Schwyz lahm <https://www.watson.ch/digital/datenschutz/255357845-cyberangriff-legt-system-fuer-fischerei-und-jagd-in-schwyz-lahm>
  - 2026-12-15 Feldschlösschen, Swica und ein Grosskonzern: Das sind die neuesten Hacking-Opfer <https://www.watson.ch/digital/datenschutz/793682601-feldschloesschen-swica-und-deloitte-wurden-gehackt>
  - 2026-12-15 KI-Angriffsmaschine Artex: Droht uns die Cyberkalypse? <https://www.watson.ch/schweiz/digital/880829852-ki-angriffsmaschine-warum-nun-taeglich-unternehmen-gehackt-werden> [covered? artex → 2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries (publisher not cited, dated after its last update); artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse (publisher not cited, dated after its last update)]
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 6 unseen in-window item(s)
  - 2026-12-15 Wer war in diesen Spitälern? Kantone suchen mögliche Angesteckte <https://onlinereports.ch/a/masern-in-der-region-baesl-kantone-suchen-kontaktpersonen-aus-drei-spitaelern>
  - 2026-12-15 «Die 58-jährige Baslerin Aja Huber übernimmt ab dem 1. März 2027 die Leitung des Bau- und Gastgewerbeinspektorats (BGI) im Kanton Basel.» <https://onlinereports.ch/a/gelesen-gedacht-bzbaselch-kanton-basel>
  - 2026-12-15 Notrufsäule auf dem Bruderholz zum zweiten Mal demoliert <https://onlinereports.ch/a/notrufsaeule-auf-dem-bruderholz-zum-zweiten-mal-demoliert>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items onlinereports-ch`
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 16 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Gran Consiglio Regge l’alleanza dei partiti borghesi, si va verso l’Ok al Preventivo 2027 <https://www.cdt.ch/news/ticino/regge-lalleanza-dei-partiti-borghesi-si-va-verso-lok-al-preventivo-2027-447340>
  -  Assise criminali Abusi sulla figlia affidataria: l’accusa chiede undici anni <https://www.cdt.ch/news/ticino/abusi-sulla-figlia-affidataria-laccusa-chiede-undici-anni-447316>
  -  Navigazione «Il passaggio dalla SNL alle Fart non è possibile a breve termine» <https://www.cdt.ch/news/ticino/il-passaggio-dalla-snl-alle-fart-non-e-possibile-a-breve-termine-447308>
  -  Sotto la lente Acquisto dell'ex caserma di Losone, si rinegozia il prezzo del 2016 <https://www.cdt.ch/news/ticino/acquisto-dellex-caserma-di-losone-si-rinegozia-il-prezzo-del-2016-447288>
  -  Bellinzonese Cadenazzo, cerca di salvare il cane caduto nella scarpata e resta bloccata <https://www.cdt.ch/news/ticino/cadenazzo-cerca-di-salvare-il-cane-caduto-nella-scarpata-e-resta-bloccata-447296>
  -  Municipi Tresa, Paride De Stefani nominato vice sindaco <https://www.cdt.ch/news/ticino/tresa-paride-de-stefani-nominato-vice-sindaco-447295>
  -  Luganese Massagno riporta il moltiplicatore al 77% <https://www.cdt.ch/news/ticino/massagno-riporta-il-moltiplicatore-al-77-447292>
  -  Ticino Moltiplicatore di Paradiso confermato al 58% <https://www.cdt.ch/news/ticino/moltiplicatore-di-paradiso-confermato-al-58-447286>
  -  Ticino Per Christian Vitta il saluto e la standing ovation dell'aula <https://www.cdt.ch/news/ticino/per-christian-vitta-il-saluto-e-la-standing-ovation-dellaula-447336>
  -  Lugano Omar Wicht, la GISO chiede che lasci anche la Commissione delle petizioni <https://www.cdt.ch/news/ticino/omar-wicht-la-giso-chiede-che-lasci-anche-la-commissione-delle-petizioni-447323>
  -  Il caso Dopo il no alla Fortezza: i cavalieri a Palazzo <https://www.cdt.ch/news/ticino/dopo-il-no-alla-fortezza-i-cavalieri-a-palazzo-447248>
  -  Leventina Le piste di Airolo-Pesciüm danno il via alla stagione invernale il 19 dicembre <https://www.cdt.ch/news/ticino/le-piste-di-airolo-pescium-danno-il-via-alla-stagione-invernale-il-19-dicembre-447270>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items cdt-ch-ticino`
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 82 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items 20min-ch` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-15 Cyberangriff auf Kantone: Fischer und Jäger müssen wieder auf Papier setzen <https://www.20min.ch/story/cyberangriff-auf-kantone-fischer-und-jaeger-muessen-wieder-auf-papier-setzen-103685807>
  - 2026-12-16 «The Show» in Dübendorf: 20 Minuten feiert den Jahresrückblick 2026 <https://www.20min.ch/story/the-show-in-duebendorf-20-minuten-feiert-den-jahresrueckblick-2026-103685326>
  - 2026-12-16 Verheiratete Fussballer: Influencerin erhält Sex-Angebote und Drohungen <https://www.20min.ch/story/verheiratete-fussballer-influencerin-erhaelt-sex-angebote-und-drohungen-103685863>
  - 2026-12-16 Abnehmspritzen und Sehverlust: Was über das Risiko bekannt ist <https://www.20min.ch/story/abnehmspritzen-und-sehverlust-was-ueber-das-risiko-bekannt-ist-103685400>
  - … 78 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 29 h, bridge, rel A]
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

## cyberattaque-org — Cyberattaque.org [standard/active, rotation, lookback 26 h, webfetch, rel C]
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

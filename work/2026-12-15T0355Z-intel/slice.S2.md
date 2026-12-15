# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (the planner's press sweep closing `slice.S4.md` first, then `news-search` in DE/FR/IT for a named lead or a term it lacks)? What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 52 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-07 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 8 unseen in-window item(s)
  - 2026-12-14 Rhysida-Hack: ITDZ kritisiert Crowdstrike-Einsatz der Senatskanzlei <https://www.heise.de/news/Rhysida-Angriff-Berlin-streitet-vier-Monate-danach-weiter-11560535.html>
  - 2026-12-14 Android 18 soll kontaktloses Bezahlen sicherer machen <https://www.heise.de/news/Android-18-soll-kontaktloses-Bezahlen-sicherer-machen-11559908.html>
  - 2026-12-14 Webserver Apache und nginx: Updates stopfen Sicherheitslecks <https://www.heise.de/news/Webserver-Apache-und-nginx-Updates-stopfen-Sicherheitslecks-11559982.html>
  - 2026-12-14 Teils kritische Lücken in Citrix NetScaler und SecurAccess gestopft <https://www.heise.de/news/Citrix-stopft-Sicherheitsluecken-in-NetScaler-und-SecurAccess-11559480.html> [covered? netscaler → 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical (publisher not cited, dated after its last update); netscaler → 2026-12-11/plume-castle-flashhill-bootkit-on-netscaler-and-coldstart (publisher not cited, dated after its last update)]
  - 2026-12-14 EVE Online: Unbekannte greifen mit internem Token Kontodaten ab <https://www.heise.de/news/EVE-Online-Unbekannte-greifen-mit-internem-Token-Kontodaten-ab-11559257.html>
  - 2026-12-14 Kritische Schadcodelücken bedrohen SolarWinds Web Help Desk <https://www.heise.de/news/Kritische-Schadcodeluecken-bedrohen-SolarWinds-Web-Help-Desk-11559229.html>
  - 2026-12-14 WordPress-Plug-in Popup Maker: Hinweis-Feed kompromittiert, Backdoor verteilt <https://www.heise.de/news/WordPress-Plug-in-Popup-Maker-Hinweis-Feed-kompromittiert-Backdoor-verteilt-11559091.html>
  - 2026-12-14 CISA warnt: Angreifer nutzen Vite-Sicherheitslücke aktiv aus <https://www.heise.de/news/Vite-Kritische-Luecke-im-Dev-Server-attackiert-11558937.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 9 unseen in-window item(s)
  - 2026-12-14 Swica meldet Cybervorfall <https://www.inside-it.ch/swica-meldet-cybervorfall-20261214>
  - 2026-12-14 Genf präzisiert Strategie für digitale Souveränität <https://www.inside-it.ch/genf-praezisiert-strategie-fuer-digitale-souveraenitaet-20261214>
  - 2026-12-14 Europol und Fedpol gelingt Schlag gegen Akira-Bande <https://www.inside-it.ch/europol-und-fedpol-gelingt-schlag-gegen-akira-bande-20261214>
  - 2026-12-14 Abacus-Systeme nach Cybervorfall stabilisiert <https://www.inside-it.ch/abacus-systeme-nach-cybervorfall-stabilisiert-20261214>
  - 2026-12-14 Zurich-Chef wittert Wachstumspotenzial bei Cyberversicherungen <https://www.inside-it.ch/zurich-chef-wittert-wachstumspotenzial-bei-cyberversicherungen-20261214>
  - 2026-12-14 Nidwalden revidiert sein Datenschutzgesetz <https://www.inside-it.ch/nidwalden-revidiert-sein-datenschutzgesetz-20261214>
  - 2026-12-14 OpenAI stellt Modell mit Audio- und Videoverständnis vor <https://www.inside-it.ch/openai-stellt-modell-mit-audio-und-videoverstaendnis-vor-20261214>
  - 2026-12-14 Schweizer Energieversorger gründen Cybersicherheitszentrum <https://www.inside-it.ch/schweizer-energieversorger-gruenden-cybersicherheitszentrum-20261214>
  - 2026-12-14 Cyberkriminelle greifen Primarschule Wilen an <https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214>
notes …NEXT_DATA__ JSON. | 2026-11-07 run 2026-11-07T0256Z-intel: article bodies come from `url --direct <article>` (full text in the embedded __NEXT_DATA__ JSON); `extract` cuts the body off at the paywall.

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
probe: new, 2 unseen in-window item(s)
  - 2026-12-14 El CCN actualiza sus guías de criptografía y lanza el sello Quantum Resistant para facilitar la transición a la criptografía postcuántica <https://www.ccn.cni.es/es/actualidad-ccn/1424-el-ccn-actualiza-sus-guias-de-criptografia-y-lanza-el-sello-quantum-resistant-para-facilitar-la-transicion-a-la-criptografia-postcuantica>
  - 2026-12-14 Abierto el plazo de inscripción para los cursos STIC del primer semestre de 2027 <https://www.ccn.cni.es/es/actualidad-ccn/1423-abierto-el-plazo-de-inscripcion-para-los-cursos-stic-del-primer-semestre-de-2027>
notes … cadence ~2 in Sept 2026 (AL 08/26 15 Sep, AL 09/26 28 Sep) with other CCN news in between; CERT-only content on the challenged host (technical reports, IA) stays reader-only. (2026-09-29T2134Z-audit)

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 26 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 3 unseen in-window item(s)
  - 2026-12-14 Vite: rilevato sfruttamento in rete della CVE-2026-140097 <https://www.acn.gov.it/portale/w/vite-rilevato-sfruttamento-in-rete-della-cve-2026-140097> [covered? CVE-2026-140097 → 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads (publisher not cited, dated after its last update)]
  - 2026-12-14 Rilevata vulnerabilità in Vim <https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-vim-2>
  - 2026-12-14 Risolte vulnerabilità in Olivetti Form 200 Plus <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-olivetti-form-200-plus>
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-14 L’énergie suisse crée l’Energy Cyber Security Center <https://dcod.ch/2026/12/14/energy-cyber-security-center-ofcs-energie/>
  - 2026-12-14 LibreOffice frôle 6 millions de téléchargements mensuels <https://dcod.ch/2026/12/14/libreoffice-souverainete-numerique/>
  - 2026-12-14 Pourquoi Cloudflare coupe le DNS 1.1.1.1 en Belgique <https://dcod.ch/2026/12/14/cloudflare-dns-1-1-1-1-belgique-blocage/>
  - 2026-12-14 Failles & zero-day : 12 vulnérabilités critiques du 14 décembre 2026 (dont NemesIIS) <https://dcod.ch/2026/12/14/failles-zero-day-14-decembre-2026/>
  - 2026-12-14 Expresso 14.12 : Des failles MediaTek contournent le WPA3 <https://dcod.ch/2026/12/14/expresso-14-decembre-2026/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 26 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 21 unseen in-window item(s) · the 4 with a security word in the title lead, newest first within each group
  - 2026-12-14 Microsoft corrige en urgence une faille IIS déjà exploitée par des pirates <https://www.lemondeinformatique.fr/cybersecurite-conformite/microsoft-corrige-en-urgence-une-faille-iis-deja-exploitee-par-des-pirates>
  - 2026-12-14 Cyberattaques : l’IA utilisée pour cibler près de 80 agences gouvernementales américaines <https://www.lemondeinformatique.fr/cybersecurite-conformite/cyberattaques-l-ia-utilisee-pour-cibler-pres-de-80-agences-gouvernementales-americaines>
  - 2026-12-14 Cybersécurité : seules 26 % des organisations s’estiment capables de corriger une faille critique en moins de 24 heures <https://www.lemondeinformatique.fr/cybersecurite-conformite/cybersecurite-seules-26-des-organisations-s-estiment-capables-de-corriger-une-faille-critique-en-moins-de-24-heures>
  - 2026-12-14 Pannes Azure et Microsoft 365, ministères piratés : un week-end sous tension pour l'IT <https://www.lemondeinformatique.fr/cybersecurite-conformite/ministeres-pirates-pannes-microsoft-365-les-revelations-d-un-week-end-sous-tension>
  - 2026-12-14 Stag lève 10,2 M$ pour anticiper les défaillances liées au code généré par IA <https://www.lemondeinformatique.fr/cybersecurite-conformite/stag-leve-10-2-m-pour-anticiper-les-defaillances-liees-au-code-genere-par-ia>
  - 2026-12-14 Visa investit 500 M€ en Europe <https://www.lemondeinformatique.fr/infrastructure-cloud/visa-investit-500-m-en-europe>
  - 2026-12-14 En 2027, l'autonomie de l'IA mettra les entreprises à l'épreuve <https://www.lemondeinformatique.fr/donnees-ia/en-2027-l-autonomie-de-l-ia-mettra-les-entreprises-a-l-epreuve>
  - … 14 more: `python3 tools/plan_sweep.py <run-id> --items le-monde-info`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 9 unseen in-window item(s)
  - 2026-12-14 Graubünden baut Rechenzentrum in San Bernardino <https://www.netzwoche.ch/news/2026-12-14/graubuenden-baut-rechenzentrum-in-san-bernardino-0>
  - 2026-12-14 Die Schweiz gehört in der medizinischen KI zur Weltspitze <https://www.netzwoche.ch/news/2026-12-14/die-schweiz-gehoert-in-der-medizinischen-ki-zur-weltspitze>
  - 2026-12-14 Einladung zum Webinar: Speicherkrise und souveräne KI - das muss 2027 auf der Agenda stehen <https://www.netzwoche.ch/news/2026-12-14/einladung-zum-webinar-speicherkrise-und-souveraene-ki-das-muss-2027-auf-der-agenda>
  - 2026-12-14 Bundesrat will Datenschutzrecht stärken <https://www.netzwoche.ch/news/2026-12-14/bundesrat-will-datenschutzrecht-staerken>
  - 2026-12-14 KI ist gut für diesen CEO <https://www.netzwoche.ch/netzwitzig/2026-12-14/ki-ist-gut-fuer-diesen-ceo>
  - 2026-12-14 Schwachstellen in Einwanderungssystemen legen Daten von Millionen Reisenden offen <https://www.netzwoche.ch/news/2026-12-14/schwachstellen-in-einwanderungssystemen-legen-daten-von-millionen-reisenden-offen>
  - 2026-12-14 Schweizer Energieversorger schliessen sich gegen Cyberbedrohungen zusammen <https://www.netzwoche.ch/news/2026-12-14/schweizer-energieversorger-schliessen-sich-gegen-cyberbedrohungen-zusammen>
  - 2026-12-14 Die Swiss AI Weeks verdoppeln 2026 ihre Teilnehmerzahl <https://www.netzwoche.ch/news/2026-12-14/die-swiss-ai-weeks-verdoppeln-2026-ihre-teilnehmerzahl>
  - 2026-12-14 Genf lotet die Möglichkeiten und Grenzen der digitalen Souveränität aus <https://www.netzwoche.ch/news/2026-12-14/genf-lotet-die-moeglichkeiten-und-grenzen-der-digitalen-souveraenitaet-aus>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-14T15:08Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-14 Gift cards from Albert Heijn, HEMA and others still unusable this week after hack <https://nltimes.nl/2026/12/14/gift-cards-albert-heijn-hema-others-still-unusable-week-hack>
  - 2026-12-14 Netherlands’ thickest oak tree topples in Laren after 450 years <https://nltimes.nl/2026/12/14/netherlands-thickest-oak-tree-topples-laren-450-years>
  - 2026-12-14 Dutch police to get new Tasers with longer range, more precise aim in 2028 <https://nltimes.nl/2026/12/14/dutch-police-get-new-tasers-longer-range-precise-aim-2028>
  - 2026-12-14 Taxi driver convicted in hit-and-run that injured two Rotterdam fatbike users <https://nltimes.nl/2026/12/14/taxi-driver-convicted-hit-run-injured-two-rotterdam-fatbike-users>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## openssf-policy — OpenSSF Policy [standard/candidate, new, lookback 26 h, rss, rel C]
url https://openssf.org/policy/ · feed https://openssf.org/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Tech Talk Recap: How Upstream Contribution Minimizes Technical Debt and Streamlines CRA Reporting <https://openssf.org/blog/2026/12/14/tech-talk-recap-how-upstream-contribution-minimizes-technical-debt-and-streamlines-cra-reporting/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## senthorus-ch — Senthorus SOC Research Blog [standard/candidate, new, lookback 26 h, rss, rel C]
url https://blog.senthorus.ch · feed https://blog.senthorus.ch/index.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Cybersecurity Week in Review: December 7–13, 2026 <https://blog.senthorus.ch/posts/weekly_reviews/14_12_2026/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.swisscybersecurity.net/ · feed https://www.swisscybersecurity.net/rss.xml
probe: new, 4 unseen in-window item(s)
  - 2026-12-14 KI ist gut für diesen CEO <https://www.swisscybersecurity.net/netzwitzig/2026-12-14/ki-ist-gut-fuer-diesen-ceo>
  - 2026-12-14 Bundesrat will Datenschutzrecht stärken <https://www.swisscybersecurity.net/news/2026-12-14/bundesrat-will-datenschutzrecht-staerken>
  - 2026-12-14 Schwachstellen in Einwanderungssystemen legen Daten von Millionen Reisenden offen <https://www.swisscybersecurity.net/news/2026-12-14/schwachstellen-in-einwanderungssystemen-legen-daten-von-millionen-reisenden-offen>
  - 2026-12-14 Schweizer Energieversorger schliessen sich gegen Cyberbedrohungen zusammen <https://www.swisscybersecurity.net/news/2026-12-14/schweizer-energieversorger-schliessen-sich-gegen-cyberbedrohungen-zusammen>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## us-treasury-ofac — US Treasury OFAC — Recent Actions [standard/active, new, lookback 26 h, bridge, rel A]
url https://ofac.treasury.gov/recent-actions · recipe `sitemap https://ofac.treasury.gov/recent-actions --prefix https://ofac.treasury.gov/recent-actions/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Issuance of Amended Russia-related General Licenses and Frequently Asked Questions; Publication of OFAC/OFSI Joint Blog Post <https://ofac.treasury.gov/recent-actions/20261214>
notes …orm review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the recent-actions listing read as an undated sitemap (15 actions per page). Its rss.xml stops in April.

## zataz — ZATAZ.COM [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-14 Rançongiciel Akira, une opération vise ses hébergeurs <https://www.zataz.com/rancongiciel-akira-une-operation-vise-ses-hebergeurs/>
  - 2026-12-14 Main Square d’Arras, gare aux arnaques <https://www.zataz.com/main-square-darras-gare-aux-arnaques/>
  - 2026-12-14 Réseaux sociaux avant 15 ans : le projet français relancé <https://www.zataz.com/reseaux-sociaux-avant-15-ans-le-projet-francais-relance/>
  - 2026-12-14 Des jeux vidéo pour ralentir les cyberattaques par agent IA <https://www.zataz.com/agent-ia-jeu-video/>
  - 2026-12-14 Piratage de l’OM et du RN : le pirate était déjà en prison ! <https://www.zataz.com/piratage-de-lom-et-du-rn-le-pirate-etait-deja-en-prison/>
  - 2026-12-14 France / Algérie : un pirate revendique des vols de données <https://www.zataz.com/algerie-un-pirate-revendique-des-vols-de-donnees/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## anssi-cyber-gouv-actualites — ANSSI (cyber.gouv.fr actualités) [standard/active, new, lookback 26 h, bridge, rel A]
url https://cyber.gouv.fr/actualites/ · recipe `sitemap https://cyber.gouv.fr/sitemap.xml --prefix https://cyber.gouv.fr/actualites/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-14 g7 renforce son engagement en faveur de la cybersecurite tpe pme <https://cyber.gouv.fr/actualites/g7-renforce-son-engagement-en-faveur-de-la-cybersecurite-tpe-pme/>
notes …re treating it as new. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## europol-newsroom — Europol newsroom [standard/active, new, lookback 26 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 8 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging
  -  Ransomware group ‘Akira’ targeted in global operation <https://www.europol.europa.eu/media-press/newsroom/news/ransomware-group-akira-targeted-in-global-operation>
  -  Europol leads major Referral Action Day against online hate speech across Europe <https://www.europol.europa.eu/media-press/newsroom/news/europol-leads-major-referral-action-day-against-online-hate-speech-across-europe>
  -  Major Europol-coordinated operation dismantles hazardous waste trafficking network across Europe <https://www.europol.europa.eu/media-press/newsroom/news/major-europol-coordinated-operation-dismantles-hazardous-waste-trafficking-network-across-europe>
  -  New EU-wide system helps police identify suspects known across borders <https://www.europol.europa.eu/media-press/newsroom/news/new-eu-wide-system-helps-police-identify-suspects-known-across-borders>
  -  Global efforts intensify: Project MEDUSA steps up action against drug-facilitated sexual abuse <https://www.europol.europa.eu/media-press/newsroom/news/global-efforts-intensify-project-medusa-steps-action-against-drug-facilitated-sexual-abuse>
  -  English Channel migrant smugglers on shore – 12 arrests across France, Germany, Netherlands and the UK <https://www.europol.europa.eu/media-press/newsroom/news/english-channel-migrant-smugglers-on-shore-12-arrests-across-france-germany-netherlands-uk>
  -  Fake carriers, real losses: organised crime exploits Europe's freight platforms <https://www.europol.europa.eu/media-press/newsroom/news/fake-carriers-real-losses-organised-crime-exploits-europes-freight-platforms>
  -  The Council of the EU appoints Mr Jürgen Ebner as new Executive Director of Europol <https://www.europol.europa.eu/media-press/newsroom/news/council-of-eu-appoints-mr-jurgen-ebner-new-executive-director-of-europol>
notes …l --direct <item>` and its datePublished give them. | 2026-11-16 (intel): recipe confirmed. Item dates come from `url --direct <item URL>` (datePublished); the body is in window.SERVER_DATA node.body.

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 6 unseen in-window item(s)
  - 2026-12-14 Anzeige: Mit Ethical Hacking die eigene IT auf Schwachstellen prüfen <https://www.golem.de/news/anzeige-mit-ethical-hacking-die-eigene-it-auf-schwachstellen-pruefen-2612-216347.html>
  - 2026-12-14 (g+) KI und IT-Sicherheit: Der wahre Preis der jüngsten Cyberpanik <https://www.golem.de/news/ki-und-it-sicherheit-der-wahre-preis-der-juengsten-cyberpanik-2612-216366.html>
  - 2026-12-14 Fenris Creations: Datendiebstahl gefährdet Geheimoperationen in Eve Online <https://www.golem.de/news/fenris-creations-datendiebstahl-gefaehrdet-geheimoperationen-in-eve-online-2612-216360.html>
  - 2026-12-14 Cyberangriff: Identitäten von Spielern von Eve Online offengelegt <https://www.golem.de/news/cyberangriff-identitaeten-von-spielern-von-eve-online-offengelegt-2612-216351.html>
  - 2026-12-14 Aus Firmware: KI-Agent extrahiert ein Dutzend HDCP-Schlüssel <https://www.golem.de/news/aus-firmware-ki-agent-extrahiert-ein-dutzend-hdcp-schluessel-2612-216334.html>
  - 2026-12-14 Anzeige: KI-Governance im Unternehmen aufbauen <https://www.golem.de/news/anzeige-ki-governance-im-unternehmen-aufbauen-2612-216104.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: new, 7 unseen in-window item(s)
  - 2026-12-14 Comment l’EPFL et Anthropic entendent prouver que les fournisseurs d’IA ont bien recours au modèle annoncé <https://www.ictjournal.ch/news/2026-12-14/comment-lepfl-et-anthropic-entendent-prouver-que-les-fournisseurs-dia-ont-bien>
  - 2026-12-14 L’UE ouvre la voie à un euro numérique sur une infrastructure souveraine <https://www.ictjournal.ch/news/2026-12-14/lue-ouvre-la-voie-a-un-euro-numerique-sur-une-infrastructure-souveraine>
  - 2026-12-14 Microsoft revoit la facturation de ses agents IA, un défi pour les CIO <https://www.ictjournal.ch/news/2026-12-14/microsoft-revoit-la-facturation-de-ses-agents-ia-un-defi-pour-les-cio>
  - 2026-12-14 La start-up Mimic robotics passe dans le giron de l'allemand Black Forest Labs <https://www.ictjournal.ch/news/2026-12-14/la-start-up-mimic-robotics-passe-dans-le-giron-de-lallemand-black-forest-labs>
  - 2026-12-14 ServiceNow veut faire des interactions avec les agents IA une source de savoir collectif <https://www.ictjournal.ch/news/2026-12-14/servicenow-veut-faire-des-interactions-avec-les-agents-ia-une-source-de-savoir>
  - 2026-12-14 The Royal Game: les partenaires CSP en mission <https://www.ictjournal.ch/news/2026-12-14/the-royal-game-les-partenaires-csp-en-mission>
  - 2026-12-14 Souveraineté cloud: connaître ses dépendances pour mieux les maîtriser <https://www.ictjournal.ch/interviews/2026-12-14/souverainete-cloud-connaitre-ses-dependances-pour-mieux-les-maitriser>
notes …. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 Open AI kann nun auch unsere Computer steuern <https://www.nzz.ch/technologie/open-ai-kann-nun-auch-unsere-computer-steuern-ld.10092227>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 50 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-14 Cyberkriminalität – Internationaler Schlag gegen Akira-Hacker mit Schweizer Hilfe <https://www.srf.ch/news/international/cyberkriminalitaet-internationaler-schlag-gegen-akira-hacker-mit-schweizer-hilfe>
  - 2026-12-14 Sprengstofffabrik in Serbien – Was nach den Explosionen für Sabotage spricht und was nicht <https://www.srf.ch/news/international/sprengstofffabrik-in-serbien-was-nach-den-explosionen-fuer-sabotage-spricht-und-was-nicht>
  - 2026-12-15 Krieg in der Ukraine – Europa sieht Putin in der Pflicht – Trump widerspricht <https://www.srf.ch/news/international/ukraine/krieg-in-der-ukraine-europa-sieht-putin-in-der-pflicht-trump-widerspricht>
  - 2026-12-15 Wintersession des Parlaments – Personenfreizügigkeit: Nationalrat korrigiert Kurs des Ständerats <https://www.srf.ch/news/schweiz/wintersession-des-parlaments-personenfreizuegigkeit-nationalrat-korrigiert-kurs-des-staenderats>
  - 2026-12-14 Treffen in Miami – Trump wirbt am G20-Gipfel für Investitionen in den USA <https://www.srf.ch/news/international/treffen-in-miami-trump-wirbt-am-g20-gipfel-fuer-investitionen-in-den-usa>
  - … 45 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 10 unseen in-window item(s)
  - 2026-12-14 Cyberkriminalität: Schweiz beteiligt sich massgeblich an internationaler Operation gegen die Gruppe «AKIRA» <https://www.admin.ch/de/newnsb/vnIhx6VzSTtZ>
  - 2026-12-14 Béatrice von Wattenwyl-Haus wird renoviert <https://www.admin.ch/de/newnsb/enoJrAzAoWbH>
  - 2026-12-14 Medieneinladung: Videokonferenz zur Konjunkturprognose des Bundes <https://www.admin.ch/de/newnsb/JEslnSWKJlfF>
  - 2026-12-14 Ausländische Beeinflussungsaktivitäten und Desinformation nehmen zu – Schweiz dank starker Demokratie resilient <https://www.admin.ch/de/newnsb/oBkB95w6GbAd>
  - 2026-12-14 Kontrollkampagne 2026: Garagen geben die Preise ihrer Dienstleistungen mehrheitlich korrekt an <https://www.admin.ch/de/newnsb/L3TtzmR-SDMg>
  - 2026-12-14 Ergänzungswahlen beim Institutsrat des Eidgenössischen Instituts für Geistiges Eigentum (IGE) <https://www.admin.ch/de/newnsb/AcUHmV9BrKM6>
  - 2026-12-14 Monitoring: Umbau des Energiesystems bleibt herausfordernd <https://www.admin.ch/de/newnsb/MBHlwJkqIjx3>
  - 2026-12-14 ESTI – LANDI Schweiz AG ruft Weltreiseadapter 35 W Quick wegen Stromschlag- und Brandgefahr zurück <https://www.admin.ch/de/newnsb/6agExQ87OYfF>
  - 2026-12-14 Neue Immobilien-Handänderungsstatistik: Schweizweite Zahlen zu Eigentumsübertragungen <https://www.admin.ch/de/newnsb/unJ9XjSz8HYN>
  - 2026-12-14 ESTI – Bose ruft bestimmte Lithium-Ionen-Akkupacks wegen Brandgefahr zurück <https://www.admin.ch/de/newnsb/8YMFnVd85lPM>
notes …e not cyber items, so content_scope is general-news. | 2026-12-02 2026-12-02 (intel run): promoted candidate to active, sources.promotion_due (cited by published entries from at least 3 distinct runs)

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 7 unseen in-window item(s)
  - 2026-12-14 iLovePDF victime d’une cyberattaque : les noms et adresses e-mail d’utilisateurs ont pu être volés <https://www.it-connect.fr/ilovepdf-cyberattaque-noms-adresses-email/>
  - 2026-12-14 SoftSeal : une faille Microsoft 365 a permis d’envoyer des e-mails de phishing au nom de 101 marques <https://www.it-connect.fr/softseal-faille-microsoft-365-phishing/>
  - 2026-12-14 Proxmox VE : créer un modèle Windows Server 2025 avec Sysprep et Cloudbase-Init <https://www.it-connect.fr/proxmox-modele-windows-server-cloudbase-init/>
  - 2026-12-14 Windows Server : voici les nouveautés et changements des mises à jour de décembre 2026 <https://www.it-connect.fr/mises-a-jour-decembre-2026-pour-windows-server/>
  - 2026-12-14 Panne Azure : une panne de 11 heures à cause d’un simple agent logiciel <https://www.it-connect.fr/panne-azure-storage-13-decembre-2026/>
  - 2026-12-14 WSL 3.1 : Azure Linux 4, redémarrage des conteneurs, sécurité… Découvrez les nouveautés ! <https://www.it-connect.fr/wsl-3-1-azure-linux-4-nouveautes/>
  - 2026-12-14 Home Assistant : l’accès à distance coupé suite à des failles critiques dans orjson, patchez ! <https://www.it-connect.fr/home-assistant-faille-orjson-mise-a-jour-2026-12-2/>
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 8 unseen in-window item(s)
  - 2026-12-14 A Fribourg, un recours de l'UDC pourrait retarder l'entrée en fonction du nouveau gouvernement <https://www.rts.ch/info/regions/fribourg/2026/article/fribourg-un-recours-de-l-udc-menace-l-investiture-du-conseil-d-etat-29448014.html?rts_source=rss_t>
  - 2026-12-14 Dans le Jura bernois, des animaux cabossés réapprennent à être eux-mêmes <https://www.rts.ch/info/regions/berne/2026/article/jura-bernois-au-sikypark-la-seconde-vie-des-animaux-sauvages-29447821.html?rts_source=rss_t>
  - 2026-12-14 Feu vert pour la nouvelle ligne d'incinération des boues de la STEP de Vidy, à Lausanne <https://www.rts.ch/info/regions/vaud/2026/article/step-de-vidy-feu-vert-pour-la-nouvelle-ligne-d-incineration-29447977.html?rts_source=rss_t>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 3 unseen in-window item(s)
  - 2026-12-14 150 Folgen Geldcast: Was wird neu ab 2027? <https://www.swissinfo.ch/ger/inside-swi/150-folgen-geldcast-was-wird-neu-ab-2027/92537217?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-14 Personelle Turbulenzen an der grössten Schweizer Führhundeschule <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/personelle-turbulenzen-an-der-gr%c3%b6ssten-schweizer-f%c3%bchrhundeschule/92499188?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-14 Was der Schweizer Generalsekretär des Europarats leistet – und worüber er stolpern könnte <https://www.swissinfo.ch/ger/globale-wahlen/was-der-schweizer-generalsekret%c3%a4r-des-europarats-leistet-und-wor%c3%bcber-er-stolpern-k%c3%b6nnte/92513871?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## nextgov-fcw — Nextgov/FCW (US federal cybersecurity reporting) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.nextgov.com/cybersecurity/ · feed https://www.nextgov.com/rss/cybersecurity/
probe: new, 2 unseen in-window item(s)
  - 2026-12-14 Maryland declares state of emergency after unemployment systems hack <https://www.nextgov.com/cybersecurity/2026/12/maryland-declares-state-emergency-after-unemployment-systems-hack/417775/>
  - 2026-12-14 CISA did not adequately test cybersecurity tools across 96 agencies, watchdog finds <https://www.nextgov.com/cybersecurity/2026/12/cisa-did-not-adequately-test-cybersecurity-tools-across-96-agencies-watchdog-finds/417763/>
notes … probed. | 2026-11-21 (2026-11-21T0355Z-intel): S4: `feed https://www.nextgov.com/rss/cybersecurity/ 15` returns dated items and `extract` reads articles; rss_url set and fetch_method switched to rss.

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 144 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-14 Krankenversicherer Swica von Cyberangriff betroffen <https://www.cash.ch/news/krankenversicherer-swica-von-cyberangriff-betroffen-992787>
  - 2026-12-14 Presse: Cyberangriff auf PK Softech dürfte alle Kunden der Firma betreffen <https://www.cash.ch/news/presse-cyberangriff-auf-pk-softech-durfte-alle-kunden-der-firma-betreffen-992658>
  - 2026-12-14 Oracle steigert Erlöse mit KI-Rechenzentren stärker als erwartet - Aktie gefragt <https://www.cash.ch/news/oracle-steigert-erlose-mit-ki-rechenzentren-starker-als-erwartet-aktie-gefragt-992857>
  - 2026-12-14 Trump: Erdogan gibt russisches Waffensystem S-400 ab <https://www.cash.ch/news/trump-erdogan-gibt-russisches-waffensystem-s-400-ab-992856>
  - 2026-12-14 Trump: Es braucht zwei, um Ukraine-Krieg zu beenden <https://www.cash.ch/news/trump-es-braucht-zwei-um-ukraine-krieg-zu-beenden-992855>
  - … 139 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen · recipe `sitemap https://www.bs.ch/medienmitteilungen --prefix https://www.bs.ch/medienmitteilungen/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Der Mobilitätsfonds unterstützt ein Mobilitätskonzept für Birsfelden Bau- und Verkehrsdepartement Über den Mobilitätsfonds unterstützt der Kanton jeweils Projekte zugunsten einer umweltfreundlichen Mo <https://www.bs.ch/medienmitteilungen/bvd/2026-der-mobilitaetsfonds-unterstuetzt-ein-mobilitaetskonzept-fuer-birsfelden>
notes …ct` per item (S2). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the listing's release links read as an undated sitemap (24 items).

## vd-ch-press-releases — Etat de Vaud (communiqués de presse) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud · recipe `sitemap https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud --prefix https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Réforme du financement uniforme des soins (EFAS) : l’avant-projet de loi d’application est mis en consultation <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/reforme-du-financement-uniforme-des-soins-efas-lavant-projet-de-loi-dapplication-est-mis-en-consultation>
notes …e landing teasers). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the communiqués listing read as an undated sitemap (10 per page).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 3 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Landesrechnungshofbericht 2026 Brandenburgs finanzielles Polster ist aufgebraucht <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-landesrechnungshof-neuverschuldung-doppelhaushalt.html>
  -  Koalitionsverhandlung Rot-Grün-Rot will Görlitzer Park offen halten <https://www.rbb24.de/politik/beitrag/2026/12/berlin-koalition-verhandlung-linke-gruene-spd-goerlitzer-park-schuesse-drogen.html>
  -  Größeres Ausmaß Hackerangriff auf Berliner Verwaltung: Auch Daten aus Senatskanzlei abgeflossen Der Hackerangriff auf die Berliner Verwaltung hat größere Ausmaße als bisher angenommen: Es waren nicht <https://www.rbb24.de/politik/beitrag/2026/12/berlin-hackerangriff-senatskanzlei-daten-verwaltung-rhysida.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 38 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-14 Auch Berliner Senatskanzlei von Hackerangriff im August betroffen <https://www.tagesschau.de/inland/regional/berlin/berlin-hackerangriff-senatskanzlei-100.html>
  - 2026-12-14 Großbritannien macht Russland für Cyberangriff auf Energiesektor verantwortlich <https://www.tagesschau.de/ausland/europa/grossbritannien-cyberangriff-russland-100.html>
  - 2026-12-15 EU-Parlament stimmt ab: Mehr Zeit für den Abschied vom Verbrenner? <https://www.tagesschau.de/ausland/europa/eu-parlament-verbrenner-aus-104.html>
  - 2026-12-15 USA schließen milliardenschwere Handelsabkommen mit Indien und Vietnam <https://www.tagesschau.de/wirtschaft/weltwirtschaft/handelsabkommen-usa-indien-vietnam-100.html>
  - 2026-12-15 Merz attackiert russischen Außenminister Lawrow bei G20-Gipfel in Florida <https://www.tagesschau.de/ausland/amerika/g20-merz-attackiert-lawrow-100.html>
  - … 33 more: `python3 tools/plan_sweep.py <run-id> --items tagesschau`
notes …uns. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: new, 3 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-14 im stift olsberg entsteht eine beobachtungsstation <https://www.ag.ch/de/medien/medienmitteilungen?mm=im-stift-olsberg-entsteht-eine-beobachtungsstation-845b49c7-8d37-416c-8cb6-ed3c032fd911_de>
  - 2026-12-14 neuer grossrat fuer den bezirk bremgarten <https://www.ag.ch/de/medien/medienmitteilungen?mm=neuer-grossrat-fuer-den-bezirk-bremgarten-8b5d1eaa-2508-4da3-b7bf-b2a489eae3c4_de>
  - 2026-12-14 innenentwicklung und biodiversitaet aargauer naturpreis 2027 geht an das storchennest in kuettigen und den roemergarten in baden <https://www.ag.ch/de/medien/medienmitteilungen?mm=innenentwicklung-und-biodiversitaet-aargauer-naturpreis-2027-geht-an-das-storchennest-in-kuettigen-und-den-roemergarten-in-baden-f04b79f9-78fe-498d-9e4b-238b81a1eeb9_de>
notes …d. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the export XML reads as a lastmod sitemap, each release titled from its ?mm= slug.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 47 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-14 Na cyberaanval: ook deze week geen oplossing in zicht voor wie cadeaukaart heeft van HEMA, Coolblue en bol.com <https://vrtnws.be/p.XEVvM5AAG>
  - 2026-12-14 Ontmanteling van grootschalige crypto-fraude met ruim 2.600 slachtoffers in Europa <https://vrtnws.be/p.QAb3PqvJP>
  - 2026-12-14 Frank Vandenbroucke (Vooruit) over politieke crisis na 30 jaar ervaring: "Zoiets heb ik nog nooit meegemaakt" <https://vrtnws.be/p.nwvmw3a4R>
  - 2026-12-14 Rechter beslist: 17-jarige verdachte van moord op Chinese chef-kok in Brooklyn berecht als volwassene <https://vrtnws.be/p.mRJWDO44e>
  - … 43 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 4 unseen in-window item(s)
  - 2026-12-14 Anthropic-CEO Amodei bei «60 Minutes» – diese 5 Punkte geben zu reden <https://www.watson.ch/digital/usa/579661636-anthropic-ceo-dario-amodei-bei-60-minutes-die-5-spannendsten-aussagen>
  - 2026-12-14 Internationaler Schlag gegen Akira-Hacker mit Schweizer Hilfe <https://www.watson.ch/schweiz/digital/531549122-internationaler-schlag-gegen-akira-hacker-mit-schweizer-hilfe>
  - 2026-12-14 Schweizweite Störung bei Whatsapp und Instagram behoben <https://www.watson.ch/digital/whatsapp/878950589-stoerung-bei-whatsapp-und-instagram-behoben>
  - 2026-12-14 Gescheiterte Anonymisierung, zerstörte Daten: Der Fall PK Softech zieht weitere Kreise <https://www.watson.ch/wirtschaft/schweiz/516764273-ransomware-attacke-gegen-pk-softech-publica-raeumt-versaeumnis-ein>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss · recipe `sitemap https://polizeiticker.ch/news-sitemap.xml`
probe: new, 34 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-14 Schweiz – Internationaler Schlag gegen Hackergruppe «AKIRA» <https://polizeiticker.ch/artikel/schweiz-internationaler-schlag-gegen-hackergruppe-akira-297823>
  - 2026-12-14 Cyberbetrug erkennen – Die häufigsten Maschen und Tipps <https://polizeiticker.ch/artikel/cyberbetrug-erkennen-die-haeufigsten-maschen-und-tipps-297749>
  - 2026-12-14 Schweiz – Benzinpreis sinkt erstmals seit März unter 1.80 Franken <https://polizeiticker.ch/artikel/schweiz-benzinpreis-sinkt-erstmals-seit-maerz-unter-180-franken-297835>
  - 2026-12-14 Rückruf von LANDI Reiseadapter wegen Brand- und Stromschlaggefahr <https://polizeiticker.ch/artikel/rueckruf-von-landi-reiseadapter-wegen-brand-und-stromschlaggefahr-297833>
  - 2026-12-14 Bern – Verdächtiger Gegenstand bei US-Botschaft gefunden <https://polizeiticker.ch/artikel/bern-verdaechtiger-gegenstand-bei-us-botschaft-gefunden-297827>
  - … 29 more: `python3 tools/plan_sweep.py <run-id> --items polizeiticker-ch`
notes …2-06 category news added: a relay of every canton's communiques, so the planner's press rules (security headlines first, three others, quiet past 15 with none) apply to it like the other general press

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 4 unseen in-window item(s)
  - 2026-12-14 Bürgerliches Bündnis will das Volk über die Basler Solaroffensive abstimmen lassen <https://onlinereports.ch/a/buergerliches-buendnis-ergreift-referendum-gegen-basler-solaroffensive>
  - 2026-12-14 «Er behauptet, die Aufnahmen bereits seit Jahren aufbewahrt und schon 2021 veröffentlichen wollen zu haben.» <https://onlinereports.ch/a/gelesen-gedacht-bluewinch-am-14122026-ueber-michael-graber>
  - 2026-12-14 Balz Stückelberger drückt «Enter»: Freisinnige Ständeratskandidatur ist lanciert <https://onlinereports.ch/a/jetzt-ist-es-definitiv-balz-stueckelberger-lanciert-staenderatskandidatur>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items onlinereports-ch`
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 19 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Mendrisio Il «rosso» spaventa e divide ma i conti superano l’ostacolo <https://www.cdt.ch/news/ticino/il-rosso-spaventa-e-divide-ma-i-conti-superano-lostacolo-447226>
  -  Bellinzona Il torneo di Pasqua svela il suo regalo: Benfica e Lugano nel cast dell'82. edizione <https://www.cdt.ch/news/ticino/il-torneo-di-pasqua-svela-il-suo-regalo-benfica-e-lugano-nel-cast-dell82-edizione-447213>
  -  Salute De Rosa sul divieto di vendita delle puff: «La tutela ambientale sullo stesso piano di quella della salute» <https://www.cdt.ch/news/ticino/de-rosa-sul-divieto-di-vendita-delle-puff-la-tutela-ambientale-sullo-stesso-piano-di-quella-della-salute-447180>
  -  Politica Diego Baratti nominato presidente ad interim dell’UDC Ticino <https://www.cdt.ch/news/ticino/diego-baratti-nominato-presidente-ad-interim-delludc-ticino-447202>
  -  Lugano Bufera su Omar Wicht per un cuore nero sotto un’immagine con una svastica: chieste le dimissioni <https://www.cdt.ch/news/ticino/bufera-su-omar-wicht-per-un-cuore-nero-sotto-unimmagine-con-una-svastica-chieste-le-dimissioni-447196>
  -  Berna Frontalieri, Quadri ci riprova: «Serve una tassa d’entrata» <https://www.cdt.ch/news/ticino/frontalieri-quadri-ci-riprova-serve-una-tassa-dentrata-447197>
  -  Cinema Elio delle Storie Tese debutta alla regia: il suo primo film girato in Ticino <https://www.cdt.ch/news/ticino/elio-delle-storie-tese-debutta-alla-regia-il-suo-primo-film-girato-in-ticino-447192>
  -  Lugano Via Bignasca: «Ai requisiti dello stradario va aggiunta l’incensuratezza» <https://www.cdt.ch/news/ticino/via-bignasca-ai-requisiti-dello-stradario-va-aggiunta-lincensuratezza-447189>
  -  Ticino Suppletive, il PS punta su Bertoli e gli alleati criticano le modalità <https://www.cdt.ch/news/ticino/suppletive-il-ps-punta-su-bertoli-e-gli-alleati-criticano-le-modalita-447218>
  -  Ticino Il «fronte realista» è compatto, il Governo chiede responsabilità <https://www.cdt.ch/news/ticino/il-fronte-realista-e-compatto-il-governo-chiede-responsabilita-447217>
  -  Iniziativa popolare Assegni per i figli, lanciata la raccolta firme <https://www.cdt.ch/news/ticino/assegni-per-i-figli-lanciata-la-raccolta-firme-447183>
  -  Processo In preda a una psicosi, uccise la madre: ordinato un trattamento stazionario <https://www.cdt.ch/news/ticino/in-preda-a-una-psicosi-uccise-la-madre-ordinato-un-trattamento-stazionario-447176>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items cdt-ch-ticino`
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## finma-news — FINMA (Swiss Financial Market Supervisory Authority) news [standard/candidate, new, lookback 26 h, rss, rel A]
url https://www.finma.ch/de/news/ · feed https://www.finma.ch/de/rss/news/
probe: new, 1 unseen in-window item(s)
  - 2026-12-14 Aktualisierte Sanktionsmeldung: ISIL (Da'esh) und Al-Kaida <https://www.finma.ch/de/news/2026/12/20261214-sr-946-231-08/>
notes …ance-sector incident, outsourcing and cyber-risk statements that cantonal banks and public-sector ICT chains inherit; most items are not cyber, so S2 triages titles only (S4 proposal, 2026-12-02 run).

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 84 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-14 Hackergruppe Akira: Ermittler legen über 300 Server und Domains still <https://www.20min.ch/story/hackergruppe-akira-ermittler-legen-ueber-300-server-und-domains-still-103685378>
  - 2026-12-15 Gewichtetes Kuscheltier: Nomio-Plüschtier soll Umarmungen ersetzen <https://www.20min.ch/story/gewichtete-kuscheltiere-sollen-umarmungen-ersetzen-103685139>
  - 2026-12-15 Kinderticket im Kino: Mutter zahlt 177.50 Franken für «Nussknacker» in Zürich <https://www.20min.ch/story/kinderticket-im-kino-mutter-zahlt-17750-franken-fuer-nussknacker-in-zuerich-103685471>
  - 2026-12-15 June Persyn (18): Eine Million Follower auf Tiktok, aber kaum bekannt <https://www.20min.ch/story/june-persyn-18-eine-million-follower-auf-tiktok-aber-kaum-bekannt-103668399>
  - … 80 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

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
notes …ead directly from the container (feed 3 items dated 2026-11-18/19, extract trafilatura-direct on the newest article). The 2026-12-03 HTTP 400 was transient. | 2026-12-05 (2026-12-05T0355Z-intel) sweep and re-probe: the tunnel to verfassungsschutz.de closed mid-exchange 8 times; the intermittent in-container TLS drop recorded since 2026-10-31, a transport block that never demotes; no recipe change.

## cyberattaque-org — Cyberattaque.org [standard/active, rotation, lookback 26 h, webfetch, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: failed — feed unreadable: direct=(Connection reset by peer), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …r older posts. | 2026-12-11 2026-12-11 (2026-12-11T0355Z-intel): the feed and every article page reset the connection on url --direct and fail on extract; WebFetch with the outbound-links template reads the feed and article pages, so fetch_method is webfetch. | 2026-12-13 2026-12-13 audit: WebFetch read the feed: eight items of 2026-12-12 and 2026-12-13, French incident news, current and on topic.

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 26 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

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

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press is in `slice.S4.md` § Home-country press sweep: read it for public-body, authority and policy stories before your own `news-search`, and claim a story before you drill it.

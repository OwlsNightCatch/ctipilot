# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (the planner's press sweep closing `slice.S4.md` first, then `news-search` in DE/FR/IT for a named lead or a term it lacks)? What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 56 records (window 74 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 74 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 Kritische Sicherheitslücke in Microsoft IIS/ASP.NET (NemesIIS) - aktiv ausgenutzt - Updates verfügbar <https://www.cert.at/de/warnungen/2026/12/kritische-schwachstellen-in-iis>
notes …ww.cert.at/cert-at.de.blog.rss_2.0.xml. Sweep `warnings` AND `current` each run; drill with `extract <item link>`. Warnings cadence 2-6 weeks so quiet periods are partly real. (2026-09-29T2134Z-audit)

## enisa — ENISA [essential/active, essential, lookback 74 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-07 impact of ai on post quantum cryptography <https://www.enisa.europa.eu/news/impact-of-ai-on-post-quantum-cryptography>
notes …: the health check reads it inside the container (health_cmd), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## heise-sec — heise Security [essential/active, essential, lookback 74 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 20 unseen in-window item(s) · the feed reaches back only to 2026-12-07T14:15Z: read the listing for what the source published between the lookback start and then · the 14 with a security word in the title lead, newest first within each group
  - 2026-12-09 Datenschutzvorfall bei Parteitag der Grünen <https://www.heise.de/news/Datenschutzvorfall-bei-Parteitag-der-Gruenen-11555297.html>
  - 2026-12-09 Patchday: Adobe stopft 116 Sicherheitslücken in ColdFusion, Acrobat & Co. <https://www.heise.de/news/Patchday-bei-Adobe-Schadcodeluecken-bedrohen-ColdFusion-Co-11554431.html>
  - 2026-12-09 Kommentar zu Sicherheitslücken: Bitte weniger Melodrama! <https://www.heise.de/meinung/Kommentar-zu-Sicherheitsluecken-Bitte-weniger-Melodrama-11532670.html>
  - 2026-12-09 Microsoft-Patchday: Angriffe auf Azure, Exchange nur mit Notlösung abzusichern <https://www.heise.de/news/Microsoft-Patchday-Attacken-auf-Azure-Patch-fuer-Exchange-Luecke-fehlt-noch-11554223.html>
  - 2026-12-09 „Passwort“ Folge 72: Panic! at the Crypto <https://www.heise.de/news/Passwort-Folge-72-Panic-at-the-Crypto-11484079.html>
  - 2026-12-08 Viele Konzernteile betroffen: So massiv war der Cyberangriff auf Ionos <https://www.heise.de/news/Viele-Konzernteile-betroffen-So-massiv-war-der-Cyberangriff-auf-Ionos-11550329.html>
  - 2026-12-08 Angriff auf Nestlé: Zwei Erpresserbanden reklamieren Datenklau <https://www.heise.de/news/Angriff-auf-Nestle-Zwei-Erpresserbanden-reklamieren-Datenklau-11553317.html>
  - 2026-12-08 SAP-Patchday: Sieben kritische Sicherheitslücken behandelt <https://www.heise.de/news/SAP-Patchday-32-Sicherheitsnotizen-diverse-kritische-Luecken-11552586.html>
  - 2026-12-08 Angriff auf Hoster webgo: Kundendaten bei Cyberkriminellen gelandet <https://www.heise.de/news/Sicherheitsvorfall-bei-webgo-Cyberkriminelle-gelangen-an-Kundendaten-11552770.html>
  - 2026-12-08 Neue Befugnisse: BND rüstet für Cyberoperationen in der Ukraine <https://www.heise.de/news/Neue-Befugnisse-BND-ruestet-fuer-Cyberoperationen-in-der-Ukraine-11552728.html>
  - 2026-12-08 Android-Patchday: Kritische Lücke – Angriff über gekoppelte Geräte möglich <https://www.heise.de/news/Android-Patchday-Kritische-Luecke-Angriff-ueber-gekoppelte-Geraete-moeglich-11552616.html>
  - 2026-12-07 Datenleck bei DoorDash: 274 Millionen E-Mail-Adressen betroffen <https://www.heise.de/news/Datenleck-bei-DoorDash-274-Millionen-E-Mail-Adressen-betroffen-11552284.html>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items heise-sec`
notes …le 11469864, served via trafilatura-direct). The older 'only jina drill works' note is superseded; the reader is no longer needed for heise bodies. (2026-09-29 operator-directed setup review) | 2026-10-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 74 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 20 unseen in-window item(s) · the feed reaches back only to 2026-12-07T14:42Z: read the listing for what the source published between the lookback start and then · the 5 with a security word in the title lead, newest first within each group
  - 2026-12-09 Computerschule Bern erleidet Ransomware-Angriff <https://www.inside-it.ch/computerschule-bern-erleidet-ransomware-angriff-20261209>
  - 2026-12-08 Ransomware-Bande bekennt sich zu Angriff auf Zürcher Privatbank <https://www.inside-it.ch/ransomware-bande-bekennt-sich-zu-angriff-auf-zuercher-privatbank-20261208>
  - 2026-12-08 Cyberangriff auf Infomaniak <https://www.inside-it.ch/infomaniak-meldet-datendiebstahl-20261208> [covered? infomaniak → 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily]
  - 2026-12-08 Hacker erpressen Nestlé <https://www.inside-it.ch/hacker-erpressen-nestle-20261208>
  - 2026-12-08 Helsana meldet Datenabfluss <https://www.inside-it.ch/helsana-meldet-datenabfluss-20261208>
  - 2026-12-09 ETH-Forschende lassen Quantencomputer genauer rechnen <https://www.inside-it.ch/eth-forschende-lassen-quantencomputer-genauer-rechnen-20261209>
  - 2026-12-09 Schweizer Kunden können Speicherort bei M365 festlegen <https://www.inside-it.ch/schweizer-kunden-koennen-speicherort-bei-m365-festlegen-20261209>
  - 2026-12-09 Noser ernennt neuen Leiter in Winterthur <https://www.inside-it.ch/noser-ernennt-neuen-leiter-in-winterthur-20261209>
  - 2026-12-09 Wo AWS in der Schweiz wachsen will und wo es noch hapert <https://www.inside-it.ch/wo-aws-in-der-schweiz-wachsen-will-und-wo-es-noch-hapert-20261209>
  - 2026-12-09 iWay rekrutiert zwei Swisscom-Fachleute <https://www.inside-it.ch/iway-rekrutiert-zwei-swisscom-fachleute-20261209>
  - 2026-12-09 Parldigi direkt: Win-Win-Situationen beim Bau von Rechenzentren <https://www.inside-it.ch/win-win-situationen-beim-bau-von-rechenzentren-20261209>
  - 2026-12-09 Luzern will amtliche Publikationen vollständig digitalisieren <https://www.inside-it.ch/luzern-will-amtliche-publikationen-vollstaendig-digitalisieren-20261209>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items inside-it-ch`
notes …N at props.pageProps.post.post.managed.published.elements[0].data.rawState.blocks[*].text. | 2026-11-06 (S2): `extract` of an article returns only the paywall teaser; the full body is in the page's __NEXT_DATA__ JSON. | 2026-11-07 run 2026-11-07T0256Z-intel: article bodies come from `url --direct <article>` (full text in the embedded __NEXT_DATA__ JSON); `extract` cuts the body off at the paywall.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 74 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26w49 de <https://www.bacs.admin.ch/de/26w49-de>
notes …le bacs.admin.ch German sitemap (about 980 pages) also holds the warning pages of ncsc-ch-incidents, so a new page lists under both records. Press releases are on news.admin.ch (newnsb) and not in it.

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 74 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26w49 de <https://www.bacs.admin.ch/de/26w49-de>
notes …nce (slug titles, take each page's date from the page). The first read only records the pages. The same sitemap as ncsc-ch-focus (a new page lists under both): warnings live at /de/warnung-<topic>-de.

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 74 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.bacs.admin.ch/de/medienmitteilungen --prefix https://www.bacs.admin.ch/de/nsb?id=`
probe: baseline — first read of a sitemap without dates: its 114 pages are recorded, and the next fire's probe lists the pages added since
notes …b ids as this listing), so the planner's probe of that feed lists a new release with its date. The feed's keyword parameter filters nothing (an empty result for 'Cyber'), so this record keeps its listing read. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the listing's nsb?id= release links read as an undated sitemap (114 items).

## ccn-cert-es — CCN-CERT (Spain) [standard/candidate, new, lookback 74 h, rss, rel A]
url https://www.ccn.cni.es/es/actualidad-ccn · feed https://www.ccn.cni.es/es/actualidad-ccn?format=feed&type=atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 Nuevas guías sobre codificación y desarrollo de software seguro <https://www.ccn.cni.es/es/actualidad-ccn/1420-nuevas-guias-sobre-codificacion-y-desarrollo-de-software-seguro>
notes … cadence ~2 in Sept 2026 (AL 08/26 15 Sep, AL 09/26 28 Sep) with other CCN news in between; CERT-only content on the challenged host (technical reports, IA) stays reader-only. (2026-09-29T2134Z-audit)

## compass-security — Compass Security Blog [standard/active, new, lookback 74 h, rss, rel B]
url https://blog.compass-security.com/ · feed https://blog.compass-security.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 Pwn2Own Tokyo 2026 – Grizzl-E Smart 40A <https://blog.compass-security.com/2026/12/pwn2own-tokyo-2026-grizzl-e-smart-40a/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 74 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 26 unseen in-window item(s) · the 19 with a security word in the title lead, newest first within each group
  - 2026-12-09 Cisco: rilevato sfruttamento in rete della CVE-2026-131530 <https://www.acn.gov.it/portale/w/cisco-rilevato-sfruttamento-in-rete-della-cve-2026-131530>
  - 2026-12-09 F5: rilevato sfruttamento in rete delle CVE-2026-145717 e CVE-2026-144435 <https://www.acn.gov.it/portale/w/f5-rilevato-sfruttamento-in-rete-delle-cve-2026-145717-e-cve-2026-144435>
  - 2026-12-09 Risolta vulnerabilità in Plesk <https://www.acn.gov.it/portale/w/risolta-vulnerabilita-in-plesk-4> [covered? plesk → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve]
  - 2026-12-09 Risolte vulnerabilità in Fortra DCS for Windows <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-fortra-dcs-for-windows>
  - 2026-12-09 Rilevate vulnerabilità in prodotti Progress <https://www.acn.gov.it/portale/w/rilevate-vulnerabilita-in-prodotti-progress>
  - 2026-12-09 Node.js: rilevate vulnerabilità <https://www.acn.gov.it/portale/w/node.js-rilevate-vulnerabilita-1>
  - 2026-12-09 Risolte vulnerabilità su GitLab CE/EE <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-su-gitlab-ce/ee-24>
  - 2026-12-09 Risolte vulnerabilità in Google Chrome <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-google-chrome-89>
  - 2026-12-09 Risolte vulnerabilità in prodotti Mozilla <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-mozilla-17>
  - 2026-12-09 Risolte vulnerabilità in prodotti WatchGuard <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-watchguard-6>
  - 2026-12-09 Rilevate vulnerabilità nei chipset Qualcomm <https://www.acn.gov.it/portale/w/rilevate-vulnerabilita-nei-chipset-qualcomm-2>
  - 2026-12-09 Vulnerabilità in Schneider Electric PLES <https://www.acn.gov.it/portale/w/vulnerabilita-in-schneider-electric-ples>
  - … 14 more: `python3 tools/plan_sweep.py <run-id> --items csirt-acn-it`
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 74 h, bridge, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 26 unseen in-window item(s)
  - 2026-12-09 Decántalo : les données des clients du caviste en ligne en fuite après une cyberattaque <https://www.cyberattaque.org/decantalo-les-donnees-des-clients-du-caviste-en-ligne-en-fuite-apres-une-cyberattaque/>
  - 2026-12-09 NemesIIS : une simple requête suffit à pirater un serveur Microsoft <https://www.cyberattaque.org/nemesiis-cve-2026-142748-faille-microsoft-exploitation-massive/>
  - 2026-12-09 Cyberattaque : MSI suspecte une nouvelle intrusion dans ses systèmes <https://www.cyberattaque.org/cyberattaque-msi-suspecte-une-nouvelle-intrusion-dans-ses-systemes/>
  - 2026-12-09 Cloudflare : la fausse cyberattaque qui affole Internet <https://www.cyberattaque.org/cloudflare-la-fausse-cyberattaque-affole-internet/>
  - 2026-12-09 La cyberattaque d’Intersolve paralyse Lendahand et expose les IBAN de ses investisseurs <https://www.cyberattaque.org/la-cyberattaque-dintersolve-paralyse-lendahand-et-expose-les-iban-de-ses-investisseurs/>
  - 2026-12-09 Cyberattaque : des documents d’identité et des RIB dérobés chez Imodirect, spécialiste de la gestion locative <https://www.cyberattaque.org/cyberattaque-des-documents-didentite-et-des-rib-derobes-chez-imodirect-specialiste-de-la-gestion-locative/>
  - 2026-12-09 Les mots de passe des clients d’Étoffe.com compromis après une cyberattaque <https://www.cyberattaque.org/les-mots-de-passe-des-clients-detoffe-com-compromis-apres-une-cyberattaque/>
  - 2026-12-09 Soulet : les données clients du spécialiste des jeux pour enfants en fuite après une cyberattaque <https://www.cyberattaque.org/soulet-les-donnees-clients-du-specialiste-des-jeux-pour-enfants-en-fuite-apres-une-cyberattaque/>
  - 2026-12-09 La Bonne App piratée : les données des clients d’Au Bureau, Hippopotamus et Léon exposées <https://www.cyberattaque.org/cyberattaque-la-bonne-app-piratee-les-donnees-des-clients-dau-bureau-hippopotamus-et-leon-exposees/>
  - 2026-12-09 Le Five et 4PADEL : un hacker met en vente une base de 192 000 joueurs après une cyberattaque <https://www.cyberattaque.org/le-five-et-4padel-un-hacker-met-en-vente-une-base-de-192-000-adresses-email-de-joueurs/>
  - 2026-12-09 Cyberattaque du Printemps : près de 24 000 fiches clients liées au service mariage en fuite <https://www.cyberattaque.org/cyberattaque-du-printemps-pres-de-24-000-fiches-clients-liees-au-service-mariage-en-fuite/>
  - 2026-12-08 Microsoft publie le plus important Patch Tuesday de son histoire, corrigeant 1 541 failles <https://www.cyberattaque.org/microsoft-corrige-plus-de-1-300-failles-de-securite-un-record-historique/>
  - … 14 more: `python3 tools/plan_sweep.py <run-id> --items cyberattaque-org`
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 74 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 12 unseen in-window item(s)
  - 2026-12-09 Sans AI, une police qui bloque la copie des textes par l’IA <https://dcod.ch/2026/12/09/sans-ai-police-qui-bloque-la-copie/>
  - 2026-12-09 Les attaques pilotées par l’IA dépassent le rythme humain <https://dcod.ch/2026/12/09/attaques-ia-depassent-humain/>
  - 2026-12-09 IA et cybersécurité : 12 actualités clés du 9 décembre 2026 (dont AI Act) <https://dcod.ch/2026/12/09/ia-et-cybersecurite-12-actualites-cles-du-9-decembre-2026-dont-ai-act/>
  - 2026-12-09 Expresso 9.12 : Des rançonneurs réclament 80 millions à Nestlé <https://dcod.ch/2026/12/09/expresso-9-12-des-ranconneurs-reclament-80-millions-a-nestle/>
  - 2026-12-08 Le Grand Zurich s’impose comme un pôle d’IA physique <https://dcod.ch/2026/12/08/le-grand-zurich-pole-ia/>
  - 2026-12-08 L’ENISA prend une place clé dans le suivi mondial des failles <https://dcod.ch/2026/12/08/enisa-suivi-mondial-des-failles/>
  - 2026-12-08 Cyberattaques : 12 piratages d’ampleur du 8 décembre 2026 (dont Gouvernement du Canada) <https://dcod.ch/2026/12/08/cyberattaques-12-piratages-dampleur-du-8-decembre-2026-dont-gouvernement-du-canada/>
  - 2026-12-08 Expresso 8.12 : Une faille Exchange zéro-day est exploitée <https://dcod.ch/2026/12/08/expresso-8-12-une-faille-exchange-zero-day-est-exploitee/>
  - 2026-12-07 INTERPOL adopte la Silver Notice comme alerte permanente <https://dcod.ch/2026/12/07/interpol-adopte-la-silver-notice/>
  - 2026-12-07 Slopaganda désigné mot de l’année 2026 par Oxford <https://dcod.ch/2026/12/07/slopaganda/>
  - 2026-12-07 Failles & zero-day : 12 vulnérabilités critiques du 7 décembre 2026 (dont Chrome) <https://dcod.ch/2026/12/07/failles-zero-day-12-vulnerabilites-critiques-du-7-decembre-2026-dont-chrome/>
  - 2026-12-07 Expresso 7.12 : La Grèce met hors ligne son portail fiscal <https://dcod.ch/2026/12/07/expresso-7-12-la-grece-met-hors-ligne-son-portail-fiscal/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## ec-digital-strategy-newsroom — European Commission — Shaping Europe's Digital Future [standard/active, new, lookback 74 h, rss, rel A]
url https://digital-strategy.ec.europa.eu/en/news · feed https://digital-strategy.ec.europa.eu/en/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 Commission designates Amazon's and Microsoft's cloud services under the Digital Markets Act <https://digital-strategy.ec.europa.eu/en/news/commission-designates-amazons-and-microsofts-cloud-services-under-digital-markets-act>
notes …s/source_health.py. | 2026-11-02 intel run (S2): `feed https://digital-strategy.ec.europa.eu/en/rss.xml 15` returns ten dated items; content is general digital policy (DSA, AI Act), nothing to change.

## infoguard-ch — InfoGuard [standard/active, new, lookback 74 h, rss, rel B]
url https://www.infoguard.ch/en/blog · feed https://www.infoguard.ch/en/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-07 Managed Risk Exposure: Why modern Cyber Defense begins before the Alarm goes off <https://www.infoguard.ch/en/blog/managed-risk-exposure-as-keyfactors>
notes …026-07-05 admiralty audit: B — original Swiss IR research (own caseload) mixed with marketing; regionally valuable. HIGH->B, stays active. | 2026-09-30 intel run (S2): an RSS feed exists at this path.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 74 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 41 unseen in-window item(s) · the 8 with a security word in the title lead, newest first within each group
  - 2026-12-09 Microsoft .NET : l'Anssi alerte sur une faille critique déjà exploitée <https://www.lemondeinformatique.fr/cybersecurite-conformite/microsoft-net-l-anssi-alerte-sur-une-faille-critique-deja-exploitee>
  - 2026-12-08 Cybersécurité : Okta alerte sur la prolifération des agents IA en entreprise <https://www.lemondeinformatique.fr/cybersecurite-conformite/cybersecurite-okta-alerte-sur-la-proliferation-des-agents-ia-en-entreprise>
  - 2026-12-08 Cybersécurité : 130 M€ fléchés vers l’IA défensive dans le plan de 200 millions de l’État <https://www.lemondeinformatique.fr/cybersecurite-conformite/cybersecurite-130-m-fleches-vers-l-ia-defensive-dans-le-plan-de-200-millions-de-l-etat>
  - 2026-12-07 Les cyberattaques paralysent les usines et perturbent les opérations financières en Asie <https://www.lemondeinformatique.fr/cybersecurite-conformite/les-cyberattaques-paralysent-les-usines-et-perturbent-les-operations-financieres-en-asie>
  - 2026-12-07 Microsoft Exchange : une faille zero-day critique activement exploitée <https://www.lemondeinformatique.fr/cybersecurite-conformite/microsoft-exchange-une-faille-zero-day-critique-activement-exploitee>
  - 2026-12-07 Standard Chartered suspend ses services bancaires en ligne pour renforcer sa cybersécurité <https://www.lemondeinformatique.fr/cybersecurite-conformite/standard-chartered-suspend-ses-services-bancaires-en-ligne-pour-renforcer-sa-cybersecurite>
  - 2026-12-07 Microsoft 365 : une campagne de phishing compromet 305 organisations <https://www.lemondeinformatique.fr/cybersecurite-conformite/microsoft-365-une-campagne-de-phishing-compromet-305-organisations>
  - 2026-12-07 Artex aurait été utilisé pour pirater des systèmes de la CIA et du FBI <https://www.lemondeinformatique.fr/cybersecurite-conformite/artex-aurait-ete-utilise-pour-pirater-des-systemes-de-la-cia-et-du-fbi> [covered? artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100; artex → 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial]
  - 2026-12-09 Choisir la meilleure entreprise de portage salarial pour un freelance IT au TJM élevé <https://www.lemondeinformatique.fr/publi_info/choisir-la-meilleure-entreprise-de-portage-salarial-pour-un-freelance-it-au-tjm-eleve>
  - 2026-12-09 Meta perd son bras de fer judiciaire contre l'Europe sur la publicité ciblée <https://www.lemondeinformatique.fr/cybersecurite-conformite/meta-perd-son-bras-de-fer-judiciaire-contre-l-europe-sur-la-publicite-ciblee>
  - 2026-12-09 Accenture et HEC Paris s’allient pour former les futurs managers de l’IA <https://www.lemondeinformatique.fr/donnees-ia/accenture-et-hec-paris-s-allient-pour-former-les-futurs-managers-de-l-ia>
  - … 30 more: `python3 tools/plan_sweep.py <run-id> --items le-monde-info`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ncc-research — NCC Group Research [standard/active, new, lookback 98 h, bridge, rel B]
url https://www.nccgroup.com/research-blog/ · recipe `sitemap https://www.nccgroup.com/research-blog/ --prefix https://www.nccgroup.com/research/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  macos n day exploit generation using patch diffing in the llm era <https://www.nccgroup.com/research/macos-n-day-exploit-generation-using-patch-diffing-in-the-llm-era/>
  -  technical advisory microsoft windows kernel pointers disclosed to removable media via ntfs <https://www.nccgroup.com/research/technical-advisory-microsoft-windows-kernel-pointers-disclosed-to-removable-media-via-ntfs/>
notes …ed exists, so the probe reads the research-blog listing page as an undated sitemap (v4.68: links under /research/, compared with the last fire's read). Prompted by the 2026-12-06T0355Z-intel retro R5.

## ncsc-ie — NCSC Ireland [standard/active, new, lookback 74 h, rss, rel A]
url https://www.ncsc.gov.ie/news/ · feed https://www.ncsc.gov.ie/news/alerts.rss
probe: new, 4 unseen in-window item(s)
  - 2026-12-09 Critical Vulnerability in F5 BIG-IP (CVE-2026-145717) <https://www.ncsc.gov.ie/pdfs/2612090318_CVE-2026-145717.pdf>
  - 2026-12-09 Critical Vulnerability Microsoft .NET (CVE-2026-142748) <https://www.ncsc.gov.ie/pdfs/2612090276_CVE-2026-142748.pdf>
  - 2026-12-08 Critical Vulnerability in TeamViewer (CVE-2026-125690) <https://www.ncsc.gov.ie/pdfs/2612080333_CVE-2026-125690.pdf>
  - 2026-12-08 Critical Vulnerability in Microsoft Exchange Server (CVE-2026-145693) <https://www.ncsc.gov.ie/pdfs/2612080338_CVE-2026-145693.pdf> [covered? CVE-2026-145693 → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 74 h, rss, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 20 unseen in-window item(s) · the feed reaches back only to 2026-12-08T11:21Z: read the listing for what the source published between the lookback start and then · the 4 with a security word in the title lead, newest first within each group
  - 2026-12-09 Abacus Research kämpft gegen KI-gestützten Cyberangriff <https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff>
  - 2026-12-09 Microsoft warnt vor aktiv ausgenutzter Zero-Day-Lücke in Exchange Server <https://www.netzwoche.ch/news/2026-12-09/microsoft-warnt-vor-aktiv-ausgenutzter-zero-day-luecke-in-exchange-server>
  - 2026-12-08 Update: Bundesrat will UNO-Konvention gegen Cyberkriminalität unterzeichnen <https://www.netzwoche.ch/news/2025-01-06/un-verabschieden-abkommen-gegen-cyberkriminalitaet>
  - 2026-12-08 Phisher erlangen Zugriff auf Helsana Konten <https://www.netzwoche.ch/news/2026-12-08/phisher-erlangen-zugriff-auf-helsana-konten>
  - 2026-12-09 Whatsapp warnt vor verdächtigen Nachrichten <https://www.netzwoche.ch/news/2026-12-09/whatsapp-warnt-vor-verdaechtigen-nachrichten>
  - 2026-12-09 Googles neues KI-Modell bearbeitet Objekte auf Bildern und versteht Bildserien <https://www.netzwoche.ch/news/2026-12-09/googles-neues-ki-modell-bearbeitet-objekte-auf-bildern-und-versteht-bildserien>
  - 2026-12-09 Noser Engineering besetzt Winterthurer Filialleitung neu und erweitert Führungsteam <https://www.netzwoche.ch/news/2026-12-09/noser-engineering-besetzt-winterthurer-filialleitung-neu-und-erweitert>
  - 2026-12-09 Wie die Generation Alpha KI nutzt <https://www.netzwoche.ch/news/2026-12-09/wie-die-generation-alpha-ki-nutzt>
  - 2026-12-09 Peinliche Momente in der Öffentlichkeit <https://www.netzwoche.ch/netzwitzig/2026-12-09/peinliche-momente-in-der-oeffentlichkeit>
  - 2026-12-09 BIT beschafft IT-Dienstleistungen für bis zu einer halben Milliarde Franken <https://www.netzwoche.ch/news/2026-12-09/bit-beschafft-it-dienstleistungen-fuer-bis-zu-einer-halben-milliarde-franken>
  - 2026-12-09 Microsoft fordert schärfere KI-Regulierung <https://www.netzwoche.ch/news/2026-12-09/microsoft-fordert-schaerfere-ki-regulierung>
  - 2026-12-09 iWay holt Security- und VoIp-Experten von Swisscom <https://www.netzwoche.ch/news/2026-12-09/iway-holt-security-und-voip-experten-von-swisscom>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items netzwoche`
notes …> hrefs) without a feed and `extract <article>` reads the body; WebFetch is no longer needed for the listing. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 74 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-09T15:20Z: read the listing for what the source published between the lookback start and then
  - 2026-12-09 PSV fight back to draw with Atletico Madrid after controversial penalty <https://nltimes.nl/2026/12/09/psv-fight-back-draw-atletico-madrid-controversial-penalty>
  - 2026-12-09 Dutch watchdog accepts bol's plans to improve protections for shoppers and sellers <https://nltimes.nl/2026/12/09/dutch-watchdog-accepts-bols-plans-improve-protections-shoppers-sellers>
  - 2026-12-09 Arson a possible cause of hydrogen pipeline fire that halted Rotterdam port traffic <https://nltimes.nl/2026/12/09/arson-possible-cause-hydrogen-pipeline-fire-halted-rotterdam-port-traffic>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## openssf-policy — OpenSSF Policy [standard/candidate, new, lookback 74 h, rss, rel C]
url https://openssf.org/policy/ · feed https://openssf.org/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 The Next Chapter: What comes after slsa-github-generator and slsa-verifier <https://openssf.org/blog/2026/12/09/the-next-chapter-what-comes-after-slsa-github-generator-and-slsa-verifier/>
  - 2026-12-08 From Seoul: Launching K-OSSC and a Korean-Language Practitioner’s Guide to the EU CRA <https://openssf.org/blog/2026/12/07/from-seoul-launching-k-ossc-and-a-korean-language-practitioners-guide-to-the-eu-cra/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## safeonweb-be — Centre for Cybersecurity Belgium (CCB) — Safe On Web [standard/active, new, lookback 74 h, bridge, rel B]
url https://safeonweb.be/en · feed https://safeonweb.be/en/rss · recipe `url https://safeonweb.be/en`
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 Warning: scammers can imitate your boss's voice <https://safeonweb.be/en/news/warning-scammers-can-imitate-your-bosss-voice>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-30). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sekoia — Sekoia.io blog [standard/active, new, lookback 74 h, rss, rel B]
url https://www.sekoia.com/blog · feed https://www.sekoia.com/blog/rss.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-08 What CISOs Must Ask Before Handing Work To AI Agents <https://www.sekoia.com/blog/what-cisos-should-ask-before-handing-work-to-ai-agents>
  - 2026-12-08 MI6 Warns On AI Warfare: What It Means For Cyber Defense <https://www.sekoia.com/blog/when-intelligence-becomes-the-threat-cyber-defense-must-evolve>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## senthorus-ch — Senthorus SOC Research Blog [standard/candidate, new, lookback 74 h, rss, rel C]
url https://blog.senthorus.ch · feed https://blog.senthorus.ch/index.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-07 Cybersecurity Week in Review: November 30–December 6, 2026 <https://blog.senthorus.ch/posts/weekly_reviews/07_12_2026/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, new, lookback 74 h, rss, rel C]
url https://www.swisscybersecurity.net/ · feed https://www.swisscybersecurity.net/rss.xml
probe: new, 20 unseen in-window item(s) · the feed reaches back only to 2026-12-07T07:00Z: read the listing for what the source published between the lookback start and then · the 7 with a security word in the title lead, newest first within each group
  - 2026-12-09 Abacus Research kämpft gegen KI-gestützten Cyberangriff <https://www.swisscybersecurity.net/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff>
  - 2026-12-09 Microsoft warnt vor aktiv ausgenutzter Zero-Day-Lücke in Exchange Server <https://www.swisscybersecurity.net/news/2026-12-09/microsoft-warnt-vor-aktiv-ausgenutzter-zero-day-luecke-in-exchange-server>
  - 2026-12-08 Update: Bundesrat will UNO-Konvention gegen Cyberkriminalität unterzeichnen <https://www.swisscybersecurity.net/news/2025-01-06/un-verabschieden-abkommen-gegen-cyberkriminalitaet>
  - 2026-12-08 Phisher erlangen Zugriff auf Helsana Konten <https://www.swisscybersecurity.net/news/2026-12-08/phisher-erlangen-zugriff-auf-helsana-konten>
  - 2026-12-08 Hacker erbeuten Datenbank-Backups von Infomaniak-Kunden <https://www.swisscybersecurity.net/news/2026-12-08/hacker-erbeuten-datenbank-backups-von-infomaniak-kunden> [covered? infomaniak → 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily]
  - 2026-12-08 Cyberkriminelle nehmen Nestlé ins Visier <https://www.swisscybersecurity.net/news/2026-12-08/cyberkriminelle-nehmen-nestle-ins-visier>
  - 2026-12-07 OpenAI und Anthropic warnen vor Schwachstellen in weit verbreiteter Kryptografie <https://www.swisscybersecurity.net/news/2026-12-07/openai-und-anthropic-warnen-vor-schwachstellen-in-weit-verbreiteter-kryptografie>
  - 2026-12-09 Die Gefahren von morgen schon heute <https://www.swisscybersecurity.net/news/2026-11-27/die-gefahren-von-morgen-schon-heute>
  - 2026-12-09 Whatsapp warnt vor verdächtigen Nachrichten <https://www.swisscybersecurity.net/news/2026-12-09/whatsapp-warnt-vor-verdaechtigen-nachrichten>
  - 2026-12-09 Peinliche Momente in der Öffentlichkeit <https://www.swisscybersecurity.net/netzwitzig/2026-12-09/peinliche-momente-in-der-oeffentlichkeit>
  - 2026-12-09 Microsoft fordert schärfere KI-Regulierung <https://www.swisscybersecurity.net/news/2026-12-09/microsoft-fordert-schaerfere-ki-regulierung>
  - 2026-12-09 iWay holt Security- und VoIp-Experten von Swisscom <https://www.swisscybersecurity.net/news/2026-12-09/iway-holt-security-und-voip-experten-von-swisscom>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items swisscybersecurity-net`
notes …ed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## zataz — ZATAZ.COM [standard/active, new, lookback 74 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 14 unseen in-window item(s) · the 9 with a security word in the title lead, newest first within each group
  - 2026-12-08 NRG Energy divulgue un vol de données clients <https://www.zataz.com/nrg-energy-divulgue-un-vol-de-donnees-clients/>
  - 2026-12-08 LG Energy Solution relance ses usines après une attaque <https://www.zataz.com/lg-energy-solution-relance-ses-usines-apres-une-attaque/>
  - 2026-12-08 Des failles dans des pilotes NVIDIA secondent des pirates <https://www.zataz.com/des-failles-dans-des-pilotes-nvidia-secondent-des-pirates/>
  - 2026-12-08 Quand l’IA s’attaque aux retraités <https://www.zataz.com/quand-lia-sattaque-aux-retraites/>
  - 2026-12-07 Linux corrige une faille de pare-feu vieille de 20 ans <https://www.zataz.com/linux-corrige-une-faille-de-pare-feu-vieille-de-20-ans/>
  - 2026-12-07 DoorDash piraté avec l’aide de l’IA, des données clients dérobées <https://www.zataz.com/doordash-pirate-avec-laide-de-lia-des-donnees-clients-derobees/>
  - 2026-12-07 Handala revendique le piratage de prisons américaines <https://www.zataz.com/handala-revendique-le-piratage-de-prisons-americaines/>
  - 2026-12-07 Gironde numérique : les pirates revendiquent le vol de milliers de docs et lancent des phishing <https://www.zataz.com/gironde-numerique-les-pirates-revendiquent-le-vol-de-milliers-de-documents/>
  - 2026-12-07 Un pirate revendique 29 publications de données « made in France » ! <https://www.zataz.com/un-pirate-revendique-29-publications-de-donnees-made-in-france/>
  - 2026-12-08 Des identifiants Azure API Management dérobés <https://www.zataz.com/des-identifiants-azure-api-management-derobes/>
  - 2026-12-08 Godfather Tech, la fraude bancaire sur Android <https://www.zataz.com/godfather-tech-la-fraude-bancaire-sur-android/>
  - 2026-12-08 Des domaines suspects imitent des sites éducatifs <https://www.zataz.com/des-domaines-suspects-imitent-des-sites-educatifs/>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items zataz`
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## cert-lv — CERT.LV (Latvia national CERT) [standard/active, new, lookback 74 h, bridge, rel A]
url https://cert.lv/lv/zinas · feed https://cert.lv/lv/feed/atom/zinas
probe: new, 2 unseen in-window item(s)
  - 2026-12-08 Aizsardzības ministrija aicina pilnveidot datu šifrēšanas risinājumus un gatavoties pārejai uz pēc kvantu kriptogrāfijas risinājumiem <https://cert.lv/lv/2026/12/aizsardzibas-ministrija-aicina-pilnveidot-datu-sifresanas-risinajumus-un-gatavoties-parejai-uz-pec-kvantu-kriptografijas-risinajumiem>
  - 2026-12-07 Kiberlaikapstākļi 2026 |NOVEMBRIS <https://cert.lv/lv/2026/12/kiberlaikapstakli-2026-novembris>
notes …record every fire instead of waiting for rotation (30 dated items, newest 2026-11-17). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## anssi-cyber-gouv-actualites — ANSSI (cyber.gouv.fr actualités) [standard/active, new, lookback 74 h, bridge, rel A]
url https://cyber.gouv.fr/actualites/ · recipe `sitemap https://cyber.gouv.fr/sitemap.xml --prefix https://cyber.gouv.fr/actualites/`
probe: new, 4 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-08 retour sur la journee evaluation securite ia de linesia <https://cyber.gouv.fr/actualites/retour-sur-la-journee-evaluation-securite-ia-de-linesia/>
  - 2026-12-08 la cnil inria le peren et lanssi publient paname <https://cyber.gouv.fr/actualites/la-cnil-inria-le-peren-et-lanssi-publient-paname/>
  - 2026-12-08 resultats enquete maturite beneficiaires open source <https://cyber.gouv.fr/actualites/resultats-enquete-maturite-beneficiaires-open-source/> [listed before: its lastmod moved, not a new post]
  - 2026-12-07 avis de lanssi sur avancees permises par lia et leur impact sur la cryptographie <https://cyber.gouv.fr/actualites/avis-de-lanssi-sur-avancees-permises-par-lia-et-leur-impact-sur-la-cryptographie/> [listed before: its lastmod moved, not a new post]
notes …re treating it as new. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## cybercrimepolice-ch — cybercrimepolice.ch (Swiss cantonal police warning platform) [standard/candidate, new, lookback 74 h, rss, rel A]
url https://www.cybercrimepolice.ch/de/ · feed https://cybercrimepolice.ch/de/rss-feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-09 Angeblicher Amavita-Rabattcode für Erste-Hilfe-Sets <https://cybercrimepolice.ch/de/faelle/angeblicher-amavita-rabattcode-fuer-erste-hilfe-sets>
notes …e/rss-feed 12` gives exact pubDates and `extract https://cybercrimepolice.ch/de/faelle` a dated listing; it carried the first police statement on the PK Softech incident, used in the 2026-10-09 entry.

## europol-newsroom — Europol newsroom [standard/active, new, lookback 74 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 2 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging, 1 triaged and dropped by an earlier fire (`--items europol-newsroom` lists them)
  -  New EU-wide system helps police identify suspects known across borders <https://www.europol.europa.eu/media-press/newsroom/news/new-eu-wide-system-helps-police-identify-suspects-known-across-borders>
  -  Global efforts intensify: Project MEDUSA steps up action against drug-facilitated sexual abuse <https://www.europol.europa.eu/media-press/newsroom/news/global-efforts-intensify-project-medusa-steps-action-against-drug-facilitated-sexual-abuse>
notes …l --direct <item>` and its datePublished give them. | 2026-11-16 (intel): recipe confirmed. Item dates come from `url --direct <item URL>` (datePublished); the body is in window.SERVER_DATA node.body.

## golem-security — Golem.de Security [standard/candidate, new, lookback 74 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 20 unseen in-window item(s) · the 7 with a security word in the title lead, newest first within each group
  - 2026-12-09 Webbrowser: 273 Sicherheitslücken in Google Chrome entdeckt <https://www.golem.de/news/webbrowser-273-sicherheitsluecken-in-google-chrome-entdeckt-2612-216177.html>
  - 2026-12-09 Windows, Office, Exchange: Microsoft schließt mehr als 1.300 Sicherheitslücken <https://www.golem.de/news/windows-office-exchange-microsoft-schliesst-mehr-als-1-300-sicherheitsluecken-2612-216160.html>
  - 2026-12-08 Anzeige: IT-Sicherheit: Bei Cyberangriffen richtig reagieren <https://www.golem.de/news/anzeige-it-sicherheit-bei-cyberangriffen-richtig-reagieren-2612-216152.html>
  - 2026-12-08 Über TCP-Ports: Neun Jahre alte Linux-Lücke ermöglicht Lauschangriff <https://www.golem.de/news/ueber-tcp-ports-neun-jahre-alte-linux-luecke-ermoeglicht-lauschangriff-2612-216127.html>
  - 2026-12-08 Südkorea: Großer Cloudanbieter über Lücke in Nvidia-Treiber gehackt <https://www.golem.de/news/suedkorea-grosser-cloudanbieter-ueber-luecke-in-nvidia-treiber-gehackt-2612-216117.html>
  - 2026-12-07 Datenschutz: Hisense-Fernseher senden alle 2,7 Sekunden Daten an Werbepartner in Israel <https://www.golem.de/news/datenschutz-hisense-fernseher-senden-alle-2-7-sekunden-daten-an-werbepartner-in-israel-2612-216079.html>
  - 2026-12-07 Cyberangriffe auf US-Behörden: Verwendetes KI-Tool führt nach China <https://www.golem.de/news/cyberangriffe-auf-us-behoerden-verwendetes-ki-tool-fuehrt-nach-china-2612-216070.html>
  - 2026-12-09 Anzeige: 4K-Mini-Überwachungskamera mit Akku zum Tiefstpreis bei Amazon <https://www.golem.de/news/anzeige-4k-mini-ueberwachungskamera-mit-akku-zum-tiefstpreis-bei-amazon-2612-216188.html>
  - 2026-12-09 Router: Nur noch aktuelles OpenWRT bekommt Support <https://www.golem.de/news/sicherheitsupdates-fuer-router-openwrt-schraenkt-security-support-ein-2612-216182.html>
  - 2026-12-09 NemesIIS: Kritische .Net-Lücke gefährdet Millionen von Windows-Systemen <https://www.golem.de/news/nemesiis-kritische-net-luecke-gefaehrdet-millionen-von-windows-systemen-2612-216167.html>
  - 2026-12-09 KI und Verschlüsselung: Anthropic begrenzt Claude bei Kryptografie <https://www.golem.de/news/ki-und-verschluesselung-anthropic-zieht-bei-claude-die-krypto-bremse-2612-216157.html>
  - 2026-12-08 Quantenrisiko: Binance verschiebt Bitcoin im Wert von 15 Milliarden US-Dollar <https://www.golem.de/news/quantenrisiko-binance-verschiebt-bitcoin-im-wert-von-15-milliarden-us-dollar-2612-216126.html>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items golem-security`
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 74 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: new, 15 unseen in-window item(s) · the 4 with a security word in the title lead, newest first within each group
  - 2026-12-09 Le Conseil fédéral va signer la Convention de l’ONU contre la cybercriminalité (update) <https://www.ictjournal.ch/news/2026-12-09/le-conseil-federal-va-signer-la-convention-de-lonu-contre-la-cybercriminalite>
  - 2026-12-08 Entre essor de l’IA et dépendances IT, les cyberrisques s’accentuent pour la finance suisse <https://www.ictjournal.ch/etudes/2026-12-08/entre-essor-de-lia-et-dependances-it-les-cyberrisques-saccentuent-pour-la-finance>
  - 2026-12-08 Microsoft alerte sur une faille zero-day exploitée dans Exchange Server <https://www.ictjournal.ch/news/2026-12-08/microsoft-alerte-sur-une-faille-zero-day-exploitee-dans-exchange-server>
  - 2026-12-07 Failles cryptographiques: OpenAI et Anthropic sortent du silence <https://www.ictjournal.ch/news/2026-12-07/failles-cryptographiques-openai-et-anthropic-sortent-du-silence>
  - 2026-12-09 Samsung projette de construire des datacenters flottants <https://www.ictjournal.ch/news/2026-12-09/samsung-projette-de-construire-des-datacenters-flottants>
  - 2026-12-09 Bientôt la possibilité de changer d’agent IA sans repartir de zéro? <https://www.ictjournal.ch/news/2026-12-09/bientot-la-possibilite-de-changer-dagent-ia-sans-repartir-de-zero>
  - 2026-12-09 L’IA gagne du terrain chez les entrepreneurs suisses <https://www.ictjournal.ch/etudes/2026-12-09/lia-gagne-du-terrain-chez-les-entrepreneurs-suisses>
  - 2026-12-09 Tesla et SpaceX abandonnent leur projet de fusion <https://www.ictjournal.ch/news/2026-12-09/tesla-et-spacex-abandonnent-leur-projet-de-fusion>
  - 2026-12-08 L'EPFZ développe un capteur dentaire pour communiquer en silence avec l'IA <https://www.ictjournal.ch/news/2026-12-08/lepfz-developpe-un-capteur-dentaire-pour-communiquer-en-silence-avec-lia>
  - 2026-12-08 L’OFIT sélectionne ses prestataires pour un marché IT de près d’un demi-milliard <https://www.ictjournal.ch/news/2026-12-08/lofit-selectionne-ses-prestataires-pour-un-marche-it-de-pres-dun-demi-milliard>
  - 2026-12-08 Un nouveau modèle d’IA européen marche sur les traces d’Apertus <https://www.ictjournal.ch/news/2026-12-08/un-nouveau-modele-dia-europeen-marche-sur-les-traces-dapertus>
  - 2026-12-07 Le Conseil fédéral fixe ses priorités numériques pour 2027 <https://www.ictjournal.ch/news/2026-12-07/le-conseil-federal-fixe-ses-priorites-numeriques-pour-2027>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items ictjournal-ch`
notes …. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 74 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 Ein KI-Erdbeben bedroht die Privatsphäre im Internet. Was ist nun sicher? <https://www.nzz.ch/technologie/ein-ki-erdbeben-bedroht-die-privatsphaere-im-internet-was-ist-nun-sicher-ld.10081150>
  - 2026-12-08 China präsentiert einen humanoiden Kriegsroboter. Er soll künftig Schwärme von autonomen Kampfmaschinen lenken <https://www.nzz.ch/technologie/china-praesentiert-einen-humanoiden-kriegsroboter-er-soll-kuenftig-schwaerme-von-autonomen-kampfmaschinen-lenken-ld.10085303>
  - 2026-12-07 Der Nvidia-Skandal lässt die China-Hardliner in Washington erstarken <https://www.nzz.ch/technologie/der-nvidia-skandal-laesst-die-china-hardliner-in-washington-erstarken-ld.10084725>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 74 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 60 unseen in-window item(s) · the feed reaches back only to 2026-12-07T20:31Z: read the listing for what the source published between the lookback start and then · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-09 Angriffe auf Nestlé und Co. – Hacker nutzen KI – doch grösste Schwachstelle bleibt der Mensch <https://www.srf.ch/news/wirtschaft/angriffe-auf-nestle-und-co-hacker-nutzen-ki-doch-groesste-schwachstelle-bleibt-der-mensch>
  - 2026-12-07 Mutmasslicher Datendiebstahl – Nestlé untersucht möglichen Cyberangriff <https://www.srf.ch/news/wirtschaft/mutmasslicher-datendiebstahl-nestle-untersucht-moeglichen-cyberangriff>
  - 2026-12-10 Einigung auf Rechtsrahmen – EU ebnet Weg für den digitalen Euro <https://www.srf.ch/news/wirtschaft/einigung-auf-rechtsrahmen-eu-ebnet-weg-fuer-den-digitalen-euro>
  - 2026-12-10 Leitzins in den USA – US-Notenbank hebt Leitzins um 0.25 Prozentpunkte an <https://www.srf.ch/news/international/leitzins-in-den-usa-us-notenbank-hebt-leitzins-um-0-25-prozentpunkte-an>
  - 2026-12-10 Verspäteter Quartalsbericht – Nvidia drohen wegen Lieferungen nach Taiwan hohe Strafen <https://www.srf.ch/news/wirtschaft/verspaeteter-quartalsbericht-nvidia-drohen-wegen-lieferungen-nach-taiwan-hohe-strafen>
  - … 55 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …es not index same-day Swiss stories; the Bern butcher case was on the RSS https://www.srf.ch/news/bnf/rss/1646 at 2026-11-05 19:25+01:00 and in the swissinfo and SRF listings. | 2026-11-12 (S2): the feed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 74 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 23 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-08 UNO-Wasserkonferenz in Abu Dhabi: Schweiz stellt Unterstützung vulnerabler Gruppen und Wasserdiplomatie ins Zentrum <https://www.admin.ch/de/newnsb/SMr7l9GRhSZS>
  - 2026-12-09 Neue Phase der Migrationszusammenarbeit mit Marokko <https://www.admin.ch/de/newnsb/sFskNp13Edxh>
  - 2026-12-09 Schweiz und EU tauschen sich über Entwicklungen im Landverkehr aus <https://www.admin.ch/de/newnsb/8AJvgBlp45GE>
  - 2026-12-09 In der Schweiz wird viel gearbeitet, aber unter guten Bedingungen <https://www.admin.ch/de/newnsb/ZFYmFgfPVIb5>
  - 2026-12-09 Verkehrsprognose Weihnachtsferien 2026/27 <https://www.admin.ch/de/newnsb/VlnpGtItgDya>
  - 2026-12-09 Emissionsergebnis der Bundesanleihen <https://www.admin.ch/de/newnsb/AfVQYXmdaqm1>
  - 2026-12-09 Vogelgrippe: Beobachtungsgebiet am Bodensee, am Zürichsee und an Rheinabschnitten festgelegt <https://www.admin.ch/de/newnsb/dxqoJP7OEySb>
  - 2026-12-08 Berufliche Eingliederung: EDI und SAV ziehen positive Bilanz zum Dialogtool «reWork Profil» <https://www.admin.ch/de/newnsb/pqMU16hbwzav>
  - 2026-12-08 Online-Handel: Schweizer Zoll stellt bei Schwerpunktkontrolle zahlreiche verbotene Waren fest <https://www.admin.ch/de/newnsb/n3Oy3bO0Lu3P>
  - 2026-12-08 Positive Entwicklung der Schweizer Marktbranchen im 3. Quartal 2026: Anstieg der Umsätze und der Beschäftigung <https://www.admin.ch/de/newnsb/V6ovmD9PIHDD>
  - 2026-12-08 Neue Eidgenössische Anleihe <https://www.admin.ch/de/newnsb/PcZ6rZ0FXiDn>
  - 2026-12-07 Gewaltsame Auseinandersetzungen im Bundesasylzentrum Glaubenberg <https://www.admin.ch/de/newnsb/AMppUF3bJK9e>
  - … 11 more: `python3 tools/plan_sweep.py <run-id> --items news-admin-ch`
notes …e not cyber items, so content_scope is general-news. | 2026-12-02 2026-12-02 (intel run): promoted candidate to active, sources.promotion_due (cited by published entries from at least 3 distinct runs)

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 74 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 28 unseen in-window item(s) · the 8 with a security word in the title lead, newest first within each group
  - 2026-12-09 NemesIIS et iis2bleed : deux failles exposent les serveurs Web IIS à une prise de contrôle à distance <https://www.it-connect.fr/nemesiis-iis2bleed-failles-iis-cve-2026-142748/>
  - 2026-12-08 Patch Tuesday – Décembre 2026 : 1 327 failles corrigées, mais pas la zero-day d’Exchange <https://www.it-connect.fr/patch-tuesday-decembre-2026-recapitulatif/>
  - 2026-12-08 NHN Cloud : des failles dans les pilotes NVIDIA exploitées pour pirater ses hyperviseurs <https://www.it-connect.fr/nhn-cloud-piratage-pilotes-nvidia/>
  - 2026-12-08 G.SKILL piraté : le logiciel RGB de ses barrettes de RAM cachait un malware <https://www.it-connect.fr/gskill-site-pirate-trident-z-lighting-control-porte-derobee/>
  - 2026-12-08 Telegram : un simple message vocal pouvait pirater votre appareil à cause de cette faille <https://www.it-connect.fr/telegram-faille-rce-message-vocal-ffmpeg/>
  - 2026-12-07 Exchange Server : cette faille zero-day dans Outlook Web Access permet de lire vos e-mails <https://www.it-connect.fr/cve-2026-145693-exchange-zero-day-owa/> [covered? CVE-2026-145693 → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-07 TeamViewer bloque les nouvelles connexions vers ses clients vulnérables, à cause d’une faille critique <https://www.it-connect.fr/teamviewer-faille-cve-2026-125690/>
  - 2026-12-07 ARTEX : le honeypot ArtexPot pirate les agents IA qui l’attaquent ! <https://www.it-connect.fr/artexpot-honeypot-artex-agents-ia/> [covered? artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100; artex → 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial]
  - 2026-12-09 Explorateur de Windows : 3 alternatives open source à découvrir <https://www.it-connect.fr/3-alternatives-explorateur-fichiers-windows/>
  - 2026-12-09 Connecteur Microsoft 365 de Claude : Anthropic assouplit les règles le 9 décembre 2026 <https://www.it-connect.fr/claude-connecteur-microsoft-365-outils-ecriture/>
  - 2026-12-09 Google lance Nano Banana 3 pour éditer vos images IA : calques, SVG, fonds transparents… <https://www.it-connect.fr/nano-banana-3-google-modele-image/>
  - 2026-12-09 Thunderbird 162 : les boîtes partagées Microsoft 365 via Microsoft Graph sont prises en charge <https://www.it-connect.fr/thunderbird-162-boites-partagees-microsoft-365/>
  - … 16 more: `python3 tools/plan_sweep.py <run-id> --items it-connect`
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## transluce — Transluce (agent-activity research) [standard/candidate, new, lookback 74 h, bridge, rel B]
url https://transluce.org/agent-activity · recipe `sitemap https://transluce.org/sitemap.xml`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-09 eu ai office harmful manipulation <https://transluce.org/eu-ai-office-harmful-manipulation>
notes …thing by the next audit. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the sitemap lists 71 pages with lastmod (newest 2026-12-05).

## nextgov-fcw — Nextgov/FCW (US federal cybersecurity reporting) [standard/active, new, lookback 74 h, rss, rel B]
url https://www.nextgov.com/cybersecurity/ · feed https://www.nextgov.com/rss/cybersecurity/
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 Cyber auditor sues Pentagon over pause on CMMC audit requirements <https://www.nextgov.com/cybersecurity/2026/12/cyber-auditor-sues-pentagon-over-pause-cmmc-audit-requirements/417657/>
  - 2026-12-08 State Department probes hack of unclassified diplomat payment system <https://www.nextgov.com/cybersecurity/2026/12/state-dept-probes-hack-unclassified-diplomat-payment-system/417630/>
notes … probed. | 2026-11-21 (2026-11-21T0355Z-intel): S4: `feed https://www.nextgov.com/rss/cybersecurity/ 15` returns dated items and `extract` reads articles; rss_url set and fetch_method switched to rss.

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 74 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 288 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-09 London lanciert nationalen Cybersicherheitsplan <https://www.cash.ch/news/london-lanciert-nationalen-cybersicherheitsplan-991514>
  - 2026-12-09 Australien: Krisensitzung nach Cyberangriff auf Supermärkte <https://www.cash.ch/news/australien-krisensitzung-nach-cyberangriff-auf-supermarkte-991499>
  - 2026-12-08 Hackerangriff auf Munich Re und Ergo: Geschäft läuft grundsätzlich weiter <https://www.cash.ch/news/top-news/hackerangriff-auf-munich-re-und-ergo-geschaft-lauft-grundsatzlich-weiter-991206>
  - 2026-12-09 Aktien New York Schluss: Stabilisierungskurs hält nach Zinsprojektionen <https://www.cash.ch/news/aktien-new-york-schluss-stabilisierungskurs-halt-nach-zinsprojektionen-991780>
  - 2026-12-09 Fed hebt Leitzins im Kampf gegen Inflation abermals an <https://www.cash.ch/news/fed-hebt-leitzins-im-kampf-gegen-inflation-abermals-an-991774>
  - 2026-12-09 Devisen: US-Zinsaussichten lassen Dollarkurs vorübergehend ansteigen <https://www.cash.ch/news/devisen-us-zinsaussichten-lassen-dollarkurs-vorubergehend-ansteigen-991772>
  - … 282 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## edoeb-ch-press — EDOEB / FDPIC (Swiss Federal Data Protection and Information Commissioner), press releases [standard/candidate, new, lookback 74 h, bridge, rel A]
url https://www.edoeb.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.edoeb.admin.ch/sitemap/de.xml`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  test accordion faq <https://www.edoeb.admin.ch/de/test-accordion-faq>
notes …p carries no dates, so the probe compares its pages with the last fire's read and lists the pages added since (slug titles, take each page's date from the page). The first read only records the pages.

## cert-agid — CERT-AGID (Italian public-administration CERT) [standard/candidate, new, lookback 74 h, bridge, rel A]
url https://cert-agid.gov.it/news/ · feed https://cert-agid.gov.it/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 Campagna di phishing via PEC a tema BancoPosta mirata a truffare clienti di Poste Italiane <https://cert-agid.gov.it/news/campagna-di-phishing-via-pec-a-tema-bancoposta-mirata-a-truffare-clienti-di-poste-italiane/>
  - 2026-12-07 Crittografia post-quantistica: prepararsi oggi alle minacce di domani. Impatto sui servizi fiduciari in Italia <https://cert-agid.gov.it/news/crittografia-post-quantistica-prepararsi-oggi-alle-minacce-di-domani/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, new, lookback 74 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: new, 4 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-09 gesamtsanierung polizeikommando aarau kanton vergibt generalplanermandat neu <https://www.ag.ch/de/medien/medienmitteilungen?mm=gesamtsanierung-polizeikommando-aarau-kanton-vergibt-generalplanermandat-neu-8236bf48-af20-44fd-a9c7-fd443e877a33_de>
  - 2026-12-08 regierungsrat passt pflegeverordnung im bereich spezialisierte palliative care an <https://www.ag.ch/de/medien/medienmitteilungen?mm=regierungsrat-passt-pflegeverordnung-im-bereich-spezialisierte-palliative-care-an-0c3a87b0-fed8-45c0-b715-826584fad120_de>
  - 2026-12-07 bulletin zur regierungsratssitzung <https://www.ag.ch/de/medien/medienmitteilungen?mm=bulletin-zur-regierungsratssitzung-a3b43132-fa20-42c7-853e-833982011bcb_de>
  - 2026-12-07 arbeitslosenquote im november bei 3 2prozent <https://www.ag.ch/de/medien/medienmitteilungen?mm=arbeitslosenquote-im-november-bei-3-2prozent-cd2558b9-b6d8-4268-9d26-2353dc338f3c_de>
notes …d. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the export XML reads as a lastmod sitemap, each release titled from its ?mm= slug.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 74 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 16 unseen in-window item(s) · the 7 with a security word in the title lead, newest first within each group
  - 2026-12-09 Softwareanbieter Abacus von Cyberangriff betroffen <https://www.watson.ch/schweiz/digital/444510092-cyberangriff-auf-softwareanbieter-abacus>
  - 2026-12-09 Hacker erbeuten Backups von Infomaniak-Kunden <https://www.watson.ch/digital/datenschutz/158942868-hacker-erbeuten-datenbank-backups-von-infomaniak-kunden> [covered? infomaniak → 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily]
  - 2026-12-09 Australien: Krisensitzung nach Cyberangriff auf Woolworths-Supermärkte <https://www.watson.ch/digital/international/821713765-australien-krisensitzung-nach-cyberangriff-auf-woolworths-supermaerkte>
  - 2026-12-08 Aktivist erstellt 600 Millionen Fake-Datensätze, um Cyberkriminelle in die Falle zu locken <https://www.watson.ch/digital/japan/221250179-aktivist-erstellt-600-millionen-gefaelschte-datensaetze-aus-gruenden>
  - 2026-12-07 80 Millionen Dollar gefordert: Nestlé untersucht möglichen Cyberangriff <https://www.watson.ch/wirtschaft/schweiz/806686628-80-millionen-dollar-gefordert-nestle-untersucht-moeglichen-cyberangriff>
  - 2026-12-07 Helsana-Versicherte konnten sich nicht mehr anmelden – Krankenkasse bestätigt Datenabfluss <https://www.watson.ch/schweiz/digital/974808685-wurde-helsana-gehackt-das-sagt-die-krankenkasse>
  - 2026-12-07 LG stoppt nach Cyberangriff weltweite Batterieproduktion <https://www.watson.ch/digital/suedkorea/847808193-lg-stoppt-nach-cyberangriff-weltweite-batterieproduktion>
  - 2026-12-09 Neue Anti-KI-Schrift macht Texte im Netz für Bots unlesbar – doch es gibt einen Haken <https://www.watson.ch/digital/kuenstliche-intelligenz/161810318-gratis-tool-gegen-ki-training-so-versteckst-du-deine-texte-vor-crawlern>
  - 2026-12-09 Keine Überraschung: Das hat die Schweiz 2026 am meisten auf Google gesucht <https://www.watson.ch/schweiz/digital/269779974-crans-montana-wm-das-hat-die-schweiz-2026-am-meisten-gegoogelt>
  - 2026-12-08 «Praktisch null wert»: Experte warnt vor unterschätztem Risiko bei China-Autos <https://www.watson.ch/digital/auto/662211857-praktisch-null-wert-experte-warnt-vor-chinesischen-e-autos>
  - 2026-12-08 YouTube geht gegen KI-Stimmen vor <https://www.watson.ch/digital/social-media/500181012-youtube-fuehrt-neue-regeln-ein-und-geht-gegen-ki-stimmen-vor>
  - 2026-12-08 EU reguliert Cloud-Dienste von Amazon und Microsoft strenger <https://www.watson.ch/digital/amazon/499333923-eu-reguliert-cloud-dienste-von-amazon-und-microsoft-strenger>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items watson-ch-digital`
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 74 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 12 unseen in-window item(s)
  - 2026-12-09 Caspar Baader – der unglückliche Finder <https://onlinereports.ch/a/bundesratswahl-caspar-baader-der-unglueckliche-finder>
  - 2026-12-09 Bundesratswahl – eine Bühne für beide Basel <https://onlinereports.ch/a/bundesratswahl-eine-buehne-fuer-beide-basel>
  - 2026-12-09 Muttenz und Sissach lehnen Steuererhöhung ab <https://onlinereports.ch/a/trotz-finanzkrise-muttenz-und-sissach-lehnen-steuererhoehung-ab>
  - … 9 more: `python3 tools/plan_sweep.py <run-id> --items onlinereports-ch`
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-press — BSI (Bundesamt fuer Sicherheit in der Informationstechnik) Pressemitteilungen [standard/active, new, lookback 74 h, bridge, rel A]
url https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/pressemitteilungen_node.html · feed https://www.bsi.bund.de/SiteGlobals/Functions/RSSFeed/RSSNewsfeed/RSSNewsfeed_Presse_Veranstaltungen.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-09 Cybersicherheit in Bund und Ländern: BSI und Nordrhein-Westfalen vereinbaren Kooperation <https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261209_BSI_NRW_Kooperation.html>
  - 2026-12-08 Cybersicherheit in Bund und Ländern: BSI und Freistaat Thüringen schließen Kooperation <https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261208_BSI_Thueringen_Kooperation.html>
  - 2026-12-07 BSI und re:publica arbeiten für mehr Cybersicherheit zusammen <https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261207_republica-2027_cybernation.html>
notes …which extract reads cleanly. | 2026-12-03 (platform review): the BSI press and events feed carries every press release with its date, so the probe reads it. Most releases are consumer awareness items.

## finma-news — FINMA (Swiss Financial Market Supervisory Authority) news [standard/candidate, new, lookback 74 h, rss, rel A]
url https://www.finma.ch/de/news/ · feed https://www.finma.ch/de/rss/news/
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 Aktualisierte Sanktionsmeldung: Russland <https://www.finma.ch/de/news/2026/12/20261208-sr-946-231-176-72/>
notes …ance-sector incident, outsourcing and cyber-risk statements that cantonal banks and public-sector ICT chains inherit; most items are not cyber, so S2 triages titles only (S4 proposal, 2026-12-02 run).

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 74 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 179 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-09 Cyberangriff auf Abacus: KI-Attacke trifft Schweizer Softwarefirma <https://www.20min.ch/story/abacus-research-ag-server-vom-netz-ki-cyberattacke-auf-schweizer-softwarefirma-103682405>
  - 2026-12-09 Putins Jahrespressekonferenz: Sabotagevorwürfe und Kriegswirtschaft im Fokus <https://www.20min.ch/story/putins-jahrespressekonferenz-sabotagevorwuerfe-und-kriegswirtschaft-im-fokus-103681913>
  - 2026-12-10 Klimaerwärmung: Dieser November bricht alle Rekorde <https://www.20min.ch/story/globale-erwaermung-dieser-november-bricht-alle-rekorde-103682666>
  - 2026-12-10 Borussia Dortmund schlägt Inter Mailand: Beier trifft in der Nachspielzeit <https://www.20min.ch/story/bei-kobel-sieg-blutiger-crash-und-penalty-akanji-kollege-raeumt-doppelt-ab-103682644>
  - 2026-12-10 Duftvorlieben: Was dein Lieblingsparfüm über deine Generation verrät <https://www.20min.ch/story/duftvorlieben-was-dein-lieblingsparfuem-ueber-deine-generation-verraet-103678871>
  - … 174 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## dsb-basel-stadt — Kanton Basel-Stadt, Datenschutzbeauftragte (news and binding instructions) [standard/candidate, rotation, lookback 98 h, bridge, rel A]
url https://www.bs.ch/datenschutzbeauftragte · recipe `sitemap https://www.bs.ch/datenschutzbeauftragte --prefix https://www.bs.ch/news/`
probe: baseline — first read of a sitemap without dates: its 4 pages are recorded, and the next fire's probe lists the pages added since
notes …e_health read the department page as content with no security vocabulary (a data-protection authority); content_scope general-news so the probe judges readability and recency, not vocabulary. | 2026-12-07 (platform review, v4.96): health_cmd reads the department page as an undated listing of its /news/ links so the planner probes this record mechanically, tested live: 4 news items listed by title.

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 98 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

## govcert-at — GovCERT Austria [standard/active, rotation, lookback 98 h, bridge, rel A]
url https://www.govcert.gv.at/en/
notes …-tier source 'cert-at'. fetch_method corrected to webfetch. Not demoted: a content-model correction, not a transport failure. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## parlament-ch-odata — Swiss Parliament web service (Curia Vista business items, OData) [standard/candidate, rotation, lookback 98 h, bridge, rel A]
url https://ws.parlament.ch/odata.svc/Business · recipe `url --direct https://ws.parlament.ch/odata.svc/Business?$filter=Language%20eq%20'DE'%20and%20substringof('Cyber',Title)&$orderby=SubmissionDate%20desc&$top=5&$format=json&$select=Title,SubmissionDate,BusinessShortNumber`
notes …oot answers the probe with nothing readable. | 2026-12-03 (platform review): one affair's status, status date and texts: url --direct "https://ws.parlament.ch/odata.svc/Business?$filter=ID%20eq%20<AffairId>%20and%20Language%20eq%20'DE'&$format=json" (from the demoted duplicate parlament-ch-curia-vista-odata, 2026-10-03T0404Z-intel). A $select clause on that query timed out, the plain filter works.

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 98 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, rotation, lookback 98 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: baseline — first read of a sitemap without dates: its 105 pages are recorded, and the next fire's probe lists the pages added since
notes …ntributing runs. | 2026-12-07 (platform review, v4.96): health_cmd reads the politics listing as an undated listing of its article links so the planner probes this record mechanically, tested live: 93 articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 74 h, bridge, rel A]
url https://www.ots.at/ · recipe `extract https://www.ots.at/presseaussendung/OTS_20260930_OTS0034/wien-datensicherheit-hat-hohen-stellenwert-sicherheitsluecke-umgehend-geschlossen`
notes … newest releases (about 3 h), so a 168 h lookback sweep is impossible through it. | 2026-11-03 (S2): the feed holds only about 3 h of releases, so a 145 h lookback is impossible, and the sampled content is party-political press releases; consider retiring. | 2026-11-25 intel fire (v4.25): the feed holds only hours to about 1.5 days, so a 146 to 168 h lookback cannot be swept; retirement candidate.

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, rotation, lookback 74 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen · recipe `sitemap https://www.bs.ch/medienmitteilungen --prefix https://www.bs.ch/medienmitteilungen/`
probe: baseline — first read of a sitemap without dates: its 24 pages are recorded, and the next fire's probe lists the pages added since
notes …urce_health flagged it needs-content-fix without the scope). | 2026-11-20 recipe: `extract` on the listing returns a CSS blob; use `url --direct`, regex href="(/medienmitteilungen/[^"]+)", then `extract` per item (S2). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the listing's release links read as an undated sitemap (24 items).

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, rotation, lookback 74 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: baseline — first read of a sitemap without dates: its 12 pages are recorded, and the next fire's probe lists the pages added since
notes …026-11-22 run 2026-11-22T0355Z-intel: content_scope set to general-news: a regional daily whose listing is legitimately mostly non-security. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## lab52 — Lab52 (S2 Grupo) [standard/active, rotation, lookback 74 h, rss, rel B]
url https://lab52.io/blog/ · feed https://lab52.io/blog/feed/
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: HTTP 422 — generate a n)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …4). | 2026-12-06 (2026-12-06T1406Z-audit) still unreachable on every transport: the container's direct reads reset and WebFetch gets HTTP 503 from the origin, as since 2026-12-03. Kept active because the outage is on the publisher's side; the next audit demotes it if the blog is still down, and until then a Lab52 report reaches the fires through the outlets that relay it (WebSearch site:lab52.io).

## Home-country press sweep
The planner's incident-headline sweep of the home country's press is in `slice.S4.md` § Home-country press sweep: read it for public-body, authority and policy stories before your own `news-search`, and claim a story before you drill it.

# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (the planner's press sweep closing `slice.S4.md` first, then `news-search` in DE/FR/IT for a named lead or a term it lacks)? What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 30 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-19

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-03 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-04

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-04

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen
notes …026-11-05. | 2026-12-03 (platform review, v4.64): every BACS press release is also an item of the federal news feed (news-admin-ch, author 'Bundesamt für Cybersicherheit BACS', the same newnsb ids as this listing), so the planner's probe of that feed lists a new release with its date. The feed's keyword parameter filters nothing (an empty result for 'Cyber'), so this record keeps its listing read.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 6 unseen in-window item(s)
  - 2026-12-06 Nestlé : un groupe ransomware réclame 80 millions de dollars et menace de diffuser des données internes <https://www.cyberattaque.org/nestle-un-groupe-ransomware-reclame-80-millions-de-dollars-et-menace-de-diffuser-des-donnees-internes/>
  - 2026-12-06 Ma Cave à Vin : les données et les achats de 88 000 clients exposés dans une fuite de données <https://www.cyberattaque.org/ma-cave-a-vin-les-donnees-et-les-achats-de-88-000-clients-exposes-dans-une-fuite-de-donnees/>
  - 2026-12-06 Educagri : les données de 100 000 personnes en fuite après une cyberattaque <https://www.cyberattaque.org/educagri-les-donnees-de-100-000-personnes-en-fuite-apres-une-cyberattaque/>
  - 2026-12-06 Avatacar : une cyberattaque expose les données des clients et de leurs véhicules <https://www.cyberattaque.org/avatacar-une-cyberattaque-expose-les-donnees-des-clients-et-de-leurs-vehicules/>
  - 2026-12-06 600 millions de fausses identités générées par IA pour saboter le business des hackers <https://www.cyberattaque.org/600-millions-de-fausses-identites-generees-par-ia-pour-saboter-le-business-des-hackers/>
  - 2026-12-06 Mixpanel : une cyberattaque menace les données de centaines d’entreprises françaises <https://www.cyberattaque.org/mixpanel-une-cyberattaque-menace-les-donnees-de-centaines-dentreprises-francaises/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-06 Le Royaume-Uni interdit aux services publics de payer les rançons <https://dcod.ch/2026/12/06/le-royaume-uni-interdit-de-payer-les-rancons/>
  - 2026-12-06 Cybersécurité : 12 actualités majeures du 6 décembre 2026 (dont Bank of Ghana) <https://dcod.ch/2026/12/06/cybersecurite-12-actualites-majeures-du-6-decembre-2026-dont-bank-of-ghana/>
  - 2026-12-06 OpenAI et Anthropic pressent la migration post-quantique <https://dcod.ch/2026/12/06/openai-et-anthropic-post-quantique/>
  - 2026-12-06 Expresso du 6 décembre : 220’000 Android sortent infectés d’usine <https://dcod.ch/2026/12/06/expresso-du-6-decembre-220000-android-sortent-infectes-dusine/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 2 unseen in-window item(s)
  - 2026-12-06 Lautlose Kommunikation mit KI - ein Gadget wie aus einem James-Bond-Film <https://www.netzwoche.ch/news/2026-12-06/lautlose-kommunikation-mit-ki-ein-gadget-wie-aus-einem-james-bond-film>
  - 2026-12-06 The new kid on the block <https://www.netzwoche.ch/meinungen/2026-12-06/the-new-kid-on-the-block>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-06T15:35Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-06 Dutch organisations warned of weaknesses in current data protection systems <https://nltimes.nl/2026/12/06/dutch-organisations-warned-weaknesses-current-data-protection-systems>
  - 2026-12-06 Feyenoord lose to bottom club Willem II as Twente also suffer defeat <https://nltimes.nl/2026/12/06/feyenoord-lose-bottom-club-willem-ii-twente-also-suffer-defeat>
  - 2026-12-06 Oranje could meet Slovenia or Northern Ireland in Euro 2028 qualifiers <https://nltimes.nl/2026/12/06/oranje-meet-slovenia-northern-ireland-euro-2028-qualifiers>
  - 2026-12-06 Dutch MPs seek €40 million for households afraid to heat homes over energy bills <https://nltimes.nl/2026/12/06/dutch-mps-seek-eur40-million-households-afraid-heat-homes-energy-bills>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.swisscybersecurity.net/ · feed https://www.swisscybersecurity.net/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 Wie sich Vertrauen in KI-Systeme aufbauen und überprüfen lässt <https://www.swisscybersecurity.net/news/2026-12-06/wie-sich-vertrauen-in-ki-systeme-aufbauen-und-ueberpruefen-laesst>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## europol-newsroom — Europol newsroom [standard/active, new, lookback 26 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 8 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging
  -  English Channel migrant smugglers on shore – 12 arrests across France, Germany, Netherlands and the UK <https://www.europol.europa.eu/media-press/newsroom/news/english-channel-migrant-smugglers-on-shore-12-arrests-across-france-germany-netherlands-uk>
  -  Fake carriers, real losses: organised crime exploits Europe's freight platforms <https://www.europol.europa.eu/media-press/newsroom/news/fake-carriers-real-losses-organised-crime-exploits-europes-freight-platforms>
  -  The Council of the EU appoints Mr Jürgen Ebner as new Executive Director of Europol <https://www.europol.europa.eu/media-press/newsroom/news/council-of-eu-appoints-mr-jurgen-ebner-new-executive-director-of-europol>
  -  Bulgarian-led Europol taskforce leads to 136 arrests for migrant smuggling across the Eastern Balkans <https://www.europol.europa.eu/media-press/newsroom/news/bulgarian-led-europol-taskforce-leads-to-136-arrests-for-migrant-smuggling-across-eastern-balkans>
  -  Two convicted child sexual offenders arrested thanks to EU Most Wanted campaign <https://www.europol.europa.eu/media-press/newsroom/news/two-convicted-child-sexual-offenders-arrested-thanks-to-eu-most-wanted-campaign>
  -  19 arrested in EUR 153 million fuel fraud crackdown <https://www.europol.europa.eu/media-press/newsroom/news/19-arrested-in-eur-153-million-fuel-fraud-crackdown>
  -  Operation OPSON XV dismantles food fraud networks, seizing EUR 79 million in counterfeit products <https://www.europol.europa.eu/media-press/newsroom/news/operation-opson-xv-dismantles-food-fraud-networks-seizing-eur-79-million-in-counterfeit-products>
  -  Law enforcement follow crypto money trail behind billion-euro illegal streaming industry <https://www.europol.europa.eu/media-press/newsroom/news/law-enforcement-follow-crypto-money-trail-behind-billion-euro-illegal-streaming-industry>
notes …l --direct <item>` and its datePublished give them. | 2026-11-16 (intel): recipe confirmed. Item dates come from `url --direct <item URL>` (datePublished); the body is in window.SERVER_DATA node.body.

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 Post-Quanten-Kryptografie: Zertifikate tauschen, sonst warnt Chrome ab März 2027 <https://www.golem.de/news/post-quanten-kryptografie-zertifikate-tauschen-sonst-warnt-chrome-ab-maerz-2027-2612-216055.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 Hochschulen verzweifeln, weil Chatbots Hausarbeiten verfassen. «Ein anderes Problem halte ich aber für die viel grössere Gefahr», sagt die KI-Forscherin <https://www.nzz.ch/wissenschaft/hochschulen-verzweifeln-weil-chatbots-hausarbeiten-verfassen-ein-anderes-problem-halte-ich-aber-fuer-die-viel-groessere-gefahr-sagt-die-ki-forscherin-ld.10055356>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 38 unseen in-window item(s)
  - 2026-12-07 Nach Cyberangriff – LG stoppt weltweite Batterieproduktion <https://www.srf.ch/news/international/nach-cyberangriff-lg-stoppt-weltweite-batterieproduktion>
  - 2026-12-07 Zahlen zur Rüstungsindustrie – Kriege und Krisen lassen die Umsätze steigen <https://www.srf.ch/news/international/zahlen-zur-ruestungsindustrie-kriege-und-krisen-lassen-die-umsaetze-steigen>
  - 2026-12-06 Cool, cooler, Odermatt – «Ich wusste, dass ich es meistens runterbringe» <https://www.srf.ch/sport/ski-alpin/weltcup-maenner/cool-cooler-odermatt-ich-wusste-dass-ich-es-meistens-runterbringe>
  - 2026-12-06 Riesenslalom in Beaver Creek – Odermatt schlägt im «Riesen» zurück und holt den 56. Weltcupsieg <https://www.srf.ch/sport/ski-alpin/weltcup-maenner/riesenslalom-in-beaver-creek-odermatt-schlaegt-im-riesen-zurueck-und-holt-den-56-weltcupsieg>
  - … 34 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 4 unseen in-window item(s)
  - 2026-12-06 "Les Moretti doivent payer pour ce qu'ils ont fait" <https://www.rts.ch/info/regions/valais/2026/article/drame-de-crans-montana-les-moretti-doivent-payer-29439085.html?rts_source=rss_t>
  - 2026-12-06 Lynx, loup et chat sauvages présents en 2026 dans le canton de Fribourg <https://www.rts.ch/info/regions/fribourg/2026/article/fribourg-lynx-loup-et-chat-sauvage-presents-en-2026-29438801.html?rts_source=rss_t>
  - 2026-12-06 Le procureur de la Confédération critique la mise sous scellé du matériel saisi à Neuhausen <https://www.rts.ch/info/regions/autres-cantons/2026/article/terrorisme-a-schaffhouse-le-procureur-general-de-la-confederation-inquiet-29438753.html?rts_source=rss_t>
  - 2026-12-06 Course de l'Escalade à Genève: des émotions et des exploits en archives <https://www.rts.ch/archives/2026/article/course-de-l-escalade-a-geneve-histoire-exploits-et-archives-29433149.html?rts_source=rss_t>
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 74 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 8 unseen in-window item(s)
  - 2026-12-06 Was Grossbritannien von der Schweiz im Umgang mit der EU lernen kann <https://www.swissinfo.ch/ger/globale-wahlen/was-grossbritannien-von-der-schweiz-im-umgang-mit-der-eu-lernen-kann/92448106?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-06 Schweizer Rohstoffhändler profitieren von Handel mit Skandalfirma <https://www.swissinfo.ch/ger/globaler-handel/schweizer-rohstoffh%c3%a4ndler-profitieren-von-handel-mit-skandalfirma/92476516?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-05 1963: Zittern vor dem Samichlaus <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/1963-zittern-vor-dem-samichlaus/92484007?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items swissinfo-ger`
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 50 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 45 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-05 «Am Limit» - Flut von KI-Angriffen überlastet Cybersicherheitsfirmen <https://www.cash.ch/news/top-news/am-limit-flut-von-ki-angriffen-uberlastet-cybersicherheitsfirmen-989164>
  - 2026-12-06 Presse: Syngenta plant Stellenabbau in der Schweiz <https://www.cash.ch/news/presse-syngenta-plant-stellenabbau-in-der-schweiz-990779>
  - 2026-12-06 Presseschau vom Wochenende 49 (05./06. Dezember) <https://www.cash.ch/news/presseschau-vom-wochenende-49-0506-dezember-990775>
  - 2026-12-06 «Welche Schweizer Aktien bevorzugen Sie, Herr Gattiker?» <https://www.cash.ch/news/top-news/welche-schweizer-aktien-bevorzugen-sie-herr-gattiker-989759>
  - … 41 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-06 Die SVP in der Blocher-Falle <https://onlinereports.ch/a/bundesratswahl-die-svp-in-der-blocher-falle>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## transluce — Transluce (agent-activity research) [standard/candidate, rotation, lookback 74 h, bridge, rel B]
url https://transluce.org/agent-activity
notes …er posts; not a feed, candidate for the next lifecycle review. | 2026-11-24 intel fire (v4.25): AI-oversight lab, not a CTI blog: it publishes rarely and its security-relevant reports (agent activity on urlquery, 2026-09-23) are standalone pages; the site root carries no dated listing. max_staleness_days set to 150; keep as candidate, judge for demotion if it contributes nothing by the next audit.

## us-treasury-ofac — US Treasury OFAC — Recent Actions [standard/active, rotation, lookback 74 h, bridge, rel A]
url https://ofac.treasury.gov/recent-actions
notes …N paginates). The health check's 'irrelevant' flag is a vocabulary false positive on a whole-of-sanctions listing (content_scope general-news). For cyber-only discovery use the site filter https://ofac.treasury.gov/recent-actions?search_api_fulltext=cyber&ra_year=<YYYY> (2026 so far: Feb 24, Mar 13, Apr 23, Jul 13, Aug 24), then drill /recent-actions/YYYYMMDD with extract. (2026-09-29T2134Z-audit)

## vaud-soc-cyber-threat-review — Etat de Vaud, Centre operationnel de securite (SOC): Revue des cybermenaces [standard/candidate, rotation, lookback 74 h, bridge, rel B]
url https://www.vd.ch/actualites/actualite/news/26621-revue-des-cybermenaces-aout-2026
notes …S2): Recipe improvement: `extract https://www.vd.ch/cybersecurite` (trafilatura-direct, no reader) lists the canton's cyber items newest first (26733 CYBER26 exercise 2026-10-28, 26720 PHP, 26703 Ivanti, 26702 September review); the record's August-edition URL is a single news page. | 2026-11-09 intel run: `extract https://www.vd.ch/cybersecurite` lists items newest first (newest then 26768) (S2).

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 50 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `--max-chars 100000 url --direct https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
notes …export sitemap the recipe uses, newest first with lastmod stamps, and content_scope is general-news because most releases are not cyber items. Grep the release slugs for cyber, hacker, daten or angriff before extracting any. | 2026-12-02 2026-12-02 (2026-12-02T2329Z-intel, S2): the export sitemap is 4.8 MB with every row twice; never print it, parse loc and lastmod with python and sort by lastmod.

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 50 h, bridge, rel A]
url https://www.ots.at/ · recipe `extract https://www.ots.at/presseaussendung/OTS_20260930_OTS0034/wien-datensicherheit-hat-hohen-stellenwert-sicherheitsluecke-umgehend-geschlossen`
notes … newest releases (about 3 h), so a 168 h lookback sweep is impossible through it. | 2026-11-03 (S2): the feed holds only about 3 h of releases, so a 145 h lookback is impossible, and the sampled content is party-political press releases; consider retiring. | 2026-11-25 intel fire (v4.25): the feed holds only hours to about 1.5 days, so a 146 to 168 h lookback cannot be swept; retirement candidate.

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, rotation, lookback 50 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen
notes …ontributing runs. | 2026-10-22 (main): content_scope: general-news, since the page is a general government press or audit listing whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope). | 2026-11-20 recipe: `extract` on the listing returns a CSS blob; use `url --direct`, regex href="(/medienmitteilungen/[^"]+)", then `extract` per item (S2).

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, rotation, lookback 50 h, bridge, rel B]
url https://www.cdt.ch/news/ticino
notes …2026-11-21 added as a candidate: Carried the USI Lugano communique and the 2026-11-20 interview with USI's chief operating officer (8,000+ people warned, data classes); cdt.ch reads cleanly with `extract`. Italian; translate. | 2026-11-22 run 2026-11-22T0355Z-intel: content_scope set to general-news: a regional daily whose listing is legitimately mostly non-security.

## lab52 — Lab52 (S2 Grupo) [standard/active, rotation, lookback 50 h, rss, rel B]
url https://lab52.io/blog/ · feed https://lab52.io/blog/feed/
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: HTTP 422 — generate a n)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …4). | 2026-12-06 (2026-12-06T1406Z-audit) still unreachable on every transport: the container's direct reads reset and WebFetch gets HTTP 503 from the origin, as since 2026-12-03. Kept active because the outage is on the publisher's side; the next audit demotes it if the blog is still down, and until then a Lab52 report reaches the fires through the outlets that relay it (WebSearch site:lab52.io).

## vd-ch-press-releases — Etat de Vaud (communiqués de presse) [standard/candidate, rotation, lookback 50 h, bridge, rel A]
url https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud
notes …tes/communiques-de-presse-de-letat-de-vaud/detail/communique/<slug> hrefs, and `extract <detail URL>` returns the release with 'Publié le <date>'. No feed found. Candidate: promote after three contributing runs. | 2026-11-01: a cantonal press-release listing is legitimately mostly non-security, so content_scope is general-news (the health check found no security vocabulary on the landing teasers).

## vd-grand-conseil — Etat de Vaud, Grand Conseil (session agendas) [standard/candidate, rotation, lookback 50 h, bridge, rel A]
url https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/seance-gc/1033714
notes … cyber, DGNSI and incident vocabulary. Candidate: promote to active after 3 contributing runs. | 2026-11-16 (intel): `extract` of the sessions list drops hrefs; use `url --direct` and match the detail-seance links. | 2026-11-23 run (2026-11-23T0355Z-intel): the record URL is the 2026-11-03 session; `url --direct https://www.vd.ch/gc/seances-du-grand-conseil` lists detail-seance links newest first.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press is in `slice.S4.md` § Home-country press sweep: read it for public-body, authority and policy stories before your own `news-search`, and claim a story before you drill it.

# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (`news-search` in DE/FR/IT)? What changed in the obligations landscape per the standing policy watch in your brief (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 29 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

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
probe: new, 4 unseen in-window item(s)
  - 2026-12-05 La Boîte à Pizza : 21 000 commandes diffusées par un hacker <https://www.cyberattaque.org/la-boite-a-pizza-21-000-commandes-diffusees-par-un-hacker/>
  - 2026-12-05 Xerox : les QR codes de ses imprimantes renvoient vers du porno <https://www.cyberattaque.org/xerox-les-qr-codes-de-ses-imprimantes-renvoient-vers-du-porno/>
  - 2026-12-05 « Une cyberattaque majeure chaque semaine » : Bill Gates annonce des années noires pour la cybersécurité <https://www.cyberattaque.org/une-cyberattaque-majeure-chaque-semaine-bill-gates-annonce-des-annees-noires-pour-la-cybersecurite/>
  - 2026-12-05 Acronis alerte sur une nouvelle faille de sécurité exploitée par des hackers <https://www.cyberattaque.org/acronis-faille-cve-2026-87887/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-05 Récap suisse 5.12 : Ochsner Sport signale un accès non autorisé <https://dcod.ch/2026/12/05/recap-suisse-5-12-ochsner-sport-signale-un-acces-non-autorise/>
  - 2026-12-05 Expresso 5.12 : Chrome retirera la confiance aux clés P-256 <https://dcod.ch/2026/12/05/expresso-5-12-chrome-retirera-la-confiance-aux-cles-p-256/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-05T12:15Z: read the listing for what the source published between the lookback start and then
  - 2026-12-06 PSV stun AZ with last-gasp winner after 91st-minute equaliser <https://nltimes.nl/2026/12/06/psv-stun-az-last-gasp-winner-91st-minute-equaliser>
  - 2026-12-05 Intersolve gift cards remain unavailable after cyberattack, but customer funds safe <https://nltimes.nl/2026/12/05/intersolve-gift-cards-remain-unavailable-cyberattack-customer-funds-safe>
  - 2026-12-05 Dutch Benefits Agency still uses flawed algorithm criticized over data risks <https://nltimes.nl/2026/12/05/dutch-benefits-agency-still-uses-flawed-algorithm-criticized-data-risks>
  - 2026-12-05 Amsterdam's Nieuw-West hit by another power outage, affecting more than 3,300 homes <https://nltimes.nl/2026/12/05/amsterdams-nieuw-west-hit-another-power-outage-affecting-3300-homes>
  - 2026-12-05 44 percent of Dutch now celebrate Sinterklaas as holiday participation keeps falling <https://nltimes.nl/2026/12/05/44-percent-dutch-now-celebrate-sinterklaas-holiday-participation-keeps-falling>
  - 2026-12-05 Defense failed to flag mine exercise as fire risk before April wildfire near 't Harde <https://nltimes.nl/2026/12/05/defense-failed-flag-mine-exercise-fire-risk-april-wildfire-near-t-harde>
  - 2026-12-05 Police seek 2 more in Overasselt attack; Van blood points to possible second death <https://nltimes.nl/2026/12/05/police-seek-2-overasselt-attack-van-blood-points-possible-second-death>
  - 2026-12-05 State secretary rejects call to restore paper-gift tax scheme for the rich <https://nltimes.nl/2026/12/05/state-secretary-rejects-call-restore-paper-gift-tax-scheme-rich>
  - 2026-12-05 Names, birth dates stolen in hack of Dutch domestic violence hotline Veilig Thuis <https://nltimes.nl/2026/12/05/names-birth-dates-stolen-hack-dutch-domestic-violence-hotline-veilig-thuis>
  - 2026-12-05 Power restored in Amsterdam-West after second outage this week hits nearly 5,000 homes <https://nltimes.nl/2026/12/05/power-restored-amsterdam-west-second-outage-week-hits-nearly-5000-homes>
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## zataz — ZATAZ.COM [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-05 Opération Lotus, anatomie d’une fausse fuite de données <https://www.zataz.com/operation-lotus-anatomie-dune-fausse-fuite-de-donnees/>
  - 2026-12-05 BrixHub, trois mises en examen pour des données volées <https://www.zataz.com/brixhub-trois-mises-en-examen-pour-des-donnees-volees/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 2 unseen in-window item(s)
  - 2026-12-05 Kryptografie: Anthropic und OpenAI finden Lücken in Verschlüsselung <https://www.golem.de/news/kryptografie-anthropic-und-openai-finden-luecken-in-verschluesselung-2612-216052.html>
  - 2026-12-05 IT-Sicherheit: 600 Millionen falsche Datensätze sollen Cyberkriminelle ausbremsen <https://www.golem.de/news/it-sicherheit-600-millionen-falsche-datensaetze-sollen-cyberkriminelle-ausbremsen-2612-216043.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-05 «Wir werden die gesamte Wissenschaft beschleunigen»: Dieses Startup will Krankheiten dank sich selbst verbessernder KI heilen <https://www.nzz.ch/technologie/wir-werden-die-gesamte-wissenschaft-beschleunigen-dieses-startup-will-krankheiten-dank-sich-selbst-verbessernder-ki-heilen-ld.10079038>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-05 Explorateur de fichiers lent sous Windows 11 : Microsoft met en cause des vérifications réseau et OneDrive <https://www.it-connect.fr/windows-11-explorateur-fichiers-lent-explication-microsoft/>
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 9 unseen in-window item(s)
  - 2026-12-05 Dans la campagne argovienne, un parc naturel se mue en laboratoire à ciel ouvert <https://www.rts.ch/info/regions/autres-cantons/2026/article/le-parc-du-jura-argovien-un-laboratoire-grandeur-nature-29435413.html?rts_source=rss_t>
  - 2026-12-05 Près de 30'000 personnes fêtent Saint-Nicolas et son traditionnel cortège à Fribourg <https://www.rts.ch/info/regions/fribourg/2026/article/saint-nicolas-a-fribourg-le-cortege-attire-30-000-personnes-29438538.html?rts_source=rss_t>
  - 2026-12-05 Des centaines de personnes dénoncent "le racisme d'Etat et les violences policières" à Lausanne <https://www.rts.ch/info/regions/vaud/2026/article/lausanne-manifestation-contre-les-violences-policieres-29438475.html?rts_source=rss_t>
  - 2026-12-05 "Elles sont dégueulasses": des graphistes réagissent à la multiplication des affiches générées par IA <https://www.rts.ch/info/suisse/2026/article/intelligence-artificielle-les-graphistes-reagissent-aux-affiches-ia-29434103.html?rts_source=rss_t>
  - 2026-12-05 Lausanne inaugure son tout nouveau tramway avant son entrée en fonction le 13 décembre <https://www.rts.ch/info/regions/vaud/2026/article/tram-lausannois-inaugure-samedi-il-roulera-des-le-13-decembre-29438381.html?rts_source=rss_t>
  - 2026-12-05 Joel Bucher, ex-président des Jeunes UDC lucernois, rayé de la liste électorale <https://www.rts.ch/info/regions/autres-cantons/2026/article/jeunes-udc-l-ex-president-lucernois-raye-de-la-liste-electorale-29438271.html?rts_source=rss_t>
  - 2026-12-05 Prudence avec les brochets et les silures pêchés dans la Thielle <https://www.rts.ch/info/regions/neuchatel/2026/article/pfas-prudence-recommandee-pour-les-poissons-de-la-thielle-29438249.html?rts_source=rss_t>
  - 2026-12-05 Un bouchon de treize kilomètres au portail sud du Gothard <https://www.rts.ch/info/regions/autres-cantons/2026/article/tunnel-du-gothard-12-km-de-bouchon-au-portail-sud-29438281.html?rts_source=rss_t>
  - 2026-12-05 Les cambriolages de caves bondissent de 60% dans le canton de Genève <https://www.rts.ch/info/regions/geneve/2026/article/geneve-les-cambriolages-de-caves-bondissent-de-60-29429302.html?rts_source=rss_t>
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 49 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 46 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-05 Britse inlichtingendienst MI6 waarschuwt voor AI en Rusland: "Voorbereiden op complexe cyberverstoring" <https://vrtnws.be/p.pAxJGlXMd>
  - 2026-12-05 Amerikaanse oud-legerpsychiater geëxecuteerd door vuurpeloton, Trump: "Daad van gerechtigheid voor 13 mensen die hij vermoordde" <https://vrtnws.be/p.LNW68AAGE>
  - 2026-12-05 Drie buitenlanders en 5 Pakistani gedood bij bevrijdingsactie <https://vrtnws.be/p.lOb3BKexn>
  - 2026-12-05 KMI waarschuwt voor gladde wegen in oosten van het land <https://vrtnws.be/p.aDe13aNjw>
  - … 42 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 1 unseen in-window item(s)
  - 2026-12-05 Nicht nur für Penisträger: die besten Karikaturen der Woche <https://www.watson.ch/digital/spass/273836896-trump-nvidia-und-co-die-besten-karikaturen-der-woche>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss · recipe `sitemap https://polizeiticker.ch/news-sitemap.xml`
probe: new, 12 unseen in-window item(s)
  - 2026-12-05 Kloten ZH – Fahrverbot auf der Eigentalstrasse ab 2027 geplant <https://polizeiticker.ch/artikel/kloten-zh-fahrverbot-auf-der-eigentalstrasse-ab-2027-geplant-297013>
  - 2026-12-05 Flughafen Zürich – Messerattacke unter Mitarbeitern <https://polizeiticker.ch/artikel/flughafen-zuerich-messerattacke-unter-mitarbeitern-297005>
  - 2026-12-05 Schweiz – Nez Rouge bringt Feiernde sicher nach Hause <https://polizeiticker.ch/artikel/schweiz-nez-rouge-bringt-feiernde-sicher-nach-hause-297003>
  - 2026-12-05 Opfikon ZH – Mutmasslicher Einbrecher auf Terrasse gefasst <https://polizeiticker.ch/artikel/opfikon-zh-mutmasslicher-einbrecher-auf-terrasse-gefasst-297001>
  - 2026-12-05 Läufelfingen BL – Drogenschnelltest nach Unfall positiv <https://polizeiticker.ch/artikel/laeufelfingen-bl-drogenschnelltest-nach-unfall-positiv-296999>
  - 2026-12-05 Wil SG – Zwei Frauen nach Einbruch festgenommen <https://polizeiticker.ch/artikel/wil-sg-zwei-frauen-nach-einbruch-festgenommen-296997>
  - 2026-12-05 Kanton Zürich – Polizei kontrolliert über 250 Fahrzeuge <https://polizeiticker.ch/artikel/kanton-zuerich-polizei-kontrolliert-ueber-250-fahrzeuge-296995>
  - 2026-12-05 Balsthal SO – Polizei fasst drei mutmassliche Einbrecher <https://polizeiticker.ch/artikel/balsthal-so-polizei-fasst-drei-mutmassliche-einbrecher-296993>
  - 2026-12-05 Hefenhofen TG – Auto prallt bei Unfall gegen Betonmauer <https://polizeiticker.ch/artikel/hefenhofen-tg-auto-prallt-bei-unfall-gegen-betonmauer-296983>
  - 2026-12-05 Zu langsam fahren in der Schweiz – Wann droht eine Busse? <https://polizeiticker.ch/artikel/zu-langsam-fahren-in-der-schweiz-wann-droht-eine-busse-296977>
  - 2026-12-05 Tägerschen TG – Lenker prallt gegen parkiertes Fahrzeug <https://polizeiticker.ch/artikel/taegerschen-tg-lenker-prallt-gegen-parkiertes-fahrzeug-296979>
  - 2026-12-05 St. Gallen – Auto überschlägt bei Unfall an Kreuzung <https://polizeiticker.ch/artikel/st-gallen-auto-ueberschlaegt-bei-unfall-an-kreuzung-296971>
notes …nd current is the check). | 2026-12-03 probe and health read the news sitemap (two days, about 50 dated and titled items): the feed holds 20 items, about twelve hours, so every probe came back partial

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-05 Peter Kappeler: «Beim Thema Vorsorge bin ich kein gutes Beispiel» <https://onlinereports.ch/a/pax-ceo-peter-kappeler-beim-thema-vorsorge-bin-ich-kein-gutes-beispiel>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 78 h, rss, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …ead directly from the container (feed 3 items dated 2026-11-18/19, extract trafilatura-direct on the newest article). The 2026-12-03 HTTP 400 was transient. | 2026-12-05 (2026-12-05T0355Z-intel) sweep and re-probe: the tunnel to verfassungsschutz.de closed mid-exchange 8 times; the intermittent in-container TLS drop recorded since 2026-10-31, a transport block that never demotes; no recipe change.

## swisspost-cybersecurity — Swiss Post Cybersecurity (swisspost-cybersecurity.ch) [standard/candidate, rotation, lookback 88 h, rss, rel C]
url https://www.swisspost-cybersecurity.ch/news · feed https://www.swisspost-cybersecurity.ch/news/rss.xml
probe: stale-feed — 2026-10-05
notes …ck reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-05 (2026-12-05T0355Z-intel) feed reads directly, 3 dated items, newest 2026-10-05 (61 d, limit 60): quiet marketing-only feed, not dead; stays a candidate, retire if a later sweep still shows no threat content.

## cert-eu-blog — CERT-EU blog (AI agent security experiments) [standard/active, rotation, lookback 73 h, bridge, rel A]
url https://cert.europa.eu/blog
notes …search on a blog outside the security-advisories feed the cert-eu record covers; the 2026-10-30 AI agent harness experiment is an Admiralty A primary. `extract` reads a post directly; the listing page was not verified. Promote to active after 3 contributing runs. | 2026-11-05 (promotion): cited by published entries from 10 distinct runs (digest sources.promotion_due), promoted candidate to active.

## dsb-basel-stadt — Kanton Basel-Stadt, Datenschutzbeauftragte (news and binding instructions) [standard/candidate, rotation, lookback 73 h, bridge, rel A]
url https://www.bs.ch/datenschutzbeauftragte
notes …sting the bs-ch-medienmitteilungen record sweeps. Low cadence. FETCH: `url --direct https://www.bs.ch/datenschutzbeauftragte`, regex href="(/news/[^"]+)", then `extract` per item. | 2026-11-26 intel run: source_health read the department page as content with no security vocabulary (a data-protection authority); content_scope general-news so the probe judges readability and recency, not vocabulary.

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 73 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

## govcert-at — GovCERT Austria [standard/active, rotation, lookback 49 h, bridge, rel A]
url https://www.govcert.gv.at/en/
notes …-tier source 'cert-at'. fetch_method corrected to webfetch. Not demoted: a content-model correction, not a transport failure. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ncc-research — NCC Group Research [standard/active, rotation, lookback 49 h, bridge, rel B]
url https://www.nccgroup.com/research-blog/
notes …h-blog/.. | 2026-07-05 admiralty audit: B (HIGH->B) status active->active — original consultancy research lab, first-hand technical research; bridge listing live and drillable, WebFetch still 403s (Akamai). No change to status. | 2026-10-17 (2026-10-17T0256Z-intel): S2: `url https://www.nccgroup.com/research-blog/` lists /research/<slug>/ links without dates; extract of each item carries the date.

## parlament-ch-odata — Swiss Parliament web service (Curia Vista business items, OData) [standard/candidate, rotation, lookback 49 h, bridge, rel A]
url https://ws.parlament.ch/odata.svc/Business · recipe `url --direct https://ws.parlament.ch/odata.svc/Business?$filter=Language%20eq%20'DE'%20and%20substringof('Cyber',Title)&$orderby=SubmissionDate%20desc&$top=5&$format=json&$select=Title,SubmissionDate,BusinessShortNumber`
notes …oot answers the probe with nothing readable. | 2026-12-03 (platform review): one affair's status, status date and texts: url --direct "https://ws.parlament.ch/odata.svc/Business?$filter=ID%20eq%20<AffairId>%20and%20Language%20eq%20'DE'&$format=json" (from the demoted duplicate parlament-ch-curia-vista-odata, 2026-10-03T0404Z-intel). A $select clause on that query timed out, the plain filter works.

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 49 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, rotation, lookback 49 h, bridge, rel B]
url https://www.rbb24.de/politik/
notes …lin Senate-department disclosures (EDR licences for 5 percent of devices, BSI warning history, Berlin-CERT responsibility chain) from the victims' own written answers; covers German state and municipal administration incidents. No RSS link surfaced on the article page; `extract <article URL>` reads articles in full, the politics listing needs drilling. Candidate: promote after 3 contributing runs.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press is in `slice.S4.md` § Home-country press sweep: read it for public-body, authority and policy stories before your own `news-search`, and claim a story before you drill it.

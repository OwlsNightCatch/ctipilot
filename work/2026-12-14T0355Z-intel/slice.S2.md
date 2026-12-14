# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (the planner's press sweep closing `slice.S4.md` first, then `news-search` in DE/FR/IT for a named lead or a term it lacks)? What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 32 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-07 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-13 Cyberangriff auf britische Atomenergiebehörde UKAEA <https://www.heise.de/news/Cyberangriff-auf-britische-Atomenergiebehoerde-UKAEA-11558733.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-11

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.bacs.admin.ch/de/medienmitteilungen --prefix https://www.bacs.admin.ch/de/nsb?id=`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-13 Des agents IA exploitent la faille NemesIIS sur Microsoft IIS <https://dcod.ch/2026/12/13/nemesiis-agents-ia-faille-microsoft-iis/> [covered? microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw (publisher not cited, dated after its last update)]
  - 2026-12-13 Cybersécurité : 12 actualités majeures du 13 décembre 2026 (dont UK Atomic Energy Authority) <https://dcod.ch/2026/12/13/cybersecurite-13-decembre-2026/>
  - 2026-12-13 Kodak relance le microfilm pour sauvegarder les données <https://dcod.ch/2026/12/13/kodak-relance-microfilm-sauvegarde-donnees/>
  - 2026-12-13 Expresso du 13 décembre : Ledger signale une faille de signature <https://dcod.ch/2026/12/13/expresso-13-decembre-2026/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 2 unseen in-window item(s)
  - 2026-12-13 Was Batterien von Computerchips lernen können <https://www.netzwoche.ch/news/2026-12-13/was-batterien-von-computerchips-lernen-koennen>
  - 2026-12-13 Quantencomputer rechnen genauer - ohne zusätzliche Rechenschritte <https://www.netzwoche.ch/news/2026-12-13/quantencomputer-rechnen-genauer-ohne-zusaetzliche-rechenschritte>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-13T13:55Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-13 Dutch police find no signs of sabotage on German rail link <https://nltimes.nl/2026/12/13/dutch-police-find-signs-sabotage-german-rail-link>
  - 2026-12-13 Feyenoord lose 6-5 in Groningen as PSV, Heerenveen and NEC claim Eredivisie wins <https://nltimes.nl/2026/12/13/feyenoord-lose-6-5-groningen-psv-heerenveen-nec-claim-eredivisie-wins>
  - 2026-12-13 Ajax beat Cambuur 2-1 to climb to second place <https://nltimes.nl/2026/12/13/ajax-beat-cambuur-2-1-climb-second-place>
  - 2026-12-13 Dutch cities install cameras at 20+ locations ahead of New Year's Eve <https://nltimes.nl/2026/12/13/dutch-cities-install-cameras-20-locations-ahead-new-years-eve>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.swisscybersecurity.net/ · feed https://www.swisscybersecurity.net/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-13 Wie KI die Spielregeln des digitalen Vertrauens verändert <https://www.swisscybersecurity.net/news/2026-12-13/wie-ki-die-spielregeln-des-digitalen-vertrauens-veraendert>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## zataz — ZATAZ.COM [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-13 Nouvelle cyber attaque au Ministére des Finances, l’IA accélère les intrusions <https://www.zataz.com/nouvelle-cyber-attaque-au-finistere-des-finances-lia-accelere-les-intrusions/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 2 unseen in-window item(s)
  - 2026-12-13 Zahlungsdienstleister gehackt: Ryanair-Datenpanne betrifft 500.000 Kunden <https://www.golem.de/news/zahlungsdienstleister-gehackt-ryanair-datenpanne-betrifft-500-000-kunden-2612-216320.html>
  - 2026-12-13 Hacking: Spieleklassiker lenken KI-Modelle von Angriffen ab <https://www.golem.de/news/hacking-spieleklassiker-lenken-ki-modelle-von-angriffen-ab-2612-216322.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 2 unseen in-window item(s)
  - 2026-12-13 INTERVIEW - Kim Stanley Robinson über künstliche Intelligenz: «Die Welt ist einem Hype verfallen» <https://www.nzz.ch/feuilleton/kim-stanley-robinson-ueber-kuenstliche-intelligenz-die-welt-ist-einem-hype-verfallen-ld.10041678>
  - 2026-12-13 Noch vor wenigen Jahren klangen Computerstimmen künstlich. Wie wurden sie so gut? <https://www.nzz.ch/technologie/noch-vor-wenigen-jahren-klangen-computerstimmen-kuenstlich-wie-wurden-sie-so-gut-ld.10013396>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 7 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-13 Le nouveau tram lausannois vit dimanche son premier jour d'exploitation <https://www.rts.ch/info/regions/vaud/2026/article/lausanne-le-nouveau-tram-lausannois-mis-en-exploitation-29446508.html?rts_source=rss_t>
  - 2026-12-13 Le Valais manque de moyens pour entretenir les berges du Rhône face au risque d'inondations <https://www.rts.ch/info/regions/valais/2026/article/rhone-le-valais-manque-de-moyens-pour-entretenir-les-berges-29446993.html?rts_source=rss_t>
  - 2026-12-13 La gauche demande un encadrement strict de la construction des centres de données dans le Jura <https://www.rts.ch/info/regions/jura/2026/article/data-centers-dans-le-jura-la-gauche-exige-un-cadre-strict-29446630.html?rts_source=rss_t>
  - 2026-12-13 Un calendrier pour ne pas passer les Fêtes seul à Genève <https://www.rts.ch/info/regions/geneve/2026/article/geneve-un-calendrier-pour-ne-pas-passer-les-fetes-seul-29446710.html?rts_source=rss_t>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 1 unseen in-window item(s)
  - 2026-12-13 Auslandadoptionen aus Peru: Tipps für «Spezialhonorare» aus der Schweizer Botschaft <https://www.swissinfo.ch/ger/schweizer-diplomatie/auslandadoptionen-aus-peru-tipps-f%c3%bcr-spezialhonorare-aus-der-schweizer-botschaft/92469538?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 27 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-13 Zurich-CEO Mario Greco sieht «riesige Nachfrage» nach Versicherung gegen Cyberrisiken <https://www.cash.ch/news/top-news/zurich-ceo-mario-greco-sieht-riesige-nachfrage-nach-versicherung-gegen-cyberrisiken-992575>
  - 2026-12-13 Cybervorfall bei britischer Atombehörde "unter Kontrolle" <https://www.cash.ch/news/cybervorfall-bei-britischer-atombehorde-unter-kontrolle-992551>
  - 2026-12-13 Presse: Pepsico-Verwaltungsrat erwägt Wechsel an Firmenspitze <https://www.cash.ch/news/presse-pepsico-verwaltungsrat-erwagt-wechsel-an-firmenspitze-992593>
  - 2026-12-13 Israels neuer Regierungschef will in Kürze Trump treffen <https://www.cash.ch/news/israels-neuer-regierungschef-will-in-kurze-trump-treffen-992591>
  - 2026-12-13 Fed-Notenbanker: KI-Boom ist keine «komplette Blase» <https://www.cash.ch/news/top-news/fed-notenbanker-ki-boom-ist-keine-komplette-blase-992587>
  - … 22 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Seit Jahren gibt es Debatten um ein Feuerwerksverbot - und mittlerweile auch deutliche Mehrheiten dafür. Warum es trotzdem noch nicht Realität ist und wie es Realität werden könnte. <https://www.rbb24.de/politik/beitrag/2026/12/berlin-brandenburg-boellerverbot-feuerwerk-silvester-faq.html>
  -  Landesparteitag Berliner BSW hat neue Doppelspitze - mehrere Parteiaustritte <https://www.rbb24.de/politik/beitrag/2026/12/berlin-bsw-doppelspitze-wahl-parteitag.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 47 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-13 Politie in Duitsland onderzoekt mogelijke sabotage op nieuwe spoorlijn naar Nederland <https://vrtnws.be/p.qENkbkBol>
  - 2026-12-13 Man gooit inboedel op straat in Maasmechelen: speciale eenheden gevraagd voor bijstand <https://vrtnws.be/p.nwvWXqV4N>
  - 2026-12-13 Spectaculaire sterrenregen vannacht of bederft bewolking de pret? <https://vrtnws.be/p.GvoYX038n>
  - 2026-12-13 Gedenkteken voor sterrenkindjes onthuld in Eeklo aan AZ Alma <https://vrtnws.be/p.oLqmbWWKe>
  - … 43 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 3 unseen in-window item(s)
  - 2026-12-13 Cybervorfall bei britischer Atombehörde «unter Kontrolle» <https://www.watson.ch/digital/international/254917279-cybervorfall-bei-britischer-atombehoerde-unter-kontrolle>
  - 2026-12-13 Diese «GTA VI»-Qualität wird noch zu reden geben (Achtung Spoiler zum 1. Akt) <https://www.watson.ch/digital/games/274127405-gta-vi-diese-szene-wird-in-die-geschichte-eingehen>
  - 2026-12-13 Basler Forschende entwickeln ressourcensparende KI <https://www.watson.ch/schweiz/digital/190446301-forschende-der-universitaet-basel-entwickeln-ressourcensparende-ki-basil>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-13 Verkehrskontrolle im Baselbiet: 30 Lenker verzeigt <https://onlinereports.ch/a/verkehrskontrolle-im-baselbiet-30-lenker-verzeigt>
  - 2026-12-13 27-Jähriger in Basel mit Stichwaffe angegriffen und beraubt <https://onlinereports.ch/a/27-jaehriger-in-basel-mit-stichwaffe-angegriffen-und-beraubt>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Gambarogno «I battelli devono tornare in servizio al più presto, vogliamo una risposta dalle autorità cantonali» <https://www.cdt.ch/news/ticino/i-battelli-devono-tornare-in-servizio-al-piu-presto-vogliamo-una-risposta-dalle-autorita-cantonali-447087>
  -  La domenica del Corriere La battaglia di fine anno <https://www.cdt.ch/news/ticino/la-battaglia-di-fine-anno-446811>
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.ots.at/ · recipe `extract https://www.ots.at/presseaussendung/OTS_20260930_OTS0034/wien-datensicherheit-hat-hohen-stellenwert-sicherheitsluecke-umgehend-geschlossen`
notes … newest releases (about 3 h), so a 168 h lookback sweep is impossible through it. | 2026-11-03 (S2): the feed holds only about 3 h of releases, so a 145 h lookback is impossible, and the sampled content is party-political press releases; consider retiring. | 2026-11-25 intel fire (v4.25): the feed holds only hours to about 1.5 days, so a 146 to 168 h lookback cannot be swept; retirement candidate.

## asd-acsc-alerts — ASD's Australian Cyber Security Centre (cyber.gov.au), alerts and advisories [standard/active, rotation, lookback 29 h, bridge, rel A]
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

## lupa-cz — Lupa.cz (Czech IT and security trade press) [standard/candidate, rotation, lookback 29 h, bridge, rel C]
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

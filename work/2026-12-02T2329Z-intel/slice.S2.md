# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (`news-search` in DE/FR/IT)? What changed in the obligations landscape per the standing policy watch in your brief (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 27 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 24 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-19

## enisa — ENISA [essential/active, essential, lookback 24 h, webfetch, rel A]
url https://www.enisa.europa.eu/news
notes …ecipe available. No in-window item recovered. | 2026-09-30 intel run: `extract` on /news now returns the featured-news block. | 2026-10-02 (2026-10-02T0404Z-intel): the /news listing is undated; per-item dates need `extract` on each article (frontmatter date), one fetch per item. | 2026-10-17 (2026-10-17T0256Z-intel): S2: extract returns the news listing, and extract of each item carries its date.

## heise-sec — heise Security [essential/active, essential, lookback 24 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: quiet, 0 unseen in-window item(s), 6 triaged and dropped by an earlier fire (`--items heise-sec` lists them) — 6 in-window item(s), all already cited or triaged by an earlier fire

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 24 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: quiet, 0 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items inside-it-ch` lists them) — 7 in-window item(s), all already cited or triaged by an earlier fire

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus
notes …im-fokus|aktuelle-vorfaelle>`, split on `class="card card--default card--clickable`; the card__title regex returns titles again (earlier note said they had vanished). | 2026-11-25 intel fire (v4.25): bacs.admin.ch "im-fokus" and the card-split recipe (`url --direct` plus tag-stripping; slugs /de/26-<topic>-de and /de/26wNN-de) remain valid; the BACS AI-agent publication of 2026-11-24 came from it.

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle
notes …re no longer in class="card__title" on the listing; take hrefs and dates from `url --direct`, then `extract` each href for title and body. | 2026-11-15: recipe confirmed: `url --direct https://www.bacs.admin.ch/de/<medienmitteilungen|im-fokus|aktuelle-vorfaelle>`, split on `class="card card--default card--clickable`; the card__title regex returns titles again (earlier note said they had vanished).

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen
notes …e>`, split on `class="card card--default card--clickable`; the card__title regex returns titles again (earlier note said they had vanished). | 2026-11-23 run (2026-11-23T0355Z-intel): BACS listing recipe confirmed by S2: `url --direct https://www.bacs.admin.ch/de/<medienmitteilungen|im-fokus|aktuelle-vorfaelle>`, split on the card class, date in meta-info__item; newest Medienmitteilung 2026-11-05.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 24 h, bridge, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: partial, 0 unseen in-window item(s), 10 triaged and dropped by an earlier fire (`--items cyberattaque-org` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T05:58Z · the feed reaches back only to 2026-12-02T05:58Z: read the listing for what the source published between the lookback start and then
notes …re (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 24 h, webfetch, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: partial, 0 unseen in-window item(s), 1 already cited, 19 triaged and dropped by an earlier fire (`--items netzwoche` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T08:00Z · the feed reaches back only to 2026-12-02T08:00Z: read the listing for what the source published between the lookback start and then
notes …-12 (2026-11-12T0255Z-intel): health_cmd set to the RSS feed (`feed https://www.netzwoche.ch/rss.xml` reads dated items); the homepage probe returned no security vocabulary. | 2026-11-15: `url https://www.netzwoche.ch/tags/cyberangriff` lists the newest Swiss cyber items (/news/<date>/<slug> hrefs) without a feed and `extract <article>` reads the body; WebFetch is no longer needed for the listing.

## nl-times — NL Times [standard/active, new, lookback 24 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: undated, 8 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging
  -  NS officers get access to driving licence database to identify fare evaders <https://nltimes.nl/2026/12/02/ns-officers-get-access-driving-licence-database-identify-fare-evaders>
  -  Dutch pollster convicted of defamation for comments about Deventer murder case <https://nltimes.nl/2026/12/02/dutch-pollster-convicted-defamation-comments-deventer-murder-case>
  -  Amsterdam-based Icecat sues OpenAI for 155 million euros over ChatGPT training data <https://nltimes.nl/2026/12/02/amsterdam-based-icecat-sues-openai-155-million-euros-chatgpt-training-data>
  -  4 men violently robbed, abducted during presumed Grindr dates; 6 suspects arrested <https://nltimes.nl/2026/12/02/4-men-violently-robbed-abducted-presumed-grindr-dates-6-suspects-arrested>
  -  Bruno Mars has Netherlands' most-streamed song, Lil Kleine tops artist list <https://nltimes.nl/2026/12/02/bruno-mars-netherlands-streamed-song-lil-kleine-tops-artist-list>
  -  Syrian man convicted of stabbing woman at Utrecht station <https://nltimes.nl/2026/12/02/syrian-man-convicted-stabbing-woman-utrecht-station>
  -  Former online show editor arrested over alleged child sexual abuse <https://nltimes.nl/2026/12/02/former-online-show-editor-arrested-alleged-child-sexual-abuse>
  -  French group Safran in talks to acquire majority stake in Dutch-listed Theon <https://nltimes.nl/2026/12/02/french-group-safran-talks-acquire-majority-stake-dutch-listed-theon>
notes …s -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## zataz — ZATAZ.COM [standard/active, new, lookback 24 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 1 unseen in-window item(s), 7 triaged and dropped by an earlier fire (`--items zataz` lists them)
  - 2026-12-02 Mattel visé par une revendication de cyberextorsion <https://www.zataz.com/mattel-vise-par-une-revendication-de-cyberextorsion/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## europol-newsroom — Europol newsroom [standard/active, new, lookback 24 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 8 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging
  -  Two convicted child sexual offenders arrested thanks to EU Most Wanted campaign <https://www.europol.europa.eu/media-press/newsroom/news/two-convicted-child-sexual-offenders-arrested-thanks-to-eu-most-wanted-campaign>
  -  19 arrested in EUR 153 million fuel fraud crackdown <https://www.europol.europa.eu/media-press/newsroom/news/19-arrested-in-eur-153-million-fuel-fraud-crackdown>
  -  Operation OPSON XV dismantles food fraud networks, seizing EUR 79 million in counterfeit products <https://www.europol.europa.eu/media-press/newsroom/news/operation-opson-xv-dismantles-food-fraud-networks-seizing-eur-79-million-in-counterfeit-products>
  -  Law enforcement follow crypto money trail behind billion-euro illegal streaming industry <https://www.europol.europa.eu/media-press/newsroom/news/law-enforcement-follow-crypto-money-trail-behind-billion-euro-illegal-streaming-industry>
  -  Over 70 women identified as victims of trafficking network operating across nine European countries <https://www.europol.europa.eu/media-press/newsroom/news/over-70-women-identified-victims-of-trafficking-network-operating-across-nine-european-countries>
  -  Law enforcement dismantle cocaine network from Ecuador to Europe <https://www.europol.europa.eu/media-press/newsroom/news/law-enforcement-dismantle-cocaine-network-ecuador-to-europe>
  -  354 dark web vendors and buyers arrested in Europol-coordinated global crackdown <https://www.europol.europa.eu/media-press/newsroom/news/354-dark-web-vendors-and-buyers-arrested-in-europol-coordinated-global-crackdown>
  -  6.4 million victim datasets secured in international operation against malware networks <https://www.europol.europa.eu/media-press/newsroom/news/64-million-victim-datasets-secured-in-international-operation-against-malware-networks>
notes …l --direct <item>` and its datePublished give them. | 2026-11-16 (intel): recipe confirmed. Item dates come from `url --direct <item URL>` (datePublished); the body is in window.SERVER_DATA node.body.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 24 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 3 unseen in-window item(s), 1 already cited, 47 triaged and dropped by an earlier fire (`--items srf-news` lists them)
  - 2026-12-02 Achtelfinal im Schweizer Cup – Olaigbe sieht Rot, Omlin verletzt sich: FCB-Tief nimmt kein Ende <https://www.srf.ch/sport/fussball/schweizer-cup/achtelfinal-im-schweizer-cup-olaigbe-sieht-rot-omlin-verletzt-sich-fcb-tief-nimmt-kein-ende>
  - 2026-12-02 Achtelfinals Schweizer Cup – SLO schockt Sion, Christoffersson rettet Thun, Wil schlägt Luzern <https://www.srf.ch/sport/fussball/schweizer-cup/achtelfinals-schweizer-cup-slo-schockt-sion-christoffersson-rettet-thun-wil-schlaegt-luzern>
  - 2026-12-02 Achtelfinal Schweizer Cup – Feuer, aberkannte Tore, Croci-Torti fliegt: Lugano bodigt FCSG <https://www.srf.ch/sport/fussball/schweizer-cup/achtelfinal-schweizer-cup-feuer-aberkannte-tore-croci-torti-fliegt-lugano-bodigt-fcsg>
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 24 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 3 unseen in-window item(s), 10 triaged and dropped by an earlier fire (`--items rts-info-regions-rss` lists them)
  - 2026-12-02 La mobilisation de la fonction publique se poursuit à Lausanne, fréquentation en baisse <https://www.rts.ch/info/regions/vaud/2026/article/fonction-publique-vaudoise-mobilisation-en-baisse-a-lausanne-29435937.html?rts_source=rss_t>
  - 2026-12-02 Une personne arrêtée après plusieurs sabotages visant des base-jumpers <https://www.rts.ch/info/regions/berne/2026/article/sabotages-de-base-jumpers-a-lauterbrunnen-un-suspect-arrete-29434621.html?rts_source=rss_t>
  - 2026-12-02 Des photos dévoilées par les procureures accablent Jessica Moretti <https://www.rts.ch/info/regions/valais/2026/article/drame-de-crans-montana-des-photos-accablent-jessica-moretti-29435925.html?rts_source=rss_t>
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 1 unseen in-window item(s), 36 triaged and dropped by an earlier fire (`--items tagesschau` lists them)
  - 2026-12-02 Russlandverbindungen: AfD-Fraktion in Bayern trennt sich von Mitarbeiter <https://www.tagesschau.de/inland/regional/bayern/afd-bayern-landtag-trennung-mitarbeiter-100.html>
notes …uns. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 6 unseen in-window item(s), 35 triaged and dropped by an earlier fire (`--items vrt-nws` lists them)
  - 2026-12-02 Dode bij schietpartij op bedrijventerrein in Ranst <https://vrtnws.be/p.LNWGqXwaV>
  - 2026-12-02 Geen aanwijzingen voor loodvervuiling na ontploffing van 5 ton explosief materiaal in Iowa <https://vrtnws.be/p.ZWKGm8W4E>
  - 2026-12-02 Sint-Niklaas wil bijna dubbel zoveel sociale huurwoningen bouwen als wat Vlaanderen oplegt, vooral in Clementwijk en Mierennest <https://vrtnws.be/p.pAxajmpLY>
  - 2026-12-02 Pieter en Tristan krijgen Russische tank in Ieper nu toch aan de praat: "Kan nog naar herdenking in Bastogne" <https://vrtnws.be/p.RaJG5xaXA>
  - 2026-12-02 Verdwenen en vermoord in 1991, was Jean Claude Ledegen betrokken? Het verhaal van Katrien De Cuyper (15) <https://vrtnws.be/p.aDeGeYZZd>
  - 2026-12-02 "Stukje Belgische geschiedenis": zeldzame Ensor-ets van Rik Van Cauwelaert haalt 78.000 euro op veiling <https://vrtnws.be/p.5wa9LLZ7m>
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 24 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss
probe: partial, 0 unseen in-window item(s), 20 triaged and dropped by an earlier fire (`--items polizeiticker-ch` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T11:32Z · the feed reaches back only to 2026-12-02T11:32Z: read the listing for what the source published between the lookback start and then
notes …nd.ch answered 403 on every transport; relays communiques of every canton in one feed, high volume of non-cyber items, so filter on Cyber, Hacker, Phishing, Datenabfluss, Ransomware, Server. Relay of official text, reliability C. Added as a candidate. | 2026-11-20: relay of every canton's communiques, mostly non-cyber items, so content_scope general-news (readable, dated and current is the check).

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 24 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `--max-chars 100000 url --direct https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
notes …| 2026-12-02 (platform review): the listing page is a client-rendered search app (its earlier relevant health verdict came from script code), so the health check now reads the export sitemap the recipe uses, newest first with lastmod stamps, and content_scope is general-news because most releases are not cyber items. Grep the release slugs for cyber, hacker, daten or angriff before extracting any.

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 24 h, bridge, rel A]
url https://www.ots.at/ · recipe `extract https://www.ots.at/presseaussendung/OTS_20260930_OTS0034/wien-datensicherheit-hat-hohen-stellenwert-sicherheitsluecke-umgehend-geschlossen`
notes … newest releases (about 3 h), so a 168 h lookback sweep is impossible through it. | 2026-11-03 (S2): the feed holds only about 3 h of releases, so a 145 h lookback is impossible, and the sampled content is party-political press releases; consider retiring. | 2026-11-25 intel fire (v4.25): the feed holds only hours to about 1.5 days, so a 146 to 168 h lookback cannot be swept; retirement candidate.

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 24 h, webfetch, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …9HJyp3: balance exhausted)
  the host refuses this container: read the listing with `fetch_source.py extract <url>` once, and where that is refused too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …d when the in-container transport resets. | 2026-11-30 (same fire, final): fetch_method webfetch (its reader is the agent-side WebFetch, which reads the feed when the container's connection resets); tools/source_health.py now counts a TCP reset on the direct transport as the same wall as a 403, so the check classes it webfetch-only, handled, and reads it normally when the direct transport answers.

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, rotation, lookback 24 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen
notes …ontributing runs. | 2026-10-22 (main): content_scope: general-news, since the page is a general government press or audit listing whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope). | 2026-11-20 recipe: `extract` on the listing returns a CSS blob; use `url --direct`, regex href="(/medienmitteilungen/[^"]+)", then `extract` per item (S2).

## bsi-press — BSI (Bundesamt fuer Sicherheit in der Informationstechnik) Pressemitteilungen [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/pressemitteilungen_node.html
notes …2 re-confirmed the recipe: the listing HTML still carries no item hrefs and extract of the listing returns raw HTML; each /Presse2026/<yymmdd>_<slug>.html page reads cleanly with extract (verified on 261119_Lagebericht.html); items surface via heise-sec or WebSearch. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, rotation, lookback 24 h, bridge, rel B]
url https://www.cash.ch/news · recipe `url https://www.cash.ch/sitemap-news.xml`
notes …eral news outlet: the news sitemap carries dated titles of which few are security-related, so the health check's relevance test does not apply (`content_scope: general-news`); filter slugs for cyber|hack|datenabfluss|ransomware|erpress as before. | 2026-10-26 (S2): The news sitemap is https://www.cash.ch/sitemap-news.xml (dated items with titles); https://www.cash.ch/sitemaps/news.xml returns 404.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, rotation, lookback 24 h, bridge, rel B]
url https://www.cdt.ch/news/ticino
notes …2026-11-21 added as a candidate: Carried the USI Lugano communique and the 2026-11-20 interview with USI's chief operating officer (8,000+ people warned, data classes); cdt.ch reads cleanly with `extract`. Italian; translate. | 2026-11-22 run 2026-11-22T0355Z-intel: content_scope set to general-news: a regional daily whose listing is legitimately mostly non-security.

## cert-eu-blog — CERT-EU blog (AI agent security experiments) [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://cert.europa.eu/blog
notes …search on a blog outside the security-advisories feed the cert-eu record covers; the 2026-10-30 AI agent harness experiment is an Admiralty A primary. `extract` reads a post directly; the listing page was not verified. Promote to active after 3 contributing runs. | 2026-11-05 (promotion): cited by published entries from 10 distinct runs (digest sources.promotion_due), promoted candidate to active.

## dsb-basel-stadt — Kanton Basel-Stadt, Datenschutzbeauftragte (news and binding instructions) [standard/candidate, rotation, lookback 24 h, bridge, rel A]
url https://www.bs.ch/datenschutzbeauftragte
notes …sting the bs-ch-medienmitteilungen record sweeps. Low cadence. FETCH: `url --direct https://www.bs.ch/datenschutzbeauftragte`, regex href="(/news/[^"]+)", then `extract` per item. | 2026-11-26 intel run: source_health read the department page as content with no security vocabulary (a data-protection authority); content_scope general-news so the probe judges readability and recency, not vocabulary.

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 24 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …d 2026-10-29: 224 items, newest 2026-10-28, none cyber-relevant in the window. Candidate: promote to active after 3 contributing runs. | 2026-11-07 run 2026-11-07T0256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it).

# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (`news-search` in DE/FR/IT)? What changed in the obligations landscape per the standing policy watch in your brief (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 30 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 24 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-19

## enisa — ENISA [essential/active, essential, lookback 24 h, webfetch, rel A]
url https://www.enisa.europa.eu/news
notes …ecipe available. No in-window item recovered. | 2026-09-30 intel run: `extract` on /news now returns the featured-news block. | 2026-10-02 (2026-10-02T0404Z-intel): the /news listing is undated; per-item dates need `extract` on each article (frontmatter date), one fetch per item. | 2026-10-17 (2026-10-17T0256Z-intel): S2: extract returns the news listing, and extract of each item carries its date.

## heise-sec — heise Security [essential/active, essential, lookback 24 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 1 unseen in-window item(s), 5 triaged and dropped by an earlier fire (`--items heise-sec` lists them)
  - 2026-12-02 Krypto-kalypse abgewendet – aber Business as usual gibt es nicht mehr <https://www.heise.de/meinung/Krypto-kalypse-abgewendet-aber-Business-as-usual-gibt-es-nicht-mehr-11546731.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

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
probe: new, 1 unseen in-window item(s), 9 triaged and dropped by an earlier fire (`--items cyberattaque-org` lists them) · the feed reaches back only to 2026-12-02T05:58Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 macompta.fr : une cyberattaque paralyse la comptabilité et la facturation des entreprises <https://www.cyberattaque.org/macompta-fr-une-cyberattaque-paralyse-la-comptabilite-et-la-facturation-des-entreprises/>
notes …re (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 24 h, webfetch, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: partial, 0 unseen in-window item(s), 1 already cited, 19 triaged and dropped by an earlier fire (`--items netzwoche` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T08:00Z · the feed reaches back only to 2026-12-02T08:00Z: read the listing for what the source published between the lookback start and then
notes …-12 (2026-11-12T0255Z-intel): health_cmd set to the RSS feed (`feed https://www.netzwoche.ch/rss.xml` reads dated items); the homepage probe returned no security vocabulary. | 2026-11-15: `url https://www.netzwoche.ch/tags/cyberangriff` lists the newest Swiss cyber items (/news/<date>/<slug> hrefs) without a feed and `extract <article>` reads the body; WebFetch is no longer needed for the listing.

## nl-times — NL Times [standard/active, new, lookback 24 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: undated, 8 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging
  -  Bruno Mars has Netherlands' most-streamed song, Lil Kleine tops artist list <https://nltimes.nl/2026/12/02/bruno-mars-netherlands-streamed-song-lil-kleine-tops-artist-list>
  -  Syrian man convicted of stabbing woman at Utrecht station <https://nltimes.nl/2026/12/02/syrian-man-convicted-stabbing-woman-utrecht-station>
  -  Former online show editor arrested over alleged child sexual abuse <https://nltimes.nl/2026/12/02/former-online-show-editor-arrested-alleged-child-sexual-abuse>
  -  French group Safran in talks to acquire majority stake in Dutch-listed Theon <https://nltimes.nl/2026/12/02/french-group-safran-talks-acquire-majority-stake-dutch-listed-theon>
  -  NS begins cancelling trips due to dirty trains as cleaners’ strike drags on <https://nltimes.nl/2026/12/02/ns-begins-cancelling-trips-due-dirty-trains-cleaners-strike-drags>
  -  Prosecutors recommend 8.5 years in prison for former footballer Quincy Promes <https://nltimes.nl/2026/12/02/prosecutors-recommend-85-years-prison-former-footballer-quincy-promes>
  -  Reservation system used by many Dutch restaurants hacked; Customers scammed on WhatsApp <https://nltimes.nl/2026/12/02/reservation-system-used-many-dutch-restaurants-hacked-customers-scammed-whatsapp>
  -  Suspect briefly arrested over “direct involvement” in railroad sabotage on Prinsjesdag <https://nltimes.nl/2026/12/02/suspect-briefly-arrested-direct-involvement-railroad-sabotage-prinsjesdag>
notes …s -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## sekoia — Sekoia.io blog [standard/active, new, lookback 24 h, webfetch, rel B]
url https://www.sekoia.com/blog · feed https://www.sekoia.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Sekoia in the 2026 Gartner® Magic Quadrant™ for Integrated Security Operations Center Systems <https://www.sekoia.com/blog/the-foundation-that-we-feel-is-behind-sekoias-inclusion-in-the-first-2026-gartner-magic-quadrant-for-integrated-security-operations-center-systems>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-11-19). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## zataz — ZATAZ.COM [standard/active, new, lookback 24 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-02 Paramount : des pirates pakistanais revendiquent un vol de données <https://www.zataz.com/paramount-des-pirates-pakistanais-revendiquent-un-vol-de-donnees/>
  - 2026-12-02 Supermarchés : les pirates s’entraînent sur les frigos ? <https://www.zataz.com/supermarches-les-pirates-sentrainent-sur-les-frigos/>
  - 2026-12-02 NoName : débranchés de Telegram, les pirates rebondissent <https://www.zataz.com/noname-debranches-de-telegram-les-pirates-rebondissent/>
  - 2026-12-02 Loyer de décembre, le piège du faux RIB <https://www.zataz.com/loyer-de-decembre-le-piege-du-faux-rib/>
  - 2026-12-02 Iran : le Basij mise sur l’IA pour cartographier les quartiers <https://www.zataz.com/iran-le-basij-mise-sur-lia-pour-cartographier-les-quartiers/>
  - 2026-12-02 À Lyon, un faux prêtre créé par IA suscite des confidences <https://www.zataz.com/a-lyon-un-faux-pretre-cree-par-ia-suscite-des-confidences/>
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

## golem-security — Golem.de Security [standard/candidate, new, lookback 24 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 1 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items golem-security` lists them)
  - 2026-12-02 Anzeige: Ein eigenes KI-Labor für IT und Cybersecurity aufbauen <https://www.golem.de/news/anzeige-ein-eigenes-ki-labor-fuer-it-und-cybersecurity-aufbauen-2612-215883.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 24 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 17 unseen in-window item(s), 1 already cited, 34 triaged and dropped by an earlier fire (`--items srf-news` lists them)
  - 2026-12-02 Affäre um die Junge Tat – JSVP-Präsident legt Beweise für Unterwanderung vor <https://www.srf.ch/news/schweiz/affaere-um-die-junge-tat-jsvp-praesident-legt-beweise-fuer-unterwanderung-vor>
  - 2026-12-02 Druck im Nachwuchsfussball – «Es ist ein Geschäft: Funktionierst du nicht, kommt der Nächste» <https://www.srf.ch/sendungen/dok/druck-im-nachwuchsfussball-es-ist-ein-geschaeft-funktionierst-du-nicht-kommt-der-naechste>
  - 2026-12-02 Tod von gefeiertem US-Investor – Genie und Wohltäter: Der «Mythos Warren Buffett» im Check <https://www.srf.ch/news/wirtschaft/tod-von-gefeiertem-us-investor-genie-und-wohltaeter-der-mythos-warren-buffett-im-check>
  - 2026-12-02 Mit 83 Jahren – US-Saxofonist Maceo Parker ist gestorben <https://www.srf.ch/kultur/musik/mit-83-jahren-us-saxofonist-maceo-parker-ist-gestorben>
  - 2026-12-02 Genug von Beige – «Aqua Splash» ist die Farbe 2027 <https://www.srf.ch/radio-srf-3/genug-von-beige-aqua-splash-ist-die-farbe-2027>
  - 2026-12-02 Entführungsfall Pfäffikon ZH – Staatsverweigerer muss vier Jahre ins Gefängnis <https://www.srf.ch/news/schweiz/entfuehrungsfall-pfaeffikon-zh-staatsverweigerer-muss-vier-jahre-ins-gefaengnis>
  - 2026-12-02 «Spotify Wrapped» 2026 – Bad Bunny zum fünften Mal meistgestreamter Künstler <https://www.srf.ch/kultur/musik/spotify-wrapped-2026-bad-bunny-zum-fuenften-mal-meistgestreamter-kuenstler>
  - 2026-12-02 Wunderwerk Körper – Was ist unser «Body Code»? <https://www.srf.ch/sendungen/school/wunderwerk-koerper-was-ist-unser-body-code>
  - 2026-12-02 Affäre um mutmassliche Spionin – Nvidia-Chef mit Gedächtnislücken in Kongressbefragung <https://www.srf.ch/news/international/usa/affaere-um-mutmassliche-spionin-nvidia-chef-mit-gedaechtnisluecken-in-kongressbefragung>
  - 2026-12-02 Bakterien-Hitparade – Keime im Alltag: Das sind die vier Spitzenreiter <https://www.srf.ch/radio-srf-3/bakterien-hitparade-keime-im-alltag-das-sind-die-vier-spitzenreiter>
  - 2026-12-02 Höchste Warnstufe 4 – Schweres Unwetter in Südkalifornien – 20'000 Haushalte ohne Strom <https://www.srf.ch/news/international/usa/hoechste-warnstufe-4-schweres-unwetter-in-suedkalifornien-20-000-haushalte-ohne-strom>
  - 2026-12-02 Mit China und Krypto-Raub – Sanktioniert und isoliert: So kommt Nordkorea dennoch zu Geld <https://www.srf.ch/news/international/mit-china-und-krypto-raub-sanktioniert-und-isoliert-so-kommt-nordkorea-dennoch-zu-geld>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 6 unseen in-window item(s), 34 triaged and dropped by an earlier fire (`--items tagesschau` lists them) · the feed reaches back only to 2026-12-01T20:50Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 Was Anleger von Warren Buffett lernen können <https://www.tagesschau.de/wirtschaft/warren-buffet-anleger-lernen-100.html>
  - 2026-12-02 Russische Drohne schlägt vor deutscher Botschaft in Kiew ein <https://www.tagesschau.de/ausland/europa/ukraine-kiew-angriffe-114.html>
  - 2026-12-02 Eiseskälte in Bulgarien - und Tausende ohne Heizung und Warmwasser <https://www.tagesschau.de/ausland/europa/bulgarien-krise-strom-fernwaerme-100.html>
  - 2026-12-02 Pläne der Bundesregierung - Milliarden für deutsche Weltraumbewaffnung <https://www.tagesschau.de/investigativ/ndr-wdr/weltraum-waffen-bundesregierung-100.html>
  - 2026-12-02 Kommentar: Ein Spritpreisdeckel, der enttäuschen wird <https://www.tagesschau.de/kommentar/spritpreisdeckel-126.html>
  - 2026-12-02 Sturmtief mit Starkregen setzt Flüchtlingscamps im Gazastreifen unter Wasser <https://www.tagesschau.de/ausland/asien/gaza-unwetter-ueberflutungen-fluechtlingslager-100.html>
notes …notifications, Bundestag, supermarket refrigeration wave); RSS https://www.tagesschau.de/xml/rss2/ reads direct and article pages read with extract. Candidate: promote to active after 3 contributing runs. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 16 unseen in-window item(s), 25 triaged and dropped by an earlier fire (`--items vrt-nws` lists them)
  - 2026-12-02 Uitbaatster krantenwinkel overvallen in Sint-Joris in Beernem <https://vrtnws.be/p.w70a37E1J>
  - 2026-12-02 Maceo Parker (83) overleden, saxofonist van James Brown en Prince <https://vrtnws.be/p.RaJG3KDZe>
  - 2026-12-02 Kokmeeuw met vogelgriep binnengebracht bij Natuurhulpcentrum in Oudsbergen: "Zieke of dode dieren altijd melden" <https://vrtnws.be/p.RaJG30kO9>
  - 2026-12-02 122 lichamen gedumpt in Kaapstad, vermoedelijk om crematiekosten te ontduiken <https://vrtnws.be/p.Nv3D5GjWw>
  - 2026-12-02 "Turkije is speelbal van niemand": Erdoğan reageert op VUB-diploma van oppositieleider İmamoğlu <https://vrtnws.be/p.PqOGBGVPa>
  - 2026-12-02 Cultuurorganisatie Zender in Pajottenland verliest groot deel subsidies: "Een bloedbad" <https://vrtnws.be/p.y31aYJNR1>
  - 2026-12-02 Nieuwe wapenwedloop boven ons hoofd: waarom landen de ruimte militariseren <https://vrtnws.be/p.aDeGkYxld>
  - 2026-12-02 "Altijd kans dat ooit oplossing komt": doorbraak in cold cases geeft vader van Nathalie Geijsbregts hoop op antwoorden <https://vrtnws.be/p.oLqa5yOPe>
  - 2026-12-02 Moordonderzoek in Nieuwpoort nadat man (73) om het leven komt in flat <https://vrtnws.be/p.DYMPkoqo0>
  - 2026-12-02 Wingene investeert 4,5 miljoen euro in Sportpark <https://vrtnws.be/p.11pa65j4q>
  - 2026-12-02 Lichaam van jongetje gevonden in appartement in Herstal, parket opent onderzoek voor doodslag <https://vrtnws.be/p.WkjGvWexx>
  - 2026-12-02 Leuvense rechter veroordeelt 8 mensen voor verwaarlozing van honden, kippen en duiven <https://vrtnws.be/p.aDeG8ReMb>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 24 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 1 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items watson-ch-digital` lists them)
  - 2026-12-02 Spotify Wrapped: Das hörten die Welt, die Schweiz und dein Kanton 2026 <https://www.watson.ch/schweiz/digital/434836459-spotify-wrapped-2026-was-die-schweiz-und-dein-kanton-hoerten>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 24 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss
probe: new, 1 unseen in-window item(s), 19 triaged and dropped by an earlier fire (`--items polizeiticker-ch` lists them) · the feed reaches back only to 2026-12-02T11:32Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 Fully VS – 71-jähriger Mann wird vermisst <https://polizeiticker.ch/artikel/fully-vs-71-jaehriger-mann-wird-vermisst-296759>
notes …nd.ch answered 403 on every transport; relays communiques of every canton in one feed, high volume of non-cyber items, so filter on Cyber, Hacker, Phishing, Datenabfluss, Ransomware, Server. Relay of official text, reliability C. Added as a candidate. | 2026-11-20: relay of every canton's communiques, mostly non-cyber items, so content_scope general-news (readable, dated and current is the check).

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 24 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 5 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items onlinereports-ch` lists them)
  - 2026-12-02 Alles beginnt auf der Bühne des Kino Capitol <https://onlinereports.ch/a/europa-debatte-alles-beginnt-auf-der-buehne-des-kino-capitol>
  - 2026-12-02 Die EWR-Abstimmung und ihre Folgen <https://onlinereports.ch/a/europa-debatte-die-ewr-abstimmung-und-ihre-folgen>
  - 2026-12-02 Das Hertensteiner Programm <https://onlinereports.ch/a/europa-debatte-das-hertensteiner-programm>
  - 2026-12-02 Churchill kommt zum Malen – und hält in Zürich seine Rede zu Europa <https://onlinereports.ch/a/europa-debatte-churchill-haelt-in-zuerich-seine-rede-zu-europa>
  - 2026-12-02 Ein gebratenes Poulet als Bote <https://onlinereports.ch/a/europa-debatte-ein-gebratenes-poulet-als-bote>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 24 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `--max-chars 100000 url --direct https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
notes …| 2026-12-02 (platform review): the listing page is a client-rendered search app (its earlier relevant health verdict came from script code), so the health check now reads the export sitemap the recipe uses, newest first with lastmod stamps, and content_scope is general-news because most releases are not cyber items. Grep the release slugs for cyber, hacker, daten or angriff before extracting any.

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 24 h, bridge, rel A]
url https://www.ots.at/ · recipe `extract https://www.ots.at/presseaussendung/OTS_20260930_OTS0034/wien-datensicherheit-hat-hohen-stellenwert-sicherheitsluecke-umgehend-geschlossen`
notes … newest releases (about 3 h), so a 168 h lookback sweep is impossible through it. | 2026-11-03 (S2): the feed holds only about 3 h of releases, so a 145 h lookback is impossible, and the sampled content is party-political press releases; consider retiring. | 2026-11-25 intel fire (v4.25): the feed holds only hours to about 1.5 days, so a 146 to 168 h lookback cannot be swept; retirement candidate.

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 24 h, webfetch, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: failed — rlopen error [Errno 104] Connection reset by peer>); jina=(reader proxy failed for https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldun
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

## ec-digital-strategy-newsroom — European Commission — Shaping Europe's Digital Future [standard/active, rotation, lookback 24 h, rss, rel A]
url https://digital-strategy.ec.europa.eu/en/news · feed https://digital-strategy.ec.europa.eu/en/rss.xml
probe: failed — h continues)
fetch_source: feed unreadable for https://digital-strategy.ec.europa.eu/en/rss.xml: direct=(upstream HTTP 504 for https://digital-strategy.ec.europ
notes …h links (all digital-policy news, so the record is a general-news source whose NIS2 and CRA items are rare); fetch_method moved from bridge to rss and the record left the transport-blocked set in tools/source_health.py. | 2026-11-02 intel run (S2): `feed https://digital-strategy.ec.europa.eu/en/rss.xml 15` returns ten dated items; content is general digital policy (DSA, AI Act), nothing to change.

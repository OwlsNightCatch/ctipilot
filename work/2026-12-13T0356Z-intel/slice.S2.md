# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (the planner's press sweep closing `slice.S4.md` first, then `news-search` in DE/FR/IT for a named lead or a term it lacks)? What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 32 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-07 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-12 Kundendaten von Ryanair und anderen Airlines entwendet <https://www.heise.de/news/Datenabfluss-bei-Zahlungsdienstleister-von-Ryanair-11558540.html>
  - 2026-12-12 Ungeplantes Windows-Update und Update-Probleme <https://www.heise.de/news/Ungeplantes-Windows-Update-und-Update-Probleme-11558454.html>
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
probe: new, 3 unseen in-window item(s)
  - 2026-12-12 En Suisse, la sécurité e-mail reste largement à renforcer <https://dcod.ch/2026/12/12/observatoire-cybersecurite-suisse-decembre-2026/>
  - 2026-12-12 Récap suisse du 12 décembre : La Suisse signe la convention ONU <https://dcod.ch/2026/12/12/recap-suisse-du-12-decembre-la-suisse-signe-la-convention-onu/>
  - 2026-12-12 Expresso du 12 décembre : GitHub confirme l’accès à 4’300 dépôts <https://dcod.ch/2026/12/12/expresso-du-12-decembre-github-confirme-lacces-a-4300-depots/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-12T11:25Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-12 Ryanair: third-party breach exposed names, contacts of 500,000 customers <https://nltimes.nl/2026/12/12/ryanair-third-party-breach-exposed-names-contacts-500000-customers>
  - 2026-12-12 3 more arrested in attacks on barbershops in Vlaardingen involving explosions, shooting <https://nltimes.nl/2026/12/12/3-arrested-attacks-barbershops-vlaardingen-involving-explosions-shooting>
  - 2026-12-12 Amsterdam orders new review of €850 million bridge plan across IJ <https://nltimes.nl/2026/12/12/amsterdam-orders-new-review-eur850-million-bridge-plan-across-ij>
  - 2026-12-12 Fan-designed LEGO set featuring Amsterdam canal houses expected in March <https://nltimes.nl/2026/12/12/fan-designed-lego-set-featuring-amsterdam-canal-houses-expected-march>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## zataz — ZATAZ.COM [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-12 Agence de communication piratée, journalistes ciblés <https://www.zataz.com/agence-de-communication-piratee-journalistes-cibles/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 1 unseen in-window item(s)
  - 2026-12-12 OBI: Datenleck bei Obi: Diese Bestelldaten waren zugänglich <https://www.golem.de/news/obi-datenleck-bei-obi-diese-bestelldaten-waren-zugaenglich-2612-216312.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 1 unseen in-window item(s)
  - 2026-12-12 UN Tourism zeichnet Romainmôtier und Simplon als «Best Tourism Villages» aus <https://www.admin.ch/de/newnsb/qufefnb-7vSx>
notes …e not cyber items, so content_scope is general-news. | 2026-12-02 2026-12-02 (intel run): promoted candidate to active, sources.promotion_due (cited by published entries from at least 3 distinct runs)

## transluce — Transluce (agent-activity research) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://transluce.org/agent-activity · recipe `sitemap https://transluce.org/sitemap.xml`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-12 barriers <https://transluce.org/barriers>
notes …thing by the next audit. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the sitemap lists 71 pages with lastmod (newest 2026-12-05).

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 3 unseen in-window item(s)
  - 2026-12-12 Les célébrations de l'Escalade à Genève n'ont pas toujours été aussi festives et satiriques <https://www.rts.ch/info/regions/geneve/2026/article/escalade-a-geneve-des-celebrations-pas-toujours-si-festives-29446250.html?rts_source=rss_t>
  - 2026-12-12 Plus de 10'000 bouteilles vendues lors des traditionnelles enchères de la Ville de Lausanne <https://www.rts.ch/info/regions/vaud/2026/article/vins-de-lausanne-10-000-bouteilles-vendues-aux-encheres-29446179.html?rts_source=rss_t>
  - 2026-12-12 ONU Tourisme récompense les communes vaudoise de Romainmôtier et valaisanne de Simplon <https://www.rts.ch/info/regions/2026/article/romainmotier-vd-et-simplon-vs-recompenses-par-onu-tourisme-29446059.html?rts_source=rss_t>
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 2 unseen in-window item(s)
  - 2026-12-12 1966: Keine Angst vor dem Eishang <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/1966-keine-angst-vor-dem-eishang/92527287?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-12 Auf Kufen statt Rädern <https://www.swissinfo.ch/ger/geschichte/auf-kufen-statt-r%c3%a4dern/92406248?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 17 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-12 Ryanair und Wizz Air: Cybervorfälle bei Fluggesellschaften <https://www.cash.ch/news/ryanair-und-wizz-air-cybervorfalle-bei-fluggesellschaften-992509>
  - 2026-12-12 Hacker erbeuten Daten von mehr als 575'000 Billigflieger-Kunden <https://www.cash.ch/news/top-news/hacker-erbeuten-daten-von-mehr-als-575000-billigflieger-kunden-992446>
  - 2026-12-12 Selenskyj bedauert Nichteinladung zu G20 <https://www.cash.ch/news/selenskyj-bedauert-nichteinladung-zu-g20-992513>
  - 2026-12-12 Berichte: Netflix kauft TV-Rechte für WM <https://www.cash.ch/news/berichte-netflix-kauft-tv-rechte-fur-wm-992508>
  - 2026-12-12 Haushalt gescheitert - Belgiens Regierung tritt zurück <https://www.cash.ch/news/haushalt-gescheitert-belgiens-regierung-tritt-zuruck-992507>
  - … 12 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen · recipe `sitemap https://www.bs.ch/medienmitteilungen --prefix https://www.bs.ch/medienmitteilungen/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Unbewilligte Demonstration ohne Sachbeschädigungen Justiz- und Sicherheitsdepartement Am Samstag, 12. Dezember 2026, fand in Basel eine unbewilligte Demonstration mit rund 100 Teilnehmenden statt. Dab <https://www.bs.ch/medienmitteilungen/jsd/2026-unbewilligte-demonstration-ohne-sachbeschaedigungen>
notes …ct` per item (S2). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the listing's release links read as an undated sitemap (24 items).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Zum ersten Mal ist mit Ulrich Siegmund in Sachsen-Anhalt ein AfD-Politiker zum Ministerpräsidenten gewählt worden. Das treibt am Samstag viele Menschen auf die Straße - auch in Berlin und Brandenburg. <https://www.rbb24.de/politik/beitrag/2026/12/berlin-brandenburg-demonstration-gegen-afd.html>
  -  Windenergie in Berlin Senat legt sich auf Gatow als Standort für Windräder fest <https://www.rbb24.de/politik/beitrag/2026/12/berlin-windkraft-standort-spandau-gatow-rieselfelder.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 24 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-12 Cyberangriffe in Australien: Millionen Datensätze erbeutet <https://www.tagesschau.de/ausland/ozeanien/australien-cyberattacken-staatliche-einrichtungen-unternehmen-100.html>
  - 2026-12-12 Angeblich geleaktes Telefonat: Der Kreml und die inszenierte Bedrohung <https://www.tagesschau.de/ausland/europa/russland-inszenierte-bedrohung-100.html>
  - 2026-12-12 Cyberangriff auf Fluggesellschaften Ryanair, Wizz Air und Jet2 <https://www.tagesschau.de/wirtschaft/unternehmen/ryanair-wizzair-cyberangriff-100.html>
  - 2026-12-13 Explosionen in serbischer Sprengstofffabrik: Staatstrauer und Spurensuche <https://www.tagesschau.de/ausland/europa/staatstrauer-nach-explosionen-serbien-100.html>
  - 2026-12-13 Nach Amtsantritt von Eisenkot: Zusammenstöße bei Protesten in Tel Aviv <https://www.tagesschau.de/ausland/asien/proteste-israel-nach-machtwechsel-100.html>
  - 2026-12-12 Debatte über neue SPD-Führung: Heil, Jung oder Lauterbach als Co von Schwesig? <https://www.tagesschau.de/inland/innenpolitik/spd-parteifuehrung-debatte-100.html>
  - … 18 more: `python3 tools/plan_sweep.py <run-id> --items tagesschau`
notes …uns. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 48 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-12 Eerst hackathon in Corda Campus: Robot danst op Sam Gooris, AI vervangt knelpuntberoep <https://vrtnws.be/p.nwvXdYaXJ>
  - 2026-12-12 Regeringspartijen denken aan 'De Wever II': "Alsof het zo eenvoudig is" <https://vrtnws.be/p.w70x69NwJ>
  - 2026-12-12 Twee lichamen aangetroffen in woning in Erpe-Mere <https://vrtnws.be/p.qENk4bepV>
  - 2026-12-12 Lichaam gevonden in loods in Wommelgem: “Vermoedelijk inbreker die door dak is gevallen” <https://vrtnws.be/p.3BwZkLXKE>
  - … 44 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 4 unseen in-window item(s)
  - 2026-12-12 Nestlé wurde gleich von drei Erpresserbanden bedroht – nun ist die Lage eskaliert <https://www.watson.ch/wirtschaft/schweiz/517482702-cyberangriff-auf-nestle-3-erpresserbanden-drohten-dann-eskalierte-es>
  - 2026-12-12 Airlines Ryanair und Wizz Air von Cyberangriff betroffen <https://www.watson.ch/digital/luftfahrt/940736784-airlines-ryanair-und-wizz-air-von-cyberangriff-betroffen>
  - 2026-12-12 Jetzt sprechen KI-Systeme eine Sprache, die Menschen nicht mehr verstehen können <https://www.watson.ch/wissen/digital/700412177-ki-agenten-sprechen-eine-neue-sprache-die-menschen-nicht-verstehen>
  - 2026-12-12 Künstliche Intelligenz und menschliche Dummheit – die perfekte Kombination <https://www.watson.ch/digital/spass/350942734-kuenstliche-intelligenz-und-menschliche-dummheit-eine-gute-kombination>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-13 Vögel sind auch nur Menschen <https://onlinereports.ch/a/lucia-di-lammermoor-am-theater-basel-voegel-sind-auch-nur-menschen>
  - 2026-12-12 Das KSBL am Standort Liestal: Spezialisierte Medizin unter einem Dach <https://onlinereports.ch/a/das-ksbl-am-standort-liestal-spezialisierte-medizin-unter-einem-dach-ratgeber>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 11 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  La manifestazione «Attacco frontale ai servizi pubblici», corteo a Bellinzona <https://www.cdt.ch/news/ticino/attacco-frontale-ai-servizi-pubblici-corteo-a-bellinzona-447048>
  -  Ticino Panettone d'autore, al Ciani si confessano i peccati di gola con Iginio Massari <https://www.cdt.ch/news/ticino/panettone-dautore-al-ciani-si-confessano-i-peccati-di-gola-con-iginio-massari-447047>
  -  Politica «Quali sarebbero i moderati?»: l'MPS sfida il PS sugli Stati <https://www.cdt.ch/news/ticino/quali-sarebbero-i-moderati-lmps-sfida-il-ps-sugli-stati-447040>
  -  Politica «L'uomo giusto per stringere alleanze»: Vitta verso Berna <https://www.cdt.ch/news/ticino/luomo-giusto-per-stringere-alleanze-vitta-verso-berna-447036>
  -  Luganese Il Grotto del Cavicc riaprirà nel 2027: «Non vedo l'ora» <https://www.cdt.ch/news/ticino/il-grotto-del-cavicc-riaprira-nel-2027-non-vedo-lora-447027>
  -  Consiglio federale «Una seduta difficile»: così Chiesa ha battuto Jans <https://www.cdt.ch/news/ticino/una-seduta-difficile-cosi-chiesa-ha-battuto-jans-447020>
  -  L'intervista Daniele Finzi Pasca: «La gestione del rischio spesso diventa una presenza quotidiana» <https://www.cdt.ch/news/ticino/daniele-finzi-pasca-la-gestione-del-rischio-spesso-diventa-una-presenza-quotidiana-447003>
  -  Politica Cantonali 2027, i Verdi lanciano la sfida alla maggioranza <https://www.cdt.ch/news/ticino/cantonali-2027-i-verdi-lanciano-la-sfida-alla-maggioranza-447052>
  -  Lugano Le Finanze al PLR? «Merita una riflessione» <https://www.cdt.ch/news/ticino/le-finanze-al-plr-merita-una-riflessione-447001>
  -  Il caso Aspettando Bellinzona <https://www.cdt.ch/news/ticino/aspettando-bellinzona-446995>
  -  Mendrisiotto Quando la cura dei figli diventa un servizio per tutti <https://www.cdt.ch/news/ticino/quando-la-cura-dei-figli-diventa-un-servizio-per-tutti-446994>
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 64 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-12 Hackerangriffe in Serie: KI-Agenten greifen schneller und gleichzeitig an <https://www.20min.ch/story/wachsende-bedrohung-diese-hackerangriffe-haben-die-schweiz-2026-getroffen-103680965>
  - 2026-12-12 Explosion in Serbien: Verteidigungsminister schliesst Sabotage nicht aus <https://www.20min.ch/story/explosion-in-serbien-sabotage-nicht-ausgeschlossen-was-wir-wissen-und-was-nicht-103683892>
  - 2026-12-13 Geburtstags-Zwillinge: Mit welchen Stars teilst du deinen Geburtstag? <https://www.20min.ch/story/geburtstags-zwillinge-mit-welchen-stars-teilst-du-deinen-geburtstag-finde-es-heraus-103683396>
  - 2026-12-13 Trickdiebstahl in Herisau: Diebe erbeuten Gold, Schmuck und Uhren beim Juwelier <https://www.20min.ch/story/trickdiebstahl-in-herisau-diebe-erbeuten-gold-schmuck-und-uhren-beim-juwelier-103681468>
  - 2026-12-13 Notkaiserschnitt: Geraldine (31) hat die Geburt ihrer Tochter verpasst <https://www.20min.ch/story/notkaiserschnitt-geraldine-31-hat-die-geburt-ihrer-eigenen-tochter-verpasst-103683408>
  - … 59 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 50 h, bridge, rel A]
url https://www.ots.at/ · recipe `extract https://www.ots.at/presseaussendung/OTS_20260930_OTS0034/wien-datensicherheit-hat-hohen-stellenwert-sicherheitsluecke-umgehend-geschlossen`
notes … newest releases (about 3 h), so a 168 h lookback sweep is impossible through it. | 2026-11-03 (S2): the feed holds only about 3 h of releases, so a 145 h lookback is impossible, and the sampled content is party-political press releases; consider retiring. | 2026-11-25 intel fire (v4.25): the feed holds only hours to about 1.5 days, so a 146 to 168 h lookback cannot be swept; retirement candidate.

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 26 h, rss, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …ead directly from the container (feed 3 items dated 2026-11-18/19, extract trafilatura-direct on the newest article). The 2026-12-03 HTTP 400 was transient. | 2026-12-05 (2026-12-05T0355Z-intel) sweep and re-probe: the tunnel to verfassungsschutz.de closed mid-exchange 8 times; the intermittent in-container TLS drop recorded since 2026-10-31, a transport block that never demotes; no recipe change.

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

## latele-ch — La Télé (latele.ch) [standard/candidate, rotation, lookback 29 h, bridge, rel C]
url https://latele.ch/articles
notes …Added 2026-12-12T0356Z-intel: carries Keystone-ATS dispatches and the canton of Neuchâtel's own statements (Neuchâtel shutdown 2026-12-09 and follow-ups); article pages read with extract, some headline URLs do not resolve through news-resolve.

## parlament-ch-odata — Swiss Parliament web service (Curia Vista business items, OData) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://ws.parlament.ch/odata.svc/Business · recipe `url --direct https://ws.parlament.ch/odata.svc/Business?$filter=Language%20eq%20'DE'%20and%20substringof('Cyber',Title)&$orderby=SubmissionDate%20desc&$top=5&$format=json&$select=Title,SubmissionDate,BusinessShortNumber`
notes …oot answers the probe with nothing readable. | 2026-12-03 (platform review): one affair's status, status date and texts: url --direct "https://ws.parlament.ch/odata.svc/Business?$filter=ID%20eq%20<AffairId>%20and%20Language%20eq%20'DE'&$format=json" (from the demoted duplicate parlament-ch-curia-vista-odata, 2026-10-03T0404Z-intel). A $select clause on that query timed out, the plain filter works.

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press is in `slice.S4.md` § Home-country press sweep: read it for public-body, authority and policy stories before your own `news-search`, and claim a story before you drill it.

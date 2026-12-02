# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (`news-search` in DE/FR/IT)? What changed in the obligations landscape per the standing policy watch in your brief (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 29 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 24 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-19

## enisa — ENISA [essential/active, essential, lookback 24 h, webfetch, rel A]
url https://www.enisa.europa.eu/news
notes …ecipe available. No in-window item recovered. | 2026-09-30 intel run: `extract` on /news now returns the featured-news block. | 2026-10-02 (2026-10-02T0404Z-intel): the /news listing is undated; per-item dates need `extract` on each article (frontmatter date), one fetch per item. | 2026-10-17 (2026-10-17T0256Z-intel): S2: extract returns the news listing, and extract of each item carries its date.

## heise-sec — heise Security [essential/active, essential, lookback 24 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 3 unseen in-window item(s), 3 triaged and dropped by an earlier fire
  - 2026-12-02 BSI: 60 Prozent der On-Premises-Exchange-Server in Deutschland unsicher <https://www.heise.de/news/BSI-60-Prozent-der-On-Premises-Exchange-Server-in-Deutschland-unsicher-11546209.html>
  - 2026-12-02 Nach Cyberangriff: Ausfälle und Abschaltungen bei Ionos <https://www.heise.de/news/Cyberangriff-auf-Ionos-Cloud-VPS-und-andere-Dienste-gestoert-11546123.html>
  - 2026-12-02 „USB2SHELL“: Manipulierter USB-Stick führt zu Root-Rechten in Linux <https://www.heise.de/news/USB2SHELL-Manipulierter-USB-Stick-fuehrt-zu-Root-Rechten-in-Linux-11545801.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 24 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 2 unseen in-window item(s), 3 triaged and dropped by an earlier fire
  - 2026-12-02 Upliift übernimmt Pfäffiker Bayo Solutions <https://www.inside-it.ch/upliift-uebernimmt-pfaeffiker-bayo-solutions-20261202>
  - 2026-12-02 Avaloq meldet Cybervorfall <https://www.inside-it.ch/avaloq-meldet-cybervorfall-20261202>
notes …NEXT_DATA__ JSON. | 2026-11-07 run 2026-11-07T0256Z-intel: article bodies come from `url --direct <article>` (full text in the embedded __NEXT_DATA__ JSON); `extract` cuts the body off at the paywall.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus
notes …im-fokus|aktuelle-vorfaelle>`, split on `class="card card--default card--clickable`; the card__title regex returns titles again (earlier note said they had vanished). | 2026-11-25 intel fire (v4.25): bacs.admin.ch "im-fokus" and the card-split recipe (`url --direct` plus tag-stripping; slugs /de/26-<topic>-de and /de/26wNN-de) remain valid; the BACS AI-agent publication of 2026-11-24 came from it.

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle
notes …re no longer in class="card__title" on the listing; take hrefs and dates from `url --direct`, then `extract` each href for title and body. | 2026-11-15: recipe confirmed: `url --direct https://www.bacs.admin.ch/de/<medienmitteilungen|im-fokus|aktuelle-vorfaelle>`, split on `class="card card--default card--clickable`; the card__title regex returns titles again (earlier note said they had vanished).

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen
notes …e>`, split on `class="card card--default card--clickable`; the card__title regex returns titles again (earlier note said they had vanished). | 2026-11-23 run (2026-11-23T0355Z-intel): BACS listing recipe confirmed by S2: `url --direct https://www.bacs.admin.ch/de/<medienmitteilungen|im-fokus|aktuelle-vorfaelle>`, split on the card class, date in meta-info__item; newest Medienmitteilung 2026-11-05.

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 24 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 2 unseen in-window item(s), 7 triaged and dropped by an earlier fire
  - 2026-12-02 Risolte vulnerabilità in prodotti ABB <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-abb>
  - 2026-12-02 Risolte vulnerabilità in Mirth Connect <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-mirth-connect>
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 24 h, webfetch, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 8 unseen in-window item(s), 1 already cited, 11 triaged and dropped by an earlier fire
  - 2026-12-02 Das sind die Pläne der Schweizer CIOs für 2027 <https://www.netzwoche.ch/news/2026-12-02/das-sind-die-plaene-der-schweizer-cios-fuer-2027>
  - 2026-12-02 Ängstliche KI-Agenten machen ein Büro auf <https://www.netzwoche.ch/netzwitzig/2026-12-02/aengstliche-ki-agenten-machen-ein-buero-auf>
  - 2026-12-02 Die Top-App-Dienstleister der ver­gangenen 5 Jahre nach Kategorien <https://www.netzwoche.ch/news/2026-12-02/die-top-app-dienstleister-der-ver-gangenen-5-jahre-nach-kategorien>
  - 2026-12-02 Martin Stucki, Chief Digital Officer, Loeb <https://www.netzwoche.ch/interviews/2026-12-02/martin-stucki-chief-digital-officer-loeb>
  - 2026-12-02 Die KI glänzt, die Cloud schwitzt <https://www.netzwoche.ch/meinungen/2026-12-02/die-ki-glaenzt-die-cloud-schwitzt>
  - 2026-12-02 Zwischen ­Investitionsoffensive und pragmatischer Skalierung <https://www.netzwoche.ch/news/2026-12-02/zwischen-investitionsoffensive-und-pragmatischer-skalierung>
  - 2026-12-02 The new kid on the block <https://www.netzwoche.ch/meinungen/2026-12-02/the-new-kid-on-the-block>
  - 2026-12-02 Die Pilotenflotte <https://www.netzwoche.ch/meinungen/2026-12-02/die-pilotenflotte>
notes …/www.netzwoche.ch/tags/cyberangriff` lists the newest Swiss cyber items (/news/<date>/<slug> hrefs) without a feed and `extract <article>` reads the body; WebFetch is no longer needed for the listing.

## nl-times — NL Times [standard/active, new, lookback 24 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: undated, 8 unseen in-window item(s)
  -  Reservation system used by many Dutch restaurants hacked; Customers scammed on WhatsApp <https://nltimes.nl/2026/12/02/reservation-system-used-many-dutch-restaurants-hacked-customers-scammed-whatsapp>
  -  Suspect briefly arrested over “direct involvement” in railroad sabotage on Prinsjesdag <https://nltimes.nl/2026/12/02/suspect-briefly-arrested-direct-involvement-railroad-sabotage-prinsjesdag>
  -  Cop sentenced to community service for using excessive force at anniversary party <https://nltimes.nl/2026/12/02/cop-sentenced-community-service-using-excessive-force-anniversary-party>
  -  Oefelt dentist losing patients in droves after hosting neo-Nazi cage fight <https://nltimes.nl/2026/12/02/oefelt-dentist-losing-patients-droves-hosting-neo-nazi-cage-fight>
  -  Municipalities making victims of domestic violence jump through hoops for social housing <https://nltimes.nl/2026/12/02/municipalities-making-victims-domestic-violence-jump-hoops-social-housing>
  -  Apeldoorn man accused of extorting €50,000 by slut-shaming students seeking housing <https://nltimes.nl/2026/12/02/apeldoorn-man-accused-extorting-eur50000-slut-shaming-students-seeking-housing>
  -  Dutch treasury getting €106 million from mega fine Google paid to EU <https://nltimes.nl/2026/12/02/dutch-treasury-getting-eur106-million-mega-fine-google-paid-eu>
  -  School allowed to expel child, 14, over mother’s misbehavior: appeals court <https://nltimes.nl/2026/12/02/school-allowed-expel-child-14-mothers-misbehavior-appeals-court>
notes …s -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## cybercrimepolice-ch — cybercrimepolice.ch (Swiss cantonal police warning platform) [standard/candidate, new, lookback 107 h, rss, rel A]
url https://www.cybercrimepolice.ch/de/ · feed https://cybercrimepolice.ch/de/rss-feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Gefälschte Hostpoint-Umfrage führt zu Kreditkarten-Phishing <https://cybercrimepolice.ch/de/faelle/gefaelschte-hostpoint-umfrage-fuehrt-zu-kreditkarten-phishing>
notes …e/rss-feed 12` gives exact pubDates and `extract https://cybercrimepolice.ch/de/faelle` a dated listing; it carried the first police statement on the PK Softech incident, used in the 2026-10-09 entry.

## europol-newsroom — Europol newsroom [standard/active, new, lookback 24 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 8 unseen in-window item(s)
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
probe: new, 1 unseen in-window item(s), 3 triaged and dropped by an earlier fire
  - 2026-12-02 Mittels KI-Analyse: 5.000 potenzielle Schwachstellen in der Fritzbox entdeckt <https://www.golem.de/news/mittels-ki-analyse-5-000-potenzielle-schwachstellen-in-der-fritzbox-entdeckt-2612-215912.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 24 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 16 unseen in-window item(s), 9 triaged and dropped by an earlier fire
  - 2026-12-02 Abfahrt in Beaver Creek – Sandro Manser: Der Schweizer Meister vor der Weltcup-Premiere <https://www.srf.ch/sport/ski-alpin/weltcup-maenner/abfahrt-in-beaver-creek-sandro-manser-der-schweizer-meister-vor-der-weltcup-premiere>
  - 2026-12-02 Grippewelle – Corona-Welle übertrifft den Höchststand der vergangenen Saison <https://www.srf.ch/news/schweiz/grippewelle-corona-welle-uebertrifft-den-hoechststand-der-vergangenen-saison>
  - 2026-12-02 Kulturnews in Kurzform – Rassismus-Debatte: «John Wayne Airport» wird umbenannt <https://www.srf.ch/kultur/gesellschaft-religion/kulturnews-in-kurzform-rassismus-debatte-john-wayne-airport-wird-umbenannt>
  - 2026-12-02 Teuerung 2026 – Inflation geht im November leicht auf 1.4 Prozent zurück <https://www.srf.ch/news/schweiz/teuerung-2026-inflation-geht-im-november-leicht-auf-1-4-prozent-zurueck>
  - 2026-12-02 Druck auf Justizministerium – US-Repräsentantenhaus fordert Freigabe aller Epstein-Akten <https://www.srf.ch/news/international/druck-auf-justizministerium-us-repraesentantenhaus-fordert-freigabe-aller-epstein-akten>
  - 2026-12-02 Kurzbahn-WM in Peking: 2. Tag – Ponti schwimmt zu Bronze – Viquerat im Halbfinal draussen <https://www.srf.ch/sport/mehr-sport/schwimmen/kurzbahn-wm-in-peking-2-tag-ponti-schwimmt-zu-bronze-viquerat-im-halbfinal-draussen>
  - 2026-12-02 Risikomonitor der Finma – Wirtschaft im Aufwind – doch Finma warnt vor neuen Risiken <https://www.srf.ch/news/schweiz/risikomonitor-der-finma-wirtschaft-im-aufwind-doch-finma-warnt-vor-neuen-risiken>
  - 2026-12-02 Olympische Winterspiele 2038 – 90 Jahre nach St. Moritz rückt Olympia in der Schweiz näher <https://www.srf.ch/news/schweiz/olympische-winterspiele-2038-90-jahre-nach-st-moritz-rueckt-olympia-in-der-schweiz-naeher>
  - 2026-12-02 Inserate-Plattformen – Überzogene Inkasso-Gebühren: Wie Letterdata Druck macht <https://www.srf.ch/sendungen/kassensturz-espresso/kassensturz/inserate-plattformen-ueberzogene-inkasso-gebuehren-wie-letterdata-druck-macht>
  - 2026-12-02 Unterwanderung durch Junge Tat – Weitere Ausschlüsse aus Junger SVP Luzern – Polizei mit Einsatz <https://www.srf.ch/news/schweiz/unterwanderung-durch-junge-tat-weitere-ausschluesse-aus-junger-svp-luzern-polizei-mit-einsatz>
  - 2026-12-02 Tod der Börsenlegende – Buffett gilt als Ausnahme-Investor – hat er auch Fehler gemacht? <https://www.srf.ch/news/international/tod-der-boersenlegende-buffett-gilt-als-ausnahme-investor-hat-er-auch-fehler-gemacht>
  - 2026-12-02 Mit drei Debütanten – Cadieux gibt 26-köpfiges Kader für Heimturnier bekannt <https://www.srf.ch/sport/eishockey/nationalmannschaft/mit-drei-debuetanten-cadieux-gibt-26-koepfiges-kader-fuer-heimturnier-bekannt>
  - … 4 more in work/<run-id>/probe.json
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 24 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 1 unseen in-window item(s), 10 triaged and dropped by an earlier fire
  - 2026-12-02 USB2Shell (CVE-2026-98232) : une clé USB piégée suffit pour devenir root sur Linux <https://www.it-connect.fr/usb2shell-cve-2026-98232-faille-noyau-linux-usb-root/>
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 24 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 1 unseen in-window item(s), 7 triaged and dropped by an earlier fire
  - 2026-12-02 Co-propriétaire du bar Le Constellation, Jessica Moretti est à nouveau entendue par la justice à Sion <https://www.rts.ch/info/regions/valais/2026/article/drame-de-crans-montana-jessica-moretti-entendue-a-sion-29435145.html?rts_source=rss_t>
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 13 unseen in-window item(s), 12 triaged and dropped by an earlier fire
  - 2026-12-02 Gianni Versace: Was vom Designer der Superstars bleibt <https://www.tagesschau.de/kultur/modeschoepfer-gianni-versace-80-100.html>
  - 2026-12-02 Marktbericht: Ölpreise legen wieder zu <https://www.tagesschau.de/wirtschaft/finanzen/oelpreise-boerse-marktbericht-100.html>
  - 2026-12-02 NATO-Außenminister zeigen zu Gipfelbeginn Geschlossenheit <https://www.tagesschau.de/ausland/europa/nato-aussenminister-106.html>
  - 2026-12-02 Deutsche Bahn will mehr Geld in Sicherheit investieren <https://www.tagesschau.de/wirtschaft/unternehmen/bahn-sicherheit-investition-100.html>
  - 2026-12-02 Wie Deutschlands Schulden andere Eurostaaten belasten <https://www.tagesschau.de/wirtschaft/konjunktur/staatsschulden-deutschland-europa-zinsen-100.html>
  - 2026-12-02 Innenminister wollen leichtere Abschiebung Obdachloser <https://www.tagesschau.de/inland/innenpolitik/innenministerkonferenz-abschiebung-auslaendischer-obdachloser-100.html>
  - 2026-12-02 Kabinett bringt verschärften Spritpreisdeckel auf den Weg <https://www.tagesschau.de/inland/innenpolitik/beschluss-spritpreisdeckel-100.html>
  - 2026-12-02 USA: Heftiges Unwetter zieht über Süden Kaliforniens <https://www.tagesschau.de/ausland/amerika/kalifornien-sturm-100.html>
  - 2026-12-02 Krieg in der Ukraine: Künstliche Befruchtung mit Spermien Gefallener <https://www.tagesschau.de/ausland/europa/ukraine-gefallene-kuenstliche-befruchtung-100.html>
  - 2026-12-02 Trauer um Börsenlegende: US-Investor Warren Buffett ist tot <https://www.tagesschau.de/wirtschaft/warren-buffett-tot-100.html>
  - 2026-12-02 So nutzen Kriminelle das Untergrund-Finanzsystem Hawala <https://www.tagesschau.de/investigativ/mdr/hawala-geldwaesche-100.html>
  - 2026-12-01 Kleine Händler brauchen in der EU keine Müll-Bevollmächtigten mehr <https://www.tagesschau.de/wirtschaft/eu-gesetz-verpackungen-abgeschafft-100.html>
  - … 1 more in work/<run-id>/probe.json
notes …uns. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 13 unseen in-window item(s), 12 triaged and dropped by an earlier fire
  - 2026-12-02 3 mannen dood aangetroffen in woning in Vorst, doodsoorzaak nog onbekend <https://vrtnws.be/p.5wa9DBZGN>
  - 2026-12-02 Tervuren schakelt Natuurinvest in tegen overlast van everzwijnen: "Tuinen worden regelmatig omgewoeld" <https://vrtnws.be/p.6Kpwp0PlQ>
  - 2026-12-02 Oosterzele schrapt nieuwe turnhal door stijgende kosten en dalende subsidies van Vlaanderen <https://vrtnws.be/p.kQOaRVnnA>
  - 2026-12-02 Machinefabriek Gilbos in Herdersem ontslaat morgen eerste werknemers <https://vrtnws.be/p.5wa9Z3VG8>
  - 2026-12-02 Bloementapijt Grote Markt Brussel erkend als UNESCO-erfgoed <https://vrtnws.be/p.QAbGWEw09>
  - 2026-12-02 Wie neemt de grijpstok over van Mia (92), 'de lieve dame' die Achel proper houdt? <https://vrtnws.be/p.5wa93mwJw>
  - 2026-12-02 Gaslek in centrum Oostende: geen verkeer mogelijk <https://vrtnws.be/p.oLqamWpo6>
  - 2026-12-02 Ezels Mia (22) en Isidoor (20) overleden, 2 andere ezels ziek: Kuurne vraagt om dieren niet meer te voederen <https://vrtnws.be/p.ew4aXwDGM>
  - 2026-12-02 Schiet NAVO straks Russische raketten boven Oekraïne neer? Ministers verdeeld over nieuw voorstel <https://vrtnws.be/p.VLNGNBEPB>
  - 2026-12-02 Loodwaarden bij kinderen rond Umicore in Hoboken opnieuw licht gestegen: "Niet verontrustend" <https://vrtnws.be/p.LNWGWN09M>
  - 2026-12-02 Smelterij van zinkfabriek Nyrstar in Pelt stilgelegd door tekort aan zink: impact op 30 medewerkers onduidelijk <https://vrtnws.be/p.lOba363BX>
  - 2026-12-02 Brugge heft vanaf 2027 taks op cruisetoeristen om druk van massatoerisme te verlagen <https://vrtnws.be/p.oLqabGmeo>
  - … 1 more in work/<run-id>/probe.json
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 24 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss
probe: new, 8 unseen in-window item(s), 12 triaged and dropped by an earlier fire
  - 2026-12-02 Lauterbrunnental BE – Mutmassliche Sabotage an Basejump-Plätzen <https://polizeiticker.ch/artikel/lauterbrunnental-be-mutmassliche-sabotage-an-basejump-plaetzen-296721>
  - 2026-12-02 Villmergen AG – Alkoholisierter Lenker verursacht Unfall <https://polizeiticker.ch/artikel/villmergen-ag-alkoholisierter-lenker-verursacht-unfall-296719>
  - 2026-12-02 Hägendorf SO – 21-Jähriger prallt bei Unfall gegen Baumstrunk <https://polizeiticker.ch/artikel/haegendorf-so-21-jaehriger-prallt-bei-unfall-gegen-baumstrunk-296717>
  - 2026-12-02 Stäfa ZH – Mann beim Bahnhof angeschossen <https://polizeiticker.ch/artikel/staefa-zh-mann-beim-bahnhof-angeschossen-296715>
  - 2026-12-02 Amlikon TG – Autofahrer übersieht 14-jährige E-Bikerin <https://polizeiticker.ch/artikel/amlikon-tg-autofahrer-uebersieht-14-jaehrige-e-bikerin-296713>
  - 2026-12-02 A2 Knutwil LU – Hoher Sachschaden bei Unfall <https://polizeiticker.ch/artikel/a2-knutwil-lu-hoher-sachschaden-bei-unfall-296711>
  - 2026-12-02 Hagenbuch ZH – Hoher Schaden bei Brand eines Mehrfamilienhauses <https://polizeiticker.ch/artikel/hagenbuch-zh-hoher-schaden-bei-brand-eines-mehrfamilienhauses-296671>
  - 2026-12-02 Kanton Glarus – Führungsorganisationen trainieren Unwettereinsatz <https://polizeiticker.ch/artikel/kanton-glarus-fuehrungsorganisationen-trainieren-unwettereinsatz-296669>
notes …official text, reliability C. Added as a candidate. | 2026-11-20: relay of every canton's communiques, mostly non-cyber items, so content_scope general-news (readable, dated and current is the check).

## parlament-ch-odata — Swiss Parliament web service (Curia Vista business items, OData) [standard/candidate, rotation, lookback 131 h, bridge, rel A]
url https://ws.parlament.ch/odata.svc/Business · recipe `url --direct https://ws.parlament.ch/odata.svc/Business?$filter=Language%20eq%20'DE'%20and%20substringof('Cyber',Title)&$orderby=SubmissionDate%20desc&$top=5&$format=json&$select=Title,SubmissionDate,BusinessShortNumber`
notes …ble by SubmissionDate and title (for example Business?$filter=Language eq 'DE' and SubmissionDate ge datetime'2026-10-15T00:00:00'); it surfaced the SiK-N motions 26.4717 and 26.4709 on digital dependencies. | 2026-11-08 run 2026-11-08T0256Z-intel: health_cmd pins the cyber-filtered OData query (Title containing 'Cyber', newest first); the bare service root answers the probe with nothing readable.

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, rotation, lookback 131 h, bridge, rel B]
url https://www.rbb24.de/politik/
notes …lin Senate-department disclosures (EDR licences for 5 percent of devices, BSI warning history, Berlin-CERT responsibility chain) from the victims' own written answers; covers German state and municipal administration incidents. No RSS link surfaced on the article page; `extract <article URL>` reads articles in full, the politics listing needs drilling. Candidate: promote after 3 contributing runs.

## senthorus-ch — Senthorus SOC Research Blog [standard/candidate, rotation, lookback 131 h, webfetch, rel C]
url https://blog.senthorus.ch
notes …y audit: C — observed content is a weekly news roundup (aggregation), not the original CH-relevant research the candidacy cited; keep candidate. Use blog.senthorus.ch host for drills (summariser rewrites to a non-resolving host). | 2026-10-06 (S2): WebFetch rewrites article hrefs to the non-resolving host senthorus.blog; `extract https://blog.senthorus.ch/posts/weekly_reviews/<DD_MM_YYYY>/` works.

## swisspost-cybersecurity — Swiss Post Cybersecurity (swisspost-cybersecurity.ch) [standard/candidate, rotation, lookback 131 h, webfetch, rel C]
url https://www.swisspost-cybersecurity.ch/news
notes … — promote to active after 3 runs with content contribution. | 2026-07-05 admiralty audit: C (MEDIUM->C) — mostly promotional vendor news with occasional first-hand CH threat reporting. Keep candidate: unproven, niche, single contribution. | 2026-10-15 (S2): dated feed at https://www.swisspost-cybersecurity.ch/news/rss.xml; the content is marketing only. Retire if it stays empty of threat content.

## us-treasury-ofac — US Treasury OFAC — Recent Actions [standard/active, rotation, lookback 131 h, bridge, rel A]
url https://ofac.treasury.gov/recent-actions
notes …N paginates). The health check's 'irrelevant' flag is a vocabulary false positive on a whole-of-sanctions listing (content_scope general-news). For cyber-only discovery use the site filter https://ofac.treasury.gov/recent-actions?search_api_fulltext=cyber&ra_year=<YYYY> (2026 so far: Feb 24, Mar 13, Apr 23, Jul 13, Aug 24), then drill /recent-actions/YYYYMMDD with extract. (2026-09-29T2134Z-audit)

## withsecure-labs — WithSecure Labs [standard/active, rotation, lookback 131 h, bridge, rel B]
url https://www.withsecure.com/en/wp-json/wp/v2/lab_item?per_page=15&orderby=date&order=desc&_fields=date,modified,link,title
notes … https://www.withsecure.com/en/wp-json/wp/v2/lab_item?per_page=15&orderby=date&order=desc&_fields=date,modified,link,title (advertised via the page head api.w.org link; `date` = true publication date, `link` = article URL), then extract <link> for the body. Low cadence: 12 items in 14 months (2026: Jan 22, Mar 12, Mar 25, Apr 15, May 28 x2, Aug 27); max_staleness_days 120. (2026-09-29T2134Z-audit)

## cert-eu-blog — CERT-EU blog (AI agent security experiments) [standard/active, rotation, lookback 107 h, bridge, rel A]
url https://cert.europa.eu/blog
notes …search on a blog outside the security-advisories feed the cert-eu record covers; the 2026-10-30 AI agent harness experiment is an Admiralty A primary. `extract` reads a post directly; the listing page was not verified. Promote to active after 3 contributing runs. | 2026-11-05 (promotion): cited by published entries from 10 distinct runs (digest sources.promotion_due), promoted candidate to active.

## cert-lv — CERT.LV (Latvia national CERT) [standard/active, rotation, lookback 107 h, bridge, rel A]
url https://cert.lv/lv/zinas
notes …ncidenti is a static explanatory page; the dated news stream is /lv/zinas, which `extract` reads (re-verified by the main agent). | 2026-10-25 (2026-10-25T1308Z-audit): G2 re-sweep: `feed https://cert.lv/lv/feed/rss/zinas 20` works; the /lv/zinas page is navigation only. | 2026-11-09 intel run: the feed `https://cert.lv/lv/feed/rss/zinas` plus `extract <URL>` reads Latvian advisories cleanly (S2).

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 107 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …d 2026-10-29: 224 items, newest 2026-10-28, none cyber-relevant in the window. Candidate: promote to active after 3 contributing runs. | 2026-11-07 run 2026-11-07T0256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it).

## edoeb-ch-press — EDOEB / FDPIC (Swiss Federal Data Protection and Information Commissioner), press releases [standard/candidate, rotation, lookback 107 h, bridge, rel A]
url https://www.edoeb.admin.ch/de/medienmitteilungen
notes …6, 61 d). The regulator is not dark: the listing is a stale cache even through `url --direct`, while its real releases (e.g. the 2026-10-22 PK Softech release) exist; the sitemap recipe above finds them. max_staleness_days set to 120 for a regulator that releases a few items per quarter; the admin.ch news listing (edoeb.admin.ch/de/newnsb) carries all Confederation items and is not EDOEB-specific.

# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (`news-search` in DE/FR/IT)? What changed in the obligations landscape per the standing policy watch in your brief (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 28 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 24 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-19

## enisa — ENISA [essential/active, essential, lookback 24 h, webfetch, rel A]
url https://www.enisa.europa.eu/news
notes …ecipe available. No in-window item recovered. | 2026-09-30 intel run: `extract` on /news now returns the featured-news block. | 2026-10-02 (2026-10-02T0404Z-intel): the /news listing is undated; per-item dates need `extract` on each article (frontmatter date), one fetch per item. | 2026-10-17 (2026-10-17T0256Z-intel): S2: extract returns the news listing, and extract of each item carries its date.

## heise-sec — heise Security [essential/active, essential, lookback 24 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: quiet, 0 unseen in-window item(s), 5 triaged and dropped by an earlier fire — 5 in-window item(s), all already cited or triaged by an earlier fire

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 24 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 2 unseen in-window item(s), 4 triaged and dropped by an earlier fire
  - 2026-12-02 St. Gallen ist zufrieden mit neuem E-Tax <https://www.inside-it.ch/st-gallen-ist-zufrieden-mit-neuem-e-tax-20261202>
  - 2026-12-02 Bundesrat verteidigt Open-Source-Programm <https://www.inside-it.ch/bundesrat-verteidigt-open-source-programm-20261202>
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
probe: new, 1 unseen in-window item(s), 9 triaged and dropped by an earlier fire
  - 2026-12-02 Risolte vulnerabilità in Kotlin <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-kotlin>
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 24 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 1 unseen in-window item(s), 4 triaged and dropped by an earlier fire
  - 2026-12-02 Anthropic remet en question le chiffrement post-quantique <https://dcod.ch/2026/12/02/anthropic-chiffrement-post-quantique/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 24 h, webfetch, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 1 unseen in-window item(s), 1 already cited, 18 triaged and dropped by an earlier fire
  - 2026-12-02 Finma rechnet mit steigenden Cyberrisiken für den Finanzsektor <https://www.netzwoche.ch/news/2026-12-02/finma-rechnet-mit-steigenden-cyberrisiken-fuer-den-finanzsektor>
notes …/www.netzwoche.ch/tags/cyberangriff` lists the newest Swiss cyber items (/news/<date>/<slug> hrefs) without a feed and `extract <article>` reads the body; WebFetch is no longer needed for the listing.

## nl-times — NL Times [standard/active, new, lookback 24 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: undated, 8 unseen in-window item(s)
  -  NS begins cancelling trips due to dirty trains as cleaners’ strike drags on <https://nltimes.nl/2026/12/02/ns-begins-cancelling-trips-due-dirty-trains-cleaners-strike-drags>
  -  Prosecutors recommend 8.5 years in prison for former footballer Quincy Promes <https://nltimes.nl/2026/12/02/prosecutors-recommend-85-years-prison-former-footballer-quincy-promes>
  -  Reservation system used by many Dutch restaurants hacked; Customers scammed on WhatsApp <https://nltimes.nl/2026/12/02/reservation-system-used-many-dutch-restaurants-hacked-customers-scammed-whatsapp>
  -  Suspect briefly arrested over “direct involvement” in railroad sabotage on Prinsjesdag <https://nltimes.nl/2026/12/02/suspect-briefly-arrested-direct-involvement-railroad-sabotage-prinsjesdag>
  -  Cop sentenced to community service for using excessive force at anniversary party <https://nltimes.nl/2026/12/02/cop-sentenced-community-service-using-excessive-force-anniversary-party>
  -  Oefelt dentist losing patients in droves after hosting neo-Nazi cage fight <https://nltimes.nl/2026/12/02/oefelt-dentist-losing-patients-droves-hosting-neo-nazi-cage-fight>
  -  Municipalities making victims of domestic violence jump through hoops for social housing <https://nltimes.nl/2026/12/02/municipalities-making-victims-domestic-violence-jump-hoops-social-housing>
  -  Apeldoorn man accused of extorting €50,000 by slut-shaming students seeking housing <https://nltimes.nl/2026/12/02/apeldoorn-man-accused-extorting-eur50000-slut-shaming-students-seeking-housing>
notes …s -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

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

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 24 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: new, 3 unseen in-window item(s), 5 triaged and dropped by an earlier fire
  - 2026-12-02 OpenAI contre-attaque et accuse Apple de vol de secrets commerciaux (update) <https://www.ictjournal.ch/news/2026-12-02/openai-contre-attaque-et-accuse-apple-de-vol-de-secrets-commerciaux-update>
  - 2026-12-02 AWS dévoile une alternative à Microsoft 365 et Google Workspace optimisée pour l’IA <https://www.ictjournal.ch/news/2026-12-02/aws-devoile-une-alternative-a-microsoft-365-et-google-workspace-optimisee-pour-lia>
  - 2026-12-02 Core.Link: le MPC retient LogObject pour remplacer JURIS (update) <https://www.ictjournal.ch/news/2026-12-02/corelink-le-mpc-retient-logobject-pour-remplacer-juris-update>
notes …. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 24 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 5 unseen in-window item(s), 20 triaged and dropped by an earlier fire
  - 2026-12-02 SVP-Ticket im Sympathiecheck – Was Kollegen über Aeschi und Graber sagen <https://www.srf.ch/news/schweiz/svp-ticket-im-sympathiecheck-was-kollegen-ueber-aeschi-und-graber-sagen>
  - 2026-12-02 Kampf gegen Ebola-Epidemie – In Kongo-Kinshasa wird ein neuer Impfstoff getestet <https://www.srf.ch/wissen/gesundheit/kampf-gegen-ebola-epidemie-in-kongo-kinshasa-wird-ein-neuer-impfstoff-getestet>
  - 2026-12-02 Anhörung in Sitten VS – Bar-Besitzerin Jessica Moretti sagt erneut alleine aus <https://www.srf.ch/news/schweiz/anhoerung-in-sitten-vs-bar-besitzerin-jessica-moretti-sagt-erneut-alleine-aus>
  - 2026-12-02 Krieg im Nahen Osten – Unwetter zerstört Tausende Zelte im Gazastreifen <https://www.srf.ch/news/international/nahost/krieg-im-nahen-osten-unwetter-zerstoert-tausende-zelte-im-gazastreifen>
  - 2026-12-02 Regulierung von KI-Anwendungen – KI an Schulen gesperrt: Los Angeles legt sich mit Google an <https://www.srf.ch/news/dialog/regulierung-von-ki-anwendungen-ki-an-schulen-gesperrt-los-angeles-legt-sich-mit-google-an>
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 24 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 2 unseen in-window item(s), 8 triaged and dropped by an earlier fire
  - 2026-12-02 Une momie découverte sur un glacier en Suisse centrale intrigue la police <https://www.rts.ch/info/regions/autres-cantons/2026/article/uri-une-momie-decouverte-sur-un-glacier-intrigue-la-police-29433969.html?rts_source=rss_t>
  - 2026-12-02 L'agression violente d'un élève à la Tour-de-Trême crée l'émoi dans le canton de Fribourg <https://www.rts.ch/info/regions/fribourg/2026/article/tour-de-treme-l-agression-d-un-eleve-au-co-suscite-l-emoi-29435090.html?rts_source=rss_t>
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 4 unseen in-window item(s), 21 triaged and dropped by an earlier fire
  - 2026-12-02 Berechnung von Wirtschaftsforschern: Spritpreisdeckel sorgt kaum für Entlastung <https://www.tagesschau.de/inland/innenpolitik/spritpreisdeckel-entlastung-100.html>
  - 2026-12-02 Paket-Boom: DHL sortiert so viele Pakete am Tag wie noch nie <https://www.tagesschau.de/wirtschaft/verbraucher/dhl-pakete-rekord-100.html>
  - 2026-12-02 Streichen die Taliban wirklich die Namen von Frauen? <https://www.tagesschau.de/ausland/asien/afghanistan-frauen-namen-100.html>
  - 2026-12-02 Widerstand gegen intransparentes KI-Rechenzentrum regt sich <https://www.tagesschau.de/inland/gesellschaft/widerstand-gegen-ki-rechenzentrum-100.html>
notes …uns. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 20 unseen in-window item(s), 5 triaged and dropped by an earlier fire
  - 2026-12-02 Gemeente Mol verwijdert per ongeluk persoonlijke aandenkens tijdens schoonmaak van begraafplaatsen <https://vrtnws.be/p.8epaDX96p>
  - 2026-12-02 Oudenaarde schuift realisatie van sportpark Rodelos door naar 2030, door duurdere bouwkosten en minder subsidies <https://vrtnws.be/p.nwvaE4KPb>
  - 2026-12-02 Technische storing treft mailboxen klanten Proximus <https://vrtnws.be/p.qENaVxqdW>
  - 2026-12-02 Ernstige tekortkomingen in het tuchtbeleid bij middelbare school Don Bosco in Genk: crisisteam aangesteld <https://vrtnws.be/p.BlY9kP4eG>
  - 2026-12-02 Aarschot zoekt nieuwe uitbater voor horecazaak in Park Schoonhoven: "Dit is een unieke locatie" <https://vrtnws.be/p.E1d9JBjAp>
  - 2026-12-02 IN KAART - Vlaanderen kiest 8 gebieden voor mogelijke kleine kernreactoren <https://vrtnws.be/p.y31aVON7O>
  - 2026-12-02 Zwemclub zag leden al afhaken en krijgt "nieuwe mokerslag" nu Oostkamp plannen voor zwembad schrapt <https://vrtnws.be/p.11pa9BGea>
  - 2026-12-02 Zijn kinderen kwetsbaarder voor een CO-vergiftiging? En wat zijn de gevolgen? <https://vrtnws.be/p.qENaXJAGW>
  - 2026-12-02 Horst schrapt alle geplande clubnights: "Geen akkoord gevonden met stad Vilvoorde en politie" <https://vrtnws.be/p.qENaGaOq4>
  - 2026-12-02 Inspanning van 10 miljard euro kan volstaan om begroting weer binnen Europese krijtlijnen te krijgen <https://vrtnws.be/p.0YpK9YEmx>
  - 2026-12-02 Snel, wendbaar en vooral goedkoop: dit is de Banderol, de raket waarmee Rusland luchtafweer van Oekraïne kraakt <https://vrtnws.be/p.y31a1J5e1>
  - 2026-12-02 Elke dag met de fiets naar de werf: Hans volgt bouw van de nieuwe Maasbrug op de voet met foto's en filmpjes <https://vrtnws.be/p.VLNGbYRoY>
  - … 8 more in work/<run-id>/probe.json
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 24 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss
probe: new, 6 unseen in-window item(s), 14 triaged and dropped by an earlier fire
  - 2026-12-02 Genf – Mann greift Autofahrerin an und raubt ihr Fahrzeug <https://polizeiticker.ch/artikel/genf-mann-greift-autofahrerin-an-und-raubt-ihr-fahrzeug-296741>
  - 2026-12-02 Lauterbrunnen BE – Tödlicher Basejump-Unfall <https://polizeiticker.ch/artikel/lauterbrunnen-be-toedlicher-basejump-unfall-296735>
  - 2026-12-02 Olten SO – Polizei nimmt zwei mutmassliche Autoaufbrecher fest <https://polizeiticker.ch/artikel/olten-so-polizei-nimmt-zwei-mutmassliche-autoaufbrecher-fest-296733>
  - 2026-12-02 Kreuzlingen TG – Fassadenisolation gerät bei Bauarbeiten in Brand <https://polizeiticker.ch/artikel/kreuzlingen-tg-fassadenisolation-geraet-bei-bauarbeiten-in-brand-296731>
  - 2026-12-02 EU Most Wanted – Zwei gesuchte Sexualstraftäter gefasst <https://polizeiticker.ch/artikel/eu-most-wanted-zwei-gesuchte-sexualstraftaeter-gefasst-296727>
  - 2026-12-02 Tessin – Mutmasslicher Tankstellenräuber ausgeliefert <https://polizeiticker.ch/artikel/tessin-mutmasslicher-tankstellenraeuber-ausgeliefert-296723>
notes …official text, reliability C. Added as a candidate. | 2026-11-20: relay of every canton's communiques, mostly non-cyber items, so content_scope general-news (readable, dated and current is the check).

## parlament-ch-curia-vista-odata — Swiss Parliament web services (Curia Vista OData) [standard/candidate, rotation, lookback 109 h, bridge, rel A]
url https://ws.parlament.ch/odata.svc/Business?$top=1&$format=json · recipe `url --direct https://ws.parlament.ch/odata.svc/Business?$filter=ID%20eq%2020244393%20and%20Language%20eq%20'DE'&$format=json`
notes …ata V2 `Modified gt datetime'...'` filter (Business entity, $orderby=Modified desc) is a better since-last-sweep probe than the BusinessStatusDate filter. | 2026-11-09 intel run: `url --direct` with `$filter=Modified gt datetime'...' and Language eq 'DE'` and `$top=100` works; the JSON is `{"d":[...]}` (a list, not `d.results`), and without the Language filter every row comes back four times (S2).

## vaud-soc-cyber-threat-review — Etat de Vaud, Centre operationnel de securite (SOC): Revue des cybermenaces [standard/candidate, rotation, lookback 109 h, bridge, rel B]
url https://www.vd.ch/actualites/actualite/news/26621-revue-des-cybermenaces-aout-2026
notes …S2): Recipe improvement: `extract https://www.vd.ch/cybersecurite` (trafilatura-direct, no reader) lists the canton's cyber items newest first (26733 CYBER26 exercise 2026-10-28, 26720 PHP, 26703 Ivanti, 26702 September review); the record's August-edition URL is a single news page. | 2026-11-09 intel run: `extract https://www.vd.ch/cybersecurite` lists items newest first (newest then 26768) (S2).

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 85 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `--max-chars 100000 url --direct https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
notes …| 2026-12-02 (platform review): the listing page is a client-rendered search app (its earlier relevant health verdict came from script code), so the health check now reads the export sitemap the recipe uses, newest first with lastmod stamps, and content_scope is general-news because most releases are not cyber items. Grep the release slugs for cyber, hacker, daten or angriff before extracting any.

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 85 h, webfetch, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: failed — rlopen error [Errno 104] Connection reset by peer>); jina=(reader proxy failed for https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldun
notes …d when the in-container transport resets. | 2026-11-30 (same fire, final): fetch_method webfetch (its reader is the agent-side WebFetch, which reads the feed when the container's connection resets); tools/source_health.py now counts a TCP reset on the direct transport as the same wall as a 403, so the check classes it webfetch-only, handled, and reads it normally when the direct transport answers.

## bsi-press — BSI (Bundesamt fuer Sicherheit in der Informationstechnik) Pressemitteilungen [standard/active, rotation, lookback 85 h, bridge, rel A]
url https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/pressemitteilungen_node.html
notes …2 re-confirmed the recipe: the listing HTML still carries no item hrefs and extract of the listing returns raw HTML; each /Presse2026/<yymmdd>_<slug>.html page reads cleanly with extract (verified on 261119_Lagebericht.html); items surface via heise-sec or WebSearch. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 85 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## sekoia — Sekoia.io blog [standard/active, rotation, lookback 85 h, webfetch, rel B]
url https://www.sekoia.com/blog
notes …0-07 (S2): a WebFetch listing gives dated posts. | 2026-10-23 (S2): recipe: `extract https://www.sekoia.com/blog` lists post titles without dates; `extract <post URL>` returns the date. | 2026-11-05 (S3): `url https://www.sekoia.com/blog` gives dated cards and `extract` reads posts, but `extract` drops embedded HTML tables (use `url --direct` for the raw HTML when a report carries a summary table)

## enisa-cnw — ENISA CSIRTs Network advisory collection (github.com/enisaeu/CNW) [standard/active, rotation, lookback 61 h, bridge, rel A]
url https://github.com/enisaeu/CNW/blob/main/advisories/2026/CNW-2026-05_retail-incidents.md · recipe `url --direct https://api.github.com/repos/enisaeu/CNW/commits?path=advisories/2026&per_page=3`
notes …of the GitHub blob page returns only about 1 kB. | 2026-11-29 intel fire (v4.25): health_cmd added: the dated commits API `url --direct 'https://api.github.com/repos/enisaeu/CNW/commits?path=advisories/2026&per_page=3'` reads with no credit (newest commit 2026-11-19, CNW-2026-06 Java4Shell), where `extract` of the blob page fell through to the empty jina reader pool and reported needs-content-fix.

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, rotation, lookback 61 h, webfetch, rel C]
url https://www.swisscybersecurity.net/
notes …bersecurity.net/` returns the home page with dated headlines and `url --direct` of it carries `/news/YYYY-MM-DD/<slug>` hrefs; `extract` of each article reads cleanly. This replaces the earlier no-feed note. | 2026-10-27 (S2): `url --direct` of the site or tag page returns server-rendered HTML whose article hrefs follow /news/YYYY-MM-DD/<slug>; list the newest by regex, then `extract` per article.

## vd-ch-press-releases — Etat de Vaud (communiqués de presse) [standard/candidate, rotation, lookback 61 h, bridge, rel A]
url https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud
notes …tes/communiques-de-presse-de-letat-de-vaud/detail/communique/<slug> hrefs, and `extract <detail URL>` returns the release with 'Publié le <date>'. No feed found. Candidate: promote after three contributing runs. | 2026-11-01: a cantonal press-release listing is legitimately mostly non-security, so content_scope is general-news (the health check found no security vocabulary on the landing teasers).

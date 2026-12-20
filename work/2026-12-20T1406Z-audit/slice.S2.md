# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, as your slice's authority and regional press records report them? The planner's home-country press sweep closing `slice.S4.md` is S4's alone (v4.146: on 2026-12-19 both agents drilled the same three stories from it): leave its headlines to S4, use `news-search` in DE/FR/IT only for a named lead or a term your own records raise, and claim a story before you drill it. What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 33 records (window 168 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 168 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 168 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items enisa` lists them) — 1 in-window item(s), all already cited or triaged by an earlier fire (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 168 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 2 unseen in-window item(s), 18 triaged and dropped by an earlier fire (`--items heise-sec` lists them)
  - 2026-12-20 Hugendubel und ebook.de erneut von Cyberangriff betroffen <https://www.heise.de/news/Hugendubel-und-ebook-de-erneut-von-Cyberangriff-betroffen-11567198.html>
  - 2026-12-20 Buchungsplattform Trivago Deals: Offenbar Datenleck <https://www.heise.de/news/Buchungsplattform-Trivago-Deals-Offenbar-Datenleck-11567124.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 168 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 10 unseen in-window item(s), 1 already cited, 9 triaged and dropped by an earlier fire (`--items inside-it-ch` lists them) · the feed reaches back only to 2026-12-17T10:03Z: read the listing for what the source published between the lookback start and then
  - 2026-12-18 Schule Interlaken bekommt neue ICT <https://www.inside-it.ch/schule-interlaken-bekommt-neue-ict-20261218>
  - 2026-12-18 AWS und Mobiliar geben Einblick in KI-Initiativen <https://www.inside-it.ch/aws-und-mobiliar-geben-einblick-in-ki-initiativen-20261218>
  - 2026-12-18 Neuenburg schaltet Website vorsorglich ab <https://www.inside-it.ch/neuenburg-schaltet-website-vorsorglich-ab-20261218>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items inside-it-ch`
notes …TA__ JSON. | 2026-11-07 run 2026-11-07T0256Z-intel: article bodies come from `url --direct <article>` (full text in the embedded __NEXT_DATA__ JSON); `extract` cuts the body off at the paywall. | 2026-12-18 platform review: `extract <article>` returns the full article (v4.144 appends the __NEXT_DATA__ text the paywall view cuts). Do not use `url --direct`: it prints thousands of characters of CSS.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 168 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 168 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 168 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.bacs.admin.ch/de/medienmitteilungen --prefix https://www.bacs.admin.ch/de/nsb?id=`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 168 h, webfetch, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 4 unseen in-window item(s), 1 already cited, 5 triaged and dropped by an earlier fire (`--items cyberattaque-org` lists them) · the feed reaches back only to 2026-12-19T12:30Z: read the listing for what the source published between the lookback start and then
  - 2026-12-20 Maison Thiriet : des données RH exposées après une cyberattaque <https://www.cyberattaque.org/maison-thiriet-des-donnees-rh-exposees-apres-une-cyberattaque/>
  - 2026-12-20 Unis-Cité : un hacker diffuse plus de 21 000 documents confidentiels <https://www.cyberattaque.org/unis-cite-un-hacker-diffuse-plus-de-21-000-documents-confidentiels/>
  - 2026-12-20 La Clusaz : les données des skieurs exposées après une cyberattaque <https://www.cyberattaque.org/la-clusaz-les-donnees-des-skieurs-exposees-apres-une-cyberattaque/>
  - 2026-12-20 TDAH France : plus de 100 000 enregistrements et des milliers de reçus fiscaux en fuite <https://www.cyberattaque.org/tdah-france-plus-de-100-000-enregistrements-et-des-milliers-de-recus-fiscaux-en-fuite/>
notes …-direct and fail on extract; WebFetch with the outbound-links template reads the feed and article pages, so fetch_method is webfetch. | 2026-12-13 2026-12-13 audit: WebFetch read the feed: eight items of 2026-12-12 and 2026-12-13, French incident news, current and on topic. | 2026-12-18 2026-12-18: WebFetch of the feed works (10 items of 2026-12-17); in-container transports reset, recipe unchanged

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 168 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 3 unseen in-window item(s), 24 triaged and dropped by an earlier fire (`--items dcod-ch` lists them)
  - 2026-12-20 ARTEX, CyberStrikeAI et PentAGI : 5 actions contre les agents IA <https://dcod.ch/2026/12/20/artex-cyberstrikeai-pentagi-cinq-actions/>
  - 2026-12-20 Ce que l’IA change pour les firewalls selon l’analyse d’ENISA <https://dcod.ch/2026/12/20/enisa-marche-firewall-ia/>
  - 2026-12-20 Expresso 20.12 : Dragos repère Turntag visant des réseaux d’eau <https://dcod.ch/2026/12/20/expresso-20-decembre-2026/> [covered? turntag → 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet (publisher not cited, dated after its last update)]
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## nl-times — NL Times [standard/active, new, lookback 168 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-20T08:15Z: read the listing for what the source published between the lookback start and then
  - 2026-12-20 Netherlands on pace for record 44,670 tickets for driving under influence <https://nltimes.nl/2026/12/20/netherlands-pace-record-44670-tickets-driving-influence>
  - 2026-12-20 Person found dead after house fire in Duiven <https://nltimes.nl/2026/12/20/person-found-dead-house-fire-duiven>
  - 2026-12-20 No parliamentary support for bringing boy, 6, from Gaza to Netherlands for heart surgery <https://nltimes.nl/2026/12/20/parliamentary-support-bringing-boy-6-gaza-netherlands-heart-surgery>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## zataz — ZATAZ.COM [standard/active, new, lookback 168 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 4 unseen in-window item(s), 23 triaged and dropped by an earlier fire (`--items zataz` lists them)
  - 2026-12-20 Faux iPhone 18 Pro Max : attention à l’arnaque <https://www.zataz.com/faux-iphone-18-pro-max-attention-a-larnaque/>
  - 2026-12-20 Toyota France : 15 000 données B2B revendiquées par un pirate <https://www.zataz.com/toyota-france-15-000-donnees-b2b-revendiquees-par-un-pirate/>
  - 2026-12-20 Leboncoin : pourquoi changer votre mot de passe ? <https://www.zataz.com/leboncoin-pourquoi-changer-votre-mot-de-passe/>
  - 2026-12-20 Fuites de données : la NBA et la LNB dans le viseur <https://www.zataz.com/fuites-de-donnees-la-nba-et-la-lnb-dans-le-viseur/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## golem-security — Golem.de Security [standard/candidate, new, lookback 168 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 2 unseen in-window item(s), 35 triaged and dropped by an earlier fire (`--items golem-security` lists them)
  - 2026-12-20 Epstein-Akten: KI setzt 182 geschredderte Dokumente zusammen <https://www.golem.de/news/epstein-akten-ki-setzt-182-geschredderte-dokumente-zusammen-2612-216582.html>
  - 2026-12-20 (g+) Selfhosting im Praxiseinsatz: Was es kostet, die Kontrolle über seine Daten zurückzuholen <https://www.golem.de/news/selfhosting-im-praxiseinsatz-was-es-kostet-die-kontrolle-ueber-seine-daten-zurueckzuholen-2612-216554.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 168 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 59 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items srf-news` lists them) · the feed reaches back only to 2026-12-18T15:05Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-20 Cyberangriffe und Datenlecks – Hacker erbeuten Daten von Walliser Staatsangestellten <https://www.srf.ch/news/wirtschaft/cyberangriffe-und-datenlecks-hacker-erbeuten-daten-von-walliser-staatsangestellten>
  - 2026-12-20 Riesenslalom in Alta Badia – Einzig Pinheiro Braathen stellt Meillard in den Schatten <https://www.srf.ch/sport/ski-alpin/weltcup-maenner/riesenslalom-in-alta-badia-einzig-pinheiro-braathen-stellt-meillard-in-den-schatten>
  - 2026-12-20 Zweites Springen in Engelberg – Leichte Steigerung bei Arnet – Ito siegt <https://www.srf.ch/sport/mehr-sport/skispringen/zweites-springen-in-engelberg-leichte-steigerung-bei-arnet-ito-siegt>
  - 2026-12-20 US-Strategie im Irankrieg – US-Soldaten in Golf-Hotels: Amnesty erhebt schwere Vorwürfe <https://www.srf.ch/news/international/us-strategie-im-irankrieg-us-soldaten-in-golf-hotels-amnesty-erhebt-schwere-vorwuerfe>
  - … 55 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …es not index same-day Swiss stories; the Bern butcher case was on the RSS https://www.srf.ch/news/bnf/rss/1646 at 2026-11-05 19:25+01:00 and in the swissinfo and SRF listings. | 2026-11-12 (S2): the feed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 168 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 16 unseen in-window item(s), 44 triaged and dropped by an earlier fire (`--items news-admin-ch` lists them)
  - 2026-12-18 Bundesrat verlängert erneut Höchstbezugsdauer für Kurzarbeitsentschädigung auf 18 Monate <https://www.admin.ch/de/newnsb/-qFnZ4Jezmuz>
  - 2026-12-18 Lohnmassnahmen 2027 <https://www.admin.ch/de/newnsb/mpZFFxrYqMcm>
  - 2026-12-18 Bund setzt die Aufarbeitung der NS-Raubkunst fort <https://www.admin.ch/de/newnsb/pPyhv2jtnXK9>
  - 2026-12-18 Der Bundesrat verlängert die Unterstützung für die Stiftung Geneva Science and Diplomacy Anticipator bis 2032 <https://www.admin.ch/de/newnsb/M4LpWbWtY8YV>
  - 2026-12-18 Referendumsfrist für das Sicherheitsfondsgesetz läuft ab dem 21. Dezember 2026 <https://www.admin.ch/de/newnsb/AhWFX833WA-5>
  - 2026-12-18 Modernes Erbrecht: Mehr Selbstbestimmung, mehr Rechtssicherheit und effizientere Nachlassabwicklung <https://www.admin.ch/de/newnsb/5GkNoFh6cpPB>
  - 2026-12-18 Bundesrat eröffnet Vernehmlassung zu Tempo 80 als mögliche flankierende Massnahme in einer schweren Mangellage <https://www.admin.ch/de/newnsb/ZI-X8UQuGYUr>
  - 2026-12-18 Kita-Gesetz: Bundesrat eröffnet Vernehmlassung zu den Verordnungen <https://www.admin.ch/de/newnsb/33Pm7Ebzwl33>
  - 2026-12-18 Gesundheitswesen: Bundesrat legt Kostenziele für 2028 bis 2031 fest <https://www.admin.ch/de/newnsb/3Z-SGs2Rl9of>
  - 2026-12-18 Publikationshinweis: «Auslandkompensation. Integrität sicherstellen und Empfehlungen für den CO2-Markt formulieren – Bericht in Erfüllung des Postulates 24.3074 Girod» <https://www.admin.ch/de/newnsb/znmqFQWYkPht>
  - 2026-12-18 Programm Nationale Datenbewirtschaftung wird abgeschlossen <https://www.admin.ch/de/newnsb/i6Q5d3PqZabh>
  - 2026-12-18 Die Verfahren bei landwirtschaftlichen Strukturverbesserungen sollen vereinfacht werden <https://www.admin.ch/de/newnsb/XdB0WjMyhOvV>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items news-admin-ch`
notes …6-12-18 2026-12-18: listing page renders titles only; the release id is in the raw HTML (url subcommand), href /de/newnsb/<id>, then extract https://www.admin.ch/de/newnsb/<id> reads the release whole

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 168 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 14 unseen in-window item(s), 11 triaged and dropped by an earlier fire (`--items rts-info-regions-rss` lists them) · the feed reaches back only to 2026-12-17T10:31Z: read the listing for what the source published between the lookback start and then
  - 2026-12-20 Les données de fonctionnaires valaisans dérobées dans une cyberattaque <https://www.rts.ch/info/regions/valais/2026/article/cyberattaque-en-valais-les-donnees-de-fonctionnaires-derobees-29453884.html?rts_source=rss_t>
  - 2026-12-20 La vache mauve, le cacao oublié et le démantèlement: autopsie du mythe Suchard <https://www.rts.ch/info/regions/neuchatel/2026/article/chocolat-suchard-un-documentaire-retrace-l-histoire-du-mythe-29446958.html?rts_source=rss_t>
  - 2026-12-20 La ligne CFF Lausanne-Genève perturbée jusqu'à 15h à la suite d'un dérangement à la ligne <https://www.rts.ch/info/regions/geneve/2026/article/cff-le-trafic-interrompu-entre-lausanne-et-geneve-29453864.html?rts_source=rss_t>
  - 2026-12-19 L'horlogerie historique Beyer ferme ses portes sur la Bahnhofstrasse à Zurich <https://www.rts.ch/info/regions/autres-cantons/2026/article/zurich-l-horlogerie-beyer-ferme-sur-la-bahnhofstrasse-29449930.html?rts_source=rss_t>
  - … 10 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope). | 2026-11-29 (2026-11-29T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 168 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 7 unseen in-window item(s), 13 triaged and dropped by an earlier fire (`--items swissinfo-ger` lists them)
  - 2026-12-19 Gaza filmisch präsent halten: das radikale Unterfangen von Nicolas Wadimoff <https://www.swissinfo.ch/ger/kultur/gaza-filmisch-pr%c3%a4sent-halten-das-radikale-unterfangen-von-nicolas-wadimoff/92567381?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-19 1963: O Tannenbaum, aber bitte nicht im Weg <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/1963-o-tannenbaum-aber-bitte-nicht-im-weg/92555759?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-19 Von Fondue Chinoise bis Café de Paris: Schweizer Klassiker mit internationalen Namen <https://www.swissinfo.ch/ger/ungewohnliche-schweiz/von-fondue-chinoise-bis-caf%c3%a9-de-paris-schweizer-klassiker-mit-internationalen-namen/92521181?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items swissinfo-ger`
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## nextgov-fcw — Nextgov/FCW (US federal cybersecurity reporting) [standard/active, new, lookback 168 h, rss, rel B]
url https://www.nextgov.com/cybersecurity/ · feed https://www.nextgov.com/rss/cybersecurity/
probe: new, 1 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items nextgov-fcw` lists them)
  - 2026-12-15 Business leaders say state unemployment hacks should be cyber ‘wake-up call’ <https://www.nextgov.com/cybersecurity/2026/12/business-leaders-say-state-unemployment-hacks-should-be-cyber-wake-call/417817/>
notes … probed. | 2026-11-21 (2026-11-21T0355Z-intel): S4: `feed https://www.nextgov.com/rss/cybersecurity/ 15` returns dated items and `extract` reads articles; rss_url set and fetch_method switched to rss.

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 168 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 77 unseen in-window item(s), 6 triaged and dropped by an earlier fire (`--items cash-ch-awp` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-20 Hacker erbeuten Daten von Walliser Staatsangestellten <https://www.cash.ch/news/hacker-erbeuten-daten-von-walliser-staatsangestellten-994144>
  - 2026-12-20 Zwischenfall auf Swiss-Flug nach Athen verläuft glimpflich <https://www.cash.ch/news/zwischenfall-auf-swiss-flug-nach-athen-verlauft-glimpflich-994150>
  - 2026-12-20 Tesla plant in Grünheide Tausende neue Mitarbeiter für Werksausbau <https://www.cash.ch/news/tesla-plant-in-grunheide-tausende-neue-mitarbeiter-fur-werksausbau-994147>
  - 2026-12-20 Deutscher Umweltminister: 'E-Autos werden auch 2027 weiter boomen' <https://www.cash.ch/news/deutscher-umweltminister-e-autos-werden-auch-2027-weiter-boomen-994146>
  - … 73 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 168 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Ab Januar wird sich die Finanzierung vieler Arztpraxen grundlegend ändern. Die Kosten für Behandlungen sollen weitestgehend gedeckelt werden. Insbesondere Fachärzte befürchten Verluste. Für Kassenpati <https://www.rbb24.de/politik/beitrag/2026/12/gesetzliche-krankenkassen-reform-praxisabrechnungen-fachaerzte.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 168 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 38 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items tagesschau` lists them) · the feed reaches back only to 2026-12-18T15:34Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-20 Neue Welle von Cyberangriffen in Australien <https://www.tagesschau.de/ausland/ozeanien/hackerangriff-australiern-100.html>
  - 2026-12-20 Neuer ukrainischer Angriff auf Krim-Brücke <https://www.tagesschau.de/ausland/asien/angriff-ukraine-krim-100.html>
  - 2026-12-20 USA: Schule der Weihnachtsmänner <https://www.tagesschau.de/ausland/usa-weihnachtsmaenner-ausbildung-100.html>
  - 2026-12-20 Bilanz des Einzelhandels: Weihnachtsgeschäft enttäuscht erneut <https://www.tagesschau.de/wirtschaft/verbraucher/einzelhandel-weihnachten-geschaeft-100.html>
  - … 34 more: `python3 tools/plan_sweep.py <run-id> --items tagesschau`
notes …notifications, Bundestag, supermarket refrigeration wave); RSS https://www.tagesschau.de/xml/rss2/ reads direct and article pages read with extract. Candidate: promote to active after 3 contributing runs. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## enisa-cnw — ENISA CSIRTs Network advisory collection (github.com/enisaeu/CNW) [standard/active, new, lookback 168 h, bridge, rel A]
url https://github.com/enisaeu/CNW/blob/main/advisories/2026/CNW-2026-05_retail-incidents.md · feed https://github.com/enisaeu/CNW/commits/main/advisories.atom · recipe `url --direct https://api.github.com/repos/enisaeu/CNW/commits?path=advisories/2026&per_page=3`
probe: new, 1 unseen in-window item(s), 12 triaged and dropped by an earlier fire (`--items enisa-cnw` lists them)
  - 2026-12-16 Update CNW-20XX-XX-template.md <https://github.com/enisaeu/CNW/commit/aca9fe933f21e1743ea119b3c307b7769952d13a>
notes …h to the empty jina reader pool and reported needs-content-fix. | 2026-12-03 (platform review): GitHub's commit Atom feed scoped to the advisories path dates every advisory change. The probe reads it.

## parlament-ch-odata — Swiss Parliament web service (Curia Vista business items, OData) [standard/candidate, new, lookback 168 h, bridge, rel A]
url https://ws.parlament.ch/odata.svc/Business · recipe `parlament --days 7 --feed`, probed as `parlament --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 8 unseen in-window item(s) · the feed reaches back only to 2026-12-15T09:05Z: read the listing for what the source published between the lookback start and then
  - 2026-12-18 26.4364 Interpellation: Autonome KI-Angriffe und die nationale Cybersicherheit (Stellungnahme zum Vorstoss liegt vor, Federal Council answer on the affair, submitted 2026-09-30) <https://www.parlament.ch/de/ratsbetrieb/suche-curia-vista/geschaeft?AffairId=20264364>
  - 2026-12-18 26.4609 Motion: Besserer Schutz von kleinen Fotovoltaikanlagen gegen Cyberbedrohungen (Stellungnahme zum Vorstoss liegt vor, Federal Council answer on the affair, submitted 2026-10-02) <https://www.parlament.ch/de/ratsbetrieb/suche-curia-vista/geschaeft?AffairId=20264609>
  - 2026-12-18 26.5079 Interpellation: Cybersicherheit und technologische Abhängigkeit bei 6G (Eingereicht, submitted 2026-12-18) <https://www.parlament.ch/de/ratsbetrieb/suche-curia-vista/geschaeft?AffairId=20265079>
  - 2026-12-18 26.4572 Postulat: Schutz kritischer Infrastrukturen vor Cyberbedrohungen und Drohnen. Wer tut was und wann? (Stellungnahme zum Vorstoss liegt vor, Federal Council answer on the affair, submitted 2026- <https://www.parlament.ch/de/ratsbetrieb/suche-curia-vista/geschaeft?AffairId=20264572>
  - 2026-12-17 26.4937 Interpellation: Zertifizierung für einen besseren Schutz vor Cyberattacken? (Eingereicht, submitted 2026-12-17) <https://www.parlament.ch/de/ratsbetrieb/suche-curia-vista/geschaeft?AffairId=20264937>
  - 2026-12-17 26.1076 Anfrage: Welchen Beitrag leistet der Bund zum Schutz der Schweiz vor Datendiebstahl und Cyberspionage? (Eingereicht, submitted 2026-12-16) <https://www.parlament.ch/de/ratsbetrieb/suche-curia-vista/geschaeft?AffairId=20261076>
  - 2026-12-17 25.4728 Motion: Verstärkung an der Front der Strafverfolgung gegen Geldwäsche, Cybercrime und organisierte sowie grenzüberschreitende Kriminalität (Erledigt, Federal Council answer on the affair, subm <https://www.parlament.ch/de/ratsbetrieb/suche-curia-vista/geschaeft?AffairId=20254728>
  - 2026-12-15 26.4794 Interpellation: Cyberangriff auf den Softwarelieferanten von PUBLICA. Wer kontrolliert den Schutz externer Testdaten? (Eingereicht, submitted 2026-12-14) <https://www.parlament.ch/de/ratsbetrieb/suche-curia-vista/geschaeft?AffairId=20264794>
notes … timed out, the plain filter works. | 2026-12-20 Platform review (v4.147): probed through fetch_source.py parlament, the affairs whose German title names Cyber, Hacker, Datenleck, Datendiebstahl, Ransomware or Informatiksicherheit, dated by their last change, so a Federal Council answer to an older affair surfaces in the window it was given. Read an affair's texts with the per-affair recipe above.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 168 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 2 unseen in-window item(s), 3 already cited, 35 triaged and dropped by an earlier fire (`--items watson-ch-digital` lists them)
  - 2026-12-20 KI erklimmt den Mount Everest der Mathematik – warum das nicht nur positiv ist <https://www.watson.ch/wissen/digital/222639053-ki-loest-riemann-hypothese-warum-der-mathe-durchbruch-auch-sorgen-macht>
  - 2026-12-20 Cyberattacken: Daten von Walliser Staatsangestellten erbeutet + Rolex bestätigt Datenklau <https://www.watson.ch/wirtschaft/schweiz/984206371-cyberangriffe-auf-die-schweiz-daten-von-walliser-angestellten-geklaut>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 168 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 6 unseen in-window item(s), 1 already cited, 16 triaged and dropped by an earlier fire (`--items onlinereports-ch` lists them)
  - 2026-12-17 Baggerarm reisst auf A2 Verkehrssignal herunter – mehrere Autos beschädigt <https://onlinereports.ch/a/lastwagen-mit-ueberhoehe-auf-a2-baggerarm-reisst-signal-herunter>
  - 2026-12-17 RückSpiegel: Volksstimme zitiert OnlineReports, Regierungswahlen BL <https://onlinereports.ch/a/rueckspiegel-volksstimme-zitiert-onlinereports-regierungswahlen-bl>
  - 2026-12-15 Aja Huber soll Basler Bauinspektorat aus der Krise führen <https://onlinereports.ch/a/aja-huber-soll-basler-bauinspektorat-aus-der-krise-fuehren>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items onlinereports-ch`
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 168 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 134 unseen in-window item(s), 8 triaged and dropped by an earlier fire (`--items 20min-ch` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-20 Deepfake-Porno: Mareile Höppner erstattet erneut Anzeige <https://www.20min.ch/story/deepfake-porno-mareile-hoeppner-erstattet-erneut-anzeige-103688569>
  - 2026-12-20 Einkaufszentren in und um London: Tumulte und Festnahmen <https://www.20min.ch/story/england-schueler-stuermen-einkaufszentren-mehrere-festnahmen-103688663>
  - 2026-12-20 Autobrand auf A1 bei Lyssach: Personenwagen brennt komplett aus <https://www.20min.ch/story/region-bern-auto-brennt-auf-a1-komplett-aus-103688650>
  - 2026-12-20 Andrew Mountbatten-Windsor: Archivinterview mit Virginia Giuffre <https://www.20min.ch/story/ex-prinz-andrew-uebergriff-auf-virginia-giuffre-soll-gefilmt-worden-sein-103688771>
  - … 130 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 168 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: failed — upstream HTTP 473
notes …18 platform review: kept. HTTP 473 on 2026-12-18 after a good read on 2026-12-17, a transient refusal, so the record stays a candidate. | 2026-12-20 S2 on the 12-20 fire: ag.ch answers HTTP 473 on every transport, the canton's own status for unavailability, and its notice says its applications are unavailable over the holidays. Not a fetch defect: re-probe from 2027-01-05 before changing anything.

## asd-acsc-alerts — ASD's Australian Cyber Security Centre (cyber.gov.au), alerts and advisories [standard/active, rotation, lookback 168 h, bridge, rel A]
url https://www.cyber.gov.au/alerts-and-advisories · recipe `extract https://www.cyber.gov.au/alerts-and-advisories`
notes … the Australian government-sector incidents of this fire (Tasmania, Attorney-General's Department) had no vector, so nothing published from it yet. | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-10-09T0255Z-intel; sources.promotion_due)

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 168 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

## edpb — European Data Protection Board [standard/active, rotation, lookback 168 h, bridge, rel A]
url https://www.edpb.europa.eu/news/news_en · feed https://www.edpb.europa.eu/rss.xml
probe: failed — feed unreadable: direct=(https://www.edpb.europa.eu/rss.xml serves an HTML page, not a feed); jina returned no items
notes … the page header; `url https://www.edpb.europa.eu/news/news_en` returns the dated items. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-11-26). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## govcert-at — GovCERT Austria [standard/active, rotation, lookback 168 h, bridge, rel A]
url https://www.govcert.gv.at/en/
notes …-tier source 'cert-at'. fetch_method corrected to webfetch. Not demoted: a content-model correction, not a transport failure. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## latele-ch — La Télé (latele.ch) [standard/candidate, rotation, lookback 168 h, bridge, rel C]
url https://latele.ch/articles
notes …Added 2026-12-12T0356Z-intel: carries Keystone-ATS dispatches and the canton of Neuchâtel's own statements (Neuchâtel shutdown 2026-12-09 and follow-ups); article pages read with extract, some headline URLs do not resolve through news-resolve. | 2026-12-13 general-news regional press: the listing has no security vocabulary by design, scope set to general-news (2026-12-13 health sweep)

## lupa-cz — Lupa.cz (Czech IT and security trade press) [standard/candidate, rotation, lookback 168 h, bridge, rel C]
url https://www.lupa.cz/aktuality/ · recipe `extract https://www.lupa.cz/aktuality/`
notes …ntry, since the DIA notice it replaced returns 404. Peer-government incident coverage for central Europe, Czech-language article pages read with extract. | 2026-12-13 general-news Czech IT trade press: the content check finds no security vocabulary on the listing, so the scope is general-news (2026-12-13 health sweep) | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 168 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press closes `slice.S4.md` and is S4's alone: leave its headlines to S4. Use your own `news-search` for a named lead or a term your records raise, and claim a story before you drill it.

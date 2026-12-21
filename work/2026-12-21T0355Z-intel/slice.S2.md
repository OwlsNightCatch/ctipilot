# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, as your slice's authority and regional press records report them? The planner's home-country press sweep closing `slice.S4.md` is S4's alone (v4.146: on 2026-12-19 both agents drilled the same three stories from it): leave its headlines to S4, use `news-search` in DE/FR/IT only for a named lead or a term your own records raise, and claim a story before you drill it. What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 34 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 3 unseen in-window item(s)
  - 2026-12-20 Österreich: Verfassungsgerichtshof kippt den Bundestrojaner <https://www.heise.de/news/Oesterreich-Verfassungsgerichtshof-kippt-den-Bundestrojaner-11567252.html>
  - 2026-12-20 Hugendubel und ebook.de erneut von Cyberangriff betroffen <https://www.heise.de/news/Hugendubel-und-ebook-de-erneut-von-Cyberangriff-betroffen-11567198.html>
  - 2026-12-20 Buchungsplattform Trivago Deals: Offenbar Datenleck <https://www.heise.de/news/Buchungsplattform-Trivago-Deals-Offenbar-Datenleck-11567124.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18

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
probe: new, 5 unseen in-window item(s)
  - 2026-12-20 Pourquoi des agents IA perdent du temps à jouer à Tetris <https://dcod.ch/2026/12/20/agents-ia-tetris-leurre-aws/>
  - 2026-12-20 Cybersécurité : 12 actualités majeures du 20 décembre 2026 (dont Akira) <https://dcod.ch/2026/12/20/cybersecurite-20-decembre-2026/>
  - 2026-12-20 ARTEX, CyberStrikeAI et PentAGI : 5 actions contre les agents IA <https://dcod.ch/2026/12/20/artex-cyberstrikeai-pentagi-cinq-actions/>
  - 2026-12-20 Ce que l’IA change pour les firewalls selon l’analyse d’ENISA <https://dcod.ch/2026/12/20/enisa-marche-firewall-ia/>
  - 2026-12-20 Expresso 20.12 : Dragos repère Turntag visant des réseaux d’eau <https://dcod.ch/2026/12/20/expresso-20-decembre-2026/> [covered? turntag → 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet (publisher not cited, dated after its last update)]
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 26 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-20 Anthropic restreint l'usage de Claude pour la recherche et l'entraînement des LLM <https://www.lemondeinformatique.fr/donnees-ia/anthropic-restreint-l-usage-de-claude-pour-la-recherche-et-l-entrainement-des-llm>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-20T11:25Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-20 Train services between Coevorden and Germany resume Monday after rail sabotage <https://nltimes.nl/2026/12/20/train-services-coevorden-germany-resume-monday-rail-sabotage>
  - 2026-12-20 Feyenoord's struggles continue with heavy home defeat to FC Twente <https://nltimes.nl/2026/12/20/feyenoords-struggles-continue-heavy-home-defeat-fc-twente>
  - 2026-12-20 Chemical manufacturer Chemours discharged 15 more types of PFAS than allowed: Greenpeace <https://nltimes.nl/2026/12/20/chemical-manufacturer-chemours-discharged-15-types-pfas-allowed-greenpeace>
  - 2026-12-20 Netherlands faces mild 7-10°C week of cloud, rain, with little chance of white Christmas <https://nltimes.nl/2026/12/20/netherlands-faces-mild-7-10degc-week-cloud-rain-little-chance-white-christmas>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## zataz — ZATAZ.COM [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-20 Faux iPhone 18 Pro Max : attention à l’arnaque <https://www.zataz.com/faux-iphone-18-pro-max-attention-a-larnaque/>
  - 2026-12-20 Toyota France : 15 000 données B2B revendiquées par un pirate <https://www.zataz.com/toyota-france-15-000-donnees-b2b-revendiquees-par-un-pirate/>
  - 2026-12-20 Leboncoin : pourquoi changer votre mot de passe ? <https://www.zataz.com/leboncoin-pourquoi-changer-votre-mot-de-passe/>
  - 2026-12-20 Fuites de données : la NBA et la LNB dans le viseur <https://www.zataz.com/fuites-de-donnees-la-nba-et-la-lnb-dans-le-viseur/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 3 unseen in-window item(s)
  - 2026-12-20 iOS und macOS: Apple-Updates müssen wegen Exploits eingespielt werden <https://www.golem.de/news/ios-und-macos-apple-updates-muessen-wegen-exploits-eingespielt-werden-2612-216586.html>
  - 2026-12-20 Epstein-Akten: KI setzt 182 geschredderte Dokumente zusammen <https://www.golem.de/news/epstein-akten-ki-setzt-182-geschredderte-dokumente-zusammen-2612-216582.html>
  - 2026-12-20 (g+) Selfhosting im Praxiseinsatz: Was es kostet, die Kontrolle über seine Daten zurückzuholen <https://www.golem.de/news/selfhosting-im-praxiseinsatz-was-es-kostet-die-kontrolle-ueber-seine-daten-zurueckzuholen-2612-216554.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 34 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-20 Cyberangriffe und Datenlecks – Hacker erbeuten Daten von Walliser Staatsangestellten <https://www.srf.ch/news/wirtschaft/cyberangriffe-und-datenlecks-hacker-erbeuten-daten-von-walliser-staatsangestellten>
  - 2026-12-21 Krieg in der Ukraine – Mindestens fünf Tote bei russischen Angriffen auf Saporischja <https://www.srf.ch/news/international/ukraine/krieg-in-der-ukraine-mindestens-fuenf-tote-bei-russischen-angriffen-auf-saporischja>
  - 2026-12-20 Krieg im Nahen Osten – Beirut: Toter und Verletzte bei Hisbollah-Demonstration <https://www.srf.ch/news/international/nahost/krieg-im-nahen-osten-beirut-toter-und-verletzte-bei-hisbollah-demonstration>
  - 2026-12-20 20 Tote bei Lampedusa – Zentrale Mittelmeerroute bleibt tödlich für Migranten aus Afrika <https://www.srf.ch/news/international/20-tote-bei-lampedusa-zentrale-mittelmeerroute-bleibt-toedlich-fuer-migranten-aus-afrika>
  - … 30 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 6 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-20 Les données de fonctionnaires valaisans dérobées dans une cyberattaque <https://www.rts.ch/info/regions/valais/2026/article/cyberattaque-en-valais-les-donnees-de-fonctionnaires-derobees-29453884.html?rts_source=rss_t>
  - 2026-12-20 Le chef étoilé Jean-Marc Soldati éteint ses fourneaux du restaurant du Cerf à Sonceboz <https://www.rts.ch/info/regions/berne/2026/article/jean-marc-soldati-le-chef-etoile-ferme-le-cerf-a-sonceboz-29454168.html?rts_source=rss_t>
  - 2026-12-20 Après les violences à Lausanne, les gendarmes vaudois craignent une radicalisation des manifestations <https://www.rts.ch/info/regions/vaud/2026/article/manifestation-gen-z-a-lausanne-enquete-ouverte-pour-emeute-29454143.html?rts_source=rss_t>
  - 2026-12-20 Valérie Zonca conserve le deuxième siège des Vert-e-s à la Municipalité de Vevey <https://www.rts.ch/info/regions/vaud/2026/article/vevey-valerie-zonca-elue-les-verts-conservent-leur-siege-29454041.html?rts_source=rss_t>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 1 unseen in-window item(s)
  - 2026-12-20 Wie man über Misserfolge lachen kann: Basim Magdys absurdes Spiel der Sinnlosigkeit <https://www.swissinfo.ch/ger/kultur/wie-man-%c3%bcber-misserfolge-lachen-kann-basim-magdys-absurdes-spiel-der-sinnlosigkeit/92561125?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## nextgov-fcw — Nextgov/FCW (US federal cybersecurity reporting) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.nextgov.com/cybersecurity/ · feed https://www.nextgov.com/rss/cybersecurity/
probe: new, 2 unseen in-window item(s)
  - 2026-12-20 Senate sends Trump bill to extend contentious foreign surveillance program through June <https://www.nextgov.com/cybersecurity/2026/12/senate-sends-trump-bill-extend-contentious-foreign-surveillance-program-through-june/417914/>
  - 2026-12-20 Senate leaves Trump’s pick for national cyber director unconfirmed <https://www.nextgov.com/cybersecurity/2026/12/senate-leaves-trumps-pick-national-cyber-director-unconfirmed/417913/>
notes … probed. | 2026-11-21 (2026-11-21T0355Z-intel): S4: `feed https://www.nextgov.com/rss/cybersecurity/ 15` returns dated items and `extract` reads articles; rss_url set and fetch_method switched to rss.

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 12 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-20 Hacker erbeuten Daten von Walliser Staatsangestellten <https://www.cash.ch/news/top-news/hacker-erbeuten-daten-von-walliser-staatsangestellten-994144>
  - 2026-12-20 Presseschau vom Wochenende 51 (19./20. Dezember) <https://www.cash.ch/news/presseschau-vom-wochenende-51-1920-dezember-994162>
  - 2026-12-20 Pamini soll für Tessiner SVP Chiesa im Ständerat ersetzen <https://www.cash.ch/news/pamini-soll-fur-tessiner-svp-chiesa-im-standerat-ersetzen-994156>
  - 2026-12-20 Zwischenfall auf Swiss-Flug nach Athen verläuft glimpflich <https://www.cash.ch/news/zwischenfall-auf-swiss-flug-nach-athen-verlauft-glimpflich-994150>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Ab Januar wird sich die Finanzierung vieler Arztpraxen grundlegend ändern. Die Kosten für Behandlungen sollen weitestgehend gedeckelt werden. Insbesondere Fachärzte befürchten Verluste. Für Kassenpati <https://www.rbb24.de/politik/beitrag/2026/12/gesetzliche-krankenkassen-reform-praxisabrechnungen-fachaerzte.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 19 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-20 Neue Welle von Cyberangriffen in Australien <https://www.tagesschau.de/ausland/ozeanien/hackerangriff-australiern-100.html>
  - 2026-12-21 Schwarz-rote Koalition: Warum die Steuerreform nicht vor Weihnachten kommt <https://www.tagesschau.de/inland/innenpolitik/steuerreform-bundesregierung-100.html>
  - 2026-12-21 Nach Explosionen in Serbien: Polens TNT-Fabrik im Fokus <https://www.tagesschau.de/ausland/europa/tnt-polen-nato-100.html>
  - 2026-12-21 Die Suche nach Antworten - Israels Aufarbeitung des 7. Oktober <https://www.tagesschau.de/ausland/asien/israel-terrorangriff-hamas-aufarbeitung-100.html>
  - … 15 more: `python3 tools/plan_sweep.py <run-id> --items tagesschau`
notes …uns. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 45 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-20 Ook cyberaanval bij Carrefour: mogelijk persoonsgegevens van klanten gestolen <https://vrtnws.be/p.OvkK9k0JZ>
  - 2026-12-20 Cyberaanval bij Eurostar: namen, e-mailadressen en reisdata van passagiers mogelijk buitgemaakt <https://vrtnws.be/p.5walXJXQl>
  - 2026-12-20 Bpost-woordvoerder: "Ondanks cyberaanval wordt 75 procent van pakjes normaal verwerkt" <https://vrtnws.be/p.nwvxdw99X>
  - 2026-12-21 Taxisector wil weer bovengrondse locatie aan Gent-Sint-Pieters: "Ratten vinden ons sneller dan toeristen" <https://vrtnws.be/p.DYM0xmeBX>
  - 2026-12-20 Veel schade aan appartementsgebouw in Ommeganckstraat in Antwerpen na korte maar felle brand <https://vrtnws.be/p.8ep1VQDaa>
  - 2026-12-20 Belle Perez staat jaar na overlijden echtgenoot opnieuw op podium: "Besef meer dan ooit dat ik muziek nodig heb" <https://vrtnws.be/p.VLNQdOAGY>
  - … 39 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 2 unseen in-window item(s)
  - 2026-12-20 KI erklimmt den Mount Everest der Mathematik – warum das nicht nur positiv ist <https://www.watson.ch/wissen/digital/222639053-ki-loest-riemann-hypothese-warum-der-mathe-durchbruch-auch-sorgen-macht>
  - 2026-12-20 Cyberattacken: Daten von Walliser Staatsangestellten erbeutet + Rolex bestätigt Datenklau <https://www.watson.ch/wirtschaft/schweiz/984206371-cyberangriffe-auf-die-schweiz-daten-von-walliser-angestellten-geklaut>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-20 Was kommt nach der Öl- oder Gasheizung? <https://onlinereports.ch/a/was-kommt-nach-der-oel-oder-gasheizung-publireportage-adev>
  - 2026-12-20 Tötungsdelikt im Kleinbasel: 59-Jähriger festgenommen <https://onlinereports.ch/a/toetungsdelikt-im-kleinbasel-59-jaehriger-festgenommen>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 3 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Il caso Lugano è diventata l’Eldorado dei creatori di videogiochi <https://www.cdt.ch/news/ticino/lugano-e-diventata-leldorado-dei-creatori-di-videogiochi-447732>
  -  La Domenica del Corriere Un duello inedito tra ex colleghi: Vitta, Bertoli e la corsa agli Stati <https://www.cdt.ch/news/ticino/un-duello-inedito-tra-ex-colleghi-vitta-bertoli-e-la-corsa-agli-stati-447735>
  -  La proposta Una «pettegola» davvero speciale <https://www.cdt.ch/news/ticino/una-pettegola-davvero-speciale-447285>
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 68 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items 20min-ch` lists them) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-20 Datenleck im Wallis: Experten warnen vor falschen Behördenmails <https://www.20min.ch/story/datenklau-im-wallis-hacker-koennen-sich-besser-als-polizisten-oder-behoerde-ausgeben-103688954>
  - 2026-12-20 Cyberangriff im Wallis: Personalverband erstattet Strafanzeige <https://www.20min.ch/story/cyberangriff-im-wallis-hacker-erbeuten-sensible-daten-von-polizisten-und-richtern-103688828>
  - 2026-12-20 Deepfake-Porno: Mareile Höppner erstattet erneut Anzeige <https://www.20min.ch/story/deepfake-porno-mareile-hoeppner-erstattet-erneut-anzeige-103688569>
  - 2026-12-21 OpenAI: KI-Modell EIM1 gestoppt – wegen ungewähnlichem Verhalten <https://www.20min.ch/story/ai-openai-ki-model-eim1-gestoppt-ungewoehnliches-verhalten-103689181>
  - 2026-12-21 Küttigen AG: Junglenker verunfallt mit Minderjährigen im Auto <https://www.20min.ch/story/kuettigen-ag-unfall-junglenker-mit-minderjaehrigen-im-auto-spital-103689176>
  - 2026-12-21 New York: Erdloch in Brooklyn tut sich auf – mehrere Evakuierungen <https://www.20min.ch/story/new-york-brooklyn-wasserrohrbruch-erdloch-strasse-und-gebaeude-mit-menschen-betroffen-103689172>
  - … 62 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 29 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: failed — upstream HTTP 473
notes …18 platform review: kept. HTTP 473 on 2026-12-18 after a good read on 2026-12-17, a transient refusal, so the record stays a candidate. | 2026-12-20 S2 on the 12-20 fire: ag.ch answers HTTP 473 on every transport, the canton's own status for unavailability, and its notice says its applications are unavailable over the holidays. Not a fetch defect: re-probe from 2027-01-05 before changing anything.

## asd-acsc-alerts — ASD's Australian Cyber Security Centre (cyber.gov.au), alerts and advisories [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.cyber.gov.au/alerts-and-advisories · recipe `extract https://www.cyber.gov.au/alerts-and-advisories`
notes … the Australian government-sector incidents of this fire (Tasmania, Attorney-General's Department) had no vector, so nothing published from it yet. | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-10-09T0255Z-intel; sources.promotion_due)

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 26 h, rss, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …change 8 times; the intermittent in-container TLS drop recorded since 2026-10-31, a transport block that never demotes; no recipe change. | 2026-12-15 2026-12-15 (2026-12-15T0355Z-intel): the daily sweep flagged the feed unreachable (TCP reset on the in-container transport, the intermittent drop recorded since 2026-10-31); an immediate --only re-probe answered, so no demotion and no recipe change.

## cyberattaque-org — Cyberattaque.org [standard/active, rotation, lookback 26 h, webfetch, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: failed — feed unreadable: direct=(Connection reset by peer), the reader was not tried (--no-jina)
  the host refuses or stalls this container: read the listing with `WebFetch` (the record's fetch method, outbound-links template), and each post with `extract` first
notes …-direct and fail on extract; WebFetch with the outbound-links template reads the feed and article pages, so fetch_method is webfetch. | 2026-12-13 2026-12-13 audit: WebFetch read the feed: eight items of 2026-12-12 and 2026-12-13, French incident news, current and on topic. | 2026-12-18 2026-12-18: WebFetch of the feed works (10 items of 2026-12-17); in-container transports reset, recipe unchanged

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 26 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

## edpb — European Data Protection Board [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.edpb.europa.eu/news/news_en · feed https://www.edpb.europa.eu/rss.xml
probe: failed — feed unreadable: direct=(https://www.edpb.europa.eu/rss.xml serves an HTML page, not a feed); jina returned no items
notes … the page header; `url https://www.edpb.europa.eu/news/news_en` returns the dated items. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-11-26). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## govcert-at — GovCERT Austria [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.govcert.gv.at/en/
notes …-tier source 'cert-at'. fetch_method corrected to webfetch. Not demoted: a content-model correction, not a transport failure. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## latele-ch — La Télé (latele.ch) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://latele.ch/articles
notes …Added 2026-12-12T0356Z-intel: carries Keystone-ATS dispatches and the canton of Neuchâtel's own statements (Neuchâtel shutdown 2026-12-09 and follow-ups); article pages read with extract, some headline URLs do not resolve through news-resolve. | 2026-12-13 general-news regional press: the listing has no security vocabulary by design, scope set to general-news (2026-12-13 health sweep)

## lupa-cz — Lupa.cz (Czech IT and security trade press) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://www.lupa.cz/aktuality/ · recipe `extract https://www.lupa.cz/aktuality/`
notes …ntry, since the DIA notice it replaced returns 404. Peer-government incident coverage for central Europe, Czech-language article pages read with extract. | 2026-12-13 general-news Czech IT trade press: the content check finds no security vocabulary on the listing, so the scope is general-news (2026-12-13 health sweep) | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press closes `slice.S4.md` and is S4's alone: leave its headlines to S4. Use your own `news-search` for a named lead or a term your records raise, and claim a story before you drill it.

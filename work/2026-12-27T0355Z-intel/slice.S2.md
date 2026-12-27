# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, as your slice's authority and regional press records report them? The planner's home-country press sweep closing `slice.S4.md` is S4's alone: leave its headlines to S4, use `news-search` in DE/FR/IT only for a named lead or a term your own records raise, and claim a story before you drill it. Which dated events of the coming weeks change the home region's threat (a vote, a summit, an international council, in Switzerland the WEF each January), and did an authority publish a threat advisory for one? The advisory is the item, never the event alone, and an event the threat model lacks goes back as a `threat-model` line (the definition's § Your slice). What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 30 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-26 Sicherheitsvorfall bei Yotpo betrifft Millionen Onlinekunden weltweit <https://www.heise.de/news/IKEA-Flaconi-Co-Datenabfluss-bei-Dienstleister-betrifft-Millionen-11571923.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-23

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.bacs.admin.ch/de/medienmitteilungen --prefix https://www.bacs.admin.ch/de/nsb?id=`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 26 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 1 unseen in-window item(s)
  - 2026-12-26 Rilevato sfruttamento attivo in rete della CVE-2026-126983 presente nel protocollo SMB <https://www.acn.gov.it/portale/w/rilevato-sfruttamento-attivo-in-rete-della-cve-2026-126983-presente-nel-protocollo-smb> [covered? CVE-2026-126983 → 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no (publisher not cited, dated after its last update)]
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 26 h, webfetch, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 7 unseen in-window item(s)
  - 2026-12-26 Sowell : des clients ciblés par des escrocs après une cyberattaque <https://www.cyberattaque.org/sowell-des-clients-cibles-par-des-escrocs-apres-une-cyberattaque/>
  - 2026-12-26 Campanile : les données de réservation de ses clients compromises lors d’une cyberattaque <https://www.cyberattaque.org/campanile-les-donnees-de-reservation-de-ses-clients-compromises-lors-dune-cyberattaque/>
  - 2026-12-26 Dayuse : ses données volées pour piéger les clients d’hôtel sur WhatsApp <https://www.cyberattaque.org/dayuse-ses-donnees-volees-pour-pieger-les-clients-dhotel-sur-whatsapp/>
  - 2026-12-26 Agirc-Arrco : le site inaccessible depuis plusieurs jours <https://www.cyberattaque.org/agirc-arrco-site-inaccessible-cyberattaque/>
  - 2026-12-26 Vol de cartes bancaires : des centaines de sites piégés par des hackers <https://www.cyberattaque.org/vol-de-cartes-bancaires-des-centaines-de-sites-pieges-par-des-hackers/>
  - 2026-12-26 Cyberattaque à La Ciotat : des cartes d’identité et les données des habitants exposées <https://www.cyberattaque.org/cyberattaque-a-la-ciotat-des-cartes-didentite-et-les-donnees-des-habitants-exposees/>
  - 2026-12-26 jedeviensenseignant.fr : une cyberattaque expose les pièces d’identité des futurs enseignants <https://www.cyberattaque.org/jedeviensenseignant-fr-une-cyberattaque-expose-les-pieces-didentite-des-futurs-enseignants/>
notes … of 2026-12-12 and 2026-12-13, French incident news, current and on topic. | 2026-12-18 2026-12-18: WebFetch of the feed works (10 items of 2026-12-17); in-container transports reset, recipe unchanged

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-26 Qui répond des erreurs d’un agent IA sur un compte bancaire ? <https://dcod.ch/2026/12/26/agents-ia-banques-responsabilite-erreurs/>
  - 2026-12-26 L’éclipse de 2026 a fait chuter le trafic internet jusqu’à 47% <https://dcod.ch/2026/12/26/cloudflare-trafic-internet-eclipse-bots/>
  - 2026-12-26 Récap suisse 26.12 : Interdiscount subit une attaque informatique <https://dcod.ch/2026/12/26/recap-suisse-26-decembre-2026/>
  - 2026-12-26 Expresso du 26 décembre : Google révèle une backdoor dans anacron <https://dcod.ch/2026/12/26/expresso-26-decembre-2026/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-26T12:00Z: read the listing for what the source published between the lookback start and then
  - 2026-12-26 Police discover more than 2,700 kilograms of illegal fireworks at Dutch cannabis farm <https://nltimes.nl/2026/12/26/police-discover-2700-kilograms-illegal-fireworks-dutch-cannabis-farm>
  - 2026-12-26 Record number of Dutch youths seek help to quit vaping <https://nltimes.nl/2026/12/26/record-number-dutch-youths-seek-help-quit-vaping>
  - 2026-12-26 250 may lose their jobs as Teva's pharmaceutical factory in Haarlem expected to close <https://nltimes.nl/2026/12/26/250-may-lose-jobs-tevas-pharmaceutical-factory-haarlem-expected-close>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 2 unseen in-window item(s)
  - 2026-12-26 Datenpanne: Newsletter-Versender CleverReach gehackt <https://www.golem.de/news/datenpanne-newsletter-versender-cleverreach-gehackt-2612-216737.html> [covered? cleverreach → 2026-12-25/cleverreach-breach-intruders-exploited-an-unknown-flaw (publisher not cited, dated after its last update)]
  - 2026-12-26 (g+) WebGPU und Datenschutz: Wie die Grafikkarte zum Fingerabdruck wird <https://www.golem.de/news/webgpu-und-datenschutz-wie-die-grafikkarte-zum-fingerabdruck-wird-2612-216688.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## nzz-technologie — NZZ Technologie [standard/active, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-26 Die neue Macht von Techfirmen als Rüstungshersteller: «Die Regierung wird immer abhängiger» <https://www.nzz.ch/wissenschaft/die-neue-macht-von-techfirmen-als-ruestungshersteller-die-regierung-wird-immer-abhaengiger-ld.10055357>
notes …e, dated and current checks. | 2026-12-24 (2026-12-24T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-11-25T0356Z-intel; sources.promotion_due)

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-26 Kali Linux 2026.4 : GNOME 51, cinq nouveaux outils… Découvrez les nouveautés ! <https://www.it-connect.fr/kali-linux-2026-4-nouveautes/>
  - 2026-12-26 Linux : une porte dérobée est restée cachée un an dans Anacron, êtes-vous concerné ? <https://www.it-connect.fr/anacron-porte-derobee-linux-cve-2026-159651/> [covered? CVE-2026-159651 → 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december (publisher not cited, dated after its last update)]
  - 2026-12-26 ZeroTier piraté : pourquoi il faut recréer vos réseaux VPN ? <https://www.it-connect.fr/zerotier-piratage-cles-controleur/> [covered? zerotier → 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be (publisher not cited, dated after its last update)]
  - 2026-12-26 Microsoft Patch Tuesday : retour sur 2026, une année exceptionnelle avec 6 498 failles corrigées <https://www.it-connect.fr/patch-tuesday-bilan-2026/>
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 4 unseen in-window item(s)
  - 2026-12-26 Dans les stations, la course au nettoyage entre deux séjours bat son plein pendant les fêtes <https://www.rts.ch/info/regions/valais/2026/article/grimentz-la-course-au-nettoyage-entre-noel-et-le-nouvel-an-29459550.html?rts_source=rss_t>
  - 2026-12-26 Un skieur-alpiniste décède dans une avalanche à Evionnaz <https://www.rts.ch/info/regions/valais/2026/article/evionnaz-un-skieur-alpiniste-decede-dans-une-avalanche-29459515.html?rts_source=rss_t>
  - 2026-12-26 Un député doute de l'indépendance des personnes entendues dans l'audit de la police jurassienne <https://www.rts.ch/info/regions/jura/2026/article/police-jurassienne-un-depute-doute-de-l-independance-de-l-audit-29459445.html?rts_source=rss_t>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 2 unseen in-window item(s)
  - 2026-12-26 1965: Barbie erobert die Kinderzimmer <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/1965-barbie-erobert-die-kinderzimmer/92593928?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-26 Nackt oder bedeckt? Der Sauna-Röstigraben in der Schweiz <https://www.swissinfo.ch/ger/ungewohnliche-schweiz/nackt-oder-angezogen-der-sauna-r%c3%b6stigraben-in-der-schweiz/92395392?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 20 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-26 Todesangst in Rüstungsbranche - Firmen wappnen sich gegen russische Sabotage <https://www.cash.ch/news/top-news/todesangst-in-rustungsbranche-firmen-wappnen-sich-gegen-russische-sabotage-994306>
  - 2026-12-27 Spuhler kündigt Schliessung von Rieter-Werk in Deutschland an <https://www.cash.ch/news/spuhler-kundigt-schliessung-von-rieter-werk-in-deutschland-an-994963>
  - 2026-12-26 Barclays-Umfrage: Anleger erwarten Höhepunkt des KI-Investitionsbooms bis 2028 <https://www.cash.ch/news/top-news/barclays-umfrage-anleger-erwarten-hohepunkt-des-ki-investitionsbooms-bis-2028-994590>
  - 2026-12-26 Tidjane Thiams Partei in der Elfenbeinkünste vorläufig kaltgestellt <https://www.cash.ch/news/tidjane-thiams-partei-in-der-elfenbeinkunste-vorlaufig-kaltgestellt-994954>
  - … 16 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 2 unseen in-window item(s)
  - 2026-12-26 Bist du ein E-Auto-Profi? Wer weniger als 6 Punkte macht, muss weiter Diesel fahren 😉 <https://www.watson.ch/quiz/digital/157913659-bist-du-e-auto-profi-wer-weniger-als-6-punkte-macht-muss-diesel-fahren>
  - 2026-12-26 2026 war ein Jahr der permanenten Überforderung <https://www.watson.ch/schweiz/digital/252543900-ki-kriege-und-klima-2026-war-ein-jahr-der-permanenten-ueberforderung>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 5 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Buone feste con... «Un regalo e mezzo»: il Natale di Christian Vitta <https://www.cdt.ch/news/ticino/un-regalo-e-mezzo-il-natale-di-christian-vitta-448096>
  -  Lugano Autogestiti all'ex Macello, la Polizia: «Circa 250 persone» <https://www.cdt.ch/news/ticino/autogestiti-allex-macello-la-polizia-circa-250-persone-448100>
  -  Ticino Bosco Gurin, dopo la polemica si torna sulle piste: ma il caso è tutt'altro che chiuso <https://www.cdt.ch/news/ticino/bosco-gurin-dopo-la-polemica-si-torna-sulle-piste-ma-il-caso-e-tuttaltro-che-chiuso-448117>
  -  Lugano Tutto esaurito per il Natale Solidale al Cittadella <https://www.cdt.ch/news/ticino/tutto-esaurito-per-il-natale-solidale-al-cittadella-448112>
  -  Ticino Impianti chiusi a Bosco Gurin: la polemica di Santo Stefano è servita <https://www.cdt.ch/news/ticino/impianti-chiusi-a-bosco-gurin-la-polemica-di-santo-stefano-e-servita-448110>
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 58 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-26 Informatikstudium: KI könnte Hochschulabsolventen arbeitslos machen <https://www.20min.ch/story/informatikstudium-macht-ki-hochschulabsolventen-schon-jetzt-arbeitslos-103690910>
  - 2026-12-27 Crans-Montana: Brandopfer hadern mit Narben – Traumapsychologin erklärt <https://www.20min.ch/story/crans-montana-betroffene-hadern-mit-brandnarben-alle-schauen-mich-an-103685369>
  - 2026-12-27 Cannabis-Pilotversuch in St. Gallen: Zwei Frauen berichten <https://www.20min.ch/story/grosse-cannabis-studie-nicht-im-dunklen-gaessli-warum-zwei-junge-frauen-legal-kiffen-103688141>
  - 2026-12-27 Steuerrechner: Tiefere Steuern und Mehrmiete – wann sich ein Umzug lohnt <https://www.20min.ch/story/steuerrechner-gleicher-lohn-viermal-so-viel-steuern-wie-ist-es-bei-dir-103685932>
  - … 54 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 98 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: failed — upstream HTTP 473
notes …18 platform review: kept. HTTP 473 on 2026-12-18 after a good read on 2026-12-17, a transient refusal, so the record stays a candidate. | 2026-12-20 S2 on the 12-20 fire: ag.ch answers HTTP 473 on every transport, the canton's own status for unavailability, and its notice says its applications are unavailable over the holidays. Not a fetch defect: re-probe from 2027-01-05 before changing anything.

## asd-acsc-alerts — ASD's Australian Cyber Security Centre (cyber.gov.au), alerts and advisories [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.cyber.gov.au/alerts-and-advisories · recipe `extract https://www.cyber.gov.au/alerts-and-advisories`
notes … the Australian government-sector incidents of this fire (Tasmania, Attorney-General's Department) had no vector, so nothing published from it yet. | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-10-09T0255Z-intel; sources.promotion_due)

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 26 h, rss, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …0xag-P: balance exhausted)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …change 8 times; the intermittent in-container TLS drop recorded since 2026-10-31, a transport block that never demotes; no recipe change. | 2026-12-15 2026-12-15 (2026-12-15T0355Z-intel): the daily sweep flagged the feed unreachable (TCP reset on the in-container transport, the intermittent drop recorded since 2026-10-31); an immediate --only re-probe answered, so no demotion and no recipe change.

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 26 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

## edpb — European Data Protection Board [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.edpb.europa.eu/news/news_en · feed https://www.edpb.europa.eu/rss.xml
probe: failed — feed unreadable via both transports: direct=(https://www.edpb.europa.eu/rss.xml serves an HTML page, not a feed); jina=(reader proxy failed: key …6zbqpT: balance exhausted (HTTP 402); key …mVChZt: balance exhausted (HTTP )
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

## privatim-ch — privatim (Konferenz der schweizerischen Datenschutzbeauftragten) [standard/candidate, rotation, lookback 26 h, rss, rel A]
url https://www.privatim.ch/de/ · feed https://www.privatim.ch/de/feed/
probe: failed — feed unreadable via both transports: direct=(https://www.privatim.ch/de/feed/ serves an HTML page, not a feed); jina=(reader proxy failed: key …0xag-P: balance exhausted (HTTP 402); anonymous free tier: invalid/revoked (H)
notes …side; max_staleness_days set to 270 for this low-cadence regulator forum, re-judge when the check can read the live listing. | 2026-12-03 (platform review, v4.64): the WordPress feed https://www.privatim.ch/de/feed/ reads directly with dates (ten items, newest 2026-10-13, the same as WebFetch's listing), so the record reads through its feed and the health check judges it from inside the container.

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press closes `slice.S4.md` and is S4's alone: leave its headlines to S4. Use your own `news-search` for a named lead or a term your records raise, and claim a story before you drill it.

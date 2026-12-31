# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, and which outages hit its public bodies or critical services, as your slice's authority and regional press records report them? The planner's home-country press sweep closing `slice.S4.md` is S4's alone: leave its headlines to S4, use `news-search` in DE/FR/IT only for a named lead or a term your own records raise, and claim a story before you drill it. Which dated events of the coming weeks change the home region's threat (a vote, a summit, an international council, in Switzerland the WEF each January), and did an authority publish a threat advisory for one? The advisory is the item, never the event alone, and an event the threat model lacks goes back as a `threat-model` line (the definition's § Your slice). What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 22 records (window 168 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 168 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 168 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 168 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 1 unseen in-window item(s), 2 already cited, 17 triaged and dropped by an earlier fire (`--items heise-sec` lists them) · the feed reaches back only to 2026-12-22T08:26Z: read the listing for what the source published between the lookback start and then
  - 2026-12-27 Tanium Converge 2026: Dem KI-Wildwuchs begegnen <https://www.heise.de/hintergrund/Tanium-Converge-2026-Dem-KI-Wildwuchs-begegnen-11571853.html>
notes …le 11469864, served via trafilatura-direct). The older 'only jina drill works' note is superseded; the reader is no longer needed for heise bodies. (2026-09-29 operator-directed setup review) | 2026-10-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 168 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: quiet, 0 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items inside-it-ch` lists them) — 3 in-window item(s), all already cited or triaged by an earlier fire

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
probe: new, 13 unseen in-window item(s), 17 triaged and dropped by an earlier fire (`--items cyberattaque-org` lists them) · the feed reaches back only to 2026-12-23T22:28Z: read the listing for what the source published between the lookback start and then
  - 2026-12-27 Cyberattaque : Mistral AI confirme une intrusion dans Vibe <https://www.cyberattaque.org/cyberattaque-mistral-ai-confirme-une-intrusion-dans-vibe/>
  - 2026-12-27 HelloFresh confirme une cyberattaque : 12 millions de données revendiquées <https://www.cyberattaque.org/hellofresh-confirme-une-cyberattaque-12-millions-de-donnees-revendiquee/>
  - 2026-12-27 Yachts de luxe : les hackers s’attaquent aux secrets des grandes fortunes <https://www.cyberattaque.org/yachts-de-luxe-cyberattaque-monaco-cote-azure/>
  - 2026-12-27 La Poste Mobile : les données de ses clients compromises après une cyberattaque <https://www.cyberattaque.org/la-poste-mobile-les-donnees-de-ses-clients-compromises-apres-une-cyberattaque/>
  - 2026-12-25 Nexity : les données des acheteurs de logements dérobées lors d’une cyberattaque <https://www.cyberattaque.org/nexity-les-donnees-des-acheteurs-de-logements-derobees-lors-dune-cyberattaque/>
  - 2026-12-25 L’aéroport de Nice confirme une fuite de données après une cyberattaque <https://www.cyberattaque.org/laeroport-de-nice-confirme-une-fuite-de-donnees-apres-une-cyberattaque/>
  - 2026-12-25 Clickeat : les données de près d’un million de clients de restaurants en fuite <https://www.cyberattaque.org/clickeat-les-donnees-de-pres-dun-million-de-clients-de-restaurants-en-fuite/>
  - 2026-12-25 Lyon : une cyberattaque expose les données personnelles des automobilistes <https://www.cyberattaque.org/lyon-une-cyberattaque-expose-les-donnees-personnelles-des-automobilistes/>
  - 2026-12-25 My Little Box ferme son site après une cyberattaque : les mots de passe de ses clientes compromis <https://www.cyberattaque.org/my-little-box-ferme-son-site-apres-une-cyberattaque-les-mots-de-passe-de-ses-clientes-compromis/>
  - 2026-12-25 Bemove, filiale du groupe Figaro, touchée par une cyberattaque chez son prestataire de facturation électronique <https://www.cyberattaque.org/bemove-filiale-du-groupe-figaro-touchee-par-une-cyberattaque-chez-son-prestataire-de-facturation-electronique/>
  - 2026-12-25 Cyberattaque de Suez : les services en ligne paralysés dans de nombreuses villes <https://www.cyberattaque.org/cyberattaque-de-suez-les-services-en-ligne-paralyses-dans-de-nombreuses-villes/>
  - 2026-12-25 Les Contamines-Montjoie : les données des skieurs menacées par une cyberattaque <https://www.cyberattaque.org/les-contamines-montjoie-les-donnees-des-skieurs-menacees-par-une-cyberattaque/>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items cyberattaque-org`
notes …-direct and fail on extract; WebFetch with the outbound-links template reads the feed and article pages, so fetch_method is webfetch. | 2026-12-13 2026-12-13 audit: WebFetch read the feed: eight items of 2026-12-12 and 2026-12-13, French incident news, current and on topic. | 2026-12-18 2026-12-18: WebFetch of the feed works (10 items of 2026-12-17); in-container transports reset, recipe unchanged

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 168 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 2 unseen in-window item(s), 23 triaged and dropped by an earlier fire (`--items dcod-ch` lists them)
  - 2026-12-27 Les bots génèrent environ 3 requêtes web sur 5 selon Cloudflare <https://dcod.ch/2026/12/27/bots-trafic-internet-cloudflare/>
  - 2026-12-27 L’Expresso cyber du 27 décembre 2026 <https://dcod.ch/2026/12/27/expresso-27-decembre-2026/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 168 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 10 unseen in-window item(s), 37 triaged and dropped by an earlier fire (`--items le-monde-info` lists them)
  - 2026-12-22 Android, l'IA s'invite dans les logiciels malveillants, selon Zscaler <https://www.lemondeinformatique.fr/cybersecurite-conformite/android-l-ia-s-invite-dans-les-logiciels-malveillants-selon-zscaler>
  - 2026-12-22 SAP veut racheter Pigment pour accélérer dans l'IA d'entreprise <https://www.lemondeinformatique.fr/it-direction/sap-veut-racheter-pigment-pour-accelerer-dans-l-ia-d-entreprise>
  - 2026-12-22 Agents IA : les entreprises face à une explosion des coûts difficile à maîtriser <https://www.lemondeinformatique.fr/it-direction/agents-ia-les-entreprises-face-a-une-explosion-des-couts-difficile-a-maitriser>
  - 2026-12-22 SafePay revendique le vol de schémas techniques et de rapports de bugs d'Apple <https://www.lemondeinformatique.fr/cybersecurite-conformite/safepay-revendique-le-vol-de-schemas-techniques-et-de-rapports-de-bugs-d-apple>
  - 2026-12-22 Box étend les capacités agentiques de Claude aux contenus d'entreprise <https://www.lemondeinformatique.fr/donnees-ia/box-etend-les-capacites-agentiques-de-claude-aux-contenus-d-entreprise>
  - 2026-12-22 Meta déploie Muse Network pour faire collaborer les assistants IA entre eux <https://www.lemondeinformatique.fr/donnees-ia/meta-deploie-muse-network-pour-faire-collaborer-les-assistants-ia-entre-eux>
  - 2026-12-22 Avec Voxtral 3.1, Mistral AI talonne Microsoft dans la transcription en français <https://www.lemondeinformatique.fr/donnees-ia/avec-voxtral-3-1-mistral-ai-talonne-microsoft-dans-la-transcription-en-francais>
  - 2026-12-22 Claude Opus et Sonnet 5.6 : Anthropic améliore les performances et restreint les usages sensibles <https://www.lemondeinformatique.fr/donnees-ia/claude-opus-et-sonnet-5-6-anthropic-ameliore-les-performances-et-restreint-les-usages-sensibles>
  - 2026-12-22 Orchestration des agents IA : les nouveaux défis de la supply chain <https://www.lemondeinformatique.fr/it-direction/orchestration-des-agents-ia-les-nouveaux-defis-de-la-supply-chain>
  - 2026-12-22 Claude Opus 5.6 mobilise des agents IA pour empêcher une fusion de code <https://www.lemondeinformatique.fr/donnees-ia/claude-opus-5-6-mobilise-des-agents-ia-pour-empecher-une-fusion-de-code>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## golem-security — Golem.de Security [standard/candidate, new, lookback 168 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 1 unseen in-window item(s), 19 triaged and dropped by an earlier fire (`--items golem-security` lists them)
  - 2026-12-27 Jailbreak: Neue PS5-Firmware nach nur neun Tagen geknackt <https://www.golem.de/news/jailbreak-neue-ps5-firmware-nach-nur-neun-tagen-geknackt-2612-216749.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## nzz-technologie — NZZ Technologie [standard/active, new, lookback 168 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 1 unseen in-window item(s), 1 already cited, 3 triaged and dropped by an earlier fire (`--items nzz-technologie` lists them)
  - 2026-12-27 Sich selbst verbessernde KI soll laut Anthropic und Open AI bald eine «Intelligenzexplosion» herbeiführen. Was davon zu halten ist <https://www.nzz.ch/wissenschaft/75-erleben-wir-2027-die-entstehung-einer-mit-bewusstsein-ausgestatteten-superintelligenz-ld.10095501>
notes …e, dated and current checks. | 2026-12-24 (2026-12-24T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-11-25T0356Z-intel; sources.promotion_due)

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 168 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 60 unseen in-window item(s) · the feed reaches back only to 2026-12-23T20:09Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-27 Cyberangriffe und Datenlecks – Hacker erbeuten Firmengelder bei Kryptobörse Coinbase <https://www.srf.ch/news/wirtschaft/cyberangriffe-und-datenlecks-hacker-erbeuten-firmengelder-bei-kryptoboerse-coinbase>
  - 2026-12-27 OSZE-Führungskrise abgewendet – Ein Weihnachtsgeschenk für die Schweiz <https://www.srf.ch/news/schweiz/osze-fuehrungskrise-abgewendet-ein-weihnachtsgeschenk-fuer-die-schweiz>
  - 2026-12-27 Industriestandort Schweiz – Darum lieben US-Pharmafirmen die Schweiz – noch <https://www.srf.ch/news/wirtschaft/industriestandort-schweiz-darum-lieben-us-pharmafirmen-die-schweiz-noch>
  - 2026-12-27 Klimaziel Netto-Null 2050 – Mit Hydrokohle CO₂ im Berg einlagern: So könnte es gehen <https://www.srf.ch/news/schweiz/klimaziel-netto-null-2050-mit-hydrokohle-co2-im-berg-einlagern-so-koennte-es-gehen>
  - … 56 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …es not index same-day Swiss stories; the Bern butcher case was on the RSS https://www.srf.ch/news/bnf/rss/1646 at 2026-11-05 19:25+01:00 and in the swissinfo and SRF listings. | 2026-11-12 (S2): the feed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 168 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 2 unseen in-window item(s), 1 already cited, 34 triaged and dropped by an earlier fire (`--items it-connect` lists them)
  - 2026-12-27 MongoDB (CVE-2026-155101) : cette faille critique permet de changer le mot de passe de l’administrateur <https://www.it-connect.fr/faille-mongodb-ops-manager-cve-2026-155101/> [covered? CVE-2026-155101 → 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password (publisher not cited, dated after its last update)]
  - 2026-12-27 Faille SMB dans Windows (CVE-2026-126983) : pas encore de correctif, voici comment vous protéger <https://www.it-connect.fr/faille-smb-windows-cve-2026-126983/> [covered? CVE-2026-126983 → 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no (publisher not cited, dated after its last update)]
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 168 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 11 unseen in-window item(s), 14 triaged and dropped by an earlier fire (`--items rts-info-regions-rss` lists them) · the feed reaches back only to 2026-12-23T11:34Z: read the listing for what the source published between the lookback start and then
  - 2026-12-27 La Flugschule Basel s’installe à l’aérodrome de Bressaucourt <https://www.rts.ch/info/regions/jura/2026/article/flugschule-basel-s-installe-a-l-aerodrome-de-bressaucourt-29459817.html?rts_source=rss_t>
  - 2026-12-27 Une série de cambriolages dans le canton de Vaud durant le soir de Noël, un suspect interpellé <https://www.rts.ch/info/regions/vaud/2026/article/vaud-plusieurs-cambriolages-a-noel-un-suspect-interpelle-29459848.html?rts_source=rss_t>
  - 2026-12-27 Un réveillon pas comme les autres se profile à Crans Montana <https://www.rts.ch/info/regions/valais/2026/article/crans-montana-le-reveillon-marque-par-le-drame-du-constellation-29459788.html?rts_source=rss_t>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope). | 2026-11-29 (2026-11-29T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 168 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 1 unseen in-window item(s), 13 triaged and dropped by an earlier fire (`--items swissinfo-ger` lists them)
  - 2026-12-27 Was bringt 2027 für die Demokratie in der Welt? <https://www.swissinfo.ch/ger/globale-wahlen/was-bringt-2027-f%c3%bcr-die-demokratie-in-der-welt/92528013?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 168 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 34 unseen in-window item(s), 5 triaged and dropped by an earlier fire (`--items cash-ch-awp` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-27 Hacker erbeuten Firmengelder bei Kryptobörse Coinbase <https://www.cash.ch/news/top-news/hacker-erbeuten-firmengelder-bei-kryptoborse-coinbase-994961>
  - 2026-12-27 Selenskyj: Tote und Verletzte nach russischen Angriffen <https://www.cash.ch/news/selenskyj-tote-und-verletzte-nach-russischen-angriffen-994985>
  - 2026-12-27 Japans Schuldendienstkosten steuern wegen steigender Zinsen auf Rekordhoch zu <https://www.cash.ch/news/top-news/japans-schuldendienstkosten-steuern-wegen-steigender-zinsen-auf-rekordhoch-zu-994659>
  - 2026-12-27 Rieter will 100 Jobs im deutschen Heinsberg abbauen <https://www.cash.ch/news/top-news/rieter-will-100-jobs-im-deutschen-heinsberg-abbauen-994963>
  - … 30 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 168 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 45 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-27 Ook banken blijven niet gespaard van cyberdreiging: "Spreid je geld over verschillende banken en haal wat cash in huis" <https://vrtnws.be/p.PqOZ8XbR4>
  - 2026-12-27 Waterleiding gesprongen in Maaseik: Diestersteenweg blijft zeker tot maandag dicht <https://vrtnws.be/p.BlY5G0ERo>
  - 2026-12-27 50 jaar iconische kerststallen in Waasmont, Walsbets en Wezeren: "Bezoekers zijn nog altijd verwonderd" <https://vrtnws.be/p.nwvZLDAjJ>
  - 2026-12-27 Lichtjesstoet in Avelgem trekt 183 tractoren en vespa's en kruist voor het eerst de Schelde <https://vrtnws.be/p.Nv3Z5Qmea>
  - … 41 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 168 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 1 unseen in-window item(s), 2 already cited, 18 triaged and dropped by an earlier fire (`--items watson-ch-digital` lists them)
  - 2026-12-27 Ich bin meiner Cousine auf Instagram entfolgt – wegen Metas KI muss ich es ihr jetzt sagen <https://www.watson.ch/digital/leben/456484907-instagram-metas-ki-muse-zeigt-wer-euch-nicht-zurueckfolgt>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 168 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 6 unseen in-window item(s), 1 already cited, 11 triaged and dropped by an earlier fire (`--items onlinereports-ch` lists them)
  - 2026-12-27 Salzsäure bei Chemieunternehmen in Muttenz ausgetreten <https://onlinereports.ch/a/salzsaeure-bei-chemieunternehmen-in-muttenz-ausgetreten>
  - 2026-12-27 Hund stürzt in Eptingen eine Fluh hinunter <https://onlinereports.ch/a/hund-stuerzt-in-eptingen-eine-fluh-hinunter>
  - 2026-12-23 Kanton senkt die Steuern – eine Chance für die Baselbieter Gemeinden <https://onlinereports.ch/a/kanton-senkt-die-steuern-eine-chance-fuer-die-baselbieter-gemeinden>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items onlinereports-ch`
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 168 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 3 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Il reportage Papà, passeggini e tanta condivisione: una mattina con il Lugano Dads Club <https://www.cdt.ch/news/ticino/papa-passeggini-e-tanta-condivisione-una-mattina-con-il-lugano-dads-club-447370>
  -  L'appello Nez Rouge Ticino cerca volontari per la notte di Capodanno <https://www.cdt.ch/news/ticino/nez-rouge-ticino-cerca-volontari-per-la-notte-di-capodanno-448150>
  -  Luganese Depuratore di Bioggio, «75 milioni per rincorrere un’emergenza annunciata?» <https://www.cdt.ch/news/ticino/depuratore-di-bioggio-75-milioni-per-rincorrere-unemergenza-annunciata-448145>
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 168 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 106 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items 20min-ch` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-27 Cyberangriffe auf Luxusyachten: Hacker übernehmen die Bordtechnik <https://www.20min.ch/story/cyberangriffe-hacker-bedrohen-luxusyachten-doch-viele-sparen-beim-schutz-103692132>
  - 2026-12-27 Spengler Cup live: HCD gegen US College Boys im Ticker, Stand 0:0 <https://www.20min.ch/story/hcd-college-00-gelingt-dem-hcd-der-auftakt-in-den-spengler-cup-103692270>
  - 2026-12-27 Özil kündigt rechtliche Schritte an: Falsche Zitate zu Salahs Weihnachtsfoto <https://www.20min.ch/story/falsche-zitate-salahs-weihnachtsfoto-sorgt-fuer-aufruhr-jetzt-wehrt-sich-oezil-103692242>
  - 2026-12-27 Streamerin Raffaela Zollo: Blinder Kater Macko macht überall Pipi <https://www.20min.ch/story/streamerin-raffaela-zollo-blinder-kater-macko-macht-ueberall-pipi-103692198>
  - … 102 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## Home-country press sweep
The planner's incident-headline sweep of the home country's press closes `slice.S4.md` and is S4's alone: leave its headlines to S4. Use your own `news-search` for a named lead or a term your records raise, and claim a story before you drill it.

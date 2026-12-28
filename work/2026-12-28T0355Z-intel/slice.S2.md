# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, and which outages hit its public bodies or critical services, as your slice's authority and regional press records report them? The planner's home-country press sweep closing `slice.S4.md` is S4's alone: leave its headlines to S4, use `news-search` in DE/FR/IT only for a named lead or a term your own records raise, and claim a story before you drill it. Which dated events of the coming weeks change the home region's threat (a vote, a summit, an international council, in Switzerland the WEF each January), and did an authority publish a threat advisory for one? The advisory is the item, never the event alone, and an event the threat model lacks goes back as a `threat-model` line (the definition's § Your slice). What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

## Threat model tasks
The organization's own questions for this domain, asked before anything else. Your sweep answers most of them: match what you read against them, then run one or two targeted searches for each that is still open. An item that answers one names it (`requirements: [<id>]`) and still stands on its own facts. A finding too thin for an item goes into your ledger notes as a lead, title and URL. A question asked for the first time may look back 30 days, and what lies before the window is a lead and no item. Every question leaves its id in your findings file: in an item's `requirements`, in the note of its lead, or as `<id>: nothing found, searched <what>`. One you did not get to is `<id>: not searched, <why>`. A question without a trace counts as printed, not as asked, and the next fire carries it again.
- **EVT-2027-wef-davos** (medium, until 2027-01-22, not asked before): World Economic Forum Annual Meeting 2027 in Davos-Klosters: what did an authority, a researcher or a victim publish about threats around it? Test: (1) Hacktivists overload Swiss authority, transport or tourism websites around the meeting. (2) Fraudulent messages imitate registration, accommodation or travel arrangements for the meeting.

# Slice S2 — 30 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 6 unseen in-window item(s)
  - 2026-12-27 40C3: Warum die EU-Staaten die EUDI-Wallet-Frist gerissen haben <https://www.heise.de/news/40C3-Warum-die-EU-Staaten-die-EUDI-Wallet-Frist-gerissen-haben-11572233.html>
  - 2026-12-27 Nature.com seit Heiligabend offline: Verlag spricht von Sicherheitsvorfall <https://www.heise.de/news/Nature-com-seit-Heiligabend-offline-Verlag-spricht-von-Sicherheitsvorfall-11572219.html>
  - 2026-12-27 Cyberangriff auf Adesso: Kundendaten betroffen <https://www.heise.de/news/IT-Sicherheitsvorfall-bei-Adesso-Auch-Kunden-werden-informiert-11572213.html>
  - 2026-12-27 Kryptobörse Coinbase erleidet Cyberangriff <https://www.heise.de/news/Waehrend-der-Weihnachtstage-Kryptoboerse-Coinbase-erleidet-Cyberangriff-11572151.html>
  - 2026-12-27 40C3: Warum verschlüsselte Gruppenchats trügerische Sicherheit bieten <https://www.heise.de/news/40C3-Warum-verschluesselte-Gruppenchats-truegerische-Sicherheit-bieten-11572173.html>
  - 2026-12-27 Tanium Converge 2026: Dem KI-Wildwuchs begegnen <https://www.heise.de/hintergrund/Tanium-Converge-2026-Dem-KI-Wildwuchs-begegnen-11571853.html>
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

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 26 h, webfetch, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 4 unseen in-window item(s)
  - 2026-12-27 Cyberattaque : Mistral AI confirme une intrusion dans Vibe <https://www.cyberattaque.org/cyberattaque-mistral-ai-confirme-une-intrusion-dans-vibe/>
  - 2026-12-27 HelloFresh confirme une cyberattaque : 12 millions de données revendiquées <https://www.cyberattaque.org/hellofresh-confirme-une-cyberattaque-12-millions-de-donnees-revendiquee/>
  - 2026-12-27 Yachts de luxe : les hackers s’attaquent aux secrets des grandes fortunes <https://www.cyberattaque.org/yachts-de-luxe-cyberattaque-monaco-cote-azure/>
  - 2026-12-27 La Poste Mobile : les données de ses clients compromises après une cyberattaque <https://www.cyberattaque.org/la-poste-mobile-les-donnees-de-ses-clients-compromises-apres-une-cyberattaque/>
notes … of 2026-12-12 and 2026-12-13, French incident news, current and on topic. | 2026-12-18 2026-12-18: WebFetch of the feed works (10 items of 2026-12-17); in-container transports reset, recipe unchanged

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-27T12:00Z: read the listing for what the source published between the lookback start and then
  - 2026-12-27 Dutch people used more mobile data than ever in last quarter, but made fewer phone calls <https://nltimes.nl/2026/12/27/dutch-people-used-mobile-data-ever-last-quarter-made-fewer-phone-calls>
  - 2026-12-27 More Dutch residents volunteer to help refugees integrate through friendship <https://nltimes.nl/2026/12/27/dutch-residents-volunteer-help-refugees-integrate-friendship>
  - 2026-12-27 272 churches join effort to provide temporary housing to refugees with residency permits <https://nltimes.nl/2026/12/27/272-churches-join-effort-provide-temporary-housing-refugees-residency-permits>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## europol-newsroom — Europol newsroom [standard/active, new, lookback 26 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 3 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging, 1 already cited
  -  How Europe tracks down its wanted fugitives <https://www.europol.europa.eu/media-press/newsroom/news/how-europe-tracks-down-its-wanted-fugitives>
  -  Beyond money laundering: Europol exposes the financial architecture of organised crime <https://www.europol.europa.eu/media-press/newsroom/news/beyond-money-laundering-europol-exposes-financial-architecture-of-organised-crime>
  -  One security in focus: Europol announces its 2026 photo competition winner <https://www.europol.europa.eu/media-press/newsroom/news/one-security-in-focus-europol-announces-its-2026-photo-competition-winner>
notes …re a script shell on every transport now, and `extract <item URL>` reads the page through Europol's own CMS API (cms/api/node?url=<path>): title, dates, lead, body, countries. No reader credit needed.

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 3 unseen in-window item(s)
  - 2026-12-28 Eudi-Wallet D-You: Wie sich digitale Identitäten stehlen lassen <https://www.golem.de/news/eudi-wallet-d-you-wie-sich-digitale-identitaeten-stehlen-lassen-2612-216754.html>
  - 2026-12-27 EUDI-Wallet: D-You vorerst "einfach nur eine teure App" <https://www.golem.de/news/eudi-wallet-d-you-vorerst-einfach-nur-eine-teure-app-2612-216750.html>
  - 2026-12-27 Jailbreak: Neue PS5-Firmware nach nur neun Tagen geknackt <https://www.golem.de/news/jailbreak-neue-ps5-firmware-nach-nur-neun-tagen-geknackt-2612-216749.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## nzz-technologie — NZZ Technologie [standard/active, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-27 Sich selbst verbessernde KI soll laut Anthropic und Open AI bald eine «Intelligenzexplosion» herbeiführen. Was davon zu halten ist <https://www.nzz.ch/wissenschaft/75-erleben-wir-2027-die-entstehung-einer-mit-bewusstsein-ausgestatteten-superintelligenz-ld.10095501>
notes …e, dated and current checks. | 2026-12-24 (2026-12-24T0355Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-11-25T0356Z-intel; sources.promotion_due)

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-27 Les créateurs d’OpenCode lancent Blood, un langage de programmation à l’heure des agents IA <https://www.it-connect.fr/blood-langage-programmation-opencode/> [covered? opencode → 2026-12-27/rhysida-affiliate-built-its-intrusion-framework (publisher not cited, dated after its last update)]
  - 2026-12-27 Mac M5 : Asahi Linux démarre, mais ne dites pas encore adieu à macOS <https://www.it-connect.fr/asahi-linux-mac-m5-noyau-linux-7-5/>
  - 2026-12-27 Cette faille corrigée par iOS 27.3.1 permettait de pirater un iPhone via AirDrop <https://www.it-connect.fr/airdrop-faille-zero-click-iphone-cve-2026-114015/> [covered? CVE-2026-114015 → 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned (publisher not cited, dated after its last update)]
  - 2026-12-27 MongoDB (CVE-2026-155101) : cette faille critique permet de changer le mot de passe de l’administrateur <https://www.it-connect.fr/faille-mongodb-ops-manager-cve-2026-155101/> [covered? CVE-2026-155101 → 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password (publisher not cited, dated after its last update)]
  - 2026-12-27 Faille SMB dans Windows (CVE-2026-126983) : pas encore de correctif, voici comment vous protéger <https://www.it-connect.fr/faille-smb-windows-cve-2026-126983/> [covered? CVE-2026-126983 → 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no (publisher not cited, dated after its last update)]
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 6 unseen in-window item(s)
  - 2026-12-27 Des médecins généralistes pour soulager les urgences valaisannes débordées <https://www.rts.ch/info/regions/valais/2026/article/valais-des-generalistes-pour-soulager-les-urgences-29459884.html?rts_source=rss_t>
  - 2026-12-27 "Survivre": le combat invisible des grands brûlés du Constellation à Crans-Montana <https://www.rts.ch/info/regions/valais/2026/article/crans-montana-4-grands-brules-du-constellation-temoignent-29459854.html?rts_source=rss_t>
  - 2026-12-27 La Flugschule Basel s’installe à l’aérodrome de Bressaucourt <https://www.rts.ch/info/regions/jura/2026/article/flugschule-basel-s-installe-a-l-aerodrome-de-bressaucourt-29459817.html?rts_source=rss_t>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 1 unseen in-window item(s)
  - 2026-12-27 Was bringt 2027 für die Demokratie in der Welt? <https://www.swissinfo.ch/ger/globale-wahlen/was-bringt-2027-f%c3%bcr-die-demokratie-in-der-welt/92528013?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 37 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-27 Ook banken blijven niet gespaard van cyberdreiging: "Spreid je geld over verschillende banken en haal wat cash in huis" <https://vrtnws.be/p.PqOZ8XbR4>
  - 2026-12-27 Scheikundeprofessor Radomir Šaičić (65) van Studentenlijst op weg naar overwinning in Servische presidentsverkiezingen <https://vrtnws.be/p.LNWPlWjZV>
  - 2026-12-27 Zesjarig meisje omgekomen op kermisattractie in Frankrijk <https://vrtnws.be/p.Yb5ZmnMqN>
  - 2026-12-27 Duitse bruiloft eindigt in massale vechtpartij tussen tientallen gasten: 5.000 euro schade, politie maakt einde aan feest <https://vrtnws.be/p.ZWKZ3VJjl>
  - … 33 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 1 unseen in-window item(s)
  - 2026-12-27 Ich bin meiner Cousine auf Instagram entfolgt – wegen Metas KI muss ich es ihr jetzt sagen <https://www.watson.ch/digital/leben/456484907-instagram-metas-ki-muse-zeigt-wer-euch-nicht-zurueckfolgt>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-27 Gibt es sie wirklich, die Engel? <https://onlinereports.ch/a/das-wort-zum-bild-gibt-es-sie-wirklich-die-engel>
  - 2026-12-27 Salzsäure bei Chemieunternehmen in Muttenz ausgetreten <https://onlinereports.ch/a/salzsaeure-bei-chemieunternehmen-in-muttenz-ausgetreten>
  - 2026-12-27 Hund stürzt in Eptingen eine Fluh hinunter <https://onlinereports.ch/a/hund-stuerzt-in-eptingen-eine-fluh-hinunter>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 8 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Retrospettiva Il 2026 del Luganese in pillole <https://www.cdt.ch/news/ticino/il-2026-del-luganese-in-pillole-448182>
  -  L'appello Nez Rouge Ticino cerca volontari per la notte di Capodanno <https://www.cdt.ch/news/ticino/nez-rouge-ticino-cerca-volontari-per-la-notte-di-capodanno-448150>
  -  Luganese Depuratore di Bioggio, «75 milioni per rincorrere un’emergenza annunciata?» <https://www.cdt.ch/news/ticino/depuratore-di-bioggio-75-milioni-per-rincorrere-unemergenza-annunciata-448145>
  -  Il reportage Papà, passeggini e tanta condivisione: una mattina con il Lugano Dads Club <https://www.cdt.ch/news/ticino/papa-passeggini-e-tanta-condivisione-una-mattina-con-il-lugano-dads-club-447370>
  -  Neve I ticinesi hanno voglia di sciare, buona affluenza nel weekend <https://www.cdt.ch/news/ticino/i-ticinesi-hanno-voglia-di-sciare-buona-affluenza-nel-weekend-448169>
  -  Lugano Nella notte di Natale si sono ripresi l'ex Macello <https://www.cdt.ch/news/ticino/nella-notte-di-natale-si-sono-ripresi-lex-macello-448178>
  -  Ticino Polemica su Bosco Gurin: «Auspichiamo si trovi una soluzione» <https://www.cdt.ch/news/ticino/polemica-su-bosco-gurin-auspichiamo-si-trovi-una-soluzione-448173>
  -  Meteo Natale con il favonio in Ticino: temperature oltre i 20 gradi <https://www.cdt.ch/news/ticino/natale-con-il-favonio-in-ticino-temperature-oltre-i-20-gradi-448067>
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 59 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items 20min-ch` lists them) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-27 China-Autos: Das Spionage-Risiko, über das kaum jemand spricht <https://www.20min.ch/story/forscher-warnen-china-autos-das-spionage-risiko-ueber-das-kaum-jemand-spricht-103692184>
  - 2026-12-27 Kamerun: Schweizer (80) wird mit Sexvideo erpresst und kommt in Haft <https://www.20min.ch/story/mit-sexvideo-schweizer-wird-in-kamerun-erpresst-und-landet-selbst-in-haft-103692281>
  - 2026-12-27 Cyberangriffe auf Luxusyachten: Hacker übernehmen die Bordtechnik <https://www.20min.ch/story/cyberangriffe-hacker-bedrohen-luxusyachten-doch-viele-sparen-beim-schutz-103692132>
  - 2026-12-28 HC Davos: 1:11-Klatsche gegen die College Boys am Spengler Cup <https://www.20min.ch/story/davoser-debakel-eine-absolute-blamage-sowas-habe-ich-noch-nie-gesehen-103692436>
  - 2026-12-28 Schweizer Börse 2026: Gurit vervierfacht Kurs, MindMaze bricht ein <https://www.20min.ch/story/tops-und-flops-die-fuenf-groessten-gewinner-und-verlierer-an-der-schweizer-boerse-103692249>
  - 2026-12-28 Mobbendes Kind: Studie zeigt Zusammenhang mit Wut der Eltern <https://www.20min.ch/story/mobbendes-kind-studie-zeigt-zusammenhang-mit-wut-der-eltern-103686347>
  - … 53 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 122 h, bridge, rel A]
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

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, rotation, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: failed — feed unreadable via both transports: direct=(refused: cannot resolve 'dcod.ch': [Errno -3] Temporary failure in name resolution); jina=(reader proxy failed: key …7Vz0n3: balance exhausted (HTTP 402); key …9HJyp3: balance exhausted (HTTP 402
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …the dated feed https://dcod.ch/feed/ (15 items); rss_url now pinned. Still an aggregator: pivot to the originating primary before citing. | 2026-10-22 (S2): HTTP 503 on the feed and the homepage on 2026-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 26 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

## edpb — European Data Protection Board [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.edpb.europa.eu/news/news_en · feed https://www.edpb.europa.eu/rss.xml
probe: failed — feed unreadable via both transports: direct=(https://www.edpb.europa.eu/rss.xml serves an HTML page, not a feed); jina=(reader proxy failed: key …3M7yQg: balance exhausted (HTTP 402); key …BL1ygD: balance exhausted (HTTP )
notes … the page header; `url https://www.edpb.europa.eu/news/news_en` returns the dated items. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-11-26). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## govcert-at — GovCERT Austria [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.govcert.gv.at/en/
notes …-tier source 'cert-at'. fetch_method corrected to webfetch. Not demoted: a content-model correction, not a transport failure. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## lab52 — Lab52 (S2 Grupo) [standard/active, rotation, lookback 26 h, rss, rel B]
url https://lab52.io/blog/ · feed https://lab52.io/blog/feed/
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: invalid/revoked (HTTP 4)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …rs HTTP 503 to WebFetch, the feed and the site alike: a publisher-side outage, last good read 2026-12-11. Recipe unchanged (the /blog/feed/ RSS). Demote if it still fails at the 2026-12-20 audit. | 2026-12-13 2026-12-13 platform review, 21:45Z: the site and its /blog/feed/ answer again (health check relevant, no action), so the outage was transient and the demotion condition above no longer holds.

## latele-ch — La Télé (latele.ch) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://latele.ch/articles
notes …Added 2026-12-12T0356Z-intel: carries Keystone-ATS dispatches and the canton of Neuchâtel's own statements (Neuchâtel shutdown 2026-12-09 and follow-ups); article pages read with extract, some headline URLs do not resolve through news-resolve. | 2026-12-13 general-news regional press: the listing has no security vocabulary by design, scope set to general-news (2026-12-13 health sweep)

## lupa-cz — Lupa.cz (Czech IT and security trade press) [standard/candidate, rotation, lookback 26 h, bridge, rel C]
url https://www.lupa.cz/aktuality/ · recipe `extract https://www.lupa.cz/aktuality/`
notes …ntry, since the DIA notice it replaced returns 404. Peer-government incident coverage for central Europe, Czech-language article pages read with extract. | 2026-12-13 general-news Czech IT trade press: the content check finds no security vocabulary on the listing, so the scope is general-news (2026-12-13 health sweep) | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract

## Home-country press sweep
The planner's incident-headline sweep of the home country's press closes `slice.S4.md` and is S4's alone: leave its headlines to S4. Use your own `news-search` for a named lead or a term your records raise, and claim a story before you drill it.

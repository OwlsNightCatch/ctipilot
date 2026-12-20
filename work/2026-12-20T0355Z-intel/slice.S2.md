# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, as your slice's authority and regional press records report them? The planner's home-country press sweep closing `slice.S4.md` is S4's alone (v4.146: on 2026-12-19 both agents drilled the same three stories from it): leave its headlines to S4, use `news-search` in DE/FR/IT only for a named lead or a term your own records raise, and claim a story before you drill it. What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 33 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-19 Node.js 26.15.1 wird zum kritischen Sicherheitsupdate <https://www.heise.de/news/Node-js-26-15-1-schliesst-kritische-Sicherheitsluecke-11566952.html>
  - 2026-12-19 Shelly Cloud: Rücksetzen der Zugangsdaten nach Cybervorfall <https://www.heise.de/news/Shelly-Cloud-Ruecksetzen-der-Zugangsdaten-nach-Cybervorfall-11566942.html>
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

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 26 h, webfetch, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 9 unseen in-window item(s)
  - 2026-12-19 Valais : les données des employés de l’État en fuite après une cyberattaque <https://www.cyberattaque.org/valais-les-donnees-des-employes-de-letat-en-fuite-apres-une-cyberattaque/>
  - 2026-12-19 Tunnel du Grand-Saint-Bernard : les données sensibles de la salle de commande exposées après une cyberattaque <https://www.cyberattaque.org/tunnel-du-grand-saint-bernard-les-donnees-sensibles-de-la-salle-de-commande-exposees-apres-une-cyberattaque/>
  - 2026-12-19 Le Journal du Dimanche confirme avoir été victime d’une cyberattaque <https://www.cyberattaque.org/le-journal-du-dimanche-confirme-avoir-ete-victime-dune-cyberattaque/>
  - 2026-12-19 Challenge Diffusion : plus de 78 000 adresses email en fuite après une cyberattaque <https://www.cyberattaque.org/challenge-diffusion-plus-de-78-000-adresses-email-en-fuite-apres-une-cyberattaque/>
  - 2026-12-19 NumeriPharm : les traitements et antécédents médicaux de ses clients en fuite <https://www.cyberattaque.org/numeripharm-les-traitements-et-antecedents-medicaux-de-ses-clients-en-fuite/>
  - 2026-12-19 Rolex confirme une fuite de données de ses clients lors d’une cyberattaque <https://www.cyberattaque.org/rolex-une-fuite-de-donnees-de-ses-clients-lors-dune-cyberattaque/>
  - 2026-12-19 E.Leclerc : les données des cartes de fidélité dérobées lors d’une nouvelle cyberattaque <https://www.cyberattaque.org/e-leclerc-les-cartes-de-fidelite-au-coeur-dune-nouvelle-fuite-de-donnees/>
  - 2026-12-19 Birkenstock : les données personnelles et les commandes de ses clients dérobées lors d’une cyberattaque <https://www.cyberattaque.org/birkenstock-les-donnees-personnelles-et-les-commandes-de-ses-clients-derobees-lors-dune-cyberattaque/>
  - 2026-12-19 Patagonia : les achats de ses clients entre les mains de hackers <https://www.cyberattaque.org/patagonia-les-achats-de-ses-clients-entre-les-mains-de-hackers/>
notes … of 2026-12-12 and 2026-12-13, French incident news, current and on topic. | 2026-12-18 2026-12-18: WebFetch of the feed works (10 items of 2026-12-17); in-container transports reset, recipe unchanged

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-19 Siflo : messagerie chiffrée hors réseau et post-quantique <https://dcod.ch/2026/12/19/siflo-messagerie-hors-reseau/>
  - 2026-12-19 Le Récap suisse du 19 décembre 2026 <https://dcod.ch/2026/12/19/recap-suisse-19-decembre-2026/>
  - 2026-12-19 Expresso 19.12 : 1Password décrit un entretien d’embauche piégé <https://dcod.ch/2026/12/19/expresso-19-decembre-2026/> [covered? 1password → 2026-11-26/1password-employee-github-account-backend-compromise (publisher not cited, dated after its last update)]
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-19T10:35Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-19 Football association reports data breach after cyber incident at site provider <https://nltimes.nl/2026/12/19/football-association-reports-data-breach-cyber-incident-site-provider>
  - 2026-12-19 Video: 31-year-old man from The Hague shot in Amsterdam brawl involving 10-15 people <https://nltimes.nl/2026/12/19/video-31-year-old-man-hague-shot-amsterdam-brawl-involving-10-15-people>
  - 2026-12-19 Video: Rare West African chimpanzee born at Safaripark Beekse Bergen <https://nltimes.nl/2026/12/19/video-rare-west-african-chimpanzee-born-safaripark-beekse-bergen>
  - 2026-12-19 Dutch warned not to approach escaped German inmate who may have fled to the Netherlands <https://nltimes.nl/2026/12/19/dutch-warned-approach-escaped-german-inmate-may-fled-netherlands>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## zataz — ZATAZ.COM [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-19 Leocare piraté : les données d’assurés dérobées <https://www.zataz.com/leocare-pirate-les-donnees-dassures-derobees/>
  - 2026-12-19 Jacquie et Michel : deux fuites affichées ! <https://www.zataz.com/jacquie-et-michel-deux-fuites-affichees/>
  - 2026-12-19 Auchan et Waltio : la vengeance d’un pirate informatique <https://www.zataz.com/pirate-informatique-waltio-auchan/>
  - 2026-12-19 Magic Box : quand les pirates jouent à la boîte mystère <https://www.zataz.com/magic-box-quand-les-pirates-jouent-a-la-boite-mystere/>
  - 2026-12-19 Banque alimentaire : une fuite de données revendiquée <https://www.zataz.com/banque-alimentaire-pirate/>
  - 2026-12-19 Manifestations : les réseaux sociaux sous surveillance <https://www.zataz.com/manifestations-les-reseaux-sociaux-sous-surveillance/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## europol-newsroom — Europol newsroom [standard/active, new, lookback 26 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 8 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging
  -  How Europe tracks down its wanted fugitives <https://www.europol.europa.eu/media-press/newsroom/news/how-europe-tracks-down-its-wanted-fugitives>
  -  Beyond money laundering: Europol exposes the financial architecture of organised crime <https://www.europol.europa.eu/media-press/newsroom/news/beyond-money-laundering-europol-exposes-financial-architecture-of-organised-crime>
  -  One security in focus: Europol announces its 2026 photo competition winner <https://www.europol.europa.eu/media-press/newsroom/news/one-security-in-focus-europol-announces-its-2026-photo-competition-winner>
  -  Ransomware group ‘Akira’ targeted in global operation <https://www.europol.europa.eu/media-press/newsroom/news/ransomware-group-akira-targeted-in-global-operation>
  -  Europol leads major Referral Action Day against online hate speech across Europe <https://www.europol.europa.eu/media-press/newsroom/news/europol-leads-major-referral-action-day-against-online-hate-speech-across-europe>
  -  Major Europol-coordinated operation dismantles hazardous waste trafficking network across Europe <https://www.europol.europa.eu/media-press/newsroom/news/major-europol-coordinated-operation-dismantles-hazardous-waste-trafficking-network-across-europe>
  -  New EU-wide system helps police identify suspects known across borders <https://www.europol.europa.eu/media-press/newsroom/news/new-eu-wide-system-helps-police-identify-suspects-known-across-borders>
  -  Global efforts intensify: Project MEDUSA steps up action against drug-facilitated sexual abuse <https://www.europol.europa.eu/media-press/newsroom/news/global-efforts-intensify-project-medusa-steps-action-against-drug-facilitated-sexual-abuse>
notes …re a script shell on every transport now, and `extract <item URL>` reads the page through Europol's own CMS API (cms/api/node?url=<path>): title, dates, lead, body, countries. No reader credit needed.

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 2 unseen in-window item(s)
  - 2026-12-19 Datenpanne bei Identitätsprüfung: Booking.com warnt vor Diebstahl von Ausweisdaten <https://www.golem.de/news/datenpanne-bei-identitaetspruefung-booking-com-warnt-vor-diebstahl-von-ausweisdaten-2612-216567.html>
  - 2026-12-19 Bundestag: IP-Adressen: drei Monate auf Vorrat <https://www.golem.de/news/bundestag-ip-adressen-drei-monate-auf-vorrat-2612-216565.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-19 Der letzte Erzähler: wie künstliche Intelligenz Polens skurrilste Fernsehtradition bedroht <https://www.nzz.ch/technologie/der-letzte-erzaehler-wie-kuenstliche-intelligenz-polens-skurrilste-fernsehtradition-bedroht-ld.10017509>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 6 unseen in-window item(s)
  - 2026-12-19 Plus de 4500 personnes plongent dans le Léman pour la Coupe de Noël à Genève <https://www.rts.ch/info/regions/geneve/2026/article/coupe-de-noel-a-geneve-4-500-nageurs-plongent-dans-le-leman-29453602.html?rts_source=rss_t>
  - 2026-12-19 Entre 400 et 550 personnes manifestent contre la vie chère à Lausanne, avec quelques débordements <https://www.rts.ch/info/regions/vaud/2026/article/environ-400-personnes-manifestent-contre-la-vie-chere-a-lausanne-29453591.html?rts_source=rss_t>
  - 2026-12-19 Un podcast plonge dans les coulisses du reportage auprès des rescapés de Crans-Montana <https://www.rts.ch/info/regions/valais/2026/article/crans-montana-les-coulisses-du-podcast-avec-les-rescapes-29453297.html?rts_source=rss_t>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 11 unseen in-window item(s)
  - 2026-12-19 Swisscom siegt im Glasfaserstreit: Bundesgericht weist Beschwerde von Init7 ab <https://www.cash.ch/news/swisscom-siegt-im-glasfaserstreit-bundesgericht-weist-beschwerde-von-init7-ab-994121>
  - 2026-12-19 Swisscom siegt im Glasfaserstreit: Bundesgericht weist Beschwerde von Init7 ab <https://www.cash.ch/news/swisscom-siegt-im-glasfaserstreit-bundesgericht-weist-beschwerde-von-init7-ab-994120>
  - 2026-12-19 Finanzierung des Rüstungsfonds: Martin Pfister bleibt optimistisch <https://www.cash.ch/news/finanzierung-des-rustungsfonds-martin-pfister-bleibt-optimistisch-994115>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Landtag Brandenburg streicht Stiftungen Geld bei Nähe zu Extremismus <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-landtag-gesetz-stiftungen-kein-geld-extremismus.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 50 unseen in-window item(s) · the feed reaches back only to 2026-12-19T07:34Z: read the listing for what the source published between the lookback start and then · the 5 with a security word in the title lead, newest first within each group
  - 2026-12-19 De ene cyberaanval na de andere: AI heeft in sneltempo de spelregels veranderd <https://vrtnws.be/p.RaJ5kQOnA>
  - 2026-12-19 Kortrijkse uitgever van verschillende stadsbonnen gehackt: klantengegevens mogelijk gestolen <https://vrtnws.be/p.Yb5l5K1nD>
  - 2026-12-19 Cyberincident bij Bpost raakt ook Bol, PostNL wordt ingeschakeld voor bezorging pakjes <https://vrtnws.be/p.M9mqmaMoO>
  - 2026-12-19 6 tips om je bedrijf tijdens de feestdagen te beschermen tegen cyberaanvallen <https://vrtnws.be/p.ew4WokGVP>
  - 2026-12-19 Bpost ontdekte gisteren al cyberbeveiligingsincident: verschillende postpunten en webshops kunnen geen nieuwe verzendingen aanmaken <https://vrtnws.be/p.QAbVGpP49>
  - 2026-12-19 Duizenden Israëli's betogen tegen nieuwe regering-Eisenkot, Netanyahu roept op tot meer protest <https://vrtnws.be/p.OvkNR77Le>
  - 2026-12-19 Nog één keer Bazart met haar dochter: terminaal zieke Heidi (57) beleeft bijzondere wens dankzij wensambulance <https://vrtnws.be/p.aDeL835Ma>
  - 2026-12-19 Vrouw gevonden in vuilniswagen in Sanary-sur-Mer is vermiste Belgische uit Charleroi: DNA bevestigt identiteit <https://vrtnws.be/p.93pllqX6N>
  - … 42 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …; both feeds return dated items on the direct transport and the short links https://vrtnws.be/p.<id> read with `extract`. Candidate: promote to active after 3 contributing runs. | 2026-11-11 health: general news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 3 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items watson-ch-digital` lists them)
  - 2026-12-19 Führender Google-KI-Forscher kündigt – er befürchtet ein «KI-Tschernobyl» <https://www.watson.ch/digital/international/791179574-google-ki-forscher-neel-nanda-kuendigt-er-fuerchtet-ein-ki-tschernobyl>
  - 2026-12-19 «Schweiz ist attraktives Ziel»: Experte über die Hacking-Welle <https://www.watson.ch/wirtschaft/digital/253498259-experte-ueber-die-welle-von-hackerangriffen-und-gefahr-eines-bankeruns>
  - 2026-12-19 Epstein lässt Donald nicht in Ruhe – die besten Karikaturen der Woche <https://www.watson.ch/digital/spass/681414029-die-besten-karikaturen-der-woche>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss · recipe `sitemap https://polizeiticker.ch/news-sitemap.xml`
probe: new, 12 unseen in-window item(s)
  - 2026-12-19 SRAM ruft ROCKSHOX ZEB Federgabeln wegen Sturzgefahr zurück <https://polizeiticker.ch/artikel/sram-ruft-rockshox-zeb-federgabeln-wegen-sturzgefahr-zurueck-298273>
  - 2026-12-19 Payerne VD – Wasserstoff-Lastwagen gerät auf A1 in Brand <https://polizeiticker.ch/artikel/payerne-vd-wasserstoff-lastwagen-geraet-auf-a1-in-brand-298259>
  - 2026-12-19 Kanton Glarus – Neue Motorfahrzeugsteuern ab Januar 2027 <https://polizeiticker.ch/artikel/kanton-glarus-neue-motorfahrzeugsteuern-ab-januar-2027-298257>
  - … 9 more: `python3 tools/plan_sweep.py <run-id> --items polizeiticker-ch`
notes …2-06 category news added: a relay of every canton's communiques, so the planner's press rules (security headlines first, three others, quiet past 15 with none) apply to it like the other general press

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-19 «Herr Regierigsroot, s isch Sitzig!» <https://onlinereports.ch/a/in-gegenken-an-fritz-epple-herr-regierigsroot-s-isch-sitzig>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 3 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Lugano Posto di Polizia in pensilina? No, non ce n’è più bisogno <https://www.cdt.ch/news/ticino/posto-di-polizia-in-pensilina-no-non-ce-ne-piu-bisogno-447641>
  -  Viabilità Traffico delle feste, sotto pressione la A2 e la strada Bellinzona-Locarno <https://www.cdt.ch/news/ticino/traffico-delle-feste-sotto-pressione-la-a2-e-la-strada-bellinzona-locarno-447519>
  -  Il dato Bianco Natale a Lugano? Succede meno di un anno su cinque <https://www.cdt.ch/news/ticino/bianco-natale-a-lugano-succede-meno-di-un-anno-su-cinque-447497>
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 68 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items 20min-ch` lists them) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-20 Cyberangriffe auf Schweizer Firmen: Politik nimmt den Bund in die Pflicht <https://www.20min.ch/story/cybersicherheit-staat-muss-aktiver-werden-politik-fordert-reaktion-auf-hacks-103688277>
  - 2026-12-19 Cyberangriffe und Krieg: Wer sorgt in der Schweiz für den Ernstfall vor? <https://www.20min.ch/story/aufruf-bereitest-du-dich-auf-den-krisenfall-vor-erzaehle-uns-davon-103688352>
  - 2026-12-20 Céline Amaudruz rechnet mit SVP-Spitze ab: Aeschi sei bevorzugt worden <https://www.20min.ch/story/genf-nach-bundesrats-pleite-amaudruz-rechnet-mit-svp-spizte-ab-103688561>
  - 2026-12-20 Italo-Comedians in Zürich: Espresso nur okay, Fondue ist super <https://www.20min.ch/story/2italiansinamerica-italo-comedians-in-zuerich-espresso-nur-okay-fondue-ist-super-103688292>
  - 2026-12-20 Camille Rast: Betreuung besser, aber Konkurrenz hat grösseres Team <https://www.20min.ch/story/vergleich-mit-konkurrenz-das-ist-kein-einfaches-puzzle-rast-ueber-trainer-dilemma-103688189>
  - … 63 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: failed — upstream HTTP 473
notes …, parse loc and lastmod with python and sort by lastmod. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the export XML reads as a lastmod sitemap, each release titled from its ?mm= slug. | 2026-12-18 platform review: kept. HTTP 473 on 2026-12-18 after a good read on 2026-12-17, a transient refusal, so the record stays a candidate.

## asd-acsc-alerts — ASD's Australian Cyber Security Centre (cyber.gov.au), alerts and advisories [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.cyber.gov.au/alerts-and-advisories · recipe `extract https://www.cyber.gov.au/alerts-and-advisories`
notes … the Australian government-sector incidents of this fire (Tasmania, Attorney-General's Department) had no vector, so nothing published from it yet. | 2026-12-13 fetch_method corrected to bridge: read with fetch_source.py extract | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-10-09T0255Z-intel; sources.promotion_due)

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 26 h, rss, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …change 8 times; the intermittent in-container TLS drop recorded since 2026-10-31, a transport block that never demotes; no recipe change. | 2026-12-15 2026-12-15 (2026-12-15T0355Z-intel): the daily sweep flagged the feed unreachable (TCP reset on the in-container transport, the intermittent drop recorded since 2026-10-31); an immediate --only re-probe answered, so no demotion and no recipe change.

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

## parlament-ch-odata — Swiss Parliament web service (Curia Vista business items, OData) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://ws.parlament.ch/odata.svc/Business · recipe `url --direct https://ws.parlament.ch/odata.svc/Business?$filter=Language%20eq%20'DE'%20and%20substringof('Cyber',Title)&$orderby=SubmissionDate%20desc&$top=5&$format=json&$select=Title,SubmissionDate,BusinessShortNumber`
notes …oot answers the probe with nothing readable. | 2026-12-03 (platform review): one affair's status, status date and texts: url --direct "https://ws.parlament.ch/odata.svc/Business?$filter=ID%20eq%20<AffairId>%20and%20Language%20eq%20'DE'&$format=json" (from the demoted duplicate parlament-ch-curia-vista-odata, 2026-10-03T0404Z-intel). A $select clause on that query timed out, the plain filter works.

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press closes `slice.S4.md` and is S4's alone: leave its headlines to S4. Use your own `news-search` for a named lead or a term your records raise, and claim a story before you drill it.

# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, as your slice's authority and regional press records report them? The planner's home-country press sweep closing `slice.S4.md` is S4's alone (v4.146: on 2026-12-19 both agents drilled the same three stories from it): leave its headlines to S4, use `news-search` in DE/FR/IT only for a named lead or a term your own records raise, and claim a story before you drill it. What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 37 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 2 unseen in-window item(s), 1 already cited
  - 2026-12-24 Frohe Weihnachten: Wir wünschen von Herzen erholsame und besinnliche Feiertage! <https://www.heise.de/news/Frohe-Weihnachten-Wir-wuenschen-von-Herzen-erholsame-und-besinnliche-Feiertage-11561636.html>
  - 2026-12-24 Kommentar zur KI-Kryptoanalyse: Nichts Genaues weiß man immer noch nicht <https://www.heise.de/meinung/Kommentar-zur-KI-Kryptoanalyse-Nichts-Genaues-weiss-man-immer-noch-nicht-11570649.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-23

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26 bedrohung festtage de <https://www.bacs.admin.ch/de/26-bedrohung-festtage-de>
notes …le bacs.admin.ch German sitemap (about 980 pages) also holds the warning pages of ncsc-ch-incidents, so a new page lists under both records. Press releases are on news.admin.ch (newnsb) and not in it.

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26 bedrohung festtage de <https://www.bacs.admin.ch/de/26-bedrohung-festtage-de>
notes …nce (slug titles, take each page's date from the page). The first read only records the pages. The same sitemap as ncsc-ch-focus (a new page lists under both): warnings live at /de/warnung-<topic>-de.

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.bacs.admin.ch/de/medienmitteilungen --prefix https://www.bacs.admin.ch/de/nsb?id=`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 26 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 3 unseen in-window item(s)
  - 2026-12-24 Risolte vulnerabilità in prodotti IBM <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-ibm-1>
  - 2026-12-24 Risolte vulnerabilità in Grafana <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-grafana-10>
  - 2026-12-24 Risolte vulnerabilità in Mirth Connect <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-mirth-connect-1>
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 26 h, webfetch, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-24T05:33Z: read the listing for what the source published between the lookback start and then
  - 2026-12-25 Dijon : DiviaMobilités confirme le vol de données personnelles des automobilistes <https://www.cyberattaque.org/dijon-diviamobilites-confirme-le-vol-de-donnees-personnelles-des-automobilistes/>
  - 2026-12-24 MATY : près de 2 millions de clients du bijoutier français en fuite <https://www.cyberattaque.org/maty-pres-de-2-millions-de-clients-du-bijoutier-francais-en-fuite/>
  - 2026-12-24 Spendesk victime d’une cyberattaque : les données financières des entreprises menacées <https://www.cyberattaque.org/spendesk-victime-dune-cyberattaque-les-donnees-bancaires-et-financieres-des-entreprises-menacees/>
  - 2026-12-24 ANTAI : 2,7 millions de contraventions diffusées sur le darkweb <https://www.cyberattaque.org/cyberattaque-antai-2-7-millions-de-contraventions-diffusees-sur-le-darkweb/>
  - 2026-12-24 Cyberattaque : le ministère de l’Intérieur coupe l’accès mobile aux emails de ses agents <https://www.cyberattaque.org/cyberattaque-le-ministere-de-linterieur-coupe-lacces-mobile-aux-emails-de-ses-agents/>
  - 2026-12-24 BNP Paribas : des soupçons de cyberattaque contraignent sa filiale Factor à couper son portail financier <https://www.cyberattaque.org/bnp-paribas-des-soupcons-de-cyberattaque-contraignent-sa-filiale-factor-a-couper-son-portail-financier/>
  - 2026-12-24 Ankama : nouvelle fuite de données chez le créateur de Dofus et Wakfu <https://www.cyberattaque.org/ankama-nouvelle-fuite-de-donnees-chez-le-createur-de-dofus-et-wakfu/>
  - 2026-12-24 Une cyberattaque chez Heymondo expose les numéros de passeport de ses clients <https://www.cyberattaque.org/une-cyberattaque-chez-heymondo-expose-les-numeros-de-passeport-de-ses-clients/>
  - 2026-12-24 Basware piraté : une cyberattaque frappe un géant mondial de la facturation électronique <https://www.cyberattaque.org/basware-pirate-une-cyberattaque-frappe-un-geant-mondial-de-la-facturation-electronique/>
  - 2026-12-24 Cyberattaque contre la MGEN : les données sensibles de ses adhérents compromises <https://www.cyberattaque.org/cyberattaque-contre-la-mgen-les-donnees-sensibles-de-ses-adherents-compromises/>
notes …-direct and fail on extract; WebFetch with the outbound-links template reads the feed and article pages, so fetch_method is webfetch. | 2026-12-13 2026-12-13 audit: WebFetch read the feed: eight items of 2026-12-12 and 2026-12-13, French incident news, current and on topic. | 2026-12-18 2026-12-18: WebFetch of the feed works (10 items of 2026-12-17); in-container transports reset, recipe unchanged

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-24 Comment le MIT oriente des robots sans GPS <https://dcod.ch/2026/12/24/mit-meridian-robots-sans-gps/>
  - 2026-12-24 3 ans après, l’US Air Force ne confirme pas le drone IA tueur <https://dcod.ch/2026/12/24/us-air-force-presentation-drone-ia/>
  - 2026-12-24 L’ENISA et Europol alertent sur les attaques autonomes par IA <https://dcod.ch/2026/12/24/enisa-europol-alerte-attaques-ia/>
  - 2026-12-24 Fuites de données : 12 vols de données majeurs du 24 décembre 2026 (dont Abbott) <https://dcod.ch/2026/12/24/fuites-de-donnees-24-decembre-2026/>
  - 2026-12-24 Expresso 24.12 : Fidelity annonce un vol de données clients <https://dcod.ch/2026/12/24/expresso-24-decembre-2026/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 26 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 10 unseen in-window item(s)
  - 2026-12-24 Amendes.gouv.fr : un pirate revendique la fuite de 2,7 millions d'amendes et de données bancaires <https://www.lemondeinformatique.fr/cybersecurite-conformite/amendes-gouv-fr-un-pirate-revendique-la-fuite-de-2-7-millions-d-amendes-et-de-donnees-bancaires>
  - 2026-12-24 La justice néerlandaise ordonne à Meta de suspendre la vente de ses lunettes connectées <https://www.lemondeinformatique.fr/it-direction/la-justice-neerlandaise-ordonne-a-meta-de-suspendre-la-vente-de-ses-lunettes-connectees>
  - 2026-12-24 BNP Paribas Factor suspend son portail après la détection d'opérations inhabituelles <https://www.lemondeinformatique.fr/cybersecurite-conformite/bnp-paribas-factor-suspend-son-portail-apres-la-detection-d-operations-inhabituelles>
  - 2026-12-24 Sam Altman propose une agence fédérale pour limiter les capacités des IA les plus avancées <https://www.lemondeinformatique.fr/it-direction/sam-altman-propose-une-agence-federale-pour-limiter-les-capacites-des-ia-les-plus-avancees>
  - 2026-12-24 OpenAI met fin au support de ChatGPT et Codex sur les Mac Intel <https://www.lemondeinformatique.fr/applications-developpement/openai-met-fin-au-support-de-chatgpt-et-codex-sur-les-mac-intel>
  - 2026-12-24 Cohere finalise sa fusion avec l'allemand Aleph Alpha <https://www.lemondeinformatique.fr/donnees-ia/cohere-finalise-sa-fusion-avec-l-allemand-aleph-alpha>
  - 2026-12-24 Huit façons d’apprendre avec l’IA au travail <https://www.lemondeinformatique.fr/it-direction/huit-facons-d-apprendre-avec-l-ia-au-travail>
  - 2026-12-24 OpenAI va reprendre les tests de son modèle IA dont les agents avaient planifié un mariage <https://www.lemondeinformatique.fr/donnees-ia/openai-va-reprendre-les-tests-de-son-modele-ia-dont-les-agents-avaient-planifie-un-mariage>
  - 2026-12-24 Anthropic précise quelles données les entreprises peuvent extraire de Claude <https://www.lemondeinformatique.fr/it-direction/anthropic-precise-quelles-donnees-les-entreprises-peuvent-extraire-de-claude>
  - 2026-12-24 Comment les cybercriminels délèguent leurs attaques à des agents IA <https://www.lemondeinformatique.fr/cybersecurite-conformite/comment-les-cybercriminels-deleguent-leurs-attaques-a-des-agents-ia>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ncsc-ie — NCSC Ireland [standard/active, new, lookback 26 h, rss, rel A]
url https://www.ncsc.gov.ie/news/ · feed https://www.ncsc.gov.ie/news/alerts.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 Vulnerability in SMB 3.1.1 (CVE-2026-126983) <https://www.ncsc.gov.ie/pdfs/2612240315_CVE-2026-126983.pdf>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-24T14:30Z: read the listing for what the source published between the lookback start and then
  - 2026-12-24 The Hague man sentenced to 188 days for reposting Islamic State propaganda on TikTok <https://nltimes.nl/2026/12/24/hague-man-sentenced-188-days-reposting-islamic-state-propaganda-tiktok>
  - 2026-12-24 Half of Dutch residents avoid certain topics to keep Christmas dinner peaceful <https://nltimes.nl/2026/12/24/half-dutch-residents-avoid-certain-topics-keep-christmas-dinner-peaceful>
  - 2026-12-24 Police officer acquitted after service dog seriously injured Nijmegen demonstrator <https://nltimes.nl/2026/12/24/police-officer-acquitted-service-dog-seriously-injured-nijmegen-demonstrator>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## safeonweb-be — Centre for Cybersecurity Belgium (CCB) — Safe On Web [standard/active, new, lookback 26 h, bridge, rel B]
url https://safeonweb.be/en · feed https://safeonweb.be/en/rss · recipe `url https://safeonweb.be/en`
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 Your personal data has been compromised in a data breach: what to do? <https://safeonweb.be/en/news/your-personal-data-has-been-compromised-data-breach-what-do>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-30). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## zataz — ZATAZ.COM [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.zataz.com/ · feed https://www.zataz.com/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-24 MaQuestionMedicale : une fuite de données revendiquée <https://www.zataz.com/maquestionmedicale-une-fuite-de-donnees-revendiquee/>
  - 2026-12-24 Maty : près de deux millions de personnes ciblées par une fuite présumée <https://www.zataz.com/maty-pres-de-deux-millions-de-personnes-ciblees-par-une-fuite-presumee/>
  - 2026-12-24 Amendes.gouv.fr : 2,7 millions d’amendes dans la nature ? <https://www.zataz.com/amendes-gouv-fr-27-millions-damendes-dans-la-nature/>
notes … RSS. | 2026-09-01 intel run: promoted candidate→active per the promotion rule (3 contributing runs counted by tools/run_summary.py's sources.promotion_due: 2026-07-27, 2026-08-24-window, 2026-08-31).

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 Anzeige: Microsoft 365 datenschutzkonform konfigurieren und betreiben <https://www.golem.de/news/anzeige-microsoft-365-datenschutzkonform-konfigurieren-und-betreiben-2612-216429.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 Öffentliche Warnung: Verschluckungs- und Erstickungsgefahr bei Holzspielzeug der Marke HEROS <https://www.admin.ch/de/newnsb/I9hyv1lu9CT5>
notes …6-12-18 2026-12-18: listing page renders titles only; the release id is in the raw HTML (url subcommand), href /de/newnsb/<id>, then extract https://www.admin.ch/de/newnsb/<id> reads the release whole

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 Windows XP : Microsoft remixe le fond d’écran Bliss pour Windows 11, avec une version nuit <https://www.it-connect.fr/fond-ecran-bliss-windows-xp-windows-11/>
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 6 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-24 Du "matériel défectueux" à l'origine de la panne informatique aux HUG <https://www.rts.ch/info/regions/geneve/2026/article/hug-du-materiel-defectueux-a-l-origine-de-la-panne-29458550.html?rts_source=rss_t>
  - 2026-12-24 Au Centre Valais romand, les candidats Christophe Darbellay et Carole Melly-Basili font la chasse aux adhérents <https://www.rts.ch/info/regions/valais/2026/article/conseil-des-etats-2027-la-chasse-aux-membres-fait-rage-au-centre-29458692.html?rts_source=rss_t>
  - 2026-12-24 Près de 600'000 personnes se sont rendues au Marché de Noël de Montreux <https://www.rts.ch/info/regions/vaud/2026/article/marche-de-noel-de-montreux-pres-de-600-000-visiteurs-29458669.html?rts_source=rss_t>
  - 2026-12-24 Le trafic CFF entre Lausanne et Genève a été perturbé en raison d'un dégât à la voie <https://www.rts.ch/info/regions/vaud/2026/article/trafic-cff-perturbe-entre-lausanne-geneve-et-st-maurice-29458714.html?rts_source=rss_t>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 2 unseen in-window item(s)
  - 2026-12-24 Herz gegen Hellebarde: Im Bundeshaus tobt eine Schlacht der Pins <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/herz-gegen-hellebarde-im-bundeshaus-tobt-eine-schlacht-der-pins/92566766?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-24 Ein letztes Adieu: Von uns gegangen, aber nicht vergessen – 2026 <https://www.swissinfo.ch/ger/various/ein-letztes-adieu-von-uns-gegangen-aber-nicht-vergessen-2026/92578407?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## nextgov-fcw — Nextgov/FCW (US federal cybersecurity reporting) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.nextgov.com/cybersecurity/ · feed https://www.nextgov.com/rss/cybersecurity/
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 Pentagon will hire firms to help execute cyber operations, new strategy says <https://www.nextgov.com/cybersecurity/2026/12/pentagon-firms-cyber-operations-strategy/417985/>
notes … probed. | 2026-11-21 (2026-11-21T0355Z-intel): S4: `feed https://www.nextgov.com/rss/cybersecurity/ 15` returns dated items and `extract` reads articles; rss_url set and fetch_method switched to rss.

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 45 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-24 Datenleck bei RailAway trifft rund 31'000 Kunden <https://www.cash.ch/news/datenleck-bei-railaway-trifft-rund-31000-kunden-994866>
  - 2026-12-24 Interdiscount ebenfalls Opfer der Hackerangriffswelle <https://www.cash.ch/news/interdiscount-ebenfalls-opfer-der-hackerangriffswelle-994836>
  - 2026-12-24 Trump will Paket zu China-Exportkontrollen unterzeichnen <https://www.cash.ch/news/trump-will-paket-zu-china-exportkontrollen-unterzeichnen-994882>
  - 2026-12-24 Kuwait meldet erneut Abwehr feindlicher Drohnen <https://www.cash.ch/news/kuwait-meldet-erneut-abwehr-feindlicher-drohnen-994883>
  - 2026-12-24 Putin: Waffenruhe wird weitgehend eingehalten <https://www.cash.ch/news/putin-waffenruhe-wird-weitgehend-eingehalten-994881>
  - … 40 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Pilotprojekt in Berlin Geflüchtete und Wohnungslose sollen künftig teils gemeinsam untergebracht werden <https://www.rbb24.de/politik/beitrag/2026/12/berlin-unterkunft-wohnungslose-gefluechtete-gemeinsam-pilotprojekt.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## cert-agid — CERT-AGID (Italian public-administration CERT) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://cert-agid.gov.it/news/ · feed https://cert-agid.gov.it/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 Sintesi riepilogativa delle campagne malevole nella settimana del 19 – 24 Dicembre <https://cert-agid.gov.it/news/sintesi-riepilogativa-delle-campagne-malevole-nella-settimana-del-19-24-dicembre/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 7 unseen in-window item(s)
  - 2026-12-24 Online-Shops McDrogerie und Benu.ch melden Datenabfluss <https://www.watson.ch/wirtschaft/schweiz/496618544-online-shops-mcdrogerie-und-benu-ch-melden-datenabfluss>
  - 2026-12-24 Rund 31'000 Kunden von Datenleck bei RailAway betroffen <https://www.watson.ch/schweiz/digital/308146254-sicherheitsluecke-bei-railaway-31-000-kunden-betroffen>
  - 2026-12-24 Tradition: US-Luftwaffe verfolgt Route des Weihnachtsmanns <https://www.watson.ch/digital/international/316374172-usa-kanada-luftwaffe-verfolgt-traditionell-route-des-weihnachtsmanns>
  - 2026-12-24 Gericht verbietet Verkauf von Meta-Brillen in den Niederlanden <https://www.watson.ch/digital/datenschutz/336463319-verkauf-von-smart-glasses-von-meta-soll-in-niederlanden-verboten-werden>
  - 2026-12-24 Aus Angst vor Cyberattacken: Mehrere Kantone schränken Onlinedienste temporär ein <https://www.watson.ch/schweiz/digital/464397215-solothurn-basel-genf-kantone-schraenken-onlinedienste-temporaer-ein>
  - 2026-12-24 Cyberangriffe in der Schweiz: Interdiscount ebenfalls Opfer von Angriff <https://www.watson.ch/wirtschaft/schweiz/984206371-cyberangriffe-auf-die-schweiz-interdiscount-opfer-von-angriff>
  - 2026-12-24 OpenAI-Chef fordert US-Behörde zur Regulierung von KI <https://www.watson.ch/digital/usa/755508499-openai-chef-altman-fordert-us-behoerde-zur-regulierung-von-ki>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-24 Vermummte knacken Schmuckgeschäft in Rheinfelden <https://onlinereports.ch/a/vermummte-knacken-schmuckgeschaeft-in-rheinfelden>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 6 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Ticino È mezzanotte, è Natale: auguri a tutti voi <https://www.cdt.ch/news/ticino/e-mezzanotte-e-natale-auguri-a-tutti-voi-448008>
  -  Consumi Natale e Capodanno al ristorante: benefici diversi per gli esercenti <https://www.cdt.ch/news/ticino/natale-e-capodanno-al-ristorante-benefici-diversi-per-gli-esercenti-447990>
  -  Il bilancio Economia a singhiozzo, e ora? <https://www.cdt.ch/news/ticino/economia-a-singhiozzo-e-ora-447981>
  -  Confine Bimbo morto a Borgomanero, la madre lascia il carcere <https://www.cdt.ch/news/ticino/bimbo-morto-a-borgomanero-la-madre-lascia-il-carcere-447980>
  -  La strategia «Per rimanere competitivi serve un lavoro di squadra» <https://www.cdt.ch/news/ticino/per-rimanere-competitivi-serve-un-lavoro-di-squadra-447975>
  -  L'approfondimento Cure dentarie low cost all'estero, il conto arriva in Ticino <https://www.cdt.ch/news/ticino/cure-dentarie-low-cost-allestero-il-conto-arriva-in-ticino-447322>
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 50 h, bridge, rel A]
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

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 26 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

## edpb — European Data Protection Board [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.edpb.europa.eu/news/news_en · feed https://www.edpb.europa.eu/rss.xml
probe: failed — feed unreadable via both transports: direct=(https://www.edpb.europa.eu/rss.xml serves an HTML page, not a feed); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: invalid/revoked )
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
url https://ws.parlament.ch/odata.svc/Business · recipe `parlament --days 7 --feed`, probed as `parlament --days 7 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: failed — parlament: upstream HTTP 403 for https://ws.parlament.ch/odata.svc/Business?%24filter=Language%20eq%20%27DE%27%20and%20%28substringof%28%27Cyber%27%2CTitle%29%20or%20substringof%28%27Hacker%27%2CTitle%29%20or%20substringof%28%27Datenleck%27
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes … timed out, the plain filter works. | 2026-12-20 Platform review (v4.147): probed through fetch_source.py parlament, the affairs whose German title names Cyber, Hacker, Datenleck, Datendiebstahl, Ransomware or Informatiksicherheit, dated by their last change, so a Federal Council answer to an older affair surfaces in the window it was given. Read an affair's texts with the per-affair recipe above.

## privatim-ch — privatim (Konferenz der schweizerischen Datenschutzbeauftragten) [standard/candidate, rotation, lookback 26 h, rss, rel A]
url https://www.privatim.ch/de/ · feed https://www.privatim.ch/de/feed/
probe: failed — feed unreadable via both transports: direct=(https://www.privatim.ch/de/feed/ serves an HTML page, not a feed); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: invalid/revoked (H)
notes …side; max_staleness_days set to 270 for this low-cadence regulator forum, re-judge when the check can read the live listing. | 2026-12-03 (platform review, v4.64): the WordPress feed https://www.privatim.ch/de/feed/ reads directly with dates (ten items, newest 2026-10-13, the same as WebFetch's listing), so the record reads through its feed and the health check judges it from inside the container.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press closes `slice.S4.md` and is S4's alone: leave its headlines to S4. Use your own `news-search` for a named lead or a term your records raise, and claim a story before you drill it.

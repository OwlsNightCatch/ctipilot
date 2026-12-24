# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, as your slice's authority and regional press records report them? The planner's home-country press sweep closing `slice.S4.md` is S4's alone (v4.146: on 2026-12-19 both agents drilled the same three stories from it): leave its headlines to S4, use `news-search` in DE/FR/IT only for a named lead or a term your own records raise, and claim a story before you drill it. What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 41 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-10

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-18 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-23 iOS 27 notwendig: iPhones mit iOS 26 bleiben wohl unsicher <https://www.heise.de/news/iOS-26-Offenbar-Ende-der-Sicherheitsupdates-Umzug-auf-iOS-27-noetig-11570625.html>
  - 2026-12-23 Jetzt handeln! Angriffe auf Starface-Telefonanlagen <https://www.heise.de/news/Jetzt-handeln-Angriffe-auf-Starface-Telefonanlagen-11570389.html>
  - 2026-12-23 Datenlecks bei Kalorienzähler-App Yazio und Nestlé <https://www.heise.de/news/Datenlecks-bei-Kalorienzaehler-App-Yazio-und-Nestle-11570235.html>
  - 2026-12-23 „Passwort“ Folge 73: NemesIIS, Dangerzone, Widerrufe und Wiedergeburten <https://www.heise.de/news/Passwort-Folge-73-NemesIIS-Dangerzone-Widerrufe-und-Wiedergeburten-11484083.html> [covered? nemesiis → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net (publisher not cited, dated after its last update)]
  - 2026-12-23 Warnung vor Angriffen auf Lücken in ServiceNow AI Platform und iOS <https://www.heise.de/news/Warnung-vor-Angriffen-auf-Luecken-in-ServiceNow-AI-Platform-und-iOS-11570193.html> [covered? servicenow ai platform → 2026-12-20/servicenow-ai-platform-cve-2026-138442-unauthenticated (publisher not cited, dated after its last update)]
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 #Security: Wie Switch und Quad9 vor der Clickfix-Falle schützen <https://www.inside-it.ch/security-wie-switch-und-quad9-vor-der-clickfix-falle-schuetzen-20261221>
notes …-12-18 platform review: `extract <article>` returns the full article (v4.144 appends the __NEXT_DATA__ text the paywall view cuts). Do not use `url --direct`: it prints thousands of characters of CSS.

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
probe: new, 6 unseen in-window item(s)
  - 2026-12-23 Rilevate vulnerabilità in prodotti Progress Sitefinity <https://www.acn.gov.it/portale/w/rilevate-vulnerabilita-in-prodotti-progress-sitefinity>
  - 2026-12-23 GL.iNet: rilevate vulnerabilità in diversi modelli di router e KVM <https://www.acn.gov.it/portale/w/gl.inet-rilevate-vulnerabilita-in-diversi-modelli-di-router-e-kvm>
  - 2026-12-23 Samba: disponibile PoC per lo sfruttamento della CVE-2026-125632 <https://www.acn.gov.it/portale/w/samba-disponibile-poc-per-lo-sfruttamento-della-cve-2026-125632> [covered? CVE-2026-125632 → 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure (publisher not cited, dated after its last update)]
  - 2026-12-23 Aggiornamenti di sicurezza per prodotti MongoDB <https://www.acn.gov.it/portale/w/aggiornamenti-di-sicurezza-per-prodotti-mongodb-9>
  - 2026-12-23 Risolte vulnerabilità in prodotti Elastic <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-elastic-6>
  - 2026-12-23 Adobe: aggiornamenti di sicurezza <https://www.acn.gov.it/portale/w/adobe-aggiornamenti-di-sicurezza-31>
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-23 1Password piraté après un faux entretien d’embauche <https://dcod.ch/2026/12/23/1password-faux-entretien-intrusion-github/> [covered? 1password → 2026-11-26/1password-employee-github-account-backend-compromise (publisher not cited, dated after its last update)]
  - 2026-12-23 Artex devient l’outil d’attaque IA le plus utilisé <https://dcod.ch/2026/12/23/artex-agents-ia-attaques-reseaux/>
  - 2026-12-23 Récap suisse du 23 décembre : La Vaudoise subit un vol de données <https://dcod.ch/2026/12/23/recap-suisse-23-decembre-2026/>
  - 2026-12-23 IA et cybersécurité : 12 actualités clés du 23 décembre 2026 (dont Google Search) <https://dcod.ch/2026/12/23/ia-et-cybersecurite-23-decembre-2026/>
  - 2026-12-23 Expresso du 23 décembre : Apple corrige une zero-day sur iPhone <https://dcod.ch/2026/12/23/expresso-23-decembre-2026/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 26 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 8 unseen in-window item(s)
  - 2026-12-23 Nvidia prépare une direction collégiale en cas de départ de Jensen Huang <https://www.lemondeinformatique.fr/it-direction/nvidia-prepare-une-direction-collegiale-en-cas-de-depart-de-jensen-huang>
  - 2026-12-23 En 2026, les datacenters IA redessinent la carte des câbles sous-marins <https://www.lemondeinformatique.fr/infrastructure-cloud/en-2026-les-datacenters-ia-redessinent-la-carte-des-cables-sous-marins>
  - 2026-12-23 ElevenLabs lance ElevenAI, un assistant IA pour automatiser les comptes rendus de réunion <https://www.lemondeinformatique.fr/applications-developpement/elevenlabs-lance-elevenai-un-assistant-ia-pour-automatiser-les-comptes-rendus-de-reunion>
  - 2026-12-23 Identité numérique européenne : le portefeuille EUDI attendu en France courant 2027 <https://www.lemondeinformatique.fr/donnees-ia/identite-numerique-europeenne-le-portefeuille-eudi-attendu-en-france-courant-2027>
  - 2026-12-23 Bpifrance crée un laboratoire de recherche en IA appliquée aux métiers bancaires <https://www.lemondeinformatique.fr/it-direction/bpifrance-cree-un-laboratoire-de-recherche-en-ia-appliquee-aux-metiers-bancaires>
  - 2026-12-23 Na-Young Choi (Microsoft France): « L'enjeu maintenant, c'est de faire rentrer l'IA dans les processus métiers » <https://www.lemondeinformatique.fr/donnees-ia/na-young-choi-l-enjeu-maintenant-c-est-de-faire-rentrer-l-ia-dans-les-processus-metiers>
  - 2026-12-23 Anthropic peine à contrôler ses propres agents IA, selon une évaluation indépendante <https://www.lemondeinformatique.fr/donnees-ia/anthropic-peine-a-controler-ses-propres-agents-ia-selon-une-evaluation-independante>
  - 2026-12-23 La 6G devra atteindre 36 Gbit/s et détecter des objets non connectés <https://www.lemondeinformatique.fr/infrastructure-cloud/la-6g-devra-atteindre-36-gbit-s-et-detecter-des-objets-non-connectes>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ncsc-ie — NCSC Ireland [standard/active, new, lookback 26 h, rss, rel A]
url https://www.ncsc.gov.ie/news/ · feed https://www.ncsc.gov.ie/news/alerts.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Ivanti ITSM Cyber Security Incident <https://www.ncsc.gov.ie/pdfs/Invanti_ITSM_Security_incident.pdf>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-23T14:30Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-23 Dutch retailers extend gift card validity after cyber incident <https://nltimes.nl/2026/12/23/dutch-retailers-extend-gift-card-validity-cyber-incident>
  - 2026-12-23 Belgium's planned toll, strongly opposed in the Netherlands, may miss its May 1 deadline <https://nltimes.nl/2026/12/23/belgiums-planned-toll-strongly-opposed-netherlands-may-miss-its-may-1-deadline>
  - 2026-12-23 The number of traffic offenders required to take correctional courses continues to rise <https://nltimes.nl/2026/12/23/number-traffic-offenders-required-take-correctional-courses-continues-rise>
  - 2026-12-23 Dutch seal sanctuary avoids bankruptcy after reaching deal with creditors <https://nltimes.nl/2026/12/23/dutch-seal-sanctuary-avoids-bankruptcy-reaching-deal-creditors>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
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
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 Cyberangriff: W3C über öffentlichen HTML-Validator gehackt <https://www.golem.de/news/cyberangriff-w3c-ueber-oeffentlichen-html-validator-gehackt-2612-216681.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 2 unseen in-window item(s)
  - 2026-12-23 Firmen und Behörden hängen über die Festtage ihre Server vom Internet ab – aus Angst vor KI-getriebenen Cyberangriffen <https://www.nzz.ch/schweiz/firmen-und-behoerden-haengen-ueber-die-festtage-ihre-server-vom-internet-ab-aus-angst-vor-ki-getriebenen-cyberangriffen-ld.10098550>
  - 2026-12-23 IT-Sicherheit war bisher Nebensache. Das rächt sich mit KI. Es ist Zeit für ein radikales Umdenken <https://www.nzz.ch/pro/it-sicherheit-war-bisher-nebensache-das-raecht-sich-mit-ki-es-ist-zeit-fuer-ein-radikales-umdenken-ld.10098460>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 43 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items srf-news` lists them) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-23 Auswirkung Hackerangriff – Umsatzeinbussen: Keine Fischereipatente wegen Hackerangriff <https://www.srf.ch/news/schweiz/auswirkung-hackerangriff-umsatzeinbussen-keine-fischereipatente-wegen-hackerangriff>
  - 2026-12-23 Cyberangriffe auf Banken – So viel Bargeld sollte man laut Behörden zu Hause haben <https://www.srf.ch/news/wirtschaft/cyberangriffe-auf-banken-so-viel-bargeld-sollte-man-laut-behoerden-zu-hause-haben>
  - 2026-12-24 Krieg in der Ukraine – SpaceX: Starlink-Tempolimit in Ukraine teilweise aufgehoben <https://www.srf.ch/news/international/ukraine/krieg-in-der-ukraine-spacex-starlink-tempolimit-in-ukraine-teilweise-aufgehoben>
  - 2026-12-23 Kommissarische UNO-Leitung – Catherine Pollard als Übergangs-Generalsekretärin bestätigt <https://www.srf.ch/news/international/kommissarische-uno-leitung-catherine-pollard-als-uebergangs-generalsekretaerin-bestaetigt>
  - 2026-12-23 7 NL-Spiele vor Weihnachten – Bern gewinnt Zähringer Derby – erster Sieg für Jokinen mit Biel <https://www.srf.ch/sport/eishockey/national-league/7-nl-spiele-vor-weihnachten-bern-gewinnt-zaehringer-derby-erster-sieg-fuer-jokinen-mit-biel>
  - … 38 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 4 unseen in-window item(s)
  - 2026-12-23 BFU – Smyths Toys ruft den Velohelm «Verve Black» wegen Kopfverletzungsgefahr zurück <https://www.admin.ch/de/newnsb/joGKbBQMybMk>
  - 2026-12-23 Öffentliche Warnung: Blei in «Cinnamon Powder» (Zimtpulver) der Marke TRS <https://www.admin.ch/de/newnsb/Jkelbg0yBRXO>
  - 2026-12-23 Zwei neue Mitglieder in der Direktion des IGE <https://www.admin.ch/de/newnsb/8hQWVgn7hTHI>
  - 2026-12-23 Bundesanwaltschaft klagt Geschäftsmann wegen gewerbsmässigen Betrugs im Umfang von USD 50 Millionen und wegen Urkundenfälschung an <https://www.admin.ch/de/newnsb/xSacZvOIVr4L>
notes …6-12-18 2026-12-18: listing page renders titles only; the release id is in the raw HTML (url subcommand), href /de/newnsb/<id>, then extract https://www.admin.ch/de/newnsb/<id> reads the release whole

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 9 unseen in-window item(s)
  - 2026-12-23 Microsoft Edge pourra synchroniser vos mots de passe avec Copilot à partir de janvier 2027 <https://www.it-connect.fr/edge-copilot-synchronisation-mots-de-passe/>
  - 2026-12-23 Noyau Linux : 548 CVE publiées en une journée, dont une faille vieille de 14 ans <https://www.it-connect.fr/noyau-linux-548-cve-faille-tun-cve-2026-146388/>
  - 2026-12-23 Claude Code : comment connecter votre compte Canva via MCP ? <https://www.it-connect.fr/claude-code-comment-connecter-votre-compte-canva-via-mcp/>
  - 2026-12-23 PowerToys 0.103 est disponible : Microsoft améliore la stabilité et la Palette de commandes <https://www.it-connect.fr/powertoys-0-103-nouveautes/>
  - 2026-12-23 Magnolia : une future alternative européenne à Let’s Encrypt, avec des certificats post-quantiques gratuits <https://www.it-connect.fr/magnolia-alternative-europeenne-lets-encrypt-post-quantique/> [covered? magnolia → 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template (publisher not cited, dated after its last update)]
  - 2026-12-23 immich 4.0 est là : connexion par passkey, photos HDR… Quelles sont les nouveautés ? <https://www.it-connect.fr/immich-4-0-nouveautes/>
  - 2026-12-23 Windows 11 : Microsoft va supprimer le BIOS Legacy, plus moyen de se passer de l’UEFI <https://www.it-connect.fr/windows-11-fin-bios-legacy-uefi/>
  - 2026-12-23 RCS2Shell : des messages RCS piégés permettaient de pirater Google Messages, sans aucun clic <https://www.it-connect.fr/rcs2shell-faille-google-messages-rcs/>
  - 2026-12-23 DigiCert : un script voleur de cartes bancaires découvert sur la page de paiement du site officiel <https://www.it-connect.fr/digicert-skimmer-cartes-bancaires-quickfetch/>
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 5 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-23 Genève ferme certains services en ligne durant les fêtes pour éviter des cyberattaques <https://www.rts.ch/info/regions/geneve/2026/article/cyberattaques-geneve-renforce-sa-securite-durant-les-fetes-29458020.html?rts_source=rss_t>
  - 2026-12-23 Comment le canton de Vaud va continuer à fonctionner sans budget pour 2027 <https://www.rts.ch/info/regions/vaud/2026/article/canton-de-vaud-comment-l-etat-fonctionnera-sans-budget-2027-29457712.html?rts_source=rss_t>
  - 2026-12-23 Avec 'Ray's a Laugh', Richard Billingham plonge Vevey dans l'Angleterre ouvrière des années 1990 <https://www.rts.ch/info/culture/arts-visuels/2026/article/richard-billingham-ses-photos-cultes-exposees-a-vevey-29449884.html?rts_source=rss_t>
  - 2026-12-23 Le journal bilingue Biel Bienne est paru une dernière fois ce mercredi <https://www.rts.ch/info/regions/berne/2026/article/biel-bienne-le-journal-bilingue-disparait-apres-49-ans-29457727.html?rts_source=rss_t>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items rts-info-regions-rss`
notes …9T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 3 unseen in-window item(s)
  - 2026-12-23 Erstmals stabilisiert eine Mega-Batterie das Schweizer Stromnetz <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/erstmals-stabilisiert-eine-mega-batterie-das-schweizer-stromnetz/92566387?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-23 UNO: Fünf Kuriositäten im Palais des Nations <https://www.swissinfo.ch/ger/internationales-genf/uno-f%c3%bcnf-kuriosit%c3%a4ten-im-palais-des-nations/92537931?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-23 Was ein Fondue mit Weltpolitik zu tun hat <https://www.swissinfo.ch/ger/aussenpolitik/was-ein-fondue-mit-weltpolitik-zu-tun-hat/92507264?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 113 unseen in-window item(s) · the 4 with a security word in the title lead, newest first within each group
  - 2026-12-23 Interdiscount offenbar ebenfalls Opfer von Hackerangriff <https://www.cash.ch/news/interdiscount-offenbar-ebenfalls-opfer-von-hackerangriff-994780>
  - 2026-12-23 Energieversorger in Österreich gehackt: Zahlreiche Kunden betroffen <https://www.cash.ch/news/energieversorger-in-osterreich-gehackt-zahlreiche-kunden-betroffen-994773>
  - 2026-12-23 Adecco untersucht möglichen Cyberangriff <https://www.cash.ch/news/top-news/adecco-untersucht-moglichen-cyberangriff-994736>
  - 2026-12-23 Visilab Opfer eines Cyberangriffs <https://www.cash.ch/news/visilab-opfer-eines-cyberangriffs-994715>
  - 2026-12-23 Brasilien: Anschläge um Lulas Amtseinführung geplant <https://www.cash.ch/news/brasilien-anschlage-um-lulas-amtseinfuhrung-geplant-994794>
  - 2026-12-23 Aktien New York Schluss: Weiter aufwärts - Dow über 50.000 Punkten <https://www.cash.ch/news/aktien-new-york-schluss-weiter-aufwarts-dow-uber-50000-punkten-994792>
  - 2026-12-23 Erste von drei Waffenruhen im Ukraine-Krieg beginnt <https://www.cash.ch/news/erste-von-drei-waffenruhen-im-ukraine-krieg-beginnt-994790>
  - … 106 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen · recipe `sitemap https://www.bs.ch/medienmitteilungen --prefix https://www.bs.ch/medienmitteilungen/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Kantonspolizei erinnert an geltendes Feuerwerksverbot Justiz- und Sicherheitsdepartement In den vergangenen Wochen sind bei der Kantonspolizei Basel-Stadt vermehrt Meldungen aus der Bevölkerung über d <https://www.bs.ch/medienmitteilungen/jsd/2026-kantonspolizei-erinnert-geltendes-feuerwerksverbot>
  -  Ein erfolgreicher Basler Weihnachtsmarkt 2026 geht zu Ende Präsidialdepartement Heute endet der Basler Weihnachtsmarkt auf dem Münsterplatz, Barfüsserplatz und Claraplatz, der sich auch in diesem Jahr <https://www.bs.ch/medienmitteilungen/pd/2026-ein-erfolgreicher-basler-weihnachtsmarkt-2026-geht-zu-ende>
notes …ct` per item (S2). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the listing's release links read as an undated sitemap (24 items).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 5 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Weil sich ihrer Meinung nach die Linkspartei nicht genug für die geräumten Bewohner in der Rigaer Straße 94 eingestetzt hat, haben linke Aktivisten das Büro von Fraktionschefin Elif Eralp in Berlin be <https://www.rbb24.de/politik/beitrag/2026/12/elif-eralp-wahlkreisbuero-linke-aktivisten-besetzt.html>
  -  Gesunkene Asylbewerberzahlen Weniger stationäre Kontrollen an deutschen Grenzen ab Januar <https://www.rbb24.de/politik/beitrag/2026/12/weniger-stationaere-kontrollen-an-deutschlands-grenzen-januar.html>
  -  Wahlkreis Frankfurt (Oder) - Oder-Spree Verdacht auf Alkoholfahrt: Ermittlungen gegen AfD-Bundestagsabgeordneten Galla <https://www.rbb24.de/politik/beitrag/2026/12/verdacht-alkohol-fahrt-afd-oder-spree.html>
  -  Start der Kontrollen im April Brandenburg will verdeckte Grenzfahnder einsetzen <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-2027-mobile-fahndungsgruppen-grenzregion-polen-kontrolle-innenminister-jan-redmann.html>
  -  Cottbus "Haus des Jugendrechts" soll sich um junge Intensivtäter kümmern <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-cottbus-haus-des-jugendrechts-jugendgewalt-polizei-staatsanwaltschaft-stadt.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 33 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-23 Spionageskandal bei Nvidia: Übergangsteam für Nachfolge von Huang <https://www.tagesschau.de/wirtschaft/unternehmen/nvidia-uebergangsteam-100.html>
  - 2026-12-24 USA kündigen weitere Pause im Handelsstreit mit China an <https://www.tagesschau.de/ausland/amerika/usa-china-handelsstreit-122.html>
  - 2026-12-24 "Gegenmittel zu Hass und Wut" - Steinmeier ermutigt zur Dankbarkeit <https://www.tagesschau.de/inland/innenpolitik/steinmeier-weihnachtsansprache-126.html>
  - 2026-12-23 Kiew und Moskau warnen sich gegenseitig vor Bruch der Waffenruhe <https://www.tagesschau.de/ausland/europa/russland-ukraine-waffenruhe-114.html>
  - … 29 more: `python3 tools/plan_sweep.py <run-id> --items tagesschau`
notes …uns. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## cert-agid — CERT-AGID (Italian public-administration CERT) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://cert-agid.gov.it/news/ · feed https://cert-agid.gov.it/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-23 BTMob RAT diffuso via SMS attraverso un falso sito della Regione Toscana <https://cert-agid.gov.it/news/btmob-rat-diffuso-via-sms-attraverso-un-falso-sito-della-regione-toscana/>
  - 2026-12-23 Falso rimborso INPS: un operatore guida la vittima in tempo reale <https://cert-agid.gov.it/news/falso-rimborso-inps-un-operatore-guida-la-vittima-in-tempo-reale/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## vd-grand-conseil — Etat de Vaud, Grand Conseil (session agendas) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/seance-gc/1033714 · recipe `sitemap https://www.vd.ch/gc/seances-du-grand-conseil --prefix https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Séance du Grand Conseil du mardi 12 janvier 2027 <https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/seance-gc/1033725>
notes …2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the session listing read as an undated sitemap (257 detail-seance links, newest first).

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 2 unseen in-window item(s)
  - 2026-12-23 Interdiscount offenbar ebenfalls Opfer von Hackerangriff <https://www.watson.ch/wirtschaft/schweiz/984206371-cyberangriffe-auf-die-schweiz-interdiscount-offenbar-opfer-von-angriff>
  - 2026-12-23 Kanton Solothurn schränkt Online-Dienste temporär ein <https://www.watson.ch/schweiz/digital/811769104-kanton-solothurn-schraenkt-online-dienste-temporaer-ein>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 5 unseen in-window item(s)
  - 2026-12-23 «Schweizer Museen verzeichen Rekordanzahl an Besuchen, aber bei der Digitalisierung happert es.» <https://onlinereports.ch/a/gelesen-gedacht-srfch-kultur-kompakt-verzeichen-und-happert>
  - 2026-12-23 IWB hatten keine festen Abnehmer für Birsfelder Wasserstoff <https://onlinereports.ch/a/iwb-hatten-keine-festen-abnehmer-fuer-birsfelder-wasserstoff>
  - 2026-12-23 Wünsche verbinden <https://onlinereports.ch/a/das-wort-zum-bild-wuensche-verbinden>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items onlinereports-ch`
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 13 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Luganese In fiamme un casale nel nucleo di Figino <https://www.cdt.ch/news/ticino/in-fiamme-un-casale-nel-nucleo-di-figino-447998>
  -  Cinema La Lavizzara fra le finaliste dei premi europei per le location <https://www.cdt.ch/news/ticino/la-lavizzara-fra-le-finaliste-dei-premi-europei-per-le-location-447970>
  -  Il caso Attacchi ransomware: nel mirino anche una società ticinese <https://www.cdt.ch/news/ticino/attacchi-ransomware-nel-mirino-anche-una-societa-ticinese-447945>
  -  Giornico La Torre di Atto tornerà a vivere: «Ma non ne faremo un museo» <https://www.cdt.ch/news/ticino/la-torre-di-atto-tornera-a-vivere-ma-non-ne-faremo-un-museo-447906>
  -  Processi Cinque condanne per gli addentellati dei due «sequestracci» <https://www.cdt.ch/news/ticino/cinque-condanne-per-gli-addentellati-dei-due-sequestracci-447902>
  -  Bellinzona Quei posteggi tanto sospirati <https://www.cdt.ch/news/ticino/quei-posteggi-tanto-sospirati-447989>
  -  Lugano Il Lido San Domenico adesso è pronto a ripartire <https://www.cdt.ch/news/ticino/il-lido-san-domenico-adesso-e-pronto-a-ripartire-447995>
  -  Luganese Vecchie regole sul Pian Scairolo: i Comuni annunciano battaglia <https://www.cdt.ch/news/ticino/vecchie-regole-sul-pian-scairolo-i-comuni-annunciano-battaglia-447971>
  -  Processo bis Calice di vino conficcato nel collo, pena ridotta in Appello <https://www.cdt.ch/news/ticino/calice-di-vino-conficcato-nel-collo-pena-ridotta-in-appello-447899>
  -  In aula Tredici mesi sospesi per lo studente spacciatore <https://www.cdt.ch/news/ticino/tredici-mesi-sospesi-per-lo-studente-spacciatore-447898>
  -  Chiasso Sul futuro delle finanze si è rischiato il sorteggio <https://www.cdt.ch/news/ticino/sul-futuro-delle-finanze-si-e-rischiato-il-sorteggio-447896>
  -  Lugano Asili nido super affollati con liste d’attesa lunghissime <https://www.cdt.ch/news/ticino/asili-nido-super-affollati-con-liste-dattesa-lunghissime-447895>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items cdt-ch-ticino`
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## bsi-press — BSI (Bundesamt fuer Sicherheit in der Informationstechnik) Pressemitteilungen [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/pressemitteilungen_node.html · feed https://www.bsi.bund.de/SiteGlobals/Functions/RSSFeed/RSSNewsfeed/RSSNewsfeed_Presse_Veranstaltungen.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-23 BSI veröffentlicht Prüfsystematik für KI-Systeme <https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261223_KI_A5-Major-Release.html>
notes …which extract reads cleanly. | 2026-12-03 (platform review): the BSI press and events feed carries every press release with its date, so the probe reads it. Most releases are consumer awareness items.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 89 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-23 Schutz vor Cyberangriffen: Solothurn, Basel-Stadt und Basel-Landschaft sperren Zugriffe aus dem Ausland <https://www.20min.ch/story/schweizer-kantone-schotten-sich-ab-cyberangriffe-hacker-festtage-geoblocking-103690907>
  - 2026-12-24 Panettone-Fans kommen von weit her – sogar aus den Philippinen <https://www.20min.ch/story/st-gallen-sogar-kunden-aus-den-philippinen-schlange-stehen-fuer-panettone-103690119>
  - 2026-12-24 Weihnachten in Bundesbern: So verbringen Politiker die Festtage <https://www.20min.ch/story/weihnachtet-in-bundesbern-gaemsen-fondue-halligalli-so-verbringen-politiker-die-festtage-103690966>
  - 2026-12-24 Google-Rezension: Frau ärgert sich über Latex-Gäste in Zürcher Restaurant <https://www.20min.ch/story/zuercher-niederdorf-frau-empoert-ueber-gast-mit-latex-maske-restaurant-kontert-103690186>
  - … 85 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 26 h, bridge, rel A]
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

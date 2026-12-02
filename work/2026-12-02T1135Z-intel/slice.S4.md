# Slice S4 — 14 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, unseen by any entry: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## databreaches-net — DataBreaches.net [standard/active, new, lookback 24 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 7 unseen in-window item(s)
  - 2026-12-01 UK: Home care supplier allegedly hacked, patient data leaked <https://databreaches.net/2026/12/01/uk-home-care-supplier-allegedly-hacked-patient-data-leaked/>
  - 2026-12-01 Relax, Anthropic Probably Didn’t Break Encryption. But It Could Pose a Post-Quantum Threat <https://databreaches.net/2026/12/01/relax-anthropic-probably-didnt-break-encryption-but-it-could-pose-a-post-quantum-threat/>
  - 2026-12-01 Fr: Bordeaux Hospital Confirms Patient-Record Data Stolen in Cyberattack <https://databreaches.net/2026/12/01/fr-bordeaux-hospital-confirms-patient-record-data-stolen-in-cyberattack/>
  - 2026-12-01 In: Shivam Medisoft confirms extortion demand amid alleged breach of 13.6M patient records <https://databreaches.net/2026/12/01/in-shivam-medisoft-confirms-extortion-demand-amid-alleged-breach-of-13-6m-patient-records/>
  - 2026-12-01 NL: Foundation takes Odido to court: demands at least 500 euros in compensation per victim <https://databreaches.net/2026/12/01/nl-foundation-takes-odido-to-court-demands-at-least-500-euros-in-compensation-per-victim/>
  - 2026-12-01 HK: Privacy Commissioner urges mandatory data breach reporting after criticising large firms <https://databreaches.net/2026/12/01/hk-privacy-commissioner-urges-mandatory-data-breach-reporting-after-criticising-large-firms/>
  - 2026-12-01 Hackers Exploit Turnitin Flaws, Access Systems for 54 Days <https://databreaches.net/2026/12/01/hackers-exploit-turnitin-flaws-access-systems-for-54-days/>
notes …), so fetch_method moves from webfetch to rss; per-article pages still return 403 on extract, jina and WebFetch, so each lead is corroborated through the outlet it relays or the primary it names (S4).

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 24 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 20 unseen in-window item(s)
  - 2026-12-02 Naoli Bijoux <https://frenchbreaches.com/alertes/naoli-bijoux-mx5cftvpho3iafqp6af>
  - 2026-12-02 Famille de Dingue (via Arobases) <https://frenchbreaches.com/alertes/famille-de-dingue-via-arobases-mx3xsyrk22z1a12iil8>
  - 2026-12-02 Pharmacie Rolland (via Arobases) <https://frenchbreaches.com/alertes/pharmacie-rolland-via-arobases-mx5cajpyb60zyv96jss>
  - 2026-12-02 Holly Party (via Arobases) <https://frenchbreaches.com/alertes/holly-party-via-arobases-mx5c7v72463uk0npd4>
  - 2026-12-02 Biotyfull Box <https://frenchbreaches.com/alertes/biotyfull-box-mx5c4kow2blh1rjwbeq>
  - 2026-12-01 Gold Nord <https://frenchbreaches.com/alertes/gold-nord-mudzc7glcyzdf9wvd7v>
  - 2026-12-01 ClubVET Shop <https://frenchbreaches.com/alertes/clubvet-shop-mx59yaw3kenwdu3a9jm>
  - 2026-12-01 SOS Oxygène <https://frenchbreaches.com/alertes/sos-oxyg-ne-mx52ktq92fis1pparfn>
  - 2026-12-01 Le Monde de l’Observation <https://frenchbreaches.com/alertes/le-monde-de-l-observation-mx42ixx8qkbl59y7q5b>
  - 2026-12-01 Vendée Habitat (via Flatchr) <https://frenchbreaches.com/alertes/vend-e-habitat-via-flatchr-mx510r4n10xrb7km019j>
  - 2026-12-01 Maerki Baumann <https://frenchbreaches.com/alertes/maerki-baumann-mx4y32atvg6bpo8x5d>
  - 2026-12-01 Ville d'Antibes Juan-les-Pins <https://frenchbreaches.com/alertes/ville-d-antibes-juan-les-pins-mx4xyk64yv354egwfbm>
  - … 8 more in work/<run-id>/probe.json
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## next-ink — Next (next.ink) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 13 unseen in-window item(s)
  - 2026-12-02 Google attaquée en justice pour l’intégration forcée de Gemini dans les écoles américaines <https://next.ink/271542/google-attaquee-en-justice-pour-lintegration-forcee-de-gemini-dans-les-ecoles-americaines/>
  - 2026-12-02 AWS re:Invent : un premier modèle ouvert, du contrôle d’agents et une suite bureautique <https://next.ink/271598/aws-reinvent-un-premier-modele-ouvert-du-controle-dagents-et-une-suite-bureautique/>
  - 2026-12-02 Semi-conducteurs : le plan de la France pour renforcer sa souveraineté <https://next.ink/270993/semi-conducteurs-le-plan-de-la-france-pour-renforcer-sa-souverainete/>
  - 2026-12-02 Apple accuse OpenAI d’avoir dérobé 481 secrets d’affaires <https://next.ink/271439/apple-accuse-openai-davoir-derobe-481-secrets-daffaires/>
  - 2026-12-02 Meta lance la commercialisation du Charm, un galet pour parler à Muse sans smartphone <https://next.ink/271476/meta-lance-la-commercialisation-du-charm-un-galet-pour-parler-a-muse-sans-smartphone/>
  - 2026-12-02 NVIDIA : Jensen Huang admet « de graves erreurs », mais il a du mal à convaincre <https://next.ink/271488/nvidia-jensen-huang-admet-de-graves-erreurs-mais-il-a-du-mal-a-convaincre/>
  - 2026-12-01 ☕️ Shadow toujours à l’arrêt après des attaques <https://next.ink/brief-article/shadow-toujours-a-larret-apres-des-attaques/>
  - 2026-12-01 Quatre ans d’IA générative : d’une « démo maladroite » à l’omniprésence <https://next.ink/271372/quatre-ans-dia-generative-dune-demo-maladroite-a-lomnipresence/>
  - 2026-12-01 Évolution de l’IA : OpenAI veut de l’auto-régulation, Anthropic milite pour une loi <https://next.ink/271385/evolution-de-lia-openai-veut-de-lauto-regulation-anthropic-milite-pour-une-loi/>
  - 2026-12-01 Une application a caché le logiciel espion UltraMob sur l’App Store pendant six mois <https://next.ink/271366/une-application-a-cache-le-logiciel-espion-ultramob-sur-lapp-store-pendant-six-mois/>
  - 2026-12-01 ☕️ « Slopaganda », mot de l’année pour Oxford University Press <https://next.ink/brief-article/slopaganda-mot-de-lannee-pour-oxford-university-press/>
  - 2026-12-01 Quantique : les start-up lèvent des millions, la France et l’Europe misent des milliards <https://next.ink/271192/quantique-les-start-up-levent-des-millions-la-france-et-leurope-misent-des-milliards/>
  - … 1 more in work/<run-id>/probe.json
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 57 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 14 unseen in-window item(s)
  - 2026-12-02 Sicherheitsvorfall bei Ernährungs-App Yazio mit Datenabfluss <https://borncity.com/blog/2026/12/02/sicherheitsvorfall-bei-ernaehrungs-app-yazio-mit-datenabfluss/>
  - 2026-12-02 Google "AI Threat Tracker"-Report sieht vollautomatische Angriffe <https://borncity.com/blog/2026/12/02/google-ai-threat-tracker-report-angriffe-laufen-vollautomatisch-ab/>
  - 2026-12-01 CBackup-Dienst und Seite wird zum 1. Juni 2027 eingestellt <https://borncity.com/blog/2026/12/02/cbackup-dienst-und-seite-wird-zum-1-juni-2027-eingestellt/>
  - 2026-12-01 Microsoft verrät, warum die M365-Companion-Apps eingestellt und entfernt werden <https://borncity.com/blog/2026/12/02/microsoft-verraet-warum-die-m365-companion-apps-entfernt-werden/>
  - 2026-12-01 ProjectLibre als Ersatz für das eingestellt Microsoft Project Online <https://borncity.com/blog/2026/12/01/projectlibre-als-ersatz-fuer-das-eingestellt-microsoft-project-online/>
  - 2026-12-01 PowerShell-Script zum Scan problematischer Active Directory-Konstellationen <https://borncity.com/blog/2026/12/01/powershell-script-zum-scan-problematischer-active-directory-konstellationen/>
  - 2026-12-01 App-Störung bei HandyTicket Deutschland und Deutschlandticket durch Cyberangriff? <https://borncity.com/blog/2026/12/01/app-stoerung-bei-handyticket-deutschland-und-deutschlandticket-durch-cyberangriff/>
  - 2026-12-01 Sicherheits-News zum 1.12.2026 (Flightradar 24, Impossible Cloud, Wolters Kluwer etc.) <https://borncity.com/blog/2026/12/01/sicherheits-news-zum-1-12-2026-flightradar-24-impossible-cloud-wolters-kluvers-etc/>
  - 2026-11-30 Cacti patcht 0-Day-Schwachstellen (29.11.2026); Sicherheitsvorfall bei Strato? <https://borncity.com/blog/2026/11/30/cacti-patcht-vier-0-day-schwachstellen/>
  - 2026-11-30 Sicherheits-News zum 30.11.2026: Angriff auf Bazaarvoice; DM und Rossmann Opfer <https://borncity.com/blog/2026/11/30/sicherheits-news-zum-30-11-2026-angriff-auf-bazaarvoice-dm-und-rossmann-opfer/>
  - 2026-11-30 Störung beim Online-Banking (Ing, Sparkasse) zum 30. Nov. 2026 <https://borncity.com/blog/2026/11/30/stoerung-beim-online-banking-ing-sparkasse-zum-30-nov-2026/>
  - 2026-11-30 WEMAG-Gruppe Opfer eines Cyberangriffs auf Hosting-Dienstleister <https://borncity.com/blog/2026/11/30/wemag-gruppe-opfer-eines-cyberangriffs-auf-hosting-dienstleister/>
  - … 2 more in work/<run-id>/probe.json
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, rotation, lookback 57 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico
notes …`extract` per article (S4). | 2026-11-30 (S4): Google News RSS search works through the bridge for Swiss local stories the US-geolocated WebSearch misses: `fetch_source.py feed 'https://news.google.com/rss/search?q=<query>+when:7d&hl=fr&gl=CH&ceid=CH:fr' 20` (use gl=CH); item links are Google redirect pages, so resolve the real article with a title-matched WebSearch limited to the outlet's domain.

## bitdefender-threat-debrief — Bitdefender Business Insights (Threat Debrief) [standard/active, rotation, lookback 33 h, webfetch, rel B]
url https://www.bitdefender.com/en-us/blog/businessinsights/
notes …tel run 2026-11-04T0256Z): Business Insights research (for example the 3AM report of 2026-11-03) now publishes on https://businessinsights.bitdefender.com/<slug>, not under www.bitdefender.com/en-us/blog/businessinsights/; `extract` of the article reads it in full, so the record url may miss new posts. | 2026-11-05 (S4): `feed https://www.bitdefender.com/nuxt/api/en-us/rss/businessinsights/` works

## bleepingcomputer — BleepingComputer [standard/active, rotation, lookback 33 h, webfetch, rel B]
url https://www.bleepingcomputer.com/news/security/
notes …2026-07-14 intel run: contributed corroboration for CrashStealer (macOS infostealer). | 2026-10-03 S4: `feed https://www.bleepingcomputer.com/feed/ 15` now returns 15 dated items on the direct transport (the earlier 403 note no longer holds); `extract <article>` reads cleanly. (2026-10-03T0404Z-intel) | 2026-11-18 run: the feed stops at 15 items; read the `/news/security/` listing for older posts.

## cnil-fr — CNIL France [standard/active, rotation, lookback 33 h, bridge, rel A]
url https://www.cnil.fr/fr/actualites · recipe `url --direct https://www.cnil.fr/fr/actualites`
notes …relative hrefs. | 2026-11-02 intel run (S4): `url https://www.cnil.fr/fr/actualites` returned a full dated listing. | 2026-11-19: the origin answered 503 (maintenance page) and the health check fell through to the metered reader; health_cmd now pins `url --direct` so a 503 reports as transport failure and never spends reader credit. Scheduled fires read the listing with `url --direct` or WebFetch.

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, rotation, lookback 33 h, bridge, rel C]
url https://www.cyberdaily.au/security
notes …daily.au/security` returns a dated listing with article hrefs and `extract <article>` reads cleanly. Reliability C: cite the quoted victim statement, not the outlet's framing. | 2026-10-25 (S4): `extract https://www.cyberdaily.au/security` returns the dated listing with hrefs (header date lags) and `extract <article>` reads cleanly. | 2026-11-10: `extract` reads article pages cleanly (2026-11-10).

## cyberinsider — CyberInsider [standard/active, rotation, lookback 33 h, webfetch, rel C]
url https://cyberinsider.com
notes …fore acting. | 2026-10-19 intel run S4: the homepage lists undated items in non-chronological order; listing position is not recency, the article `extract` carries the date. | 2026-10-25 (S4): listing extract returns undated, non-chronological items with a stale metadata date; per-article fetches are needed to date an item. | 2026-11-05 (S4): `feed https://cyberinsider.com/feed/` gives dated items

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/candidate, rotation, lookback 33 h, bridge, rel C]
url https://fuitesinfos.fr
notes …11-17 intel run: `url --direct https://fuitesinfos.fr/articles/` (trailing slash) lists /article/<date>-<slug> hrefs; `extract` reads each article. | 2026-11-29 (S4): the listing from `url --direct https://fuitesinfos.fr/articles/` now carries dated entries as JSON-LD with escaped slashes; the regex article\/(\d{4}-\d{2}-\d{2}-[a-z0-9-]+)","name":"([^"]+)" returns about 26 dated items with titles.

## piyolog — Piyolog (Piyokango) [standard/candidate, rotation, lookback 33 h, webfetch, rel B]
url https://piyolog.hatenadiary.jp/
notes …d clean 2026-09-12). Candidate -> promote to active after 3 contributing runs. | 2026-10-07 (S4): `url` on the homepage lists entry URLs and `extract` reads each entry; entry timestamps are JST. | 2026-10-29 (S4): confirmed 2026-10-29: `url https://piyolog.hatenadiary.jp/` lists entry URLs; `extract` reads each entry (JST dates); this fire it surfaced the Amadeus-JAL entry the day it was published

## venarix — VenariX [standard/active, rotation, lookback 33 h, bridge, rel B]
url https://venarix.com/blog
notes … 61 days); the listing reads fine; max_staleness_days set to 120. | 2026-10-29 (S4): `extract https://venarix.com/blog` returns the post list cleanly (the raw `url` call returns the Astro shell); newest dated post 2026-08-24, so the 120-day staleness allowance still holds | 2026-11-24 intel fire (v4.25): newest dated post 2026-08-10; the staleness allowance lapses around 2026-12-08, re-judge then.

## ico-uk — UK ICO breach notifications [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/ · recipe `ico-uk enforcement 10`
notes …and the reader pool is dead. The Welsh mirror cy.ico.org.uk is not blocked: `url --direct https://cy.ico.org.uk/sitemap.xml` gives <loc>/<lastmod> pairs and the news pages read with `extract`. | 2026-11-17 intel run: the main host answered again: `ico-uk enforcement N` returns dated items from the sitemap and `extract` reads enforcement pages (newest 2026-11-12); the Welsh mirror also still works.

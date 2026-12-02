# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, dwell time and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame incidents around the transferable lesson, never the victim's name. Shape: disclosures and regulator records first, breach journalism for discovery (`news-search` for regional press, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 13 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## databreaches-net — DataBreaches.net [standard/active, new, lookback 24 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-02 LA: Green Clinic issues public notice on cyberattack; historical patient records remain unavailable <https://databreaches.net/2026/12/02/la-green-clinic-issues-public-notice-on-cyberattack-historical-patient-records-remain-unavailable/>
  - 2026-12-02 Iran-linked crew takes aim at US waterworks, Britain’s energy sector <https://databreaches.net/2026/12/02/iran-linked-crew-takes-aim-at-us-waterworks-britains-energy-sector/>
  - 2026-12-02 PowerSchool Data Breach Lawsuit: Where the Student Data MDL Stands <https://databreaches.net/2026/12/02/powerschool-data-breach-lawsuit-where-the-student-data-mdl-stands/>
  - 2026-12-02 Attorney General James Secures $7.1 Million From Queens Behavioral Health Provider for Committing Medicaid Fraud <https://databreaches.net/2026/12/02/attorney-general-james-secures-7-1-million-from-queens-behavioral-health-provider-for-committing-medicaid-fraud/>
  - 2026-12-02 Cyberattack disrupts payments and permits in East Greenwich, Rhode Island <https://databreaches.net/2026/12/02/cyberattack-disrupts-payments-and-permits-in-east-greenwich-rhode-island/>
notes …), so fetch_method moves from webfetch to rss; per-article pages still return 403 on extract, jina and WebFetch, so each lead is corroborated through the outlet it relays or the primary it names (S4).

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 24 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 3 unseen in-window item(s), 16 triaged and dropped by an earlier fire
  - 2026-12-02 L'Opcommerce <https://frenchbreaches.com/alertes/l-opcommerce-mx6968s2tefgev2uvgl>
  - 2026-12-02 Constructys <https://frenchbreaches.com/alertes/constructys-mx675ukfwa21bsq6mw>
  - 2026-12-02 BRED Banque Populaire <https://frenchbreaches.com/alertes/bred-banque-populaire-mx66ocvixmi0e4oi71q>
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## next-ink — Next (next.ink) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 2 unseen in-window item(s), 12 triaged and dropped by an earlier fire
  - 2026-12-02 ☕️ L’ESA publie la cartographie la plus complète de la Voie lactée grâce au satellite Gaia <https://next.ink/brief-article/lesa-publie-la-cartographie-la-plus-complete-de-la-voie-lactee-grace-au-satellite-gaia/>
  - 2026-12-02 ☕️ Home Assistant renvoie désormais les nouvelles intégrations à sa Marketplace <https://next.ink/brief-article/home-assistant-renvoie-desormais-les-nouvelles-integrations-a-sa-marketplace/>
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## bitdefender-threat-debrief — Bitdefender Business Insights (Threat Debrief) [standard/active, rotation, lookback 24 h, webfetch, rel B]
url https://www.bitdefender.com/en-us/blog/businessinsights/
notes …tel run 2026-11-04T0256Z): Business Insights research (for example the 3AM report of 2026-11-03) now publishes on https://businessinsights.bitdefender.com/<slug>, not under www.bitdefender.com/en-us/blog/businessinsights/; `extract` of the article reads it in full, so the record url may miss new posts. | 2026-11-05 (S4): `feed https://www.bitdefender.com/nuxt/api/en-us/rss/businessinsights/` works

## bleepingcomputer — BleepingComputer [standard/active, rotation, lookback 24 h, webfetch, rel B]
url https://www.bleepingcomputer.com/news/security/
notes …2026-07-14 intel run: contributed corroboration for CrashStealer (macOS infostealer). | 2026-10-03 S4: `feed https://www.bleepingcomputer.com/feed/ 15` now returns 15 dated items on the direct transport (the earlier 403 note no longer holds); `extract <article>` reads cleanly. (2026-10-03T0404Z-intel) | 2026-11-18 run: the feed stops at 15 items; read the `/news/security/` listing for older posts.

## cnil-fr — CNIL France [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://www.cnil.fr/fr/actualites · recipe `url --direct https://www.cnil.fr/fr/actualites`
notes …relative hrefs. | 2026-11-02 intel run (S4): `url https://www.cnil.fr/fr/actualites` returned a full dated listing. | 2026-11-19: the origin answered 503 (maintenance page) and the health check fell through to the metered reader; health_cmd now pins `url --direct` so a 503 reports as transport failure and never spends reader credit. Scheduled fires read the listing with `url --direct` or WebFetch.

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, rotation, lookback 24 h, bridge, rel C]
url https://www.cyberdaily.au/security
notes …daily.au/security` returns a dated listing with article hrefs and `extract <article>` reads cleanly. Reliability C: cite the quoted victim statement, not the outlet's framing. | 2026-10-25 (S4): `extract https://www.cyberdaily.au/security` returns the dated listing with hrefs (header date lags) and `extract <article>` reads cleanly. | 2026-11-10: `extract` reads article pages cleanly (2026-11-10).

## cyberinsider — CyberInsider [standard/active, rotation, lookback 24 h, webfetch, rel C]
url https://cyberinsider.com
notes …fore acting. | 2026-10-19 intel run S4: the homepage lists undated items in non-chronological order; listing position is not recency, the article `extract` carries the date. | 2026-10-25 (S4): listing extract returns undated, non-chronological items with a stale metadata date; per-article fetches are needed to date an item. | 2026-11-05 (S4): `feed https://cyberinsider.com/feed/` gives dated items

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/candidate, rotation, lookback 24 h, bridge, rel C]
url https://fuitesinfos.fr
notes …11-17 intel run: `url --direct https://fuitesinfos.fr/articles/` (trailing slash) lists /article/<date>-<slug> hrefs; `extract` reads each article. | 2026-11-29 (S4): the listing from `url --direct https://fuitesinfos.fr/articles/` now carries dated entries as JSON-LD with escaped slashes; the regex article\/(\d{4}-\d{2}-\d{2}-[a-z0-9-]+)","name":"([^"]+)" returns about 26 dated items with titles.

## ico-uk — UK ICO breach notifications [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/ · recipe `ico-uk enforcement 10`
notes …and the reader pool is dead. The Welsh mirror cy.ico.org.uk is not blocked: `url --direct https://cy.ico.org.uk/sitemap.xml` gives <loc>/<lastmod> pairs and the news pages read with `extract`. | 2026-11-17 intel run: the main host answered again: `ico-uk enforcement N` returns dated items from the sitemap and `extract` reads enforcement pages (newest 2026-11-12); the Welsh mirror also still works.

## kommunaler-notbetrieb-de — kommunaler-notbetrieb.de [standard/candidate, rotation, lookback 24 h, bridge, rel D]
url https://kommunaler-notbetrieb.de/
notes …own note intends; discovery-only routed it to the research domain. (2026-09-29 operator-directed setup review) | 2026-10-17 (2026-10-17T0256Z-intel): S2: two in-horizon items this run; extract reads it, so the recipe can move from webfetch to extract. | 2026-10-20 (2026-10-20T0256Z-intel) S4: `extract https://kommunaler-notbetrieb.de/` reads the page, so fetch_method moved from webfetch to bridge.

## piyolog — Piyolog (Piyokango) [standard/candidate, rotation, lookback 24 h, webfetch, rel B]
url https://piyolog.hatenadiary.jp/
notes …d clean 2026-09-12). Candidate -> promote to active after 3 contributing runs. | 2026-10-07 (S4): `url` on the homepage lists entry URLs and `extract` reads each entry; entry timestamps are JST. | 2026-10-29 (S4): confirmed 2026-10-29: `url https://piyolog.hatenadiary.jp/` lists entry URLs; `extract` reads each entry (JST dates); this fire it surfaced the Amadeus-JAL entry the day it was published

## ransom-isac — Ransom-ISAC [standard/active, rotation, lookback 24 h, bridge, rel C]
url https://ransom-isac.org/blog/
notes …eanly. | 2026-10-29 (S4): confirmed 2026-10-29: `extract https://ransom-isac.org/blog/` lists dated posts, then `extract` on the post; newest post 2026-10-26 | 2026-11-15: `extract https://ransom-isac.org/blog/` returns summaries without hrefs; `url --direct https://ransom-isac.org/blog/` returns the HTML with /blog/<slug>/ hrefs. | 2026-11-18 run: `feed https://ransom-isac.org/feed.xml 15` works.

# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, dwell time and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame incidents around the transferable lesson, never the victim's name. Shape: disclosures and regulator records first, breach journalism for discovery (`news-search` for regional press, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 13 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 24 h, webfetch, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 1 unseen in-window item(s), 8 triaged and dropped by an earlier fire (`--items bleepingcomputer` lists them)
  - 2026-12-02 AI Agents Are Turning the Open Web Into a Checkpoint Web <https://www.bleepingcomputer.com/news/security/ai-agents-are-turning-the-open-web-into-a-checkpoint-web/>
notes …record every fire instead of waiting for rotation (15 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cyberinsider — CyberInsider [standard/active, new, lookback 24 h, webfetch, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 2 unseen in-window item(s), 4 triaged and dropped by an earlier fire (`--items cyberinsider` lists them)
  - 2026-12-02 EU weighs Chat Control 2.0 plan that could force apps to scan private chats <https://cyberinsider.com/eu-chat-control-2-compromise-private-message-scanning/>
  - 2026-12-02 Proton Mail adds encrypted email content search on mobile <https://cyberinsider.com/proton-mail-mobile-email-content-search/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 24 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 1 unseen in-window item(s), 17 triaged and dropped by an earlier fire (`--items frenchbreaches` lists them)
  - 2026-12-02 MaCompta <https://frenchbreaches.com/alertes/macompta-mx6frsu50b15w19fzirw>
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## next-ink — Next (next.ink) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 2 unseen in-window item(s), 12 triaged and dropped by an earlier fire (`--items next-ink` lists them)
  - 2026-12-02 ☕️ BRED Banque Populaire victime d’une cyberattaque, le site web et les apps suspendus <https://next.ink/brief-article/bred-banque-populaire-victime-dune-cyberattaque-le-site-web-et-les-apps-suspendus/>
  - 2026-12-02 [MàJ] Les contenus générés par IA devront être tatoués, sauf s’ils sont vérifiés par un humain <https://next.ink/237971/les-contenus-generes-par-ia-devront-etre-tatoues-sauf-sils-sont-verifies-par-un-humain/>
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 24 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 2 unseen in-window item(s), 6 triaged and dropped by an earlier fire (`--items borncity` lists them)
  - 2026-12-02 Cybervorfall in IONOS Public Cloud (2. Dezember 2026) <https://borncity.com/blog/2026/12/02/cybervorfall-in-ionos-public-cloud-2-dezember-2026/>
  - 2026-12-02 MailStore 26.5: Wichtiges Sicherheits-Update (Remote-Authentifizierung) <https://borncity.com/blog/2026/12/02/mailstore-26-5-wichtiges-sicherheits-update-remote-authentifizierung/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## bitdefender-threat-debrief — Bitdefender Business Insights (Threat Debrief) [standard/active, rotation, lookback 24 h, webfetch, rel B]
url https://www.bitdefender.com/en-us/blog/businessinsights/
notes …tel run 2026-11-04T0256Z): Business Insights research (for example the 3AM report of 2026-11-03) now publishes on https://businessinsights.bitdefender.com/<slug>, not under www.bitdefender.com/en-us/blog/businessinsights/; `extract` of the article reads it in full, so the record url may miss new posts. | 2026-11-05 (S4): `feed https://www.bitdefender.com/nuxt/api/en-us/rss/businessinsights/` works

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/candidate, rotation, lookback 24 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: failed — timeout after 45s
notes …d{4}-\d{2}-\d{2}-[a-z0-9-]+)","name":"([^"]+)" returns about 26 dated items with titles. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## ico-uk — UK ICO breach notifications [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/ · recipe `ico-uk enforcement 10`
notes …and the reader pool is dead. The Welsh mirror cy.ico.org.uk is not blocked: `url --direct https://cy.ico.org.uk/sitemap.xml` gives <loc>/<lastmod> pairs and the news pages read with `extract`. | 2026-11-17 intel run: the main host answered again: `ico-uk enforcement N` returns dated items from the sitemap and `extract` reads enforcement pages (newest 2026-11-12); the Welsh mirror also still works.

## ransomware-live — Ransomware.live [standard/active, rotation, lookback 24 h, api, rel C]
url https://www.ransomware.live/
notes …CH can be mis-tagged, check the victim). | 2026-11-20 recipe: `url --direct https://api.ransomware.live/v2/countryvictims/CH` and `/v2/countrycyberattacks/CH` read cleanly (S4). | 2026-11-24 intel fire (v4.25): fetch_source.py has no ransomware-live subcommand; `feed https://www.ransomware.live/rss.xml 100` works (about 3 days of dated claims); `extract .../country/CH` returns undated blurbs only.

## sec-disclosures-edgar — SEC EDGAR (8-K cyber filings) [standard/active, rotation, lookback 24 h, api, rel A]
url https://efts.sec.gov/LATEST/search-index?q=%22Item+1.05%22&forms=8-K · recipe `sec-edgar 8k`
notes …he better supplement. | 2026-10-24 (S4): `sec-edgar 8k 2026-10-21 2026-10-24 1.05` returns 0 hits; the full-text supplement `url --direct 'https://efts.sec.gov/LATEST/search-index?q=%22cybersecurity%20incident%22%20OR%20%22unauthorized%20access%22&forms=8-K&dateRange=custom&startdt=2026-10-21&enddt=2026-10-24'` works and found the Quest Diagnostics 8-K (item 8.01). Recipe confirmed, not a failure.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, rotation, lookback 24 h, bridge, rel B]
url https://www.tdg.ch/geneve
notes … cyber stories surface through the article pages and Google News RSS searches (see tio-ch-attacco-informatico). | 2026-12-02 (platform review, from the 2026-12-02T0355Z-intel recipe notes): the Genève listing exposes no article hrefs to extract or the raw bridge. Discover stories with a Google News RSS search (news-search) and then a WebSearch limited to tdg.ch, and read each article with extract.

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, rotation, lookback 24 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico
notes …`extract` per article (S4). | 2026-11-30 (S4): Google News RSS search works through the bridge for Swiss local stories the US-geolocated WebSearch misses: `fetch_source.py feed 'https://news.google.com/rss/search?q=<query>+when:7d&hl=fr&gl=CH&ceid=CH:fr' 20` (use gl=CH); item links are Google redirect pages, so resolve the real article with a title-matched WebSearch limited to the outlet's domain.

## venarix — VenariX [standard/active, rotation, lookback 24 h, bridge, rel B]
url https://venarix.com/blog
notes … 61 days); the listing reads fine; max_staleness_days set to 120. | 2026-10-29 (S4): `extract https://venarix.com/blog` returns the post list cleanly (the raw `url` call returns the Astro shell); newest dated post 2026-08-24, so the 120-day staleness allowance still holds | 2026-11-24 intel fire (v4.25): newest dated post 2026-08-10; the staleness allowance lapses around 2026-12-08, re-judge then.

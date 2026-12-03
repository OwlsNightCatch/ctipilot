# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, dwell time and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame incidents around the transferable lesson, never the victim's name. Shape: disclosures and regulator records first, breach journalism for discovery (`news-search` for regional press, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 10 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/candidate, new, lookback 24 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 3 unseen in-window item(s), 5 triaged and dropped by an earlier fire (`--items fuitesinfos` lists them)
  - 2026-12-03 Naoli : fuite de données revendiquée visant 75 495 personnes <https://fuitesinfos.fr/article/2026-12-01-naoli>
  - 2026-12-03 L'Opcommerce : un incident de sécurité coupe les services en ligne de l'OPCO <https://fuitesinfos.fr/article/2026-11-26-l-opcommerce>
  - 2026-12-02 MaCompta.fr : cyberattaque et base de 25 Go mise en vente sur un forum <https://fuitesinfos.fr/article/2026-12-01-macompta-fr>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, new, lookback 24 h, bridge, rel C]
url https://www.cyberdaily.au/security · feed https://www.cyberdaily.au/security?format=feed&type=rss
probe: new, 3 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items cyberdaily-au` lists them)
  - 2026-12-03 Hacked! Monash IVF halts trading after “unauthorised data access" <https://www.cyberdaily.au/security/14530-hacked-monash-ivf-halts-trading-after-unauthorised-data-access>
  - 2026-12-03 Huntress brings managed endpoint security posture platform to market <https://www.cyberdaily.au/security/14525-huntress-brings-managed-endpoint-security-posture-platform-to-market>
  - 2026-12-03 CrowdStrike and NVIDIA bring AI kill switch to autonomous agent runtime <https://www.cyberdaily.au/security/14524-crowdstrike-and-nvidia-bring-ai-kill-switch-to-autonomous-agent-runtime>
notes …record every fire instead of waiting for rotation (13 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bitdefender-threat-debrief — Bitdefender Business Insights (Threat Debrief) [standard/active, rotation, lookback 24 h, webfetch, rel B]
url https://www.bitdefender.com/en-us/blog/businessinsights/
notes …tel run 2026-11-04T0256Z): Business Insights research (for example the 3AM report of 2026-11-03) now publishes on https://businessinsights.bitdefender.com/<slug>, not under www.bitdefender.com/en-us/blog/businessinsights/; `extract` of the article reads it in full, so the record url may miss new posts. | 2026-11-05 (S4): `feed https://www.bitdefender.com/nuxt/api/en-us/rss/businessinsights/` works

## databreaches-net — DataBreaches.net [standard/active, rotation, lookback 24 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: failed — feed unreadable via both transports: direct=(mismatched tag: line 93, column 2); jina=(reader proxy relayed an upstream block/challenge)
notes …he outlet it relays or the primary it names (S4). | 2026-12-02 2026-12-02 (run 2026-12-02T2049Z-intel): S4 found every transport failing: direct feed returns an anti-bot challenge page, ?feed=rss2 and /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ico-uk — UK ICO breach notifications [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/ · recipe `ico-uk enforcement 10`
notes …and the reader pool is dead. The Welsh mirror cy.ico.org.uk is not blocked: `url --direct https://cy.ico.org.uk/sitemap.xml` gives <loc>/<lastmod> pairs and the news pages read with `extract`. | 2026-11-17 intel run: the main host answered again: `ico-uk enforcement N` returns dated items from the sitemap and `extract` reads enforcement pages (newest 2026-11-12); the Welsh mirror also still works.

## ransomware-live — Ransomware.live [standard/active, rotation, lookback 24 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 5`
notes …o country whose domain or text points to Switzerland, which the country view alone misses, as with the 2026-11-26 Aurora claim on AIM Consulting SA), `claims --group <name>`, `attacks --country CH` (press-reported incidents with the article URL) and `search <name>` (no match is an empty answer, not an outage). One line per claim, onion links never printed. The older api notes above are superseded.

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

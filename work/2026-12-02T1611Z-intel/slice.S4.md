# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, dwell time and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame incidents around the transferable lesson, never the victim's name. Shape: disclosures and regulator records first, breach journalism for discovery (`news-search` for regional press, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 15 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 24 h, webfetch, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 10 unseen in-window item(s)
  - 2026-12-02 pCloud confirms hackers accessed encrypted password vaults <https://www.bleepingcomputer.com/news/security/pcloud-confirms-hackers-accessed-encrypted-password-vaults/>
  - 2026-12-02 WhatsApp blocks logins on iPhones running older iOS versions <https://www.bleepingcomputer.com/news/security/whatsapp-blocks-logins-on-iphones-running-older-ios-versions/>
  - 2026-12-02 HPE warns of hardcoded credentials in Networking COP platform <https://www.bleepingcomputer.com/news/security/hpe-warns-admins-of-networking-cop-hardcoded-credentials/>
  - 2026-12-02 FBI warns of scammers impersonating European venture capitalists <https://www.bleepingcomputer.com/news/security/fbi-warns-us-startups-of-scammers-impersonating-european-venture-capitalists/>
  - 2026-12-02 Google upgrades Android security and scam protection features <https://www.bleepingcomputer.com/news/google/google-upgrades-android-security-and-scam-protection-features/>
  - 2026-12-01 Docker Sandboxes bug could leak AI API keys via malicious updates <https://www.bleepingcomputer.com/news/security/docker-sandboxes-bug-could-leak-ai-api-keys-via-malicious-updates/>
  - 2026-12-01 Fake 2FA and AI apps on Microsoft Store hide backdoors <https://www.bleepingcomputer.com/news/security/fake-2fa-and-ai-apps-on-microsoft-store-hide-backdoors/>
  - 2026-12-01 UK probes suspected AI-powered cyberattack on pensions department <https://www.bleepingcomputer.com/news/security/uk-probes-suspected-ai-powered-cyberattack-on-pensions-department/>
  - 2026-12-01 Canada says AI-driven attack breached its export permit system <https://www.bleepingcomputer.com/news/security/canada-says-ai-driven-attack-breached-its-export-permit-system/>
  - 2026-12-01 Anthropic cryptography disclosure draws backlash after RSA panic <https://www.bleepingcomputer.com/news/security/anthropic-cryptography-disclosure-draws-backlash-after-rsa-panic/>
notes …record every fire instead of waiting for rotation (15 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cyberinsider — CyberInsider [standard/active, new, lookback 24 h, webfetch, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-02 IPVanish adds post-quantum protection to WireGuard VPN connections <https://cyberinsider.com/ipvanish-post-quantum-wireguard-protection/>
  - 2026-12-02 pCloud says last week’s breach exposed encrypted password vaults <https://cyberinsider.com/pcloud-pass-data-breach-encrypted-vaults/>
  - 2026-12-02 WhatsApp to block sign-ins on vulnerable iPhones until users update iOS <https://cyberinsider.com/whatsapp-ios-malware-update-requirement/>
  - 2026-12-02 Proton launches free password manager for teams of up to 30 <https://cyberinsider.com/proton-pass-basic-free-business-password-manager/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 24 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 2 unseen in-window item(s), 5 triaged and dropped by an earlier fire
  - 2026-12-02 d6 breach hits South African school parent portal, company says <https://databreaches.net/2026/12/02/d6-breach-hits-south-african-school-parent-portal-company-says/>
  - 2026-12-02 pCloud says last week’s breach exposed encrypted password vaults <https://databreaches.net/2026/12/02/pcloud-says-last-weeks-breach-exposed-encrypted-password-vaults/>
notes …), so fetch_method moves from webfetch to rss; per-article pages still return 403 on extract, jina and WebFetch, so each lead is corroborated through the outlet it relays or the primary it names (S4).

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 24 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 1 unseen in-window item(s), 18 triaged and dropped by an earlier fire
  - 2026-12-02 Baya Solution <https://frenchbreaches.com/alertes/baya-solution-rw_UW1GNVlTQkVZWFJoSUVKeVpXRmphRUJJV1VaTVQwTkw>
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 24 h, webfetch, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-02 カナダ外務省の輸出管理システム「NEXCOL」へのサイバー攻撃についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/02/190721>
  - 2026-12-02 メディカルノートへの不正アクセスについてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/02/115235>
  - 2026-12-02 Synology DSM の OAuth API の脆弱性 CVE-2026-120382 についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/02/114313>
notes …record every fire instead of waiting for rotation (30 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/candidate, new, lookback 24 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-01T23:28Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 ClubVET Shop : cyberattaque visant les cartes et les données des clients <https://fuitesinfos.fr/article/2026-12-02-clubvet-shop>
  - 2026-12-02 Constructys : fuite de données touchant les comptes du portail de services <https://fuitesinfos.fr/article/2026-11-27-constructys>
  - 2026-12-02 BRED Banque Populaire : fuite de données après une cyberattaque <https://fuitesinfos.fr/article/2026-12-02-bred-banque-populaire>
  - 2026-12-02 Famille de Dingue : fuite revendiquée de 227 346 adresses électroniques <https://fuitesinfos.fr/article/2026-12-01-famille-de-dingue>
  - 2026-12-02 Biotyfull Box : fuite de données revendiquée visant 349 339 clients <https://fuitesinfos.fr/article/2026-12-01-biotyfull-box>
  - 2026-12-02 Holly Party : fuite revendiquée visant 31 003 clients <https://fuitesinfos.fr/article/2026-12-01-holly-party>
  - 2026-12-02 Pharmacie Rolland : fuite de données revendiquée visant 15 830 personnes <https://fuitesinfos.fr/article/2026-12-01-pharmacie-rolland>
  - 2026-12-02 Numérian : fuite revendiquée après le piratage présumé de sites de communes <https://fuitesinfos.fr/article/2026-11-14-numerian>
  - 2026-12-01 Le Monde de l'Observation : fuite revendiquée visant près de 63 000 clients <https://fuitesinfos.fr/article/2026-12-01-le-monde-de-l-observation>
  - 2026-12-01 SOS Oxygène : fuite de données revendiquée visant 699 795 patients <https://fuitesinfos.fr/article/2026-11-28-sos-oxygene>
notes …d{4}-\d{2}-\d{2}-[a-z0-9-]+)","name":"([^"]+)" returns about 26 dated items with titles. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## next-ink — Next (next.ink) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 2 unseen in-window item(s), 11 triaged and dropped by an earlier fire
  - 2026-12-02 Raspberry Pi OS passe aux images quotidiennes et retire les navigateurs <https://next.ink/271738/raspberry-pi-os-passe-aux-images-quotidiennes-et-retire-les-navigateurs/>
  - 2026-12-02 KIDS Act : les petits réseaux européens dénoncent des règles trop lourdes <https://next.ink/271746/kids-act-les-petits-reseaux-europeens-denoncent-des-regles-trop-lourdes/>
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, new, lookback 24 h, bridge, rel C]
url https://www.cyberdaily.au/security · feed https://www.cyberdaily.au/security?format=feed&type=rss
probe: new, 4 unseen in-window item(s)
  - 2026-12-02 Exclusive: Accenture investigating ransomware claims, after “single environment” intrusion <https://www.cyberdaily.au/security/14523-exclusive-accenture-investigating-ransomware-claims-after-single-environment-intrusion>
  - 2026-12-02 US cyber agency warns of the dangers of agentic offensive frameworks <https://www.cyberdaily.au/security/14521-us-cyber-agency-warns-of-the-dangers-of-agentic-offensive-frameworks>
  - 2026-12-02 Should Anthropic’s encryption breakthrough be a cause of panic? Not so much, experts believe <https://www.cyberdaily.au/security/14520-should-anthropic-s-encryption-breakthrough-be-a-cause-of-panic-not-so-much-experts-believe>
  - 2026-12-02 CrowdStrike expands cloud security platform to protect AI agents and workloads <https://www.cyberdaily.au/security/14519-crowdstrike-expands-cloud-security-platform-to-protect-ai-agents-and-workloads>
notes …record every fire instead of waiting for rotation (13 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bitdefender-threat-debrief — Bitdefender Business Insights (Threat Debrief) [standard/active, rotation, lookback 24 h, webfetch, rel B]
url https://www.bitdefender.com/en-us/blog/businessinsights/
notes …tel run 2026-11-04T0256Z): Business Insights research (for example the 3AM report of 2026-11-03) now publishes on https://businessinsights.bitdefender.com/<slug>, not under www.bitdefender.com/en-us/blog/businessinsights/; `extract` of the article reads it in full, so the record url may miss new posts. | 2026-11-05 (S4): `feed https://www.bitdefender.com/nuxt/api/en-us/rss/businessinsights/` works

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

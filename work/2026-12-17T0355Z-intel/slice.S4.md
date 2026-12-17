# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 16 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-16T02:19Z: read the listing for what the source published between the lookback start and then · the 10 with a security word in the title lead, newest first within each group
  - 2026-12-16 US Justice Department confirms cyberattack amid AI hacking wave <https://www.bleepingcomputer.com/news/security/us-justice-department-confirms-cyberattack-amid-ai-hacking-wave/>
  - 2026-12-16 Luxury watchmaker OMEGA discloses data breach impacting customers <https://www.bleepingcomputer.com/news/security/luxury-watchmaker-omega-discloses-data-breach-impacting-customers/>
  - 2026-12-16 Hostelworld data breach exposes guest bookings, contact details <https://www.bleepingcomputer.com/news/security/hostelworld-data-breach-exposes-guest-bookings-contact-details/>
  - 2026-12-16 Hackers exploit critical FortiWeb flaw to create rogue admin accounts <https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-fortiweb-flaw-to-create-rogue-admin-accounts/> [covered? fortiweb → 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path (publisher not cited, dated after its last update)]
  - 2026-12-16 Cisco warns of max severity ASA, FTD firewall flaw exploited in attacks <https://www.bleepingcomputer.com/news/security/cisco-warns-of-max-severity-asa-ftd-firewall-flaw-exploited-in-attacks/>
  - 2026-12-16 24-year-old Oracle24Shell database flaw lets remote hackers run commands <https://www.bleepingcomputer.com/news/security/24-year-old-oracle24shell-database-flaw-lets-remote-hackers-run-commands/>
  - 2026-12-16 CISA warns of critical VMware vCenter Server flaw exploited in attacks <https://www.bleepingcomputer.com/news/security/cisa-warns-of-critical-vmware-vcenter-server-flaw-exploited-in-attacks/> [covered? vcenter → 2026-11-25/vmsa-2026-0011-vcenter-bypass-esx-io-filter-rce (publisher not cited, dated after its last update)]
  - 2026-12-16 Allstate blames service disruptions on AI-driven cyberattacks <https://www.bleepingcomputer.com/news/security/allstate-blames-service-disruptions-on-ai-driven-cyberattacks/>
  - 2026-12-16 CISA: Ransomware gangs now exploiting VMware auth bypass flaw <https://www.bleepingcomputer.com/news/security/cisa-vmware-auth-bypass-flaw-now-exploited-in-ransomware-attacks/>
  - 2026-12-16 Insurance giant MetLife discloses breach of groups benefits portals <https://www.bleepingcomputer.com/news/security/insurance-giant-metlife-discloses-breach-of-groups-benefits-portals/>
  - 2026-12-16 Resy dining reservation service taken offline after security incident <https://www.bleepingcomputer.com/news/security/resy-dining-reservation-service-taken-offline-after-security-incident/>
  - 2026-12-16 RandReaper UEFI data wiper poses as Windows CHKDSK while erasing drives <https://www.bleepingcomputer.com/news/security/randreaper-uefi-data-wiper-poses-as-windows-chkdsk-while-erasing-drives/>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items bleepingcomputer`
notes …ed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cnil-fr — CNIL France [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.cnil.fr/fr/actualites · feed https://www.cnil.fr/rss · recipe `url --direct https://www.cnil.fr/fr/actualites`
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 FantomApp fête son premier anniversaire : un an pour accompagner les jeunes à mieux protéger leur vie privée sur les réseaux sociaux <https://www.cnil.fr/fr/fantomapp-un-an-pour-accompagner-les-jeunes>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-16 Anna’s Archive shuts down following suspected enforcement action <https://cyberinsider.com/annas-archive-shuts-down-following-suspected-enforcement-action/>
  - 2026-12-16 Germany sends malware alerts directly to infected Android devices <https://cyberinsider.com/bsi-keenadu-android-malware-infection-warnings/>
  - 2026-12-16 Russia plans 50 GB limit on foreign internet traffic to curb VPN use <https://cyberinsider.com/russia-international-mobile-data-limits-vpn-use/>
  - 2026-12-16 Finland amends constitution to expand digital surveillance <https://cyberinsider.com/finland-constitutional-amendment-surveillance-powers/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 9 unseen in-window item(s)
  - 2026-12-16 Exclusive: Two small school districts hacked and leaked; access allegedly linked to credentials found on infostealer logs <https://databreaches.net/2026/12/16/exclusive-two-small-school-districts-hacked-and-leaked-access-allegedly-linked-to-credentials-found-on-infostealer-logs/>
  - 2026-12-16 EU and UK issue fresh cyber sanctions <https://databreaches.net/2026/12/16/eu-and-uk-issue-fresh-cyber-sanctions/>
  - 2026-12-16 Hacker’s server reveals 742,000 Frontier Airlines booking records and payment-card data <https://databreaches.net/2026/12/16/hackers-server-reveals-742000-frontier-airlines-booking-records-and-payment-card-data/>
  - 2026-12-16 UK: Scottish health board warned twice before hackers stole two decades of patient data <https://databreaches.net/2026/12/16/uk-scottish-health-board-warned-twice-before-hackers-stole-two-decades-of-patient-data/>
  - 2026-12-16 Almost 150,000 hit in latest data leak through VodafoneZiggo’s vendor <https://databreaches.net/2026/12/16/almost-150000-hit-in-latest-data-leak-through-vodafoneziggos-vendor/>
  - 2026-12-16 JPN: Outgoing Park24 Chief Apologizes for Times Car Data Breach <https://databreaches.net/2026/12/16/jpn-outgoing-park24-chief-apologizes-for-times-car-data-breach/>
  - 2026-12-16 UK: The Range, Homebase and Wilko warn customer data breached in cyber attack <https://databreaches.net/2026/12/16/uk-the-range-homebase-and-wilko-warn-customer-data-breached-in-cyber-attack/>
  - 2026-12-16 Hong Kong Proposes 48-Hour Mandatory Data Breach Reporting, Fines up to $8M <https://databreaches.net/2026/12/16/hong-kong-proposes-48-hour-mandatory-data-breach-reporting-fines-up-to-8m/>
  - 2026-12-16 Japanese cybersecurity giant Trend Micro breached through NemesIIS vulnerability <https://databreaches.net/2026/12/16/japanese-cybersecurity-giant-trend-micro-breached-through-nemesiis-vulnerability/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ico-uk — UK ICO breach notifications [standard/active, new, lookback 26 h, api, rel A]
url https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/ · recipe `ico 1 --feed`, probed as `ico 1 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s)
  - 2026-12-16 £102,900 fine issued to NHS Dumfries and Galloway following major cyber attack (ICO news: News, Health) <https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/12/102-900-fine-issued-to-nhs-dumfries-and-galloway-following-major-cyber-attack/>
notes …API by default, news and blogs plus the enforcement actions (reprimands and notices to public bodies among them), merged by date. ico-uk enforcement falls back to the same API while the sitemap fails.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`, probed as `ransomware-live claims --country CH --count 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 2 unseen in-window item(s)
  - 2026-12-16 Memory Hole claims fzr.ch (CH, Not Found) <https://www.ransomware.live/id/ZnpyLmNoQE1lbW9yeSBIb2xl>
  - 2026-12-16 2027 Dataleaks claims cheservices.com (CH, Professional Services) <https://www.ransomware.live/id/Y2hlc2VydmljZXMuY29tQDIwMjcgRGF0YWxlYWtz>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 21 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items frenchbreaches` lists them)
  - 2026-12-17 Nuxe (via Yotpo) <https://frenchbreaches.com/alertes/nuxe-via-yotpo-mxqv8j78ps25wmln>
  - 2026-12-17 Transports publics lausannois (TL) <https://frenchbreaches.com/alertes/transports-publics-lausannois-tl-mxqtd8wqq83skod6uy>
  - 2026-12-17 Wonder e-card <https://frenchbreaches.com/alertes/wonder-e-card-mxqszodfibe7nox2l0f>
  - 2026-12-17 OMEGA <https://frenchbreaches.com/alertes/omega-mxqs9fjnrahm1a8e>
  - 2026-12-16 Asnières-sur-Seine <https://frenchbreaches.com/alertes/asni-res-sur-seine-mxqqeeo08a3vdavrs3n>
  - 2026-12-16 Thomas Brioche <https://frenchbreaches.com/alertes/thomas-brioche-mxqloxq1i0fh2kafdt>
  - 2026-12-16 Adecco Belgique <https://frenchbreaches.com/alertes/adecco-belgique-mxqljh9wy4lifpkw6l>
  - 2026-12-16 Ardian France <https://frenchbreaches.com/alertes/ardian-france-mxql73wpjrqwcvic9d>
  - 2026-12-16 Rip Curl (via Yotpo) <https://frenchbreaches.com/alertes/rip-curl-via-yotpo-mxqkyucx46flli41d2l>
  - 2026-12-16 All Specialty Underwriting <https://frenchbreaches.com/alertes/all-specialty-underwriting-mxqflo7ikwi0ltftrb>
  - 2026-12-16 Atida Santédiscount (via Yotpo) <https://frenchbreaches.com/alertes/atida-sant-discount-via-yotpo-mxqezxmdmxdoc6qo8cf>
  - 2026-12-16 Stade Rennais <https://frenchbreaches.com/alertes/stade-rennais-mxqdyxk6xqewgk0np>
  - … 9 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 4 unseen in-window item(s)
  - 2026-12-17 AIペネトレーションテスト基盤「Cairn」を使った中国語話者の攻撃活動についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/17/020343> [covered? cairn → 2026-09-23/gambit-ai-agent-retail-skimmer-campaign-strix-cairn-hermes (publisher not cited, dated after its last update)]
  - 2026-12-17 お名前 .com レンタルサーバーへの不正アクセスについてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/17/015951>
  - 2026-12-17 Oracle Database の脆弱性 CVE-2026-127507(Oracle24Shell)についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/17/015702> [covered? CVE-2026-127507 → 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves (publisher not cited, dated after its last update)]
  - 2026-12-17 MediaTek の Wi-Fi ドライバーの脆弱性「SAEnguine」についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/17/015201>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-17T02:30Z: read the listing for what the source published between the lookback start and then
  - 2026-12-17 Stade Rennais : fuite de données touchant les utilisateurs de son application <https://fuitesinfos.fr/article/2026-12-15-stade-rennais>
  - 2026-12-17 Serrures & Clefs : fuite revendiquée visant 3 050 clients <https://fuitesinfos.fr/article/2026-12-16-serrures-et-clefs>
  - 2026-12-17 Season Paris : fuite de données revendiquée visant 4 960 clients <https://fuitesinfos.fr/article/2026-12-16-season-paris>
  - 2026-12-17 Oh My Cream : fuite de données liée au piratage de son prestataire Yotpo <https://fuitesinfos.fr/article/2026-12-16-oh-my-cream>
  - 2026-12-17 Linxo : fuite de données, 400 000 utilisateurs potentiellement concernés <https://fuitesinfos.fr/article/2026-12-16-linxo>
  - 2026-12-17 Grappin Annat Como : fuite de données revendiquée visant 5 930 clients <https://fuitesinfos.fr/article/2026-12-16-grappin-annat-como>
  - 2026-12-17 Conservatoire d'espaces naturels des Pays de la Loire visé par une cyberattaque <https://fuitesinfos.fr/article/2026-12-15-conservatoire-d-espaces-naturels-des-pays-de-la-loire>
  - 2026-12-17 Carrom Online : fuite revendiquée visant 7 740 clients <https://fuitesinfos.fr/article/2026-12-16-carrom-online>
  - 2026-12-17 CadoMaestro : fuite de données après un piratage de son site <https://fuitesinfos.fr/article/2026-12-16-cadomaestro>
  - 2026-12-17 Atida Santédiscount : fuite de données chez son prestataire d'avis produits <https://fuitesinfos.fr/article/2026-12-16-atida-santediscount>
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 12 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-16 ☕️ Linxo et Floa victimes de deux fuites de données aux origines bien différentes <https://next.ink/brief-article/linxo-et-floa-victimes-de-deux-fuites-de-donnees-aux-origines-bien-differentes/>
  - 2026-12-16 Frustré, un chercheur publie les détails d’une faille iOS qu’Apple n’a pas corrigée <https://next.ink/274201/frustre-un-chercheur-publie-les-details-dune-faille-ios-quapple-na-pas-corrigee/>
  - 2026-12-16 Apple s’offre pour 8,5 milliards de dollars de mémoire « made in USA » <https://next.ink/274288/apple-soffre-pour-85-milliards-de-dollars-de-memoire-made-in-usa/>
  - 2026-12-16 L’Assurance Maladie promet un vrai chatbot IA spécialisé en santé pour le printemps 2027 <https://next.ink/274242/lassurance-maladie-promet-un-vrai-chatbot-ia-specialise-en-sante-pour-le-printemps-2027/>
  - 2026-12-16 GPT-6.3 Astra devine les codes des iPhone et reconstitue les documents déchiquetés <https://next.ink/274261/gpt-6-3-astra-devine-les-codes-des-iphone-et-reconstitue-les-documents-dechiquetes/>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items next-ink`
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 9 unseen in-window item(s)
  - 2026-12-16 MC1594989: Outlook Classic wird bis 2035 unterstützt <https://borncity.com/blog/2026/12/17/mc1594989-outlook-classic-wird-bis-2035-unterstuetzt/>
  - 2026-12-16 Kritisches PHP-Sicherheits-Update kommt (17.12.2026) <https://borncity.com/blog/2026/12/16/kritisches-php-sicherheits-update-kommt-17-12-2026/>
  - 2026-12-16 Google Suche verlangt nach Ergebnisseite 3 eine Anmeldung <https://borncity.com/blog/2026/12/16/google-suche-verlangt-nach-ergebnisseite-3-eine-anmeldung/>
  - 2026-12-16 Microsofts Key-Rotate-Script Reset-ExchangeAspNetKeys.ps1 <https://borncity.com/blog/2026/12/16/microsofts-key-rotate-script-reset-exchangeaspnetkeys-ps1/>
  - 2026-12-16 Sicherheits-News zum 16.12.2026 (Roller, Amex, etc.) <https://borncity.com/blog/2026/12/16/sicherheits-news-zum-16-12-2026-roller-amex-etc/>
  - 2026-12-16 Cyberangriff auf IT-Dienstleister Matrix 42 (Dez. 2026) <https://borncity.com/blog/2026/12/16/cyberangriff-auf-it-dienstleister-matrix-42-dez-2026/>
  - 2026-12-16 Outlook Active Sync-Probleme nach Dez. 2026-Updates? <https://borncity.com/blog/2026/12/16/outlook-active-sync-probleme-nach-dez-2026-updates/>
  - 2026-12-16 Lenovo Ersatzteildefekt und verweigerte Gewährleistung, wie sind eure Erfahrungen? <https://borncity.com/blog/2026/12/16/lenovo-ersatzteildefekt-und-verweigerte-gewaehrleistung-wie-sind-eure-erfahrungen/>
  - 2026-12-16 Windows 11 24H2-26H2: TPM-Performance-Probleme durch Nov. 2026-Update <https://borncity.com/blog/2026/12/16/windows-11-24h2-26h2-tpm-performance-probleme-durch-nov-2026-update/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.cyberdaily.au/security · feed https://www.cyberdaily.au/security?format=feed&type=rss
probe: new, 11 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items cyberdaily-au` lists them)
  - 2026-12-17 Woolworths secures court order against alleged data thief <https://www.cyberdaily.au/security/14611-woolworths-secures-court-order-against-alleged-data-thief>
  - 2026-12-17 Upgrade Now! Cisco ASA and FTD vulnerability exploited in the wild <https://www.cyberdaily.au/security/14610-upgrade-now-cisco-asa-and-ftd-vulnerability-exploited-in-the-wild>
  - 2026-12-17 Exclusive: 2027 Dataleaks claims Legal Aid NSW hack, family law case data allegedly compromised <https://www.cyberdaily.au/security/14609-exclusive-2027-dataleaks-claims-legal-aid-nsw-hack-family-law-case-data-allegedly-compromised>
  - 2026-12-17 Corrective Services NSW visitor system impacted by data breach, major incident declared <https://www.cyberdaily.au/security/14608-corrective-services-nsw-visitor-system-impacted-by-data-breach-major-incident-declared>
  - 2026-12-17 Op-Ed: The biggest ransomware threat to Australian industry often isn’t on the factory floor <https://www.cyberdaily.au/security/14607-op-ed-the-biggest-ransomware-threat-to-australian-industry-often-isn-t-on-the-factory-floor>
  - 2026-12-17 AFP takes ACT reporting services offline <https://www.cyberdaily.au/security/14606-afp-takes-act-reporting-services-offline>
  - 2026-12-17 Rapid7 brings NVIDIA AI vulnerability scanning into Metasploit <https://www.cyberdaily.au/security/14605-rapid7-brings-nvidia-ai-vulnerability-scanning-into-metasploit>
  - 2026-12-17 Customers not affected in recent data breach, says Virgin Australia <https://www.cyberdaily.au/security/14604-customers-not-affected-in-recent-data-breach-says-virgin-australia>
  - 2026-12-17 Exclusive: STEM union Professionals Australia informs members of data breach <https://www.cyberdaily.au/security/14603-exclusive-stem-union-professionals-australia-informs-members-of-data-breach>
  - 2026-12-16 Fears of ‘worst-case scenario’ after Legal Aid NSW hack <https://www.cyberdaily.au/security/14602-fears-of-worst-case-scenario-after-legal-aid-nsw-hack>
  - 2026-12-16 Exclusive: MEAA confirms cyber incident impacting technology provider, ‘some member details’ affected <https://www.cyberdaily.au/security/14601-exclusive-meaa-confirms-cyber-incident-impacting-technology-provider-some-member-details-impacted>
notes …record every fire instead of waiting for rotation (13 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  usi <https://www.tio.ch/temi/usi>
  -  CONSIGLIO COMUNALE <https://www.tio.ch/temi/consiglio-comunale>
notes …set so the planner probes this record mechanically, tested live: the topic page's links read as an undated sitemap: after the first read only new links show, every article of the topic being on point.

## infostealers-hudson-rock — InfoStealers (Hudson Rock threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.infostealers.com/ · feed https://www.infostealers.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-16 AI Secrets and Sensitive Application Artifacts Are Now in Cavalier <https://www.infostealers.com/article/ai-secrets-and-sensitive-application-artifacts-are-now-in-cavalier/>
  - 2026-12-16 NemesIIS intelligence. Now inside Cavalier. <https://www.infostealers.com/article/nemesiis-intelligence-now-inside-cavalier/>
notes …lymarket/DebugBear script analysis appeared within hours); the direct dated feed https://www.infostealers.com/feed/ returned 8 items in the run. Candidate: promote to active after 3 contributing runs.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 6 unseen in-window item(s)
  - 2026-12-16 Puces IA : Vsora en bonne voie pour devenir le Nvidia français <https://www.lemagit.fr/actualites/366656016/Puces-IA-Vsora-en-bonne-voie-pour-devenir-le-Nvidia-francais>
  - 2026-12-16 Data Marketplace: Huwise organise la cohabitation des humains et des agents IA <https://www.lemagit.fr/actualites/366655997/Data-Marketplace-Huwise-organise-la-cohabitation-des-humains-et-des-agents-IA>
  - 2026-12-16 SOC : si l’IA prend le boulot des L1, qui forme les futurs analystes seniors ? <https://www.lemagit.fr/actualites/366656012/SOC-si-lIA-prend-le-boulot-des-L1-qui-forme-les-futurs-analystes-senior>
  - 2026-12-16 Agents IA, comment les déployer sans casser son entreprise <https://www.lemagit.fr/conseil/Agents-IA-comment-les-deployer-sans-casser-son-entreprise>
  - 2026-12-16 IA : la communauté fait ses adieux à TensorFlow <https://www.lemagit.fr/actualites/366655994/IA-la-communaute-fait-ses-adieux-a-TensorFlow>
  - 2026-12-16 NemesIIS : la vulnérabilité de Microsoft IIS sème le chaos <https://www.lemagit.fr/dessin/NemesIIS-la-vulnerabilite-de-Microsoft-IIS-seme-le-chaos> [covered? microsoft iis → 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw (publisher not cited, dated after its last update)]
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 19 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items dpo-partage` lists them) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-17 Fuite de données à la LFFS : qui peut exporter les licenciés ? <https://www.dpo-partage.fr/fuite-donnees-lffs-bigleagues-exports-licencies/>
  - 2026-12-17 Restaurer une sauvegarde après une cyberattaque : les clés ASP.NET volées par NemesIIS <https://www.dpo-partage.fr/restaurer-sauvegarde-apres-cyberattaque-cles-aspnet-nemesiis/>
  - 2026-12-16 Vol de données par un salarié : notifier, porter plainte et prévenir les clients après la fuite interne chez Floa <https://www.dpo-partage.fr/vol-de-donnees-par-un-salarie/>
  - 2026-12-17 Registre des traitements : ce que l’Omnibus IV adopté le 11 décembre 2026 change sous 1 000 salariés <https://www.dpo-partage.fr/registre-des-traitements-omnibus-iv-exemption-1000-salaries/>
  - 2026-12-17 Rôle du DPO : l’autorité belge exige le 26 novembre 2026 la preuve écrite de ses missions <https://www.dpo-partage.fr/role-du-dpo-preuve-missions-decision-apd-322-2026/>
  - 2026-12-17 Microsoft 365 HDS : où trouver la preuve que votre abonnement est couvert <https://www.dpo-partage.fr/microsoft-365-hds-preuve-abonnement-couvert/>
  - 2026-12-17 Formulaire d’autorisation du droit à l’image : accepter celui d’une autre organisation ? <https://www.dpo-partage.fr/formulaire-autorisation-droit-image-autre-organisation/>
  - 2026-12-17 Registre des demandes d’exercice des droits : ce qu’il doit contenir pour prouver le délai d’un mois <https://www.dpo-partage.fr/registre-des-demandes-d-exercice-des-droits/>
  - 2026-12-17 ChatGPT Skydive : l’agent qui filme l’écran du Mac, ce que le DPO encadre depuis le 14 décembre 2026 <https://www.dpo-partage.fr/chatgpt-skydive-rgpd/>
  - 2026-12-17 FRIA AI Act : qui doit faire l’analyse d’impact sur les droits fondamentaux avant le 2 décembre 2027 <https://www.dpo-partage.fr/fria-ai-act-analyse-impact-droits-fondamentaux-2-decembre-2027/>
  - 2026-12-16 ISO 27001 et RGPD : le certificat du sous-traitant ne couvre pas le responsable, 400 000 euros d’amende en Espagne <https://www.dpo-partage.fr/iso-27001-rgpd-sous-traitant-certifie-sanction-aepd-vodafone/>
  - 2026-12-16 Carte de fidélité et RGPD : les remises ne peuvent pas acheter le consentement au profilage, la Norvège ouvre des contrôles <https://www.dpo-partage.fr/carte-de-fidelite-rgpd-consentement-profilage-remises/>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …t; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
70 article(s) an earlier fire's agents already saw are left out.
2026-12-17 03:29Z | Watson | watson.ch | de | Hacker stehlen Gästedaten des Zürcher Luxushotels Dolder Grand
2026-12-17 00:53Z | Blick | blick.ch | de | Hackerangriff auf Dolder Grand: Gästedaten gestohlen (not among the 464 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-16 21:57Z | Blick | blick.ch | fr | Une cyberattaque frappe les transports lausannois → https://www.blick.ch/fr/suisse/romande/lausanne-une-panne-informatique-perturbe-les-tl/tsfvj1j
2026-12-16 20:38Z | www.mobilityblog.ch | mobilityblog.ch | de | Cyberangriff bei den tl: Keine Echtzeitinfos in Lausanne
2026-12-16 18:12Z | La Télé | latele.ch | fr | une cyberattaque provoque des pannes
2026-12-16 18:06Z | St. Galler Tagblatt | tagblatt.ch | de | Ostschweizer Cracks: Aline Höpli und Stefanie Grob mischen den Ski-Zirkus auf
2026-12-16 18:02Z | St. Galler Tagblatt | tagblatt.ch | de | TVO-Talk Zur Sache: Cyberangriffe mit KI
2026-12-16 18:02Z | Aargauer Zeitung | aargauerzeitung.ch | de | TVO-Talk Zur Sache: Cyberangriffe mit KI
2026-12-16 18:02Z | Zofinger Tagblatt | zofingertagblatt.ch | de | TVO-Talk Zur Sache: Cyberangriffe mit KI
2026-12-16 18:01Z | blue News | bluewin.ch | it | Attacco informatico ai trasporti pubblici di Losanna → https://www.bluewin.ch/it/attualita/svizzera/attacco-informatico-ai-trasporti-pubblici-di-losanna-li.3714201
2026-12-16 17:58Z | rts.ch | rts.ch | fr | Axpo victime d'une cyberattaque, ses infrastructures énergétiques fonctionnent normalement
2026-12-16 17:00Z | Le Nouvelliste | lenouvelliste.ch | fr | Les agents d’IA aggravent la cybermenace en Suisse → https://www.lenouvelliste.ch/suisse/les-agents-dia-aggravent-la-cybermenace-en-suisse-1525830
2026-12-16 16:38Z | SRF | srf.ch | de | Cyberangriff auf Axpo – keine Beeinträchtigung für Kunden → https://www.srf.ch/news/schweiz/massnahmen-eingeleitet-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal
2026-12-16 16:30Z | Plattform J | plattformj.ch | de | Wettlauf gegen die Zeit - KI-gestützte Hackerangriffe nehmen massiv zu
2026-12-16 16:25Z | Watson | watson.ch | fr | Le plus grand producteur d'électricité de Suisse a été piraté (not among the 443 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-16 16:06Z | ICTjournal | ictjournal.ch | fr | Les transports publics lausannois à leur tour victimes d’une cyberattaque → https://www.ictjournal.ch/news/2026-12-16/les-transports-publics-lausannois-a-leur-tour-victimes-dune-cyberattaque
2026-12-16 15:58Z | Le Nouvelliste | lenouvelliste.ch | fr | Suisse: le plus grand producteur d’électricité du pays, Axpo, victime d’une cyberattaque → https://www.lenouvelliste.ch/suisse/suisse-le-plus-grand-producteur-delectricite-du-pays-axpo-victime-dune-cyberattaque-1525818
2026-12-16 15:57Z | Blick | blick.ch | de | Hacker haben es auf Energiekonzern Axpo abgesehen (not among the 464 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-16 15:45Z | Nidwaldner Zeitung | nidwaldnerzeitung.ch | de | Hackerangriff: Bei Galliker Transport sind keine Daten abgeflossen
2026-12-16 15:45Z | Luzerner Zeitung | luzernerzeitung.ch | de | Cyberangriff: Bei Galliker sind keine Daten abgeflossen
2026-12-16 15:45Z | Zuger Zeitung | zugerzeitung.ch | de | Hackerangriff: Bei Galliker Transport sind keine Daten abgeflossen
2026-12-16 15:44Z | HZ Insurance | hzinsurance.ch | de | Munich Re: Kapitalpolster federt Cyberrisiken ab → https://www.hzinsurance.ch/insurance-news/cyberangriff-duerfte-rating-von-munich-re-kaum-belasten/0x65ycf
2026-12-16 15:41Z | Watson | watson.ch | de | Axpo von Cyberangriff betroffen – Stromversorgung läuft normal → https://www.watson.ch/wirtschaft/schweiz/326298761-axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal
2026-12-16 15:41Z | blue News | bluewin.ch | de | Erneuter Cyberangriff in der Schweiz – Axpo betroffen → https://www.bluewin.ch/de/news/schweiz/axpo-von-cyberangriff-betroffen-stromversorgung-laeuft-normal-li.3714043
2026-12-16 15:40Z | Aargauer Politik | aargauerpolitik.ch | de | Cyberangriff jetzt auch auf Axpo - Stromversorgung laut Konzern nicht beeinträchtigt → https://www.aargauerpolitik.ch/cyberangriff-jetzt-auch-auf-axpo-stromversorgung-laut-konzern-nicht-beeintrachtigt/
2026-12-16 15:40Z | Aargauer Zeitung | aargauerzeitung.ch | de | Axpo wird Opfer von Cyberangriff – Behörden informiert
2026-12-16 15:40Z | Zuger Zeitung | zugerzeitung.ch | de | Axpo wird Opfer von Cyberangriff – Behörden informiert
2026-12-16 15:40Z | Appenzeller Zeitung | appenzellerzeitung.ch | de | Axpo wird Opfer von Cyberangriff – Behörden informiert
2026-12-16 15:38Z | blue News | bluewin.ch | fr | Axpo victime d'une cyberattaque → https://www.bluewin.ch/fr/infos/suisse/axpo-victime-d-une-cyberattaque-li.3714038
2026-12-16 15:37Z | Leman bleu | lemanbleu.ch | fr | Axpo victime d'une cyberattaque
2026-12-16 15:35Z | Nau | nau.ch | de | Jetzt wird auch Axpo Opfer von Cyber-Attacke! → https://www.nau.ch/news/schweiz/jetzt-wird-auch-axpo-opfer-von-cyber-attacke-67216135
2026-12-16 15:30Z | 20 Minuten | 20min.ch | de | 40 % des Schweizer Stroms: Hacker greifen die Axpo an (not among the 348 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-16 15:28Z | Radio LFM | lfm.ch | fr | Une cyberattaque perturbe l'informatique des tl → https://www.lfm.ch/actualite/suisse/romandie/vaud/lausanne/lausanne-une-cyberattaque-perturbe-linformatique-des-tl/
2026-12-16 14:04Z | Watson | watson.ch | fr | Comment se protéger des agents d’IA qui piratent la Suisse (not among the 443 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-16 13:50Z | Watson | watson.ch | fr | Cyberattaques dopées à l’IA: Berne tire la sonnette d’alarme → https://www.watson.ch/fr/suisse/economie/641430677-cyberattaques-dopees-a-l-ia-berne-tire-la-sonnette-d-alarme
2026-12-16 13:50Z | Watson | watson.ch | de | Titlisbahnen bestätigen Cyberangriff → https://www.watson.ch/digital/datenschutz/191617342-titlisbahnen-von-cybervorfall-betroffen-online-ticketverkauf-offline
2026-12-16 13:46Z | Bilanz | bilanz.ch | de | Hackerangriff auf Dolder Grand: Gästedaten gestohlen! → https://www.bilanz.ch/unternehmen/hackerangriff-auf-dolder-grand-gaestedaten-gestohlen/8m5g3hs
2026-12-16 13:19Z | The Cryptonomist | cryptonomist.ch | it | Attacco hacker in UK potrebbe mettere a rischio i fondi → https://cryptonomist.ch/2026/12/16/attacco-hacker-in-uk/
2026-12-16 13:12Z | Luzerner Zeitung | luzernerzeitung.ch | de | KI-Cyberangriffe häufen sich – nun trifft es Galliker
2026-12-16 12:41Z | rts.ch | rts.ch | fr | Le piratage informatique de Nestlé prend une nouvelle dimension aux Etats-Unis
2026-12-16 12:10Z | rts.ch | rts.ch | fr | Cybersécurité : la Confédération alerte sur les attaques dopées à l'IA
2026-12-16 11:44Z | The Cryptonomist | cryptonomist.ch | it | Attacco hacker ad Allstate: blackout dei sistemi legato a AI → https://cryptonomist.ch/2026/12/16/attacco-hacker-ad-allstate/
2026-12-16 11:12Z | 20 Minuten | 20min.ch | fr | Cyberattaques IA: Berne alerte sur la hausse des incidents en Suisse → https://www.20min.ch/fr/story/entreprises-piratees-cyberattaques-boostees-a-l-ia-berne-tire-la-sonnette-d-alarme-103686345
2026-12-16 11:07Z | RFJ | rfj.ch | fr | Les cyberattaques menées par des agents IA deviennent la norme
2026-12-16 11:02Z | Bundesamt für Cybersicherheit BACS | bacs.admin.ch | fr | Les cybermenaces bouleversées par les agents IA : l’OFCS enjoint aux entreprises d’agir vite

# Victim channels behind covered incidents — 6 changed of 16 watched (0 seeded, 0 unreadable, 9 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/
entries 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · +5/−3 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + **Your consent applies to the following domains:** preprod.danfoss.com, danfoss.com, danfoss.com.cn **The cookie policy was last updated on 17.12.2026**
  + - Provider: .preprod.danfoss.com
  + - Name: test_cookie
  + My Apps
  + - You will have the option to use My apps once you login.

## https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20
entries 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix · +140/−28 lines since 2026-12-13T0356Z-intel (2026-12-13)
  + Issued November 20, 2026 · Updated November 26, 2026 (UTC)
  + to GoodCloud, our remote management service. An unauthorized party exploited a vulnerability in the
  + service and installed malware on some of those devices. We blocked the identified attack path on
  + attack and malware; CVE identifiers are pending. See
  + [Newer firmware builds it reviewed include cleanup for the known files](https://github.com/RemoteToHome-io/gl-security-incident-2026#fixed-firmware).
  + incident. **This does not mean your router is affected.** Follow the update steps below,
  + links below. You can update through the device's administration page; you do not need to run terminal
  + An update is a preventive step for users without evidence of compromise. **An update prompt
  + … 132 more added lines (read the cached page)

## https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04
entries 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix · +2/−0 lines since 2026-12-12T0356Z-intel (2026-12-12)
  + | Nov 24, 18:01 | We released updated firmware for 18 router models, adding removal of urandom_seed and strengthening a storage-related component. |
  + | Nov 21, 17:44 | GL.iNet Community members reported older malware named urandom_seed on some routers. We are continuing to investigate this malware and its relationship (if any) to this incident. |

## https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php
entries 2026-12-12/bedag-informatik-the-canton-of-bern-s-it-provider-reports · +42/−4 lines since 2026-12-13T1406Z-audit (2026-12-13)
  + 16.12.2026
  + **16. 12.
  + 2026: 16:30 Uhr**Angesichts
  + der
  + **aktuell angespannten Cyber-Bedrohungslage in der Schweiz**, von der derzeit verschiedene Unternehmen und öffentliche Institutionen betroffen sind, hat auch die Bedag Informatik AG ihre Sicherheitsvorkehrungen weiter ma
  + **Der
  + aktuelle Status im Überblick**
  + **Bedrohungslage
  + … 34 more added lines (read the cached page)

## https://www.franceinfo.fr/internet/securite-sur-internet/cyberattaques/zerobytes-a-l-origine-du-vol-de-donnees-du-fisc-revendique-un-piratage-de-donnees-visant-l-education-nationale-fin-juillet_8152235.html
entries 2026-08-15/france-dgfip-tax-authority-credential-intrusion · +0/−6 lines since 2026-12-12T0356Z-intel (2026-12-12)

## https://www.softwareok.com/?Download=Q-Dir
entries 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat · +11/−5 lines since 2026-12-16T0355Z-intel (2026-12-16)
  + | | Download Q-Dir - The Quad-Explorer 12.88 for Microsoft Windows OS on **Software**OK.com |
  + | [Q-Dir\_Installer\_x64.zip](https://www.softwareok.com/?Download=Q-Dir&goto=../Download/Q-Dir_Installer_x64.zip) for 64-Bit (x64) Windows | 2519 K |
  + | [DesktopOK](https://www.softwareok.com/?seite=Freeware/DesktopOK) | [Q-Dir](https://www.softwareok.com/?seite=Freeware/Q-Dir) | [WinScan2PDF](https://www.softwareok.com/?seite=Microsoft/WinScan2PDF) | [PointerStick](ht
  + | | [Is.My.Pong.OK](https://www.softwareok.com/?seite=Freeware/Is.My.Pong.OK) | [QuickTextPaste](https://www.softwareok.com/?seite=Microsoft/QuickTextPaste) | [NewFileTime](https://www.softwareok.com/?seite=Microsoft/New
  + | **© 2026 by Nenad Hrg ERR2: [softwareok.de](https://www.softwareok.de/?) • [softwareok.com](https://www.softwareok.com/) • [softwareok.com](https://www.softwareok.com/) • [softwareok.eu](https://www.softwareok.eu/?)** 
  + | Q-Dir_Installer.zip <<<<< for Windows | 807 K |
  + | Q-Dir_Installer_Win98.zip <<<<< for Windows | 787 K |
  + | Q-Dir_Installer_x64.zip for 64-Bit (x64) Windows | 2519 K |
  + … 3 more added lines (read the cached page)

Re-rendered (re-seeded, not compared): https://infomaniakstatus.com/fr/l1jPWM4PEW (2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily)

Home-region incident entries of the last 72 h that cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania (operation dystopia akira takedown)
- 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long (swiss wastewater plant office network compromise)
- 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting (btee awhm developer hosting intrusion)

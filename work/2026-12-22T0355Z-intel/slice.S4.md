# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 17 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 8 unseen in-window item(s), 1 already cited
  - 2026-12-21 Yazio data breach exposes personal data of 26.5 million users <https://www.bleepingcomputer.com/news/security/yazio-data-breach-exposes-personal-data-of-265-million-users/>
  - 2026-12-21 OpenAI pauses experimental AI model after agents plan wedding, go off-task <https://www.bleepingcomputer.com/news/security/openai-pauses-eim1-model-after-ai-agents-go-off-task-plan-wedding/>
  - 2026-12-21 AI-powered ARTEX attacks target US chipmakers, federal agencies <https://www.bleepingcomputer.com/news/security/ai-powered-artex-attacks-target-us-chipmakers-federal-agencies/>
  - 2026-12-21 LastPass warns of new phishing attacks targeting master passwords <https://www.bleepingcomputer.com/news/security/lastpass-warns-of-new-phishing-attacks-targeting-master-passwords/>
  - 2026-12-21 Coinbase discloses vendor data breach exposing KYC verification info <https://www.bleepingcomputer.com/news/security/coinbase-discloses-vendor-data-breach-exposing-kyc-verification-info/>
  - 2026-12-21 Why Infostealer-Stolen Passwords Outlive the Infection <https://www.bleepingcomputer.com/news/security/why-infostealer-stolen-passwords-outlive-the-infection/>
  - 2026-12-21 Nestlé data breach exposed information of 1 million accounts <https://www.bleepingcomputer.com/news/security/nestl-data-breach-exposed-information-of-1-million-accounts/>
  - 2026-12-21 European railway operator Eurostar discloses data breach <https://www.bleepingcomputer.com/news/security/european-railway-operator-eurostar-discloses-data-breach/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cnil-fr — CNIL France [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.cnil.fr/fr/actualites · feed https://www.cnil.fr/rss · recipe `url --direct https://www.cnil.fr/fr/actualites`
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Approbation de la certification européenne « Sous-traitant RGPD », le futur label de confiance fondé sur un référentiel commun <https://www.cnil.fr/fr/approbation-certification-sous-traitant-rgpd>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-21 Proton launches privacy-focused translation service supporting 75 languages <https://cyberinsider.com/proton-translate-private-ai-translation-service/>
  - 2026-12-21 Google Gemini flaw exposed users’ private chat titles in real time <https://cyberinsider.com/google-gemini-flaw-exposed-users-private-chat-titles-in-real-time/>
  - 2026-12-21 LastPass warns of phishing campaign targeting master passwords <https://cyberinsider.com/lastpass-limolane-phishing-campaign-master-passwords/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-21 DOJ unseals indictment of ‘ShinyHunters’ and “TriHash” <https://databreaches.net/2026/12/21/doj-unseals-indictment-of-shinyhunters-and-trihash/>
  - 2026-12-21 Why it took months — and a U.S. court deadline — for Navigate360 to warn victims of its hack <https://databreaches.net/2026/12/21/why-it-took-months-and-a-u-s-court-deadline-for-navigate360-to-warn-victims-of-its-hack/>
  - 2026-12-21 CH: Hackers posted police and judges’ data stolen from a Swiss canton’s staff database <https://databreaches.net/2026/12/21/ch-hackers-posted-police-and-judges-data-stolen-from-a-swiss-cantons-staff-database/>
  - 2026-12-21 Attorney General James Secures $59 Million from AT&T for Failing to Protect Customers from Two Major Data Breaches <https://databreaches.net/2026/12/21/attorney-general-james-secures-59-million-from-att-for-failing-to-protect-customers-from-two-major-data-breaches/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`, probed as `ransomware-live claims --country CH --count 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 2 unseen in-window item(s)
  - 2026-12-21 2027 Dataleaks claims sanatorium-kilchberg.ch (CH, Healthcare) <https://www.ransomware.live/id/c2FuYXRvcml1bS1raWxjaGJlcmcuY2hAMjAyNyBEYXRhbGVha3M=>
  - 2026-12-21 2027 Dataleaks claims bureauplattner.com (CH, Professional Services) <https://www.ransomware.live/id/YnVyZWF1cGxhdHRuZXIuY29tQDIwMjcgRGF0YWxlYWtz>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## troyhunt — Troy Hunt — Have I Been Pwned [standard/active, new, lookback 26 h, rss, rel B]
url https://www.troyhunt.com/ · feed https://feeds.feedburner.com/TroyHunt
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Weekly Update 535: Live From Oslo With Stefán <https://www.troyhunt.com/weekly-update-535/>
notes …admiralty audit: B — original first-hand breach research (HIBP), high reputation; weekly video roundups are low IOC/TTP density but that does not lower the source-reliability letter. No status change.

## zaufana-trzecia-strona — Zaufana Trzecia Strona [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://zaufanatrzeciastrona.pl/ · feed https://zaufanatrzeciastrona.pl/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Darmowy strażnik bezpieczeństwa infrastruktury czeka! <https://zaufanatrzeciastrona.pl/post/darmowy-straznik-bezpieczenstwa-infrastruktury-czeka/>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-01). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 27 unseen in-window item(s)
  - 2026-12-22 Loge Pythagore <https://frenchbreaches.com/alertes/loge-pythagore-suisse-piratage-fuite-donnees-francs-macons-mxxxpp7ctv401vz8ik>
  - 2026-12-22 Les Frères Gourmands <https://frenchbreaches.com/alertes/freres-gourmands-piratage-fuite-donnees-clients-iban-mxxx4vvcdg5nov0xd57>
  - 2026-12-22 Nirio - FDJ United (via Xpollens) <https://frenchbreaches.com/alertes/nirio-fdj-cyberattaque-fuite-donnees-bancaires-clients-xpollens-mxxvnn2vdl4drupp0ys>
  - 2026-12-22 L’Ordre de la Rose-Croix <https://frenchbreaches.com/alertes/amorc-ordre-rose-croix-piratage-fuite-donnees-adherents-mxsdaduqmzf88gqfpy>
  - 2026-12-21 Le Point (via OPPER) <https://frenchbreaches.com/alertes/le-point-cyberattaque-fuite-donnees-abonnes-opper-mxxu30if9ypvyn6co49>
  - 2026-12-21 L'Express (via OPPER) <https://frenchbreaches.com/alertes/lexpress-cyberattaque-fuite-donnees-abonnes-opper-mxxs87wwg2llu1hgog>
  - 2026-12-21 TADAAM <https://frenchbreaches.com/alertes/tadaam-cyberattaque-fuite-donnees-clients-shopwedo-qls-belgique-mxxrqynxfrudvg0dr9f>
  - 2026-12-21 Securex <https://frenchbreaches.com/alertes/securex-cyberattaque-fuite-donnees-clients-belgique-mxxoq90tff7xvaqeg97>
  - 2026-12-21 Julhiet Sterwen <https://frenchbreaches.com/alertes/julhiet-sterwen-cyberattaque-fuite-donnees-clients-consultants-mxxooa1tvgk12e44oc>
  - 2026-12-21 Sanatorium Kilchberg <https://frenchbreaches.com/alertes/sanatorium-kilchberg-14-542-fichiers-medicaux-revendiques-mxxoms6yt6euhrydkzs>
  - 2026-12-21 VML <https://frenchbreaches.com/alertes/vml-cyberattaque-fuite-donnees-agence-publicite-mxxol3o4ifskf4a0tar>
  - 2026-12-21 Fincons Group <https://frenchbreaches.com/alertes/fincons-group-cyberattaque-fuite-donnees-clients-mxxoif5f6ihsnwzylc8>
  - … 15 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-22 三井住友信託銀行の「三井住友信託ライフガイド」への不正アクセスについてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/22/110631>
  - 2026-12-21 旧iOSで「三井住友銀行アプリ」利用者が被害にあった不正送金についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/21/160920>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-21T22:46Z: read the listing for what the source published between the lookback start and then
  - 2026-12-21 Star's Music : fuite de données, e-mails et mots de passe chiffrés copiés <https://fuitesinfos.fr/article/2026-12-21-star-s-music>
  - 2026-12-21 Rose-Croix A.M.O.R.C. : fuite de données revendiquée, environ 43 000 personnes <https://fuitesinfos.fr/article/2026-12-21-ordre-de-la-rose-croix-a-m-o-r-c>
  - 2026-12-21 Le Point : fuite de données chez Opper, le prestataire de ses abonnements <https://fuitesinfos.fr/article/2026-12-21-le-point>
  - 2026-12-21 AlphaTango : environ 27 000 personnes touchées par une fuite de données <https://fuitesinfos.fr/article/2026-12-21-alphatango>
  - 2026-12-21 Alternatives Économiques : fuite de données d'abonnés chez un prestataire <https://fuitesinfos.fr/article/2026-12-21-alternatives-economiques>
  - 2026-12-21 Euroguitar : fuite de données, des mots de passe chiffrés copiés <https://fuitesinfos.fr/article/2026-12-21-euroguitar>
  - 2026-12-21 Frères Gourmands : fuite revendiquée touchant environ 5 000 personnes <https://fuitesinfos.fr/article/2026-12-21-freres-gourmands>
  - 2026-12-21 Fulli : cyberattaque contre une base contenant des IBAN d'usagers <https://fuitesinfos.fr/article/2026-12-21-fulli>
  - 2026-12-21 L'Humanité : fuite de données chez Opper, son prestataire d'abonnements <https://fuitesinfos.fr/article/2026-12-21-l-humanite>
  - 2026-12-21 L'Express : cyberattaque contre l'outil de gestion des abonnements <https://fuitesinfos.fr/article/2026-12-21-l-express>
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 15 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-21 Cyberattaques en série contre des médias et la Commission de la carte de presse <https://next.ink/275111/cyberattaques-en-serie-contre-des-medias-et-la-commission-de-la-carte-de-presse/>
  - 2026-12-21 Comment un faux entretien d’embauche a permis de pirater 1Password <https://next.ink/274959/comment-un-faux-entretien-dembauche-a-permis-de-pirater-1password/> [covered? 1password → 2026-11-26/1password-employee-github-account-backend-compromise (publisher not cited, dated after its last update)]
  - 2026-12-21 ☕️ Cyberattaque d’Arkéa : 9 personnes mises en examen, un vol réévalué à 220 millions d’euros <https://next.ink/brief-article/cyberattaque-darkea-9-personnes-mises-en-examen-un-vol-reevalue-a-220-millions-deuros/>
  - 2026-12-21 Interdiction des réseaux sociaux aux mineurs : l’avis mitigé du Conseil d’État <https://next.ink/275088/interdiction-des-reseaux-sociaux-aux-mineurs-lavis-mitige-du-conseil-detat/>
  - 2026-12-21 Entre 10 et 15 % des PC de l’Éducation nationale reposent sur un OS Linux ou macOS <https://next.ink/275047/entre-10-et-15-des-pc-de-leducation-nationale-reposent-sur-un-os-linux-ou-macos/>
  - 2026-12-21 ☕️ Meta met son agent IA Muse au service de la publicité ciblée <https://next.ink/brief-article/meta-met-son-agent-ia-muse-au-service-de-la-publicite-ciblee/>
  - … 9 more: `python3 tools/plan_sweep.py <run-id> --items next-ink`
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 7 unseen in-window item(s)
  - 2026-12-21 Sicherheits-News – Sammelbeitrag zum 22.12.2026 <https://borncity.com/blog/2026/12/22/sicherheits-news-sammelbeitrag-zum-22-12-2026/>
  - 2026-12-21 "Kernschmelze" im Bankenbereich? Zentralbanken empfehlen Bargeld-Vorräte; EaysBank gehackt? <https://borncity.com/blog/2026/12/22/kernschmelze-im-bankenbereich-zentralbanken-empfehlen-bargeld-vorraete-eaysbank-gehackt/>
  - 2026-12-21 Samba-Schwachstelle CVE-2026-125632 <https://borncity.com/blog/2026/12/21/samba-schwachstelle-cve-2026-125632/> [covered? CVE-2026-125632 → 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure (publisher not cited, dated after its last update)]
  - 2026-12-21 Angriffe auf Ivanti IT Service Management (20./21.12.2026) <https://borncity.com/blog/2026/12/21/angriffe-auf-ivanti-it-service-management-20-21-12-2026/> [covered? ivanti it service management → 2026-12-13/cve-2026-126124-ivanti-it-service-management-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-21 Cyberangriff auf Apotheken- und Ärzte-Abrechnungszentrum – Dr. Güldener (AÄA) <https://borncity.com/blog/2026/12/21/cyberangriff-auf-apotheken-und-aerzte-abrechnungszentrum-dr-gueldener-aaea/>
  - 2026-12-21 Microsoft hat Defender das POPCNT (SSE4.2)-Problem gefixt (Dez. 2026) <https://borncity.com/blog/2026/12/21/microsoft-hat-defender-das-popcnt-sse4-2-problem-gefixt-dez-2026/>
  - 2026-12-21 .NET 11: Microsoft verschärft die Mindestanforderungen (CPU) <https://borncity.com/blog/2026/12/21/net-11-microsoft-verschaerft-die-mindestanforderungen-cpu/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## infostealers-hudson-rock — InfoStealers (Hudson Rock threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.infostealers.com/ · feed https://www.infostealers.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-21 Infostealers Weekly Report: 2026-12-14 – 2026-12-21 <https://www.infostealers.com/report/infostealers-weekly-report-2026-12-14-2026-12-21/>
notes …lymarket/DebugBear script analysis appeared within hours); the direct dated feed https://www.infostealers.com/feed/ returned 8 items in the run. Candidate: promote to active after 3 contributing runs.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 11 unseen in-window item(s) · the 2 with a security word in the title lead, newest first within each group
  - 2026-12-21 HUG: une grosse panne informatique frappe l’hôpital genevois <https://www.tdg.ch/hug-une-grosse-panne-informatique-frappe-lhopital-genevois-948046309547>
  - 2026-12-21 HUG: une panne informatique paralyse les blocs opératoires <https://www.tdg.ch/hug-une-panne-informatique-perturbe-les-blocs-operatoires-835220857599>
  - 2026-12-21 Trafigura: des bonus records pour les traders genevois <https://www.tdg.ch/trafigura-des-bonus-records-pour-les-traders-genevois-272593063857>
  - 2026-12-21 Voix de Fête: le festival dévoile son programme 2027 <https://www.tdg.ch/voix-de-fete-le-festival-devoile-son-programme-2027-876377069816>
  - 2026-12-21 Genève: décès après un accident avec un poids lourd <https://www.tdg.ch/geneve-deces-apres-un-accident-avec-un-poids-lourd-301535334495>
  - … 6 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 48 unseen in-window item(s) · the feed reaches back only to 2026-12-21T12:33Z: read the listing for what the source published between the lookback start and then · the 33 with a security word in the title lead, newest first within each group
  - 2026-12-22 Accès aux données médicales par un prestataire externe : pourquoi une clause de confidentialité ne suffit pas <https://www.dpo-partage.fr/acces-donnees-medicales-prestataire-externe-clause-confidentialite/>
  - 2026-12-22 Clause de confidentialité données de santé : pourquoi elle n’autorise pas un prestataire externe à y accéder <https://www.dpo-partage.fr/clause-confidentialite-donnees-sante-prestataire-externe/>
  - 2026-12-22 Cyberattaque EOS : 22 820 fichiers revendiqués, que faire ? <https://www.dpo-partage.fr/cyberattaque-eos-22820-fichiers-revendiques-que-faire/>
  - 2026-12-22 Fuite de données Nirio : IBAN et soldes exposés via Xpollens, que faire ? <https://www.dpo-partage.fr/fuite-donnees-nirio-fdj-united-xpollens-iban-que-faire/>
  - 2026-12-22 Fuite de données Ordre de la Rose-Croix (AMORC) : 43 000 personnes visées <https://www.dpo-partage.fr/fuite-donnees-ordre-rose-croix-amorc-donnees-sensibles-rgpd/>
  - 2026-12-22 Fuite de données Les Frères Gourmands : IBAN et codes d’accès revendiqués <https://www.dpo-partage.fr/fuite-donnees-les-freres-gourmands-iban-codes-acces-clients-chr/>
  - 2026-12-22 Fuite de données Le Point : abonnés touchés via Opper, que faire ? <https://www.dpo-partage.fr/fuite-donnees-le-point-opper-abonnes-entreprises-que-faire/>
  - 2026-12-21 Cyberattaque Securex : plus de 13 000 fichiers revendiqués, que faire ? <https://www.dpo-partage.fr/cyberattaque-securex-13000-fichiers-revendiques-que-faire/>
  - 2026-12-21 Cyberattaque Fincons Group : 17 619 fichiers revendiqués, que faire ? <https://www.dpo-partage.fr/cyberattaque-fincons-group-17619-fichiers-revendiques-que-faire/>
  - 2026-12-21 Cyberattaque VML : 10 338 fichiers revendiqués, que faire ? <https://www.dpo-partage.fr/cyberattaque-vml-10338-fichiers-revendiques-que-faire/>
  - 2026-12-21 Fuite de données Alternatives Économiques : prestataire d’abonnements touché, que faire ? <https://www.dpo-partage.fr/fuite-donnees-alternatives-economiques-opper-abonnes-entreprises/>
  - 2026-12-21 Fuite de données AlphaTango : drones enregistrés, que doivent faire les entreprises ? <https://www.dpo-partage.fr/fuite-donnees-alphatango-dgac-drones-entreprises-exploitantes/>
  - … 36 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …Added 2026-12-06T0355Z-intel: French data-protection practitioners' write-ups that link a victim's own channels and say what the notice leaves unpublished and what a customer does first; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## linformatique-org — Linformatique.org [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.linformatique.org · feed https://www.linformatique.org/feed/
probe: new, 61 unseen in-window item(s) · the 9 with a security word in the title lead, newest first within each group
  - 2026-12-21 IKEA alerte ses clients après une cyberattaque visant Yotpo <https://www.linformatique.org/ikea-alerte-clients-cyberattaque-prestataire-yotpo-avis/>
  - 2026-12-21 Au Canada, l’assureur bancaire CDIC s’excuse après un post cyber <https://www.linformatique.org/canada-cdic-sadc-excuses-post-cyberattaques-depots-bancaires/>
  - 2026-12-21 Carrefour Belgique visé par une attaque sur sa Bonus Card <https://www.linformatique.org/carrefour-belgique-cyberattaque-bonus-card-donnees-clients/>
  - 2026-12-21 Comprendre la confidentialité, le RGPD et le partage Google Drive <https://www.linformatique.org/confidentialite-rgpd-partage-lecture-seule-google-drive/>
  - 2026-12-21 Singapour, Aspial Lifestyle révèle une fuite liée à son appli <https://www.linformatique.org/singapour-aspial-lifestyle-fuite-donnees-application-maxi-cash/>
  - 2026-12-21 Près de 40 caisses chômage américaines ciblées par des attaques IA <https://www.linformatique.org/cyberattaques-ia-40-caisses-chomage-etats-unis-reemployct/>
  - 2026-12-21 Cyberattaque dans le Wyoming, plusieurs sites publics coupés <https://www.linformatique.org/cyberattaque-wyoming-serveurs-web-gouverneur-hors-ligne/>
  - 2026-12-21 Plus de 107 000 failles CVE en 2026, un record poussé par l’IA <https://www.linformatique.org/record-107061-failles-cve-2026-ia-exploitation-cisa-kev/>
  - 2026-12-21 Acronis pour cPanel visé par CVE-2026-152070, faille Linux active <https://www.linformatique.org/acronis-cpanel-cve-2026-152070-elevation-privileges-linux-cisa/> [covered? CVE-2026-152070 → 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve (publisher not cited, dated after its last update)]
  - 2026-12-21 Destiny Rising fermera ses serveurs en février 2027 après 18 mois <https://www.linformatique.org/destiny-rising-fermeture-serveurs-fevrier-2027-netease/>
  - 2026-12-21 OpenAI dévoile GPT-Ada pour créer des jeux vidéo 3D en deux semaines <https://www.linformatique.org/openai-gpt-ada-developpement-jeux-video-3d-voyager/>
  - 2026-12-21 Rattle d’Anthropic passe 10 000 étoiles malgré trois bugs de parseur <https://www.linformatique.org/rattle-anthropic-10000-etoiles-github-trois-bugs-parseur/>
  - … 49 more: `python3 tools/plan_sweep.py <run-id> --items linformatique-org`
notes …rough its RSS feed (WordPress, dated items); article pages read with extract. A relay, so leads only: corroborate from the victim notice or A/B journalism. Promote to active after 3 contributing runs.

## bluewin-ch-schweiz — blue News (bluewin.ch), Schweiz section, Keystone-SDA wire text [standard/active, rotation, lookback 29 h, bridge, rel B]
url https://www.bluewin.ch/de/news/schweiz/
notes …e section page is a navigation shell and the host serves no RSS (the usual feed paths answer 404), so discovery is through `news-search --country CH --resolve`. Wire text, so reliability B (agency copy of first-hand statements). | 2026-12-21 (2026-12-21T0355Z-intel): promoted candidate to active, cited by published entries from 5 distinct runs (latest 2026-12-18T0355Z-intel; sources.promotion_due)

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
54 article(s) an earlier fire's agents already saw are left out.
2026-12-22 01:34Z | Blick | blick.ch | de | Neuer Datenklau bei TCS Camping – Tausende Kunden betroffen
2026-12-21 21:10Z | 20 Minuten | 20min.ch | fr | Cyberattaque chez Ikea : les données clients exposées par le prestataire Yotpo → https://www.20min.ch/fr/story/ikea-vise-a-son-tour-une-cyberattaque-expose-les-donnees-personnelles-des-clients-103689882
2026-12-21 20:23Z | rts.ch | rts.ch | fr | Cyberattaque contre les TL : perturbations 5 jours plus tard [covered? cyberattaque contre les tl → 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack (dated after its last update)]
2026-12-21 18:12Z | 24 Heures | 24heures.ch | fr | Comment l’IA a transformé les cyberattaques en routine en quelques mois (not among the 127 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-21 17:57Z | www.mobilityblog.ch | mobilityblog.ch | de | TL informieren nach Cyberangriff über Lage → https://www.mobilityblog.ch/tl-informieren-cyberangriff/
2026-12-21 17:28Z | Watson | watson.ch | fr | Fnac a été visée par une cyberattaque → https://www.watson.ch/fr/international/technologie/328670656-fnac-a-ete-visee-par-une-cyberattaque
2026-12-21 17:25Z | Leman bleu | lemanbleu.ch | fr | Panne informatique aux HUG: «Toutes les opérations urgentes ont été effectuées» → http://www.lemanbleu.ch/Scripts/Index.aspx?id=577182
2026-12-21 16:45Z | Corriere del Ticino | cdt.ch | it | Grave guasto informatico all'Ospedale universitario di Ginevra
2026-12-21 16:42Z | 24 Heures | 24heures.ch | fr | Ikea victime d'une cyberattaque, vos données ont peut-être fuité → https://www.24heures.ch/ikea-des-donnees-clients-compromises-apres-une-cyberattaque-641206989737
2026-12-21 16:39Z | Le Matin | lematin.ch | fr | Genève: Les HUG confrontés à une panne informatique, cellule de crise activée → https://www.lematin.ch/story/geneve-une-importante-panne-informatique-perturbe-les-hug-103689536
2026-12-21 16:25Z | Canal9 | canal9.ch | de | Cyberangriff: Tausende persönliche Daten von Walliser Kantonsangestellten wurden von Hackern gestohlen, auch weitere Organisationen sind betroffen. → https://canal9.ch/de/cyberangriff-tausende-personliche-daten-von-walliser-kantonsangestellten-wurden-von-hackern-gestohlen-auch-weitere-organisationen-sind-betroffen/
2026-12-21 16:20Z | La Télé | latele.ch | fr | Panne informatique aux HUG : soins vitaux assurés, sans cyberattaque → https://latele.ch/articles/les-hug-subissent-une-importante-panne-informatique
2026-12-21 16:19Z | Radio Lac | radiolac.ch | fr | Panne aux HUG: pas de cyberattaque, mais des opérations reportées → https://www.radiolac.ch/actualite/panne-aux-hug-pas-de-cyberattaque-mais-des-operations-reportees/
2026-12-21 15:46Z | SRF | srf.ch | de | Universitätsspital Genf kämpft mit IT-Panne → https://www.srf.ch/news/schweiz/ursache-unklar-universitaetsspital-genf-kaempft-mit-it-ausfall
2026-12-21 15:38Z | Nau | nau.ch | de | Datenleck bei Ikea-Dienstleister → https://www.nau.ch/news/wirtschaft/datenleck-bei-ikea-dienstleister-67218189
2026-12-21 15:34Z | Watson | watson.ch | fr | Ikea a été victime d'une cyberattaque → https://www.watson.ch/fr/international/technologie/957038937-ikea-a-ete-victime-d-une-cyberattaque
2026-12-21 15:00Z | wundo.ch | wundo.ch | de | KI-Cyberangriffe ohne Ende: So sollten sich KMU schützen
2026-12-21 14:42Z | La Liberté | laliberte.ch | fr | Vol de données. Une cyberattaque expose les données personnelles de clients d'Ikea → https://www.laliberte.ch/articles/une-cyberattaque-expose-les-donnees-personnelles-de-clients-d-ikea-1511704
2026-12-21 14:13Z | Blick | blick.ch | fr | Cyberattaque chez Ikea: les données de clients exposées dans plusieurs pays → https://www.blick.ch/fr/monde/ikea-des-donnees-clients-exposees-apres-une-cyberattaque/1773q0s
2026-12-21 13:48Z | rts.ch | rts.ch | fr | HUG : une importante panne informatique perturbe les soins
2026-12-21 12:52Z | Watson | watson.ch | fr | Le bilan de la cyberattaque contre Galaxus revu à la baisse → https://www.watson.ch/fr/suisse/securite/335143735-le-bilan-de-la-cyberattaque-contre-galaxus-revu-a-la-baisse
2026-12-21 12:03Z | blue News | bluewin.ch | it | Attacco hacker a Rolex, rubati dati personali di clienti → https://www.bluewin.ch/it/digitale/attacco-hacker-a-rolex-rubati-dati-personali-di-clienti-li.3722186
2026-12-21 11:58Z | RFJ | rfj.ch | fr | Galaxus: fuite de données moins importante qu'initialement estimée
2026-12-21 11:51Z | The Cryptonomist | cryptonomist.ch | it | Attacco hacker al bridge di TAC: perdita di 4,97 milioni → https://cryptonomist.ch/2026/12/21/attacco-hacker-al-bridge-di-tac/
2026-12-21 10:20Z | rts.ch | rts.ch | fr | Rolex : des données clients dérobées lors d'une cyberattaque
2026-12-21 10:04Z | Corriere del Ticino | cdt.ch | it | Attacco hacker a Rolex, rubati i dati personali dei clienti
2026-12-21 09:57Z | Tribune de Genève | tdg.ch | fr | Une importante panne informatique frappe les HUG, qui excluent une cyberattaque → https://www.tdg.ch/hug-une-panne-informatique-perturbe-les-blocs-operatoires-835220857599
2026-12-21 09:45Z | Leman bleu | lemanbleu.ch | fr | Rolex victime d'une cyberattaque
2026-12-21 09:31Z | Watson | watson.ch | fr | Rolex à son tour victime d'une cyberattaque → https://www.watson.ch/fr/suisse/securite/645422465-rolex-a-son-tour-victime-d-une-cyberattaque
2026-12-21 09:19Z | blue News | bluewin.ch | fr | Piratage de Galaxus: ce que les escrocs peuvent faire avec votre numéro IBAN volé → https://www.bluewin.ch/fr/infos/suisse/attaque-de-pirates-informatiques-contre-galaxus-ce-que-les-escrocs-peuvent-faire-avec-ton-iban-li.3721931
2026-12-21 08:50Z | Le Temps | letemps.ch | fr | «On travaille à l’aveugle»: aux HUG, récit d’une panne informatique qui a généré angoisse et solidarité → https://www.letemps.ch/suisse/geneve/les-hug-confrontes-a-une-panne-informatique-depuis-cette-nuit-une-cellule-de-crise-activee
2026-12-21 08:04Z | blue News | bluewin.ch | de | Hackerangriff auf Galaxus – was Betrüger mit deiner IBAN anstellen können → https://www.bluewin.ch/de/digital/hackerangriff-auf-galaxus-was-betrueger-mit-deiner-iban-anstellen-koennen-li.3721827
2026-12-21 07:06Z | Marchhoefe24 | marchhoefe24.ch | de | SCRJ: Hackerangriff auf SGKB Corner mit Phishing
2026-12-21 07:03Z | 24 Heures | 24heures.ch | fr | Cyberattaques en Suisse: ce que les experts gardent chez eux au cas où (not among the 127 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-21 07:00Z | DCOD Cybersécurité | dcod.ch | fr | Failles & zero-day : 12 vulnérabilités critiques du 21 décembre 2026 (dont Cisco ASA)
2026-12-22 03:28Z | Cyberattaque.org | cyberattaque.org | fr | Apple corrige une grave faille menaçant les iPhone d’une cyberattaque
2026-12-22 03:26Z | Linfo.re | linfo.re | fr | La commission de la carte de presse victime d'une cyberattaque
2026-12-22 03:11Z | Vietnam.vn | vietnam.vn | de | Belgien droht zum Jahresende ein Anstieg von Cyberangriffen.
2026-12-22 02:39Z | Fuites Infos | fuitesinfos.fr | fr | Auto Contrôle Savoyard : fuite de données revendiquée visant ses clients → https://fuitesinfos.fr/article/2026-12-20-auto-controle-savoyard
2026-12-22 02:39Z | Fuites Infos | fuitesinfos.fr | fr | CCIJP : fuite revendiquée de 156 242 lignes visant des journalistes → https://fuitesinfos.fr/article/2026-12-21-ccijp
2026-12-22 02:37Z | shattered.io | shattered.io | it | Ransomware: The Gentlemen vs Qilin, 139 contro 131
2026-12-22 02:32Z | Head Topics | fr.headtopics.com | fr | Cyberattaques en Australie : Albanese alerte face à une vague de piratage opportuniste → https://fr.headtopics.com/news/cyberattaques-en-australie-albanese-alerte-face-a-une-90944502
2026-12-22 02:22Z | Cyberattaque.org | cyberattaque.org | fr | Cyberattaque contre CominGaïa : des pièces d’identité et des IBAN mis en vente → https://www.cyberattaque.org/cyberattaque-contre-comingaia-des-pieces-didentite-et-des-iban-mis-en-vente/
2026-12-22 02:13Z | BornCity | borncity.com | de | "Kernschmelze" im Bankenbereich? Zentralbanken empfehlen Bargeld-Vorräte; EaysBank gehackt?
2026-12-22 01:07Z | www.prudencia.media | prudencia.media | fr | La CCIJP visée par une cyberattaque et une fuite de données revendiquée

# Victim channels behind covered incidents — 2 changed of 16 watched (1 seeded, 0 unreadable, 12 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/
entries 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · +1/−1 lines since 2026-12-20T0355Z-intel (2026-12-20)
  + Software release 5.5.2 and the required **Danux 4.14.017.194** package are available through the support page.

## https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten
entries 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · +1/−1 lines since 2026-12-19T0355Z-intel (2026-12-19)
  + ## Stand: 21.12.2026

Re-rendered (re-seeded, not compared): https://www.abacus.ch/cyberangriff (2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities)

Home-region incident entries of the last 72 h that cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting (btee awhm developer hosting intrusion; primary frenchbreaches.com)
- 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack (transports publics lausannois cyberattack; primary www.lematin.ch)
- 2026-12-19/university-of-basel-reports-theft-of-about-54-000-personal (university of basel universe portal data theft; primary onlinereports.ch)

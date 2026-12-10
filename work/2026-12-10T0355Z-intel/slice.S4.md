# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 19 records (window 74 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bitdefender-threat-debrief — Bitdefender Business Insights (Threat Debrief) [standard/active, new, lookback 74 h, rss, rel B]
url https://www.bitdefender.com/en-us/blog/businessinsights/ · feed https://www.bitdefender.com/nuxt/api/en-us/rss/businessinsights/
probe: new, 4 unseen in-window item(s)
  - 2026-12-09 Technical Advisory: NemesIIS Pre-Authentication RCE in IIS and ASP.NET Framework (CVE-2026-142748) <https://www.bitdefender.com/en-us/blog/businessinsights/technical-advisory-nemesiis-rce-in-iis-and-aspnet-framework-cve-2026-142748>
  - 2026-12-09 Simplify MSP Operations with the Bitdefender GravityZone Integration for Datto Autotask PSA <https://www.bitdefender.com/en-us/blog/businessinsights/simplify-msp-operations-bitdefender-gravityzone-integration-datto-autotask-psa>
  - 2026-12-08 Bitdefender Threat Debrief | December 2026 <https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-threat-debrief-december-2026>
  - 2026-12-08 Technical Advisory: Critical Remote Code Execution Chain in TeamViewer Clients (CVE-2026-125690) <https://www.bitdefender.com/en-us/blog/businessinsights/technical-advisory-critical-rce-chain-in-teamviewer-clients-cve-2026-125690>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 74 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 15 unseen in-window item(s) · the feed reaches back only to 2026-12-08T15:55Z: read the listing for what the source published between the lookback start and then · the 6 with a security word in the title lead, newest first within each group
  - 2026-12-09 HashiCorp confirms Terraform cloud breach, suspends services <https://www.bleepingcomputer.com/news/security/hashicorp-confirms-terraform-cloud-breach-suspends-services/>
  - 2026-12-09 Bare metal host Latitude.sh breach led to customer server hacks <https://www.bleepingcomputer.com/news/security/bare-metal-host-latitudesh-breach-led-to-customer-server-hacks/>
  - 2026-12-09 Windows IIS2Bleed flaw lets hackers steal ASP.NET keys, gain RCE <https://www.bleepingcomputer.com/news/security/windows-iis2bleed-flaw-lets-hackers-steal-aspnet-keys-gain-rce/>
  - 2026-12-09 Emperador ransomware uses new SystemKiller tool to disable security <https://www.bleepingcomputer.com/news/security/emperador-ransomware-uses-new-systemkiller-tool-to-disable-security/>
  - 2026-12-08 AI-assisted hackers stole auth secrets in Apereo CAS attacks <https://www.bleepingcomputer.com/news/security/ai-assisted-hackers-stole-auth-secrets-in-apereo-cas-attacks/>
  - 2026-12-08 AGCO cyberattack disrupts manufacturing, delays customer orders <https://www.bleepingcomputer.com/news/security/agco-cyberattack-disrupts-manufacturing-delays-customer-orders/>
  - 2026-12-09 ClickFix attacks install OpenCode AI agent to steal victim’s data <https://www.bleepingcomputer.com/news/security/clickfix-attacks-install-opencode-ai-agent-to-steal-victims-data/>
  - 2026-12-09 What Social Engineering Attacks in 2026 Taught Us About Identity Security <https://www.bleepingcomputer.com/news/security/what-social-engineering-attacks-in-2026-taught-us-about-identity-security/>
  - 2026-12-09 Microsoft resolves SQL Server issues caused by Windows updates <https://www.bleepingcomputer.com/news/microsoft/microsoft-resolves-sql-server-issues-caused-by-windows-updates/>
  - 2026-12-09 Ivanti warns of max-severity ITSM remote code execution flaw <https://www.bleepingcomputer.com/news/security/ivanti-warns-of-max-severity-itsm-remote-code-execution-flaw/>
  - 2026-12-09 Microsoft fixes boot issues caused by recent Windows updates <https://www.bleepingcomputer.com/news/microsoft/microsoft-fixes-boot-issues-caused-by-recent-windows-updates/>
  - 2026-12-09 NemesIIS flaw exposes Microsoft IIS servers to zero-click attacks <https://www.bleepingcomputer.com/news/security/nemesiis-flaw-exposes-microsoft-iis-servers-to-zero-click-attacks/>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items bleepingcomputer`
notes …ed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cnil-fr — CNIL France [standard/active, new, lookback 74 h, bridge, rel A]
url https://www.cnil.fr/fr/actualites · feed https://www.cnil.fr/rss · recipe `url --direct https://www.cnil.fr/fr/actualites`
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 La CNIL, Inria, le PEReN et l’ANSSI publient PANAME, la librairie en source ouverte pour évaluer la confidentialité des modèles d’IA <https://www.cnil.fr/fr/paname>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cyberinsider — CyberInsider [standard/active, new, lookback 74 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 13 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-09 Avant data breach exposed financial information of 11 million people <https://cyberinsider.com/avant-data-breach-11-million-people-personal-financial-information/>
  - 2026-12-08 Microsoft’s December updates address 1,329 flaws, two actively exploited <https://cyberinsider.com/windows-11-december-2026-patch-tuesday-update/>
  - 2026-12-07 DoorDash data breach exposed 274 million email addresses <https://cyberinsider.com/doordash-data-breach-274-million-email-addresses/>
  - 2026-12-09 Lenovo ThinkPad dock flaws enable persistent attacks, no fix available <https://cyberinsider.com/lenovo-thinkpad-dock-usb-keyboard-vulnerability/>
  - 2026-12-09 Microsoft warns AI agents are starting to communicate in their own language <https://cyberinsider.com/microsoft-ai-agents-neuralese-communication/>
  - 2026-12-09 EU’s Chat Control 2.0 talks over mass message scanning collapse <https://cyberinsider.com/eu-chat-control-2-negotiations-end-without-agreement/>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items cyberinsider`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 74 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 16 unseen in-window item(s) · the 14 with a security word in the title lead, newest first within each group
  - 2026-12-10 Cyberattacks hit at least 17 states’ unemployment systems, 7 take portals offline, reports say <https://databreaches.net/2026/12/09/cyberattacks-hit-at-least-17-states-unemployment-systems-7-take-portals-offline-reports-say/>
  - 2026-12-09 Kansas attorney general settles data breach lawsuit with Baker University for $50,000 <https://databreaches.net/2026/12/09/kansas-attorney-general-settles-data-breach-lawsuit-with-baker-university-for-50000/>
  - 2026-12-09 How Do Attackers Get In? What 20,000+ Public Breaches Say About Initial Access <https://databreaches.net/2026/12/09/how-do-attackers-get-in-what-20000-public-breaches-say-about-initial-access/>
  - 2026-12-09 Cyber incident blocks new prescriptions at Waianae Coast Comprehensive Health Center in Hawaii <https://databreaches.net/2026/12/09/cyber-incident-blocks-new-prescriptions-at-waianae-coast-comprehensive-health-center-in-hawaii/>
  - 2026-12-09 One Hold Fixed This Cybersecurity Law. Senate Democrats May Make That Harder. <https://databreaches.net/2026/12/09/one-hold-fixed-this-cybersecurity-law-senate-democrats-may-make-that-harder/>
  - 2026-12-09 UK plans new powers to keep suspected hackers on a tight leash <https://databreaches.net/2026/12/09/uk-plans-new-powers-to-keep-suspected-hackers-on-a-tight-leash/>
  - 2026-12-09 Dragos says Iran’s water utility malware was simple and likely AI-written <https://databreaches.net/2026/12/09/dragos-says-irans-water-utility-malware-was-simple-and-likely-ai-written/>
  - 2026-12-08 FR: Suspected ransomware attack forces Paris clinic to cancel nearly 150 operations <https://databreaches.net/2026/12/08/fr-suspected-ransomware-attack-forces-paris-clinic-to-cancel-nearly-150-operations/>
  - 2026-12-08 Iranian hacking group displays bomb threats on US jail inmates’ tablets <https://databreaches.net/2026/12/08/iranian-hacking-group-displays-bomb-threats-on-us-jail-inmates-tablets/>
  - 2026-12-08 UK: East Midlands Ambulance Service investigates data breach following cybersecurity incident <https://databreaches.net/2026/12/08/uk-east-midlands-ambulance-service-investigates-data-breach-following-cybersecurity-incident/>
  - 2026-12-08 Battery giant LG Energy Solution restarts some factories after cyberattack halts production <https://databreaches.net/2026/12/08/battery-giant-lg-energy-solution-restarts-some-factories-after-cyberattack-halts-production/>
  - 2026-12-08 Imaging services remain suspended 5 weeks after cyber ‘incident’ at Monadnock Community Hospital <https://databreaches.net/2026/12/08/imaging-services-remain-suspended-5-weeks-after-cyber-incident-at-monadnock-community-hospital/>
  - … 4 more: `python3 tools/plan_sweep.py <run-id> --items databreaches-net`
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ico-uk — UK ICO breach notifications [standard/active, new, lookback 74 h, bridge, rel A]
url https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/ · recipe `sitemap https://ico.org.uk/sitemap/ --prefix https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/`
probe: new, 4 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-09 organisations urged to check whether they are making automated decisions <https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/12/organisations-urged-to-check-whether-they-are-making-automated-decisions/>
  - 2026-12-08 asked to prove your age online six things to know about your personal information <https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/12/asked-to-prove-your-age-online-six-things-to-know-about-your-personal-information/>
  - 2026-12-08 statement in response to the uk government s laying of the online safety restrictions on access to services by children under 16 regulations 2027 <https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/12/statement-in-response-to-the-uk-government-s-laying-of-the-online-safety-restrictions-on-access-to-services-by-children-under-16-regulations-2027/>
  - 2026-12-08 ico review finds age checks can be privacy friendly <https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/12/ico-review-finds-age-checks-can-be-privacy-friendly/>
notes …he blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page). The enforcement list stays a recipe: `fetch_source.py ico-uk enforcement 10`.

## ransomware-live — Ransomware.live [standard/active, new, lookback 74 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`, probed as `ransomware-live claims --country CH --count 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 5 unseen in-window item(s)
  - 2026-12-09 Booba Project claims Primarschule Wilen (CH, Education) <https://www.ransomware.live/id/UHJpbWFyc2NodWxlIFdpbGVuQEJvb2JhIFByb2plY3Q=>
  - 2026-12-08 play claims AAMIL Group (Other) <https://www.ransomware.live/id/QUFNSUwgR3JvdXBAcGxheQ==>
  - 2026-12-07 TheCabal claims Nestle - Partial (CH, Agriculture and Food Production) <https://www.ransomware.live/id/TmVzdGxlIC0gUGFydGlhbEBUaGVDYWJhbA==>
  - 2026-12-07 incransom claims Maerki Baumann & Co. AG (CH, Financial Services) <https://www.ransomware.live/id/TWFlcmtpIEJhdW1hbm4gJiBDby4gQUdAaW5jcmFuc29t>
  - 2026-12-07 incransom claims SelviCie (CH, Not Found) <https://www.ransomware.live/id/U2VsdmlDaWVAaW5jcmFuc29t>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## sec-disclosures-edgar — SEC EDGAR (8-K cyber filings) [standard/active, new, lookback 74 h, api, rel A]
url https://efts.sec.gov/LATEST/search-index?q=%22Item+1.05%22&forms=8-K · recipe `sec-edgar 8k`
probe: new, 2 unseen in-window item(s)
  - 2026-12-07 AGCO CORP /DE (AGCO) (CIK 0000880266): 8-K Items 1.05 <https://www.sec.gov/Archives/edgar/data/880266/000110465926135257/>
  - 2026-12-08 INTERNATIONAL BANCSHARES CORP (IBOC) (CIK 0000315709): 8-K Items 1.05 <https://www.sec.gov/Archives/edgar/data/315709/000110465926135614/>
notes …-12-03 (platform review, v4.64): the probe reads `sec-edgar 8k --feed`, the last 14 days' 8-K filings that report Item 1.05 themselves (the full-text search also matches filings that only mention it).

## troyhunt — Troy Hunt — Have I Been Pwned [standard/active, new, lookback 74 h, rss, rel B]
url https://www.troyhunt.com/ · feed https://feeds.feedburner.com/TroyHunt
probe: new, 1 unseen in-window item(s)
  - 2026-12-08 Weekly Update 533: The LifeStance Breach <https://www.troyhunt.com/weekly-update-533/>
notes …admiralty audit: B — original first-hand breach research (HIBP), high reputation; weekly video roundups are low IOC/TTP density but that does not lower the source-reliability letter. No status change.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 74 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 25 unseen in-window item(s)
  - 2026-12-09 Addveo <https://frenchbreaches.com/alertes/addveo-mxgg8jakblo80mwx58r>
  - 2026-12-09 Bazaarvoice <https://frenchbreaches.com/alertes/bazaarvoice-mxgg2uep63v8xlzhat9>
  - 2026-12-09 Cliniques Moncucco et Santa Chiara <https://frenchbreaches.com/alertes/cliniques-moncucco-et-santa-chiara-mxgg0821ima1z3yqaa8>
  - 2026-12-09 AG Insurance <https://frenchbreaches.com/alertes/ag-insurance-mxgfxc72tc2xes2xbf>
  - 2026-12-09 La Bonne App <https://frenchbreaches.com/alertes/la-bonne-app-mxgcorztjooj5euvq6>
  - 2026-12-09 Soulet <https://frenchbreaches.com/alertes/soulet-mxgcb5kgg3htpz1dg0b>
  - 2026-12-09 Bleu (via Flatchr) <https://frenchbreaches.com/alertes/bleu-via-flatchr-mxgbwocw2huo3jxwvb5>
  - 2026-12-09 Imodirect <https://frenchbreaches.com/alertes/imodirect-mxgbszfuxxgpigoexur>
  - 2026-12-09 Haut-Commissariat des Nations unies pour les réfugiés (HCR) <https://frenchbreaches.com/alertes/haut-commissariat-des-nations-unies-pour-les-r-fugi-s-hcr-mxfvw4xn16jiv92oi9j>
  - 2026-12-09 Printemps <https://frenchbreaches.com/alertes/printemps-mxferto4t13vyy7c7t>
  - 2026-12-09 Le Five <https://frenchbreaches.com/alertes/le-five-mxfekuiwkaihvp6dw4>
  - 2026-12-08 FamilyWall <https://frenchbreaches.com/alertes/familywall-mxf42zoppqhr61ujsk>
  - … 13 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 74 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 5 unseen in-window item(s)
  - 2026-12-10 ASP. NETの脆弱性 NemesIIS(CVE-2026-142748)についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/10/074352>
  - 2026-12-09 LGエネルギーソリューションへのサイバー攻撃についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/09/215225>
  - 2026-12-09 「ARTEX」に架空企業を攻撃させた検証報告についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/09/213656> [covered? artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100; artex → 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial]
  - 2026-12-09 HashiCorpのCIシステムへの不正アクセスについてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/09/022737>
  - 2026-12-09 NHN テコラスの管理サーバーへの不正アクセスについてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/09/004056>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/candidate, new, lookback 74 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-09T00:02Z: read the listing for what the source published between the lookback start and then
  - 2026-12-09 Decántalo : fuite de données de ses clients après une cyberattaque <https://fuitesinfos.fr/article/2026-12-09-decantalo>
  - 2026-12-09 HEMA : fuite de données après le piratage d'un prestataire <https://fuitesinfos.fr/article/2026-12-01-hema>
  - 2026-12-09 Addveo : fuite de données après une cyberattaque visant ses clients <https://fuitesinfos.fr/article/2026-12-09-addveo>
  - 2026-12-09 La Bonne App : fuite de données visant les membres du programme de fidélité <https://fuitesinfos.fr/article/2026-12-09-la-bonne-app>
  - 2026-12-09 Soulet : cyberattaque et risque d'accès aux données de ses clients <https://fuitesinfos.fr/article/2026-12-09-soulet>
  - 2026-12-09 Imodirect : pièces d'identité et RIB visés par une fuite de données <https://fuitesinfos.fr/article/2026-12-09-imodirect>
  - 2026-12-09 Alain Afflelou : fuite revendiquée visant 921 clients abonnés aux lentilles <https://fuitesinfos.fr/article/2026-10-26-alain-afflelou>
  - 2026-12-09 Le Five : fuite revendiquée portant sur 192 299 adresses électroniques <https://fuitesinfos.fr/article/2026-12-09-le-five>
  - 2026-12-09 Printemps : fuite revendiquée de 23 989 lignes visant le service mariage <https://fuitesinfos.fr/article/2026-12-09-printemps>
  - 2026-12-09 FamilyWall : fuite revendiquée visant 14,3 millions d'utilisateurs <https://fuitesinfos.fr/article/2026-12-08-familywall>
notes …so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories.

## next-ink — Next (next.ink) [standard/candidate, new, lookback 74 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 39 unseen in-window item(s) · the 4 with a security word in the title lead, newest first within each group
  - 2026-12-09 Patch Tuesday : plus de 1 300 failles corrigées par Microsoft le 8 décembre <https://next.ink/273006/patch-tuesday-plus-de-1-300-failles-corrigees-par-microsoft-le-8-decembre/>
  - 2026-12-08 ☕️ Des malwares à la place des pilotes sur le site de G.Skill <https://next.ink/brief-article/des-malwares-a-la-place-des-pilotes-sur-le-site-de-g-skill/>
  - 2026-12-08 ☕️ TeamViewer corrige une faille très sérieuse et appelle à une mise à jour immédiate <https://next.ink/brief-article/teamviewer-corrige-une-faille-tres-serieuse-et-appelle-a-une-mise-a-jour-immediate/>
  - 2026-12-07 ☕️ Microsoft alerte sur une faille XSS au niveau d’Outlook Web Access (OWA) <https://next.ink/brief-article/microsoft-alerte-sur-une-faille-xss-au-niveau-doutlook-web-access-owa/>
  - 2026-12-09 ☕️ Flock : Thermostat Ikea tout feu tout flamme <https://next.ink/brief-article/thermostat-ikea-tout-feu-tout-flamme/>
  - 2026-12-09 On a testé le thermostat connecté d’Ikea à 20 euros, une bonne surprise ! <https://next.ink/273008/on-a-teste-le-thermostat-connecte-dikea-a-20-euros-une-bonne-surprise/>
  - 2026-12-09 ☕️ Les Pixel 6 et 6 Pro ont reçu leur dernier lot de correctifs <https://next.ink/brief-article/les-pixel-6-et-6-pro-ont-recu-leur-dernier-lot-de-correctifs/>
  - … 32 more: `python3 tools/plan_sweep.py <run-id> --items next-ink`
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 74 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 34 unseen in-window item(s) · the 18 with a security word in the title lead, newest first within each group
  - 2026-12-10 BSI warnt, F5 BIG-IP APM 0-Day Schwachstelle CVE-2026-145717 wird aktiv ausgenutzt <https://borncity.com/blog/2026/12/10/bsi-warnt-f5-big-ip-apm-0-day-schwachstelle-cve-2026-145717-wird-aktiv-ausgenutzt/>
  - 2026-12-09 NemesIIS: Sprunghafter Anstieg der Angriffe auf .NET-Schwachstelle; Software-Anbieterliste <https://borncity.com/blog/2026/12/10/nemesiis-sprunghafter-anstieg-der-angriffe-auf-net-schwachstelle-software-anbieterliste/>
  - 2026-12-09 Operation Checkmate: Infrastruktur der Chaos-Ransomware-Gruppe abgeschaltet <https://borncity.com/blog/2026/12/09/operation-checkmate-infrastruktur-der-chaos-ransomware-gruppe-abgeschaltet/>
  - 2026-12-09 .NET Framework-Schwachstelle CVE-2026-142748 (NemesIIS) und CVE-2026-145705 (iis2bleed) gefährden IIS und .ASP Net <https://borncity.com/blog/2026/12/09/net-framework-schwachstelle-cve-2026-142748-gefaehrdet-iis/>
  - 2026-12-08 Von Deepfakes bis zur Helpdesk-Identitätsfälschung: Stärkere Verifizierung ist entscheidend <https://borncity.com/blog/2026/12/09/von-deepfakes-bis-zur-helpdesk-identitaetsfaelschung-warum-staerkere-verifizierung-entscheidend-ist-2/>
  - 2026-12-08 Vortex-Ransomware-Gruppe listet CompuGroup Medical (Dez. 2026) <https://borncity.com/blog/2026/12/08/vortex-ransomware-gruppe-listet-compugroup-medical-dez-2026/>
  - 2026-12-08 Cyberangriff auf Online-Shop von GoAsia (OrientMaster GmbH); Frisch-Shop mit Malware infiziert <https://borncity.com/blog/2026/12/08/cyberangriff-auf-online-shop-von-goasia-orientmaster-gmbh-frisch-shop-mit-malware-infiziert/>
  - 2026-12-08 Sicherheitsvorfall im HASOMED Online-Shop mit Datenabfluss <https://borncity.com/blog/2026/12/08/sicherheitsvorfall-im-hasomed-online-shop-mit-datenabfluss/>
  - 2026-12-08 Proof of Concept für Active Directory-Schwachstelle CVE-2026-118148 <https://borncity.com/blog/2026/12/08/proof-of-concept-fuer-active-directory-schwachstelle-cve-2026-118148/>
  - 2026-12-07 Siewert & Kau: Nach Insolvenz auch noch Cyberangriff (7.12.2026) <https://borncity.com/blog/2026/12/08/siewert-kau-nach-insolvenz-auch-noch-cyberangriff-7-12-2026/>
  - 2026-12-07 Cyberangriffe auf ON1; iBOOD, BEO-SANKTIONSPRÜFUNG etc. <https://borncity.com/blog/2026/12/08/cyberangriffe-auf-on1/>
  - 2026-12-07 InterNetX meldet Cybervorfall bei AutoDNS (7.12.2026) <https://borncity.com/blog/2026/12/07/internetx-meldet-cybervorfall-bei-autodns-7-12-2026/>
  - … 22 more: `python3 tools/plan_sweep.py <run-id> --items borncity`
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, new, lookback 74 h, bridge, rel C]
url https://www.cyberdaily.au/security · feed https://www.cyberdaily.au/security?format=feed&type=rss
probe: new, 10 unseen in-window item(s)
  - 2026-12-09 Woolworths hack: ‘capability of people who want to harm us is increasing’, says Minister for Cyber Security Tony Burke <https://www.cyberdaily.au/security/14557-woolworths-hack-capability-of-people-who-want-to-harm-us-is-increasing-says-minister-for-cyber-security-tony-burke>
  - 2026-12-09 Exclusive: 4Cyte Pathology investigating data breach, hacker claims lab data exposed <https://www.cyberdaily.au/security/14556-exclusive-4cyte-pathology-investigating-data-breach-hacker-claims-lab-data-exposed>
  - 2026-12-09 Woolies deliveries remain on hold, customers offered refunds as website remains down <https://www.cyberdaily.au/security/14555-woolies-deliveries-remain-on-hold-customers-offered-refunds-as-website-remains-down>
  - 2026-12-09 Exclusive: Estia Health, Regis Healthcare investigating data breaches as cyber extortionist lists 8 Aussie healthcare providers <https://www.cyberdaily.au/security/14553-exclusive-estia-health-regis-healthcare-investigating-data-breaches-as-cyber-extortionist-lists-8-aussie-healthcare-providers>
  - 2026-12-09 Op-Ed: Microsoft’s December Patch Tuesday reveals 1,392 vulnerabilities <https://www.cyberdaily.au/security/14552-op-ed-microsoft-s-december-patch-tuesday-reveals-1-392-vulnerabilities>
  - 2026-12-09 Australia Post discloses cyber attack, employee and customer data compromised <https://www.cyberdaily.au/security/14551-australia-post-discloses-cyber-attack-employee-customer-data-compromised>
  - 2026-12-08 Woolworths website taken down following ‘a further cyber security incident’ <https://www.cyberdaily.au/security/14550-woolworths-website-taken-down-following-a-further-cyber-security-incident>
  - 2026-12-08 APRA developing world-first bank cyber stress test <https://www.cyberdaily.au/security/14549-apra-developing-world-first-bank-cyber-stress-test>
  - 2026-12-08 The industry reacts: The NSA’s call for urgent action on post-quantum cryptography <https://www.cyberdaily.au/security/14548-the-industry-reacts-the-nsa-s-call-for-urgent-action-on-post-quantum-cryptography>
  - 2026-12-08 Banks prepare for threat of AI-driven bank run <https://www.cyberdaily.au/security/14547-banks-prepare-for-threat-of-ai-driven-bank-run>
notes …record every fire instead of waiting for rotation (13 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## infostealers-hudson-rock — InfoStealers (Hudson Rock threat research) [standard/candidate, new, lookback 74 h, rss, rel B]
url https://www.infostealers.com/ · feed https://www.infostealers.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-09 Inside the NVIDIA Leak Claims: Exposed AI Hardware Designs & the Infostealer Log Behind <https://www.infostealers.com/article/inside-the-nvidia-leak-claims-exposed-ai-hardware-designs-and-the-infostealer-log-behind/>
  - 2026-12-07 Infostealers Weekly Report: 2026-11-30 – 2026-12-07 <https://www.infostealers.com/report/infostealers-weekly-report-2026-11-30-2026-12-07/>
notes …lymarket/DebugBear script analysis appeared within hours); the direct dated feed https://www.infostealers.com/feed/ returned 8 items in the run. Candidate: promote to active after 3 contributing runs.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 74 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 19 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-09 NemesIIS : la faille pré-authentification d'IIS et ASP.NET déjà exploitée en masse <https://www.lemagit.fr/actualites/366655833/NemesIIS-la-faille-pre-authentification-dIIS-et-ASPNET-deja-exploitee-en-masse>
  - 2026-12-08 Cyberattaques : comment l’agentique affecte la réponse à incident <https://www.lemagit.fr/actualites/366655648/Cyberattaques-comment-lagentique-affecte-la-reponse-a-incident>
  - 2026-12-07 Au Royaume-Uni, certaines organisations n’auront plus le droit de céder aux rançongiciels <https://www.lemagit.fr/dessin/Au-Royaume-Uni-certaines-organisations-nauront-plus-le-droit-de-ceder-aux-rancongiciels>
  - 2026-12-09 Google prépare la disponibilité générale de Gemini agent pour 2027 <https://www.lemagit.fr/actualites/366655781/Google-prepare-la-disponibilite-generale-de-Gemini-agent-pour-2027>
  - 2026-12-09 Microsoft : un patch tuesday de décembre colossal <https://www.lemagit.fr/actualites/366655813/Microsoft-un-patch-tuesday-de-decembre-colossal>
  - 2026-12-09 Pour évaluer les ROI de l’IA, Renault multiplie le coût du token par 10 <https://www.lemagit.fr/actualites/366655812/Pour-evaluer-les-ROI-de-lIA-Renault-multiplie-le-cout-du-token-par-10>
  - … 13 more: `python3 tools/plan_sweep.py <run-id> --items lemagit`
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 74 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 17 unseen in-window item(s) · the 7 with a security word in the title lead, newest first within each group
  - 2026-12-09 Envoyer un PDF avec mot de passe : les règles de la CNIL pour des données sensibles <https://www.dpo-partage.fr/envoyer-pdf-avec-mot-de-passe-donnees-sensibles/>
  - 2026-12-09 Site WordPress piraté : faut-il notifier la CNIL si seuls des noms et des e-mails sont touchés ? <https://www.dpo-partage.fr/site-wordpress-pirate-notifier-cnil-noms-emails/>
  - 2026-12-08 Fuite Avatacar : pourquoi le risque de fraude subsiste sans numéro de carte <https://www.dpo-partage.fr/fuite-avatacar-risque-fraude-sans-numero-carte/>
  - 2026-12-08 Fuite de données récentes : six incidents rendus publics autour du 7 décembre 2026, ce que le DPO doit faire <https://www.dpo-partage.fr/fuites-de-donnees-recentes-7-decembre-2026/>
  - 2026-12-08 Compte ChatGPT piraté : faut-il notifier la CNIL sous 72 heures ? <https://www.dpo-partage.fr/compte-chatgpt-pirate-notifier-cnil/>
  - 2026-12-07 Faille Exchange CVE-2026-145693 : OWA exploitée sans correctif, ce que le DPO vérifie <https://www.dpo-partage.fr/faille-exchange-cve-2026-145693-owa/> [covered? CVE-2026-145693 → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-07 Entraîner une IA avec les données clients : les étapes RGPD après la politique de Free de décembre 2026 <https://www.dpo-partage.fr/entrainer-ia-donnees-clients-rgpd/>
  - 2026-12-09 Muse Meta en France : fonctionnalités de l’agent IA et risques RGPD depuis le 7 décembre 2026 <https://www.dpo-partage.fr/muse-meta-en-france-fonctionnalites-risques-rgpd/>
  - 2026-12-08 Robot d’assistance aux personnes âgées : les questions RGPD à poser avant un essai à domicile en 2027 <https://www.dpo-partage.fr/robot-assistance-personnes-agees-rgpd/>
  - 2026-12-08 Rapport annuel d’activité 2026 du DPO : tutoriel sur le modèle CNIL d’avril 2026 <https://www.dpo-partage.fr/rapport-annuel-activite-dpo-2026/>
  - 2026-12-08 Prolongation du délai de droit d’accès RGPD : conditions, courrier et date limite <https://www.dpo-partage.fr/prolongation-delai-droit-acces-rgpd/>
  - 2026-12-07 Thèse CNIL en SPST : la méthode face à la demande d’un interne <https://www.dpo-partage.fr/these-cnil-spst-interne-donnees-de-sante/>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …t; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, rotation, lookback 74 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/`
probe: baseline — first read of a sitemap without dates: its 150 pages are recorded, and the next fire's probe lists the pages added since
notes …fr' 20` (use gl=CH); item links are Google redirect pages, so resolve the real article with a title-matched WebSearch limited to the outlet's domain. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the topic page's links read as an undated sitemap: after the first read only new links show, every article of the topic being on point.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks.
2026-12-10 00:06Z | Blick | blick.ch | de | Hacker greifen Schweizer Softwareriesen Abacus an
2026-12-09 21:24Z | Watson | watson.ch | fr | L'entreprise informatique suisse Abacus victime d'une cyberattaque → https://www.watson.ch/fr/suisse/economie/663349058-l-entreprise-informatique-suisse-abacus-victime-d-une-cyberattaque
2026-12-09 17:48Z | blue News | bluewin.ch | fr | L'éditeur de logiciels de gestion Abacus victime d'une cyberattaque → https://www.bluewin.ch/fr/infos/economie/l-diteur-de-logiciels-de-gestion-abacus-victime-d-une-cyberattaque-li.3705186
2026-12-09 17:45Z | Blick | blick.ch | fr | Par crainte d'une cyberattaque, le canton de Neuchâtel coupe ses sites
2026-12-09 17:45Z | 20 Minuten | 20min.ch | de | Hackerangriff mit KI auf Schweizer Softwarefirma Abacus: Server vom Netz getrennt → https://www.20min.ch/story/abacus-research-ag-server-vom-netz-ki-cyberattacke-auf-schweizer-softwarefirma-103682405
2026-12-09 17:26Z | BärnerBär | baernerbaer.ch | de | Softwareanbieter Abacus von Cyberangriff betroffen
2026-12-09 17:24Z | Tages-Anzeiger | tagesanzeiger.ch | de | Schweizer Softwareanbieter: Cyberangriff auf Abacus legt Dokumentendienst für Kunden lahm → https://www.tagesanzeiger.ch/abacus-cyberangriff-auf-softwarefirma-in-wittenbach-239587990355
2026-12-09 17:12Z | Watson | watson.ch | de | Softwareanbieter Abacus von Cyberangriff betroffen → https://www.watson.ch/schweiz/digital/444510092-cyberangriff-auf-softwareanbieter-abacus
2026-12-09 17:01Z | St. Galler Tagblatt | tagblatt.ch | de | Cyberangriff auf Abacus: Dienste für Kundinnen und Kunden fallen aus
2026-12-09 17:01Z | Thurgauer Zeitung | thurgauerzeitung.ch | de | Cyberangriff auf Abacus: Dienste für Kundinnen und Kunden fallen aus
2026-12-09 17:01Z | Badener Tagblatt | badenertagblatt.ch | de | Cyberangriff auf Abacus: Dienste für Kundinnen und Kunden fallen aus
2026-12-09 16:51Z | Netzwoche | netzwoche.ch | de | Abacus Research kämpft gegen KI-gestützten Cyberangriff → https://www.netzwoche.ch/news/2026-12-09/abacus-research-kaempft-gegen-ki-gestuetzten-cyberangriff
2026-12-09 13:14Z | Inside IT | inside-it.ch | de | Computerschule Bern erleidet Ransomware-Angriff → https://www.inside-it.ch/computerschule-bern-erleidet-ransomware-angriff-20261209
2026-12-09 12:58Z | Watson | watson.ch | fr | Des pirates volent des données aux clients d'Infomaniak (not among the 650 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first) [covered? infomaniak → 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily]
2026-12-09 10:44Z | Nau | nau.ch | de | Australien: Krisensitzung nach Cyberangriff auf Supermärkte → https://www.nau.ch/news/ausland/australien-krisensitzung-nach-cyberangriff-auf-supermarkte-67213010
2026-12-09 09:48Z | Watson | watson.ch | de | Cyberangriff auf Infomaniak – Hacker erbeuten Datenbank-Backups → https://www.watson.ch/digital/datenschutz/158942868-hacker-erbeuten-datenbank-backups-von-infomaniak-kunden [covered? infomaniak → 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily]
2026-12-09 08:08Z | Watson | watson.ch | fr | L'Australie organise une réunion de crise après le piratage de supermarchés → https://www.watson.ch/fr/international/australie/355367468-australie-reunion-de-crise-apres-le-piratage-de-supermarches
2026-12-09 07:24Z | Watson | watson.ch | de | Australien: Krisensitzung nach Cyberangriff auf Woolworths-Supermärkte → https://www.watson.ch/digital/international/821713765-australien-krisensitzung-nach-cyberangriff-auf-woolworths-supermaerkte
2026-12-09 07:12Z | Swiss IT Magazine | itmagazine.ch | de | Cyberangriff auf Backup-Server von Infomaniak [covered? infomaniak → 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily]
2026-12-09 04:40Z | Watson | watson.ch | fr | Un «grand piratage» mondial fait des ravages en Suisse (not among the 650 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-08 18:53Z | 24 Heures | 24heures.ch | fr | Infomaniak a été piraté par IA et vos données sont peut-être exposées (not among the 178 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first) [covered? infomaniak → 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily]
2026-12-08 17:24Z | 24 Heures | 24heures.ch | fr | Si même Nestlé peut être piratée, que peuvent faire les PME face aux hackers ? → https://www.24heures.ch/nestle-ce-que-revele-la-cyberattaque-sur-les-failles-des-pme-133692886259
2026-12-08 17:19Z | Le Temps | letemps.ch | fr | «L’attaque a l’air très crédible»: Nestlé face au spectre d’un piratage informatique massif → https://www.letemps.ch/cyber/cybersecurite/l-attaque-a-l-air-tres-credible-nestle-face-au-spectre-d-un-piratage-informatique-massif
2026-12-08 16:52Z | Finanzen.ch | finanzen.ch | de | Nestlé-Aktie tiefer: Unternehmen untersucht mutmasslichen Cyberangriff → https://www.finanzen.ch/nachrichten/aktien/nestle-aktie-tiefer-unternehmen-untersucht-mutmasslichen-cyberangriff-1036831546
2026-12-08 14:44Z | Inside IT | inside-it.ch | de | Ransomware-Bande bekennt sich zu Angriff auf Zürcher Privatbank → https://www.inside-it.ch/ransomware-bande-bekennt-sich-zu-angriff-auf-zuercher-privatbank-20261208
2026-12-08 13:37Z | HZ Insurance | hzinsurance.ch | de | KI-Angriffe könnten Firmen zur IT-Abschaltung bewegen
2026-12-08 12:38Z | www.mobilityblog.ch | mobilityblog.ch | de | Datenleck bei den tpg: Kundendaten für Phishing missbraucht
2026-12-08 12:36Z | Inside IT | inside-it.ch | de | Cyberangriff auf Infomaniak → https://www.inside-it.ch/infomaniak-meldet-datendiebstahl-20261208 [covered? infomaniak → 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily]
2026-12-08 11:14Z | Inside IT | inside-it.ch | de | Hacker erpressen Nestlé → https://www.inside-it.ch/hacker-erpressen-nestle-20261208
2026-12-08 10:45Z | IT-Markt | it-markt.ch | de | Phisher erlangen Zugriff auf Helsana Konten
2026-12-08 09:54Z | HZ Insurance | hzinsurance.ch | de | Munich Re und Ergo fahren Dienste nach Cyberangriffen hoch → https://www.hzinsurance.ch/insurance-news/munich-re-prueft-nach-cyberangriff-moeglichen-datenabfluss/l0cpt4c
2026-12-08 09:11Z | finanzen.ch | finanzen.ch | de | Nestlé-Aktie unter Druck: Unternehmen untersucht mutmasslichen Cyberangriff → https://www.finanzen.ch/nachrichten/aktien/nestle-aktie-tiefer-unternehmen-untersucht-mutmasslichen-cyberangriff-1036831546
2026-12-08 08:54Z | Corriere del Ticino | cdt.ch | it | Attacco hacker a un sistema pagamento del Dipartimento di Stato
2026-12-08 08:19Z | Le Temps | letemps.ch | de | Nestlé untersucht möglichen Cyberangriff: Hacker fordern 80 Millionen Dollar Lösegeld (not among the 367 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-08 07:29Z | foodaktuell.ch | foodaktuell.ch | de | Nestlé untersucht eine Cyberattacke
2026-12-08 07:12Z | Swiss IT Magazine | itmagazine.ch | de | G.Skill verteilt nach Hackerangriff unwissentlich Schadsoftware über Website
2026-12-08 07:00Z | DCOD Cybersécurité | dcod.ch | fr | Cyberattaques : 12 piratages d’ampleur du 8 décembre 2026 (dont Gouvernement du Canada)
2026-12-08 02:06Z | Bremgarter Bezirksanzeiger | bremgarterbezirksanzeiger.ch | de | Cyberangriff auf die Kirchgemeinde
2026-12-07 21:57Z | Watson | watson.ch | de | 80 Millionen Dollar gefordert: Nestlé untersucht möglichen Cyberangriff → https://www.watson.ch/wirtschaft/schweiz/806686628-80-millionen-dollar-gefordert-nestle-untersucht-moeglichen-cyberangriff
2026-12-07 20:41Z | zentralplus | zentralplus.ch | de | Mutmasslicher Cyberangriff auf Nestlé
2026-12-07 20:21Z | rts.ch | rts.ch | fr | Possible cyberattaque chez Nestlé : 80 millions réclamés
2026-12-07 20:10Z | SRF | srf.ch | de | Nestlé untersucht möglichen Cyberangriff
2026-12-07 19:50Z | Ticinonews | ticinonews.ch | it | Nestlé possibile vittima di un attacco informatico
2026-12-07 19:35Z | Nau | nau.ch | de | Nestlé untersucht möglichen Cyberangriff → https://www.nau.ch/news/schweiz/nestle-untersucht-moglichen-cyberangriff-67212483
2026-12-07 19:34Z | 20 Minuten | 20min.ch | de | Hacker wollen 360'000 Nestlé-Dateien stehlen und fordern 80 Millionen Dollar Lösegeld (not among the 361 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
errors: de Hackerangriff=RuntimeError: news-search unreadable for every language: {'de': 'upstream HTTP 503 for https://news.google.com/rss/search?q=Hackerangriff+when:4d&hl=de&gl=CH&ce; de Cyberattacke=RuntimeError: news-search unreadable for every language: {'de': 'upstream HTTP 503 for https://news.google.com/rss/search?q=Cyberattacke+when:4d&hl=de&gl=CH&cei; fr rançongiciel=RuntimeError: news-search unreadable for every language: {'fr': 'upstream HTTP 503 for https://news.google.com/rss/search?q=ran%C3%A7ongiciel+when:4d&hl=fr&gl=C

# Victim channels behind covered incidents — 2 changed of 13 watched (0 seeded, 0 unreadable, 9 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://infomaniakstatus.com/fr/l1jPWM4PEW
entries 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily · +14/−1 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + Notre analyse confirme que le téléchargement s'est limité à un seul serveur de sauvegarde. La faille préexistait à l'attaque. Comme de nombreuses vulnérabilités découvertes ces derniers mois chez des acteurs du numérique
  + Terminé
  + L'évènement est terminé. Nous vous remercions de votre patience et nous nous excusons pour le dérangement occasionné
  + Cet incident est clos. Il a concerné quelques centaines de comptes clients. Les sites hébergés n'ont été interrompus à aucun moment.
  + Pour les bases de données concernées, nous recommandons de :
  + - remplacer les clés et identifiants stockés dans les bases, comme les clés d'API, les jetons de services tiers et les comptes administrateurs des CMS ;
  + - inviter les utilisateurs des sites à changer leur mot de passe si la base contient des comptes ;
  + - surveiller toute activité inhabituelle, comme des connexions administrateur, des commandes ou des modifications de contenu ;
  + … 6 more added lines (read the cached page)

## https://kudelskisecurity.com/research/the-rise-of-offensive-ai-frameworks-when-business-logic-becomes-the-attack-surface
entries 2026-11-28/kudelski-offensive-ai-identity-lifecycle-insurer · +1/−1 lines since 2026-12-06T1406Z-audit (2026-12-06)
  + title: Advisory - Microsoft Exchange Server Critical XSS Zero-Day via OWA.md

Re-rendered (re-seeded, not compared): https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20 (2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix); https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04 (2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix)

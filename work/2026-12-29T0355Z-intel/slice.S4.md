# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Which outages without an attacker clear PD-11(c) as your definition states it? Return who rules out an attack and as of when, the start and end, and what the public could not use. Suppliers of the attack surface (the definition's § Attack surface duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, attack surface) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, with the neighbour public-sector list the planner runs beside it, then `news-search` for a named lead, `--country` for a neighbour story that list lacks, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 16 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bitdefender-threat-debrief — Bitdefender Business Insights (Threat Debrief) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bitdefender.com/en-us/blog/businessinsights/ · feed https://www.bitdefender.com/nuxt/api/en-us/rss/businessinsights/
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Halo2Shell: A New Threat to the Managed Service Supply Chain <https://www.bitdefender.com/en-us/blog/businessinsights/halo2shell-managed-service-supply-chain-threat>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 8 unseen in-window item(s)
  - 2026-12-28 Japan suspends some online services after My Number Portal breach <https://www.bleepingcomputer.com/news/security/japan-suspends-some-online-services-after-my-number-portal-breach/>
  - 2026-12-28 Blackboard confirms security breach behind global LMS outage <https://www.bleepingcomputer.com/news/security/blackboard-confirms-security-breach-behind-global-lms-outage/> [covered? blackboard → 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer (publisher not cited, dated after its last update)]
  - 2026-12-28 HaloPSA urges self-hosted users to go offline amid zero-day attacks <https://www.bleepingcomputer.com/news/security/halopsa-urges-self-hosted-users-to-go-offline-amid-zero-day-attacks/> [covered? halopsa → 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated (publisher not cited, dated after its last update)]
  - 2026-12-28 Mistral AI discloses breach, asks users to rotate credentials <https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/>
  - 2026-12-28 Anthropic removes Claude app system scanner after privacy backlash <https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/>
  - 2026-12-28 Microsoft to disable Exchange Online basic auth by default in January <https://www.bleepingcomputer.com/news/microsoft/microsoft-will-disable-exchange-online-basic-auth-in-january/>
  - 2026-12-28 Microsoft Teams now lets admins block custom file extensions <https://www.bleepingcomputer.com/news/microsoft/microsoft-teams-now-lets-admins-block-custom-file-extensions/> [covered? microsoft teams → 2026-12-16/bacs-week-50-two-ceo-fraud-attempts-through-microsoft-teams (publisher not cited, dated after its last update)]
  - 2026-12-28 Academic publishing giant Springer Nature hit by cyberattack <https://www.bleepingcomputer.com/news/security/academic-publishing-giant-springer-nature-hit-by-cyberattack/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 2 unseen in-window item(s)
  - 2026-12-28 Matrix experiments with fully metadata-private messaging <https://cyberinsider.com/matrix-tachyon-messaging-metadata-privacy/>
  - 2026-12-28 Anthropic caught fingerprinting Claude Desktop users’ computers <https://cyberinsider.com/anthropic-claude-desktop-device-fingerprinting/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 National Anti-Corruption Bureau of Ukraine reported a data breach involving detectives and threats against their families <https://databreaches.net/2026/12/28/national-anti-corruption-bureau-of-ukraine-reported-a-data-breach-involving-detectives-and-threats-against-their-families/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 17 unseen in-window item(s)
  - 2026-12-29 Simulassur (Groupe Magnolia) <https://frenchbreaches.com/alertes/simulassur-cyberattaque-fuite-donnees-iban-pret-immobilier-my7w3eduvdu6mozyahj>
  - 2026-12-28 Vision Intérim <https://frenchbreaches.com/alertes/vision-interim-piratage-fuite-donnees-interimaires-my7uzqsy2dmvehom6wl>
  - 2026-12-28 Cadastre (DGFiP) <https://frenchbreaches.com/alertes/dgfip-cyberattaque-cadastre-gouv-fr-vol-donnees-my7phxa07irze1ohmj8>
  - 2026-12-28 Magnolia <https://frenchbreaches.com/alertes/magnolia-cyberattaque-fuite-donnees-iban-credit-immobilier-my7ooh49xe9mhcugvme>
  - 2026-12-28 Campus France <https://frenchbreaches.com/alertes/campus-france-alumni-cyberattaque-fuite-donnees-my7oghi2xfkkncps79>
  - 2026-12-28 Les Orres (via e-Liberty) <https://frenchbreaches.com/alertes/les-orres-cyberattaque-fuite-donnees-forfaits-ski-e-liberty-my7l64p1hw7cxrfk7bd>
  - 2026-12-28 XEFI Grand Lyon <https://frenchbreaches.com/alertes/xefi-cyberattaque-piratage-prestataire-informatique-my7il4anff37wcoas5>
  - 2026-12-28 La ville de Lausanne <https://frenchbreaches.com/alertes/lausanne-cyberattaque-piratage-services-municipaux-my7iec0x2pi3bsknn7r>
  - 2026-12-28 Lojii (Neoteem) <https://frenchbreaches.com/alertes/lojii-neoteem-cyberattaque-syndic-immobilier-fuite-donnees-my7ht19hvbkhj1i2fq>
  - 2026-12-28 Alstom (via Basware) <https://frenchbreaches.com/alertes/alstom-cyberattaque-basware-fuite-donnees-bancaires-fournisseurs-my7gjlvnb4u54usb56>
  - 2026-12-28 GEODIS - Groupe SNCF (via Basware) <https://frenchbreaches.com/alertes/geodis-sncf-cyberattaque-basware-fuite-donnees-bancaires-my7gcyqibqcxkagmsvj>
  - 2026-12-28 Le Temps <https://frenchbreaches.com/alertes/le-temps-cyberattaque-fuite-donnees-abonnes-my7baq9can7bhthwrf>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 「ARTEX」による攻撃を受けた米Orlando Healthのシステム停止についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/28/145622>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-28T13:35Z: read the listing for what the source published between the lookback start and then
  - 2026-12-29 Neoteem : des adresses de comptes extranet du logiciel Lojii extraites <https://fuitesinfos.fr/article/2026-12-28-neoteem>
  - 2026-12-29 Le Temps : cyberattaque touchant les données d'environ 30 000 abonnés <https://fuitesinfos.fr/article/2026-12-28-le-temps>
  - 2026-12-29 Magnolia.fr : cyberattaque sur les documents signés par ses clients <https://fuitesinfos.fr/article/2026-12-28-magnolia-fr>
  - 2026-12-29 Campus France : fuite de données des membres de France Alumni <https://fuitesinfos.fr/article/2026-12-28-campus-france>
  - 2026-12-29 Vision Intérim : fuite revendiquée visant des dossiers de candidats <https://fuitesinfos.fr/article/2026-12-28-vision-interim>
  - 2026-12-29 Simulassur : fuite de données visant des documents signés par ses clients <https://fuitesinfos.fr/article/2026-12-28-simulassur>
  - 2026-12-28 Cadastre.gouv.fr : fuite de données touchant comptes et propriétaires de biens <https://fuitesinfos.fr/article/2026-12-28-cadastre-gouv-fr>
  - 2026-12-28 Hôtel Gustave à Paris : fuite de données de clients chez un prestataire <https://fuitesinfos.fr/article/2026-12-27-hotel-gustave>
  - 2026-12-28 La Déferlante : fuite de données d'abonnés chez un prestataire <https://fuitesinfos.fr/article/2026-12-28-la-deferlante>
  - 2026-12-28 Hôtel Pashmina, Val Thorens : fuite de données de ses clients <https://fuitesinfos.fr/article/2026-12-27-hotel-pashmina>
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 11 unseen in-window item(s)
  - 2026-12-28 ☕️ Nouvelle fuite de données à Bercy, cette fois au service de consultation du plan cadastral <https://next.ink/brief-article/nouvelle-fuite-de-donnees-a-bercy-cette-fois-au-service-de-consultation-du-plan-cadastral/>
  - 2026-12-28 Anthropic collectait des données de configuration de certains ordinateurs via Claude <https://next.ink/275768/anthropic-collectait-des-donnees-de-configuration-de-certains-ordinateurs-via-claude/>
  - 2026-12-28 ☕️ Un remaster pour le fond d’écran de Windows XP, sans IA ni réunion interminable <https://next.ink/brief-article/un-remaster-pour-le-fond-decran-de-windows-xp-sans-ia-ni-reunion-interminable/>
  - 2026-12-28 Chez Meta, une réponse de l’IA vaut mieux qu’une « chiée de liens » <https://next.ink/275800/chez-meta-une-reponse-de-lia-vaut-mieux-quune-chiee-de-liens/>
  - 2026-12-28 Des fabricants de consoles rétro épinglés pour leur recours à des puces mémoire Flash usagées <https://next.ink/275753/des-fabricants-de-consoles-retro-epingles-pour-leur-recours-a-des-puces-memoire-flash-usagees/>
  - 2026-12-28 L’éditeur scientifique Springer Nature inaccessible depuis 4 jours après un incident cyber <https://next.ink/275699/lediteur-scientifique-springer-nature-inaccessible-depuis-4-jours-apres-un-incident-cyber/>
  - 2026-12-28 ☕️ Le code source de Windows 3.1, truffé de blagues de dev’ de 1992, a fuité sur archive.org <https://next.ink/brief-article/le-code-source-de-windows-3-1-truffe-de-blagues-de-dev-de-1992-a-fuite-sur-archive-org/>
  - 2026-12-28 Amendes.gouv.fr toujours suspendu, quatre jours après une suspicion d’attaque <https://next.ink/275689/amendes-gouv-fr-toujours-suspendu-quatre-jours-apres-une-suspicion-dattaque/>
  - 2026-12-28 ☕️ Mistral AI a été brièvement piraté : des sandboxes Vibe touchées <https://next.ink/brief-article/mistral-ai-a-ete-brievement-pirate-des-sandboxes-vibe-touchees/>
  - 2026-12-28 Starshield : SpaceX reconnaît avoir imposé des restrictions à l’armée ukrainienne <https://next.ink/275663/starshield-spacex-reconnait-avoir-impose-des-restrictions-a-larmee-ukrainienne/>
  - 2026-12-28 MATCH Act : Donald Trump dit non à une loi qu’il va laisser passer <https://next.ink/275665/match-act-donald-trump-dit-non-a-une-loi-quil-va-laisser-passer/>
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 5 unseen in-window item(s)
  - 2026-12-29 Cybervorfall bei HornetSecurity <https://borncity.com/blog/2026/12/29/cybervorfall-bei-hornetsecurity/>
  - 2026-12-29 Microsofts Chef Satya Nadella zweifelt: Wird KI die Menschen wirklich besser stellen? <https://borncity.com/blog/2026/12/29/microsofts-chef-satya-nadella-zweifelt-wird-ki-die-menschen-wirklich-besser-stellen/>
  - 2026-12-28 DomainFactory migriert wieder Mails <https://borncity.com/blog/2026/12/29/domainfactory-migriert-wieder-mails/>
  - 2026-12-28 EUDI-Wallet-Umsetzung d-you-App ein Desaster? <https://borncity.com/blog/2026/12/28/eudi-wallet-umsetzung-d-you-app-ein-desaster/>
  - 2026-12-28 Schwere Sicherheitslücke in HaloPSA/ITSM 2.250.112 <https://borncity.com/blog/2026/12/28/schwere-sicherheitsluecke-in-halopsa-itsm/> [covered? halopsa → 2026-12-28/halopsa-halo2shell-public-exploit-chain-for-unauthenticated (publisher not cited, dated after its last update)]
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## infostealers-hudson-rock — InfoStealers (Hudson Rock threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.infostealers.com/ · feed https://www.infostealers.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-28 Infostealers Weekly Report: 2026-12-21 – 2026-12-28 <https://www.infostealers.com/report/infostealers-weekly-report-2026-12-21-2026-12-28/>
notes …lymarket/DebugBear script analysis appeared within hours); the direct dated feed https://www.infostealers.com/feed/ returned 8 items in the run. Candidate: promote to active after 3 contributing runs.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 11 unseen in-window item(s)
  - 2026-12-28 Cuba: les États-Unis frappent l’île <https://www.tdg.ch/cuba-les-etats-unis-frappent-lile-dans-un-nouveau-dessin-993756515260>
  - 2026-12-28 Cap-Vert: trois îles authentiques loin du tourisme de masse <https://www.tdg.ch/cap-vert-trois-iles-authentiques-loin-du-tourisme-de-masse-677885550761>
  - 2026-12-28 Chopard: un ex-employé accusé d’avoir volé 250 pièces en treize ans <https://www.tdg.ch/chopard-un-ex-employe-accuse-davoir-vole-250-pieces-en-treize-ans-123197705233>
  - … 8 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-28 2026, l'année des véritables débuts de l'inférence locale <https://www.lemagit.fr/tribune/2026-lannee-des-veritables-debuts-de-linference-locale>
  - 2026-12-28 SecNumCloud : France 2030 met 75 million€ pour développer les services d’IA « de confiance » <https://www.lemagit.fr/actualites/366656165/SecNumCloud-France-2030-met-75-millions-pour-developper-les-services-dIA>
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 44 unseen in-window item(s) · the 23 with a security word in the title lead, newest first within each group
  - 2026-12-28 Fuite de données Fronius revendiquée par Wasp : ce que vérifient les entreprises clientes avant le 11 janvier 2027 <https://www.dpo-partage.fr/fuite-donnees-fronius-revendiquee/>
  - 2026-12-28 Fuite de données Lojii (Neoteem) : adresses e-mail dérobées, ce que vérifient les syndics <https://www.dpo-partage.fr/fuite-donnees-lojii-neoteem-syndics-gestion-locative/>
  - 2026-12-28 Cyberattaque Alstom sur la plateforme Inspire : données de fournisseurs potentiellement exposées <https://www.dpo-partage.fr/cyberattaque-alstom-inspire-donnees-fournisseurs-potentiellement-exposees-que-faire/>
  - 2026-12-28 Cyberattaque GEODIS via Basware : données de partenaires et sous-traitants potentiellement exposées <https://www.dpo-partage.fr/cyberattaque-geodis-basware-donnees-partenaires-que-faire/>
  - 2026-12-28 Baromètre DPO santé et médico-social 2026 : 10 744 désignations, 764 incidents cyber et 5,5 millions d’euros d’amendes CNIL <https://www.dpo-partage.fr/barometre-dpo-sante-medico-social-2026/>
  - 2026-12-28 Fuite de données Hôtel Gustave à Paris : des données de clients exposées via un prestataire <https://www.dpo-partage.fr/fuite-donnees-hotel-gustave-paris-prestataire-decembre-2026/>
  - 2026-12-28 Alertes CERT-FR SPST : huit failles critiques et la note sur les agents d’IA de décembre 2026 <https://www.dpo-partage.fr/veille-spst-alertes-cert-fr-decembre-2026-agents-ia-dsi/>
  - 2026-12-28 Fuite de données du Mouvement Réformateur : plus de 100 000 personnes concernées, ce que vérifient les organisations liées au parti <https://www.dpo-partage.fr/fuite-donnees-mouvement-reformateur-belgique-decembre-2026-2/>
  - 2026-12-28 Fuite de données du Mouvement Réformateur : plus de 100 000 personnes concernées, ce que vérifient les organisations liées au parti <https://www.dpo-partage.fr/fuite-donnees-mouvement-reformateur-belgique-decembre-2026/>
  - 2026-12-28 Fuite de données Union Sportive de Sartrouville via MonClub : ce que doivent vérifier les clubs sportifs clients <https://www.dpo-partage.fr/fuite-donnees-union-sportive-sartrouville-monclub-decembre-2026/>
  - 2026-12-28 Fuite de données La Déferlante via OPPER : le vol des données d’abonnés confirmé, ce que vérifient les éditeurs <https://www.dpo-partage.fr/fuite-donnees-la-deferlante-opper-abonnes-decembre-2026-2/>
  - 2026-12-28 Fuite de données La Déferlante via OPPER : le vol des données d’abonnés confirmé, ce que vérifient les éditeurs <https://www.dpo-partage.fr/fuite-donnees-la-deferlante-opper-abonnes-decembre-2026/>
  - … 32 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …t; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## linformatique-org — Linformatique.org [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.linformatique.org · feed https://www.linformatique.org/feed/
probe: new, 80 unseen in-window item(s) · the feed reaches back only to 2026-12-28T06:18Z: read the listing for what the source published between the lookback start and then · the 7 with a security word in the title lead, newest first within each group
  - 2026-12-28 Une cyberattaque paralyse le site et les Velobox à Lausanne <https://www.linformatique.org/lausanne-cyberattaque-lausanne-ch-velobox-groupe-wasp/>
  - 2026-12-28 Protéger sa boîte mail des fuites grâce aux alias jetables <https://www.linformatique.org/alias-email-identites-jetables-fuites-donnees/>
  - 2026-12-28 Le quotidien suisse Le Temps touché par une cyberattaque <https://www.linformatique.org/le-temps-cyberattaque-suisse-donnees-abonnes-phishing-decembre-2026/>
  - 2026-12-28 Qui rembourse un compte bancaire vidé après une cyberattaque <https://www.linformatique.org/cyberattaque-bancaire-compte-vide-remboursement-sadc-france/>
  - 2026-12-28 Swisscom alerte sur une explosion des cyberattaques par IA <https://www.linformatique.org/swisscom-christoph-aeschlimann-explosion-cyberattaques-ia-ofcs/>
  - 2026-12-28 Lier qBittorrent à un VPN et bloquer toute fuite IP en P2P <https://www.linformatique.org/lier-qbittorrent-vpn-bloquer-fuite-ip-p2p/>
  - 2026-12-28 Une faille de Vim exécute des commandes à l’ouverture d’un fichier <https://www.linformatique.org/vim-faille-modeline-execution-commandes-correctif/>
  - 2026-12-28 BleachBit 6.0 face à CCleaner et PC Manager pour nettoyer Windows 11 <https://www.linformatique.org/comparer-bleachbit-6-ccleaner-pc-manager-windows-11/>
  - 2026-12-28 L’astuce anti-Muse sur WhatsApp risque de bloquer votre compte <https://www.linformatique.org/whatsapp-yeti-muse-meta-astuce-age-compte-desactive/>
  - 2026-12-28 Google durcit le sideloading Android avec 24 h d’attente <https://www.linformatique.org/google-android-developer-verification-sideloading-24-heures-f-droid/>
  - … 70 more: `python3 tools/plan_sweep.py <run-id> --items linformatique-org`
notes …re services, quoting the victims' own notices. Reads through its RSS feed (WordPress, dated items); article pages read with extract. A relay, so leads only: corroborate from the victim notice or A/B journalism. Promote to active after 3 contributing runs. | 2026-12-24 2026-12-24T0355Z-intel: content verdict flagged no security vocabulary because the feed is general IT news; scoped as general-news.

## hn-incident-notices — Hacker News incident titles (hnrss.org) [standard/candidate, new, lookback 26 h, rss, rel D]
url https://news.ycombinator.com/newest · feed https://hnrss.org/newest?q=%22security+incident%22+OR+breach+OR+hacked+OR+compromised+OR+backdoor&points=20&search_attrs=title&count=30
probe: new, 4 unseen in-window item(s)
  - 2026-12-28 Mistral AI discloses breach, asks users to rotate credentials <https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/>
  - 2026-12-28 Major breach of Ansible's official registry <https://lava.security/blog/ansible-galaxy-compromise>
  - 2026-12-28 Backdoor in Debian Linux <https://www.schneier.com/blog/archives/2026/12/backdoor-in-debian-linux.html> [covered? debian → 2026-12-25/cve-2026-159651-backdoor-in-debian-anacron-since-december (publisher not cited, dated after its last update)]
  - 2026-12-28 University of Arizona Systems Down After Cybersecurity Incident <https://it.arizona.edu/incident>
notes … own incident notices within the hour or two (ZeroTier 2026-12-25T02:49Z, 66 minutes before the fire that missed it, anacron 2026-12-24T19:48Z). About one matching title a day, many of them off topic.

## bluewin-ch-schweiz — blue News (bluewin.ch), Schweiz section, Keystone-SDA wire text [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.bluewin.ch/de/news/schweiz/
notes …e section page is a navigation shell and the host serves no RSS (the usual feed paths answer 404), so discovery is through `news-search --country CH --resolve`. Wire text, so reliability B (agency copy of first-hand statements). | 2026-12-21 (2026-12-21T0355Z-intel): promoted candidate to active, cited by published entries from 5 distinct runs (latest 2026-12-18T0355Z-intel; sources.promotion_due)

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour story the neighbour public-sector list below lacks (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
33 article(s) an earlier fire's agents already saw are left out.
2026-12-29 02:36Z | 24 Heures | 24heures.ch | fr | Cyberattaque chez Datasport, les données d’un million de sportifs volées → https://www.24heures.ch/datasport-plus-dun-million-de-donnees-volees-lors-dune-cyberattaque-179725804681
2026-12-28 23:26Z | La Liberté | laliberte.ch | fr | Cybersécurité. Plus d'un million de données dérobées chez Datasport → https://www.laliberte.ch/articles/plus-dun-million-de-donnees-derobees-chez-datasport-1515008
2026-12-28 23:18Z | La Télé | latele.ch | fr | Cyberattaque chez Datasport : plus d’un million de profils volés → https://latele.ch/articles/plus-d-un-million-de-donnees-derobees-chez-datasport
2026-12-28 20:42Z | Blick | blick.ch | de | Wirtschaftschefs warnen vor Welle von Cyberangriffen (not among the 362 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-28 18:00Z | Blick | blick.ch | fr | Le site de la Ville de Lausanne inaccessible → https://www.blick.ch/fr/suisse/romande/le-site-de-la-ville-de-lausanne-inaccessible/tnvh8fj
2026-12-28 16:49Z | Le Temps | letemps.ch | de | Auch die Stadt Lausanne wird Ziel eines Cyberangriffs → https://www.letemps.ch/de/cyber/cybersicherheit/auch-die-stadt-lausanne-wird-ziel-eines-cyberangriffs
2026-12-28 16:17Z | Blick | blick.ch | fr | «Le Temps» victime d'une cyberattaque sur son site (not among the 362 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-28 16:02Z | rts.ch | rts.ch | fr | Lausanne et Le Temps visés par une cyberattaque
2026-12-28 15:26Z | Ticinonews | ticinonews.ch | it | Attacco hacker contro la Città Losanna: «Conseguenze non ancora chiare»
2026-12-28 15:25Z | Watson | watson.ch | fr | Des pirates informatiques s’en prennent au Temps → https://www.watson.ch/fr/suisse/medias/167593864-des-pirates-informatiques-s-en-prennent-au-temps
2026-12-28 15:25Z | Corriere del Ticino | cdt.ch | it | Attacco hacker contro la Città Losanna: «Conseguenze non ancora chiare»
2026-12-28 15:16Z | Ticinonline | tio.ch | it | Gli hacker se la prendono anche con Losanna → https://www.tio.ch/svizzera/cronaca/1970733/attacco-losanna-misure-servizi-citta
2026-12-28 15:10Z | Le Nouvelliste | lenouvelliste.ch | fr | La Ville de Lausanne visée par une attaque informatique → https://www.lenouvelliste.ch/suisse/la-ville-de-lausanne-visee-par-une-attaque-informatique-1527039
2026-12-28 15:05Z | Ticinonews | ticinonews.ch | it | Il quotidiano «Le Temps» vittima di un attacco informatico
2026-12-28 15:03Z | Le Matin | lematin.ch | fr | Lausanne: une cyberattaque paralyse le site et les consignes Velobox → https://www.lematin.ch/story/cyberattque-des-pirates-disent-detenir-des-donnees-de-la-ville-de-lausanne-103692989
2026-12-28 14:59Z | Corriere del Ticino | cdt.ch | it | Il quotidiano «Le Temps» vittima di un attacco informatico
2026-12-28 14:37Z | Watson | watson.ch | de | Cyberangriffe auf die Schweiz: Stadt Lausanne betroffen → https://www.watson.ch/wirtschaft/schweiz/984206371-cyberangriffe-auf-die-schweiz-stadt-lausanne-betroffen
2026-12-28 14:23Z | Radio LFM | lfm.ch | fr | La Ville de Lausanne visée par une attaque informatique → https://www.lfm.ch/actualite/suisse/romandie/vaud/lausanne/la-ville-de-lausanne-visee-par-une-attaque-informatique/
2026-12-28 14:22Z | blue News | bluewin.ch | fr | La Ville de Lausanne visée par une attaque informatique → https://www.bluewin.ch/fr/infos/suisse/la-ville-de-lausanne-vis-e-par-une-attaque-informatique-li.3730987
2026-12-28 14:22Z | blue News | bluewin.ch | fr | Des pirates frappent le site du Temps: des noms, prénoms et adresses e-mails ont été dérobés → https://www.bluewin.ch/fr/infos/suisse/le-temps-victime-d-une-cyberattaque-dimanche-sur-son-site-li.3730811
2026-12-28 14:20Z | SWI swissinfo.ch | swissinfo.ch | fr | La Ville de Lausanne visée par une attaque informatique → https://www.swissinfo.ch/fre/la-ville-de-lausanne-vis%c3%a9e-par-une-attaque-informatique/92606354
2026-12-28 14:20Z | La Liberté | laliberte.ch | fr | Cybercriminalité. La Ville de Lausanne visée par une attaque informatique → https://www.laliberte.ch/articles/la-ville-de-lausanne-visee-par-une-attaque-informatique-1514751
2026-12-28 14:20Z | bluewin.ch | bluewin.ch | fr | La Ville de Lausanne en état d’alerte après une cyberattaque → https://www.bluewin.ch/fr/infos/suisse/la-ville-de-lausanne-vis-e-par-une-attaque-informatique-li.3730987
2026-12-28 14:06Z | 24 Heures | 24heures.ch | fr | À Lausanne, une attaque informatique bloque le site communal et les Vélobox (not among the 101 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-28 13:56Z | Watson | watson.ch | fr | Des hackers piratent et menacent Lausanne: cellule de crise déployée (not among the 241 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-28 12:11Z | Aargauer Zeitung | aargauerzeitung.ch | de | Cyberangriff trifft das Elektrizitätswerk Berikon: Kundendaten entwendet
2026-12-28 11:44Z | Le Temps | letemps.ch | de | Auch «Le Temps» wurde Opfer eines Cyberangriffs → https://www.letemps.ch/de/cyber/cybersicherheit/auch-le-temps-wurde-opfer-eines-cyberangriffs
2026-12-28 11:38Z | 20 Minuten | 20min.ch | fr | Le site de la Ville de Lausanne est inaccessible, une cyberattaque est suspectée → https://www.20min.ch/fr/story/cyberattaque-le-site-de-la-ville-de-lausanne-est-inaccessible-103692762
2026-12-28 09:31Z | foodaktuell.ch | foodaktuell.ch | de | Cyberangriff: Milchdatenbank im Visier
2026-12-28 08:54Z | finanzen.ch | finanzen.ch | de | Springer Nature fährt Systeme nach möglichem Cyberangriff herunter → https://www.finanzen.ch/nachrichten/konjunktur/springer-nature-fahrt-systeme-nach-moeglichem-cyberangriff-herunter-1036853824
2026-12-28 07:06Z | Ticinonews | ticinonews.ch | it | Ciberattacchi contro Swisscom, il Ceo: «Non ne vediamo la fine»
2026-12-28 06:55Z | Ticinonline | tio.ch | it | Swisscom sotto attacco hacker. «E non ne vediamo la fine» → https://www.tio.ch/svizzera/economia/1970626/swisscom-aeschlimann-ceo-ia-hacker-vediamo
2026-12-28 06:40Z | Le Nouvelliste | lenouvelliste.ch | fr | Cybercriminalité: Swisscom fait face à une explosion de cyberattaques → https://www.lenouvelliste.ch/suisse/cybercriminalite-swisscom-fait-face-a-une-explosion-de-cyberattaques-1526976
2026-12-28 05:56Z | Radio Central | radiocentral.ch | de | IT der Stadt Lausanne Opfer eines Cyberangriffs → https://radiocentral.ch/news/schweiz/it-der-stadt-lausanne-opfer-eines-cyberangriffs-166359606
2026-12-28 04:30Z | Le Temps | letemps.ch | fr | Christoph Aeschlimann, directeur de Swisscom: «Nous faisons face à une explosion des cyberattaques, et nous n’en voyons pas la fin → https://www.letemps.ch/cyber/cybersecurite/christoph-aeschlimann-directeur-de-swisscom-nous-faisons-face-a-une-explosion-des-cyberattaques-et-nous-n-en-voyons-pas-la-fin
2026-12-28 04:11Z | Rhône FM | rhonefm.ch | fr | Swisscom fait face à une explosion de cyberattaques
2026-12-29 00:55Z | 재경일보 | news.jkn.co.kr | fr | Lancement d'Atera pour contrer le piratage par IA : S2W table sur sa croissance → https://news.jkn.co.kr/editions/french/post/1205889
2026-12-29 00:50Z | Vietnam.vn | vietnam.vn | it | Bloomberg: Maybank Singapore subisce un attacco informatico e promette rimborsi ai clienti interessati. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-29 00:40Z | www.prudencia.media | prudencia.media | fr | Un homme jugé à Paris pour le piratage du Grand Orient de France
2026-12-29 00:23Z | Fuites Infos | fuitesinfos.fr | fr | Campus France : fuite de données des membres de France Alumni → https://fuitesinfos.fr/article/2026-12-28-campus-france
2026-12-29 00:23Z | Fuites Infos | fuitesinfos.fr | fr | Magnolia.fr : cyberattaque sur les documents signés par ses clients → https://fuitesinfos.fr/article/2026-12-28-magnolia-fr
2026-12-29 00:23Z | Fuites Infos | fuitesinfos.fr | fr | Le Temps : cyberattaque touchant les données d'environ 30 000 abonnés → https://fuitesinfos.fr/article/2026-12-28-le-temps
2026-12-29 00:23Z | Fuites Infos | fuitesinfos.fr | fr | Vision Intérim : fuite revendiquée visant des dossiers de candidats → https://fuitesinfos.fr/article/2026-12-28-vision-interim
2026-12-29 00:23Z | Fuites Infos | fuitesinfos.fr | fr | Simulassur : fuite de données visant des documents signés par ses clients → https://fuitesinfos.fr/article/2026-12-28-simulassur
2026-12-29 00:00Z | Quotidiano Nazionale | quotidiano.net | it | Attacco hacker al Consorzio Cse, bloccati 5 milioni di clienti online → https://www.quotidiano.net/economia/attacco-hacker-al-consorzio-cse-bloccati-5-milioni-di-clienti-online-nibim10g

## Neighbour public-sector sweep (run by the planner: Google News DE, AT, FR, IT editions, the window only)
Incident headlines naming a municipality, a regional government, a university, a hospital or a public-sector IT supplier in a neighbour country, newest first. Such a victim shows a pattern the constituency shares (a supplier serving many authorities, a university portal), so weigh each against PD-11 before you drill it, and claim it first. A line marked `[covered? …]` names an in-window entry.
37 article(s) an earlier fire's agents already saw are left out.
22 headline(s) naming no cyber incident in the title, or from a home-country outlet the press sweep above lists, are left out.
2026-12-28 23:26Z | Journal du Togo | journaldutogo.com | FR | La BOAD victime d’une cyberattaque au rançongiciel revendiquée par le groupe LockBit → https://www.journaldutogo.com/la-boad-victime-dune-cyberattaque-au-rancongiciel-revendiquee-par-le-groupe-lockbit/
2026-12-28 21:36Z | French Breaches | frenchbreaches.com | FR | Un prestataire informatique à l'arrêt depuis cinq jours, des entreprises appelées à changer de mot de passe → https://frenchbreaches.com/blog/unifyr-cyberattaque-panne-mots-de-passe-entreprises
2026-12-28 20:00Z | French Breaches | frenchbreaches.com | FR | DGFiP : nouvelle cyberattaque et vol de données cadastrales → https://frenchbreaches.com/alertes/dgfip-cyberattaque-cadastre-gouv-fr-vol-donnees-my7phxa07irze1ohmj8
2026-12-28 19:40Z | French Breaches | frenchbreaches.com | FR | Magnolia.fr piraté : IBAN et données de prêts immobiliers exposés → https://frenchbreaches.com/alertes/magnolia-cyberattaque-fuite-donnees-iban-credit-immobilier-my7ooh49xe9mhcugvme
2026-12-28 19:38Z | Head Topics | fr.headtopics.com | FR | Jugement du 8 janvier 2027 pour cyberattaque contre le Grand Orient de France
2026-12-28 19:31Z | Midi Libre | midilibre.fr | FR | Hôpital de Perpignan, francs-maçons, lycée… Suspecté de plusieurs cyberattaques, un homme de 22 ans interpellé par la DGSI et bientôt jugé → https://www.midilibre.fr/2026/12/28/hopital-de-perpignan-francs-macons-lycee-suspecte-de-plusieurs-cyberattaques-un-homme-de-22-ans-interpelle-par-la-dgsi-et-bientot-juge-13723114.php
2026-12-28 19:30Z | French Breaches | frenchbreaches.com | FR | Campus France : fuite de données sur le réseau France Alumni → https://frenchbreaches.com/alertes/campus-france-alumni-cyberattaque-fuite-donnees-my7oghi2xfkkncps79
2026-12-28 18:02Z | French Breaches | frenchbreaches.com | FR | Les Orres : les données des skieurs menacées après une cyberattaque → https://frenchbreaches.com/alertes/les-orres-cyberattaque-fuite-donnees-forfaits-ski-e-liberty-my7l64p1hw7cxrfk7bd
2026-12-28 17:53Z | BFM | bfmtv.com | FR | Fuites de données à La Ciotat : le site de la mairie cible d’une cyberattaque → https://www.bfmtv.com/marseille/replay-emissions/bonsoir-marseille/video-fuites-de-donnees-a-la-ciotat-le-site-de-la-mairie-cible-d-une-cyberattaque_VN-202612280428.html
2026-12-28 17:41Z | Vietnam.vn | vietnam.vn | FR | Alerte générale face à la vague de cyberattaques en Chine.
2026-12-28 17:10Z | Le Soir | lesoir.be | FR | Cyberattaques : « Les jours sont comptés » pour les étudiants de l’ULiège → https://www.lesoir.be/790669/article/2026-12-28/cyberattaques-les-jours-sont-comptes-pour-les-etudiants-de-luliege
2026-12-28 16:49Z | French Breaches | frenchbreaches.com | FR | Un géant français de la cybersécurité comptant plus de 100 000 clients visé par des pirates → https://frenchbreaches.com/alertes/xefi-cyberattaque-piratage-prestataire-informatique-my7il4anff37wcoas5
2026-12-28 16:45Z | Matrice Digitale | matricedigitale.it | IT | Data breach in Italia: A2A, Sorgenia e Nexi sotto attacco → https://www.matricedigitale.it/2026/12/28/esclusiva-data-breach-italia-sorgenia-dicembre-2026/
2026-12-28 16:43Z | French Breaches | frenchbreaches.com | FR | Lausanne confirme une cyberattaque contre ses services municipaux → https://frenchbreaches.com/alertes/lausanne-cyberattaque-piratage-services-municipaux-my7iec0x2pi3bsknn7r
2026-12-28 16:36Z | 5 Minuten | 5min.at | AT | Nach Cyberangriff auf Kelag: Strafanzeige eingebracht, Bankläufe vorerst gestoppt → https://www.5min.at/kaernten/5202612281736/nach-cyberangriff-auf-kelag-strafanzeige-eingebracht-banklaeufe-vorerst-gestoppt/
2026-12-28 16:34Z | AktienCheck.de | aktiencheck.de | DE | Kelag Cyberangriff: 240.000 Kundendaten Folgen für RWE?
2026-12-28 16:33Z | Frankfurter Rundschau | fr.de | DE | Cyberangriff legt Spielersperrsystem OASIS über Weihnachten lahm → https://www.fr.de/rhein-main/darmstadt/cyberangriff-legt-spielersperrsystem-oasis-ueber-weihnachten-lahm-94656930.html
2026-12-28 16:30Z | InformatiqueNews | informatiquenews.fr | FR | Cyberattaques de Noël : pourquoi les DSI et RSSI n’ont plus le temps d’attendre → https://www.informatiquenews.fr/cyberattaques-france-noel-suez-sephora-326775

# Victim channels behind covered incidents — 3 changed of 28 watched (0 seeded, 2 unreadable, 22 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall
entries 2026-12-25/cleverreach-breach-intruders-exploited-an-unknown-flaw · +13/−10 lines since 2026-12-27T0355Z-intel (2026-12-27)
  + description: "Stand: 28.12.2026 13:20 Uhr | Diese Seite wird fortlaufend aktualisiert.Der Schutz Ihrer persönlichen Daten und Ihr Vertrauen sind uns sehr wichtig. Deshalb möchten wir Sie offen darüber informiere..."
  + **Stand: 28.12.2026 13:20 Uhr** | Diese Seite wird fortlaufend aktualisiert.
  + Unbefugte Dritte haben eine bis dahin unbekannte Sicherheitslücke ausgenutzt und sich so kurzzeitig Zugriff auf einen Teil unserer Systeme verschafft. Dieser Zugriff betraf personenbezogene Daten. Hiermit informieren wir
  + **Der Schutz Ihrer persönlichen Daten und Ihr Vertrauen sind uns sehr wichtig. Deshalb möchten wir Sie offen darüber informieren, dass es einen Sicherheitsvorfall gab, der Ihre personenbezogenen Daten betrifft. Wir nehme
  + In diesem Artikel erfahren Sie, was vorgefallen ist und was Sie jetzt tun sollten:
  + Nach aktuellem Stand handelt es sich bei dem Angriffsmuster um einen generischen Angriff auf Versandzugänge für den Versand von Phishing-Mails. Ob und in welchem Umfang Daten aus Ihrem Account betroffen sind, entnehmen S
  + Der Umfang ist von Fall zu Fall unterschiedlich, da unsere Kundendaten in Versandzonen unterteilt sind, welche in verschiedenem Maße betroffen waren:
  + | **Auftragsdaten (nur in betroffener Versandzone)** | Falls Ihr Account betroffen ist, sind auch **ausschließlich die E-Mail-Adressen** Ihrer Empfänger betroffen – keinerlei weitere Empfängerdaten. Fällt Ihr Account in 
  + … 5 more added lines (read the cached page)

## https://status.blackboard.com/incidents/c35ypdd8l8zq
entries 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer · +1/−0 lines since 2026-12-28T0355Z-intel (2026-12-28)
  + At this time all Blackboard LMS instances have been restored across all environments \*except for the small number of customers impacted and notified regarding the recent security incident\*. If your institution is exper

## https://www.publica.ch/de/cyberangriff-auf-softwarelieferanten
entries 2026-10-09/publica-pk-softech-supplier-malware-intrusion-data-outflow · +1/−1 lines since 2026-12-24T0355Z-intel (2026-12-24)
  + ## Stand: 28.12.2026

Unreadable this fire (open one by hand only when its incident is still developing): https://api.adoptium.net/v3/info/available_releases (fetch_source: all transports failed for https://api.adoptium.net/v3/info/available_releases: direct=(direct HTTP 200, 428 B); trafilatura=(no readable body); ji); https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php (fetch_source: all transports failed for https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php: direct=(<urlopen error [Errno 104] Conn)

Re-rendered (re-seeded, not compared): https://status.ivanticloud.com/incidents/7s1snlgcr914 (2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer)

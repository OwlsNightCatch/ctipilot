# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, with the neighbour public-sector list the planner runs beside it, then `news-search` for a named lead, `--country` for a neighbour story that list lacks, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 12 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-26 Orlando Health confirms disruption caused by AI-powered ARTEX cyberattack <https://www.bleepingcomputer.com/news/security/orlando-health-confirms-ai-powered-artex-cyberattack/>
  - 2026-12-26 Coinbase confirms Christmas Day exploit after $80 million in crypto withdrawals <https://www.bleepingcomputer.com/news/security/coinbase-confirms-christmas-day-exploit-after-80-million-in-crypto-withdrawals/>
  - 2026-12-26 Kali Linux 2026.4 released with 5 new tools, GNOME 51 <https://www.bleepingcomputer.com/news/security/kali-linux-20264-released-with-5-new-tools-gnome-51/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-26 JPN: My Number data from 300,000 accounts possibly leaked in cyberattack <https://databreaches.net/2026/12/26/jpn-my-number-data-from-300000-accounts-possibly-leaked-in-cyberattack/>
  - 2026-12-26 Charles County Schools: Apptegy Hack Touched Web Forms Used by School <https://databreaches.net/2026/12/26/charles-county-schools-apptegy-hack-touched-web-forms-used-by-school/>
  - 2026-12-26 Blackboard takes its learning platform offline worldwide over security incident, cutting off universities <https://databreaches.net/2026/12/26/blackboard-takes-its-learning-platform-offline-worldwide-over-security-incident-cutting-off-universities/>
  - 2026-12-26 The 2026 Public Breach Census <https://databreaches.net/2026/12/26/the-2026-public-breach-census/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 19 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items frenchbreaches` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-26 Manière De Voir piraté (via Yotpo) <https://frenchbreaches.com/alertes/maniere-de-voir-piratage-fuite-donnees-clients-yotpo-my4uzz9rd8jeemsogvo>
  - 2026-12-26 Hôtel Le Quartier Bercy Square <https://frenchbreaches.com/alertes/hotel-quartier-bercy-square-paris-piratage-fuite-donnees-my4v2s78fo3cxwhyq1e>
  - 2026-12-26 Novencia (via Maileva) <https://frenchbreaches.com/alertes/novencia-cyberattaque-fuite-donnees-personnelles-maileva-my4t3gosgz20w2mktrb>
  - 2026-12-26 Technology & Strategy (via Maileva) <https://frenchbreaches.com/alertes/technology-strategy-cyberattaque-fuite-donnees-maileva-my4syvxtg07qsdgdxoe>
  - 2026-12-26 SEMEA (via Maileva) <https://frenchbreaches.com/alertes/semea-cyberattaque-fuite-donnees-abonnes-eau-maileva-my4swid0y4nljjwa3rd>
  - 2026-12-26 Mr.Bricolage <https://frenchbreaches.com/alertes/mr-bricolage-cyberattaque-fuite-donnees-clients-historique-achats-my4qoidn3nkzzuu2oi6>
  - 2026-12-26 La Poste Mobile (via INFFLUX) <https://frenchbreaches.com/alertes/la-poste-mobile-cyberattaque-fuite-donnees-clients-infflux-my4njlxbqteyw7tk76m>
  - 2026-12-26 DAYUSE <https://frenchbreaches.com/alertes/dayuse-cyberattaque-fuite-donnees-reservations-hotels-my4dbd6o7geawvm7az8>
  - 2026-12-26 Millet (via Yotpo) <https://frenchbreaches.com/alertes/millet-cyberattaque-fuite-donnees-clients-yotpo-my4co8jytg8zcc9clhb>
  - 2026-12-26 Hôtel Grand Tétras <https://frenchbreaches.com/alertes/hotel-grand-tetras-cyberattaque-fuite-donnees-clients-my4cgxba8bmrwt7g80h>
  - 2026-12-26 Søstrene Grene <https://frenchbreaches.com/alertes/sostrene-grene-piratage-fuite-donnees-clients-my4c7qs3hcpw8f0vmfg>
  - 2026-12-26 Campanile (Louvre Hotels Group) <https://frenchbreaches.com/alertes/campanile-louvre-hotels-cyberattaque-fuite-donnees-reservations-my4c5uzbhgc0skfqsc>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## piyolog — Piyolog (Piyokango) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://piyolog.hatenadiary.jp/ · feed https://piyolog.hatenadiary.jp/feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-27 AIエージェント型の攻撃フレームワークを指す用語「AOF」についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/27/020600>
  - 2026-12-27 ベネッセの会員サイトへの不正アクセスについてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/27/011149>
  - 2026-12-27 2026年に日本を狙ったKimsukyとみられる攻撃についてまとめてみた <https://piyolog.hatenadiary.jp/entry/2026/12/27/010343>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-26T11:49Z: read the listing for what the source published between the lookback start and then
  - 2026-12-27 Mr.Bricolage : fuite de données de clients chez un prestataire <https://fuitesinfos.fr/article/2026-12-26-mr-bricolage>
  - 2026-12-27 La Poste Mobile : fuite de données de livraison chez Infflux <https://fuitesinfos.fr/article/2026-12-26-la-poste-mobile>
  - 2026-12-27 Millet : fuite de données de clients chez son partenaire Yotpo <https://fuitesinfos.fr/article/2026-12-26-millet>
  - 2026-12-27 Hôtel Le Quartier Bercy Square : fuite de données de ses clients <https://fuitesinfos.fr/article/2026-12-26-hotel-le-quartier-bercy-square>
  - 2026-12-27 Hôtel Le Grand Tétras, Font-Romeu : fuite de données de ses clients <https://fuitesinfos.fr/article/2026-12-26-hotel-le-grand-tetras>
  - 2026-12-26 Documentissime : fuite de données revendiquée d'environ 2,7 millions de lignes <https://fuitesinfos.fr/article/2026-12-26-documentissime>
  - 2026-12-26 Gravelines : fuite de données sur la billetterie en ligne de la Ville <https://fuitesinfos.fr/article/2026-12-23-ville-de-gravelines>
  - 2026-12-26 Campanile : fuite de données possible sur des réservations d'hôtel <https://fuitesinfos.fr/article/2026-12-26-louvre-hotels-group>
  - 2026-12-26 Dayuse : fuite de données et faux messages WhatsApp aux clients <https://fuitesinfos.fr/article/2026-12-26-dayuse>
  - 2026-12-26 L'Essor de la Gendarmerie : fuite de données possible chez Opper <https://fuitesinfos.fr/article/2026-12-25-l-essor-de-la-gendarmerie>
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 1 unseen in-window item(s)
  - 2026-12-26 Flock : Petit Best-of Vol.1 <https://next.ink/274046/flock-petit-best-of-vol-1/>
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-26 Windows 11 Update KB5143899: Ursache für Error 0x800f081f gefunden? <https://borncity.com/blog/2026/12/27/windows-11-update-kb5143899-ursache-fuer-error-0x800f081f-gefunden/>
  - 2026-12-26 Notebook verweigert wegen falscher Parameter das Laden; "power drain" hilft <https://borncity.com/blog/2026/12/27/power-drainage-wenn-das-notebook-wegen-falscher-parameter-nicht-laedt/>
  - 2026-12-26 Sicherheits-News – Sammelbeitrag zum 27.12.2026 <https://borncity.com/blog/2026/12/27/sicherheits-news-sammelbeitrag-zum-27-12-2026/>
  - 2026-12-26 Aus der Gruft: Windows 3.1 Quellcode-Leak <https://borncity.com/blog/2026/12/26/aus-der-gruft-windows-3-1-quellcode-leak/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 4 unseen in-window item(s)
  - 2026-12-26 Salève: une patinoire à 1100 m d’altitude fait sensation <https://www.tdg.ch/saleve-une-patinoire-a-1100-m-daltitude-fait-sensation-875845383861>
  - 2026-12-26 Matières premières: Genève, capitale mondiale du négoce <https://www.tdg.ch/matieres-premieres-geneve-capitale-mondiale-du-negoce-957406788482>
  - 2026-12-26 Tribunal fédéral: un ex-enseignant définitivement condamné <https://www.tdg.ch/tribunal-federal-un-enseignant-condamne-pour-messages-sexuels-a-un-mineur-321097231132>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 48 unseen in-window item(s) · the feed reaches back only to 2026-12-26T11:38Z: read the listing for what the source published between the lookback start and then · the 26 with a security word in the title lead, newest first within each group
  - 2026-12-27 Cyberattaque Loxone confirmée en octobre : la revendication Samurai de nouveau listée le 26 décembre 2026 <https://www.dpo-partage.fr/cyberattaque-loxone-confirmee-octobre-revendication-samurai-decembre-2026/>
  - 2026-12-26 Fuite de données LyondellBasell revendiquée par Whitearmor : 150 Go de documents RH, que vérifier au 26 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-lyondellbasell-revendiquee-whitearmor-decembre-2026/>
  - 2026-12-26 Fuite de données Manière De Voir via Yotpo : commandes et coordonnées de clients exposées <https://www.dpo-partage.fr/fuite-donnees-maniere-de-voir-yotpo-clients-decembre-2026/>
  - 2026-12-26 Fuite de données Hôtel Le Quartier Bercy Square : des réservations de clients compromises via un prestataire <https://www.dpo-partage.fr/fuite-donnees-hotel-le-quartier-bercy-square-prestataire-decembre-2026/>
  - 2026-12-26 Fuite de données Novencia via Maileva : ce que doivent vérifier les entreprises clientes au 26 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-novencia-maileva-verifications-rgpd/>
  - 2026-12-26 Fuite de données Technology & Strategy via Maileva : ce que doivent vérifier les entreprises clientes au 26 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-technology-strategy-maileva-verifications-rgpd/>
  - 2026-12-26 Fuite de données SEMEA via Maileva : ce que doivent vérifier les structures clientes au 26 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-semea-maileva-verifications-rgpd/>
  - 2026-12-26 Fuite de données KLM : 30 000 salariés touchés via le fournisseur d’uniformes, que vérifier au 26 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-klm-30000-salaries-fournisseur-uniformes-decembre-2026/>
  - 2026-12-26 Fuite de données Nexi : 42 000 transactions et des codes CVV exposés, que vérifier au 26 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-nexi-42000-transactions-cvv-decembre-2026/>
  - 2026-12-26 Incident Mr.Bricolage : données clients potentiellement exposées chez un prestataire, que vérifier au 26 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-mr-bricolage-prestataire-decembre-2026/>
  - 2026-12-26 Fuite de données Doppelmayr : données clients et professionnels exposées, que vérifier au 26 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-doppelmayr-cyberattaque-decembre-2026/>
  - 2026-12-26 Clé API et tickets support exposés chez un prestataire : violation de données personnelles, qui est concerné et quoi faire <https://www.dpo-partage.fr/cle-api-tickets-support-exposes-violation-donnees-personnelles-rgpd/>
  - … 36 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …Added 2026-12-06T0355Z-intel: French data-protection practitioners' write-ups that link a victim's own channels and say what the notice leaves unpublished and what a customer does first; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## linformatique-org — Linformatique.org [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.linformatique.org · feed https://www.linformatique.org/feed/
probe: new, 65 unseen in-window item(s) · the 7 with a security word in the title lead, newest first within each group
  - 2026-12-26 Comparer FileZilla 3.72 à WinSCP, Cyberduck et Transmit en SFTP <https://www.linformatique.org/comparer-filezilla-3-72-winscp-cyberduck-transmit-sftp/>
  - 2026-12-26 Un Hackintosh ARM 128 cœurs réinvente le rêve du Mac Pro <https://www.linformatique.org/hackintosh-arm-128-coeurs-mac-pro-apple/>
  - 2026-12-26 Le Galaxy S27 Pro fuite avec un bloc photo épais de 12,23 mm <https://www.linformatique.org/samsung-galaxy-s27-pro-fuite-cad-epaisseur-bloc-photo-12-23-mm/>
  - 2026-12-26 L’IA et la dette technique mettent la cybersécurité sous tension <https://www.linformatique.org/alerte-cybersecurite-pandemie-ia-dette-technologique/>
  - 2026-12-26 HelloFresh révèle une cyberattaque menée à l’aide de l’IA <https://www.linformatique.org/hellofresh-cyberattaque-donnees-clients-methodes-ia-2026/>
  - 2026-12-26 Des banques canadiennes à court de billets après l’alerte cyber <https://www.linformatique.org/banques-canadiennes-retraits-cash-banque-du-canada-cyberattaques/>
  - 2026-12-26 Une faille AirDrop permet de compromettre un iPhone sans clic <https://www.linformatique.org/faille-airdrop-zero-click-iphone-cve-2026-114015/> [covered? CVE-2026-114015 → 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned (publisher not cited, dated after its last update)]
  - 2026-12-26 Le gameplay de Tomb Raider Legacy of Atlantis divise les joueurs <https://www.linformatique.org/tomb-raider-nouveau-gameplay-reactions-mitigees/>
  - 2026-12-26 Le Muse Charm de Meta séduit par son design mais divise en test <https://www.linformatique.org/meta-muse-charm-test-gadget-ia-critiques/>
  - 2026-12-26 CD Projekt Red prolonge la vie de The Witcher 3 après onze ans <https://www.linformatique.org/cd-projekt-red-the-witcher-3-jeux-jamais-finis/>
  - … 55 more: `python3 tools/plan_sweep.py <run-id> --items linformatique-org`
notes …ournalism. Promote to active after 3 contributing runs. | 2026-12-24 2026-12-24T0355Z-intel: content verdict flagged no security vocabulary because the feed is general IT news; scoped as general-news.

## hn-incident-notices — Hacker News incident titles (hnrss.org) [standard/candidate, rotation, lookback 53 h, rss, rel D]
url https://news.ycombinator.com/newest · feed https://hnrss.org/newest?q=%22security+incident%22+OR+breach+OR+hacked+OR+compromised+OR+backdoor&points=20&search_attrs=title&count=30
probe: failed — feed unreadable via both transports: direct=(upstream HTTP 502); jina=(reader proxy failed for https://hnrss.org/newest?q=%22security+incident%22+OR+breach+OR+hacked+OR+compromised+OR+backdoor&points=20&search_a)
notes …Discovery lead only, hence reliability D: never cite this feed or a Hacker News thread, cite the vendor page the title links. Added by the 2026-12-25 platform review: it links vendors' own incident notices within the hour or two (ZeroTier 2026-12-25T02:49Z, 66 minutes before the fire that missed it, anacron 2026-12-24T19:48Z). About one matching title a day, many of them off topic.

## bluewin-ch-schweiz — blue News (bluewin.ch), Schweiz section, Keystone-SDA wire text [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.bluewin.ch/de/news/schweiz/
notes …e section page is a navigation shell and the host serves no RSS (the usual feed paths answer 404), so discovery is through `news-search --country CH --resolve`. Wire text, so reliability B (agency copy of first-hand statements). | 2026-12-21 (2026-12-21T0355Z-intel): promoted candidate to active, cited by published entries from 5 distinct runs (latest 2026-12-18T0355Z-intel; sources.promotion_due)

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour story the neighbour public-sector list below lacks (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
32 article(s) an earlier fire's agents already saw are left out.
2026-12-27 02:07Z | Blick | blick.ch | de | Behörden schalten ihre Webseiten über die Festtage ab → https://www.blick.ch/politik/wegen-ki-agriffen-behoerden-schalten-ihre-webseiten-ab/28457cs
2026-12-26 19:01Z | imTicker | imticker.ch | de | RailAway: Daten von 31’000 Kunden betroffen → https://imticker.ch/railaway-daten-von-31000-kunden-betroffen/ [covered? railaway → 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner (publisher not cited, dated after its last update)]
2026-12-26 13:48Z | Basler Zeitung | bazonline.ch | de | Angriff auf Forschungsportal: Cyberangriff auf die Uni Basel: Hacker erbeuten Daten von 54’000 Personen
2026-12-26 08:00Z | dcod.ch | dcod.ch | de | Schweizer Récap 26.12.: Interdiscount ist Opfer eines…
2026-12-26 04:00Z | ajour | ajour.ch | de | Nach Hackerangriff auf Kanton: Ein Laden in Aarberg muss Kunden vertrösten
2026-12-26 03:42Z | ajour | ajour.ch | de | Hacker-Angriff bei Axpo: Kunden- und Mitarbeiterdaten gestohlen
2026-12-27 02:28Z | OrcaRouter | orcarouter.ai | de | Cyberangriff auf das KI-Framework ARTEX von Orlando Health erklärt
2026-12-27 02:24Z | shattered.io | shattered.io | it | A2A, attacco hacker: app e sito offline dal 24 dicembre → https://shattered.io/it/a2a-attacco-informatico-sito-app-mya2a-offline-24-dicembre/
2026-12-27 01:46Z | Vietnam.vn | vietnam.vn | fr | Des pirates informatiques allemands deviennent la cible de cyberattaques.
2026-12-27 01:34Z | dpo partage | dpo-partage.fr | fr | Cyberattaque Loxone confirmée en octobre : la revendication Samurai de nouveau listée le 26 décembre 2026 → https://www.dpo-partage.fr/cyberattaque-loxone-confirmee-octobre-revendication-samurai-decembre-2026/
2026-12-27 00:54Z | French Breaches | frenchbreaches.com | fr | Michelin, Danone, Sanofi : des géants français cités dans une fuite présumée de données → https://frenchbreaches.com/blog/cyberattaque-cognex-michelin-danone-sanofi-108000-entreprises
2026-12-27 00:41Z | www.prudencia.media | prudencia.media | fr | Le cabinet Darrois Villey Maillot Brochier confirme une cyberattaque
2026-12-27 00:40Z | eSecurity Planet | esecurityplanet.com | fr | Une faille chez Yazio expose les données de santé et personnelles de 26,5 millions d’utilisateurs
2026-12-27 00:19Z | Fuites Infos | fuitesinfos.fr | fr | Mr.Bricolage : fuite de données de clients chez un prestataire → https://fuitesinfos.fr/article/2026-12-26-mr-bricolage
2026-12-27 00:19Z | Fuites Infos | fuitesinfos.fr | fr | Millet : fuite de données de clients chez son partenaire Yotpo → https://fuitesinfos.fr/article/2026-12-26-millet
2026-12-27 00:19Z | Fuites Infos | fuitesinfos.fr | fr | La Poste Mobile : fuite de données de livraison chez Infflux → https://fuitesinfos.fr/article/2026-12-26-la-poste-mobile
2026-12-27 00:19Z | Fuites Infos | fuitesinfos.fr | fr | Hôtel Le Quartier Bercy Square : fuite de données de ses clients → https://fuitesinfos.fr/article/2026-12-26-hotel-le-quartier-bercy-square
2026-12-27 00:19Z | Fuites Infos | fuitesinfos.fr | fr | Hôtel Le Grand Tétras, Font-Romeu : fuite de données de ses clients → https://fuitesinfos.fr/article/2026-12-26-hotel-le-grand-tetras
2026-12-27 00:19Z | PRP Channel | prpchannel.com | it | A2A, sito e app fermi dopo un tentativo di attacco informatico HYBRID THREAT → https://www.prpchannel.com/a2a-sito-app-fermi-attacco-informatico/
2026-12-26 23:36Z | French Breaches | frenchbreaches.com | fr | Cyberattaque présumée : le géant mondial des plateformes éducatives Blackboard mis hors ligne → https://frenchbreaches.com/blog/blackboard-cyberattaque-plateforme-educative-universites-hors-service
2026-12-26 23:35Z | French Breaches | frenchbreaches.com | fr | Cyberattaque en Corée du Sud : les données de 860 000 voyageurs potentiellement dérobées → https://frenchbreaches.com/blog/coree-du-sud-cyberattaque-douanes-fuite-donnees-860000-voyageurs
2026-12-26 23:32Z | Il Messaggero | ilmessaggero.it | it | Nexi colpita dagli hacker, attacco alle carte di credito. Il gruppo: coinvolte solo 42mila transazioni → https://www.ilmessaggero.it/economia/news/nexi_attacco_hacker_carte_credito-9972034.html
2026-12-26 22:56Z | Ouest-France | ouest-france.fr | fr | Un grand cabinet d’avocats parisien spécialisé dans le droit des affaires victime d’une cyberattaque → https://www.ouest-france.fr/societe/cyberattaque/un-grand-cabinet-davocats-parisien-specialise-dans-le-droit-des-affaires-victime-dune-cyberattaque-909c3a3a-017d-11f2-8655-5e6c9321deed?utm_source=fluxpublicactu&utm_medium=fluxrss&utm_campaign=banquedecontenu
2026-12-26 22:33Z | AD HOC NEWS | ad-hoc-news.de | de | Yotpo-Datenleck: Casio nennt bis zu 1,35 Millionen gefährdete Datensätze
2026-12-26 22:32Z | AD HOC NEWS | ad-hoc-news.de | de | Nexi-Cyberangriff: Daten aus 42.000 Kartentransaktionen betroffen
2026-12-26 22:28Z | Le Soir | lesoir.be | fr | Un grand cabinet d’avocats parisien victime d’une cyberattaque → https://www.lesoir.be/790426/article/2026-12-26/un-grand-cabinet-davocats-parisien-victime-dune-cyberattaque
2026-12-26 22:21Z | Investing.com France | fr.investing.com | fr | Coinbase victime d’un piratage le jour de Noël via une faille de dépôt
2026-12-26 22:21Z | Investing.com | it.investing.com | it | Coinbase colpita da un attacco hacker il giorno di Natale tramite un bug nei depositi
2026-12-26 22:17Z | TradingView | fr.tradingview.com | fr | Un grand cabinet d'avocats parisien victime d'une cyberattaque
2026-12-26 22:11Z | dpo partage | dpo-partage.fr | fr | Fuite de données LyondellBasell revendiquée par Whitearmor → https://www.dpo-partage.fr/fuite-donnees-lyondellbasell-revendiquee-whitearmor-decembre-2026/
2026-12-26 22:06Z | Cyberattaque.org | cyberattaque.org | fr | Sowell : des clients ciblés par des escrocs après une cyberattaque → https://www.cyberattaque.org/sowell-des-clients-cibles-par-des-escrocs-apres-une-cyberattaque/
2026-12-26 21:52Z | KarloBag.eu | karlobag.eu | de | Cyberangriff auf Principal Financial und Rentenkonten
2026-12-26 21:48Z | AD HOC NEWS | ad-hoc-news.de | de | Ionos-Cyberangriff: Bis zu 169 Kubernetes-Cluster könnten betroffen sein
2026-12-26 21:36Z | Dosya Haber | dosyahaber.com | fr | Piratage des amendes : la majoration court malgré la panne du site → https://dosyahaber.com/post/piratage-des-amendes-la-majoration-court-malgre-la-panne-du-site-17537384626364
2026-12-26 21:33Z | La Sicilia | lasicilia.it | it | Attacco a Nexi, cosa rischiano davvero i titolari delle carte dopo il furto di dati → https://www.lasicilia.it/news/economia/3100726/attacco-a-nexi-cosa-rischiano-davvero-i-titolari-delle-carte-dopo-il-furto-di-dati.html
2026-12-26 21:19Z | dpo partage | dpo-partage.fr | fr | Fuite de données Manière De Voir via Yotpo : commandes et coordonnées de clients exposées → https://www.dpo-partage.fr/fuite-donnees-maniere-de-voir-yotpo-clients-decembre-2026/
2026-12-26 21:19Z | dpo partage | dpo-partage.fr | fr | Fuite de données Hôtel Le Quartier Bercy Square : des réservations de clients compromises via un prestataire → https://www.dpo-partage.fr/fuite-donnees-hotel-le-quartier-bercy-square-prestataire-decembre-2026/
2026-12-26 20:48Z | TopTechNews | toptechnews.de | de | IKEA-Datenleck: Auch deutsche Kunden betroffen – Vorsicht vor Phishing-Mails → https://www.toptechnews.de/2026/12/26/ikea-datenleck-auch-deutsche-kunden-betroffen-vorsicht-vor-phishing-mails/
2026-12-26 20:43Z | KarloBag.eu | karlobag.eu | de | Cyberangriff auf Pariser Kanzlei: 991 GB Daten gestohlen?
2026-12-26 20:41Z | Jean-Marc Morandini | jeanmarcmorandini.com | fr | Insolite - La Ciotat : un hacker pirate le site Internet de la commune et en profite pour ... souhaiter un «joyeux Noël» aux habitants! → https://www.jeanmarcmorandini.com/article-661092-insolite-la-ciotat-un-hacker-pirate-le-site-internet-de-la-commune-et-en-profite-pour-souhaiter-un-joyeux-noel-aux-habitants.html
2026-12-26 20:16Z | French Breaches | frenchbreaches.com | fr | Paris : les données des clients de l'hôtel Le Quartier Bercy Square compromises → https://frenchbreaches.com/alertes/hotel-quartier-bercy-square-paris-piratage-fuite-donnees-my4v2s78fo3cxwhyq1e
2026-12-26 20:15Z | Quotidiano Nazionale | quotidiano.net | it | Attacchi hacker a Natale: da Unieuro e A2A a Nexi, le aziende nel mirino in Italia. Ma l’allarme è globale → https://www.quotidiano.net/economia/da-unieuro-e-a2a-fino-8ea7a07b
2026-12-26 20:14Z | French Breaches | frenchbreaches.com | fr | Manière De Voir piraté (via Yotpo) : les données et commandes des clients dérobées → https://frenchbreaches.com/alertes/maniere-de-voir-piratage-fuite-donnees-clients-yotpo-my4uzz9rd8jeemsogvo
2026-12-26 20:00Z | RTL | rtl.fr | fr | Le cabinet d’avocat de Nicolas Sarkozy et de Pavel Durov victime d’une cyberattaque → https://www.rtl.fr/actu/justice-faits-divers/le-cabinet-d-avocat-de-nicolas-sarkozy-et-de-pavel-durov-victime-d-une-cyberattaque-7900710951
2026-12-26 19:49Z | French Breaches | frenchbreaches.com | fr | Bagages perdus, données compromises : Iberia victime d'une cyberattaque → https://frenchbreaches.com/blog/iberia-cyberattaque-fuite-donnees-voyageurs

## Neighbour public-sector sweep (run by the planner: Google News DE, AT, FR, IT editions, the window only)
Incident headlines naming a municipality, a regional government, a university, a hospital or a public-sector IT supplier in a neighbour country, newest first. Such a victim shows a pattern the constituency shares (a supplier serving many authorities, a university portal), so weigh each against PD-11 before you drill it, and claim it first. A line marked `[covered? …]` names an in-window entry.
32 article(s) an earlier fire's agents already saw are left out.
10 headline(s) naming no cyber incident in the title, or from a home-country outlet the press sweep above lists, are left out.
2026-12-27 02:28Z | OrcaRouter | orcarouter.ai | IT | Spiegato l'attacco informatico al framework AI ARTEX di Orlando Health
2026-12-26 19:20Z | Eventi e News | eventi.news | IT | Attacco informatico a Nexi, sottratti i dati di 42mila transazioni con carta → https://www.eventi.news/attacco-informatico-a-nexi-sottratti-i-dati-di-42mila-transazioni-con-carta
2026-12-26 18:57Z | Informat.ro | informat.ro | DE | Das italienische Zahlungsunternehmen Nexi bestätigt einen Cyberangriff / Daten einiger Karten wurden gestohlen, und die Behörden warnen vor Betrugsfällen
2026-12-26 18:12Z | French Breaches | frenchbreaches.com | FR | Mr.Bricolage : une cyberattaque expose les achats des clients → https://frenchbreaches.com/alertes/mr-bricolage-cyberattaque-fuite-donnees-clients-historique-achats-my4qoidn3nkzzuu2oi6
2026-12-26 17:44Z | Futuro Prossimo | futuroprossimo.it | IT | Oltre 1.000 riviste ferme dalla vigilia di Natale: un incidente informatico spegne Nature e Springer Nature → https://www.futuroprossimo.it/2026/12/oltre-1-000-riviste-ferme-dalla-vigilia-di-natale-un-incidente-informatico-spegne-nature-e-springer-nature/
2026-12-26 17:28Z | il Giornale | ilgiornale.it | IT | Attacco hacker a Nexi: rubati i dati dei codici di sicurezza, cosa sappiamo → https://www.ilgiornale.it/news/nazionale/attacco-hacker-a-nexi-rubati-i-dati-dei-codici-di-sicurezza-cosa-sappiamo/
2026-12-26 17:19Z | www.prudencia.media | prudencia.media | FR | La Ciotat victime d’un piratage de son site et d’un vol de données
2026-12-26 16:55Z | KarloBag.eu | karlobag.eu | AT | Orlando Health bestätigt ARTEX-Cyberangriff und bereitet Wiederherstellung seiner digitalen Krankenhaussysteme vor
2026-12-26 16:24Z | 7sur7.be | 7sur7.be | FR | La plateforme Blackboard en panne: l’UAntwerpen envisage de reporter les examens → https://www.7sur7.be/belgique/la-plateforme-blackboard-en-panne-luantwerpen-envisage-de-reporter-les-examens~aad500df/
2026-12-26 16:10Z | Sudinfo | sudinfo.be | FR | Les étudiants belges touchés par une nouvelle cyberattaque : l’Université de Liège également impactée → https://www.sudinfo.be/id1245453/article/2026-12-26/les-etudiants-belges-touches-par-une-nouvelle-cyberattaque-luniversite-de-liege
2026-12-26 15:32Z | NDR.de | ndr.de | DE | Datenleck bei Versandanbieter: Haben Unbekannte AfD-Verteiler ausgespäht? → https://www.ndr.de/nachrichten/niedersachsen/oldenburg_ostfriesland/datenleck-bei-firma-aus-niedersachsen-afd-mailverteiler-betroffen,cleverreach-102.html
2026-12-26 15:00Z | Bergsträsser Anzeiger | bergstraesser-anzeiger.de | AT | Zahl der Cyberangriffe in Hessen nimmt rasant zu
2026-12-26 14:57Z | French Breaches | frenchbreaches.com | FR | Des pirates informatiques bloquent un appareil de radiothérapie, des traitements contre le cancer reportés → https://frenchbreaches.com/blog/cyberattaque-hopital-radiotherapie-traitements-cancer-reportes
2026-12-26 14:16Z | Le Journal de Montréal | journaldemontreal.com | FR | HelloFresh victime d'une cyberattaque: des données clients compromises → https://www.journaldemontreal.com/2026/12/26/hellofresh-victime-dune-cyberattaque-des-donnees-clients-compromises
2026-12-26 14:15Z | www.horizons.dz | horizons.dz | FR | Cybercriminalité: La prise de conscience, un pas vers la protection
2026-12-26 13:52Z | Vietnam.vn | vietnam.vn | IT | Gli ospedali di Ho Chi Minh City hanno dovuto sospendere temporaneamente i ricoveri a causa di un attacco malware.
2026-12-26 13:49Z | Spanien Press | spanienpress.com | AT | Cyberangriff legt Spaniens Verkehrsbehörde lahm: Was Autofahrer jetzt wissen müssen → https://spanienpress.com/cyberangriff-legt-spaniens-verkehrsbehoerde-lahm-was-autofahrer-jetzt-wissen-muessen/
2026-12-26 13:46Z | BsNews.it | bsnews.it | IT | A2A, attacco informatico alla vigilia di Natale: ancora disagi per chi utilizza sito e app
2026-12-26 13:30Z | Internapoli.it | internapoli.it | IT | Nexi, attacco informatico: rubati dati relativi a 42mila transazioni → https://internapoli.it/nexi-attacco-informatico-rubati-dati-relativi-a-42mila-transazioni/
2026-12-26 13:10Z | Le Soir | lesoir.be | FR | Un outil utilisé par les étudiants hors service : l’ULiège impactée, Anvers envisage de décaler les examens « si le problème persiste → https://www.lesoir.be/790389/article/2026-12-26/un-outil-utilise-par-les-etudiants-hors-service-la-situation-toujours-pas

# Victim channels behind covered incidents — 3 changed of 22 watched (0 seeded, 4 unreadable, 15 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://status.zerotier.com/api/posts/PEAUZTB
entries 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be · +19/−1 lines since 2026-12-26T0355Z-intel (2026-12-26)
  + ","reported\_at":1798160400000,"severity\_id":"P10W887","status\_id":"PW42OE0","update\_frequency\_ms":null},{"id":"PAFJ5FI","impacts":\[{"service\_id":"PBQ78O8","severity\_id":"PJJF8VR"},{"service\_id":"PU0G1OW","severi
  + 1. **What was affected?**
  + Our continuing investigation has not identified evidence of any further impact beyond what was disclosed in our [<u>first update</u>](https://status.zerotier.com/api/posts/\"https:/status.zerotier.com/posts/details/PEAUZ
  + 3. **What was <u>not</u> affected?**
  + - **ZeroTier-hosted root servers:** Our root servers are managed separately from the systems involved in this incident, and are unaffected.
  + - **Self-hosted controllers**: If you run your own controller, your controller keys were never held by ZeroTier, and your networks are unaffected.
  + - **The ZeroTier One software & protocol:** ZeroTier source code and binary distributions are unaffected. This was not a supply chain attack on the ZeroTier One software or protocol.
  + - **ZeroTier Quantum:** ZeroTier Quantum is not affected.
  + … 11 more added lines (read the cached page)

## https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall
entries 2026-12-25/cleverreach-breach-intruders-exploited-an-unknown-flaw · +3/−2 lines since 2026-12-26T0355Z-intel (2026-12-26)
  + description: "Stand: 26.12.2026 08:45 Uhr | Diese Seite wird fortlaufend aktualisiert.Der Schutz Ihrer persönlichen Daten und Ihr Vertrauen sind uns sehr wichtig. Deshalb möchten wir Sie offen darüber informiere..."
  + **Stand: 26.12.2026 08:45 Uhr** | Diese Seite wird fortlaufend aktualisiert.
  + - Ob eine Meldung erforderlich ist, hängt von den Umständen Ihres Falls ab – insbesondere davon, welche Ihrer Daten betroffen sind und welches Risiko daraus entstehen kann. Bitte prüfen Sie Ihre individuelle Situation mi

## https://status.ivanticloud.com/incidents/7s1snlgcr914
entries 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · +20/−5 lines since 2026-12-26T0355Z-intel (2026-12-26)
  + <meta name="issued" content="1798343719">
  + <form id="subscribe-form-email" action="/subscriptions/new-email" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="80EW3OvwJTRTE8rSsRfbvVy7yVTNjOMEE9B0y9jQciqI
  + <form id="subscribe-form-sms" action="/subscriptions/new-sms" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="pPGBhWK4iNbAPoph0_t-lqbtIqTsr5zRIjrspjb-T2zfKa8M
  + <form id="subscribe-form-webhook" action="/subscriptions/webhook.json" accept-charset="UTF-8" data-remote="true" method="post"><input type="hidden" name="authenticity_token" value="2ScRkleZKEP-KL3YPswAe5qYCS1NT7t3nqRoreK
  + Posted <span class="ago" data-datetime-unix="1798340248000"></span>Dec <var data-var='date'>27</var>, <var data-var='year'>2026</var> - <var data-var='time'>02:57</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798335393000"></span>Dec <var data-var='date'>27</var>, <var data-var='year'>2026</var> - <var data-var='time'>01:36</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798331514000"></span>Dec <var data-var='date'>27</var>, <var data-var='year'>2026</var> - <var data-var='time'>00:31</var> UTC
  + Posted <span class="ago" data-datetime-unix="1798327832000"></span>Dec <var data-var='date'>26</var>, <var data-var='year'>2026</var> - <var data-var='time'>23:30</var> UTC
  + … 12 more added lines (read the cached page)

Unreadable this fire (open one by hand only when its incident is still developing): https://api.adoptium.net/v3/info/available_releases (fetch_source: all transports failed for https://api.adoptium.net/v3/info/available_releases: direct=(direct HTTP 200, 428 B); trafilatura=(no readable body); ji); https://pksoftech.ch/de/newsreader/Cyberangriff-auf-die-PKSoftechAG (396 characters); https://www.abacus.ch/cyberangriff (396 characters); https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php (fetch_source: all transports failed for https://www.bedag.ch/de/aktuelles/meldungen/2026/cybervorfall-bei-der-bedag.php: direct=(<urlopen error [Errno 104] Conn)

Home-region incident entries that moved in the last days and cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-25/dbmilch-swiss-milk-database-intrusion-tsm-solutions (dbmilch tsm database intrusion; primary www.tsmsolutions.ch)
- 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner (railaway webshop data theft; primary www.swissinfo.ch)

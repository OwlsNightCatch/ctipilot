# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 10 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-20 Critical Keycloak flaw reportedly exploited to hijack accounts <https://www.bleepingcomputer.com/news/security/critical-keycloak-flaw-reportedly-exploited-to-hijack-accounts/> [covered? keycloak → 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering (publisher not cited, dated after its last update)]
  - 2026-12-20 Hacker sentenced for Russian-backed attacks on U.S. energy sector <https://www.bleepingcomputer.com/news/security/hacker-sentenced-for-russian-backed-attacks-on-us-energy-sector/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-20 Yazio data breach impacts 26.5 million users, exposes health data <https://cyberinsider.com/yazio-data-breach-26-million-users/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 11 unseen in-window item(s), 1 already cited
  - 2026-12-20 Commune de Liddes <https://frenchbreaches.com/alertes/commune-liddes-cyberattaque-fuite-donnees-habitants-valais-mxwelsvuficywcvc8u>
  - 2026-12-20 Auto Contrôle Savoyard <https://frenchbreaches.com/alertes/auto-contr-le-savoyard-rw_UVhWMGJ5QkRiMjUwY3NPMGJHVWdVMkYyYjNsaGNtUkFRV3hrZFdsdQ>
  - 2026-12-20 Meet5 <https://frenchbreaches.com/alertes/meet5-cyberattaque-fuite-donnees-messages-prives-mxwawjrau5k3o3cjby>
  - 2026-12-20 Loop Earplugs (via Yotpo) <https://frenchbreaches.com/alertes/loop-earplugs-cyberattaque-yotpo-fuite-donnees-clients-mxwar8rsubjy9n4da1>
  - 2026-12-20 Pour la Science <https://frenchbreaches.com/alertes/pour-la-science-cyberattaque-piratage-abonnements-mxw57jt2xn43xgjd>
  - 2026-12-20 Syndex (via Flatchr) <https://frenchbreaches.com/alertes/syndex-cyberattaque-flatchr-fuite-donnees-candidats-recrutement-mxvwhkdax7vc1iu80i>
  - 2026-12-20 Unis-Cité <https://frenchbreaches.com/alertes/unis-cite-second-piratage-fuite-21664-documents-mxvv49h1ke0rfd80pso>
  - 2026-12-20 Eurostar <https://frenchbreaches.com/alertes/eurostar-cyberattaque-fuite-donnees-voyageurs-mxvu0jwi0nmwai30>
  - 2026-12-20 Miason Thiriet (via Flatchr) <https://frenchbreaches.com/alertes/maison-thiriet-cyberattaque-fuite-donnees-flatchr-mxvuqw17pxtkswx1mhs>
  - 2026-12-20 Office public de l'habitat d'Aubervilliers <https://frenchbreaches.com/alertes/oph-aubervilliers-cyberattaque-ransomware-mxv8ajkmu75rrk6a5m9>
  - 2026-12-20 Les Jours <https://frenchbreaches.com/alertes/les-jours-cyberattaque-fuite-donnees-abonnes-mxv87o4uocug1k663a>
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 4 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items fuitesinfos` lists them)
  - 2026-12-20 Meet5 : cyberattaque exposant les profils et mots de passe des membres <https://fuitesinfos.fr/article/2026-12-10-meet5>
  - 2026-12-20 Pour la Science : mots de passe réinitialisés après une cyberattaque <https://fuitesinfos.fr/article/2026-12-20-pour-la-science>
  - 2026-12-20 Les Jours : cyberattaque contre le site, les données des lecteurs exposées <https://fuitesinfos.fr/article/2026-12-20-les-jours>
  - 2026-12-20 Eurostar : fuite de données chez un prestataire, des voyageurs de décembre concernés <https://fuitesinfos.fr/article/2026-12-20-eurostar>
notes …- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 3 unseen in-window item(s)
  - 2026-12-20 Reisebuchungen: Sicherheitsvorfälle bei Amadeus, Euro Star, vOffice, Trivago <https://borncity.com/blog/2026/12/21/reisebuchungen-sicherheitsvorfaelle-bei-amadeus-euro-star-voffice-trivago/>
  - 2026-12-20 Office Online Server erreicht am 31.12.2026 "End of Support" <https://borncity.com/blog/2026/12/21/office-online-server-erreicht-am-31-12-2026-end-of-support/>
  - 2026-12-20 Sicherheits-News – Sammelbeitrag zum 20.12.2026 (Hugendubel, asgoodasnew, etc.) <https://borncity.com/blog/2026/12/20/sicherheits-news-sammelbeitrag-zum-20-12-2026/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/`
probe: new, 4 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  SETTIMANA BIANCA <https://www.tio.ch/temi/settimana-bianca>
  -  antti niemi <https://www.tio.ch/temi/antti-niemi>
  -  JUSTIN TIMBERLAKE <https://www.tio.ch/temi/justin-timberlake>
  -  estremismo <https://www.tio.ch/temi/estremismo>
notes …set so the planner probes this record mechanically, tested live: the topic page's links read as an undated sitemap: after the first read only new links show, every article of the topic being on point.

## infostealers-hudson-rock — InfoStealers (Hudson Rock threat research) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.infostealers.com/ · feed https://www.infostealers.com/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-20 Introducing Cavalier’s New Threat Feeds: Deep Dive into ARTEX and Other Offensive AI Frameworks <https://www.infostealers.com/article/introducing-cavaliers-new-threat-feeds-deep-dive-into-artex-and-other-offensive-ai-frameworks/>
notes …lymarket/DebugBear script analysis appeared within hours); the direct dated feed https://www.infostealers.com/feed/ returned 8 items in the run. Candidate: promote to active after 3 contributing runs.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 8 unseen in-window item(s)
  - 2026-12-20 Genève: un marché de Noël solidaire à la Servette <https://www.tdg.ch/geneve-un-marche-de-noel-solidaire-a-la-servette-807473071276>
  - 2026-12-20 Servette: les Grenat terminent l’année à une frustrante 7e place <https://www.tdg.ch/servette-les-grenat-terminent-lannee-a-une-frustrante-7e-place-408408041841>
  - 2026-12-20 Servette FC: Gourvennec sur la sellette après la défaite face à YB <https://www.tdg.ch/servette-fc-gourvennec-sur-la-sellette-apres-la-defaite-face-a-yb-126503023238>
  - … 5 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 44 unseen in-window item(s) · the 6 with a security word in the title lead, newest first within each group
  - 2026-12-21 Indemnisation fuite de données : pourquoi l’amende CNIL va à l’État et comment joue l’article 82 du RGPD <https://www.dpo-partage.fr/indemnisation-fuite-de-donnees-rgpd-article-82-amende-cnil/>
  - 2026-12-20 Fuite de données Trezor chez Skladon : ce que doit faire une entreprise qui commande chez un marchand ou confie ses expéditions à un logisticien, au 20 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-trezor-skladon-prestataire-logistique-entreprises-e-commercants-que-faire/>
  - 2026-12-20 Violation de données personnelles : +7 500 notifications en Espagne et alerte sur les faux messages post-fuite <https://www.dpo-partage.fr/violation-donnees-personnelles-aepd-faux-messages-article-34/>
  - 2026-12-20 RGPD CSE et plateforme d’avantages salariés : qui répond quand un compte gestionnaire est compromis ? <https://www.dpo-partage.fr/rgpd-cse-plateforme-avantages-salaries-responsabilite-comptes-gestionnaires/>
  - 2026-12-20 Combien de temps peut-on conserver les données clients : pourquoi un client inactif depuis 10 ans ne reste pas en base <https://www.dpo-partage.fr/combien-de-temps-peut-on-conserver-les-donnees-clients/>
  - 2026-12-20 Cegedim : anatomie de la plus grave fuite de données médicales jamais documentée en France <https://www.dpo-partage.fr/cegedim-anatomie-de-la-plus-grave-fuite-de-donnees-medicales-jamais-documentee-en-france-2/>
  - 2026-12-21 Boîte mail partagée et RGPD : une adresse commune à plusieurs organismes, ce qu’il faut régler <https://www.dpo-partage.fr/boite-mail-partagee-rgpd/>
  - 2026-12-21 Sous-traitant RGPD et habilitations : DPD Poland sanctionné à 2,73 millions d’euros <https://www.dpo-partage.fr/sous-traitant-rgpd-habilitations-dpd-poland-sanction/>
  - 2026-12-21 Qui peut demander copie carte d’identité : Glovo sanctionné à 1,4 million d’euros <https://www.dpo-partage.fr/qui-peut-demander-copie-carte-identite-glovo-sanction/>
  - 2026-12-21 Application mobile RGPD : quand le QR code de fidélité devient impraticable pour pousser à la géolocalisation permanente <https://www.dpo-partage.fr/application-mobile-rgpd-qr-code-geolocalisation-fidelite/>
  - 2026-12-21 Désignation DPO CNIL et conflit d’intérêts : la Fondation Lumus sanctionnée <https://www.dpo-partage.fr/designation-dpo-cnil-conflit-interets-fondation-lumus/>
  - 2026-12-21 Majorité numérique France et Royaume-Uni : amende Reddit et interdiction aux moins de 16 ans <https://www.dpo-partage.fr/majorite-numerique-france-royaume-uni-reddit-ico-16-ans-2/>
  - … 32 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …t; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## linformatique-org — Linformatique.org [standard/candidate, new, lookback 29 h, rss, rel C]
url https://www.linformatique.org · feed https://www.linformatique.org/feed/
probe: new, 63 unseen in-window item(s) · the 10 with a security word in the title lead, newest first within each group
  - 2026-12-20 Cyberattaque chez bpost, Shipping Manager coupé avant Noël <https://www.linformatique.org/cyberattaque-bpost-belgique-shipping-manager-colis-noel/>
  - 2026-12-20 Cyberattaque en Valais, la FMEP et des policiers exposés <https://www.linformatique.org/cyberattaque-valais-fmep-donnees-fonctionnaires-jm-contactless/>
  - 2026-12-20 Mitel MiCollab visé par CVE-2026-146859, faille exploitée en masse <https://www.linformatique.org/mitel-micollab-cve-2026-146859-misa-2026-0015-cisa-kev/> [covered? CVE-2026-146859 → 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (publisher not cited, dated after its last update)]
  - 2026-12-20 L’énergéticien suisse Axpo touché par une cyberattaque ciblée <https://www.linformatique.org/axpo-cyberattaque-suisse-ofcs-agents-ia-electricite/>
  - 2026-12-20 PSN piraté via le support, même avec la double authentification <https://www.linformatique.org/playstation-network-psn-piratage-support-2fa-passkey-spawnpoiint/>
  - 2026-12-20 HashiCorp détaille la faille CI ayant coupé HCP Terraform six jours <https://www.linformatique.org/hashicorp-hcsec-2026-64-faille-ci-hcp-terraform-six-jours/> [covered? hashicorp → 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed (publisher not cited, dated after its last update)]
  - 2026-12-20 Drupal corrige CVE-2026-154269 dans JSON:API après des attaques <https://www.linformatique.org/drupal-cve-2026-154269-json-api-sa-core-2026-020/> [covered? CVE-2026-154269 → 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access (publisher not cited, dated after its last update)]
  - 2026-12-20 Barracuda ESG visé par CVE-2026-151754, échéance CISA ce jour <https://www.linformatique.org/barracuda-esg-cve-2026-151754-acces-root-cisa-20-decembre/> [covered? CVE-2026-151754 → 2026-12-17/cve-2026-151754-barracuda-email-security-gateway (publisher not cited, older than its last update)]
  - 2026-12-20 L’ISSeP paralysé en Belgique après une cyberattaque INC Ransom <https://www.linformatique.org/issep-belgique-cyberattaque-inc-ransom-200-go/>
  - 2026-12-20 Alberta victime d’une fuite visant 350 000 résidents <https://www.linformatique.org/alberta-cyberattaque-fuite-donnees-350000-residents/>
  - 2026-12-20 Résilier YouTube Premium, mettre en pause et corriger les bugs <https://www.linformatique.org/resilier-youtube-premium-telecharger-videos-bug-pub/>
  - 2026-12-20 Partager YouTube Premium Famille ou Duo sans blocage de foyer <https://www.linformatique.org/partager-youtube-premium-famille-duo-regles-foyer/>
  - … 51 more: `python3 tools/plan_sweep.py <run-id> --items linformatique-org`
notes …rough its RSS feed (WordPress, dated items); article pages read with extract. A relay, so leads only: corroborate from the victim notice or A/B journalism. Promote to active after 3 contributing runs.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
73 article(s) an earlier fire's agents already saw are left out.
2026-12-20 23:20Z | zentralplus | zentralplus.ch | de | Eurostar von Cyberangriff betroffen → https://www.zentralplus.ch/news/eurostar-von-cyberangriff-betroffen-2919900/
2026-12-20 21:39Z | Walliser Zeitung | walliser-zeitung.ch | de | Cyberangriff auf Walliser IT-Dienstleister „JM Contactless Sàrl“ → https://walliser-zeitung.ch/cyberangriff-auf-walliser-it-dienstleister-jm-contactless-sa/
2026-12-20 21:39Z | Walliser Zeitung | walliser-zeitung.ch | de | Cyberangriff auf Schweizer IT-Dienstleister → https://walliser-zeitung.ch/cyberangriff-auf-walliser-it-dienstleister-jm-contactless-sa/
2026-12-20 18:38Z | imTicker | imticker.ch | de | Cyberangriff auf belgische Finanzbehörde betrifft 600’000 Menschen → https://imticker.ch/cyberangriff-auf-belgische-finanzbehoerde-betrifft-600000-menschen/
2026-12-20 17:56Z | Watson | watson.ch | fr | Libye: une cyberattaque a perturbé l'accès aux sites du gouvernement → https://www.watson.ch/fr/international/technologie/196647839-libye-une-cyberattaque-a-perturbe-l-acces-aux-sites-du-gouvernement
2026-12-20 17:54Z | 20 Minuten | 20min.ch | de | Echte Namen, falsche Mails: Das Risiko nach dem Walliser Datenleck (not among the 284 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-20 17:42Z | Watson | watson.ch | fr | Cyberattaques: Des données de voyageurs Eurostar sont menacées → https://www.watson.ch/fr/international/cybercrime/539354075-cyberattaques-des-donnees-de-voyageurs-eurostar-sont-menacees
2026-12-20 17:34Z | blue News | bluewin.ch | de | Hacker erbeuten Daten von Polizisten, Lehrern und Tunnelbetreiber → https://www.bluewin.ch/de/news/schweiz/hacker-erbeuten-daten-von-walliser-staatsangestellten-li.3721037
2026-12-20 17:26Z | Watson | watson.ch | fr | Belgique: les services de la poste sont perturbés par une cyberattaque → https://www.watson.ch/fr/international/cybercrime/692046780-belgique-les-services-de-la-poste-sont-perturbes-par-une-cyberattaque
2026-12-20 17:12Z | Blick | blick.ch | fr | Leclerc victime d'une cyberattaque: ses clients appelés à «la plus grande vigilance» → https://www.blick.ch/fr/monde/france/e-leclerc-une-cyberattaque-menace-les-donnees-clients/wx4yd7k
2026-12-20 17:10Z | Watson | watson.ch | fr | France: Les données de clients Leclerc ont été piratées (not among the 240 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-20 16:40Z | 24 Heures | 24heures.ch | fr | Eurostar victime d'une cyberattaque, vos données de voyage sont-elles touchées? → https://www.24heures.ch/eurostar-une-cyberattaque-compromet-les-donnees-de-passagers-978973645749
2026-12-20 16:00Z | DCOD Cybersécurité | dcod.ch | fr | Cybersécurité : 12 actualités majeures du 20 décembre 2026 (dont Akira) → https://dcod.ch/2026/12/20/cybersecurite-20-decembre-2026/
2026-12-20 14:44Z | Le Matin | lematin.ch | fr | Valais: des données sensibles de policiers et juges piratées → https://www.lematin.ch/story/nouvelles-cyberattaques-des-donnees-sensibles-de-policiers-et-de-juges-valaisans-piratees-103688839
2026-12-20 14:24Z | 20 Minuten | 20min.ch | fr | Cyberattaque: les hackers dérobent des données sensibles des fonctionnaires valaisans → https://www.20min.ch/fr/story/cyberattaque-le-dark-web-sait-presque-tout-des-fonctionnaires-valaisans-103688727
2026-12-20 14:22Z | 20 Minuten | 20min.ch | de | Cyberangriff im Wallis: Personalverband erstattet Strafanzeige → https://www.20min.ch/story/cyberangriff-im-wallis-hacker-erbeuten-sensible-daten-von-polizisten-und-richtern-103688828
2026-12-20 12:54Z | zentralplus | zentralplus.ch | de | Cyberangriff auf Staatsangestellte/VS → https://www.zentralplus.ch/news/cyberangriff-auf-staatsangestellte-vs-2919844/
2026-12-20 11:50Z | GMX | gmx.ch | de | Hackerangriff auf australisches Innenministerium
2026-12-20 10:51Z | 24 Heures | 24heures.ch | fr | Cyberattaque en Valais, des milliers de fonctionnaires voient leurs données dérobées → https://www.24heures.ch/cyberattaque-des-donnees-de-fonctionnaires-valaisans-derobees-156100348410
2026-12-20 10:32Z | rts.ch | rts.ch | fr | Cyberattaque en Valais : les données de fonctionnaires dérobées
2026-12-20 10:27Z | Watson | watson.ch | de | Cyberattacken: Rolex bestätigt Angriff +++ IBAN-Nummern bei Digitec-Partner erbeutet (not among the 240 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-20 09:22Z | GMX | gmx.ch | de | Cyberangriff auf IT-Dienstleister trifft Tausende Staatsangestellte
2026-12-20 09:21Z | SWI swissinfo.ch | swissinfo.ch | de | Cyberattacke im Wallis: Fast 20’000 E-Mail-Adressen gestohlen → https://www.swissinfo.ch/ger/cyberattacke-im-wallis%3a-fast-20%27000-e-mail-adressen-gestohlen/92573857
2026-12-20 09:01Z | Le Temps | letemps.ch | de | Daten von Tausenden Walliser Staatsangestellten bei Cyberangriff gestohlen → https://www.letemps.ch/de/schweiz/wallis/daten-von-tausenden-walliser-staatsangestellten-bei-cyberangriff-gestohlen
2026-12-20 08:41Z | SWI swissinfo.ch | swissinfo.ch | fr | Cyberattaque: données de fonctionnaires valaisans dérobées → https://www.swissinfo.ch/fre/cyberattaque%3a-donn%c3%a9es-de-fonctionnaires-valaisans-d%c3%a9rob%c3%a9es/92573708
2026-12-21 03:26Z | Allora! Italian Australian News | alloranews.com | it | Australia, attacco informatico al Dipartimento degli Affari Interni → https://alloranews.com/breaking/australia-attacco-informatico-al-dipartimento-degli-affari-interni/
2026-12-21 03:16Z | Zamin.uz | zamin.uz | de | Cyberangriff auf französische Bank: Schaden auf 220 Millionen Euro geschätzt
2026-12-21 03:04Z | Investing.com Deutsch | de.investing.com | de | Eurostar meldet Datenleck – Keine Zahlungsdaten kompromittiert
2026-12-21 02:40Z | Le Journal de Montréal | journaldemontreal.com | fr | ARTEX, CyberStrike AI : ces outils IA détournés qui facilitent et accélèrent les cyberattaques → https://www.journaldemontreal.com/2026/12/20/artex-cyberstrike-ai--ces-outils-ia-detournes-qui-facilitent-et-accelerent-les-cyberattaques
2026-12-21 02:07Z | Le Monde.fr | lemonde.fr | fr | Neuf personnes mises en examen après la cyberattaque au Crédit mutuel Arkéa, pour un préjudice estimé à « une centaine de millions d’euros » → https://www.lemonde.fr/societe/article/2026/12/21/neuf-personnes-mises-en-examen-apres-la-cyberattaque-au-credit-mutuel-arkea-pour-un-prejudice-estime-a-une-centaine-de-millions-d-euros_6823843_3224.html
2026-12-21 01:57Z | Vietnam.vn | vietnam.vn | de | Globale Cyberangriffe nehmen zu, und künstliche Intelligenz macht Hacker noch gefährlicher.
2026-12-21 01:55Z | Vietnam.vn | vietnam.vn | de | Hacker stahlen persönliche Daten von Polizisten und Richtern.
2026-12-21 01:51Z | shattered.io | shattered.io | de | Software AG Ransomware: 23 Mio. $ stammen aus 2020 → https://shattered.io/de/software-ag-ransomware-23-millionen-dollar-forderung-cl0p/
2026-12-21 01:46Z | FrenchBreaches | frenchbreaches.com | fr | Fnac, Back Market, Salt : leur spécialiste des assurances visé par une fuite de 450 000 données → https://frenchbreaches.com/blog/bolttech-piratage-fuite-donnees-fnac-back-market-salt
2026-12-21 01:31Z | KarloBag.eu | karlobag.eu | de | Cyberangriff in Südkorea: Daten von 80.839 Nutzern betroffen
2026-12-21 01:29Z | FrenchBreaches | frenchbreaches.com | fr | Le FBI mobilisé après le piratage d'un géant mondial des paiements utilisé par 175 000 commerçants → https://frenchbreaches.com/blog/csg-forte-piratage-cyberattaque-fbi-paiements
2026-12-21 01:27Z | nachrichten.fr | nachrichten.fr | de | Datenleck bei E.Leclerc – was Inhaber einer Kundenkarte jetzt tun können → https://nachrichten.fr/datenleck-bei-e-leclerc-was-inhaber-einer-kundenkarte-jetzt-tun-koennen/
2026-12-21 01:14Z | cedarnews.net | cedarnews.net | it | Eurostar conferma un cyberattacco all’app di un fornitore → https://cedarnews.net/italian/1313363/eurostar-4/
2026-12-21 01:14Z | cedarnews.net | cedarnews.net | de | Eurostar bestätigt Cyberangriff auf Dienstleister-App und warnt Fahrgäste → https://cedarnews.net/german/1313359/eurostar-2/
2026-12-21 01:05Z | Spiegel | spiegel.de | de | Eurostar: Bahnunternehmen meldet Datenleck bei Zulieferer → https://www.spiegel.de/wirtschaft/eurostar-bahnunternehmen-meldet-datenleck-bei-zulieferer-a-0ab2ba53-62cb-4d6a-8da2-17e5727ec878#ref=rss
2026-12-21 00:49Z | Vietnam.vn | vietnam.vn | de | Hacker haben rund 220 Millionen Euro von einer französischen Bank gestohlen. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-21 00:43Z | KarloBag.eu | karlobag.eu | de | Eurostar: Cyberangriff und mögliche Offenlegung von Daten
2026-12-21 00:43Z | www.prudencia.media | prudencia.media | fr | Une cyberattaque perturbe les services d’expédition de bpost
2026-12-21 00:40Z | www.prudencia.media | prudencia.media | fr | Une cyberattaque expose des données de clients d’E.Leclerc
2026-12-21 00:09Z | dpo partage | dpo-partage.fr | fr | Indemnisation fuite de données : pourquoi l'amende CNIL va à l'État et comment joue l'article 82 du RGPD → https://www.dpo-partage.fr/indemnisation-fuite-de-donnees-rgpd-article-82-amende-cnil/

# Victim channels behind covered incidents — 0 changed of 15 watched (0 seeded, 0 unreadable, 15 unchanged)

No victim page changed since an earlier fire read it. Nothing to triage here.

Home-region incident entries of the last 72 h that cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting (btee awhm developer hosting intrusion)
- 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack (transports publics lausannois cyberattack)
- 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data (sig geneve customer data theft)
- 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based (ti m cyberattack)
- 2026-12-19/university-of-basel-reports-theft-of-about-54-000-personal (university of basel universe portal data theft)

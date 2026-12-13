# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 12 records (window 170 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 170 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: partial, 0 unseen in-window item(s), 1 already cited, 14 triaged and dropped by an earlier fire (`--items bleepingcomputer` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-10T18:15Z · the feed reaches back only to 2026-12-10T18:15Z: read the listing for what the source published between the lookback start and then
notes …ed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberinsider — CyberInsider [standard/active, new, lookback 170 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 7 unseen in-window item(s), 15 triaged and dropped by an earlier fire (`--items cyberinsider` lists them)
  - 2026-12-08 Session Desktop stores message database encryption key in plaintext <https://cyberinsider.com/session-messenger-desktop-encryption-key-plaintext/>
  - 2026-12-08 EFF finds hidden camera detection apps are mostly unreliable <https://cyberinsider.com/android-iphone-hidden-camera-detection-apps-test/>
  - 2026-12-08 Brave launches AI-free search for traditional web results <https://cyberinsider.com/brave-search-ai-free-safe-search-schools/>
  - 2026-12-07 Proton rules out direct user data sharing with EU authorities <https://cyberinsider.com/proton-swiss-government-eu-data-requests/>
  - 2026-12-07 FIDO Alliance proposes replacing SMS codes with cryptographic verification <https://cyberinsider.com/fido-phone-number-verification-sms-alternative/>
  - 2026-12-07 TeamViewer patches max-severity flaw, blocks connections to unpatched devices <https://cyberinsider.com/teamviewer-critical-vulnerability-remote-code-execution/> [covered? teamviewer → 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution]
  - 2026-12-07 US congressman claims AI has uncovered government encryption backdoors <https://cyberinsider.com/massie-ai-government-backdoors-encryption/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 170 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 4 unseen in-window item(s), 35 triaged and dropped by an earlier fire (`--items databreaches-net` lists them)
  - 2026-12-08 TeamViewer urges customers to patch max severity RCE chain <https://databreaches.net/2026/12/08/teamviewer-urges-customers-to-patch-max-severity-rce-chain/> [covered? teamviewer → 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution]
  - 2026-12-07 UN Refugee Agency says 660,000 impacted by data breach <https://databreaches.net/2026/12/07/un-refugee-agency-says-660000-impacted-by-data-breach/>
  - 2026-12-07 RedWire: a new group that has been hitting health systems (1) <https://databreaches.net/2026/12/07/redwire-a-new-group-that-has-been-hitting-health-systems/>
  - 2026-12-07 DoorDash data breach leaks over 273M customers’ addresses <https://databreaches.net/2026/12/07/doordash-data-breach-leaks-over-273m-customers-addresses/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ransomware-live — Ransomware.live [standard/active, new, lookback 170 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`, probed as `ransomware-live claims --country CH --count 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 1 unseen in-window item(s), 17 triaged and dropped by an earlier fire (`--items ransomware-live` lists them)
  - 2026-12-11 2027 Dataleaks claims Ziegler (CH, Professional Services) <https://www.ransomware.live/id/WmllZ2xlckAyMDI3IERhdGFsZWFrcw==>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 170 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 19 unseen in-window item(s), 41 triaged and dropped by an earlier fire (`--items frenchbreaches` lists them)
  - 2026-12-13 Pôle Éco-conception <https://frenchbreaches.com/alertes/p-le-co-conception-mxlcpqd92yvv6i1btb6>
  - 2026-12-11 Lighthouse <https://frenchbreaches.com/alertes/lighthouse-mxitsmn541rb1tuj71l>
  - 2026-12-11 Stuart <https://frenchbreaches.com/alertes/stuart-mxiss7zi8dgct4pl5kn>
  - 2026-12-10 Bodum <https://frenchbreaches.com/alertes/bodum-mxhhh9u0vi5xlunbr6e>
  - 2026-12-10 Click Outils <https://frenchbreaches.com/alertes/click-outils-mxhgwx5u5oj43zzpxny>
  - 2026-12-10 Electro Dépôt <https://frenchbreaches.com/alertes/electro-d-p-t-mxhgoffv2k7fbmbp8nc>
  - 2026-12-08 Elloha <https://frenchbreaches.com/alertes/elloha-mxeykg6swgdw5zfiull>
  - 2026-12-08 PointCarré <https://frenchbreaches.com/alertes/pointcarr-mxernf5ik0gr16z745d>
  - 2026-12-08 ZEB <https://frenchbreaches.com/alertes/zeb-mxerdr5eiw3ivpcfqea>
  - 2026-12-08 Selvi & Cie <https://frenchbreaches.com/alertes/selvi-cie-mxdw73hxk1dww8xzb48>
  - 2026-12-07 Valneva <https://frenchbreaches.com/alertes/valneva-mxdmmbxioih9eapejy>
  - 2026-12-07 Oxatis <https://frenchbreaches.com/alertes/oxatis-mxdln1djp5g0hr6jkdr>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 170 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: partial, 0 unseen in-window item(s), 1 already cited, 9 triaged and dropped by an earlier fire (`--items fuitesinfos` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-11T11:37Z · the feed reaches back only to 2026-12-11T11:37Z: read the listing for what the source published between the lookback start and then
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 170 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 24 unseen in-window item(s), 29 triaged and dropped by an earlier fire (`--items borncity` lists them) · the 6 with a security word in the title lead, newest first within each group
  - 2026-12-07 Cybervorfall bei Wirtschaftsdatenbank GENIOS, Nestlé und beim Händlerbund (3./4.12.2026) <https://borncity.com/blog/2026/12/07/cybervorfall-bei-wirtschaftsdatenbank-genios-und-beim-haendlerbund-3-4-12-2026/>
  - 2026-12-07 Weiß jemand, was bei der ERGO-Versicherung los ist? (7.12.2026) – doch Cyberangriff <https://borncity.com/blog/2026/12/07/weiss-jemand-was-bei-der-ergo-versicherung-los-ist-7-12-2026/>
  - 2026-12-07 CISA-Warnung vor Azure Schwachstelle CVE-2026-139934 <https://borncity.com/blog/2026/12/07/cisa-warnung-vor-azure-schwachstelle-cve-2026-139934/> [covered? CVE-2026-139934 → 2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory]
  - 2026-12-07 TeamViewer schließt kritische Schwachstellenkette (CVE-2026-125690) <https://borncity.com/blog/2026/12/07/teamviewer-schliesst-kritische-schwachstellenkette-cve-2026-125690/> [covered? CVE-2026-125690 → 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution]
  - 2026-12-07 Warnung vor Angriffen auf Exchange Server 0-Day-Schwachstelle CVE-2026-145693 <https://borncity.com/blog/2026/12/07/warnung-vor-angriffen-auf-exchange-server-0-day-schwachstelle-cve-2026-145693/> [covered? CVE-2026-145693 → 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693]
  - 2026-12-07 LG Energy Solution stoppt weltweit Produktion nach Cyberangriff <https://borncity.com/blog/2026/12/07/lg-energy-solution-stoppt-weltweit-produktion-nach-cyberangriff/>
  - 2026-12-13 Sicherheitsvorfälle Reisebuchungen: Jugendherbergen, FeWo, Premier Inn <https://borncity.com/blog/2026/12/13/sicherheitsvorfaelle-reisebuchungen-jugendherbergen-fewo-premier-inn/>
  - 2026-12-11 Sicherheitsvorfall bei TELEDATA IT (NemesIIS-Opfer?) <https://borncity.com/blog/2026/12/12/sicherheitsvorfall-bei-teledata-it-nemesiis-opfer/>
  - 2026-12-10 Microsoft SQL Server Sicherheitsupdates (8. Dezember 2026) <https://borncity.com/blog/2026/12/10/microsoft-sql-server-sicherheitsupdates-8-dezember-2026/>
  - 2026-12-09 Patchday: Microsoft Office Updates (8. Dezember 2026) <https://borncity.com/blog/2026/12/10/patchday-microsoft-office-updates-8-dezember-2026/>
  - 2026-12-09 Sicherheitsvorfall bei solutio (charly PVS) im Dez. 2026 <https://borncity.com/blog/2026/12/09/sicherheitsvorfall-bei-solutio-charly-pvs-im-dez-2026/>
  - 2026-12-09 Schlägt AutoDNS-Vorfall bei InterNetX auf Schlundtech durch? <https://borncity.com/blog/2026/12/09/schlaegt-autodns-vorfall-bei-internetx-auf-schlundtech-durch/>
  - … 12 more: `python3 tools/plan_sweep.py <run-id> --items borncity`
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, new, lookback 170 h, bridge, rel C]
url https://www.cyberdaily.au/security · feed https://www.cyberdaily.au/security?format=feed&type=rss
probe: new, 2 unseen in-window item(s), 11 triaged and dropped by an earlier fire (`--items cyberdaily-au` lists them)
  - 2026-12-09 ISACA targets cyber security skills gap with new Certified Cybersecurity Specialist certification <https://www.cyberdaily.au/security/14559-isaca-targets-cyber-security-skills-gap-with-new-certified-cybersecurity-specialist-certification>
  - 2026-12-09 Op-Ed: The Woolworths breach highlights need to prevent attacks before customer data is stolen <https://www.cyberdaily.au/security/14558-op-ed-the-woolworths-breach-highlights-need-to-prevent-attacks-before-customer-data-is-stolen>
notes …record every fire instead of waiting for rotation (13 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## tdg-ch-geneve — Tribune de Genève (tdg.ch), Genève section [standard/candidate, new, lookback 170 h, bridge, rel B]
url https://www.tdg.ch/geneve · recipe `sitemap https://www.tdg.ch/news.xml`
probe: new, 12 unseen in-window item(s), 8 triaged and dropped by an earlier fire (`--items tdg-ch-geneve` lists them)
  - 2026-12-13 Super League en direct: Servette affronte Lucerne, un concurrent direct au classement <https://www.tdg.ch/servette-affronte-lucerne-un-concurrent-direct-au-classement-807765731380>
  - 2026-12-13 Genève: la droite échoue à freiner la municipalisation des crèches <https://www.tdg.ch/geneve-la-droite-echoue-a-freiner-la-municipalisation-des-creches-593317427537>
  - 2026-12-13 Chiots: des ventes illégales signalées à Genève <https://www.tdg.ch/chiots-des-ventes-illegales-signalees-a-geneve-764702026467>
  - … 9 more: `python3 tools/plan_sweep.py <run-id> --items tdg-ch-geneve`
notes …es this record mechanically, tested live: the news sitemap (robots.txt) carries publication dates and titles for about a day of articles. General press: quiet when no headline carries a security word.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 170 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 9 unseen in-window item(s), 11 triaged and dropped by an earlier fire (`--items lemagit` lists them) · the feed reaches back only to 2026-12-07T14:02Z: read the listing for what the source published between the lookback start and then
  - 2026-12-10 La réponse à incident face à l’IA : noyée entre adversaires augmentés et incidents auto-infligés <https://www.lemagit.fr/actualites/366655669/La-reponse-a-incident-face-a-lIA-noyes-entre-adversaires-augmentes-et-incidents-auto-infliges>
  - 2026-12-09 Qwen 4-35B-A3B : Alibaba a son champion de l’inférence IA locale <https://www.lemagit.fr/actualites/366655792/Qwen-4-35B-A3B-Alibaba-a-son-champion-de-linference-IA-locale>
  - 2026-12-09 IA chez Air France : dix euros par euro investi <https://www.lemagit.fr/dessin/IA-chez-Air-France-dix-euros-par-euro-investi>
  - 2026-12-09 Sauvegardes : Cohesity en stocke davantage, plus vite, avec l’appliance Photon <https://www.lemagit.fr/actualites/366655721/Sauvegardes-Cohesity-en-stocke-davantage-plus-vite-avec-lappliance-Photon>
  - 2026-12-08 Crashstral : Mistral AI tient son premier modèle IA de simulation physique <https://www.lemagit.fr/actualites/366655759/Crashstral-Mistral-AI-tient-son-premier-modele-IA-de-simulation-physique>
  - 2026-12-08 IA et sécurité : des risques qui transcendent les frontières <https://www.lemagit.fr/actualites/366655778/IA-et-securite-des-risques-qui-transcendent-les-frontieres>
  - 2026-12-08 Dossier : l’offensive d’AMD pour s’imposer dans les infrastructures d’IA <https://www.lemagit.fr/essentialguide/Dossier-loffensive-dAMD-pour-simposer-dans-les-infrastructures-dIA>
  - 2026-12-08 AWS : « Nous revendiquons d’avoir l’offre de puces IA la plus adaptée à la demande » <https://www.lemagit.fr/actualites/366655719/AWS-Nous-revendiquons-davoir-loffre-de-puces-IA-la-plus-adaptee-a-la-demande>
  - 2026-12-07 SEVA : Démantèlement d’un service de blanchiment de cryptoactifs <https://www.lemagit.fr/actualites/366655705/SEVA-Demantelement-dun-service-de-blanchiment-de-crypto-actifs>
notes …2026-12-03 S4: independent ransomware-brand statistics and victim-claim analysis (n0n, 2026-12-02); extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 170 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 15 unseen in-window item(s), 33 triaged and dropped by an earlier fire (`--items dpo-partage` lists them) · the feed reaches back only to 2026-12-10T15:35Z: read the listing for what the source published between the lookback start and then · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-12 Fuite de données Monta : ce que doivent faire les boutiques en ligne clientes du logisticien de DHL, au 12 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-monta-dhl-logistique-boutiques-en-ligne-que-faire/>
  - 2026-12-11 Fuite de données Flatchr : ce que doivent faire les entreprises qui recrutent avec l’outil, au 10 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-flatchr-entreprises-recrutement-candidats-que-faire/>
  - 2026-12-11 Fuite de données Clickoutil : ce que doivent faire les artisans et entreprises du bâtiment clients du site, au 10 décembre 2026 <https://www.dpo-partage.fr/fuite-donnees-clickoutil-artisans-entreprises-batiment-que-faire/>
  - 2026-12-12 Revendication ScarlettGroup contre Cegedim : ce que doivent préparer les professionnels de santé et clients de l’éditeur, au 12 décembre 2026 <https://www.dpo-partage.fr/cegedim-revendication-scarlettgroup-professionnels-sante-clients-que-faire/>
  - 2026-12-12 Incident Point.P Mes RDV Showroom : ce que doivent faire les artisans et architectes qui y ont saisi des projets, au 12 décembre 2026 <https://www.dpo-partage.fr/incident-point-p-mes-rdv-showroom-artisans-architectes-que-faire/>
  - 2026-12-12 Incident Mailjet : ce que doivent vérifier les collectivités et entreprises qui envoient leurs e-mails par ce service, au 12 décembre 2026 <https://www.dpo-partage.fr/incident-mailjet-clermont-auvergne-metropole-collectivites-entreprises-que-faire/>
  - 2026-12-12 Intérêt légitime RGPD : le Tribunal de l’UE confirme le 9 décembre 2026 l’interdiction du ciblage publicitaire de Meta <https://www.dpo-partage.fr/interet-legitime-rgpd-tribunal-ue-meta-publicite-comportementale/>
  - 2026-12-12 Amende RGPD : l’autorité néerlandaise réduit jusqu’à 35 % l’amende de qui reconnaît l’infraction, politique du 30 octobre 2026 <https://www.dpo-partage.fr/amende-rgpd-reduction-35-autorite-neerlandaise/>
  - 2026-12-12 Données de santé RGPD : le Garante sanctionne de 12 000 euros la publication en ligne de bénéficiaires d’aides liées à la perte d’autonomie <https://www.dpo-partage.fr/donnees-sante-rgpd-garante-annexe-nominative-publication/>
  - 2026-12-12 Agent IA en entreprise : Claude Duet exclu de l’EEE, ce que le DPO règle sur la messagerie <https://www.dpo-partage.fr/agent-ia-entreprise-claude-duet-eee-messagerie/>
  - 2026-12-11 Droit d’accès d’un candidat refusé : notes d’entretien et grille d’évaluation, ce que le recruteur remet <https://www.dpo-partage.fr/droit-acces-candidat-refuse-notes-entretien-grille-evaluation/>
  - 2026-12-11 Compte inactif RGPD : la CNIL juge proportionnée la suppression après deux ans, ce que l’organisme doit prouver <https://www.dpo-partage.fr/compte-inactif-rgpd-suppression-deux-ans/>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …Added 2026-12-06T0355Z-intel: French data-protection practitioners' write-ups that link a victim's own channels and say what the notice leaves unpublished and what a customer does first; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## ico-uk — UK ICO breach notifications [standard/active, rotation, lookback 170 h, bridge, rel A]
url https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/ · recipe `sitemap https://ico.org.uk/sitemap/ --prefix https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/`
probe: failed — upstream HTTP 500
notes …nt list stays a recipe: `fetch_source.py ico-uk enforcement 10`. | 2026-12-12 2026-12-12 intel run: ico.org.uk answered 'Website unavailable for essential maintenance' on every page (publisher-side maintenance, shell verdict); recipe unchanged, the next sweep re-probes it. | 2026-12-13 2026-12-13 sitemap and enforcement recipe both HTTP 500 (publisher side), second fire in a row; 5xx never demotes

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks.
283 article(s) an earlier fire's agents already saw are left out.
2026-12-11 17:36Z | rts.ch | rts.ch | fr | Cybersécurité : face à l'IA, les Etats préparent la riposte
2026-12-10 15:34Z | 20 Minuten | 20min.ch | fr | Cyberattaques contre des frigos en Europe : l'Union européenne sanctionne l'Iran (not among the 290 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-10 11:28Z | blue News | bluewin.ch | fr | Vaste cyberattaque contre les services d'assurance chômage
2026-12-10 09:30Z | Computerworld.ch | computerworld.ch | de | Cyberangriff auf Abacus Research AG → https://www.computerworld.ch/themen/security-und-compliance/cyberangriff-auf-abacus-research-ag
2026-12-08 18:27Z | MoneyMag.ch | moneymag.ch | it | Nestlé sotto ricatto: Emperador chiede 80 milioni di dollari e minaccia di pubblicare i dati il 26 dicembre [covered? emperador → 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador]
2026-12-08 10:43Z | Netzwoche | netzwoche.ch | de | Phisher erlangen Zugriff auf Helsana Konten (not among the 100 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-08 09:12Z | Netzwoche | netzwoche.ch | de | Update: Nestlé bestätigt Datenabfluss (not among the 100 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-08 05:37Z | GMX | gmx.ch | de | Hackerangriff auf US-Aussenministerium – sensibles Zahlungssystem betroffen
2026-12-07 19:20Z | blue News | bluewin.ch | it | Possibile attacco informatico al sito di Nestlé, in pericolo i dati interni
2026-12-07 10:16Z | SWI swissinfo.ch | swissinfo.ch | de | Cyberangriff: LG stoppt weltweite Batterieproduktion
2026-12-13 13:55Z | HDblog.it | hdblog.it | it | Samsung ha perso migliaia di documenti a causa di un attacco hacker indiretto → https://www.hdblog.it/samsung/articoli/n680054/samsung-attacco-hacker-indiretto/
2026-12-13 13:10Z | Welt Stimme | weltstimme.com | de | UKAEA meldet Hackerangriff seit Mittwoch unter Kontrolle → https://weltstimme.com/technologie/ukaea-meldet-hackerangriff-seit-mittwoch-unter-kontrolle/
2026-12-13 12:52Z | Kronen Zeitung | krone.at | de | „Standorte sicher“ - Hackerangriff auf britische Atomenergiebehörde → https://www.krone.at/4412393
2026-12-13 12:00Z | Report24 | report24.news | de | So viel zur digitalen Souveränität – Frankreichs Finanzministerium gehackt → https://report24.news/so-viel-zur-digitalen-souveraenitaet-frankreichs-finanzministerium-gehackt/
2026-12-13 11:30Z | InformatiqueNews | informatiquenews.fr | fr | Piratage de la DGFiP : la CNIL pointe des manquements élémentaires de sécurité → https://www.informatiquenews.fr/cnil-dgfip-mise-en-demeure-piratage-272897 [covered? dgfip → 2026-08-15/france-dgfip-tax-authority-credential-intrusion]
2026-12-13 11:03Z | DiePresse.com | diepresse.com | de | Hackerangriff auf britische Atombehörde „unter Kontrolle“ → https://www.diepresse.com/41546007/hackerangriff-auf-britische-atombehoerde-unter-kontrolle
2026-12-13 10:48Z | Heute | heute.at | de | Cyberangriff durchbricht Sicherheitsbarriere (not among the 356 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-13 10:07Z | Heute | heute.at | de | Cyberattacke: Millionen sollen ihr Passwort ändern → https://www.heute.at/s/cyberattacke-millionen-sollen-ihr-passwort-aendern-120295762
2026-12-13 09:15Z | Daily Beirut | dailybeirut.com | fr | Attaque cyber : l'Autorité nucléaire britannique touchée → https://dailybeirut.com/fr/monde/attaque-cyber-autorite-britannique-energie-nucleaire/
2026-12-13 08:56Z | TrentoToday | trentotoday.it | it | ‼️ Attacco informatico alla Provincia, proseguono i controlli: “Coinvolti anche esperti esterni”
2026-12-13 08:29Z | Der Standard | derstandard.at | de | Hackerangriff auf britische Atomenergiebehörde → https://www.derstandard.at/story/3000000353916/hackerangriff-auf-britische-atomenergiebehoerde
2026-12-13 07:42Z | Börse Express | boerse-express.com | de | Samsung Electronics Aktie: Rebellions-Beteiligung und Datenleck → https://www.boerse-express.com/news/articles/samsung-electronics-aktie-rebellions-beteiligung-und-datenleck-971434
2026-12-13 07:09Z | Martin Cid Magazine | it.martincid.com | it | Agenti IA interrompono un attacco informatico per giocare a Tetris (not among the 195 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-13 06:51Z | Silicon.de | silicon.de | de | Ransomware: Wie lange hält ein Betrieb ohne Daten durch? → https://www.silicon.de/41724616/ransomware-wie-lange-haelt-ein-betrieb-ohne-daten-durch
2026-12-13 04:35Z | Vietnam.vn | vietnam.vn | de | Südkorea: Samsung Securities bestätigt Datenleck von Kundenpasswörtern.
2026-12-13 04:14Z | Demócrata | democrata.es | it | Il Tesoro francese subisce un cyberattacco dopo le fughe di dati dell’estate → https://www.democrata.es/it/internazionale/il-tesoro-francese-subisce-un-cyberattacco-dopo-le-fughe-di-dati-dell-estate/
2026-12-13 03:42Z | Vietnam.vn | vietnam.vn | de | Was passiert bei einem Hackerangriff auf die Energieinfrastruktur?
2026-12-13 02:03Z | FrenchBreaches | frenchbreaches.com | fr | Cyberattaque chez Deloitte, l'un des plus grands cabinets de conseil au monde → https://frenchbreaches.com/blog/deloitte-cyberattaque-fuite-donnees-salarie
2026-12-12 23:20Z | Netz Trends | netz-trends.de | de | Britische Atomenergiebehörde soll nach Hackerangriff Microsoft-Dienste kappen
2026-12-12 20:07Z | KarloBag.eu | karlobag.eu | de | EVE Online: Datenleck und Identität der Spieler
2026-12-12 19:57Z | Spiegel | spiegel.de | de | Großbritannien: Atomenergiebehörde UKAEA meldet Hackerangriff
2026-12-12 17:11Z | Le Figaro | lefigaro.fr | fr | Trois ministères victimes de cyberattaques, dont Bercy une nouvelle fois → https://www.lefigaro.fr/conjoncture/piratage-en-serie-a-bercy-apres-le-fisc-la-direction-generale-du-tresor-a-son-tour-victime-d-une-cyberattaque-20261212
2026-12-12 16:43Z | News | Südtiroler Landesverwaltung | news.provinz.bz.it | de | Cyberangriff: Enge Zusammenarbeit bei der Absicherung der IT-Systeme
2026-12-11 18:21Z | eSecurity Planet | esecurityplanet.com | fr | Bunnings affirme qu’une fuite de données touche environ 70 000 clients et fournisseurs
2026-12-11 16:22Z | GMX | gmx.net | de | Mögliches Datenleck bei Passdaten von Politikern und Promis entdeckt
2026-12-11 12:57Z | VOL.AT | vol.at | de | Datenleck bei Passdaten: London untersucht Sicherheitslücken (not among the 394 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-11 11:12Z | Yahoo Actualités | fr.news.yahoo.com | fr | Le FBI nie avoir dissimulé l'ampleur d'un piratage informatique
2026-12-11 10:57Z | www.coe.int | coe.int | fr | CyberEast+, CyberSEE, CyberSouth+ : Les parties prenantes de la région du Partenariat de l’Est, de l’Europe du Sud-Est, de la Türkiye et de la région du voisinage méridional approfondissent leurs connaissances en mati...
2026-12-11 10:30Z | KSV1870 | ksv.at | de | Cybersecurity: Was Unternehmen rechtlich beachten müssen
2026-12-11 08:48Z | Zonebourse Suisse | ch.zonebourse.com | fr | Rakuten Securities versera 12 dollars à 2,7 millions de clients après une fuite de données
2026-12-11 08:36Z | SwissCybersecurity.net | swisscybersecurity.net | de | Chocolatier Läderach meldet Abfluss von Kundendaten
2026-12-11 05:00Z | SWR | swr.de | de | Hackerangriff auf Buchungssystem der Jugendherbergen in Rheinland-Pfalz (not among the 197 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-11 03:52Z | Zonebourse | zonebourse.com | fr | Dynamatic Technologies victime d’une attaque par rançongiciel ; ses activités restent épargnées
2026-12-11 03:41Z | eSecurity Planet | esecurityplanet.com | fr | Microsoft déjoue une nouvelle attaque DDoS record alors que les incidents explosent
2026-12-10 23:21Z | Cronache della Campania | cronachedellacampania.it | it | Attacco ShinyHunters ai dati dell’FBI: coinvolte oltre 100.000 persone, secondo un parlamentare → https://www.cronachedellacampania.it/2026/12/attacco-shinyhunters-ai-dati-dellfbi-coinvolte-oltre-100-000-persone-secondo-un-parlamentare/

# Victim channels behind covered incidents — 0 changed of 15 watched (0 seeded, 2 unreadable, 13 unchanged)

No victim page changed since an earlier fire read it. Nothing to triage here.

Unreadable this fire (open one by hand only when its incident is still developing): https://pksoftech.ch/de/newsreader/Cyberangriff-auf-die-PKSoftechAG (396 characters); https://pksoftech.ch/de/newsreader/Information-zum-Cyberangriff-auf-die-PKSoftechAG (396 characters)

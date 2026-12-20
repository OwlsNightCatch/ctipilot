# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 11 records (window 168 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries (its parenthesis: whether the entry cites this publisher, and whether the item is dated after the entry's last update, v4.122): open it only when its title promises a development the entry lacks, which an uncited publisher or a later date makes likely (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 168 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: partial, 0 unseen in-window item(s), 15 triaged and dropped by an earlier fire (`--items bleepingcomputer` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-17T11:38Z · the feed reaches back only to 2026-12-17T11:38Z: read the listing for what the source published between the lookback start and then
notes …ed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cyberinsider — CyberInsider [standard/active, new, lookback 168 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 1 unseen in-window item(s), 21 triaged and dropped by an earlier fire (`--items cyberinsider` lists them)
  - 2026-12-20 Yazio data breach impacts 26.5 million users, exposes health data <https://cyberinsider.com/yazio-data-breach-26-million-users/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ransom-isac — Ransom-ISAC [standard/active, new, lookback 168 h, bridge, rel C]
url https://ransom-isac.org/blog/ · feed https://ransom-isac.org/feed.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-15 From Cobalt Strike hunting for BeaconBeagle to Emperador ransomware <https://ransom-isac.org/blog/emperador-ransomware/> [covered? emperador → 2026-12-10/nestle-investigates-an-incident-claimed-by-emperador (publisher not cited, dated after its last update)]
notes …record every fire instead of waiting for rotation (38 dated items, newest 2026-11-17). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 168 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 29 unseen in-window item(s), 1 already cited, 30 triaged and dropped by an earlier fire (`--items frenchbreaches` lists them) · the feed reaches back only to 2026-12-17T23:01Z: read the listing for what the source published between the lookback start and then
  - 2026-12-20 Syndex (via Flatchr) <https://frenchbreaches.com/alertes/syndex-via-flatchr-mxvwhkdax7vc1iu80i>
  - 2026-12-20 Unis-Cité <https://frenchbreaches.com/alertes/unis-cit-mxvv49h1ke0rfd80pso>
  - 2026-12-20 Eurostar <https://frenchbreaches.com/alertes/eurostar-mxvu0jwi0nmwai30>
  - 2026-12-20 Miason Thiriet (via Flatchr) <https://frenchbreaches.com/alertes/miason-thiriet-via-flatchr-mxvuqw17pxtkswx1mhs>
  - 2026-12-19 bpost <https://frenchbreaches.com/alertes/bpost-mxusjj5x3t2ohv4dnme>
  - 2026-12-19 Wylson et Fuchsia Paris (via Arobases) <https://frenchbreaches.com/alertes/wylson-et-fuchsia-paris-via-arobases-mxujm7l8wugags9jnu>
  - 2026-12-19 Challenge Diffusion (via Arobases) <https://frenchbreaches.com/alertes/challenge-diffusion-via-arobases-mxujbn596t0znbil2we>
  - 2026-12-19 Bijouterie Salam (via Arobases) <https://frenchbreaches.com/alertes/bijouterie-salam-via-arobases-mxuj2f125stfb38qa88>
  - 2026-12-19 Institut scientifique de service public (ISSeP) <https://frenchbreaches.com/alertes/institut-scientifique-de-service-public-issep-mxuiedhyc01jzgoka4q>
  - 2026-12-19 Solidaris Brabant <https://frenchbreaches.com/alertes/solidaris-brabant-mxuffqouxgyjsb2unm>
  - 2026-12-19 Transa <https://frenchbreaches.com/alertes/transa-mxufe0f7hll5ueevn1h>
  - 2026-12-19 Rolex <https://frenchbreaches.com/alertes/rolex-mxuee6owgxjj0jyro1v>
  - … 17 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes … search (see tio-ch-attacco-informatico recipe). | 2026-12-02 (platform review, from the 2026-12-02T0355Z-intel recipe notes): alert pages now meet an anti-bot interstitial on extract and the raw bridge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/active, new, lookback 168 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: partial, 0 unseen in-window item(s), 10 triaged and dropped by an earlier fire (`--items fuitesinfos` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-19T15:40Z · the feed reaches back only to 2026-12-19T15:40Z: read the listing for what the source published between the lookback start and then
notes … listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories. | 2026-12-13 (2026-12-13T0356Z-intel): promoted candidate to active, cited by published entries from 3 distinct runs (latest 2026-12-05T0355Z-intel; sources.promotion_due)

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 168 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 2 unseen in-window item(s), 50 triaged and dropped by an earlier fire (`--items borncity` lists them)
  - 2026-12-20 Sicherheits-News – Sammelbeitrag zum 20.12.2026 (Hugendubel, asgoodasnew, etc.) <https://borncity.com/blog/2026/12/20/sicherheits-news-sammelbeitrag-zum-20-12-2026/>
  - 2026-12-17 Azure Storage Probleme vom 13.12.2026 durch eigene Sicherheitsscans <https://borncity.com/blog/2026/12/18/azure-storage-probleme-vom-13-12-2026-durch-eigene-sicherheitsscans/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, new, lookback 168 h, bridge, rel C]
url https://www.cyberdaily.au/security · feed https://www.cyberdaily.au/security?format=feed&type=rss
probe: new, 1 unseen in-window item(s), 12 triaged and dropped by an earlier fire (`--items cyberdaily-au` lists them)
  - 2026-12-14 The year in review: Top 5 Op-Eds of 2026 <https://www.cyberdaily.au/security/14580-the-year-in-review-top-5-op-eds-of-2026>
notes …record every fire instead of waiting for rotation (13 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 168 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/`
probe: new, 2 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  JUSTIN TIMBERLAKE <https://www.tio.ch/temi/justin-timberlake>
  -  SETTIMANA BIANCA <https://www.tio.ch/temi/settimana-bianca>
notes …set so the planner probes this record mechanically, tested live: the topic page's links read as an undated sitemap: after the first read only new links show, every article of the topic being on point.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 168 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 27 unseen in-window item(s), 21 triaged and dropped by an earlier fire (`--items dpo-partage` lists them) · the feed reaches back only to 2026-12-17T03:05Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-20 Cegedim : anatomie de la plus grave fuite de données médicales jamais documentée en France <https://www.dpo-partage.fr/cegedim-anatomie-de-la-plus-grave-fuite-de-donnees-medicales-jamais-documentee-en-france-2/>
  - 2026-12-20 Copie passeport : ce que la banque peut copier, et les pages de visas qu’elle laisse de côté <https://www.dpo-partage.fr/copie-passeport-banque-minimisation-rgpd/>
  - 2026-12-17 Dossier médical incomplet ou avec les pièces d’un autre patient : ce que doit faire l’organisme qui l’a remis <https://www.dpo-partage.fr/dossier-medical-incomplet-pieces-autre-patient-2/>
  - 2026-12-17 Incident Aena : que vérifier dans vos fichiers de stationnement ? <https://www.dpo-partage.fr/incident-aena-donnees-stationnement/>
  - 2026-12-17 Muse Video 2 : pourquoi la non-conservation ne suit pas la vidéo <https://www.dpo-partage.fr/muse-video-2-meta-conservation-donnees/>
  - 2026-12-17 Incident Yotpo chez reMarkable : ce que doit faire une boutique en ligne qui confie ses avis clients à un prestataire, au 17 décembre 2026 <https://www.dpo-partage.fr/incident-yotpo-remarkable-notification-clients-boutiques-en-ligne-que-faire/>
  - 2026-12-17 Incident ReviewPro : ce que doivent faire les hôtels après les faux messages WhatsApp de réservation, au 17 décembre 2026 <https://www.dpo-partage.fr/incident-reviewpro-hotels-faux-messages-whatsapp-reservations-que-faire/>
  - 2026-12-17 Intrusion chez GESBAC : ce que doivent faire les collectivités qui gèrent la collecte de leurs déchets avec ce logiciel, au 17 décembre 2026 <https://www.dpo-partage.fr/intrusion-gesbac-logiciel-collecte-dechets-collectivites-que-faire/>
  - 2026-12-17 Parrainage et RGPD : peut-on écrire à l’ami dont un client a saisi l’adresse e-mail ? <https://www.dpo-partage.fr/parrainage-et-rgpd-adresse-email-ami-cnil/>
  - 2026-12-17 Données d’infraction RGPD : le CEPD limite l’article 10 aux procédures pénales le 16 décembre 2026, ce qui change pour les signalements <https://www.dpo-partage.fr/donnees-infraction-rgpd-article-10-avis-cepd/>
  - 2026-12-17 Responsable de traitement RGPD : le Garante requalifie le 7 octobre 2026 deux partenaires désignés sous-traitants l’un de l’autre <https://www.dpo-partage.fr/responsable-de-traitement-rgpd-partenaires-garante-poste-deutsche-bank/>
  - 2026-12-17 Décision d’adéquation RGPD : la Corée du Sud revue par le CEPD le 11 novembre 2026, une loi plus proche du RGPD <https://www.dpo-partage.fr/decision-adequation-rgpd-coree-du-sud-cepd-reexamen/>
  - … 15 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …Added 2026-12-06T0355Z-intel: French data-protection practitioners' write-ups that link a victim's own channels and say what the notice leaves unpublished and what a customer does first; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## linformatique-org — Linformatique.org [standard/candidate, new, lookback 168 h, rss, rel C]
url https://www.linformatique.org · feed https://www.linformatique.org/feed/
probe: new, 80 unseen in-window item(s) · the feed reaches back only to 2026-12-19T05:20Z: read the listing for what the source published between the lookback start and then · the 17 with a security word in the title lead, newest first within each group
  - 2026-12-20 Mitel MiCollab visé par CVE-2026-146859, faille exploitée en masse <https://www.linformatique.org/mitel-micollab-cve-2026-146859-misa-2026-0015-cisa-kev/> [covered? CVE-2026-146859 → 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities (publisher not cited, dated after its last update); mitel micollab → 2026-11-18/mitel-micollab-misa-2026-0012-awv-unauth-command-injection (publisher not cited, dated after its last update)]
  - 2026-12-20 L’énergéticien suisse Axpo touché par une cyberattaque ciblée <https://www.linformatique.org/axpo-cyberattaque-suisse-ofcs-agents-ia-electricite/>
  - 2026-12-20 PSN piraté via le support, même avec la double authentification <https://www.linformatique.org/playstation-network-psn-piratage-support-2fa-passkey-spawnpoiint/>
  - 2026-12-20 HashiCorp détaille la faille CI ayant coupé HCP Terraform six jours <https://www.linformatique.org/hashicorp-hcsec-2026-64-faille-ci-hcp-terraform-six-jours/> [covered? hashicorp → 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed (publisher not cited, dated after its last update)]
  - 2026-12-20 Drupal corrige CVE-2026-154269 dans JSON:API après des attaques <https://www.linformatique.org/drupal-cve-2026-154269-json-api-sa-core-2026-020/> [covered? CVE-2026-154269 → 2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access (publisher not cited, dated after its last update)]
  - 2026-12-20 Barracuda ESG visé par CVE-2026-151754, échéance CISA ce jour <https://www.linformatique.org/barracuda-esg-cve-2026-151754-acces-root-cisa-20-decembre/> [covered? CVE-2026-151754 → 2026-12-17/cve-2026-151754-barracuda-email-security-gateway (publisher not cited, dated after its last update)]
  - 2026-12-20 L’ISSeP paralysé en Belgique après une cyberattaque INC Ransom <https://www.linformatique.org/issep-belgique-cyberattaque-inc-ransom-200-go/>
  - 2026-12-20 Alberta victime d’une fuite visant 350 000 résidents <https://www.linformatique.org/alberta-cyberattaque-fuite-donnees-350000-residents/>
  - 2026-12-19 Transa frappé par une cyberattaque sur ses données clients <https://www.linformatique.org/transa-cyberattaque-suisse-donnees-clients-cartes-cadeaux/>
  - 2026-12-19 Rolex touché par une cyberattaque exposant des données clients <https://www.linformatique.org/rolex-cyberattaque-geneve-fuite-donnees-clients-suisse/>
  - 2026-12-19 E.Leclerc touché par une fuite sur ses cartes de fidélité <https://www.linformatique.org/eleclerc-cyberattaque-fuite-donnees-cartes-fidelite/>
  - 2026-12-19 Comprendre la confidentialité, les photos et la mémoire ChatGPT <https://www.linformatique.org/confidentialite-photos-memoire-donnees-chatgpt/>
  - … 68 more: `python3 tools/plan_sweep.py <run-id> --items linformatique-org`
notes …rench-language IT-security news relay that carries Swiss public-transport and retail incidents (tl Lausanne, Digitec Galaxus) a day before the wire services, quoting the victims' own notices. Reads through its RSS feed (WordPress, dated items); article pages read with extract. A relay, so leads only: corroborate from the victim notice or A/B journalism. Promote to active after 3 contributing runs.

## ico-uk — UK ICO breach notifications [standard/active, rotation, lookback 168 h, api, rel A]
url https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/ · recipe `ico 1 --feed`, probed as `ico 1 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: failed — ico: upstream HTTP 403 for https://ico.org.uk/api/search
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes … API (25 dated items a page, about five weeks), and the planner probes it. Item pages read with extract. | 2026-12-13 2026-12-13 platform review, later: the ico recipe reads both listings through the API by default, news and blogs plus the enforcement actions (reprimands and notices to public bodies among them), merged by date. ico-uk enforcement falls back to the same API while the sitemap fails.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks. The parenthesis says whether the entry cites the publisher and whether the article is dated after the entry's last update: an uncited publisher or a later date is where a development hides.
272 article(s) an earlier fire's agents already saw are left out.
2026-12-20 13:46Z | GMX | gmx.ch | de | Cyberangriff auf IT-Dienstleister trifft Tausende Staatsangestellte
2026-12-20 10:51Z | 24 Heures | 24heures.ch | fr | Cyberattaque en Valais, des milliers de fonctionnaires voient leurs données dérobées → https://www.24heures.ch/cyberattaque-des-donnees-de-fonctionnaires-valaisans-derobees-156100348410
2026-12-20 10:06Z | Watson | watson.ch | fr | Valais: les données de milliers de fonctionnaires dérobées → https://www.watson.ch/fr/suisse/technologie/851440741-valais-les-donnees-de-milliers-de-fonctionnaires-derobees
2026-12-20 09:41Z | Corriere del Ticino | cdt.ch | it | Ciberattacco in Vallese, rubati i dati di migliaia di funzionari
2026-12-20 09:01Z | Le Temps | letemps.ch | fr | Des données de milliers de fonctionnaires valaisans dérobées lors d’une cyberattaque → https://www.letemps.ch/suisse/valais/des-donnees-de-milliers-de-fonctionnaires-valaisans-derobees-lors-d-une-cyberattaque
2026-12-20 08:41Z | SWI swissinfo.ch | swissinfo.ch | fr | Cyberattaque: données de fonctionnaires valaisans dérobées → https://www.swissinfo.ch/fre/cyberattaque%3a-donn%c3%a9es-de-fonctionnaires-valaisans-d%c3%a9rob%c3%a9es/92573708
2026-12-19 12:42Z | Le Temps | letemps.ch | it | Rolex, ultima vittima di un'ondata senza precedenti di furti di dati che sta travolgendo la Svizzera → https://www.letemps.ch/it/cyber/cybersicurezza/rolex-ultima-vittima-di-un-ondata-senza-precedenti-di-furti-di-dati-che-sta-travolgendo-la-svizzera
2026-12-19 10:25Z | Blick | blick.ch | de | Bei Rolex hakt das Uhrwerk: Unbekannter zapft Daten ab (not among the 460 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-19 09:59Z | Watson | watson.ch | de | Cyberattacken: Rolex bestätigt Angriff +++ IBAN-Nummern bei Digitec-Partner erbeutet (not among the 235 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-18 15:31Z | St. Galler Tagblatt | tagblatt.ch | de | Hackerangriffe auf Schweizer Firmen häufen sich
2026-12-18 15:31Z | Badener Tagblatt | badenertagblatt.ch | de | Hackerangriffe auf Schweizer Firmen häufen sich
2026-12-18 15:31Z | Aargauer Zeitung | aargauerzeitung.ch | de | Hackerangriffe auf Schweizer Firmen häufen sich
2026-12-18 15:31Z | Nidwaldner Zeitung | nidwaldnerzeitung.ch | de | Hackerangriffe auf Schweizer Firmen häufen sich
2026-12-18 15:31Z | Zofinger Tagblatt | zofingertagblatt.ch | de | Hackerangriffe auf Schweizer Firmen häufen sich
2026-12-18 09:01Z | blue News | bluewin.ch | it | Galaxus di nuovo coinvolto in una fuga di dati dopo un attacco informatico contro una società partner
2026-12-16 07:03Z | blue News | bluewin.ch | de | Nach Cyberangriff: Woolworths-Onlinedienste bis Neujahr offline
2026-12-20 13:49Z | Euronews.com | fr.euronews.com | fr | Le ministère australien de l'Intérieur victime d'une cyberattaque → https://fr.euronews.com/2026/12/20/le-ministere-australien-de-linterieur-victime-dune-cyberattaque
2026-12-20 13:44Z | FrenchBreaches | frenchbreaches.com | fr | Syndex : fuite de données après le piratage de Flatchr → https://frenchbreaches.com/alertes/syndex-cyberattaque-flatchr-fuite-donnees-candidats-recrutement-mxvwhkdax7vc1iu80i
2026-12-20 13:00Z | Challenges | challenges.fr | fr | Chute de la valeur et vulnérabilité croissante au piratage par l’intelligence artificielle : le bitcoin est-il mort pour de bon ? → https://www.challenges.fr/argent-et-placements/chute-de-la-valeur-et-vulnerabilite-croissante-au-piratage-par-lintelligence-artificielle-le-bitcoin-est-il-mort-pour-de-bon_647716
2026-12-20 12:51Z | Cyberattaque.org | cyberattaque.org | fr | Maison Thiriet : des données RH exposées après une cyberattaque
2026-12-20 12:33Z | FrenchBreaches | frenchbreaches.com | fr | Eurostar : fuite de données après le piratage d’un prestataire → https://frenchbreaches.com/alertes/la-clusaz-cyberattaque-fuite-donnees-forfaits-ski-e-liberty-mxuxms46anafbd94ejs
2026-12-20 12:19Z | MarketScreener Italia | it.marketscreener.com | it | Un attacco informatico interrompe il funzionamento dei siti web istituzionali libici
2026-12-20 12:10Z | FrenchBreaches | frenchbreaches.com | fr | Maison Thiriet : fuite de données après le piratage de Flatchr → https://frenchbreaches.com/alertes/maison-thiriet-cyberattaque-fuite-donnees-flatchr-mxvuqw17pxtkswx1mhs
2026-12-20 11:57Z | Le Soir | lesoir.be | fr | « Une fuite particulièrement sensible » : les données de fonctionnaires suisses dérobées → https://www.lesoir.be/789476/article/2026-12-20/une-fuite-particulierement-sensible-les-donnees-de-fonctionnaires-suisses
2026-12-20 11:26Z | Il Giornale d'Italia | ilgiornaleditalia.it | it | Hacker del gruppo 2027 Dataleaks colpiscono studio legale Chiomenti: rubati documenti riservati e valutazioni fiscali → https://www.ilgiornaleditalia.it/news/cronaca/846043/hacker-del-gruppo-2027-dataleaks-colpiscono-studio-legale-chiomenti-rubati-documenti-riservati-e-valutazioni-fiscali.html
2026-12-20 11:15Z | Vietnam.vn | vietnam.vn | it | Gli attacchi informatici basati sull'intelligenza artificiale sono in aumento e stanno mettendo a dura prova le aziende di sicurezza informatica. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-20 10:47Z | Mobilicites.com | mobilicites.com | fr | Cyberattaque sur Renfe : Données d'usagers compromises → https://www.mobilicites.com/renfe-confrontee-a-une-cyberattaque-coordonnees-et-mots-de-passe-d-usagers-compromis.html
2026-12-20 10:37Z | Vietnam.vn | vietnam.vn | fr | Les cyberattaques alimentées par l'IA sont en hausse, submergeant les entreprises de cybersécurité. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-20 10:13Z | Il Tempo | iltempo.it | it | Cybersicurezza, l’ondata di attacchi informatici guidati dall’Ia che paralizza le aziende → https://www.iltempo.it/news/attualita/cybersicurezza-londata-di-attacchi-informatici-guidati-dallia-che-paralizza-le-aziende/
2026-12-20 09:53Z | Libération | liberation.fr | fr | Le groupe E. Leclerc victime d’une cyberattaque visant les données des clients de son programme de fidélité → https://www.liberation.fr/economie/economie-numerique/le-groupe-e-leclerc-victime-dune-cyberattaque-visant-les-donnees-des-clients-de-son-programme-de-fidelite-20261220_2C2G2QXIEJGW5IWLC27B74IZ3M/
2026-12-20 09:31Z | Linternaute.com | linternaute.com | fr | Piratage Leclerc : qui sont les clients concernés et quelles données ont été volées ? → https://www.linternaute.com/actualite/societe/11320643-piratage-leclerc-qui-sont-les-clients-concernes-et-quelles-donnees-ont-ete-volees/
2026-12-20 09:00Z | Radio-Canada | ici.radio-canada.ca | fr | Risque de cyberattaque : « Ce n’est pas une catastrophe, mais on doit se préparer » → https://ici.radio-canada.ca/article/info/2308638/cyberattaque-danger-trousse-urgence-securite
2026-12-20 08:45Z | IVG.it | ivg.it | it | Attacco hacker, il caso ASL2: quanto valgono i trigliceridi di un savonese?
2026-12-20 08:30Z | Le Figaro | lefigaro.fr | fr | «Un braquage d’un genre nouveau» : le préjudice du piratage de Crédit Mutuel Arkéa estimé à 220 millions d’euros, plus du double de l’estimation initiale → https://www.lefigaro.fr/societes/un-braquage-d-un-genre-nouveau-le-prejudice-du-piratage-de-credit-mutuel-arkea-estime-a-220-millions-d-euros-plus-du-double-de-l-estimation-initiale-20261220
2026-12-20 08:20Z | RTL Info | rtl.be | fr | Rayons vides, les postes et les banques touchées : ce pays est visé par de nombreuses cyberattaques, les habitants inquiets → https://www.rtl.be/actu/monde/international/rayons-vides-les-postes-et-les-banques-touchees-ce-pays-est-vise-par-de/2026-12-20/article/810527
2026-12-20 08:03Z | FAZ | faz.net | de | Australien meldet abermals Hackerangriff - Diesmal auf das Innenministerium → https://www.faz.net/aktuell/politik/ausland/australien-meldet-abermals-hackerangriff-diesmal-auf-das-innenministerium-accg-201792558.html
2026-12-20 06:40Z | Agence de presse Yonhap | fr.yna.co.kr | fr | Décuplement des cyberattaques contre les grandes entreprises sud-coréennes en décembre → https://fr.yna.co.kr/view/AFR20261220000500884
2026-12-20 06:22Z | Demócrata | democrata.es | it | Un cyberattacco preoccupa più spagnoli di un attentato terroristico o di una guerra → https://www.democrata.es/it/centro-di-sondaggi-e-rilevazioni-elettorali/un-cyberattacco-preoccupa-piu-spagnoli-di-un-attentato-terroristico-o-di-una-guerra/
2026-12-20 06:03Z | Agenzia Nova | agenzianova.com | it | Australia: attacco informatico al ministero degli Affari interni, sospesi alcuni servizi online
2026-12-20 05:39Z | Imaz Press | imazpress.com | fr | Cyberattaque : E.Leclerc victime d'une fuite de données personnelles, les clients appelés à la vigilance → https://imazpress.com/toute-l-actu/cyberattaque-leclerc
2026-12-20 05:36Z | Demócrata | democrata.es | it | L’Australia disattiva servizi online per un altro cyberattacco e innalza l’allerta a grave → https://www.democrata.es/it/internazionale/l-australia-disattiva-servizi-online-per-un-altro-cyberattacco-e-innalza-l-allerta-a-grave/
2026-12-20 04:36Z | Vietnam.vn | vietnam.vn | it | La compagnia ferroviaria nazionale spagnola è stata colpita da un attacco informatico che ha esposto i dati dei clienti. (not among the 3000 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-20 04:24Z | www.sherpa-gate.com | sherpa-gate.com | it | Proteggere casa da un attacco hacker → https://www.sherpa-gate.com/altrispazi/proteggere-casa-da-un-attacco-hacker/?utm_source=rss&utm_medium=rss&utm_campaign=proteggere-casa-da-un-attacco-hacker
2026-12-20 03:56Z | Investing.com | it.investing.com | it | Il Dipartimento degli Affari Interni australiano colpito da un cyberattacco
2026-12-20 03:26Z | Notebookcheck.it | notebookcheck.it | it | PlayStation afferma che l’assistenza potrebbe divulgare le credenziali di accesso agli account PSN, dopo che uno YouTuber ha subito un attacco informatico

# Victim channels behind covered incidents — 0 changed of 12 watched (0 seeded, 0 unreadable, 12 unchanged)

No victim page changed since an earlier fire read it. Nothing to triage here.

Home-region incident entries of the last 72 h that cite no page of the victim's own, so no status change of theirs reaches this list. For each, look once for the victim's statement, incident or status page (its newsroom, or the link the press article gives) and return it as an `update-of:<entry-id>` item citing the page, with what it adds over the entry. A page that adds nothing yet is still returned, as a source-only item the composer adds through an internal record, so later fires follow it. Record the outcome in one source_ledger row `{ id: victim-page, attempted: true, in_horizon_items: <listed>, returned: <items>, note: "<victim>: <found|none>; …" }`:
- 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting (btee awhm developer hosting intrusion)
- 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack (transports publics lausannois cyberattack)
- 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data (sig geneve customer data theft)
- 2026-12-18/swiss-it-supplier-ti-m-reports-a-contained-ai-based (ti m cyberattack)
- 2026-12-19/university-of-basel-reports-theft-of-about-54-000-personal (university of basel universe portal data theft)

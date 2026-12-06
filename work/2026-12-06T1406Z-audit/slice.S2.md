# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (`news-search` in DE/FR/IT)? What changed in the obligations landscape per the standing policy watch in your brief (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 51 records (window 170 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 170 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-19

## enisa — ENISA [essential/active, essential, lookback 170 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items enisa` lists them) — 1 in-window item(s), all already cited or triaged by an earlier fire (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 170 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: partial, 0 unseen in-window item(s), 20 triaged and dropped by an earlier fire (`--items heise-sec` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T13:02Z · the feed reaches back only to 2026-12-02T13:02Z: read the listing for what the source published between the lookback start and then
notes …le 11469864, served via trafilatura-direct). The older 'only jina drill works' note is superseded; the reader is no longer needed for heise bodies. (2026-09-29 operator-directed setup review) | 2026-10-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 170 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: partial, 0 unseen in-window item(s), 20 triaged and dropped by an earlier fire (`--items inside-it-ch` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T12:59Z · the feed reaches back only to 2026-12-02T12:59Z: read the listing for what the source published between the lookback start and then
notes …N at props.pageProps.post.post.managed.published.elements[0].data.rawState.blocks[*].text. | 2026-11-06 (S2): `extract` of an article returns only the paywall teaser; the full body is in the page's __NEXT_DATA__ JSON. | 2026-11-07 run 2026-11-07T0256Z-intel: article bodies come from `url --direct <article>` (full text in the embedded __NEXT_DATA__ JSON); `extract` cuts the body off at the paywall.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 170 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 170 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: quiet, 0 page(s) new to the sitemap — sitemap without dates: no page added since an earlier fire's read

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 170 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen
notes …026-11-05. | 2026-12-03 (platform review, v4.64): every BACS press release is also an item of the federal news feed (news-admin-ch, author 'Bundesamt für Cybersicherheit BACS', the same newnsb ids as this listing), so the planner's probe of that feed lists a new release with its date. The feed's keyword parameter filters nothing (an empty result for 'Cyber'), so this record keeps its listing read.

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 170 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 8 unseen in-window item(s), 1 already cited, 32 triaged and dropped by an earlier fire (`--items csirt-acn-it` lists them)
  - 2026-12-01 Rilevata vulnerabilità in HPE IceWall MFA <https://www.acn.gov.it/portale/w/rilevata-vulnerabilita-in-hpe-icewall-mfa>
  - 2026-12-01 Risolte vulnerabilità in Xen <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-xen-2>
  - 2026-12-01 Risolte vulnerabilità in prodotti Zyxel <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-zyxel-2>
  - 2026-12-01 TYPO3: rilevato sfruttamento in rete della CVE-2026-125160 <https://www.acn.gov.it/portale/w/typo3-rilevato-sfruttamento-in-rete-della-cve-2026-125160>
  - 2026-11-30 Tor: disponibile PoC per lo sfruttamento della CVE-2026-92027 <https://www.acn.gov.it/portale/w/tor-disponibile-poc-per-lo-sfruttamento-della-cve-2026-92027>
  - 2026-11-30 Cacti: disponibili PoC per numerose vulnerabilità <https://www.acn.gov.it/portale/w/cacti-disponibili-poc-per-numerose-vulnerabilita> [covered? cacti → 2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day]
  - 2026-11-30 Cacti: PoC pubblico per lo sfruttamento della catena "4HTTP2SHELL" <https://www.acn.gov.it/portale/w/cacti-poc-pubblico-per-lo-sfruttamento-della-catena-4http2shell-> [covered? cacti → 2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day]
  - 2026-11-30 Aggiornamenti per prodotti Siemens <https://www.acn.gov.it/portale/w/aggiornamenti-per-prodotti-siemens-30>
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 170 h, bridge, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 9 unseen in-window item(s), 31 triaged and dropped by an earlier fire (`--items cyberattaque-org` lists them) · the feed reaches back only to 2026-12-01T12:24Z: read the listing for what the source published between the lookback start and then
  - 2026-12-06 Avatacar : une cyberattaque expose les données des clients et de leurs véhicules <https://www.cyberattaque.org/avatacar-une-cyberattaque-expose-les-donnees-des-clients-et-de-leurs-vehicules/>
  - 2026-12-06 600 millions de fausses identités générées par IA pour saboter le business des hackers <https://www.cyberattaque.org/600-millions-de-fausses-identites-generees-par-ia-pour-saboter-le-business-des-hackers/>
  - 2026-12-06 Mixpanel : une cyberattaque menace les données de centaines d’entreprises françaises <https://www.cyberattaque.org/mixpanel-une-cyberattaque-menace-les-donnees-de-centaines-dentreprises-francaises/>
  - 2026-12-01 GoldNord : des hackers dévoilent les transactions du spécialiste du rachat d’or <https://www.cyberattaque.org/goldnord-des-hackers-devoilent-les-transactions-du-specialiste-du-rachat-dor/>
  - 2026-12-01 ADEENA : une cyberattaque menace les dossiers de primes énergie des Français <https://www.cyberattaque.org/adeena-odicee-abokine-dossiers-de-primes-energie-francais/>
  - 2026-12-01 COM Network : près de 500 000 utilisateurs de tablettes scolaires dans plusieurs régions françaises en fuite <https://www.cyberattaque.org/com-network-cyberattaque-tablette-scolaire/>
  - 2026-12-01 Le groupe informatique Smile victime d’une cyberattaque : des données dérobées chez plusieurs de ses clients <https://www.cyberattaque.org/le-groupe-informatique-smile-victime-dune-cyberattaque-des-donnees-derobees-chez-plusieurs-de-ses-clients/>
  - 2026-12-01 Antibes : les IBAN d’anciens agents municipaux exposés après une cyberattaque <https://www.cyberattaque.org/antibes-les-iban-danciens-agents-municipaux-exposes-apres-une-cyberattaque/>
  - 2026-12-01 Crystal / Laplace : le leader français de la gestion de patrimoine victime d’une cyberattaque <https://www.cyberattaque.org/crystal-laplace-le-leader-francais-de-la-gestion-de-patrimoine-victime-dune-cyberattaque/>
notes …re (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 170 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 10 unseen in-window item(s), 15 triaged and dropped by an earlier fire (`--items dcod-ch` lists them)
  - 2026-12-06 OpenAI et Anthropic pressent la migration post-quantique <https://dcod.ch/2026/12/06/openai-et-anthropic-post-quantique/>
  - 2026-12-06 Expresso du 6 décembre : 220’000 Android sortent infectés d’usine <https://dcod.ch/2026/12/06/expresso-du-6-decembre-220000-android-sortent-infectes-dusine/>
  - 2026-12-01 Cyberattaques : 12 piratages d’ampleur du 1er décembre 2026 (dont OFCS) <https://dcod.ch/2026/12/01/cyberattaques-12-piratages-dampleur-du-1er-decembre-2026-dont-ofcs/>
  - 2026-12-01 Expresso 1.12 : React2Keys vole 50’000 identifiants avec l’IA <https://dcod.ch/2026/12/01/expresso-1-12-react2keys-vole-50000-identifiants-avec-lia/> [covered? react2keys → 2026-12-01/react2keys-react2shell-credential-harvest-cloudsek]
  - 2026-11-30 Triche à l’IA : un ministre démissionne en Corée du Sud <https://dcod.ch/2026/11/30/triche-ia-un-ministre-demissionne/>
  - 2026-11-30 « Lunettes de pervers » élu mot de l’année en Australie <https://dcod.ch/2026/11/30/lunettes-de-pervers-mot-de-lannee/>
  - 2026-11-30 Failles & zero-day : 12 vulnérabilités critiques du 30 novembre 2026 (dont VMware) <https://dcod.ch/2026/11/30/failles-zero-day-12-vulnerabilites-critiques-du-30-novembre-2026-dont-vmware/>
  - 2026-11-30 Expresso 30.11 : Le DWP confirme un piratage de ses systèmes <https://dcod.ch/2026/11/30/expresso-30-11-le-dwp-confirme-un-piratage-de-ses-systemes/>
  - 2026-11-29 OpenAI et Cisco lancent Shirudo pour protéger Linux sans redémarrer <https://dcod.ch/2026/11/29/openai-et-cisco-lancent-shirudo/>
  - 2026-11-29 Cybersécurité : 12 actualités majeures du 29 novembre 2026 (dont EU Sovereign Tech Equity Fund) <https://dcod.ch/2026/11/29/cybersecurite-12-actualites-majeures-du-29-novembre-2026-dont-eu-sovereign-tech-equity-fund/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## ec-digital-strategy-newsroom — European Commission — Shaping Europe's Digital Future [standard/active, new, lookback 170 h, rss, rel A]
url https://digital-strategy.ec.europa.eu/en/news · feed https://digital-strategy.ec.europa.eu/en/rss.xml
probe: new, 1 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items ec-digital-strategy-newsroom` lists them)
  - 2026-11-30 Commission accepts Meta’s commitments under the DSA to simplify reporting illegal content and challenging content moderation <https://digital-strategy.ec.europa.eu/en/news/commission-accepts-metas-commitments-under-dsa-simplify-reporting-illegal-content-and-challenging>
notes …s/source_health.py. | 2026-11-02 intel run (S2): `feed https://digital-strategy.ec.europa.eu/en/rss.xml 15` returns ten dated items; content is general digital policy (DSA, AI Act), nothing to change.

## infoguard-ch — InfoGuard [standard/active, new, lookback 170 h, rss, rel B]
url https://www.infoguard.ch/en/blog · feed https://www.infoguard.ch/en/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-11-30 Deepfake CEO Scams & Shadow AI: How Companies Can Protect Themselves <https://www.infoguard.ch/en/blog/deepfake-ceo-fraud-shadow-ai>
notes …026-07-05 admiralty audit: B — original Swiss IR research (own caseload) mixed with marketing; regionally valuable. HIGH->B, stays active. | 2026-09-30 intel run (S2): an RSS feed exists at this path.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 170 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 24 unseen in-window item(s), 26 triaged and dropped by an earlier fire (`--items le-monde-info` lists them) · the feed reaches back only to 2026-11-30T07:45Z: read the listing for what the source published between the lookback start and then · the 4 with a security word in the title lead, newest first within each group
  - 2026-12-01 Cryptographie post-quantique : Anthropic explore de nouvelles pistes d’attaque avec Claude <https://www.lemondeinformatique.fr/cybersecurite-conformite/cryptographie-post-quantique-anthropic-explore-de-nouvelles-pistes-d-attaque-avec-claude>
  - 2026-11-30 pCloud Pass victime d'une cyberattaque, des données utilisateurs exposées <https://www.lemondeinformatique.fr/cybersecurite-conformite/pcloud-pass-victime-d-une-cyberattaque-des-donnees-utilisateurs-exposees> [covered? pcloud pass → 2026-12-02/pcloud-pass-intrusion-attackers-gained-access-to-an-encrypte]
  - 2026-11-30 Cyberattaque au CHU de Bordeaux : 30 Go de données volés <https://www.lemondeinformatique.fr/cybersecurite-conformite/cyberattaque-au-chu-de-bordeaux-30-go-de-donnees-voles>
  - 2026-11-30 Cybersecurity Act : l’UE renoncerait à classer la Chine parmi les pays à risque <https://www.lemondeinformatique.fr/cybersecurite-conformite/cybersecurity-act-l-ue-renoncerait-a-classer-la-chine-parmi-les-pays-a-risque>
  - 2026-12-04 Tesla se tourne vers Intel pour sécuriser sa production de puces IA <https://www.lemondeinformatique.fr/infrastructure-cloud/tesla-se-tourne-vers-intel-pour-securiser-sa-production-de-puces-ia>
  - 2026-12-04 Les craintes d'une IA capable de casser le chiffrement secouent les marchés financiers <https://www.lemondeinformatique.fr/cybersecurite-conformite/les-craintes-d-une-ia-capable-de-casser-le-chiffrement-secouent-les-marches-financiers>
  - 2026-12-04 Nvidia : Jensen Huang sous pression du Sénat américain sur les transferts de puces IA vers la Chine <https://www.lemondeinformatique.fr/poste-travail/nvidia-jensen-huang-sous-pression-du-senat-americain-sur-les-transferts-de-puces-ia-vers-la-chine>
  - … 17 more: `python3 tools/plan_sweep.py <run-id> --items le-monde-info`
notes …ed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 170 h, rss, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 2 unseen in-window item(s), 18 triaged and dropped by an earlier fire (`--items netzwoche` lists them) · the feed reaches back only to 2026-12-03T10:03Z: read the listing for what the source published between the lookback start and then
  - 2026-12-06 Lautlose Kommunikation mit KI - ein Gadget wie aus einem James-Bond-Film <https://www.netzwoche.ch/news/2026-12-06/lautlose-kommunikation-mit-ki-ein-gadget-wie-aus-einem-james-bond-film>
  - 2026-12-06 The new kid on the block <https://www.netzwoche.ch/meinungen/2026-12-06/the-new-kid-on-the-block>
notes …> hrefs) without a feed and `extract <article>` reads the body; WebFetch is no longer needed for the listing. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 170 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-06T08:15Z: read the listing for what the source published between the lookback start and then
  - 2026-12-06 Mayor orders Drunen home closed after explosion, previous shooting <https://nltimes.nl/2026/12/06/mayor-orders-drunen-home-closed-explosion-previous-shooting>
  - 2026-12-06 Overasselt locals brace for possible return of drug suspect's kin after fatal shooting <https://nltimes.nl/2026/12/06/overasselt-locals-brace-possible-return-drug-suspects-kin-fatal-shooting>
  - 2026-12-06 Gift cards at major Dutch retailers unusable through at least Monday after cyberattack <https://nltimes.nl/2026/12/06/gift-cards-major-dutch-retailers-unusable-least-monday-cyberattack>
  - 2026-12-06 Fire at asylum reception center in Limburg forces evacuations of about 100 residents <https://nltimes.nl/2026/12/06/fire-asylum-reception-center-limburg-forces-evacuations-100-residents>
  - 2026-12-06 Environmental groups file complaints over major wildfire at military training ground <https://nltimes.nl/2026/12/06/environmental-groups-file-complaints-major-wildfire-military-training-ground>
  - 2026-12-06 Third power outage in recent days resolved in Amsterdam <https://nltimes.nl/2026/12/06/third-power-outage-recent-days-resolved-amsterdam>
  - 2026-12-06 Netherlands to see milder weather starting Monday after gray weekend <https://nltimes.nl/2026/12/06/netherlands-see-milder-weather-starting-monday-gray-weekend>
  - 2026-12-06 Armed man and woman arrested after fire arm threat at The Hague gas station <https://nltimes.nl/2026/12/06/armed-man-woman-arrested-fire-arm-threat-hague-gas-station>
  - 2026-12-06 Major fire spreads to four homes in Utrecht; Four people checked by ambulance <https://nltimes.nl/2026/12/06/major-fire-spreads-four-homes-utrecht-four-people-checked-ambulance>
  - 2026-12-06 NS declines passenger compensation amid persistent train filth due to cleaners' strike <https://nltimes.nl/2026/12/06/ns-declines-passenger-compensation-amid-persistent-train-filth-due-cleaners-strike>
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## openssf-policy — OpenSSF Policy [standard/candidate, new, lookback 170 h, rss, rel C]
url https://openssf.org/policy/ · feed https://openssf.org/feed/
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items openssf-policy` lists them)
  - 2026-11-30 OpenSSF Newsletter – November 2026 <https://openssf.org/newsletter/2026/11/30/openssf-newsletter-november-2026/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## senthorus-ch — Senthorus SOC Research Blog [standard/candidate, new, lookback 170 h, rss, rel C]
url https://blog.senthorus.ch · feed https://blog.senthorus.ch/index.xml
probe: new, 1 unseen in-window item(s)
  - 2026-11-30 Cybersecurity Week in Review: November 23–29, 2026 <https://blog.senthorus.ch/posts/weekly_reviews/30_11_2026/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, new, lookback 170 h, rss, rel C]
url https://www.swisscybersecurity.net/ · feed https://www.swisscybersecurity.net/rss.xml
probe: new, 1 unseen in-window item(s), 19 triaged and dropped by an earlier fire (`--items swisscybersecurity-net` lists them) · the feed reaches back only to 2026-12-02T09:35Z: read the listing for what the source published between the lookback start and then
  - 2026-12-06 Wie sich Vertrauen in KI-Systeme aufbauen und überprüfen lässt <https://www.swisscybersecurity.net/news/2026-12-06/wie-sich-vertrauen-in-ki-systeme-aufbauen-und-ueberpruefen-laesst>
notes …ed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> rss: its feed reads directly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## golem-security — Golem.de Security [standard/candidate, new, lookback 170 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 1 unseen in-window item(s), 26 triaged and dropped by an earlier fire (`--items golem-security` lists them)
  - 2026-12-06 Post-Quanten-Kryptografie: Zertifikate tauschen, sonst warnt Chrome ab März 2027 <https://www.golem.de/news/post-quanten-kryptografie-zertifikate-tauschen-sonst-warnt-chrome-ab-maerz-2027-2612-216055.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 170 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: partial, 0 unseen in-window item(s), 20 triaged and dropped by an earlier fire (`--items ictjournal-ch` lists them) — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-01T14:21Z · the feed reaches back only to 2026-12-01T14:21Z: read the listing for what the source published between the lookback start and then
notes …public-sector incidents surface here first. RECIPE: `feed https://www.ictjournal.ch/rss.xml 20` (direct, newest 2026-09-29 at probe) then `extract <link>`; general IT news, so filter to security items. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 170 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 1 unseen in-window item(s), 8 triaged and dropped by an earlier fire (`--items nzz-technologie` lists them)
  - 2026-12-06 Hochschulen verzweifeln, weil Chatbots Hausarbeiten verfassen. «Ein anderes Problem halte ich aber für die viel grössere Gefahr», sagt die KI-Forscherin <https://www.nzz.ch/wissenschaft/hochschulen-verzweifeln-weil-chatbots-hausarbeiten-verfassen-ein-anderes-problem-halte-ich-aber-fuer-die-viel-groessere-gefahr-sagt-die-ki-forscherin-ld.10055356>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 170 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 26 unseen in-window item(s), 34 triaged and dropped by an earlier fire (`--items news-admin-ch` lists them) · the feed reaches back only to 2026-12-01T00:00Z: read the listing for what the source published between the lookback start and then
  - 2026-12-04 Bundesverwaltung erreicht Umweltziele –&nbsp;Anstrengungen gehen weiter <https://www.admin.ch/de/newnsb/qRDh9pMnvcex>
  - 2026-12-04 Publikationshinweis: Klimapaket Bundesverwaltung – Bericht 2026 zur Umsetzung im VBS <https://www.admin.ch/de/newnsb/pMgK-wKtXzwk>
  - 2026-12-04 Bundesrat will den Schutz kritischer Infrastrukturen verstärken <https://www.admin.ch/de/newnsb/2igXsftrC3ov>
  - 2026-12-04 Bericht zeigt Kosten einer Bevölkerungsbegrenzung auf <https://www.admin.ch/de/newnsb/1UNCcDD9sKqn>
  - 2026-12-04 Publikationshinweis: Bundesrat publiziert Bestandesaufnahme zur Energiespeicherung in der Schweiz <https://www.admin.ch/de/newnsb/94LKfb8u-q3I>
  - 2026-12-04 Systemkritische Unternehmen in der Strombranche: Bundesrat prüft Empfehlungen der Expertengruppe <https://www.admin.ch/de/newnsb/Y2rInI0MFUcx>
  - 2026-12-04 Der Bundesrat verabschiedet die Botschaft zur Verbesserung des polizeilichen Informationsaustauschs <https://www.admin.ch/de/newnsb/3kAxwVQWDm5h>
  - 2026-12-04 Mehr Fördermittel für die Regional- und Lokalpresse im Jahr 2027 <https://www.admin.ch/de/newnsb/RRpVna65IpS5>
  - 2026-12-04 Mitgliedschafts- und Stiftungspresse: Auch Zustellung durch Private soll gefördert werden <https://www.admin.ch/de/newnsb/tnZITfcNhUqy>
  - 2026-12-04 Publikationshinweis: Abkommen zum Datenaustausch zwischen der Schweiz und dem Europäischen Forstinstitut EFI <https://www.admin.ch/de/newnsb/P8NWf9EsOJn9>
  - 2026-12-04 Bundesrat setzt digitale Prioritäten für 2027 <https://www.admin.ch/de/newnsb/ig0xCrG9CHIh>
  - 2026-12-04 Bund stärkt nachhaltige Investitionen in Entwicklungs- und Schwellenländern <https://www.admin.ch/de/newnsb/yo4VNFtQFm5V>
  - … 14 more: `python3 tools/plan_sweep.py <run-id> --items news-admin-ch`
notes …roblem is gone. Item links point at www.admin.ch/de/newnsb/<id>: read them with WebFetch (it returned title, dateline and lead verbatim) or with extract while a reader key has credit. Most releases are not cyber items, so content_scope is general-news. | 2026-12-02 2026-12-02 (intel run): promoted candidate to active, sources.promotion_due (cited by published entries from at least 3 distinct runs)

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 170 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 10 unseen in-window item(s), 25 triaged and dropped by an earlier fire (`--items it-connect` lists them)
  - 2026-12-01 AWS Quick : Amazon s’attaque à Microsoft 365 et Google Workspace <https://www.it-connect.fr/aws-quick-docs-sheets-slides-amazon/>
  - 2026-12-01 React2Keys : une campagne automatisée exploite React2Shell pour voler plus de 50 000 secrets <https://www.it-connect.fr/react2keys-react2shell-vol-secrets/> [covered? react2keys → 2026-12-01/react2keys-react2shell-credential-harvest-cloudsek]
  - 2026-11-30 Purgatorius : une application open source pour faire le ménage dans votre boîte Gmail <https://www.it-connect.fr/purgatorius-nettoyer-gmail-open-source/>
  - 2026-11-30 Roc 0.1.0 : après huit ans de développement, ce langage fonctionnel sort sa première version <https://www.it-connect.fr/roc-0-1-0-langage-fonctionnel-premiere-version/>
  - 2026-11-30 nvdriver : ce pilote NVIDIA open source pour Linux promet de lever les bridages logiciels <https://www.it-connect.fr/nvdriver-pilote-nvidia-linux-rust-ia/>
  - 2026-11-30 Cryptographie vs IA : 21 experts s’organisent face à d’éventuelles attaques contre le chiffrement <https://www.it-connect.fr/rsa-casse-ia-rumeurs-cirg-cryptographie/>
  - 2026-11-30 4HTTP2SHELL : une faille zero-day dans Cacti permet d’exécuter des commandes sans authentification <https://www.it-connect.fr/4http2shell-cacti-faille-zero-day/> [covered? cacti → 2026-11-28/cacti-1-2-31-4http2root-guest-session-rce-zero-day]
  - 2026-11-30 WP Rocket : cette faille critique (CVE-2026-125812) est exploitée pour pirater des sites WordPress <https://www.it-connect.fr/wp-rocket-cve-2026-125812-faille-rce-exploitee/> [covered? CVE-2026-125812 → 2026-11-29/wp-rocket-cve-2026-125812-unauthenticated-php-file-write]
  - 2026-11-30 Le gestionnaire de mots de passe pCloud Pass victime d’une cyberattaque <https://www.it-connect.fr/pcloud-pass-cyberattaque-gestionnaire-mots-de-passe/> [covered? pcloud pass → 2026-12-02/pcloud-pass-intrusion-attackers-gained-access-to-an-encrypte]
  - 2026-11-29 Azure API Management : une faille exploitée a exposé des secrets, Have I Been Pwned est concerné ! <https://www.it-connect.fr/azure-api-management-classic-faille-secrets-hibp/>
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## rts-info-regions-rss — RTS Info, Régions (Romandie regional news RSS) [standard/active, new, lookback 170 h, rss, rel B]
url https://www.rts.ch/info/regions/ · feed https://www.rts.ch/info/regions/?format=rss/news
probe: new, 3 unseen in-window item(s), 22 triaged and dropped by an earlier fire (`--items rts-info-regions-rss` lists them) · the feed reaches back only to 2026-12-03T14:35Z: read the listing for what the source published between the lookback start and then
  - 2026-12-06 Lynx, loup et chat sauvages présents en 2026 dans le canton de Fribourg <https://www.rts.ch/info/regions/fribourg/2026/article/fribourg-lynx-loup-et-chat-sauvage-presents-en-2026-29438801.html?rts_source=rss_t>
  - 2026-12-06 Le procureur de la Confédération critique la mise sous scellé du matériel saisi à Neuhausen <https://www.rts.ch/info/regions/autres-cantons/2026/article/terrorisme-a-schaffhouse-le-procureur-general-de-la-confederation-inquiet-29438753.html?rts_source=rss_t>
  - 2026-12-06 Course de l'Escalade à Genève: des émotions et des exploits en archives <https://www.rts.ch/archives/2026/article/course-de-l-escalade-a-geneve-histoire-exploits-et-archives-29433149.html?rts_source=rss_t>
notes …content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope). | 2026-11-29 (2026-11-29T1406Z-audit): promoted candidate -> active: the state digest's promotion_due counted three contributing runs (last 2026-11-25T0356Z-intel); the four fires since did not act on it, so the audit does.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 170 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 20 unseen in-window item(s) · the feed reaches back only to 2026-12-02T05:00Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-02 Zehn gemeldete Fälle: KI hackt sich in Schweizer Systeme <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/zehn-gemeldete-f%c3%a4lle-ki-hackt-sich-in-schweizer-systeme/92473123?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-06 Was Grossbritannien von der Schweiz im Umgang mit der EU lernen kann <https://www.swissinfo.ch/ger/globale-wahlen/was-grossbritannien-von-der-schweiz-im-umgang-mit-der-eu-lernen-kann/92448106?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-06 Schweizer Rohstoffhändler profitieren von Handel mit Skandalfirma <https://www.swissinfo.ch/ger/globaler-handel/schweizer-rohstoffh%c3%a4ndler-profitieren-von-handel-mit-skandalfirma/92476516?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-05 1963: Zittern vor dem Samichlaus <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/1963-zittern-vor-dem-samichlaus/92484007?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - … 16 more: `python3 tools/plan_sweep.py <run-id> --items swissinfo-ger`
notes …ts Keystone-SDA headlines with hrefs and `extract` reads each article. | 2026-11-12 (S2): neither listing carries dates; the dated cash.ch news sitemap (https://www.cash.ch/sitemap-news.xml) is the working route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 170 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 84 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-05 «Am Limit» - Flut von KI-Angriffen überlastet Cybersicherheitsfirmen <https://www.cash.ch/news/top-news/am-limit-flut-von-ki-angriffen-uberlastet-cybersicherheitsfirmen-989164>
  - 2026-12-06 Liebesaffäre wirft Schatten auf Erneuerungswahl der Bundesrichter <https://www.cash.ch/news/liebesaffare-wirft-schatten-auf-erneuerungswahl-der-bundesrichter-990760>
  - 2026-12-06 Saisonstart mit unterschiedlichen Vorzeichen in Elm und Braunwald <https://www.cash.ch/news/saisonstart-mit-unterschiedlichen-vorzeichen-in-elm-und-braunwald-990759>
  - 2026-12-06 NZZaS: Bundesrat gründet Expertengruppe zur Rettung der Pharma-Branche <https://www.cash.ch/news/nzzas-bundesrat-grundet-expertengruppe-zur-rettung-der-pharma-branche-990758>
  - … 80 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 170 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 5 unseen in-window item(s), 13 triaged and dropped by an earlier fire (`--items watson-ch-digital` lists them)
  - 2026-12-02 5 Jahre E-Auto: Ist der Akku nun Schrott? Ich hab's getestet <https://www.watson.ch/digital/reviews/304011256-5-jahre-e-auto-ist-der-akku-nun-schrott-der-batterie-test-verraet-es>
  - 2026-12-01 Pilotversuch für einheitlichen ÖV-Tarif startet Ende 2027 <https://www.watson.ch/schweiz/digital/706587729-pilotversuch-fuer-einheitlichen-oev-tarif-startet-ende-2027>
  - 2026-12-01 Spotify Wrapped kommt bald – das ist neu <https://www.watson.ch/wissen/digital/396666039-spotify-wrapped-2026-kommt-bald-das-ist-neu>
  - 2026-12-01 Knackt KI jetzt unser Online-Banking? Das steckt hinter der jüngsten Aufregung <https://www.watson.ch/wirtschaft/digital/407829116-knackt-ki-jetzt-unser-online-banking-das-steckt-hinter-den-bedenken>
  - 2026-11-30 Hackerangriff auf Dosenbach: Adressen und Telefonnummern betroffen <https://www.watson.ch/wirtschaft/schweiz/116510382-dosenbach-schuhladen-von-hackerangriff-betroffen>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 170 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss · recipe `sitemap https://polizeiticker.ch/news-sitemap.xml`
probe: new, 14 unseen in-window item(s), 19 triaged and dropped by an earlier fire (`--items polizeiticker-ch` lists them)
  - 2026-12-06 Neuchâtel – 86-jähriger Autofahrer bei Selbstunfall verletzt <https://polizeiticker.ch/artikel/neuchatel-86-jaehriger-autofahrer-bei-selbstunfall-verletzt-297057>
  - 2026-12-06 Weiningen TG – Schwerer Unfall zwischen Auto und Postauto <https://polizeiticker.ch/artikel/weiningen-tg-schwerer-unfall-zwischen-auto-und-postauto-297055>
  - 2026-12-06 Zürich – Raserverdacht nach spektakulärem Unfall <https://polizeiticker.ch/artikel/zuerich-raserverdacht-nach-spektakulaerem-unfall-297053>
  - 2026-12-06 Langrickenbach TG – Fahrunfähiger Lenker rammt Leitungsmast <https://polizeiticker.ch/artikel/langrickenbach-tg-fahrunfaehiger-lenker-rammt-leitungsmast-297051>
  - 2026-12-06 Neuenhof AG – Wohnungsbrand im 11. Stock fordert einen Verletzten <https://polizeiticker.ch/artikel/neuenhof-ag-wohnungsbrand-im-11-stock-fordert-einen-verletzten-297045>
  - 2026-12-06 Baden AG – Unbewilligte Flyer-Aktion löst Polizeieinsatz aus <https://polizeiticker.ch/artikel/baden-ag-unbewilligte-flyer-aktion-loest-polizeieinsatz-aus-297043>
  - 2026-12-06 Kanton St.Gallen – Elf Einbrüche innerhalb eines Wochenendes <https://polizeiticker.ch/artikel/kanton-stgallen-elf-einbrueche-innerhalb-eines-wochenendes-297041>
  - 2026-12-06 Kanton St.Gallen – Polizei stoppt fünf fehlbare Autofahrende <https://polizeiticker.ch/artikel/kanton-stgallen-polizei-stoppt-fuenf-fehlbare-autofahrende-297039>
  - 2026-12-06 Marbach SG – Fahrunfähig Unfall verursacht <https://polizeiticker.ch/artikel/marbach-sg-fahrunfaehig-unfall-verursacht-297035>
  - 2026-12-06 Freiburg – Dach eines Wohnhauses in Brand <https://polizeiticker.ch/artikel/freiburg-fr-dach-eines-wohnhauses-in-brand-297033>
  - 2026-12-06 Schlatt TG – Fälleler nach Öffnen von Autos festgenommen <https://polizeiticker.ch/artikel/schlatt-tg-faelleler-nach-oeffnen-von-autos-festgenommen-297029>
  - 2026-12-06 A1 Münchwilen TG – Autofahrer nach Unfall auf Autobahn verletzt <https://polizeiticker.ch/artikel/a1-muenchwilen-tg-autofahrer-nach-unfall-auf-autobahn-verletzt-297025>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items polizeiticker-ch`
notes …nd current is the check). | 2026-12-03 probe and health read the news sitemap (two days, about 50 dated and titled items): the feed holds 20 items, about twelve hours, so every probe came back partial

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 170 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 11 unseen in-window item(s), 16 triaged and dropped by an earlier fire (`--items onlinereports-ch` lists them)
  - 2026-12-06 Die SVP in der Blocher-Falle <https://onlinereports.ch/a/bundesratswahl-die-svp-in-der-blocher-falle>
  - 2026-12-01 Daniela Schneeberger will das Tabak-Wirrwarr auflösen <https://onlinereports.ch/a/tabaksteuer-daniela-schneeberger-will-das-tabak-wirrwarr-aufloesen>
  - 2026-12-01 Rammbock-Einbruch in der Freien Strasse: vier Männer festgenommen <https://onlinereports.ch/a/rammbock-einbruch-in-der-freien-strasse-vier-maenner-festgenommen>
  - 2026-12-01 Nicolas Ryhiner: «Die Lücke» <https://onlinereports.ch/a/buechercheck-die-luecke-von-nicolas-ryhiner>
  - 2026-11-30 RückSpiegel: bz zitiert OnlineReports wegen drohendem Aus der Büza in Baselland <https://onlinereports.ch/a/rueckspiegel-bz-zitiert-onlinereports-drohendes-bueza-aus-im-baselbiet>
  - 2026-11-30 Rhein führt wieder mehr Wasser – Problem noch nicht vorbei <https://onlinereports.ch/a/rhein-fuehrt-wieder-mehr-wasser-problem-noch-nicht-vorbei>
  - 2026-11-30 Toxische Ghoster und anderes <https://onlinereports.ch/a/kolumne-alles-mit-scharf-toxische-ghoster-und-anderes>
  - 2026-11-29 Deutliche Niederlage für Wirtschaftskammer <https://onlinereports.ch/a/arbeitsmarkt-initiative-deutliche-niederlage-fuer-die-wirtschaftskammer>
  - 2026-11-29 Auto überschlägt sich – Lenkerin im Spital <https://onlinereports.ch/a/unfall-in-oberwil-auto-ueberschlaegt-sich-lenkerin-im-spital>
  - 2026-11-29 Baselbiet vergünstigt U-Abo für Junge <https://onlinereports.ch/a/oeffentlicher-verkehr-baselbiet-verguenstigt-u-abo-fuer-junge>
  - 2026-11-29 Beide Basel uneinig bei AHV-Finanzierung <https://onlinereports.ch/a/abstimmungssonntag-beide-basel-uneinig-bei-ahv-finanzierung>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## bsi-press — BSI (Bundesamt fuer Sicherheit in der Informationstechnik) Pressemitteilungen [standard/active, new, lookback 170 h, bridge, rel A]
url https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/pressemitteilungen_node.html · feed https://www.bsi.bund.de/SiteGlobals/Functions/RSSFeed/RSSNewsfeed/RSSNewsfeed_Presse_Veranstaltungen.xml
probe: new, 1 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items bsi-press` lists them)
  - 2026-12-02 Bescherung für Cyberkriminelle? BSI warnt vor Online-Betrug in der Vorweihnachtszeit <https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261202_Online-Betrug-Weihnachtsgeschaeft.html>
notes …which extract reads cleanly. | 2026-12-03 (platform review): the BSI press and events feed carries every press release with its date, so the probe reads it. Most releases are consumer awareness items.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 170 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 114 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-04 Cybertruck in Davos gesichtet: Tesla-Pick-up ist in der Schweiz eine Seltenheit <https://www.20min.ch/story/graubuenden-seltene-sichtung-cybertruck-auf-dem-weg-nach-davos-103677579>
  - 2026-12-06 Glatteis: Darum ist Eis selbst bei minus 89 Grad rutschig <https://www.20min.ch/story/glatteis-darum-ist-eis-selbst-bei-minus-89-grad-rutschig-103677094>
  - 2026-12-06 Bundesratswahl: Die Ereignisse rund um das SVP-Ticket <https://www.20min.ch/story/bundesratswahl-die-ereignisse-rund-um-das-svp-ticket-103680012>
  - 2026-12-06 Zürich: Drei Festnahmen nach mutmasslichem Raserunfall <https://www.20min.ch/story/zuerich-drei-festnahmen-nach-mutmasslichem-raserunfall-103679991>
  - … 110 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## transluce — Transluce (agent-activity research) [standard/candidate, rotation, lookback 170 h, bridge, rel B]
url https://transluce.org/agent-activity
notes …er posts; not a feed, candidate for the next lifecycle review. | 2026-11-24 intel fire (v4.25): AI-oversight lab, not a CTI blog: it publishes rarely and its security-relevant reports (agent activity on urlquery, 2026-09-23) are standalone pages; the site root carries no dated listing. max_staleness_days set to 150; keep as candidate, judge for demotion if it contributes nothing by the next audit.

## us-treasury-ofac — US Treasury OFAC — Recent Actions [standard/active, rotation, lookback 170 h, bridge, rel A]
url https://ofac.treasury.gov/recent-actions
notes …N paginates). The health check's 'irrelevant' flag is a vocabulary false positive on a whole-of-sanctions listing (content_scope general-news). For cyber-only discovery use the site filter https://ofac.treasury.gov/recent-actions?search_api_fulltext=cyber&ra_year=<YYYY> (2026 so far: Feb 24, Mar 13, Apr 23, Jul 13, Aug 24), then drill /recent-actions/YYYYMMDD with extract. (2026-09-29T2134Z-audit)

## vaud-soc-cyber-threat-review — Etat de Vaud, Centre operationnel de securite (SOC): Revue des cybermenaces [standard/candidate, rotation, lookback 170 h, bridge, rel B]
url https://www.vd.ch/actualites/actualite/news/26621-revue-des-cybermenaces-aout-2026
notes …S2): Recipe improvement: `extract https://www.vd.ch/cybersecurite` (trafilatura-direct, no reader) lists the canton's cyber items newest first (26733 CYBER26 exercise 2026-10-28, 26720 PHP, 26703 Ivanti, 26702 September review); the record's August-edition URL is a single news page. | 2026-11-09 intel run: `extract https://www.vd.ch/cybersecurite` lists items newest first (newest then 26768) (S2).

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 170 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `--max-chars 100000 url --direct https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
notes …export sitemap the recipe uses, newest first with lastmod stamps, and content_scope is general-news because most releases are not cyber items. Grep the release slugs for cyber, hacker, daten or angriff before extracting any. | 2026-12-02 2026-12-02 (2026-12-02T2329Z-intel, S2): the export sitemap is 4.8 MB with every row twice; never print it, parse loc and lastmod with python and sort by lastmod.

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 170 h, bridge, rel A]
url https://www.ots.at/ · recipe `extract https://www.ots.at/presseaussendung/OTS_20260930_OTS0034/wien-datensicherheit-hat-hohen-stellenwert-sicherheitsluecke-umgehend-geschlossen`
notes … newest releases (about 3 h), so a 168 h lookback sweep is impossible through it. | 2026-11-03 (S2): the feed holds only about 3 h of releases, so a 145 h lookback is impossible, and the sampled content is party-political press releases; consider retiring. | 2026-11-25 intel fire (v4.25): the feed holds only hours to about 1.5 days, so a 146 to 168 h lookback cannot be swept; retirement candidate.

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, rotation, lookback 170 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen
notes …ontributing runs. | 2026-10-22 (main): content_scope: general-news, since the page is a general government press or audit listing whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope). | 2026-11-20 recipe: `extract` on the listing returns a CSS blob; use `url --direct`, regex href="(/medienmitteilungen/[^"]+)", then `extract` per item (S2).

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, rotation, lookback 170 h, bridge, rel B]
url https://www.cdt.ch/news/ticino
notes …2026-11-21 added as a candidate: Carried the USI Lugano communique and the 2026-11-20 interview with USI's chief operating officer (8,000+ people warned, data classes); cdt.ch reads cleanly with `extract`. Italian; translate. | 2026-11-22 run 2026-11-22T0355Z-intel: content_scope set to general-news: a regional daily whose listing is legitimately mostly non-security.

## lab52 — Lab52 (S2 Grupo) [standard/active, rotation, lookback 170 h, rss, rel B]
url https://lab52.io/blog/ · feed https://lab52.io/blog/feed/
probe: stale-feed — 2026-10-05
notes …as raw XML, which the probe and `feed` now parse with dates (before, the reader fallback found no items). Where the reader is out too, read with WebFetch. | 2026-12-03 (platform-review-k7x2): direct reads reset the connection from the container (they worked on 2026-12-02), and the reader's keys are nearly spent. When feed and extract both fail, read the listing with WebFetch (cti-research rung 4).

## vd-ch-press-releases — Etat de Vaud (communiqués de presse) [standard/candidate, rotation, lookback 170 h, bridge, rel A]
url https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud
notes …tes/communiques-de-presse-de-letat-de-vaud/detail/communique/<slug> hrefs, and `extract <detail URL>` returns the release with 'Publié le <date>'. No feed found. Candidate: promote after three contributing runs. | 2026-11-01: a cantonal press-release listing is legitimately mostly non-security, so content_scope is general-news (the health check found no security vocabulary on the landing teasers).

## vd-grand-conseil — Etat de Vaud, Grand Conseil (session agendas) [standard/candidate, rotation, lookback 170 h, bridge, rel A]
url https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/seance-gc/1033714
notes … cyber, DGNSI and incident vocabulary. Candidate: promote to active after 3 contributing runs. | 2026-11-16 (intel): `extract` of the sessions list drops hrefs; use `url --direct` and match the detail-seance links. | 2026-11-23 run (2026-11-23T0355Z-intel): the record URL is the 2026-11-03 session; `url --direct https://www.vd.ch/gc/seances-du-grand-conseil` lists detail-seance links newest first.

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 170 h, rss, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …7Vz0n3: balance exhausted)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …ead directly from the container (feed 3 items dated 2026-11-18/19, extract trafilatura-direct on the newest article). The 2026-12-03 HTTP 400 was transient. | 2026-12-05 (2026-12-05T0355Z-intel) sweep and re-probe: the tunnel to verfassungsschutz.de closed mid-exchange 8 times; the intermittent in-container TLS drop recorded since 2026-10-31, a transport block that never demotes; no recipe change.

## cert-eu-blog — CERT-EU blog (AI agent security experiments) [standard/active, rotation, lookback 170 h, bridge, rel A]
url https://cert.europa.eu/blog · recipe `sitemap https://cert.europa.eu/blog --prefix https://cert.europa.eu/blog/`
probe: baseline — first read of a sitemap without dates: its 32 pages are recorded, and the next fire's probe lists the pages added since
notes …after 3 contributing runs. | 2026-11-05 (promotion): cited by published entries from 10 distinct runs (digest sources.promotion_due), promoted candidate to active. | 2026-12-06 health_cmd: no blog feed and no sitemap (both 404), so the probe reads the blog listing page as an undated sitemap (v4.68: 32 post links, compared with the last fire's read). Prompted by the 2026-12-06T0355Z-intel retro R5.

## dsb-basel-stadt — Kanton Basel-Stadt, Datenschutzbeauftragte (news and binding instructions) [standard/candidate, rotation, lookback 170 h, bridge, rel A]
url https://www.bs.ch/datenschutzbeauftragte
notes …sting the bs-ch-medienmitteilungen record sweeps. Low cadence. FETCH: `url --direct https://www.bs.ch/datenschutzbeauftragte`, regex href="(/news/[^"]+)", then `extract` per item. | 2026-11-26 intel run: source_health read the department page as content with no security vocabulary (a data-protection authority); content_scope general-news so the probe judges readability and recency, not vocabulary.

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 170 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

## govcert-at — GovCERT Austria [standard/active, rotation, lookback 170 h, bridge, rel A]
url https://www.govcert.gv.at/en/
notes …-tier source 'cert-at'. fetch_method corrected to webfetch. Not demoted: a content-model correction, not a transport failure. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ncc-research — NCC Group Research [standard/active, rotation, lookback 170 h, bridge, rel B]
url https://www.nccgroup.com/research-blog/ · recipe `sitemap https://www.nccgroup.com/research-blog/ --prefix https://www.nccgroup.com/research/`
probe: baseline — first read of a sitemap without dates: its 14 pages are recorded, and the next fire's probe lists the pages added since
notes …ies the date. | 2026-12-06 listing carries no dates on any transport; per-article extract gives only date_guess for most posts. | 2026-12-06 health_cmd: the site sitemap omits research posts and no feed exists, so the probe reads the research-blog listing page as an undated sitemap (v4.68: links under /research/, compared with the last fire's read). Prompted by the 2026-12-06T0355Z-intel retro R5.

## parlament-ch-odata — Swiss Parliament web service (Curia Vista business items, OData) [standard/candidate, rotation, lookback 170 h, bridge, rel A]
url https://ws.parlament.ch/odata.svc/Business · recipe `url --direct https://ws.parlament.ch/odata.svc/Business?$filter=Language%20eq%20'DE'%20and%20substringof('Cyber',Title)&$orderby=SubmissionDate%20desc&$top=5&$format=json&$select=Title,SubmissionDate,BusinessShortNumber`
notes …oot answers the probe with nothing readable. | 2026-12-03 (platform review): one affair's status, status date and texts: url --direct "https://ws.parlament.ch/odata.svc/Business?$filter=ID%20eq%20<AffairId>%20and%20Language%20eq%20'DE'&$format=json" (from the demoted duplicate parlament-ch-curia-vista-odata, 2026-10-03T0404Z-intel). A $select clause on that query timed out, the plain filter works.

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 170 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, rotation, lookback 170 h, bridge, rel B]
url https://www.rbb24.de/politik/
notes …lin Senate-department disclosures (EDR licences for 5 percent of devices, BSI warning history, Berlin-CERT responsibility chain) from the victims' own written answers; covers German state and municipal administration incidents. No RSS link surfaced on the article page; `extract <article URL>` reads articles in full, the politics listing needs drilling. Candidate: promote after 3 contributing runs.

## swisspost-cybersecurity — Swiss Post Cybersecurity (swisspost-cybersecurity.ch) [standard/candidate, rotation, lookback 170 h, rss, rel C]
url https://www.swisspost-cybersecurity.ch/news · feed https://www.swisspost-cybersecurity.ch/news/rss.xml
probe: stale-feed — 2026-10-05
notes …ck reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled. | 2026-12-05 (2026-12-05T0355Z-intel) feed reads directly, 3 dated items, newest 2026-10-05 (61 d, limit 60): quiet marketing-only feed, not dead; stays a candidate, retire if a later sweep still shows no threat content.

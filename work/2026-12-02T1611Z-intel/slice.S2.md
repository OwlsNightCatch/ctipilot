# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (`news-search` in DE/FR/IT)? What changed in the obligations landscape per the standing policy watch in your brief (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 33 records (window 24 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row).

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 24 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: quiet, 0 unseen in-window item(s) — newest item 2026-11-19

## enisa — ENISA [essential/active, essential, lookback 24 h, webfetch, rel A]
url https://www.enisa.europa.eu/news
notes …ecipe available. No in-window item recovered. | 2026-09-30 intel run: `extract` on /news now returns the featured-news block. | 2026-10-02 (2026-10-02T0404Z-intel): the /news listing is undated; per-item dates need `extract` on each article (frontmatter date), one fetch per item. | 2026-10-17 (2026-10-17T0256Z-intel): S2: extract returns the news listing, and extract of each item carries its date.

## heise-sec — heise Security [essential/active, essential, lookback 24 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 1 unseen in-window item(s), 5 triaged and dropped by an earlier fire
  - 2026-12-02 Krypto-kalypse abgewendet – und jetzt Business as usual? <https://www.heise.de/hintergrund/Krypto-kalypse-abgewendet-und-jetzt-Business-as-usual-11545035.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 24 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 1 unseen in-window item(s), 6 triaged and dropped by an earlier fire
  - 2026-12-02 Finma warnt den Finanzplatz vor KI-Risiken <https://www.inside-it.ch/finma-warnt-den-finanzplatz-vor-ki-risiken-20261202>
notes …NEXT_DATA__ JSON. | 2026-11-07 run 2026-11-07T0256Z-intel: article bodies come from `url --direct <article>` (full text in the embedded __NEXT_DATA__ JSON); `extract` cuts the body off at the paywall.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus
notes …im-fokus|aktuelle-vorfaelle>`, split on `class="card card--default card--clickable`; the card__title regex returns titles again (earlier note said they had vanished). | 2026-11-25 intel fire (v4.25): bacs.admin.ch "im-fokus" and the card-split recipe (`url --direct` plus tag-stripping; slugs /de/26-<topic>-de and /de/26wNN-de) remain valid; the BACS AI-agent publication of 2026-11-24 came from it.

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle
notes …re no longer in class="card__title" on the listing; take hrefs and dates from `url --direct`, then `extract` each href for title and body. | 2026-11-15: recipe confirmed: `url --direct https://www.bacs.admin.ch/de/<medienmitteilungen|im-fokus|aktuelle-vorfaelle>`, split on `class="card card--default card--clickable`; the card__title regex returns titles again (earlier note said they had vanished).

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 24 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen
notes …e>`, split on `class="card card--default card--clickable`; the card__title regex returns titles again (earlier note said they had vanished). | 2026-11-23 run (2026-11-23T0355Z-intel): BACS listing recipe confirmed by S2: `url --direct https://www.bacs.admin.ch/de/<medienmitteilungen|im-fokus|aktuelle-vorfaelle>`, split on the card class, date in meta-info__item; newest Medienmitteilung 2026-11-05.

## cisa-news — CISA News [standard/active, new, lookback 62 h, webfetch, rel A]
url https://www.cisa.gov/news-events/news · feed https://www.cisa.gov/news.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-02 Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities <https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities>
notes …-10-19 intel run S2: `feed https://www.cisa.gov/news.xml` silently falls back to the jina reader and returns undated items; the dated listing reads with WebFetch https://www.cisa.gov/news-events/news.

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 24 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 1 unseen in-window item(s), 10 triaged and dropped by an earlier fire
  - 2026-12-02 Rilevate vulnerabilità in OpenSSL <https://www.acn.gov.it/portale/w/rilevate-vulnerabilita-in-openssl>
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 24 h, bridge, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-02T05:40Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 ClubVET Shop : des pirates volent les données bancaires des clients lors de leurs achats <https://www.cyberattaque.org/clubvet-shop-une-fausse-page-paiement-permet-a-des-pirates-de-voler-les-donnees-bancaires-des-clients/>
  - 2026-12-02 Cyberattaques contre les OPCO : L’Opcommerce frappé à son tour <https://www.cyberattaque.org/cyberattaques-contre-les-opco-lopcommerce-frappe-a-son-tour/>
  - 2026-12-02 Cyberattaque : la BRED Banque Populaire confirme une fuite de données <https://www.cyberattaque.org/cyberattaque-la-bred-banque-populaire-confirme-une-fuite-de-donnees/>
  - 2026-12-02 Constructys : l’OPCO de 244 000 entreprises de la construction victime d’une fuite de données <https://www.cyberattaque.org/constructys-lopco-de-244-000-entreprises-de-la-construction-victime-dune-fuite-de-donnees/>
  - 2026-12-02 EssilorLuxottica : une nouvelle fuite de 183 000 comptes professionnels sur le darkweb <https://www.cyberattaque.org/essilorluxottica-une-nouvelle-fuite-de-183-000-comptes-professionnels-sur-le-darkweb/>
  - 2026-12-02 WordPress : une faille critique exploitée dans l’extension WP Rocket utilisée par 5,5M de sites <https://www.cyberattaque.org/wordpress-une-faille-critique-exploitee-dans-lextension-wp-rocket-utilisee-par-55m-de-sites/>
  - 2026-12-02 Saint-Agrève, Devesset, Gravières… les sites de sept communes visés par des hackers <https://www.cyberattaque.org/saint-agreve-devesset-gravieres-les-sites-de-sept-communes-vises-par-des-hackers/>
  - 2026-12-02 Criteo : un ransomware menace de publier 100 Go de données <https://www.cyberattaque.org/criteo-un-ransomware-menace-de-publier-100-go-de-donnees/>
  - 2026-12-02 USB2Shell : une clé USB peut prendre le contrôle d’un PC Linux, même verrouillé <https://www.cyberattaque.org/usb2shell-linux-cle-usb-cve-2026-98232/>
  - 2026-12-02 La Pharmacie Rolland à Ajaccio victime d’une cyberattaque : 16 000 clients en fuite <https://www.cyberattaque.org/la-pharmacie-rolland-a-ajaccio-victime-dune-cyberattaque-16-000-clients-en-fuite/>
notes …re (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept. | 2026-12-02 2026-12-02 (platform review, v4.40): rss_url set from feed autodiscovery, so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 24 h, webfetch, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 8 unseen in-window item(s)
  - 2026-12-02 Scality et Inria créent SHAD, un benchmark pour mieux diagnostiquer les anomalies des infrastructures IT <https://www.lemondeinformatique.fr/infrastructure-cloud/scality-et-inria-creent-shad-un-benchmark-pour-mieux-diagnostiquer-les-anomalies-des-infrastructures-it>
  - 2026-12-02 MWM lève 150 M$ avec Agila Capital <https://www.lemondeinformatique.fr/donnees-ia/mwm-leve-150-m-avec-agila-capital-et-reprend-son-independance-capitalistique>
  - 2026-12-02 Neura Robotics va ouvrir un centre d'entraînement pour robots en Espagne <https://www.lemondeinformatique.fr/it-direction/neura-robotics-va-ouvrir-un-centre-d-entrainement-pour-robots-en-espagne>
  - 2026-12-02 Amazon investit 100 M$ dans les laboratoires autonomes et étend son offre IA avec Quick <https://www.lemondeinformatique.fr/poste-travail/amazon-investit-100-m-dans-les-laboratoires-autonomes-et-etend-son-offre-ia-avec-quick>
  - 2026-12-02 Black Friday : comment éviter que les assistants IA recommandent des promotions dépassées ? <https://www.lemondeinformatique.fr/donnees-ia/black-friday-comment-eviter-que-les-assistants-ia-recommandent-des-promotions-depassees>
  - 2026-12-02 Avec Project C2, AWS traque les bugs logiciels que l'IA ne détecte pas <https://www.lemondeinformatique.fr/donnees-ia/avec-project-c2-aws-traque-les-bugs-logiciels-que-l-ia-ne-detecte-pas>
  - 2026-12-02 OpenAI veut freiner la course à la superintelligence artificielle <https://www.lemondeinformatique.fr/donnees-ia/openai-veut-freiner-la-course-a-la-superintelligence-artificielle>
  - 2026-12-01 Free Pro décroche SecNumCloud 3.2 pour son cloud privé <https://www.lemondeinformatique.fr/infrastructure-cloud/free-pro-decroche-secnumcloud-3-2-pour-son-cloud-prive>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 24 h, webfetch, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: partial, 0 unseen in-window item(s), 1 already cited, 19 triaged and dropped by an earlier fire — every item the feed holds is cited or triaged, but it reaches back only to 2026-12-02T08:00Z · the feed reaches back only to 2026-12-02T08:00Z: read the listing for what the source published between the lookback start and then
notes …-12 (2026-11-12T0255Z-intel): health_cmd set to the RSS feed (`feed https://www.netzwoche.ch/rss.xml` reads dated items); the homepage probe returned no security vocabulary. | 2026-11-15: `url https://www.netzwoche.ch/tags/cyberangriff` lists the newest Swiss cyber items (/news/<date>/<slug> hrefs) without a feed and `extract <article>` reads the body; WebFetch is no longer needed for the listing.

## nl-times — NL Times [standard/active, new, lookback 24 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: undated, 8 unseen in-window item(s)
  -  Former online show editor arrested over alleged child sexual abuse <https://nltimes.nl/2026/12/02/former-online-show-editor-arrested-alleged-child-sexual-abuse>
  -  French group Safran in talks to acquire majority stake in Dutch-listed Theon <https://nltimes.nl/2026/12/02/french-group-safran-talks-acquire-majority-stake-dutch-listed-theon>
  -  NS begins cancelling trips due to dirty trains as cleaners’ strike drags on <https://nltimes.nl/2026/12/02/ns-begins-cancelling-trips-due-dirty-trains-cleaners-strike-drags>
  -  Prosecutors recommend 8.5 years in prison for former footballer Quincy Promes <https://nltimes.nl/2026/12/02/prosecutors-recommend-85-years-prison-former-footballer-quincy-promes>
  -  Reservation system used by many Dutch restaurants hacked; Customers scammed on WhatsApp <https://nltimes.nl/2026/12/02/reservation-system-used-many-dutch-restaurants-hacked-customers-scammed-whatsapp>
  -  Suspect briefly arrested over “direct involvement” in railroad sabotage on Prinsjesdag <https://nltimes.nl/2026/12/02/suspect-briefly-arrested-direct-involvement-railroad-sabotage-prinsjesdag>
  -  Cop sentenced to community service for using excessive force at anniversary party <https://nltimes.nl/2026/12/02/cop-sentenced-community-service-using-excessive-force-anniversary-party>
  -  Oefelt dentist losing patients in droves after hosting neo-Nazi cage fight <https://nltimes.nl/2026/12/02/oefelt-dentist-losing-patients-droves-hosting-neo-nazi-cage-fight>
notes …s -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, new, lookback 24 h, webfetch, rel C]
url https://www.swisscybersecurity.net/ · feed https://www.swisscybersecurity.net/rss.xml
probe: new, 8 unseen in-window item(s)
  - 2026-12-02 Finma rechnet mit steigenden Cyberrisiken für den Finanzsektor <https://www.swisscybersecurity.net/news/2026-12-02/finma-rechnet-mit-steigenden-cyberrisiken-fuer-den-finanzsektor>
  - 2026-12-02 KI fordert die Kryptologie heraus <https://www.swisscybersecurity.net/news/2026-12-02/ki-fordert-die-kryptologie-heraus>
  - 2026-12-02 Tiere auf Trampolinen gab es auch vor KI schon <https://www.swisscybersecurity.net/netzwitzig/2026-12-02/tiere-auf-trampolinen-gab-es-auch-vor-ki-schon>
  - 2026-12-02 KI-Agenten greifen zehn Schweizer Institutionen an <https://www.swisscybersecurity.net/news/2026-12-02/ki-agenten-greifen-zehn-schweizer-institutionen-an>
  - 2026-12-02 AWS lanciert Tools für vertrauenswürdige KI-Agenten <https://www.swisscybersecurity.net/news/2026-12-02/aws-lanciert-tools-fuer-vertrauenswuerdige-ki-agenten>
  - 2026-12-02 Cybersecurity in KMUs: einfacher Einstieg, grosse Hebel und gemeinsame Kräfte <https://www.swisscybersecurity.net/news/2026-12-02/cybersecurity-in-kmus-einfacher-einstieg-grosse-hebel-und-gemeinsame-kraefte>
  - 2026-12-02 Betrüger nutzen Microsoft-Logins für Schneeball-Phishing <https://www.swisscybersecurity.net/news/2026-12-02/betrueger-nutzen-microsoft-logins-fuer-schneeball-phishing>
  - 2026-12-02 Update: Basler Finanzdepartement wehrt sich gegen Stopp der VPN-Auslagerung <https://www.swisscybersecurity.net/news/2026-11-26/basler-datenschutzbeauftragte-untersagt-vpn-auslagerung-an-us-amerikanischen>
notes …record every fire instead of waiting for rotation (20 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## europol-newsroom — Europol newsroom [standard/active, new, lookback 24 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 8 unseen in-window item(s)
  -  Two convicted child sexual offenders arrested thanks to EU Most Wanted campaign <https://www.europol.europa.eu/media-press/newsroom/news/two-convicted-child-sexual-offenders-arrested-thanks-to-eu-most-wanted-campaign>
  -  19 arrested in EUR 153 million fuel fraud crackdown <https://www.europol.europa.eu/media-press/newsroom/news/19-arrested-in-eur-153-million-fuel-fraud-crackdown>
  -  Operation OPSON XV dismantles food fraud networks, seizing EUR 79 million in counterfeit products <https://www.europol.europa.eu/media-press/newsroom/news/operation-opson-xv-dismantles-food-fraud-networks-seizing-eur-79-million-in-counterfeit-products>
  -  Law enforcement follow crypto money trail behind billion-euro illegal streaming industry <https://www.europol.europa.eu/media-press/newsroom/news/law-enforcement-follow-crypto-money-trail-behind-billion-euro-illegal-streaming-industry>
  -  Over 70 women identified as victims of trafficking network operating across nine European countries <https://www.europol.europa.eu/media-press/newsroom/news/over-70-women-identified-victims-of-trafficking-network-operating-across-nine-european-countries>
  -  Law enforcement dismantle cocaine network from Ecuador to Europe <https://www.europol.europa.eu/media-press/newsroom/news/law-enforcement-dismantle-cocaine-network-ecuador-to-europe>
  -  354 dark web vendors and buyers arrested in Europol-coordinated global crackdown <https://www.europol.europa.eu/media-press/newsroom/news/354-dark-web-vendors-and-buyers-arrested-in-europol-coordinated-global-crackdown>
  -  6.4 million victim datasets secured in international operation against malware networks <https://www.europol.europa.eu/media-press/newsroom/news/64-million-victim-datasets-secured-in-international-operation-against-malware-networks>
notes …l --direct <item>` and its datePublished give them. | 2026-11-16 (intel): recipe confirmed. Item dates come from `url --direct <item URL>` (datePublished); the body is in window.SERVER_DATA node.body.

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 24 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: new, 1 unseen in-window item(s), 8 triaged and dropped by an earlier fire
  - 2026-12-02 Cyberattaques par agents IA: dix institutions suisses visées <https://www.ictjournal.ch/news/2026-12-02/cyberattaques-par-agents-ia-dix-institutions-suisses-visees>
notes …. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 24 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 25 unseen in-window item(s), 1 already cited, 22 triaged and dropped by an earlier fire
  - 2026-12-02 Krieg in der Ukraine – Russische Drohne stürzt vor deutscher Botschaft in Kiew ab <https://www.srf.ch/news/international/ukraine/krieg-in-der-ukraine-russische-drohne-stuerzt-vor-deutscher-botschaft-in-kiew-ab>
  - 2026-12-02 Hollywood in Zürich – George Clooney dreht in der Altstadt <https://www.srf.ch/news/schweiz/hollywood-in-zuerich-george-clooney-dreht-in-der-altstadt>
  - 2026-12-02 Wintersession des Parlaments – Die höchste Schweizerin Katja Christ lässt sich in Basel feiern <https://www.srf.ch/news/schweiz/wintersession-des-parlaments-die-hoechste-schweizerin-katja-christ-laesst-sich-in-basel-feiern>
  - 2026-12-02 Ski-Ass zuletzt «nur» 22. – Meillard leidet an Virus – Regeneration eingeschränkt <https://www.srf.ch/sport/ski-alpin/weltcup-maenner/ski-ass-zuletzt-nur-22-meillard-leidet-an-virus-regeneration-eingeschraenkt>
  - 2026-12-02 Bundesratswahlen – Michael Graber: Vom Polit-Rabauken zum Bundesratsanwärter <https://www.srf.ch/news/schweiz/bundesratswahlen-michael-graber-vom-polit-rabauken-zum-bundesratsanwaerter>
  - 2026-12-02 Blonde Mähne gab den Ausschlag – Ein Tiefseewurm namens Dolly Parton <https://www.srf.ch/wissen/natur-tiere/blonde-maehne-gab-den-ausschlag-ein-tiefseewurm-namens-dolly-parton>
  - 2026-12-02 Nylonschnüre gegen Basejumper – Person nach Gefährdung von Basejumpern festgenommen <https://www.srf.ch/news/schweiz/nylonschnuere-gegen-basejumper-person-nach-gefaehrdung-von-basejumpern-festgenommen>
  - 2026-12-02 24 Milliarden für die Armee – Rüstungsfinanzierung: Ein Drama (noch) ohne Schlussakt <https://www.srf.ch/news/schweiz/24-milliarden-fuer-die-armee-ruestungsfinanzierung-ein-drama-noch-ohne-schlussakt>
  - 2026-12-02 NHL-Legende neu an Seitenlinie – «Ich kann fordernd sein»: Olli Jokinen soll Biel wachrütteln <https://www.srf.ch/sport/eishockey/national-league/nhl-legende-neu-an-seitenlinie-ich-kann-fordernd-sein-olli-jokinen-soll-biel-wachruetteln>
  - 2026-12-02 Online-Abzocke – Warum Scamming alle treffen kann – und was dagegen hilft <https://www.srf.ch/news/schweiz/online-abzocke-warum-scamming-alle-treffen-kann-und-was-dagegen-hilft>
  - 2026-12-02 XXXLutz und Ikea – Zwei Möbelgiganten kämpfen um die Kunden – auch mit Preiskampf <https://www.srf.ch/news/wirtschaft/xxxlutz-und-ikea-zwei-moebelgiganten-kaempfen-um-die-kunden-auch-mit-preiskampf>
  - 2026-12-02 Küchenmaschinen im Test – Eine gute Küchenmaschine gibt es bereits für 212 Franken <https://www.srf.ch/sendungen/kassensturz-espresso/tests/haushaltsgeraete/kuechenmaschinen-im-test-eine-gute-kuechenmaschine-gibt-es-bereits-fuer-212-franken>
  - … 13 more in work/<run-id>/probe.json
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## nextgov-fcw — Nextgov/FCW (US federal cybersecurity reporting) [standard/active, new, lookback 24 h, rss, rel B]
url https://www.nextgov.com/cybersecurity/ · feed https://www.nextgov.com/rss/cybersecurity/
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire
  - 2026-12-02 Amazon flags nearly 3,900 attempts by suspected North Korean operatives to land jobs <https://www.nextgov.com/cybersecurity/2026/12/amazon-flags-nearly-3900-attempts-suspected-north-korean-operatives-land-jobs/417509/>
notes … probed. | 2026-11-21 (2026-11-21T0355Z-intel): S4: `feed https://www.nextgov.com/rss/cybersecurity/ 15` returns dated items and `extract` reads articles; rss_url set and fetch_method switched to rss.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 12 unseen in-window item(s), 28 triaged and dropped by an earlier fire · the feed reaches back only to 2026-12-01T17:46Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 Papst verurteilt Angriffe auf Kirchen und Kloster im Westjordanland <https://www.tagesschau.de/ausland/asien/papst-angriffe-kirchen-westjordanland-100.html>
  - 2026-12-02 China hat laut US-Verteidigungsministerium neue Waffe im All getestet <https://www.tagesschau.de/ausland/amerika/usa-china-waffen-weltraum-100.html>
  - 2026-12-01 Viele Tote bei Bootsunglück vor Mauretanien befürchtet <https://www.tagesschau.de/ausland/afrika/mauretanien-migranten-102.html>
  - 2026-12-01 Reaktionen auf Ford-Produktionsstopp in Köln: "Die Entscheidung von Ford ist bitter" <https://www.tagesschau.de/inland/innenpolitik/ford-aus-reaktionen-100.html>
  - 2026-12-01 Xi empfängt Kim in Peking: Mit militärischen Ehren für die sozialistische Sache <https://www.tagesschau.de/ausland/asien/kim-jong-un-xi-100.html>
  - 2026-12-01 Partei legt Papier mit 111 Thesen vor: Rückt die SPD nach links? <https://www.tagesschau.de/inland/innenpolitik/spd-111-thesen-100.html>
  - 2026-12-01 Zwei mutmaßliche Russland-Spione in Bayern angeklagt <https://www.tagesschau.de/inland/regional/bayern/geplante-toetungsoperation-russland-spione-100.html>
  - 2026-12-01 Britischer Schauspieler und Oscar-Preisträger Michael Caine gestorben <https://www.tagesschau.de/kultur/michael-caine-oscarpreistraeger-tot-100.html>
  - 2026-12-01 Was der Produktionsstopp bei Ford für Köln und die Region bedeutet <https://www.tagesschau.de/wirtschaft/unternehmen/ford-koeln-autoproduktion-stopp-100.html>
  - 2026-12-01 Militante israelische Siedler greifen Kirchen im Westjordanland an <https://www.tagesschau.de/ausland/asien/siedler-angriffe-westjordanland-100.html>
  - 2026-12-01 Europäer wollen Evakuierung kranker Kinder aus Gaza unterstützen <https://www.tagesschau.de/ausland/asien/europaeische-initiative-kinder-gazastreifen-100.html>
  - 2026-12-01 US-Demokraten wählen Schumer zum Mehrheitsführer im Senat <https://www.tagesschau.de/ausland/amerika/usa-schumer-senat-mehrheitsfuehrer-100.html>
notes …notifications, Bundestag, supermarket refrigeration wave); RSS https://www.tagesschau.de/xml/rss2/ reads direct and article pages read with extract. Candidate: promote to active after 3 contributing runs. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 24 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 16 unseen in-window item(s), 29 triaged and dropped by an earlier fire
  - 2026-12-02 Diksmuide stapt naar Raad voor Vergunningsbetwistingen tegen vergunning voor pluimveebedrijf <https://vrtnws.be/p.M9mGqAJbd>
  - 2026-12-02 Mensensmokkelaar krijgt 37 maanden cel na wilde achtervolging in De Haan <https://vrtnws.be/p.43pK0Gwb5>
  - 2026-12-02 Buren herdenken vermoorde Tania Van Kerkhoven met steentjesactie in Brilschanspark <https://vrtnws.be/p.lObaKayko>
  - 2026-12-02 Roeselare verdubbelt nachtopvang voor mensen die dakloos zijn, maar oproepen blijven komen <https://vrtnws.be/p.jGkaVZJm8>
  - 2026-12-02 Parket Antwerpen vraagt DNA van daders vóór 2002 op te nemen in databank: "Extra kansen op identificatie" <https://vrtnws.be/p.QAbGpyEvj>
  - 2026-12-02 Jobbeurs in Lanaken moet ontslagen werknemers van Celanese aan nieuw werk helpen <https://vrtnws.be/p.Yb5GN5jen>
  - 2026-12-02 Koning Filip reist mee met pendelaars tussen Antwerpen en Brussel: "Ik ga de trein meer gebruiken" <https://vrtnws.be/p.RaJG50EW6>
  - 2026-12-02 Dennenboom van Luk uit Langdorp versiert het centrum als kerstboom: "Met kraan over garage getild" <https://vrtnws.be/p.11pa9eWRW>
  - 2026-12-02 Sluiting van stadsfitness Lange Munte in Kortrijk zorgt voor protest: "Begrijpe wie kan!" <https://vrtnws.be/p.APQ9D0QWy>
  - 2026-12-02 Google-datacenter in armste gemeente van Wallonië is volgens overheid "volstrekt illegaal" <https://vrtnws.be/p.11pap5pdW>
  - 2026-12-02 Kan je straks veilig zwemmen aan de Oude Kaai in Turnhout? Provincie neemt waterstalen <https://vrtnws.be/p.5wa9D09Dx>
  - 2026-12-02 Wandelaars, fietsers en gemeenten voeren in Lier actie tegen aanpassing van decreet over trage wegen <https://vrtnws.be/p.APQ9DPebD>
  - … 4 more in work/<run-id>/probe.json
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 24 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 4 unseen in-window item(s)
  - 2026-12-02 Spotifys «2026 Wrapped» ist da! Das sind unsere Topsongs – und deiner? <https://www.watson.ch/digital/leben/253984729-spotify-wrapped-2026-das-sind-unsere-lieblingssongs>
  - 2026-12-02 5 Jahre E-Auto: Ist der Akku nun Schrott? Ich hab's getestet <https://www.watson.ch/digital/auto/304011256-5-jahre-e-auto-akkutest-verraet-zustand>
  - 2026-12-02 Plus 49 Prozent: E-Autos legen weiter kräftig zu, Benziner brechen ein <https://www.watson.ch/schweiz/digital/265729948-plus-49-prozent-e-autos-legen-weiter-kraeftig-zu-benziner-brechen-ein>
  - 2026-12-02 Finma erwartet steigende Risiken aus Cyberangriffen und Sanktionen <https://www.watson.ch/wirtschaft/schweiz/432747835-finma-erwartet-steigende-risiken-aus-cyberangriffen-und-sanktionen>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## polizeiticker-ch — Polizeiticker Schweiz (relay of cantonal police and authority communiques) [standard/candidate, new, lookback 24 h, rss, rel C]
url https://polizeiticker.ch/ · feed https://polizeiticker.ch/rss
probe: new, 5 unseen in-window item(s), 15 triaged and dropped by an earlier fire · the feed reaches back only to 2026-12-02T11:19Z: read the listing for what the source published between the lookback start and then
  - 2026-12-02 Haag SG – Zwei schwer verletzte Lenker nach Frontalkollision <https://polizeiticker.ch/artikel/haag-sg-zwei-schwer-verletzte-lenker-nach-frontalkollision-296753>
  - 2026-12-02 Polizei St. Gallen gibt Tipps für einen sicheren Kindergartenweg <https://polizeiticker.ch/artikel/polizei-st-gallen-gibt-tipps-fuer-einen-sicheren-kindergartenweg-296751>
  - 2026-12-02 Kantonspolizei Uri sucht Nachwuchskräfte und lädt Interessierte ein <https://polizeiticker.ch/artikel/kantonspolizei-uri-sucht-nachwuchskraefte-und-laedt-interessierte-ein-296749>
  - 2026-12-02 Lidl ruft getrocknete Feigen wegen Schimmelpilzen zurück <https://polizeiticker.ch/artikel/lidl-ruft-getrocknete-feigen-wegen-schimmelpilzen-zurueck-296747>
  - 2026-12-02 Flüelen UR – Vier Verletzte bei Unfall durch umgekippten Anhänger <https://polizeiticker.ch/artikel/flueelen-ur-vier-verletzte-bei-unfall-durch-umgekippten-anhaenger-296745>
notes …nd.ch answered 403 on every transport; relays communiques of every canton in one feed, high volume of non-cyber items, so filter on Cyber, Hacker, Phishing, Datenabfluss, Ransomware, Server. Relay of official text, reliability C. Added as a candidate. | 2026-11-20: relay of every canton's communiques, mostly non-cyber items, so content_scope general-news (readable, dated and current is the check).

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 24 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 2 unseen in-window item(s)
  - 2026-12-02 «Gegen SVP-Grossrat Joël Thüring wurde Anklage wegen ‹mehrfacher, teilweise planmässiger Verleumdung› erhoben worden sein.» <https://onlinereports.ch/a/gelesen-gedacht-baz-ueber-joel-thuering-27-november-2026>
  - 2026-12-02 Wer hat Angst vorm Gänsewürger? <https://onlinereports.ch/a/das-wort-zum-bild-wer-hat-angst-vorm-gaensewuerger>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## vd-grand-conseil — Etat de Vaud, Grand Conseil (session agendas) [standard/candidate, rotation, lookback 62 h, bridge, rel A]
url https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/seance-gc/1033714
notes … cyber, DGNSI and incident vocabulary. Candidate: promote to active after 3 contributing runs. | 2026-11-16 (intel): `extract` of the sessions list drops hrefs; use `url --direct` and match the detail-seance links. | 2026-11-23 run (2026-11-23T0355Z-intel): the record URL is the 2026-11-03 session; `url --direct https://www.vd.ch/gc/seances-du-grand-conseil` lists detail-seance links newest first.

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 38 h, bridge, rel A]
url https://www.ots.at/ · recipe `extract https://www.ots.at/presseaussendung/OTS_20260930_OTS0034/wien-datensicherheit-hat-hohen-stellenwert-sicherheitsluecke-umgehend-geschlossen`
notes … newest releases (about 3 h), so a 168 h lookback sweep is impossible through it. | 2026-11-03 (S2): the feed holds only about 3 h of releases, so a 145 h lookback is impossible, and the sampled content is party-political press releases; consider retiring. | 2026-11-25 intel fire (v4.25): the feed holds only hours to about 1.5 days, so a 146 to 168 h lookback cannot be swept; retirement candidate.

## govcert-at — GovCERT Austria [standard/active, rotation, lookback 38 h, webfetch, rel A]
url https://www.govcert.gv.at/en/
notes …://www.govcert.gv.at/sitemap.xml returns 200 but lists only 25 static institutional pages (newest lastmod 2026-01-02) — this host publishes no advisory or news stream; GovCERT Austria's operational advisories reach readers through cert.at, tracked separately as the essential-tier source 'cert-at'. fetch_method corrected to webfetch. Not demoted: a content-model correction, not a transport failure.

## lab52 — Lab52 (S2 Grupo) [standard/active, rotation, lookback 38 h, jina, rel B]
url https://lab52.io/blog/ · feed https://lab52.io/blog/feed/
probe: failed — rlopen error [Errno 104] Connection reset by peer>); jina=(reader proxy failed for https://lab52.io/blog/feed/: key …BL1ygD: balance exhausted (HTTP 402); anony
notes …t SSL reset, WebFetch 503, reader pool 402 on every key; WebSearch cache shows the newest post 2026-10-01/05; no recipe found. | 2026-11-24 intel fire (v4.25): `extract https://lab52.io/blog/` was served through the jina reader while a key had credit and `jina <URL> html` returns the dated post list; newest post 2026-10-05, nothing in window. Direct feed and sitemap still reset the TLS connection.

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, rotation, lookback 38 h, bridge, rel B]
url https://www.swissinfo.ch/ger/
notes …s://www.swissinfo.ch/ger/alle-news-in-kuerze/`; the home page returns no article hrefs. | 2026-11-06 (S4): `url --direct https://www.swissinfo.ch/ger/` lists Keystone-SDA headlines with hrefs and `extract` reads each article. | 2026-11-12 (S2): neither listing carries dates; the dated cash.ch news sitemap (https://www.cash.ch/sitemap-news.xml) is the working route to the same Keystone-SDA stories.

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, rotation, lookback 24 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `--max-chars 100000 url --direct https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
notes …| 2026-12-02 (platform review): the listing page is a client-rendered search app (its earlier relevant health verdict came from script code), so the health check now reads the export sitemap the recipe uses, newest first with lastmod stamps, and content_scope is general-news because most releases are not cyber items. Grep the release slugs for cyber, hacker, daten or angriff before extracting any.

## bfv-verfassungsschutz-de — Bundesamt für Verfassungsschutz (Germany) [standard/candidate, rotation, lookback 24 h, webfetch, rel A]
url https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · feed https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml · recipe `url --direct https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldungen.xml`
probe: failed — rlopen error [Errno 104] Connection reset by peer>); jina=(reader proxy failed for https://www.verfassungsschutz.de/SiteGlobals/Functions/RSSNewsFeed/AlleMeldun
notes …d when the in-container transport resets. | 2026-11-30 (same fire, final): fetch_method webfetch (its reader is the agent-side WebFetch, which reads the feed when the container's connection resets); tools/source_health.py now counts a TCP reset on the direct transport as the same wall as a 403, so the check classes it webfetch-only, handled, and reads it normally when the direct transport answers.

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, rotation, lookback 24 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen
notes …ontributing runs. | 2026-10-22 (main): content_scope: general-news, since the page is a general government press or audit listing whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope). | 2026-11-20 recipe: `extract` on the listing returns a CSS blob; use `url --direct`, regex href="(/medienmitteilungen/[^"]+)", then `extract` per item (S2).

## bsi-press — BSI (Bundesamt fuer Sicherheit in der Informationstechnik) Pressemitteilungen [standard/active, rotation, lookback 24 h, bridge, rel A]
url https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/pressemitteilungen_node.html
notes …2 re-confirmed the recipe: the listing HTML still carries no item hrefs and extract of the listing returns raw HTML; each /Presse2026/<yymmdd>_<slug>.html page reads cleanly with extract (verified on 261119_Lagebericht.html); items surface via heise-sec or WebSearch. | 2026-11-24 intel fire (v4.25): promoted candidate to active: cited by 3 or more distinct runs (state digest sources.promotion_due)

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, rotation, lookback 24 h, bridge, rel B]
url https://www.cash.ch/news · recipe `url https://www.cash.ch/sitemap-news.xml`
notes …eral news outlet: the news sitemap carries dated titles of which few are security-related, so the health check's relevance test does not apply (`content_scope: general-news`); filter slugs for cyber|hack|datenabfluss|ransomware|erpress as before. | 2026-10-26 (S2): The news sitemap is https://www.cash.ch/sitemap-news.xml (dated items with titles); https://www.cash.ch/sitemaps/news.xml returns 404.

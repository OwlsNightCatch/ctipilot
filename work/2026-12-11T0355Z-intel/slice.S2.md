# Your mission (S2)

What did home-region and neighbouring authorities publish in-window? Which incidents anywhere touched the region or sector with a transferable lesson, including local press on cantonal and communal bodies (the planner's press sweep closing `slice.S4.md` first, then `news-search` in DE/FR/IT for a named lead or a term it lacks)? What changed in the obligations landscape per the standing policy watch in your definition (an item only when it changes what defenders must or should do)? Shape: authority records first (single-source carve-out primaries for their own jurisdiction), then regional press, translated inline (it often runs days ahead of English coverage). Every incident lead pivots to the victim's statement or the owning authority's bulletin.

# Slice S2 — 51 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## cert-at — CERT.at (Austria) [essential/active, essential, lookback 26 h, rss, rel A]
url https://www.cert.at/de/meldungen · feed https://www.cert.at/cert-at.de.warnings.rss_2.0.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Kritische Sicherheitslücke in F5 BIG-IP APM - aktiv ausgenutzt - Hotfixes verfügbar <https://www.cert.at/de/warnungen/2026/12/kritische-sicherheitslucke-in-f5-big-ip-apm-aktiv-ausgenutzt-hotfixes-verfugbar> [covered? f5 big ip → 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution]
notes …ww.cert.at/cert-at.de.blog.rss_2.0.xml. Sweep `warnings` AND `current` each run; drill with `extract <item link>`. Warnings cadence 2-6 weeks so quiet periods are partly real. (2026-09-29T2134Z-audit)

## enisa — ENISA [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.enisa.europa.eu/news · recipe `sitemap https://www.enisa.europa.eu/sitemap.xml --prefix https://www.enisa.europa.eu/news/`
probe: quiet, 0 unseen in-window item(s) — newest item 2026-12-07 (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)

## heise-sec — heise Security [essential/active, essential, lookback 26 h, rss, rel B]
url https://www.heise.de/security/ · feed https://www.heise.de/security/feed.xml
probe: new, 6 unseen in-window item(s)
  - 2026-12-10 DHL meldet illegalen Zugriff auf interne Systeme <https://www.heise.de/news/DHL-meldet-illegalen-Zugriff-auf-interne-Systeme-11556848.html>
  - 2026-12-10 Kunden- und Bezahldaten abgeflossen: Neues Leck beim Portal NIUS <https://www.heise.de/news/Neues-Leck-beim-Portal-NIUS-Kunden-und-Bezahldaten-abgeflossen-11556766.html>
  - 2026-12-10 Anthropic-Rechenzentrum: Nscale fehlen Gelder für Weiterbau <https://www.heise.de/news/KI-Rechenzentrum-Nscale-stoppt-Bauarbeiten-fuer-Anthropic-11546147.html>
  - 2026-12-10 Ivanti: Kritische Lücken in ITSM und VTM, Forscher sehen ersten Angriffsversuch <https://www.heise.de/news/Sicherheitsupdates-Attacken-auf-Ivanti-ITSM-koennten-bevorstehen-11556066.html>
  - 2026-12-10 Lücken in F5 BIG-IP, Cisco Secure Email, .NET und WhatsApp attackiert <https://www.heise.de/news/Luecken-in-F5-BIG-IP-Cisco-Secure-Email-NET-und-WhatsApp-attackiert-11555654.html> [covered? f5 big ip → 2026-12-10/cve-2026-145717-f5-big-ip-apm-unauthenticated-code-execution]
  - 2026-12-10 Jetzt patchen! Attacken auf Firewalls von Palo Alto beobachtet <https://www.heise.de/news/Jetzt-patchen-Attacken-auf-Firewalls-von-Palo-Alto-beobachtet-11555870.html>
notes …0-11 quality audit: the feed holds about 20 items (3 days); for longer lookbacks list https://www.heise.de/thema/Cyberangriff (and /thema/Ransomware, /thema/Datenleck) with url, then extract articles.

## inside-it-ch — Inside IT Switzerland [essential/active, essential, lookback 26 h, rss, rel C]
url https://www.inside-it.ch/ · feed https://www.inside-it.ch/rss.xml
probe: new, 8 unseen in-window item(s)
  - 2026-12-10 Samsung übernimmt RZ-Ausrüster für 14,5 Milliarden <https://www.inside-it.ch/samsung-uebernimmt-rz-ausruester-fuer-14%252C5-milliarden-20261210>
  - 2026-12-10 Bern erneuert Microsoft-Lizenzen für 8,1 Millionen <https://www.inside-it.ch/bern-erneuert-microsoft-lizenzen-fuer-8%252C1-millionen-20261210>
  - 2026-12-10 Kundendaten von Chocolatier Läderach gestohlen <https://www.inside-it.ch/kundendaten-von-chocolatier-laederach-gestohlen-20261210>
  - 2026-12-10 Avaloq migriert Banken in die Oracle Cloud <https://www.inside-it.ch/avaloq-migriert-banken-in-die-oracle-cloud-20261210>
  - 2026-12-10 Nestlé bestätigt unbefugten Zugriff auf Geschäftsdaten <https://www.inside-it.ch/nestle-bestaetigt-unbefugten-zugriff-auf-geschaeftsdaten-20261210>
  - 2026-12-10 Graubünden baut Rechenzentrum in San Bernardino <https://www.inside-it.ch/graubuenden-baut-rechenzentrum-in-san-bernardino-20261210>
  - 2026-12-10 EU ebnet Weg für digitalen Euro <https://www.inside-it.ch/eu-ebnet-weg-fuer-digitalen-euro-20261210>
  - 2026-12-10 Cyberangriff trifft Abacus (Update) <https://www.inside-it.ch/cyberangriff-trifft-abacus-20261210>
notes …NEXT_DATA__ JSON. | 2026-11-07 run 2026-11-07T0256Z-intel: article bodies come from `url --direct <article>` (full text in the embedded __NEXT_DATA__ JSON); `extract` cuts the body off at the paywall.

## ncsc-ch-focus — NCSC Switzerland — Im Fokus [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/im-fokus · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26 kuehlsysteme de <https://www.bacs.admin.ch/de/26-kuehlsysteme-de>
notes …le bacs.admin.ch German sitemap (about 980 pages) also holds the warning pages of ncsc-ch-incidents, so a new page lists under both records. Press releases are on news.admin.ch (newnsb) and not in it.

## ncsc-ch-incidents — NCSC Switzerland — Aktuelle Vorfälle [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/aktuelle-vorfaelle · recipe `sitemap https://www.bacs.admin.ch/sitemap/de.xml 1500`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  26 kuehlsysteme de <https://www.bacs.admin.ch/de/26-kuehlsysteme-de>
notes …nce (slug titles, take each page's date from the page). The first read only records the pages. The same sitemap as ncsc-ch-focus (a new page lists under both): warnings live at /de/warnung-<topic>-de.

## bacs-press — Swiss Federal Office for Cybersecurity (BACS / NCSC.ch), press releases [essential/active, essential, lookback 26 h, bridge, rel A]
url https://www.bacs.admin.ch/de/medienmitteilungen · recipe `sitemap https://www.bacs.admin.ch/de/medienmitteilungen --prefix https://www.bacs.admin.ch/de/nsb?id=`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Mehr über «Globale Finanzflüsse sollen ökologische Risiken stärker berücksichtigen» <https://www.bacs.admin.ch/de/nsb?id=92294>
notes …ing read. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the listing's nsb?id= release links read as an undated sitemap (114 items).

## ccn-cert-es — CCN-CERT (Spain) [standard/candidate, new, lookback 26 h, rss, rel A]
url https://www.ccn.cni.es/es/actualidad-ccn · feed https://www.ccn.cni.es/es/actualidad-ccn?format=feed&type=atom
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 CCN-CERT AL 12/26 Explotación activa de vulnerabilidad en Microsoft .NET Framework (ASP.NET) <https://www.ccn.cni.es/es/actualidad-ccn/1421-ccn-cert-al-12-26-explotacion-activa-de-vulnerabilidad-en-microsoft-net-framework-asp-net> [covered? microsoft net framework → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
notes … cadence ~2 in Sept 2026 (AL 08/26 15 Sep, AL 09/26 28 Sep) with other CCN news in between; CERT-only content on the challenged host (technical reports, IA) stays reader-only. (2026-09-29T2134Z-audit)

## csirt-acn-it — CSIRT Italia (ACN) — Alert e bollettini [standard/active, new, lookback 26 h, rss, rel A]
url https://www.acn.gov.it/portale/en/csirt-italia/alert-e-bollettini · feed https://www.acn.gov.it/portale/feedrss/-/journal/rss/20119/723192
probe: new, 13 unseen in-window item(s)
  - 2026-12-10 Microsoft: rilevato sfruttamento in rete della CVE-2026-105519 <https://www.acn.gov.it/portale/w/microsoft-rilevato-sfruttamento-in-rete-della-cve-2026-105519>
  - 2026-12-10 Risolte vulnerabilità in prodotti Atlassian <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-atlassian-3>
  - 2026-12-10 Rilevate vulnerabilità in PostgreSQL <https://www.acn.gov.it/portale/w/rilevate-vulnerabilita-in-postgresql>
  - 2026-12-10 Risolte vulnerabilità in Apache HTTP Server <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-apache-http-server-1>
  - 2026-12-10 Risolte vulnerabilità in Jenkins <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-jenkins-2>
  - 2026-12-10 Disponibili PoC per lo sfruttamento di vulnerabilità in Wazuh <https://www.acn.gov.it/portale/w/disponibili-poc-per-lo-sfruttamento-di-vulnerabilita-in-wazuh-1>
  - 2026-12-10 Risolte vulnerabilità in prodotti Fortinet <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-fortinet-3>
  - 2026-12-10 Vulnerabilità in prodotti Palo Alto Networks <https://www.acn.gov.it/portale/w/vulnerabilita-in-prodotti-palo-alto-networks-3>
  - 2026-12-10 Risolte vulnerabilità in prodotti N-able <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-n-able-1>
  - 2026-12-10 Rilevate vulnerabilità in Erlang/OTP <https://www.acn.gov.it/portale/w/rilevate-vulnerabilita-in-erlang/otp-7>
  - 2026-12-10 Risolte vulnerabilità in prodotti PaperCut <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-prodotti-papercut>
  - 2026-12-10 Risolte vulnerabilità in MISP <https://www.acn.gov.it/portale/w/risolte-vulnerabilita-in-misp-3>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items csirt-acn-it`
notes …d the raw page with `url --direct` (the bulletin BL01/261123 table carries 81 ids with PoC and exploitation columns). Source of the 2026-11-29 AI-agent bulletin entry and the NoMachine installer item.

## cyberattaque-org — Cyberattaque.org [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.cyberattaque.org/feed/ · feed https://www.cyberattaque.org/feed/ · recipe `url --direct https://www.cyberattaque.org/feed/`
probe: new, 13 unseen in-window item(s)
  - 2026-12-10 Optic 2000 confirme une fuite de données massive après la cyberattaque d’Essilor <https://www.cyberattaque.org/optic-2000-confirme-une-fuite-de-donnees-massive-cyberattaque-essilor/>
  - 2026-12-10 Les données clients d’Aqua-Techniques en fuite après la cyberattaque d’Oxatis <https://www.cyberattaque.org/les-donnees-clients-daqua-techniques-en-fuite-apres-la-cyberattaque-doxatis/>
  - 2026-12-10 Cyberattaque chez Dedoles : près de cinq ans de données clients dérobées <https://www.cyberattaque.org/cyberattaque-chez-dedoles-pres-de-cinq-ans-de-donnees-clients-derobees/>
  - 2026-12-10 Cyberattaque chez hey! (Orange) : les données d’identité de 30 000 clients dérobées <https://www.cyberattaque.org/cyberattaque-chez-hey-orange-les-donnees-didentite-de-30-000-clients-derobees/>
  - 2026-12-10 Appart’City : les réservations des clients exposées après une cyberattaque <https://www.cyberattaque.org/appartcity-cyberattaque-fuite-donnees-clients-reservations/>
  - 2026-12-10 Palo Alto Networks : une faille activement ciblée peut mettre les pare-feu hors service <https://www.cyberattaque.org/palo-alto-networks-cve-2026-0342-faille-pan-os-pare-feu/> [covered? CVE-2026-0342 → 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw]
  - 2026-12-10 Simpliciti : les plateformes de réservation de transports à l’arrêt en France après une cyberattaque <https://www.cyberattaque.org/simpliciti-les-plateformes-de-reservation-de-transports-a-larret-en-france-apres-une-cyberattaque/>
  - 2026-12-10 Les données d’usagers de Clermont Auvergne Métropole en fuite après une cyberattaque <https://www.cyberattaque.org/les-donnees-dusagers-de-clermont-auvergne-metropole-en-fuite-apres-une-cyberattaque/>
  - 2026-12-10 Electro Dépôt : données clients, informations bancaires et cartes cadeaux dérobées après une cyberattaque <https://www.cyberattaque.org/electro-depot-donnees-clients-informations-bancaires-et-cartes-cadeaux-derobees-apres-une-cyberattaque/>
  - 2026-12-10 Cyberattaque de la DGFiP : la CNIL révèle les graves défaillances du fisc <https://www.cyberattaque.org/cyberattaque-dgfip-cnil-mise-en-demeure-defaillances-securite/>
  - 2026-12-10 Clickoutil : les données personnelles et les commandes des clients exposées Après une cyberattaque <https://www.cyberattaque.org/clickoutil-les-donnees-personnelles-et-les-commandes-des-clients-exposees-apres-une-cyberattaque/>
  - 2026-12-10 PayPal : des clients informés d’une fuite de données chez un prestataire <https://www.cyberattaque.org/paypal-des-clients-informes-cyberattaque-dune-fuite-de-donnees-chez-un-prestataire/>
  - … 1 more: `python3 tools/plan_sweep.py <run-id> --items cyberattaque-org`
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## dcod-ch — dcod.ch (Décodage — French-language daily cyberattack/incident roundup, Switzerland) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://dcod.ch/ · feed https://dcod.ch/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-10 CyberStrikeAI : des pirates compromettent un FAI en 13 minutes <https://dcod.ch/2026/12/10/cyberstrikeai-13-minutes/> [covered? cyberstrikeai → 2026-12-02/microsoft-ai-assisted-linux-intrusions-isp-cyberstrikeai; cyberstrikeai → 2026-11-29/csirt-italia-ai-agent-bulletin-deepseek-harness-pentagi]
  - 2026-12-10 L’OFCS publie deux méthodes pour renforcer la cyberrésilience <https://dcod.ch/2026/12/10/ofcs-renforcer-la-cyberresilience/>
  - 2026-12-10 Fuites de données : 12 vols de données majeurs du 10 décembre 2026 (dont Character.ai) <https://dcod.ch/2026/12/10/fuites-de-donnees-12-vols-de-donnees-majeurs-du-10-decembre-2026-dont-character-ai/>
  - 2026-12-10 Expresso 10.12 : Caspian Raven cible 36 organisations régionales <https://dcod.ch/2026/12/10/expresso-10-12-caspian-raven-cible-36-organisations-regionales/>
notes …26-10-22 (direct and reader); WebSearch found nothing in window. | 2026-10-25 (S2): https://dcod.ch/feed/ is back (HTTP 200 direct, 25 items to 2026-10-23); `extract` reads the daily roundups cleanly.

## google-tag — Google Threat Analysis Group (TAG) [standard/active, new, lookback 26 h, rss, rel B]
url https://blog.google/security/ · feed https://blog.google/security/rss/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Post-quantum security on Android: From hardware to applications <https://blog.google/security/post-quantum-security-on-android/>
notes … product-security posts (Chrome, Android, the 2026-10-06 ccTLD registry hijack an entry cites), while TAG and Mandiant threat-actor research ships on the GTIG feed. Folding it would drop that content.

## le-monde-info — Le Monde Informatique [standard/active, new, lookback 26 h, rss, rel C]
url https://www.lemondeinformatique.fr/ · feed https://www.lemondeinformatique.fr/rss.xml
probe: new, 8 unseen in-window item(s)
  - 2026-12-10 Cyberattaques contre le fisc : la CNIL dénonce les faiblesses de Bercy <https://www.lemondeinformatique.fr/cybersecurite-conformite/cyberattaques-contre-le-fisc-la-cnil-denonce-les-faiblesses-de-bercy>
  - 2026-12-10 Datacenters IA : le MIT mesure une pollution 19 fois supérieure aux niveaux attendus <https://www.lemondeinformatique.fr/donnees-ia/datacenters-ia-le-mit-mesure-une-pollution-19-fois-superieure-aux-niveaux-attendus>
  - 2026-12-10 IA : les modèles à poids ouverts captent 78 % des tokens sur OpenRouter <https://www.lemondeinformatique.fr/donnees-ia/ia-les-modeles-a-poids-ouverts-captent-78-des-tokens-sur-openrouter>
  - 2026-12-10 AMD accélère de 84 % la génération vidéo avec ComfyUI sur Radeon AI Pro R9700 <https://www.lemondeinformatique.fr/donnees-ia/amd-accelere-de-84-la-generation-video-avec-comfyui-sur-radeon-ai-pro-r9700>
  - 2026-12-10 DeepSeek vise une valorisation de 250 Md$ pour son introduction en Bourse <https://www.lemondeinformatique.fr/donnees-ia/deepseek-vise-une-valorisation-de-250-md-pour-son-introduction-en-bourse> [covered? deepseek → 2026-11-29/csirt-italia-ai-agent-bulletin-deepseek-harness-pentagi]
  - 2026-12-10 Google installe son premier ordinateur quantique commercial au MIT, opérationnel en 2028 <https://www.lemondeinformatique.fr/infrastructure-cloud/google-installe-son-premier-ordinateur-quantique-commercial-au-mit-operationnel-en-2028>
  - 2026-12-10 ChatGPT et Codex : OpenAI annonce une baisse de 27 % de la consommation électrique par requête <https://www.lemondeinformatique.fr/donnees-ia/chatgpt-et-codex-openai-annonce-une-baisse-de-27-de-la-consommation-electrique-par-requete>
  - 2026-12-10 Cyberattaques : le modèle ouvert Kimi K3.1 Pro rivalise avec Claude Mythos 5 <https://www.lemondeinformatique.fr/cybersecurite-conformite/cyberattaques-le-modele-ouvert-kimi-k3-1-pro-rivalise-avec-claude-mythos-5>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## ncsc-ie — NCSC Ireland [standard/active, new, lookback 26 h, rss, rel A]
url https://www.ncsc.gov.ie/news/ · feed https://www.ncsc.gov.ie/news/alerts.rss
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Critical Vulnerability in Microsoft IIS (CVE-2026-105519) <https://www.ncsc.gov.ie/pdfs/2612100352_CVE-2026-105519.pdf>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## netzwoche — Netzwoche (Swiss IT/cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.netzwoche.ch/ · feed https://www.netzwoche.ch/rss.xml · recipe `feed https://www.netzwoche.ch/rss.xml`
probe: new, 11 unseen in-window item(s)
  - 2026-12-10 Gefälschte Amavita-E-Mails locken mit Rabatt auf Erste-Hilfe-Sets <https://www.netzwoche.ch/news/2026-12-10/gefaelschte-amavita-e-mails-locken-mit-rabatt-auf-erste-hilfe-sets>
  - 2026-12-10 Update: Anthropic sperrt Claude für Angriffe auf Kryptografie <https://www.netzwoche.ch/news/2026-12-07/openai-und-anthropic-warnen-vor-schwachstellen-in-weit-verbreiteter-kryptografie>
  - 2026-12-10 Servicenow hilft KI-Agenten und Mitarbeitenden, Unternehmenswissen zu teilen <https://www.netzwoche.ch/news/2026-12-10/servicenow-hilft-ki-agenten-und-mitarbeitenden-unternehmenswissen-zu-teilen>
  - 2026-12-10 Einladung zum Webinar: Speicherkrise und souveräne KI - das muss 2027 auf der Agenda stehen <https://www.netzwoche.ch/news/2026-12-10/einladung-zum-webinar-speicherkrise-und-souveraene-ki-das-muss-2027-auf-der-agenda>
  - 2026-12-10 Youtuber erfindet neuartiges Instrument, das mit dem Wind spielt <https://www.netzwoche.ch/netzwitzig/2026-12-10/youtuber-erfindet-neuartiges-instrument-das-mit-dem-wind-spielt>
  - 2026-12-10 Update: Nestlé bestätigt Datenabfluss <https://www.netzwoche.ch/news/2026-12-08/cyberkriminelle-nehmen-nestle-ins-visier>
  - 2026-12-10 Puzzle ITC lanciert souveräne KI-Plattform <https://www.netzwoche.ch/news/2026-12-10/puzzle-itc-lanciert-souveraene-ki-plattform>
  - 2026-12-10 So schützen Sie sich vor Wohnungs- und Stellenanzeigenbetrug <https://www.netzwoche.ch/news/2026-12-10/so-schuetzen-sie-sich-vor-wohnungs-und-stellenanzeigenbetrug>
  - 2026-12-10 Gebärdensprachgemeinschaft kürt "ChatGPT" zur Gebärde des Jahres 2026 <https://www.netzwoche.ch/news/2026-12-10/gebaerdensprachgemeinschaft-kuert-chatgpt-zur-gebaerde-des-jahres-2026>
  - 2026-12-10 Neues europäisches KI-Modell tritt in die Fussstapfen von Apertus <https://www.netzwoche.ch/news/2026-12-10/neues-europaeisches-ki-modell-tritt-in-die-fussstapfen-von-apertus>
  - 2026-12-10 Schweizer Jungunternehmer erwarten von KI vor allem Effizienzgewinne <https://www.netzwoche.ch/news/2026-12-10/schweizer-jungunternehmer-erwarten-von-ki-vor-allem-effizienzgewinne>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## nl-times — NL Times [standard/active, new, lookback 26 h, bridge, rel C]
url https://nltimes.nl/tags/data-breach · feed https://nltimes.nl/rss.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-10T17:00Z: read the listing for what the source published between the lookback start and then
  - 2026-12-10 FC Twente suffer second straight European defeat with 1-0 loss to AGF Aarhus <https://nltimes.nl/2026/12/10/fc-twente-suffer-second-straight-european-defeat-1-0-loss-agf-aarhus>
  - 2026-12-10 Ajax suffer 2-0 defeat to Sint-Truiden after disappointing European display <https://nltimes.nl/2026/12/10/ajax-suffer-2-0-defeat-sint-truiden-disappointing-european-display>
  - 2026-12-10 NEC extend Europa League winning streak to four with dramatic late victory in Armenia <https://nltimes.nl/2026/12/10/nec-extend-europa-league-winning-streak-four-dramatic-late-victory-armenia>
  - … 7 more: `python3 tools/plan_sweep.py <run-id> --items nl-times`
notes …lines back weeks; breach disclosures) and https://nltimes.nl/tags/cybersecurity (NCSC/AIVD/regulator warnings), then extract the article URL; both read cleanly with trafilatura-direct. fetch_method rss -> bridge, url -> the data-breach tag listing, content_scope general-news, max_staleness_days 90 (data-breach tag cadence has gaps up to ~54 d). rss_url kept as a secondary. (2026-09-29T2134Z-audit)

## oneconsult-ch — OneConsult [standard/active, new, lookback 26 h, rss, rel B]
url https://www.oneconsult.com/en/blog/ · feed https://www.oneconsult.com/en/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 P-256 Cryptography: What the Latest Security Warnings Mean <https://www.oneconsult.com/en/blog/news/p-256-cryptography-security-risks/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## openssf-policy — OpenSSF Policy [standard/candidate, new, lookback 26 h, rss, rel C]
url https://openssf.org/policy/ · feed https://openssf.org/feed/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Case Study: CloudNativePG Strengthens Security with OSPS Baseline, Security Insights, and Gemara <https://openssf.org/blog/2026/12/10/case-study-cloudnativepg-strengthens-security-with-osps-baseline-and-gemara/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## safeonweb-be — Centre for Cybersecurity Belgium (CCB) — Safe On Web [standard/active, new, lookback 26 h, bridge, rel B]
url https://safeonweb.be/en · feed https://safeonweb.be/en/rss · recipe `url https://safeonweb.be/en`
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Warning: scammers are sending fake WhatsApp messages about hotel bookings <https://safeonweb.be/en/news/warning-scammers-are-sending-fake-whatsapp-messages-about-hotel-bookings>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-30). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## sekoia — Sekoia.io blog [standard/active, new, lookback 26 h, rss, rel B]
url https://www.sekoia.com/blog · feed https://www.sekoia.com/blog/rss.xml
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 ARTEX and Agentic Attacks: What Defenders Must Change <https://www.sekoia.com/blog/artex-and-the-rise-of-autonomous-attacks-what-i-saw-and-what-we-should-do> [covered? artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse; artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100]
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## swisscybersecurity-net — SwissCybersecurity.net (Swiss cybersecurity trade press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.swisscybersecurity.net/ · feed https://www.swisscybersecurity.net/rss.xml
probe: new, 4 unseen in-window item(s), 2 triaged and dropped by an earlier fire (`--items swisscybersecurity-net` lists them)
  - 2026-12-10 Gefälschte Amavita-E-Mails locken mit Rabatt auf Erste-Hilfe-Sets <https://www.swisscybersecurity.net/news/2026-12-10/gefaelschte-amavita-e-mails-locken-mit-rabatt-auf-erste-hilfe-sets>
  - 2026-12-10 Youtuber erfindet neuartiges Instrument, das mit dem Wind spielt <https://www.swisscybersecurity.net/netzwitzig/2026-12-10/youtuber-erfindet-neuartiges-instrument-das-mit-dem-wind-spielt>
  - 2026-12-10 Einladung zum Webinar: Speicherkrise und souveräne KI - das muss 2027 auf der Agenda stehen <https://www.swisscybersecurity.net/news/2026-12-10/einladung-zum-webinar-speicherkrise-und-souveraene-ki-das-muss-2027-auf-der-agenda>
  - 2026-12-10 So schützen Sie sich vor Wohnungs- und Stellenanzeigenbetrug <https://www.swisscybersecurity.net/news/2026-12-10/so-schuetzen-sie-sich-vor-wohnungs-und-stellenanzeigenbetrug>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## us-treasury-ofac — US Treasury OFAC — Recent Actions [standard/active, new, lookback 97 h, bridge, rel A]
url https://ofac.treasury.gov/recent-actions · recipe `sitemap https://ofac.treasury.gov/recent-actions --prefix https://ofac.treasury.gov/recent-actions/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Counter Terrorism Designations and Designation Update; Issuance of Amended Venezuela-related General License and Frequently Asked Question <https://ofac.treasury.gov/recent-actions/20261210>
notes …orm review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the recent-actions listing read as an undated sitemap (15 actions per page). Its rss.xml stops in April.

## cert-lv — CERT.LV (Latvia national CERT) [standard/active, new, lookback 26 h, bridge, rel A]
url https://cert.lv/lv/zinas · feed https://cert.lv/lv/feed/atom/zinas
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 Valdība apstiprina nacionālo modeli Kibernoturības akta piemērošanai Latvijā <https://cert.lv/lv/2026/12/valdiba-apstiprina-nacionalo-modeli-kibernoturibas-akta-piemerosanai-latvija>
notes …record every fire instead of waiting for rotation (30 dated items, newest 2026-11-17). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## anssi-cyber-gouv-actualites — ANSSI (cyber.gouv.fr actualités) [standard/active, new, lookback 26 h, bridge, rel A]
url https://cyber.gouv.fr/actualites/ · recipe `sitemap https://cyber.gouv.fr/sitemap.xml --prefix https://cyber.gouv.fr/actualites/`
probe: new, 1 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-10 g7 bilan du groupe de travail <https://cyber.gouv.fr/actualites/g7-bilan-du-groupe-de-travail/>
notes …re treating it as new. | 2026-12-02 (platform review, v4.40): health_cmd is a sitemap scoped to the publication path, so plan_sweep probes this feedless source and source_health reads the same listing

## europol-newsroom — Europol newsroom [standard/active, new, lookback 26 h, rss, rel A]
url https://www.europol.europa.eu/media-press/newsroom · feed https://www.europol.europa.eu/rss.xml
probe: undated, 1 item(s) with no date in the feed, so not known to be in the window: take each one's date from its page before triaging, 1 triaged and dropped by an earlier fire (`--items europol-newsroom` lists them)
  -  Major Europol-coordinated operation dismantles hazardous waste trafficking network across Europe <https://www.europol.europa.eu/media-press/newsroom/news/major-europol-coordinated-operation-dismantles-hazardous-waste-trafficking-network-across-europe>
notes …l --direct <item>` and its datePublished give them. | 2026-11-16 (intel): recipe confirmed. Item dates come from `url --direct <item URL>` (datePublished); the body is in window.SERVER_DATA node.body.

## golem-security — Golem.de Security [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.golem.de/specials/security/ · feed https://rss.golem.de/rss.php?tp=sec&feed=RSS2.0
probe: new, 6 unseen in-window item(s)
  - 2026-12-10 EU-Notifizierungsverfahren: Telekom kritisiert unbegründete Sicherheitseinstufung von ... <https://www.golem.de/news/eu-notifizierungsverfahren-telekom-kritisiert-unbegruendete-sicherheitseinstufung-von-mobilfunk-antennen-2612-216252.html>
  - 2026-12-10 Quantencomputer: Google rechnet Bitcoin-Angriff auf 21 Sekunden herunter <https://www.golem.de/news/quantencomputer-google-rechnet-bitcoin-angriff-auf-21-sekunden-herunter-2612-216228.html>
  - 2026-12-10 Angriffe auf NemesIIS: Tausende Windows-Server innerhalb von Stunden gekapert <https://www.golem.de/news/angriffe-auf-nemesiis-tausende-windows-server-innerhalb-von-stunden-gekapert-2612-216217.html>
  - 2026-12-10 Digitale Identität: Estland stellt Verschlüsselung für die EU-Wallet infrage <https://www.golem.de/news/digitale-identitaet-estland-stellt-verschluesselung-fuer-die-eu-wallet-infrage-2612-216213.html>
  - 2026-12-10 Deutschland auf Platz 2: 35.000 Exchange-Server sind angreifbar <https://www.golem.de/news/sicherheitsluecke-35-000-exchange-server-anfaellig-fuer-laufende-attacken-2612-216206.html>
  - 2026-12-10 Anzeige: Lokales KI-Labor für Cybersecurity aufbauen <https://www.golem.de/news/anzeige-lokales-ki-labor-fuer-cybersecurity-aufbauen-2612-216103.html>
notes …26-11-03 (S2): article pages are cookie-walled on extract and WebFetch; take the lead from the feed title and one-line summary and drill the same story at heise, tagesschau.de or the owning authority.

## ictjournal-ch — ICTjournal (French-speaking Swiss IT press) [standard/active, new, lookback 26 h, rss, rel C]
url https://www.ictjournal.ch/news · feed https://www.ictjournal.ch/rss.xml
probe: new, 5 unseen in-window item(s)
  - 2026-12-10 L’Europe veut desserrer l’emprise d’AWS et de Microsoft Azure <https://www.ictjournal.ch/news/2026-12-10/leurope-veut-desserrer-lemprise-daws-et-de-microsoft-azure>
  - 2026-12-10 Faille critique chez Microsoft: Neuchâtel a suspendu ses services en ligne par précaution <https://www.ictjournal.ch/news/2026-12-10/faille-critique-chez-microsoft-neuchatel-a-suspendu-ses-services-en-ligne-par>
  - 2026-12-10 IA médicale: la Suisse parmi les nations les plus innovantes <https://www.ictjournal.ch/etudes/2026-12-10/ia-medicale-la-suisse-parmi-les-nations-les-plus-innovantes>
  - 2026-12-10 Abacus Research fait face à une cyberattaque assistée par l’IA <https://www.ictjournal.ch/news/2026-12-10/abacus-research-fait-face-a-une-cyberattaque-assistee-par-lia>
  - 2026-12-10 Google étend les capacités de génération et de retouche d’images par IA <https://www.ictjournal.ch/news/2026-12-10/google-etend-les-capacites-de-generation-et-de-retouche-dimages-par-ia>
notes …. (2026-09-29 operator-directed setup review) | 2026-10-12: S2: sponsored vendor posts appear dated in the future (a few hours ahead of the fire); filter those out before treating a date as in-window.

## nzz-technologie — NZZ Technologie [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.nzz.ch/technologie · feed https://www.nzz.ch/technologie.rss
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 Was sind KI-Agenten? Was können sie? Und soll ich einem vertrauen? <https://www.nzz.ch/technologie/was-sind-ki-agenten-was-koennen-sie-und-soll-ich-einem-vertrauen-ld.10056257>
  - 2026-12-10 In Texas rollen nun Zürcher Roboter: Amazon testet Rivr für die Paketzustellung auf der letzten Meile <https://www.nzz.ch/technologie/in-texas-rollen-nun-zuercher-roboter-amazon-testet-rivr-fuer-die-paketzustellung-auf-der-letzten-meile-ld.10086840>
notes …urce_health read the feed as content-irrelevant (a general technology section whose newest items carry no security vocabulary); content_scope general-news keeps the readable, dated and current checks.

## srf-news — SRF News (Swiss public broadcaster) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.srf.ch/news · feed https://www.srf.ch/news/bnf/rss/1646
probe: new, 45 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items srf-news` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-10 Cyberattacke – Hacker greifen Ostschweizer Software-Anbieter Abacus an <https://www.srf.ch/news/schweiz/cyberattacke-hacker-greifen-ostschweizer-software-anbieter-abacus-an>
  - 2026-12-11 Wegen Schuldenbergs – SVP Aargau fordert Nationalrat Alois Huber zum Rücktritt auf <https://www.srf.ch/news/schweiz/wegen-schuldenbergs-svp-aargau-fordert-nationalrat-alois-huber-zum-ruecktritt-auf>
  - 2026-12-11 Krieg im Nahen Osten – Glückwünsche für Israels neuen Premierminister Gadi Eisenkot <https://www.srf.ch/news/international/nahost/krieg-im-nahen-osten-glueckwuensche-fuer-israels-neuen-premierminister-gadi-eisenkot>
  - 2026-12-10 Kulturnews in Kurzform – «American Pie»-Sänger Don McLean gestorben <https://www.srf.ch/kultur/gesellschaft-religion/kulturnews-in-kurzform-american-pie-saenger-don-mclean-gestorben>
  - … 41 more: `python3 tools/plan_sweep.py <run-id> --items srf-news`
notes …eed covers about 1.5 days, shorter than the record lookback. | 2026-11-24 intel fire (v4.25): the feed holds about 1.5 days, shorter than the 145 h lookback; Swiss news older than that needs a search.

## news-admin-ch — Swiss federal news portal (news.admin.ch) [standard/active, new, lookback 26 h, rss, rel A]
url https://www.admin.ch/de/newnsb · feed https://www.newsd.admin.ch/newsd/feeds/rss?lang=de&org-nr=1&topic=&keyword=&offer-nr=&catalogueElement=&kind=M
probe: new, 9 unseen in-window item(s)
  - 2026-12-10 Bundesrat hat Departementsverteilung vorgenommen <https://www.admin.ch/de/newnsb/qqeYrnTfgO5w>
  - 2026-12-10 Was Batterien zermürbt – und wie man das verhindert <https://www.admin.ch/de/newnsb/X67Mlr8YhOmp>
  - 2026-12-10 Schweiz unterzeichnet Absichtserklärung zur Stärkung grenzüberschreitender Strominfrastruktur <https://www.admin.ch/de/newnsb/QwgoU0Rdy9ok>
  - 2026-12-10 Air2030: Modernisierung der vier Radarstandorte abgeschlossen <https://www.admin.ch/de/newnsb/c8bUArmgMgSA>
  - 2026-12-10 Ehemaliges Munitionslager Mitholz: VBS hat Schutzbauten optimiert und startet öffentliche Planauflage <https://www.admin.ch/de/newnsb/-8JBSIOUxFJs>
  - 2026-12-10 Patrouille Suisse startet am Lauberhorn in ihre letzte Saison <https://www.admin.ch/de/newnsb/Rd2MhgczQDQP>
  - 2026-12-10 Überwachung von Tierkrankheiten: Das Radar Bulletin erscheint in einem moderneren und zugänglicheren Format <https://www.admin.ch/de/newnsb/AmgclKJeGx8l>
  - 2026-12-10 Studie untersucht Kompensationsaufschlag auf Treibstoffe – erneute Überprüfung 2028 geplant <https://www.admin.ch/de/newnsb/xmR7qcgs6jbC>
  - 2026-12-10 «Christmascene»: Ein Weihnachtsbaum, der dank Quantenphysik leuchtet <https://www.admin.ch/de/newnsb/zxLuwCDmpUy5>
notes …e not cyber items, so content_scope is general-news. | 2026-12-02 2026-12-02 (intel run): promoted candidate to active, sources.promotion_due (cited by published entries from at least 3 distinct runs)

## it-connect — IT-Connect (it-connect.fr) [standard/candidate, new, lookback 26 h, rss, rel C]
url https://www.it-connect.fr · feed https://www.it-connect.fr/feed/
probe: new, 9 unseen in-window item(s)
  - 2026-12-10 UserLock : MFA sur Windows et contrôle des sessions Active Directory <https://www.it-connect.fr/userlock-mfa-sessions-active-directory/>
  - 2026-12-10 Cloudflare va couper son DNS 1.1.1.1 en Belgique le 2 janvier 2027 plutôt que de bloquer des sites pirates <https://www.it-connect.fr/cloudflare-dns-1-1-1-1-belgique-blocage/>
  - 2026-12-10 Lumo Code : Proton dégaine son agent IA open source face à Claude Code et Codex <https://www.it-connect.fr/proton-lumo-code-agent-ia-open-source/>
  - 2026-12-10 Windows 11 : Microsoft confirme que la mise à jour KB5135566 casse les appels Bluetooth <https://www.it-connect.fr/kb5135566-bug-bluetooth-appels-mobile-connecte/>
  - 2026-12-10 HashiCorp suspend HCP Terraform après une intrusion, quatre jours après le piratage de sa CI <https://www.it-connect.fr/hcp-terraform-suspendu-intrusion-hashicorp/> [covered? hashicorp → 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed]
  - 2026-12-10 Word, Excel et PowerPoint vont enregistrer vos nouveaux fichiers dans le cloud dès leur création <https://www.it-connect.fr/office-enregistrement-automatique-cloud-nouveaux-fichiers/>
  - 2026-12-10 Cyberattaque Nestlé : deux groupes de pirates revendiquent le vol de son annuaire Entra ID <https://www.it-connect.fr/nestle-cyberattaque-emperador-the-cabal/>
  - 2026-12-10 Signature électronique : ce que change le rachat de Signaturit par Namirial <https://www.it-connect.fr/signature-electronique-ce-que-change-le-rachat-de-signaturit-par-namirial/>
  - 2026-12-10 Linux : cette faille de glibc vieille de 26 ans pourrait permettre une élévation de privilèges (CVE-2026-136270) <https://www.it-connect.fr/faille-glibc-cve-2026-136270-output-charset/>
notes …nnovation-lab and DINUM Metabase compromises from the REACTIV PDF a day before any English outlet. RECIPE: `feed https://www.it-connect.fr/feed/ 15`, then `extract <article>`. (2026-10-03T0404Z-intel)

## swissinfo-ger — SWI swissinfo.ch, German edition (Keystone-SDA / AWP wire) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.swissinfo.ch/ger/ · recipe `feed https://www.swissinfo.ch/service/ger/rssxml/top-news/rss`
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 Fabian Molina: «Die Schweiz wirkt undefiniert und ein bisschen ‹lost›» <https://www.swissinfo.ch/ger/schweizer-politik/fabian-molina-die-schweiz-wirkt-undefiniert-und-ein-bisschen-lost/92521521?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
  - 2026-12-10 Knochenjob Bundesrat: Der Preis des Amts <https://www.swissinfo.ch/ger/die-besten-inhalte-der-srg/knochenjob-bundesrat-der-preis-des-amts/92506514?utm_source=multiple&utm_campaign=swi-rss&utm_medium=rss&utm_content=o>
notes …rking route to the same Keystone-SDA stories. | 2026-12-06 health_cmd: the German top-news RSS feed reads cleanly and is dated. Prompted by the platform review of 2026-12-06 (unprobed active records).

## nextgov-fcw — Nextgov/FCW (US federal cybersecurity reporting) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.nextgov.com/cybersecurity/ · feed https://www.nextgov.com/rss/cybersecurity/
probe: new, 3 unseen in-window item(s)
  - 2026-12-10 Cyber Command, other Defense Department systems targeted by foreign hackers, people familiar say <https://www.nextgov.com/cybersecurity/2026/12/cyber-command-other-defense-department-systems-targeted-foreign-hackers-people-familiar-say/417722/>
  - 2026-12-10 State unemployment websites hit by AI-driven cyberattacks <https://www.nextgov.com/cybersecurity/2026/12/state-unemployment-websites-hit-ai-driven-cyberattacks/417703/>
  - 2026-12-10 Classified briefing prompts lawmakers to back faster shift to quantum-resistant encryption <https://www.nextgov.com/cybersecurity/2026/12/classified-briefing-prompts-lawmakers-back-faster-shift-quantum-resistant-encryption/417702/>
notes … probed. | 2026-11-21 (2026-11-21T0355Z-intel): S4: `feed https://www.nextgov.com/rss/cybersecurity/ 15` returns dated items and `extract` reads articles; rss_url set and fetch_method switched to rss.

## cash-ch-awp — cash.ch (AWP wire copy of Swiss corporate disclosures) [standard/active, new, lookback 26 h, bridge, rel B]
url https://www.cash.ch/news · recipe `sitemap https://www.cash.ch/sitemap-news.xml`
probe: new, 161 unseen in-window item(s) · the 6 with a security word in the title lead, newest first within each group
  - 2026-12-10 Cyber Security: Risikofaktor Verschlüsselung <https://www.cash.ch/external/ubs-derivate/cyber-security-risikofaktor-verschlusselung-530542>
  - 2026-12-10 Cyber Security: Risikofaktor Verschlüsselung <https://www.cash.ch/external/ubs-derivate/cyber-security-risikofaktor-verschlusselung-530068>
  - 2026-12-10 Cyberangriff bei Nestle: Unbefugte greifen auf Unternehmensdaten zu <https://www.cash.ch/news/top-news/cyberangriff-bei-nestle-unbefugte-greifen-auf-unternehmensdaten-zu-991956>
  - 2026-12-10 Chocolatier Läderach ist Opfer eines Hackerangriffs <https://www.cash.ch/news/chocolatier-laderach-ist-opfer-eines-hackerangriffs-991914>
  - 2026-12-10 Zurich Schweiz führt digitale Plattform für KMU-Cyberversicherungen ein <https://www.cash.ch/news/zurich-schweiz-fuhrt-digitale-plattform-fur-kmu-cyberversicherungen-ein-991856>
  - 2026-12-10 Hacker-Tool Artex verschärft Cybergefahr: Viele Firmen betroffen <https://www.cash.ch/news/hacker-tool-artex-verscharft-cybergefahr-viele-firmen-betroffen-991826> [covered? artex → 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse; artex → 2026-12-02/sophos-ctu-an-exposed-artex-operator-server-shows-about-100]
  - 2026-12-10 Aktien New York Schluss: Zinsangst schickt US-Börsen auf steile Talfahrt <https://www.cash.ch/news/aktien-new-york-schluss-zinsangst-schickt-us-borsen-auf-steile-talfahrt-992153>
  - 2026-12-10 Alcon überträgt Julie Brewer die Verantwortung für Produktinnovation <https://www.cash.ch/news/alcon-ubertragt-julie-brewer-die-verantwortung-fur-produktinnovation-992152>
  - 2026-12-10 Eisenkot löst Netanjahu ab - Israels neue Regierung startet <https://www.cash.ch/news/eisenkot-lost-netanjahu-ab-israels-neue-regierung-startet-992142>
  - … 152 more: `python3 tools/plan_sweep.py <run-id> --items cash-ch-awp`
notes …2-06 health_cmd: the dated news sitemap (148 Keystone-SDA/AWP headlines with news:publication_date) makes the record probeable. Prompted by the platform review of 2026-12-06 (unprobed active records).

## bs-ch-medienmitteilungen — Kanton Basel-Stadt, Medienmitteilungen (cantonal government press releases) [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.bs.ch/medienmitteilungen · recipe `sitemap https://www.bs.ch/medienmitteilungen --prefix https://www.bs.ch/medienmitteilungen/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Verstorbene Frau konnte noch nicht identifiziert werden Justiz- und Sicherheitsdepartement Am Montag, 7. Dezember 2026 wurde eine leblose Person aus dem Rhein gerettet. Leider konnte die Frau trotz in <https://www.bs.ch/medienmitteilungen/jsd/2026-verstorbene-frau-konnte-noch-nicht-identifiziert-werden-0>
notes …ct` per item (S2). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the listing's release links read as an undated sitemap (24 items).

## vd-ch-press-releases — Etat de Vaud (communiqués de presse) [standard/candidate, new, lookback 97 h, bridge, rel A]
url https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud · recipe `sitemap https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud --prefix https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/`
probe: new, 3 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Compte du Centre Vaud : le Procureur général demande l’autorisation d’ouvrir une instruction pénale <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/compte-du-centre-vaud-le-procureur-general-demande-lautorisation-douvrir-une-instruction-penale>
  -  Le Canton renature des cours d’eau en milieu urbain pour adapter le territoire au changement climatique <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/le-canton-renature-des-cours-deau-en-milieu-urbain-pour-adapter-le-territoire-au-changement-climatique>
  -  Nouvelle École professionnelle de Payerne : le Conseil d’État sollicite près de 75 millions <https://www.vd.ch/actualites/communiques-de-presse-de-letat-de-vaud/detail/communique/nouvelle-ecole-professionnelle-de-payerne-le-conseil-detat-sollicite-pres-de-75-millions>
notes …e landing teasers). | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the communiqués listing read as an undated sitemap (10 per page).

## rbb24-recherche — rbb24 (Rundfunk Berlin-Brandenburg), politics and Recherche desk [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.rbb24.de/politik/ · recipe `sitemap https://www.rbb24.de/politik/ --prefix https://www.rbb24.de/politik/beitrag/`
probe: new, 6 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Katrin Lange trat vor anderthalb Jahren im Streit um den Umgang mit der AfD als Brandenburger Innenministerin zurück. Ministerpräsident Dietmar Woidke holt sie jetzt als Chefin der Staatskanzlei zurüc <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-spd-katrin-lange-rueckkehr-staatskanzlei-ministerin.html>
  -  SPD und CDU einig Auch Brandenburg will AfD-Verbotsverfahren prüfen lassen <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-prueft-afd-verbotsverfahren-bundesrat.html>
  -  Lagebild für 2025 Polizei registriert deutlich mehr organisierte Kriminalität in Berlin Die Berliner Polizei hat im vergangenen Jahr deutlich mehr organisierte Kriminalität registriert. Der ermittelte <https://www.rbb24.de/politik/beitrag/2026/12/berlin-lagebild-deutlich-mehr-organisierte-kriminalitaet-2025.html>
  -  Nach Wahl von Siegmund in Sachsen-Anhalt Schweigeminute an Brandenburger Schule: Ministerium prüft Vorfall <https://www.rbb24.de/politik/beitrag/2026/12/brandenburg-oberhavel-schule-schweigeminute-wahl-siegmund-afd-sachsen-anhalt.html>
  -  Mutmaßliche Falschaussage Staatsanwaltschaft fordert Geldstrafe für Ex-Minister Scheuer <https://www.rbb24.de/politik/beitrag/2026/12/staatsanwaltschaft-berlin-geldstrafe-andreas-scheuer-falschaussage.html>
  -  Streit um Crowdstrike-Software ITDZ-Chefin wirft Senat schlechtes Krisenmanagement nach Hackerangriff vor Der Cyberangriff im Sommer hat nicht nur Berlins digitale Verwundbarkeit offengelegt: Ausgerec <https://www.rbb24.de/politik/beitrag/2026/12/berlin-itdz-senat-angriff-verwaltung-streit-crowdstrike-software.html>
notes … articles listed by title. content_scope general-news: a politics desk, so the probe decides quiet on the press vocabulary and the health check judges readability and recency, not security vocabulary.

## tagesschau — Tagesschau (ARD) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.tagesschau.de/ · feed https://www.tagesschau.de/xml/rss2/
probe: new, 40 unseen in-window item(s) · the feed reaches back only to 2026-12-10T07:06Z: read the listing for what the source published between the lookback start and then · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-10 Sicherheitslücken - Passdaten von Spitzenpolitikern offengelegt <https://www.tagesschau.de/investigativ/br-recherche/einreise-sicherheitsluecken-100.html>
  - 2026-12-11 "American Pie"-Sänger Don McLean mit 81 Jahren gestorben <https://www.tagesschau.de/kultur/tod-don-mclean-100.html>
  - 2026-12-11 Bundestag beschließt mehr Lärmschutz an Flughäfen <https://www.tagesschau.de/inland/innenpolitik/schutz-fluglaerm-100.html>
  - 2026-12-11 Israel: Eisenkot löst Netanjahu als Regierungschef ab <https://www.tagesschau.de/ausland/asien/eisenkot-wird-premier-in-israel-100.html>
  - … 36 more: `python3 tools/plan_sweep.py <run-id> --items tagesschau`
notes …notifications, Bundestag, supermarket refrigeration wave); RSS https://www.tagesschau.de/xml/rss2/ reads direct and article pages read with extract. Candidate: promote to active after 3 contributing runs. | 2026-11-05 (source_health): general news outlet whose feed is legitimately mostly non-security, so content_scope is set to general-news; its security items are found through search and extract.

## ag-ch-medienmitteilungen — Kanton Aargau, Medienmitteilungen und Bulletin zur Regierungsratssitzung [standard/candidate, new, lookback 26 h, bridge, rel A]
url https://www.ag.ch/de/medien/medienmitteilungen · recipe `sitemap https://www.ag.ch/content/export/api/v1/xml/medienmitteilungen`
probe: new, 3 unseen in-window item(s) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-10 aarebruecke zwischen moeriken wildegg und auenstein baustart im juni 2027 <https://www.ag.ch/de/medien/medienmitteilungen?mm=aarebruecke-zwischen-moeriken-wildegg-und-auenstein-baustart-im-juni-2027-1438ef9a-04f2-4034-95f3-d58b062f5141_de>
  - 2026-12-10 der grosse rat zu gast in muri <https://www.ag.ch/de/medien/medienmitteilungen?mm=der-grosse-rat-zu-gast-in-muri-2678509d-ca21-48c2-a012-b627081049ad_de>
  - 2026-12-10 steigende einkommen vermoegen und steuereinnahmen <https://www.ag.ch/de/medien/medienmitteilungen?mm=steigende-einkommen-vermoegen-und-steuereinnahmen-8e969261-d7c0-4ae7-b557-3ffa2d396e47_de>
notes …d. | 2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the export XML reads as a lastmod sitemap, each release titled from its ?mm= slug.

## vd-grand-conseil — Etat de Vaud, Grand Conseil (session agendas) [standard/candidate, new, lookback 97 h, bridge, rel A]
url https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/seance-gc/1033714 · recipe `sitemap https://www.vd.ch/gc/seances-du-grand-conseil --prefix https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/`
probe: new, 1 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Séance du Grand Conseil du mardi 15 décembre 2026 (sans fin si nécessaire) <https://www.vd.ch/gc/seances-du-grand-conseil/detail-seance/seance-gc/1033722>
notes …2026-12-07 (platform review, v4.96): health_cmd set so the planner probes this record mechanically, tested live: the session listing read as an undated sitemap (257 detail-seance links, newest first).

## vrt-nws — VRT NWS (Belgian public broadcaster) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://www.vrt.be/vrtnws/en/ · feed https://www.vrt.be/vrtnws/nl.rss.articles.xml
probe: new, 42 unseen in-window item(s) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-10 Klantengegevens van hotelreserveringen op straat na hacking bij Lighthouse <https://vrtnws.be/p.vLllbjRkN>
  - 2026-12-10 'American Pie'-zanger Don McLean (81) overleden <https://vrtnws.be/p.BlYBWve0k>
  - 2026-12-10 Amerikaanse gemeente loopt 882 miljoen euro aan erfbelasting mis omdat Warren Buffett erfenis aan goede doelen schenkt <https://vrtnws.be/p.aDeX9aDNQ>
  - 2026-12-10 "Zelfs op zolder van paleis in Brussel gekeken": Limburgs museum vraagt publiek om mee te zoeken naar portret prinses Marie José <https://vrtnws.be/p.ZWKpknBOx>
  - … 38 more: `python3 tools/plan_sweep.py <run-id> --items vrt-nws`
notes …eneral news outlet, content_scope general-news (most feed items are not security stories). | 2026-11-25 intel fire (v4.25): feed horizon is hours to about 1.5 days, so a long lookback cannot be swept.

## watson-ch-digital — watson.ch Digital / Datenschutz (Swiss news site) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.watson.ch/digital · feed https://www.watson.ch/api/2.0/rss/index.xml?tag=Digital
probe: new, 6 unseen in-window item(s)
  - 2026-12-10 Cyberangriff auf Rhätische Bahn: Auch Personendaten betroffen <https://www.watson.ch/schweiz/digital/977151312-cyberangriff-auf-rhaetische-bahn-personendaten-betroffen>
  - 2026-12-10 «Wir haben die Trauer vergessen» – französische Grosis spielen GTA 6 <https://www.watson.ch/digital/videos/265587664-wir-haben-die-trauer-vergessen-franzoesische-grosis-spielen-gta-6>
  - 2026-12-10 Nestlé bestätigt unbefugten Zugriff auf Firmen-Server – auch Kunden betroffen <https://www.watson.ch/wirtschaft/digital/950437563-nestle-bestaetigt-unbefugten-zugriff-auf-unternehmensdaten>
  - 2026-12-10 Chocolatier Läderach nach Hackerangriff von Datenabfluss betroffen <https://www.watson.ch/wirtschaft/schweiz/774207681-chocolatier-laederach-ist-opfer-eines-hackerangriffs>
  - 2026-12-10 Google-Software durchleuchtet Post-Cloud – Versprechen des Bundesrats entlarvt <https://www.watson.ch/wirtschaft/schweiz/444249634-google-software-durchleuchtet-post-cloud-die-wichtigsten-fragen>
  - 2026-12-10 Australiens Social-Media-Verbot: TikTok muss Strafe zahlen <https://www.watson.ch/digital/international/846277055-australiens-social-media-verbot-tiktok-muss-strafe-zahlen>
notes …record every fire instead of waiting for rotation (60 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## onlinereports-ch — OnlineReports (Basel regional online magazine) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://onlinereports.ch/ · feed https://onlinereports.ch/api/rss-feed
probe: new, 3 unseen in-window item(s)
  - 2026-12-10 Engelberger und Jourdan halten nun doch an gemeinsamer Spitalliste fest <https://onlinereports.ch/a/engelberger-und-jourdan-halten-nun-doch-an-gemeinsamer-spitalliste-fest>
  - 2026-12-10 Mehrere Brände in Bottmingen – 31-Jähriger angehalten <https://onlinereports.ch/a/mehrere-braende-in-bottmingen-31-jaehriger-angehalten>
  - 2026-12-10 RückSpiegel: Prime News zitiert OnlineReports in Bericht über Baselbieter Mitte <https://onlinereports.ch/a/rueckspiegel-prime-news-zitiert-onlinereports-in-mitte-artikel>
notes …record every fire instead of waiting for rotation (50 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cdt-ch-ticino — Corriere del Ticino (Ticino regional daily) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.cdt.ch/news/ticino · recipe `sitemap https://www.cdt.ch/news/ticino --prefix https://www.cdt.ch/news/ticino/`
probe: new, 21 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  Elezioni cantonali Al Centro spunta il «duello» interno tra De Rosa e Dadò <https://www.cdt.ch/news/ticino/al-centro-spunta-il-duello-interno-tra-de-rosa-e-dado-446896>
  -  Elezioni cantonali C'è anche Dadò nella corsa al Governo <https://www.cdt.ch/news/ticino/ce-anche-dado-nella-corsa-al-governo-446883>
  -  Ticino Luca Albertoni lascia la Cc-Ti a fine marzo 2027 <https://www.cdt.ch/news/ticino/luca-albertoni-lascia-la-cc-ti-a-fine-marzo-2027-446878>
  -  Il giorno dopo Il Ticino, un laboratorio politico <https://www.cdt.ch/news/ticino/il-ticino-un-laboratorio-politico-446856>
  -  Asta Gli esperti d’armi non comprano tutto <https://www.cdt.ch/news/ticino/gli-esperti-darmi-non-comprano-tutto-446847>
  -  Il punto La violenza digitale di genere «non è virtuale»: l’appello per proteggere le vittime tutto l’anno <https://www.cdt.ch/news/ticino/la-violenza-digitale-di-genere-non-e-virtuale-lappello-per-proteggere-le-vittime-tutto-lanno-446826>
  -  Il caso Tagli in vista a Curasuisse <https://www.cdt.ch/news/ticino/tagli-in-vista-a-curasuisse-446842>
  -  Media Tio.ch, Gianni Giorgetti va in pensione: arriva Francesco Peroni <https://www.cdt.ch/news/ticino/tioch-gianni-giorgetti-va-in-pensione-arriva-francesco-peroni-446840>
  -  Città Nuove misure per migliorare la gestione dei bus turistici a Lugano <https://www.cdt.ch/news/ticino/nuove-misure-per-migliorare-la-gestione-dei-bus-turistici-a-lugano-446837>
  -  Navigazione SNL, cartellino giallo da Berna <https://www.cdt.ch/news/ticino/snl-cartellino-giallo-da-berna-446834>
  -  Ticino Casse malati, due proposte concrete per l'iniziativa del 10% <https://www.cdt.ch/news/ticino/casse-malati-due-proposte-concrete-per-liniziativa-del-10-446889>
  -  Manifestazioni USI e SUPSI in piazza contro i tagli: «In gioco c’è il futuro del Ticino» <https://www.cdt.ch/news/ticino/usi-e-supsi-in-piazza-contro-i-tagli-in-gioco-ce-il-futuro-del-ticino-446860>
  - … 9 more: `python3 tools/plan_sweep.py <run-id> --items cdt-ch-ticino`
notes …e planner probes this record mechanically, tested live: the Ticino section's article links read as an undated sitemap. General press: the probe calls it quiet when no headline carries a security word.

## 20min-ch — 20 Minuten (20min.ch, news) [standard/active, new, lookback 26 h, bridge, rel C]
url https://www.20min.ch · recipe `sitemap https://www.20min.ch/sitemaps/de/news.xml`
probe: new, 81 unseen in-window item(s), 3 triaged and dropped by an earlier fire (`--items 20min-ch` lists them) · the 1 with a security word in the title lead, newest first within each group
  - 2026-12-10 Cyberangriff bei der RhB: Rund 22’000 Kunden vorsorglich informiert <https://www.20min.ch/story/rhaetische-bahn-cyberangriff-auf-die-rhb-daten-von-reisenden-betroffen-103682980>
  - 2026-12-11 Schmutzli mit schwarzem Gesicht: Leserin fordert Umdenken bei Tradition <https://www.20min.ch/story/schmutzli-mit-schwarzem-gesicht-leserin-fordert-umdenken-bei-tradition-103682818>
  - 2026-12-11 Jus-Studentin Simona Coppola: Wie KI den Berufseinstieg für Junge verändert <https://www.20min.ch/story/jus-studentin-simona-coppola-wie-ki-den-berufseinstieg-fuer-junge-veraendert-103680980>
  - 2026-12-11 Absichtliche Tippfehler: KI-Tool soll Texte menschlicher machen <https://www.20min.ch/story/absichtliche-tippfehler-sogar-in-bewerbungen-sind-sie-jetzt-angesagt-103681271>
  - … 77 more: `python3 tools/plan_sweep.py <run-id> --items 20min-ch`
notes … of 2026-12-06 (unprobed active records). | 2026-12-06 content_scope general-news: a tabloid's whole news sitemap, so its probe decides quiet on the press vocabulary without bare attack words (v4.68).

## apa-ots — APA-OTS (ots.at), Austrian press-release service for public bodies and companies [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://www.ots.at/ · recipe `extract https://www.ots.at/presseaussendung/OTS_20260930_OTS0034/wien-datensicherheit-hat-hohen-stellenwert-sicherheitsluecke-umgehend-geschlossen`
notes … newest releases (about 3 h), so a 168 h lookback sweep is impossible through it. | 2026-11-03 (S2): the feed holds only about 3 h of releases, so a 145 h lookback is impossible, and the sampled content is party-political press releases; consider retiring. | 2026-11-25 intel fire (v4.25): the feed holds only hours to about 1.5 days, so a 146 to 168 h lookback cannot be swept; retirement candidate.

## ec-presscorner-api — European Commission Press Corner (JSON API) [standard/active, rotation, lookback 26 h, api, rel A]
url https://ec.europa.eu/commission/presscorner/api/latestnews?language=en&pagesize=60&pagenumber=1
notes …256Z-intel: the content-health probe found no security vocabulary because the Commission press corner is a general newsroom whose items are mostly non-cyber; content_scope: general-news set (a NIS2 or CRA item would still appear in it). | 2026-12-03 2026-12-03: working recipe: fetch_source.py url on the API with pagesize=40; JSON fields docuLanguageListResources carry refCode, eventDate and title.

## govcert-at — GovCERT Austria [standard/active, rotation, lookback 26 h, bridge, rel A]
url https://www.govcert.gv.at/en/
notes …-tier source 'cert-at'. fetch_method corrected to webfetch. Not demoted: a content-model correction, not a transport failure. | 2026-12-03 (platform review, v4.64): fetch_method webfetch -> bridge: the health check reads it inside the container (extract+direct), and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## lab52 — Lab52 (S2 Grupo) [standard/active, rotation, lookback 26 h, rss, rel B]
url https://lab52.io/blog/ · feed https://lab52.io/blog/feed/
probe: failed — feed unreadable via both transports: direct=(Connection reset by peer); jina=(reader proxy failed: key …mBLzW1: balance exhausted (HTTP 402); anonymous free tier: HTTP 422 — generate a n)
  the host refuses or stalls this container: read the listing with `fetch_source.py extract <url>` once, and where that fails too, with `WebFetch` (the reader outside the container, outbound-links template)
notes …4). | 2026-12-06 (2026-12-06T1406Z-audit) still unreachable on every transport: the container's direct reads reset and WebFetch gets HTTP 503 from the origin, as since 2026-12-03. Kept active because the outage is on the publisher's side; the next audit demotes it if the blog is still down, and until then a Lab52 report reaches the fires through the outlets that relay it (WebSearch site:lab52.io).

## parlament-ch-odata — Swiss Parliament web service (Curia Vista business items, OData) [standard/candidate, rotation, lookback 26 h, bridge, rel A]
url https://ws.parlament.ch/odata.svc/Business · recipe `url --direct https://ws.parlament.ch/odata.svc/Business?$filter=Language%20eq%20'DE'%20and%20substringof('Cyber',Title)&$orderby=SubmissionDate%20desc&$top=5&$format=json&$select=Title,SubmissionDate,BusinessShortNumber`
notes …oot answers the probe with nothing readable. | 2026-12-03 (platform review): one affair's status, status date and texts: url --direct "https://ws.parlament.ch/odata.svc/Business?$filter=ID%20eq%20<AffairId>%20and%20Language%20eq%20'DE'&$format=json" (from the demoted duplicate parlament-ch-curia-vista-odata, 2026-10-03T0404Z-intel). A $select clause on that query timed out, the plain filter works.

## prodaft — PRODAFT — Reports [standard/active, rotation, lookback 26 h, bridge, rel B]
url https://www.prodaft.com/reports
notes …-13 (S2): no dated listing is reachable on any transport: the resources page returns the marketing home, the /reports "Latest Report" is dated 2023-12 and the sitemap stops at 2024-10; sweep by WebSearch only until a feed appears. | 2026-10-18 (S2): no dated listing on any transport; reached by WebSearch only. | 2026-10-22 (S2): no dated listing on any transport; WebSearch found nothing in window.

## Home-country press sweep
The planner's incident-headline sweep of the home country's press is in `slice.S4.md` § Home-country press sweep: read it for public-body, authority and policy stories before your own `news-search`, and claim a story before you drill it.

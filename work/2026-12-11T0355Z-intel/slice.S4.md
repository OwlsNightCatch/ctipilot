# Your mission (S4)

Which organizations disclosed incidents in-window (filings, statements, regulator notices), and what do the disclosures reveal about access, how the intrusion was found and root cause? Which extortion-site claims are victim-corroborated and which remain claims? Watchlisted suppliers (the definition's § Organization watchlist duties). **Relevance filter before returning:** a breach with no nexus to the profiled constituency (home region, coverage focus, sectors, watchlists) is returned only when it (a) has global significance or scale, (b) shows a new or materially evolved transferable TTP, (c) is attributed to an actor that plausibly also targets the constituency, or (d) poses an imminent shared threat. Otherwise drop it or mark it `borderline`. Frame an out-of-nexus incident around the transferable lesson, not the victim (an in-nexus victim is named, PD-11(c)). Shape: disclosures and regulator records first, breach journalism for discovery (the press sweep near the end of your slice first, then `news-search` for a named lead, `--country` for the neighbours, before `WebSearch`), leak-site material only under the fake-news rules, attributed to the criminals who made the claim.

# Slice S4 — 15 records (window 26 h). Every record needs a source_ledger row. `probe` lines are the feed items the planner already read inside the record's lookback, cited by no entry and not triaged by an earlier fire of the last two days: triage the titles first and drill only what can clear PD-11; a record whose items all fail the gate on their titles is attempted with zero items (say so in its row). An item marked `[covered? <term> → <entry>]` names a story that in-window entry carries: open it only when its title promises a development the entry lacks (`coverage_lookup.py check` prints the entry), and when the term is a false match, triage it as new. A mark reading `<CVE> (older entry)` names an entry outside the coverage window that carries the CVE: news on it is most likely a development, an update record on that entry when it clears PD-11.

## bitdefender-threat-debrief — Bitdefender Business Insights (Threat Debrief) [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bitdefender.com/en-us/blog/businessinsights/ · feed https://www.bitdefender.com/nuxt/api/en-us/rss/businessinsights/
probe: new, 1 unseen in-window item(s)
  - 2026-12-10 NemesIIS: AI Agents Joined the Edge Exploitation Playbook in Four Hours <https://www.bitdefender.com/en-us/blog/businessinsights/nemesiis-ai-agents-join-edge-exploitation-playbook-in-four-hours>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## bleepingcomputer — BleepingComputer [standard/active, new, lookback 26 h, rss, rel B]
url https://www.bleepingcomputer.com/news/security/ · feed https://www.bleepingcomputer.com/feed
probe: new, 14 unseen in-window item(s) · the 9 with a security word in the title lead, newest first within each group
  - 2026-12-10 Exposed ransomware server reveals 238 compromised FortiGate firewalls <https://www.bleepingcomputer.com/news/security/exposed-ransomware-server-reveals-238-compromised-fortigate-firewalls/>
  - 2026-12-10 New TurnTag ICS malware changed settings in attacks on water utilities <https://www.bleepingcomputer.com/news/security/new-turntag-ics-malware-changed-settings-in-attacks-on-water-utilities/> [covered? turntag → 2026-12-10/dragos-turntag-struvite-altered-values-on-about-300-internet]
  - 2026-12-10 Microsoft releases emergency patch for new IIS zero-day exploited in attacks <https://www.bleepingcomputer.com/news/security/microsoft-releases-emergency-patch-for-new-iis-zero-day-exploited-in-attacks/>
  - 2026-12-10 ShinyHunters FBI breach exposed sensitive data of at least 100,000 people <https://www.bleepingcomputer.com/news/security/shinyhunters-fbi-breach-exposed-sensitive-data-of-at-least-100-000-people/>
  - 2026-12-10 Fortinet warns of critical FortiManager flaw exploited in attacks <https://www.bleepingcomputer.com/news/security/fortinet-warns-of-critical-fortimanager-flaw-exploited-in-attacks/> [covered? fortimanager → 2026-12-10/cve-2026-147577-fortinet-fortimanager-and-fortianalyzer]
  - 2026-12-10 Nestlé confirms cyberattack impacting customer, partner data <https://www.bleepingcomputer.com/news/security/nestl-confirms-cyberattack-impacting-customer-partner-data/>
  - 2026-12-10 Cisco warns of new Secure Email Gateway zero-day exploited in attacks <https://www.bleepingcomputer.com/news/security/cisco-warns-of-new-secure-email-gateway-zero-day-exploited-in-attacks/>
  - 2026-12-10 Texas, Maryland confirm cyber incidents as unemployment sites go dark <https://www.bleepingcomputer.com/news/security/texas-maryland-confirm-cyber-incidents-as-unemployment-sites-go-dark/>
  - 2026-12-10 Critical NemesIIS Microsoft flaw now widely exploited in attacks <https://www.bleepingcomputer.com/news/security/critical-nemesiis-microsoft-flaw-now-widely-exploited-in-attacks/>
  - 2026-12-10 New Palo Alto Networks PAN-OS flaw actively targeted in attacks <https://www.bleepingcomputer.com/news/security/new-palo-alto-networks-pan-os-flaw-actively-targeted-in-attacks/> [covered? palo alto networks pan os → 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw; palo alto networks pan os → 2026-10-22/pan-os-panorama-php2shell-mgmt-interface-no-fixed-release]
  - 2026-12-10 Threat hunting with Wazuh: Finding threats that evade detection <https://www.bleepingcomputer.com/news/security/threat-hunting-with-wazuh-finding-threats-that-evade-detection/>
  - 2026-12-10 ChatGPT web and Codex are experiencing outages, OpenAI is rolling out a fix <https://www.bleepingcomputer.com/news/artificial-intelligence/chatgpt-web-and-codex-are-experiencing-outages-openai-is-rolling-out-a-fix/>
  - … 2 more: `python3 tools/plan_sweep.py <run-id> --items bleepingcomputer`
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## cnil-fr — CNIL France [standard/active, new, lookback 26 h, bridge, rel A]
url https://www.cnil.fr/fr/actualites · feed https://www.cnil.fr/rss · recipe `url --direct https://www.cnil.fr/fr/actualites`
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 Ordre du jour de la séance plénière du 10 décembre 2026 <https://www.cnil.fr/fr/ordre-du-jour-de-la-seance-pleniere-du-10-decembre-2026>
  - 2026-12-10 Cybersécurité : la CNIL met en demeure la direction générale des finances publiques (DGFIP) <https://www.cnil.fr/fr/mise-en-demeure-dgfip>
notes …record every fire instead of waiting for rotation (10 dated items, newest 2026-11-27). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## cyberinsider — CyberInsider [standard/active, new, lookback 26 h, rss, rel C]
url https://cyberinsider.com · feed https://cyberinsider.com/feed/
probe: new, 6 unseen in-window item(s)
  - 2026-12-10 Cloudflare to shut down 1.1.1.1 DNS service in Belgium over piracy order <https://cyberinsider.com/cloudflare-1-1-1-1-belgium-dns-shutdown/>
  - 2026-12-10 Canada passes controversial Bill C-22 expanding surveillance powers <https://cyberinsider.com/canada-bill-c-22-lawful-access-privacy/>
  - 2026-12-10 Nestlé confirms data breach affecting employees, consumers, and partners <https://cyberinsider.com/nestle-data-breach-hackers-stolen-data/>
  - 2026-12-10 Tuta launches quantum-resistant encrypted cloud storage service <https://cyberinsider.com/tuta-drive-quantum-resistant-cloud-storage/>
  - 2026-12-10 Proton launches Lumo Code, a privacy-focused AI coding agent <https://cyberinsider.com/proton-lumo-code-private-ai-coding-agent/>
  - 2026-12-10 Video game traps distract AI agents and slow down cloud attacks <https://cyberinsider.com/ai-hacking-agents-video-game-distraction/>
notes …ly and the health check reads the source inside the container, and WebFetch's summariser drops detail where extract reads the page whole. WebFetch stays the fallback for a page that comes back walled.

## databreaches-net — DataBreaches.net [standard/active, new, lookback 26 h, rss, rel C]
url https://databreaches.net/ · feed https://databreaches.net/feed/
probe: new, 4 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items databreaches-net` lists them)
  - 2026-12-10 German police dismantle Chaos ransomware network in “Operation Checkmate,” four arrested in Ukraine <https://databreaches.net/2026/12/10/german-police-dismantle-chaos-ransomware-network-in-operation-checkmate-four-arrested-in-ukraine/>
  - 2026-12-10 At Least 100,000 Were Compromised in Recent Hack of F.B.I., Lawmaker Says <https://databreaches.net/2026/12/10/at-least-100000-were-compromised-in-recent-hack-of-f-b-i-lawmaker-says/>
  - 2026-12-10 Critical NemesIIS Microsoft flaw now widely exploited in attacks <https://databreaches.net/2026/12/10/critical-nemesiis-microsoft-flaw-now-widely-exploited-in-attacks/>
  - 2026-12-10 BC: Vernon clinic seeks answers after cyberattack halts Pacific Blue Cross payments <https://databreaches.net/2026/12/10/bc-vernon-clinic-seeks-answers-after-cyberattack-halts-pacific-blue-cross-payments/>
notes … /feed/atom/ answer 403, WebFetch returns a verification wall, the reader pool key is exhausted. Covered through news-search and the outlets it relays. Re-probe next fire before changing fetch_method.

## ico-uk — UK ICO breach notifications [standard/active, new, lookback 26 h, bridge, rel A]
url https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/ · recipe `sitemap https://ico.org.uk/sitemap/ --prefix https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/`
probe: new, 1 unseen in-window item(s), 1 triaged and dropped by an earlier fire (`--items ico-uk` lists them) (read from the sitemap: titles are URL slugs and dates its lastmod, so a re-saved old post can show as new; never cite that date)
  - 2026-12-10 icoorguk unavailable this weekend due to essential scheduled maintenance <https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/12/icoorguk-unavailable-this-weekend-due-to-essential-scheduled-maintenance/>
notes …he blog path, slug titles and lastmod dates, so a re-saved old post can show as new (take each post's date from its page). The enforcement list stays a recipe: `fetch_source.py ico-uk enforcement 10`.

## ransomware-live — Ransomware.live [standard/active, new, lookback 26 h, api, rel C]
url https://www.ransomware.live/ · recipe `ransomware-live claims --country CH --count 60 --feed`, probed as `ransomware-live claims --country CH --count 60 --feed`: the probe lines below are that read, so re-run it only for what they leave out
probe: new, 10 unseen in-window item(s)
  - 2026-12-10 ven0m claims Censored (CH, Not Found) <https://www.ransomware.live/id/Q2Vuc29yZWRAdmVuMG0=>
  - 2026-12-10 ven0m claims networking-baden.ch (CH, Professional Services) <https://www.ransomware.live/id/bmV0d29ya2luZy1iYWRlbi5jaEB2ZW4wbQ==>
  - 2026-12-10 ven0m claims Baldegg (CH, Other) <https://www.ransomware.live/id/QmFsZGVnZ0B2ZW4wbQ==>
  - 2026-12-10 ven0m claims Bio-Senf (CH, Healthcare) <https://www.ransomware.live/id/QmlvLVNlbmZAdmVuMG0=>
  - 2026-12-10 ven0m claims wuk.ch (CH, Not Found) <https://www.ransomware.live/id/d3VrLmNoQHZlbjBt>
  - 2026-12-10 ven0m claims sk-aesthetics.ch (CH, Healthcare) <https://www.ransomware.live/id/c2stYWVzdGhldGljcy5jaEB2ZW4wbQ==>
  - 2026-12-10 ven0m claims Jaybee (CH, Not Found) <https://www.ransomware.live/id/SmF5YmVlQHZlbjBt>
  - 2026-12-10 ven0m claims Asivbsa (CH, Not Found) <https://www.ransomware.live/id/QXNpdmJzYUB2ZW4wbQ==>
  - 2026-12-10 ven0m claims Sportagon Gmbh (CH, Retail & E-Commerce) <https://www.ransomware.live/id/U3BvcnRhZ29uIEdtYmhAdmVuMG0=>
  - 2026-12-10 thegentlemen claims BODUM (CH, Retail & E-Commerce) <https://www.ransomware.live/id/Qk9EVU1AdGhlZ2VudGxlbWVu>
notes …eads the CH claims as feed items (group, victim, country, sector, the claim's ransomware.live page), so a new Swiss claim reaches S4 without a call. A claim is a lead to corroborate, never a citation.

## frenchbreaches — FrenchBreaches [standard/active, new, lookback 26 h, rss, rel C]
url https://frenchbreaches.com · feed https://frenchbreaches.com/feed.xml · recipe `feed https://frenchbreaches.com/feed.xml 10`
probe: new, 15 unseen in-window item(s)
  - 2026-12-11 Hey! <https://frenchbreaches.com/alertes/hey-mxic8n7876qstf8lhw5>
  - 2026-12-11 Appart'City <https://frenchbreaches.com/alertes/appart-city-mxic6d4epm2re2ozub>
  - 2026-12-11 Optic 2000 (via Essilor) <https://frenchbreaches.com/alertes/optic-2000-via-essilor-mxic29bshrdwm26jmgw>
  - 2026-12-11 Aqua-Techniques <https://frenchbreaches.com/alertes/aqua-techniques-mxibyvc07gto24r4e9a>
  - 2026-12-10 Adista (via Limpide) <https://frenchbreaches.com/alertes/adista-via-limpide-mxhyo5aao45jjw95n7>
  - 2026-12-10 Interfel (via Limpide) <https://frenchbreaches.com/alertes/interfel-via-limpide-mxhykd3a3s8q7lvbnjd>
  - 2026-12-10 Soclova (via Limpide) <https://frenchbreaches.com/alertes/soclova-via-limpide-mxhyho880sm95krzkiq>
  - 2026-12-10 Documentissime <https://frenchbreaches.com/alertes/documentissime-mxhvw6mqs3kdnseupvl>
  - 2026-12-10 Gîtes de France Savoie <https://frenchbreaches.com/alertes/g-tes-de-france-savoie-mxhtqctdxqkb6udpgpa>
  - 2026-12-10 Clermont Auvergne Métropole (via Mailjet) <https://frenchbreaches.com/alertes/clermont-auvergne-m-tropole-via-mailjet-mxhpajmqtsd6cjtdtt>
  - 2026-12-10 Nestlé <https://frenchbreaches.com/alertes/nestl-mxhm8wmc7c6qcmkfk18>
  - 2026-12-10 Groupe Ozitem (via Flatchr) <https://frenchbreaches.com/alertes/groupe-ozitem-via-flatchr-mxhm4z6504mgqg6i885t>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items frenchbreaches`
notes …ge. The feed still lists every alert with its date. Read an alert page with WebFetch, or with extract while a reader key has credit (served via jina, full article with the supplier and record counts).

## fuitesinfos — Fuites Infos (fuitesinfos.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://fuitesinfos.fr · feed https://fuitesinfos.fr/feed.xml
probe: new, 10 unseen in-window item(s) · the feed reaches back only to 2026-12-10T13:15Z: read the listing for what the source published between the lookback start and then
  - 2026-12-11 Euroditel : fuite revendiquée de 616 Go visant les accès de ses clients <https://fuitesinfos.fr/article/2026-10-09-euroditel>
  - 2026-12-11 Criteo : fuite revendiquée de 1,9 million d'identifiants d'appareil <https://fuitesinfos.fr/article/2026-12-02-criteo>
  - 2026-12-10 Aqua-Techniques : fuite de données après une cyberattaque chez un prestataire <https://fuitesinfos.fr/article/2026-12-10-aqua-techniques>
  - 2026-12-10 Dedoles : fuite de données touchant les factures de ses clients <https://fuitesinfos.fr/article/2026-11-20-dedoles>
  - 2026-12-10 Appart'City : fuite de données sur les réservations de ses clients <https://fuitesinfos.fr/article/2026-12-10-appart-city>
  - 2026-12-10 Gîtes de France Savoie : fuite de données et faux messages de réservation <https://fuitesinfos.fr/article/2026-12-10-gites-de-france-savoie>
  - 2026-12-10 Nestlé : cyberattaque confirmée, salariés et partenaires concernés <https://fuitesinfos.fr/article/2026-12-06-nestle>
  - 2026-12-10 Electro Dépôt : fuite de données clients après une cyberattaque <https://fuitesinfos.fr/article/2026-12-10-electro-depot>
  - 2026-12-10 Clermont Auvergne Métropole : fuite de données visant 10 940 adresses e-mail <https://fuitesinfos.fr/article/2026-12-10-clermont-auvergne-metropole>
  - 2026-12-10 Clickoutil : fuite de données visant les clients de la boutique d'outillage <https://fuitesinfos.fr/article/2026-12-10-clickoutil>
notes …so the probe reads this record every fire instead of waiting for rotation (10 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts. | 2026-12-06 feed-regex recipe returned nothing on the homepage; `url --max-chars 0 https://fuitesinfos.fr/sitemap.xml` and grep article/2026-12-0N- slugs lists dated stories.

## next-ink — Next (next.ink) [standard/candidate, new, lookback 26 h, rss, rel B]
url https://next.ink/ · feed https://next.ink/feed
probe: new, 15 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-10 Apache corrige une nouvelle faille critique dans son module HTTP/2 <https://next.ink/273523/apache-corrige-une-nouvelle-faille-critique-dans-son-module-http-2/>
  - 2026-12-10 PANAME : l’outil pour évaluer la mémorisation des données personnelles dans les modèles <https://next.ink/273003/paname-loutil-pour-evaluer-la-memorisation-des-donnees-personnelles-dans-les-modeles/>
  - 2026-12-10 Plus de 2 300 failles colmatées dans le noyau Linux, dont plusieurs importantes ou critiques <https://next.ink/273331/plus-de-2-300-failles-colmatees-dans-le-noyau-linux-dont-plusieurs-importantes-ou-critiques/>
  - 2026-12-10 2,9 Wh et 1 ml par requête ChatGPT : on plonge dans les eaux troubles d’OpenAI <https://next.ink/273514/29-wh-et-1-ml-par-requete-chatgpt-on-plonge-dans-les-eaux-troubles-dopenai/>
  - 2026-12-10 ☕️ La Commission européenne ne veut pas d’une IA qui vire les travailleurs <https://next.ink/brief-article/la-commission-europeenne-ne-veut-pas-dune-ia-qui-vire-les-travailleurs/>
  - 2026-12-10 Cloudflare annonce le retrait de son résolveur DNS 1.1.1.1 de Belgique <https://next.ink/273515/cloudflare-annonce-le-retrait-de-son-resolveur-dns-1-1-1-1-de-belgique/>
  - … 9 more: `python3 tools/plan_sweep.py <run-id> --items next-ink`
notes …026-10-06 (main agent): content_scope: general-news, since the feed is a general outlet whose items are legitimately mostly non-security (source_health flagged it needs-content-fix without the scope).

## borncity — Borns IT- und Windows-Blog [standard/active, new, lookback 26 h, rss, rel C]
url https://borncity.com/blog/ · feed https://borncity.com/blog/feed/
probe: new, 4 unseen in-window item(s)
  - 2026-12-10 Windows Out-of-Band-Updates für IIS-Schwachstelle CVE-2026-105519 (10.12.2026) <https://borncity.com/blog/2026/12/11/windows-out-of-band-updates-fuer-iis-schwachstelle-cve-2026-105519-10-12-2026/>
  - 2026-12-10 Exchange Subscription Edition (SE) Cumulative Update 1 (10.12.2026) <https://borncity.com/blog/2026/12/11/exchange-subscription-edition-se-cumulative-update-1-10-12-2026/>
  - 2026-12-10 Nach Cybervorfall: Neues vom Drama bei Kontist (10. Dez. 2026) <https://borncity.com/blog/2026/12/10/nach-cybervorfall-neues-vom-drama-bei-kontist-10-dez-2026/>
  - 2026-12-10 Microsoft Defender Merkwürdigkeiten und Bugs (Dez. 2026) <https://borncity.com/blog/2026/12/10/microsoft-defender-merkwuerdigkeiten-und-bugs-dez-2026/>
notes …-intel) | 2026-10-20 (2026-10-20T0256Z-intel): promoted candidate -> active, sources.promotion_due (3 contributing runs). | 2026-11-20 recipe: `?paged=2` on the feed URL reaches older feed pages (S4).

## cyberdaily-au — Cyber Daily (Momentum Media) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.cyberdaily.au/security · feed https://www.cyberdaily.au/security?format=feed&type=rss
probe: new, 5 unseen in-window item(s)
  - 2026-12-11 Hacked! Queensland’s Department of Justice becomes latest cyber attack victim <https://www.cyberdaily.au/security/14572-hacked-queensland-s-department-of-justice-becomes-latest-cyber-attack-victim>
  - 2026-12-11 Federal A-G’s Department hit by cyber attack <https://www.cyberdaily.au/security/14568-federal-a-g-s-department-hit-by-cyber-attack>
  - 2026-12-11 Act Now! Aussie cyber agency issues Critical Alert warning of fake IT support calls <https://www.cyberdaily.au/security/14567-act-now-aussie-cyber-agency-issues-critical-alert-warning-of-fake-it-support-calls>
  - 2026-12-11 Huntress tackles AI-powered impersonation with deepfake security training <https://www.cyberdaily.au/security/14566-huntress-tackles-ai-powered-impersonation-with-deepfake-security-training>
  - 2026-12-11 Mind Australia confirms cyber investigation underway in wake of ransomware claims <https://www.cyberdaily.au/security/14565-mind-australia-confirms-cyber-investigation-underway-in-wake-of-ransomware-claims>
notes …record every fire instead of waiting for rotation (13 dated items, newest 2026-12-02). A feed shorter than the lookback is flagged in the slice; the listing recipe below still applies for older posts.

## tio-ch-attacco-informatico — Ticinonline (tio.ch), topic page 'Attacco informatico' [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.tio.ch/temi/attacco-informatico · recipe `sitemap https://www.tio.ch/temi/attacco-informatico --prefix https://www.tio.ch/`
probe: new, 6 page(s) new to the sitemap — pages added since an earlier fire read this sitemap, which carries no dates: titles are URL slugs, so take each page's date from the page
  -  LIVE SVIZZERA 18 ore Dopo Läderach, anche Nestlé conferma l'attacco informatico <https://www.tio.ch/svizzera/economia/1967813/attacco-dati-nestle-laderach-conferma>
  -  LIVE SVIZZERA 18 ore Attacco hacker a Läderach, coinvolti oltre 36'000 clienti <https://www.tio.ch/svizzera/cronaca/1967801/laderach-dati-attacco-azienda-clienti-sistemi-hacker-coinvolti>
  -  cybersicurezza <https://www.tio.ch/temi/cybersicurezza>
  -  balerna <https://www.tio.ch/temi/balerna>
  -  POLITICA MONETARIA <https://www.tio.ch/temi/politica-monetaria>
  -  afd <https://www.tio.ch/temi/afd>
notes …set so the planner probes this record mechanically, tested live: the topic page's links read as an undated sitemap: after the first read only new links show, every article of the topic being on point.

## lemagit — LeMagIT (lemagit.fr) [standard/candidate, new, lookback 26 h, bridge, rel B]
url https://www.lemagit.fr · feed https://www.lemagit.fr/rss/ContentSyndication.xml
probe: new, 2 unseen in-window item(s)
  - 2026-12-10 Comment passer au SOC autonome <https://www.lemagit.fr/conseil/Comment-passer-au-SOC-autonome>
  - 2026-12-10 Accompagnement IA : Devoteam formera 300 ingénieurs FDE avec AWS <https://www.lemagit.fr/actualites/366655783/Accompagnement-IA-Devoteam-formera-300-ingenieurs-FDE-avec-AWS>
notes …; extract reads the free part of articles. | 2026-12-03 (platform review): the site-wide syndication RSS lists about 20 dated items a day (French IT press, strong ransomware desk). The probe reads it.

## dpo-partage — DPO Partage (dpo-partage.fr) [standard/candidate, new, lookback 26 h, bridge, rel C]
url https://www.dpo-partage.fr/ · feed https://www.dpo-partage.fr/feed/
probe: new, 15 unseen in-window item(s) · the 3 with a security word in the title lead, newest first within each group
  - 2026-12-11 Code généré par IA : quelles modifications touchant aux données personnelles exigent une relecture humaine en décembre 2026 <https://www.dpo-partage.fr/code-genere-par-ia-relecture-humaine-rgpd/>
  - 2026-12-10 Fuite de données Electro Dépôt : ce que doivent faire les entreprises et artisans clients après l’intrusion de novembre 2026 <https://www.dpo-partage.fr/fuite-donnees-electro-depot-entreprises-artisans-clients-que-faire/>
  - 2026-12-10 Faille .NET NemesIIS CVE-2026-142748 : correctif du 8 décembre, serveurs IIS attaqués <https://www.dpo-partage.fr/faille-net-nemesiis-cve-2026-142748-serveurs-iis/> [covered? CVE-2026-142748 → 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net]
  - 2026-12-11 Gemini agent et minis dans Google Workspace : réglages de l’administrateur et contrôles du DPO au 9 décembre 2026 <https://www.dpo-partage.fr/gemini-agent-minis-google-workspace-rgpd/>
  - 2026-12-11 Notification violation de données CNIL : bilan de novembre 2026 et Maileva <https://www.dpo-partage.fr/notification-violation-donnees-cnil-novembre-2026-maileva/>
  - 2026-12-11 Petite amende CNIL : 61 sanctions simplifiées en 2026 et des montants voisins chez les autres autorités européennes <https://www.dpo-partage.fr/petite-amende-cnil-sanction-simplifiee-europe/>
  - 2026-12-11 Analyse ergonomique d’un poste de travail avec capteurs : fréquence cardiaque et EMG, quelles règles RGPD au 10 décembre 2026 <https://www.dpo-partage.fr/analyse-ergonomique-poste-de-travail-capteurs-rgpd/>
  - 2026-12-11 Artefact Claude partagé : ce qu’Explore rend visible dans l’entreprise depuis le 9 décembre 2026 <https://www.dpo-partage.fr/artefact-claude-explore-partage-entreprise-rgpd/>
  - 2026-12-11 Authentification multifacteur : un code reçu par e-mail ne suffit pas, rappelle la CNIL à la DGFIP le 10 décembre 2026 <https://www.dpo-partage.fr/authentification-multifacteur-code-email-cnil-dgfip/>
  - 2026-12-10 Jouet intelligence artificielle : la CNIL bientôt saisie, ce que le RGPD impose avant Noël 2026 <https://www.dpo-partage.fr/jouet-intelligence-artificielle-rgpd-cnil-noel-2026/>
  - 2026-12-10 Mise en demeure CNIL publique de la DGFiP : des durées de conservation jamais appliquées depuis 2016, ce que le DPO en retient <https://www.dpo-partage.fr/mise-en-demeure-cnil-dgfip-durees-conservation/>
  - 2026-12-10 Obligations RGPD des organismes publics : ce qui diffère des entreprises, du DPO aux sanctions <https://www.dpo-partage.fr/obligations-rgpd-organismes-publics/>
  - … 3 more: `python3 tools/plan_sweep.py <run-id> --items dpo-partage`
notes …t; cited in the Infomaniak update. Reads with `extract <article URL>`. | 2026-12-07 (platform review, v4.96): the WordPress feed reads directly (12 items, newest 2026-12-06), so the planner probes it.

## Home-country press sweep (run by the planner: Google News CH edition, de, fr, it, the window only)
Incident and leak headlines published in the window, the home country's outlets first, then headlines with a security word in the title, newest first within each group. Triage the titles here instead of re-running this sweep: claim a story before you drill it, read a line's → URL, find the others with `news-resolve "<title>" <host>` or `WebSearch "<title>" site:<host>`. Your own `news-search` is for a named lead, a term this list lacks or a neighbour (`--country DE|AT|FR|IT`). A line marked `[covered? <term> → <entry>]` names an incident or product that in-window entry carries: drill it only for a development the entry lacks.
60 article(s) an earlier fire's agents already saw are left out.
2026-12-11 03:10Z | Blick | blick.ch | de | Hackerangriff legt Webshop der Rhätischen Bahn lahm
2026-12-11 01:13Z | The Cryptonomist | cryptonomist.ch | it | L’attacco hacker di Vapor Panda prende di mira circa 290 organizzazioni in quasi 60 Paesi → https://cryptonomist.ch/2026/12/11/attacco-hacker-di-vapor-panda/
2026-12-10 21:36Z | Marchhoefe24 | marchhoefe24.ch | de | Cyberangriff auf Abacus Research AG
2026-12-10 20:25Z | St. Galler Tagblatt | tagblatt.ch | de | KI-Attacke auf Abacus: Wiederherstellung der Dienste dauert länger als erwartet
2026-12-10 18:57Z | allnews.ch | allnews.ch | fr | Abacus poursuit son combat contre la cyberattaque
2026-12-10 17:53Z | Sarganserländer | sarganserlaender.ch | de | Hackerangriff auf Läderach: Daten von über 36'000 Kunden betroffen
2026-12-10 17:32Z | zentralplus | zentralplus.ch | de | Cyberangriff auf Rhätische Bahn → https://www.zentralplus.ch/news/cyberangriff-auf-rhaetische-bahn-2917731/
2026-12-10 16:56Z | Tages-Anzeiger | tagesanzeiger.ch | de | FC Winterthur: FCW wird zum Opfer von Hackerangriff → https://www.tagesanzeiger.ch/fc-winterthur-fcw-wird-zum-opfer-von-hackerangriff-755736218233
2026-12-10 16:33Z | finanzen.ch | finanzen.ch | de | DHL-Aktie im Minus: Logistikriese meldet Hackerangriff, Betrieb läuft normal (not among the 2211 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-10 16:31Z | MoneyMag.ch | moneymag.ch | it | Cyberattacco con IA ad Abacus: EDI ed E-Business fuori uso, 65'000 clienti e una filiale a Lugano
2026-12-10 16:00Z | blue News | bluewin.ch | fr | Chemins de fer rhétiques: cyberattaque contre des données d'usagers → https://www.bluewin.ch/fr/infos/economie/chemins-de-fer-rh-tiques-cyberattaque-contre-des-donn-es-d-usagers-li.3706416
2026-12-10 16:00Z | Tages-Anzeiger | tagesanzeiger.ch | de | Amherd bricht ihr Schweigen zum F-35-Kauf: «Es wäre besser, sie hätten die Akten auch gelesen» (not among the 202 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-10 15:51Z | Tages-Anzeiger | tagesanzeiger.ch | de | Webshop angegriffen: Rhätische Bahn warnt nach Cyberattacke 22’000 Kundinnen und Kunden (not among the 202 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-10 15:49Z | Watson | watson.ch | de | Cyberangriff auf Rhätische Bahn: Auch Personendaten betroffen → https://www.watson.ch/schweiz/digital/977151312-cyberangriff-auf-rhaetische-bahn-personendaten-betroffen
2026-12-10 15:30Z | Südostschweiz | suedostschweiz.ch | de | Datenleck bei der RhB: Unbefugte greifen auf Buchungsplattform zu → https://www.suedostschweiz.ch/graubuenden/datenleck-bei-der-rhb-unbefugte-greifen-auf-buchungsplattform-zu-2265011
2026-12-10 15:29Z | Engadiner Post | engadinerpost.ch | de | Cyberattacke auf RhB-Webshop
2026-12-10 15:28Z | Ticinonews | ticinonews.ch | it | La Ferrovia retica vittima di un attacco informatico
2026-12-10 15:27Z | Nau | nau.ch | de | Cyber-Attacke auf Rhätische Bahn – Kundendaten betroffen → https://www.nau.ch/news/schweiz/cyber-attacke-auf-rhatische-bahn-67214106
2026-12-10 15:25Z | Corriere del Ticino | cdt.ch | it | La Ferrovia retica vittima di un attacco informatico
2026-12-10 15:20Z | 20 Minuten | 20min.ch | de | Cyberangriff auf RhB-Buchungsplattform – rund 22’000 Kunden vorsorglich informiert → https://www.20min.ch/story/rhaetische-bahn-cyberangriff-auf-die-rhb-daten-von-reisenden-betroffen-103682980
2026-12-10 15:01Z | GRHeute | grheute.ch | de | Cyberangriff auf RhB-Webshop
2026-12-10 15:00Z | NZZ | nzz.ch | de | Die neuesten Meldungen aus der Wirtschaft. → https://www.nzz.ch/deutschland/politik/die-wichtigsten-fragen-und-antworten-zum-umbau-der-deutschen-bundeswehr-ld.10088396
2026-12-10 14:50Z | SRF | srf.ch | de | Softwareanbieter Abacus von Cyberangriff betroffen (not among the 155 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-10 13:54Z | LEADER Digital | leaderdigital.ch | de | Cyberangriff zwingt Abacus, Server vom Netz zu nehmen
2026-12-10 13:32Z | Der Bund | derbund.ch | de | Cyberangriff auf Läderach: Hacker erbeuten Daten von über 36’000 Kunden
2026-12-10 13:32Z | Tages-Anzeiger | tagesanzeiger.ch | de | Cyberangriff auf Läderach: Hacker erbeuten Daten von über 36’000 Kunden → https://www.tagesanzeiger.ch/laederach-cyberangriff-trifft-daten-von-36000-kunden-341001879408
2026-12-10 13:19Z | ICTjournal | ictjournal.ch | fr | Faille critique chez Microsoft: Neuchâtel a suspendu ses services en ligne par précaution → https://www.ictjournal.ch/news/2026-12-10/faille-critique-chez-microsoft-neuchatel-a-suspendu-ses-services-en-ligne-par
2026-12-10 13:17Z | The Cryptonomist | cryptonomist.ch | it | Cybersicurezza della Corea del Sud: nuova strategia contro i furti di crypto → https://cryptonomist.ch/2026/12/10/cybersicurezza-della-corea-del-sud/
2026-12-10 12:19Z | Inside IT | inside-it.ch | de | Kundendaten von Chocolatier Läderach gestohlen → https://www.inside-it.ch/kundendaten-von-chocolatier-laederach-gestohlen-20261210
2026-12-10 11:31Z | Finanz und Wirtschaft | fuw.ch | de | Cyberangriff auf Nestlé: Hacker greifen auf Daten von Konsumenten zu → https://www.fuw.ch/cyberangriff-hacker-greifen-auf-nestle-daten-zu-764283586034
2026-12-10 11:09Z | Inside IT | inside-it.ch | de | Nestlé bestätigt unbefugten Zugriff auf Geschäftsdaten → https://www.inside-it.ch/nestle-bestaetigt-unbefugten-zugriff-auf-geschaeftsdaten-20261210
2026-12-10 10:57Z | Business Class Ost | businessclassost.ch | de | Cyberangriff auf den Wittenbacher Software-Riesen Abacus
2026-12-10 10:38Z | Cash | cash.ch | de | Cyberangriff bei Nestle: Unbefugte greifen auf Unternehmensdaten zu → https://www.cash.ch/news/top-news/cyberangriff-bei-nestle-unbefugte-greifen-auf-unternehmensdaten-zu-991956
2026-12-10 10:38Z | ICTjournal | ictjournal.ch | fr | Abacus Research fait face à une cyberattaque assistée par l’IA → https://www.ictjournal.ch/news/2026-12-10/abacus-research-fait-face-a-une-cyberattaque-assistee-par-lia
2026-12-10 10:35Z | Nau | nau.ch | de | Chocolatier Läderach ist Opfer eines Hackerangriffs → https://www.nau.ch/news/schweiz/chocolatier-laderach-ist-opfer-eines-hackerangriffs-67213969
2026-12-10 10:29Z | Blick | blick.ch | fr | Suisse: Läderach subit une cyberattaque touchant 36'000 clients
2026-12-10 10:18Z | Watson | watson.ch | de | Nestlé bestätigt unbefugten Zugriff auf Unternehmensdaten → https://www.watson.ch/wirtschaft/digital/950437563-nestle-bestaetigt-unbefugten-zugriff-auf-unternehmensdaten
2026-12-10 10:14Z | 24 Heures | 24heures.ch | fr | La cyberattaque chez Nestlé expose aussi les consommateurs → https://www.24heures.ch/nestle-la-cyberattaque-expose-aussi-les-consommateurs-788527477700
2026-12-10 10:11Z | Watson | watson.ch | de | Chocolatier Läderach ist Opfer eines Hackerangriffs: Daten von zahlreichen Kunden erbeutet (not among the 375 articles of the publisher's news sitemaps: probably an older article Google re-dated, take its date from the page first)
2026-12-10 09:49Z | Ticinonews | ticinonews.ch | it | Attacco informatico contro Nestlé: toccati i dati dei dipendenti
2026-12-10 09:47Z | Ticinonline | tio.ch | it | Dopo Läderach, anche Nestlé conferma l'attacco informatico → https://www.tio.ch/svizzera/economia/1967813/attacco-dati-nestle-laderach-conferma
2026-12-10 09:45Z | Corriere del Ticino | cdt.ch | it | Nestlé colpita da un attacco informatico
2026-12-10 09:38Z | Le Temps | letemps.ch | de | Nestlé bestätigt Datendiebstahl, der Mitarbeitende und Kunden betrifft → https://www.letemps.ch/de/cyber/cybersicherheit/nestle-bestatigt-datendiebstahl-der-mitarbeitende-und-kunden-betrifft
2026-12-10 09:30Z | PCtipp | pctipp.ch | de | Cyberangriff auf Abacus Research AG → https://www.pctipp.ch/themen/news/cyberangriff-auf-abacus-research-ag
2026-12-10 09:29Z | The Cryptonomist | cryptonomist.ch | it | Attacco hacker a Binance: nuove misure di sicurezza → https://cryptonomist.ch/2026/12/10/attacco-hacker-a-binance/

# Victim channels behind covered incidents — 2 changed of 17 watched (4 seeded, 1 unreadable, 9 unchanged)

Each page below is the victim's or vendor's own page an incident entry cites (status page, newsroom notice, customer communique), changed since the fire named read it. The fresh read is in this run's cache (`fetch_source.py --run <run-id> --grep '<term>' cached <URL>`). Return an `update-of:<entry-id>` item only when the change moves what a defender does (a new vector, scope or data class, an attribution, a containment or reset instruction, a closed or reopened incident), after checking the entry does not already carry it, and quote the page's own dated line. A victim's follow-up published as a new page is not here: the press sweep and the newsroom reads find those. Record the outcome in one source_ledger row `{ id: revision-watch-victim, attempted: true, in_horizon_items: <changed>, returned: <items>, note: "<host>: <one-word reason>; …" }`.

## https://www.gl-inet.com/en-us/blogs/blog/goodcloud-security-incident-timeline-and-update-2026-12-04
entries 2026-11-23/glinet-goodcloud-exploited-routers-kvm-malware-survives-fix · +0/−1 lines since 2026-12-10T0355Z-intel (2026-12-10)

## https://www.nomachine.com/SU11X00295
entries 2026-11-29/nomachine-personal-edition-windows-installer-trojanised · +8/−4 lines since 2026-12-07T0356Z-intel (2026-12-07)
  + - [](https://kb.nomachine.com/SU11X00295)
  + QUICK LINKS
  + - [Products](https://store.whitezero.com/)
  + - [Article and FAQs](https://kb.nomachine.com/articles)
  + - [Software Updates](https://kb.nomachine.com/softwareupdates)
  + - [News](https://nomachine.com/nnews)
  + This website uses cookies to help us give you the best experience when you visit our website. By continuing to use this website, you consent to our use of these cookies [(Privacy Policy)](https://www.nomachine.com/AR05P0
  + - [(Privacy Policy)](https://www.nomachine.com/AR05P00977)

Unreadable this fire (open one by hand only when its incident is still developing): https://www.nomachine.com/SU11X00294 (fetch_source: all transports failed for https://www.nomachine.com/SU11X00294: direct=(direct HTTP 302, 10 B); trafilatura=(no readable body); jina=(reader proxy)

Re-rendered (re-seeded, not compared): https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/ (2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack)

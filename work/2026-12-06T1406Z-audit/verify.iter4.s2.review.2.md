# review entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 51/51, updates 21/22, sections 17/18 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Danfoss AK-SM and AK-SC, Copeland xweb and Dixell xweb refrigeration controllers compromised in France, at least six more European countries and Switzerland, with France blaming the IRGC unit Shahid Kaveh for the October campaign; Midnight Blue reports six unpatched pre-authentication flaws in AK-SM 800A firmware up to and including 5.4.0, now with a working exploit"
    5  headline: "Danfoss AK-SM 800A: six unpatched pre-auth RCE flaws, Strict mode does not remove them; France blames IRGC"
    6  summary: >
    7    Coopérative U, Intermarché and E. Leclerc confirmed a cyberattack on their refrigeration systems overnight on 11 to 12 October 2026, a remotely forced defrost at hundreds of French stores, and on 2026-11-09 France's foreign ministry attributed that campaign, and only that campaign, to the Iranian unit Shahid Kaveh. More followed: more than 115 stores in at least six more countries and the first German shops on 2026-11-02, altered cold-room settings at three sites of the French blood service through a supplier, and, per SRF on 2026-11-05, a Köniz butcher and three Volg stores in Switzerland. CERT-FR reports numerous compromises of Danfoss AK-SM and AK-SC controllers and of Copeland xweb and Dixell xweb, and NCSC Switzerland rates the activity actively exploited. On 2026-11-11 Midnight Blue reported six pre-authentication remote-code-execution flaws in Danfoss AK-SM 800A firmware; it now says they remain in every version up to and including 5.4.0, lists them under CVE-2026-129713 and says a working proof-of-concept exploit has been developed, while Danfoss published that CVE on 2026-11-20 (CVSS 9.3, an unauthenticated stack overflow in AK-SM 8xxA firmware 5.4.0 and earlier, fix only in an announced 5.5.x) and CVE-2026-127057 (CVSS 9.9, default credentials on every legacy AK-SC 355 and AK-SM 800, no fix); CCB says updating, new passwords and Strict mode are insufficient, so removing internet exposure comes first, and BACS's statement of 2026-11-10 that updates fix the known flaws predates the report and does not cover the six. CISA added three older AK-SM 800A flaws (CVE-2023-25914, CVE-2023-25915 and CVE-2025-41450) to its exploited-vulnerabilities catalogue on 2026-11-25 without tying them to this campaign.
    8  discovered_at: "2026-10-13T03:41:00Z"
    9  updated_at: "2026-11-29T14:50:05Z"
   10  event_date: "2026-10-12"
   11  run_id: 2026-10-13T0256Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [ot-ics, actively-exploited, nation-state, vulnerabilities, zero-day, rce, pre-auth, no-patch, cisa-kev]
   15  regions: [europe, switzerland]
   16  sectors: [retail, healthcare]
   17  entities: ["incident:danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack-2026-10", "actor:shahid-kaveh", "actor:cyberav3ngers", "product:danfoss-ak-sm-800", "product:danfoss-ak-sc-355", "product:danfoss-ak-sm-800a", "product:copeland-xweb", "product:dixell-xweb"]
   18  techniques: [T1190, T1133, T1078, T1078.001, T1595.001, T1596.005]
   19  affected_products: ["Danfoss AK-SM 800", "Danfoss AK-SC 355", "Danfoss AK-SM 800A", "Copeland xweb", "Dixell xweb"]
   20  cves:
   21    - id: CVE-2026-129713
   22      cvss: "9.3"
   23      epss: null
   24      type: memory-corruption
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [no-patch, mitigation-only]
   28      affected: "Danfoss AK-SM 8xxA firmware 5.4.0 and earlier"
   29      fixed: "none yet; Danfoss announces a 5.5.x release that is not yet published"
   30    - id: CVE-2026-127057
   31      cvss: "9.9"
   32      epss: null
   33      type: auth-bypass
   34      vector: zero-click
   35      auth: default-config
   36      status: [no-patch, mitigation-only]
   37      affected: "Danfoss legacy AK-SC 355 and AK-SM 800, all versions"
   38      fixed: "none; Danfoss tells owners to replace the units with the AK-SM 800A series"
   39    - id: CVE-2025-41450
   40      cvss: "8.2"
   41      epss: null
   42      type: auth-bypass
   43      vector: user-interaction
   44      auth: pre-auth
   45      status: [cisa-kev, exploited, patch-available]
   46      affected: "Danfoss AK-SM 8xxA series prior to 4.2"
   47      fixed: "4.2"
   48    - id: CVE-2023-25914
   49      cvss: "7.5"
   50      epss: null
   51      type: path-traversal
   52      vector: zero-click
   53      auth: pre-auth
   54      status: [cisa-kev, exploited, patch-available]
   55      affected: "Danfoss AK-SM 800A, all series, software below 3.3"
   56      fixed: "software 3.3"
   57    - id: CVE-2023-25915
   58      cvss: "9.8"
   59      epss: null
   60      type: rce
   61      vector: zero-click
   62      auth: post-auth
   63      status: [cisa-kev, exploited, patch-available]
   64      affected: "Danfoss AK-SM 800A, all series, software below 3.3"
   65      fixed: "software 3.3"
   66  sources:
   67    - url: "https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/"
   68      publisher: "CERT-FR (alert CERTFR-2026-ALE-012)"
   69      date: "2026-10-12"
   70      role: primary
   71    - url: "https://www.khaleejtimes.com/world/europe/french-supermarkets-refrigerator-shutdown-cyberattack"
   72      publisher: "AFP (via Khaleej Times)"
   73      date: "2026-10-12"
   74      role: corroborating
   75    - url: "https://www.bfmtv.com/economie/consommation/la-temperature-est-montee-jusqu-a-50-degres-une-cyberattaque-contre-les-systemes-frigorifiques-provoque-la-destruction-de-produits-frais-dans-des-centaines-d-intermarche-et-de-super-u_AN-202610120327.html"
   76      publisher: "BFMTV"
   77      date: "2026-10-12"
   78      role: corroborating
   79    - url: "https://www.infosecurity-magazine.com/news/french-supermarket-chains/"
   80      publisher: "Infosecurity Magazine"
   81      date: "2026-10-12"
   82      role: corroborating
   83    - url: "https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/"
   84      publisher: "CERT-FR (alert CERTFR-2026-ALE-012, revised version)"
   85      date: "2026-10-13"
   86      role: primary
   87    - url: "https://security-hub.ncsc.admin.ch/#/posts/13054"
   88      publisher: "NCSC Switzerland (Security Hub advisory 13054)"
   89      date: "2026-10-13"
   90      role: corroborating
   91    - url: "https://www.coolingpost.com/world-news/danfoss-moves-to-mitigate-cyberattack/"
   92      publisher: "Cooling Post"
   93      date: "2026-10-12"
   94      role: corroborating
   95    - url: "https://www.blick.ch/fr/suisse/cyberattaque-les-frigos-de-migros-et-coop-sont-ils-proteges/79vpc6q"
   96      publisher: "Blick"
   97      date: "2026-10-13"
   98      role: corroborating
   99    - url: "https://censys.com/blog/frostbitten-in-france-a-danfoss-storeview-internet-exposure-report/"
  100      publisher: "Censys"
  101      date: "2026-10-14"
  102      role: corroborating
  103    - url: "https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/"
  104      publisher: "CERT-FR (alert CERTFR-2026-ALE-012, third version)"
  105      date: "2026-10-16"
  106      role: primary
  107    - url: "https://dixell.fr/wp-content/uploads/2026/10/Recommandations-pour-une-utilisation-securisee-des-superviseurs-XWEB-v1.0.pdf"
  108      publisher: "Dixell France (Copeland)"
  109      date: "2026-10-14"
  110      role: corroborating
  111    - url: "https://www.lemonde.fr/economie/article/2026/10/12/journee-noire-dans-les-supermarches-francais-apres-une-cyberattaque-massive_6792763_3234.html"
  112      publisher: "Le Monde"
  113      date: "2026-10-12"
  114      role: corroborating
  115    - url: "https://www.securityweek.com/supermarket-refrigeration-attack-widens-to-copeland-dixell-controllers/"
  116      publisher: "SecurityWeek"
  117      date: "2026-10-15"
  118      role: corroborating
  119    - url: "https://www.cybersecuritydive.com/news/thousands-refrigerator-devices-exposed-french-cyberattack/833117/"
  120      publisher: "Cybersecurity Dive"
  121      date: "2026-10-15"
  122      role: corroborating
  123    - url: "https://www.publicsenat.fr/actualites/politique/des-defauts-de-securisation-elementaire-et-des-mots-de-passe-faibles-ont-permis-la-cyberattaque-contre-les-frigos-de-supermarches"
  124      publisher: "Public Sénat"
  125      date: "2026-10-21"
  126      role: corroborating
  127    - url: "https://www.lemondeinformatique.fr/actualites/lire-frigos-de-supermarches-pirates-l-anssi-pointe-des-failles-de-securite-elementaires-100864.html"
  128      publisher: "Le Monde Informatique"
  129      date: "2026-10-22"
  130      role: corroborating
  131    - url: "https://www.forescout.com/blog/cold-chain-open-control-exposed-refrigeration-systems-reveal-global-risk/"
  132      publisher: "Forescout Research (Vedere Labs)"
  133      date: "2026-10-22"
  134      role: corroborating
  135    - url: "https://www.internazionale.it/ultime-notizie-reuters/2026/10/29/exclusive-pentagon-treating-military-base-freezer-malfunctions-as-suspected-cyberattack-officials-say"
  136      publisher: "Reuters (republished by Internazionale)"
  137      date: "2026-10-29"
  138      role: corroborating
  139    - url: "https://www.nextgov.com/cybersecurity/2026/10/officials-suspect-iran-series-cyberattacks-military-base-freezers/416934/"
  140      publisher: "Nextgov"
  141      date: "2026-10-30"
  142      role: corroborating
  143    - url: "https://www.theguardian.com/world/2026/nov/02/supermarket-freezers-across-europe-hit-by-second-suspected-cyber-attack"
  144      publisher: "The Guardian"
  145      date: "2026-11-02"
  146      role: corroborating
  147    - url: "https://www.bleepingcomputer.com/news/security/hackers-disrupt-refrigeration-systems-at-european-supermarkets/"
  148      publisher: "BleepingComputer"
  149      date: "2026-11-02"
  150      role: corroborating
  151    - url: "https://www.euronews.com/2026/11/02/cyberattack-hits-belgian-supermarket-fridges-and-freezers"
  152      publisher: "Euronews"
  153      date: "2026-11-02"
  154      role: corroborating
  155    - url: "https://www.tagesschau.de/wirtschaft/technologie/cyberangriff-supermaerkte-100.html"
  156      publisher: "Tagesschau (ARD)"
  157      date: "2026-11-02"
  158      role: corroborating
  159    - url: "https://cyberinsider.com/supermarket-refrigeration-cyberattacks-belgium-sweden/"
  160      publisher: "CyberInsider"
  161      date: "2026-11-02"
  162      role: corroborating
  163    - url: "https://www.20min.ch/story/seit-mitte-oktober-mysterioese-hacking-welle-trifft-europaeische-supermaerkte-103660687"
  164      publisher: "20 Minuten"
  165      date: "2026-11-02"
  166      role: corroborating
  167    - url: "https://www.heise.de/news/Cyberangriffe-auf-Kuehlschraenke-Erste-deutsche-Faelle-in-Bayern-und-NRW-11508922.html"
  168      publisher: "heise online"
  169      date: "2026-11-03"
  170      role: corroborating
  171    - url: "https://www1.wdr.de/nrw/cyberangriffe-supermarkt-kuehltruhen-nrw-100.html"
  172      publisher: "WDR"
  173      date: "2026-11-03"
  174      role: corroborating
  175    - url: "https://www.sentinelone.com/labs/defrost-and-disrupt-an-assessment-of-europe-s-refrigeration-attacks/"
  176      publisher: "SentinelLABS"
  177      date: "2026-11-03"
  178      role: corroborating
  179    - url: "https://www.lecanardenchaine.fr/police-justice/55332-les-hackers-ont-du-sang-sur-les-mains"
  180      publisher: "Le Canard enchaîné"
  181      date: "2026-11-03"
  182      role: corroborating
  183    - url: "https://presse.efs.sante.fr/actualites/l-efs-confirme-l-incident-de-cybersecurite-impactant-un-de-ces-prestataires-d-equipement-frigorifique-2c07c-08a0a.html"
  184      publisher: "Établissement français du sang (press release, in French)"
  185      date: "2026-11-03"
  186      role: primary
  187    - url: "https://www.coolworld-rentals.com/news/cybersecurity-update"
  188      publisher: "Coolworld International (statement)"
  189      date: "2026-11-04"
  190      role: corroborating
  191    - url: "https://www.enisa.europa.eu/news/joint-statement-on-cyber-incidents-in-refrigeration-systems-across-the-eu"
  192      publisher: "ENISA (joint statement)"
  193      date: "2026-11-04"
  194      role: primary
  195    - url: "https://www.bleepingcomputer.com/news/security/cyberattack-disrupts-blood-storage-refrigeration-systems-in-france/"
  196      publisher: "BleepingComputer (blood-storage refrigeration)"
  197      date: "2026-11-04"
  198      role: corroborating
  199    - url: "https://www.heise.de/news/Nach-Gefriertruhen-Attacken-Jetzt-Blutbank-Kuehlung-im-Visier-11511444.html"
  200      publisher: "heise online (blood-bank cooling)"
  201      date: "2026-11-04"
  202      role: corroborating
  203    - url: "https://www.srf.ch/news/international/hintergruende-unklar-hackerangriff-auf-kuehlsysteme-blutbanken-in-frankreich-betroffen"
  204      publisher: "SRF"
  205      date: "2026-11-04"
  206      role: corroborating
  207    - url: "https://www.acn.gov.it/portale/w/sicurezza-dei-sistemi-a-supporto-della-catena-del-freddo-e-interfacce-di-management-di-sistemi-connessi-richiamo-urgente-alle-misure-di-verifica-e-mitigazione"
  208      publisher: "CSIRT Italia (bulletin BL02/261104/CSIRT-ITA)"
  209      date: "2026-11-04"
  210      role: corroborating
  211    - url: "https://www.acn.gov.it/portale/w/misure-urgenti-di-verifica-e-mitigazione-per-operatori-della-distribuzione-alimentare-e-della-filiera-del-freddo"
  212      publisher: "CSIRT Italia (bulletin BL01/261013/CSIRT-ITA, version of 2026-11-04)"
  213      date: "2026-11-04"
  214      role: corroborating
  215    - url: "https://www.srf.ch/news/schweiz/kuehlanlage-manipuliert-berner-metzgerei-opfer-von-hackerangriff-auch-volg-betroffen"
  216      publisher: "SRF"
  217      date: "2026-11-05"
  218      role: corroborating
  219    - url: "https://www.swissinfo.ch/ger/metzgerei-in-k%c3%b6niz-muss-nach-cyberangriff-vor%c3%bcbergehend-schliessen/92334848"
  220      publisher: "Keystone-SDA via swissinfo.ch (Köniz butcher)"
  221      date: "2026-11-05"
  222      role: corroborating
  223    - url: "https://www.swissinfo.ch/ger/hackerattacken-auf-gewerbe%3a-bund-begr%c3%bcsst-freiwillige-meldungen/92335202"
  224      publisher: "Keystone-SDA via swissinfo.ch (BACS statement)"
  225      date: "2026-11-05"
  226      role: corroborating
  227    - url: "https://www.cisa.gov/resources-tools/resources/us-government-partners-urge-hardening-industrial-refrigeration-and-cold-chain-monitoring-systems"
  228      publisher: "CISA, FBI, HHS, USDA and DOT (joint fact sheet)"
  229      date: "2026-11-05"
  230      role: corroborating
  231    - url: "https://ransom-isac.org/blog/the-copeland-incident/"
  232      publisher: "Ransom-ISAC"
  233      date: "2026-11-06"
  234      role: corroborating
  235    - url: "https://unit42.paloaltonetworks.com/europes-refrigeration-systems-attacks/"
  236      publisher: "Unit 42 (Palo Alto Networks)"
  237      date: "2026-11-06"
  238      role: corroborating
  239    - url: "https://www.diplomatie.gouv.fr/fr/presse-et-ressources/decouvrir-et-informer/actualites/declaration-d-attribution-a-l-iran-de-cyberattaques-visant-la-france"
  240      publisher: "French Ministry for Europe and Foreign Affairs (attribution statement)"
  241      date: "2026-11-09"
  242      role: corroborating
  243    - url: "https://www.cert.ssi.gouv.fr/uploads/CERTFR-2026-CTI-009.pdf"
  244      publisher: "CERT-FR (CERTFR-2026-CTI-009, report of the C4 crisis cell)"
  245      date: "2026-11-09"
  246      role: corroborating
  247    - url: "https://www.sekoia.com/blog/the-cold-chain-on-fire-unpatched-danfoss-controllers-exploited"
  248      publisher: "Sekoia"
  249      date: "2026-11-10"
  250      role: corroborating
  251    - url: "https://www.nbcnews.com/world/france/france-supermarket-cyberattacks-iran-revolutionary-guard-corps-accused-rcna608354"
  252      publisher: "Reuters (via NBC News)"
  253      date: "2026-11-09"
  254      role: corroborating
  255    - url: "https://www.bacs.admin.ch/de/warnung-kuehlanlagen-de"
  256      publisher: "BACS / NCSC.ch (public warning on cold-chain controllers)"
  257      date: "2026-11-10"
  258      role: corroborating
  259    - url: "https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a"
  260      publisher: "Midnight Blue (page prints November 2026; day per BSI)"
  261      date: "2026-11-11"
  262      role: corroborating
  263    - url: "https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-306525-1032.pdf?__blob=publicationFile&v=2"
  264      publisher: "BSI (IT-Sicherheitshinweis BITS-H 2026-306525-10e2)"
  265      date: "2026-11-13"
  266      role: corroborating
  267    - url: "https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action"
  268      publisher: "CCB (Centre for Cybersecurity Belgium)"
  269      date: "2026-11-12"
  270      role: corroborating
  271    - url: "https://www.heise.de/news/Supermarkt-Angriffe-Danfoss-Kuehlsteuerungen-blieben-trotz-Updates-angreifbar-11524376.html"
  272      publisher: "heise"
  273      date: "2026-11-13"
  274      role: corroborating
  275    - url: "https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/"
  276      publisher: "Danfoss (security advisories page, as read)"
  277      date: "2026-11-14"
  278      role: corroborating
  279    - url: "https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/"
  280      publisher: "Danfoss (AK-SM 800A software readme, as read)"
  281      date: "2026-11-14"
  282      role: corroborating
  283    - url: "https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/"
  284      publisher: "Danfoss (DSA-2026-12-01)"
  285      date: "2026-11-20"
  286      role: primary
  287    - url: "https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/"
  288      publisher: "Danfoss (DSA-2026-12-02)"
  289      date: "2026-11-20"
  290      role: primary
  291    - url: "https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-306525-1032.pdf?__blob=publicationFile&v=2"
  292      publisher: "BSI (BITS-H 2026-306525-11e2, version 1.1)"
  293      date: "2026-11-17"
  294      role: corroborating
  295    - url: "https://www.cisa.gov/news-events/alerts/2026/11/25/cisa-adds-10-known-exploited-vulnerabilities-catalog"
  296      publisher: "CISA"
  297      date: "2026-11-25"
  298      role: corroborating
  299    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  300      publisher: "CISA KEV catalogue"
  301      date: "2026-11-25"
  302      role: corroborating
  303    - url: "https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2023-08-01/"
  304      publisher: "Danfoss"
  305      date: "2023-08-21"
  306      role: corroborating
  307    - url: "https://www.synacktiv.com/sites/default/files/2023-10/synacktiv-danfoss-sm800a-multiple-vulnerabilities.pdf"
  308      publisher: "Synacktiv"
  309      date: "2023-10-31"
  310      role: corroborating
  311    - url: "https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-328-03.json"
  312      publisher: "CISA"
  313      date: "2026-11-24"
  314      role: corroborating
  315  closed_sources: []
  316  evidence:
        … 51 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 317-492
  493  verification: multi-source
  494  sourcing_note: >-
  495    The October campaign rests on CERT-FR's alert and the French government's attribution of
  496    2026-11-09 (Revolutionary Guard as sponsor, Shahid Kaveh as executing unit, for 11 to 12 October
  497    only), while the second wave of 2026-11-02 and the German, Swiss and blood-service cases rest on
  498    victim statements and press, with no authority naming a vector. The six AK-SM 800A flaws trace to
  499    Midnight Blue's report alone, which CCB and BSI relay; its page prints only "November, 2026", so
  500    the 2026-11-11 date is BSI's.
  501  confidence: high
  502  references:
  503    - 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce
  504    - 2026-08-28/claroty-copeland-xweb-pro-refrigeration-unauth-root-rce
  505  deep_dive: false
  506  deep_dive_category: null
  507  org_triage: null
  508  classification:
  509    reliability: A
  510    credibility: 2
  511  watchlist_hit: false
  512  actions:
  513    - "Find every Danfoss AK-SM and AK-SC, Copeland xweb and Dixell xweb refrigeration controller, and any other refrigeration controller with a remote management interface because not every second-wave site's vendor is confirmed, in facilities you own or that a contractor manages for you and take its management interface off the internet now, restoring access only through a secure VPN or protected network (filtering to the contractor's source addresses is an emergency stop-gap, and CERT-FR asks you to check your insurance conditions before cutting the contractor's data uplink); an end-of-life unit that gets no fixes needs replacing, because a factory reset leaves it vulnerable and probably compromised again."
  514    - "On every such controller that was reachable from the internet, check the configuration (defrost ranges, alarm thresholds, notification recipients) against the intended one, verify the actual temperatures and test that alarms reach staff, and factory-reset any Danfoss unit that may have been taken over before restoring access only through a VPN or protected network, because no released AK-SM 800A firmware, 5.4.0 included, closes the pre-authentication flaws Midnight Blue reports and a working exploit for them exists."
  515  updates:
  516  … 2026-10-14T03:44:00Z update: CERT-FR revised its alert on 2026-10-13 to add Copeland xweb and Dixell xweb to the compromised controllers, says campaigns are probably still running, and says a factory reset alone is insufficient on an unpatched end-of-life unit. NCSC Switzerland published an advisory rating the activity actively exploited and naming the current AK-SM 800A on outdated firmware, and Danfoss says that is the case for the affected current units. Blick reports that Migros uses the same Danfoss systems in a limited number of Swiss stores and sees no sign they were targeted.
  522  … 2026-10-15T03:49:00Z improvement: Censys's exposure report of 2026-10-14 points to three published 2025 AK-SM 800A flaws that Danfoss patched more than a year earlier and gives their firmware boundaries (4.3.1 or later fixes all three; Danfoss has not confirmed the vector), and shows exposed French controllers falling about 71 percent in three days with patched and unpatched builds leaving at the same rate, which Censys reads as operators taking units offline rather than patching.
  528  … 2026-10-18T03:33:00Z update: CERT-FR's alert has a third version dated 2026-10-16 whose guidance differs for compromised and uncompromised units: the whole configuration, defrost ranges included, is to be checked, and a compromised Danfoss unit is to be restarted or otherwise factory-reset and reconfigured, with a caution to check insurance conditions before cutting the contractor's data uplink. The Dixell France operator guide that the alert links says any XWEB PRO on firmware 1.12.1 or earlier must be updated without delay, that XWEB units ship with a factory Admin account, and that remote access must go through an encrypted VPN; neither document names an entry vector.
  534  … 2026-10-19T04:06:00Z correction: The Dixell France guide that CERT-FR links was replaced on 2026-10-18 and now carries Copeland's own bulletin of 14 October 2026, which acknowledges the vulnerability on a discontinued, end-of-life generation of XWEB EVO controllers, says to remove every XWEB EVO from the public internet at once, gives a restore procedure and says to check product temperatures in the cabinets directly; the earlier statements about XWEB PRO firmware 1.12.1, a CISA advisory and a March 2024 bulletin are no longer on that page and are removed. Le Monde's report that the defrost operation was lengthened from one hour to eight so that alarms trigger late, and SecurityWeek's figure of about 700 supermarkets, the prosecutor's report of fires and the absence of a claim or ransom demand, are added, with Cybersecurity Dive's report that Copeland confirmed the flaw was found in discontinued controllers.
  540  … 2026-10-19T21:00:14Z correction internal: The Defender takeaway says, as CERT-FR does, that a factory reset removes the compromised instance's persistence, instead of 'the implant'.
  548  … 2026-10-25T03:37:30Z update: ANSSI's director general told the French Senate on 2026-10-21 that elementary flaws were exploited, starting with controllers directly on the internet, administered without particular protection, and weak passwords, not vulnerabilities researchers had published, so a firmware update alone does not close the exposure. Forescout, on 2026-10-22, counts 12,976 exposed service observations in 99 countries, 3,762 exposed Danfoss StoreView observations on AK-SM 800A units, 80 percent of the 4,697 StoreView observations, on firmware older than 4.3.1, and over 20 hacktivist-claimed refrigeration attacks since January 2026, and says the French access vector remains unconfirmed.
  560  … 2026-10-25T13:39:27Z correction internal: The 2026-10-25 section said Forescout's 20-plus claimed refrigeration attacks were mostly by Z-Pentest Alliance and NoName057(16); Forescout calls them the most active groups, and the sentence now says so.
  569  … 2026-11-02T03:47:57Z update: Reuters reports that the Pentagon treats late-August freezer failures at at least six US military commissaries as a suspected hack, with Cyber Command and Army investigators in touch with their French counterparts, and Nextgov adds that two people familiar with the matter say US officials suspect Iran-linked hackers; neither says how the intruders got in, and no official has attributed the activity on the record.
  579  … 2026-11-03T03:45:49Z update: The attacks returned on 2026-11-02 across Belgium, Luxembourg, the Netherlands, Sweden, Ireland and Estonia, and Finland per The Guardian: BleepingComputer counts more than 115 stores and says it is unclear whether the attacks were coordinated, Sabcobel says its sites were hit through the same vulnerability as in France, Euronews names Danfoss as the software supplier in both incidents while CyberInsider says the manufacturer and access method of the new wave remain unknown, and Coop Switzerland says attempts against it failed.
  590  … 2026-11-04T03:30:36Z update: The attacks reached Germany: heise reports an Edeka market in Reisbach whose cooling systems were heated to 50 degrees overnight into 2 November, WDR quotes a CAP supermarket manager saying the attack hit the firm that maintains the cooling plants remotely and reports that Rewe's head office confirmed an attack aimed at Danfoss; SentinelLABS says responsibility has not been publicly established; and Le Canard enchaîné reports that cold rooms of a contractor of the French blood service were programmed to 110 degrees overnight on 1 to 2 November, with no source tying that case to these controllers.
  602  … 2026-11-05T04:02:44Z update: The French blood service EFS confirmed that an incident at its refrigeration supplier on 2 November altered the temperature and defrost thresholds of cold rooms at three of its sites, caught by its own alarms with no loss of blood products, so the case no longer rests on Le Canard enchaîné alone; ENISA, the European Commission, Europol and the CSIRTs Network advised organisations on 2026-11-04 to take immediate action, CSIRT Italia issued cold-chain measures, and no source ties the blood-service case to the Danfoss, Copeland or Dixell controllers.
  613  … 2026-11-06T03:44:30Z update: SRF reported on 2026-11-05 the first publicly known cases of the refrigeration attacks in Switzerland, a butcher in Köniz whose freezer reached 50 to 70 degrees and three Volg stores with changed cooling parameters; BACS has received one reportable notification about an attack on commercial refrigeration, and CISA, FBI, HHS, USDA and DOT published a joint fact sheet on refrigeration and cold-chain controllers that names no vendor, CVE or actor. No source names the controller make or the access route in the Swiss cases.
  619  … 2026-11-07T03:53:29Z update: NCSC Switzerland updated its advisory on 2026-11-06 with the Swiss incidents, Copeland and Dixell XWEB and healthcare, a four-point checklist for refrigeration management systems across all relevant operations, supplier-managed equipment included, and the statement that the public information does not establish a common attack method or confirm exploitation of the Danfoss CVEs it lists. Ransom-ISAC published the event log of one internet-reachable Copeland XWEB Pro compromise (743 parameter writes in two administrator sessions, default credentials claimed without published evidence), and Unit 42 counts over 5,000 exposed devices across countries on 5 and 6 November and a falling count in France since October.
  632  … 2026-11-10T03:42:41Z update: France's foreign ministry and the C4 crisis cell attributed the 11 to 12 October refrigeration-controller campaign to Iran on 2026-11-09, naming the Revolutionary Guard unit Shahid Kaveh, and the Paris prosecutor requested arrest warrants against its leader and two deputies; the French documents cover that campaign only, and the later waves and the Swiss cases are not attributed in them.
  642  … 2026-11-11T03:52:45Z update: BACS published its own public warning on 2026-11-10: it says Switzerland is affected and that the controllers also run in butchers, restaurants, pharmacies, doctors' practices, laboratories, logistics, industry and farms, many of whose operators do not know their plants are reachable from the internet, and it repeats that security updates for the AK-SM 800A and 8xxA family exist and that newer firmware enforces HTTPS.
  652  … 2026-11-14T03:55:09Z update: Midnight Blue reported on 2026-11-11 six pre-authentication remote-code-execution flaws in all Danfoss AK-SM 800A firmware up to 5.3.2, with no CVE identifier, no fixed version and no known exploitation (BSI); CCB says updating, new passwords and Strict mode are insufficient and removing internet exposure comes first, and BSI will not rule out flaws in firmware 5.4.0 (heise).
  661  … 2026-11-15T14:57:28Z correction internal: The French foreign ministry quote's French original drops a stray word so it matches the page, one section no longer points to another by its timestamp, and two news sources that no sentence cites are removed.
  670  … 2026-11-21T04:39:53Z update: Danfoss published CVE ids for two controller flaws: CVE-2026-129713 (CVSS 9.3, unauthenticated stack overflow in AK-SM 8xxA firmware 5.4.0 and earlier, fix only in a coming 5.5.x) and CVE-2026-127057 (CVSS 9.9, documented default credentials on every legacy AK-SC 355 and AK-SM 800, no fix). BSI's version 1.1 warning reports exploitation attempts against two Copeland XWEB EVO flaws.
  679  … 2026-11-22T14:59:41Z improvement: The early report that ANSSI had found a flaw in the vendor's software comes from a person close to the French Prime Minister, quoted by AFP; the campaign reached at least six more European countries.
  686  … 2026-11-26T05:06:30Z update: CISA added two 2023 Danfoss AK-SM 800A flaws, CVE-2023-25914 (file read through the XML interface) and CVE-2023-25915 (command execution), and the 2025 authentication bypass CVE-2025-41450 to its Known Exploited Vulnerabilities catalogue on 2026-11-25 without naming a campaign; no source ties the listing to the refrigeration attacks. The 2023 flaws are fixed in software 3.3, and CISA's advisory for CVE-2026-129713 says no known public exploitation specifically targeting that vulnerability has been reported to it.
  696  … 2026-11-29T14:50:05Z update: Midnight Blue now places its six pre-authentication AK-SM 800A flaws in every version up to and including 5.4.0, lists them under CVE-2026-129713, which CISA credits to it, and says a working exploit has been developed; no released firmware closes them. A Reuters statement on the French attribution is attributed to Reuters, not the prosecutor.
  705    - at: "2026-12-06T14:57:44Z"
  706      run_id: 2026-12-06T1406Z-audit
  707      type: correction
  708      internal: true
  709      summary: >
  710        The sourcing note no longer says the Midnight Blue page's metadata carries 2026-11-07: the page
  711        prints only November 2026, and the 2026-11-11 date the entry uses is the one BSI gives. The sourcing
  712        note is also cut to two sentences on the entry's source base, dropping the per-source caveats it
  713        listed.
  714      fields: [sources, sourcing_note]
  715  migrated_from: null
  716  ---
  717  
  718  Coopérative U, Intermarché and E. Leclerc confirmed to AFP on 2026-10-12 a cyberattack on their refrigeration systems ([AFP, 2026-10-12](https://www.khaleejtimes.com/world/europe/french-supermarkets-refrigerator-shutdown-cyberattack)). CERT-FR knows of numerous compromises of Danfoss AK-SM and AK-SC controllers and of Copeland xweb and Dixell xweb ([CERT-FR, 2026-10-16](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/)); NCSC Switzerland rates the activity actively exploited ([NCSC Switzerland, 2026-10-13](https://security-hub.ncsc.admin.ch/#/posts/13054)). On 2026-11-09 France's foreign ministry attributed the 11 to 12 October campaign, and only that campaign, to the Iranian unit Shahid Kaveh ([French foreign ministry, 2026-11-09](https://www.diplomatie.gouv.fr/fr/presse-et-ressources/decouvrir-et-informer/actualites/declaration-d-attribution-a-l-iran-de-cyberattaques-visant-la-france)).
  719  
  720  Midnight Blue reports six pre-authentication remote-code-execution stack overflows in every Danfoss AK-SM 800A firmware up to and including 5.4.0 ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)). Danfoss assigned CVE-2026-129713 (CVSS 9.3) to an unauthenticated stack overflow in AK-SM 8xxA firmware 5.4.0 and earlier, fixed only in a coming 5.5.x, without saying if it is one of the six ([Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/)). CCB says the research also finds a flaw in session control, so Strict mode does not remove the risk ([CCB, 2026-11-12](https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action)). BSI reports exploitation attempts against two Copeland XWEB EVO flaws (translated from German) ([BSI, 2026-11-17](https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-306525-1032.pdf?__blob=publicationFile&v=2)).
  721  
  722  On 2026-11-02 refrigeration failures reached retailers in at least six more countries ([BleepingComputer, 2026-11-02](https://www.bleepingcomputer.com/news/security/hackers-disrupt-refrigeration-systems-at-european-supermarkets/)) and the first German cases followed ([heise, 2026-11-03](https://www.heise.de/news/Cyberangriffe-auf-Kuehlschraenke-Erste-deutsche-Faelle-in-Bayern-und-NRW-11508922.html)); SRF reported on 2026-11-05 the first publicly known Swiss cases, at a butcher in Köniz and three Volg stores ([SRF, 2026-11-05](https://www.srf.ch/news/schweiz/kuehlanlage-manipuliert-berner-metzgerei-opfer-von-hackerangriff-auch-volg-betroffen)).
  723  
  724  **Exposure:** a Danfoss AK-SM or AK-SC refrigeration controller, or a Copeland or Dixell xweb unit, whose management interface is reachable from the internet, legacy units above all, since Danfoss told AFP that most affected units no longer receive updates ([AFP, 2026-10-12](https://www.khaleejtimes.com/world/europe/french-supermarkets-refrigerator-shutdown-cyberattack)); the six new flaws are reported for the AK-SM 800A ([CCB, 2026-11-12](https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action)). BACS says Switzerland is affected too and that the controllers also run in butchers, restaurants, pharmacies, doctors' practices, laboratories and farms, many of whose operators do not know they are reachable from the internet (translated from German) ([BACS, 2026-11-10](https://www.bacs.admin.ch/de/warnung-kuehlanlagen-de)).
  725  
  726  **Detection:** on the controller, defrost, setpoint and account changes outside a maintenance window, and defrost duration, which Le Monde reports the attackers lengthened from one hour to eight (translated from French) ([Le Monde, 2026-10-12](https://www.lemonde.fr/economie/article/2026/10/12/journee-noire-dans-les-supermarches-francais-apres-une-cyberattaque-massive_6792763_3234.html)); in firewall, provider VPN or ISP logs, inbound connections to the management interface from addresses other than the contractor's. Midnight Blue says an attacker with code execution could hide the activity from any system logs ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)), and CSIRT Italia says to check actual temperatures and alarms with instruments independent of the supervision platform ([CSIRT Italia, 2026-11-04](https://www.acn.gov.it/portale/w/misure-urgenti-di-verifica-e-mitigazione-per-operatori-della-distribuzione-alimentare-e-della-filiera-del-freddo)).
  727  
  728  **Triage:** a defrost cycle is normal; BFMTV reports that installations can be programmed for two hours of defrost per 24 hours, whereas the reported attack is a continuous forced defrost at a 50-degree setpoint (translated from French) ([BFMTV, 2026-10-12](https://www.bfmtv.com/economie/consommation/la-temperature-est-montee-jusqu-a-50-degres-une-cyberattaque-contre-les-systemes-frigorifiques-provoque-la-destruction-de-produits-frais-dans-des-centaines-d-intermarche-et-de-super-u_AN-202610120327.html)).
  729  
  730  **Defender takeaway:** take any Danfoss AK-SM or AK-SC, Copeland xweb or Dixell xweb management interface off the internet and restore access only through a secure VPN or protected network, as CERT-FR advises ([CERT-FR, 2026-10-13](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/)). For the AK-SM 800A, patching and Strict mode do not close the exposure: CCB calls updating, new passwords and Strict mode insufficient on their own ([CCB, 2026-11-12](https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action)), while BSI asks operators to take internet-reachable devices offline and, on suspicion of compromise, to change all credentials (translated from German) ([BSI, 2026-11-17](https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-306525-1032.pdf?__blob=publicationFile&v=2)). The legacy AK-SM 800 and AK-SC 355 have no fix and accept documented default credentials (CVE-2026-127057); Danfoss says to move to the AK-SM 800A ([NCSC Switzerland, 2026-10-13](https://security-hub.ncsc.admin.ch/#/posts/13054); [Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/)).
  731  
  732  ## Update — 2026-10-14T03:44:00Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 289 words, lines 732-735
  736  ## Improvement — 2026-10-15T03:49:00Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 209 words, lines 736-739
  740  ## Update — 2026-10-18T03:33:00Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 343 words, lines 740-745
  746  ## Correction — 2026-10-19T04:06:00Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 318 words, lines 746-751
  752  ## Update — 2026-10-25T03:37:30Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 386 words, lines 752-757
  758  ## Update — 2026-11-02T03:47:57Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 236 words, lines 758-763
  764  ## Update — 2026-11-03T03:45:49Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 220 words, lines 764-767
  768  ## Update — 2026-11-04T03:30:36Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 263 words, lines 768-771
  772  ## Update — 2026-11-05T04:02:44Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 441 words, lines 772-779
  780  ## Update — 2026-11-06T03:44:30Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 359 words, lines 780-785
  786  ## Update — 2026-11-07T03:53:29Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 402 words, lines 786-793
  794  ## Update — 2026-11-10T03:42:41Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 421 words, lines 794-801
  802  ## Update — 2026-11-11T03:52:45Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 260 words, lines 802-807
  808  ## Update — 2026-11-14T03:55:09Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 317 words, lines 808-813
  814  ## Update — 2026-11-21T04:39:53Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 187 words, lines 814-817
  818  ## Improvement — 2026-11-22T14:59:41Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 47 words, lines 818-821
  822  ## Update — 2026-11-26T05:06:30Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 211 words, lines 822-827
  828  ## Update — 2026-11-29T14:50:05Z
  829  
  830  Midnight Blue has revised its report: it now lists the six pre-authentication flaws under CVE-2026-129713 (CVSS 9.8) and gives the affected range as all versions up to and including 5.4.0, saying that version 5.4.0, released after its first publication, still contains them, and that a working proof-of-concept exploit has since been developed ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)). CISA's advisory ICSA-26-328-03 credits Carlo Meijer of Midnight Blue with reporting CVE-2026-129713 ([CISA, 2026-11-24](https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-328-03.json)), while Danfoss's own advisory does not tie the CVE to the six ([Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/)). The two disagree on privilege: Midnight Blue says the exploited application runs as root, Danfoss speaks of hypothetical code execution with web-server privileges. No released firmware closes the flaws, so taking the management interface off the internet remains the protection. On the French attribution, the statement that the determination's basis could not be established is Reuters' own, not the Paris prosecutor's ([Reuters via NBC News, 2026-11-09](https://www.nbcnews.com/world/france/france-supermarket-cyberattacks-iran-revolutionary-guard-corps-accused-rcna608354)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -260 +260 @@ sources:
    publisher: "Midnight [-Blue"-]{+Blue (page prints November 2026; day per BSI)"+}
@@ -494,7 +494,7 @@ verification: multi-source
sourcing_note: [->-]
[-  CERT-FR's alert is the national authority's own statement, in its revision of 2026-10-16 (its page does not show which sentences changed), while NCSC Switzerland adds the exploitation rating and relays an older CERT-FR remediation sequence, and the retailers' confirmations, Danfoss's statement and the Paris prosecutor's investigation come through AFP. The forced 50-degree defrost and the "older than version 4" scope are BFMTV's reporting alone, store counts differ between AFP, BFMTV and Infosecurity, and ANSSI's account of the cause is its director general's testimony as Public Sénat and Le Monde Informatique report it, with no transcript read, while Forescout says the access vector, exploited vulnerabilities and actors remain unconfirmed and Censys points to three patched 2025 AK-SM 800A flaws and says Danfoss has not confirmed the vector.-]{+>-+}
  The[-Dixell France PDF opens with Copeland's bulletin dated 14-] October [-2026, and the file at that address was replaced on 2026-10-18. The second wave of 2026-11-02 rests on company statements and press: the claim that the attacker used the same vulnerability as in France is Sabcobel's as BleepingComputer reports it, and CyberInsider states that the manufacturer, controller models and initial access method of the new wave are unknown. The German cases rest on heise and WDR reporting, with the cause unconfirmed by the police, the maintenance-firm account the operator's own and heise adding that the BSI knows of cases at individual supermarkets; SentinelLABS' assessment is its own reading of public reporting; and the blood-service case rests on EFS's own press release and Coolworld's statement, relayed by franceinfo, BleepingComputer, heise and SRF: neither EFS nor Coolworld names the other, that link is the outlets', and Coolworld's statement does not say attackers exploited the component. ENISA's joint statement names no product, actor or count.-]
[-  The Swiss cases of 2026-11-05 rest on SRF's reporting, the owner's and Volg's own statements as SRF and Keystone-SDA relay them, and BACS's reply to Keystone-SDA; no authority finding, controller make or access route is stated, and the joint CISA, FBI, HHS, USDA and DOT fact sheet names no vendor, victim or actor.-]
[-  The Ransom-ISAC log is a supplied event log of unstated origin; its statement that the controller was still on default credentials-]{+campaign+} rests on [-evidence it does not publish, and it says the log cannot show how the attackers got in. Unit 42's exposure counts are one vendor's scan counts-]{+CERT-FR's alert+} and[-do not show vulnerable versions.-]
[-  The attribution of 2026-11-09 is-] the French government's [-own: the foreign ministry states it, and CERT-FR's report for the C4 crisis cell words it as a bundle-]{+attribution+} of
  [-indicators naming the Revolutionary-]{+2026-11-09 (Revolutionary+} Guard as [-sponsor and-]{+sponsor,+} Shahid Kaveh as executing unit, for[-the campaign of-] 11 to 12 October
  [-only; Reuters, as relayed by NBC News, says it could not establish how the French reached-]{+only), while+} the [-determination, and Iran routinely denies such operations. Sekoia's honeypot observations are its own telemetry,-]{+second wave of 2026-11-02+} and[-its view that-] the [-October-]{+German, Swiss+} and [-November waves may share an actor is a hypothesis, not-]{+blood-service cases rest on+}
{+  victim statements and press, with no authority naming+} a [-finding of the French documents.-]{+vector.+} The six AK-SM 800A flaws[-of 2026-11-11-] trace to[-one origin,-]
  Midnight Blue's [-report,-]{+report alone,+} which CCB and BSI [-relay without stating a test of their own; the report's page metadata carries 2026-11-07 while BSI gives 2026-11-11 as-]{+relay;+} its[-publication date, and heise alone reports BSI's statement on firmware 5.4.0, which the BSI notice does not mention. Danfoss's advisories-] page [-and its software readme, as read on 2026-11-14, name none of-]{+prints only "November, 2026", so+}
  the [-six.-]{+2026-11-11 date is BSI's.+}
@@ -704,0 +705,10 @@ updates:
  {+- at: "2026-12-06T14:57:44Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: correction+}
{+    internal: true+}
{+    summary: >+}
{+      The sourcing note no longer says the Midnight Blue page's metadata carries 2026-11-07: the page+}
{+      prints only November 2026, and the 2026-11-11 date the entry uses is the one BSI gives. The sourcing+}
{+      note is also cut to two sentences on the entry's source base, dropping the per-source caveats it+}
{+      listed.+}
{+    fields: [sources, sourcing_note]+}

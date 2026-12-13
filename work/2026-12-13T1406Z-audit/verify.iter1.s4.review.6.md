# review entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 64/67, evidence 51/52, updates 23/24, sections 17/20 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Danfoss AK-SM/AK-SC, Copeland xweb and Dixell xweb refrigeration controllers compromised in France and Switzerland; six pre-auth flaws in AK-SM 800A firmware"
    5  headline: "Danfoss AK-SM 800A: six unpatched pre-auth RCE flaws, Strict mode does not remove them; France blames IRGC"
    6  summary: >
    7    Coopérative U, Intermarché and E. Leclerc confirmed a cyberattack on their refrigeration systems overnight on 11 to 12 October 2026, a remotely forced defrost at hundreds of French stores, and on 2026-11-09 France's foreign ministry attributed that campaign, and only that campaign, to the Iranian unit Shahid Kaveh. More followed: more than 115 stores in at least six more countries and the first German shops on 2026-11-02, altered cold-room settings at three sites of the French blood service through a supplier, and, per SRF on 2026-11-05, a Köniz butcher and three Volg stores in Switzerland. CERT-FR reports numerous compromises of Danfoss AK-SM and AK-SC controllers and of Copeland xweb and Dixell xweb, and NCSC Switzerland rates the activity actively exploited. On 2026-11-11 Midnight Blue reported six pre-authentication remote-code-execution flaws in Danfoss AK-SM 800A firmware; it now says they remain in every version up to and including 5.4.0, lists them under CVE-2026-129713 and says a working proof-of-concept exploit has been developed for the one in the session-control component behind Strict mode, while Danfoss published that CVE on 2026-11-20 (CVSS 9.3, an unauthenticated stack overflow in AK-SM 8xxA firmware 5.4.0 and earlier, fix only in an announced 5.5.x) and CVE-2026-127057 (CVSS 9.9, default credentials on every legacy AK-SC 355 and AK-SM 800, no fix), which Danfoss revised on 2026-11-30 to say it is aware of reports of active exploitation in the wild; CCB says updating, new passwords and Strict mode are insufficient, so removing internet exposure comes first, and BACS's statement of 2026-11-10 that updates fix the known flaws predates the report and does not cover the six. CISA added three older AK-SM 800A flaws (CVE-2023-25914, CVE-2023-25915 and CVE-2025-41450) to its exploited-vulnerabilities catalogue on 2026-11-25 without tying them to this campaign.
    8  discovered_at: "2026-10-13T03:41:00Z"
    9  updated_at: "2026-12-13T15:06:49Z"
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
   36      status: [exploited, no-patch, mitigation-only]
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
        … 64 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 67-322
  323    - url: "https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01/"
  324      publisher: "Danfoss (DSA-2025-03-01)"
  325      date: "2025-03-24"
  326      role: corroborating
  327    - url: "https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/"
  328      publisher: "Danfoss (DSA-2026-12-02, update of 2026-11-30)"
  329      date: "2026-11-30"
  330      role: corroborating
  331    - url: "https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/"
  332      publisher: "CERT-FR (alert CERTFR-2026-ALE-012, closing version)"
  333      date: "2026-12-01"
  334      role: corroborating
  335  closed_sources: []
  336  evidence:
        … 51 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 337-512
  513    - quote: "Danfoss is aware of reports indicating that this vulnerability has been actively exploited in the wild."
  514      publisher: "Danfoss (DSA-2026-12-02, update of 2026-11-30)"
  515      source_url: "https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/"
  516  verification: multi-source
  517  sourcing_note: >-
  518    The October campaign rests on CERT-FR's alert and the French government's attribution
  519    (Revolutionary Guard as sponsor, Shahid Kaveh as executing unit, for 11 to 12 October
  520    only), while the second wave of 2026-11-02 and the German and blood-service cases rest on
  521    victim statements and press, and BACS reports the Swiss cases and describes the attackers' approach in most cases as
  522    unsophisticated. The six AK-SM 800A flaws trace to
  523    Midnight Blue's report alone, which CCB and BSI relay; its page prints only "November, 2026", so
  524    the 2026-11-11 date is BSI's.
  525  confidence: high
  526  references:
  527    - 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce
  528    - 2026-08-28/claroty-copeland-xweb-pro-refrigeration-unauth-root-rce
  529  deep_dive: false
  530  deep_dive_category: null
  531  org_triage: null
  532  classification:
  533    reliability: A
  534    credibility: 2
  535  watchlist_hit: false
  536  actions:
  537    - "Find every Danfoss AK-SM and AK-SC, Copeland xweb and Dixell xweb refrigeration controller, and any other refrigeration controller with a remote management interface because not every second-wave site's vendor is confirmed, in facilities you own or that a contractor manages for you and take its management interface off the internet now, restoring access only through a secure VPN or protected network (filtering to the contractor's source addresses is an emergency stop-gap, and CERT-FR asks you to check your insurance conditions before cutting the contractor's data uplink); an end-of-life unit that gets no fixes needs replacing, because a factory reset leaves it vulnerable and probably compromised again."
  538    - "On every such controller that was reachable from the internet, check the configuration (defrost ranges, alarm thresholds, notification recipients) against the intended one, verify the actual temperatures and test that alarms reach staff, and factory-reset any Danfoss unit that may have been taken over before restoring access only through a VPN or protected network, because no released AK-SM 800A firmware, 5.4.0 included, closes the pre-authentication flaws Midnight Blue reports, and a working exploit exists for at least one of them, the flaw in the session-control component behind Strict mode."
  539  updates:
  540  … 2026-10-14T03:44:00Z update: CERT-FR revised its alert on 2026-10-13 to add Copeland xweb and Dixell xweb to the compromised controllers, says campaigns are probably still running, and says a factory reset alone is insufficient on an unpatched end-of-life unit. NCSC Switzerland published an advisory rating the activity actively exploited and naming the current AK-SM 800A on outdated firmware, and Danfoss says that is the case for the affected current units. Blick reports that Migros uses the same Danfoss systems in a limited number of Swiss stores and sees no sign they were targeted.
  546  … 2026-10-15T03:49:00Z improvement: Censys's exposure report of 2026-10-14 points to three published 2025 AK-SM 800A flaws that Danfoss patched more than a year earlier and gives their firmware boundaries (4.3.1 or later fixes all three; Danfoss has not confirmed the vector), and shows exposed French controllers falling about 71 percent in three days with patched and unpatched builds leaving at the same rate, which Censys reads as operators taking units offline rather than patching.
  552  … 2026-10-18T03:33:00Z update: CERT-FR's alert has a third version dated 2026-10-16 whose guidance differs for compromised and uncompromised units: the whole configuration, defrost ranges included, is to be checked, and a compromised Danfoss unit is to be restarted or otherwise factory-reset and reconfigured, with a caution to check insurance conditions before cutting the contractor's data uplink. The Dixell France operator guide that the alert links says any XWEB PRO on firmware 1.12.1 or earlier must be updated without delay, that XWEB units ship with a factory Admin account, and that remote access must go through an encrypted VPN; neither document names an entry vector.
  558  … 2026-10-19T04:06:00Z correction: The Dixell France guide that CERT-FR links was replaced on 2026-10-18 and now carries Copeland's own bulletin of 14 October 2026, which acknowledges the vulnerability on a discontinued, end-of-life generation of XWEB EVO controllers, says to remove every XWEB EVO from the public internet at once, gives a restore procedure and says to check product temperatures in the cabinets directly; the earlier statements about XWEB PRO firmware 1.12.1, a CISA advisory and a March 2024 bulletin are no longer on that page and are removed. Le Monde's report that the defrost operation was lengthened from one hour to eight so that alarms trigger late, and SecurityWeek's figure of about 700 supermarkets, the prosecutor's report of fires and the absence of a claim or ransom demand, are added, with Cybersecurity Dive's report that Copeland confirmed the flaw was found in discontinued controllers.
  564  … 2026-10-19T21:00:14Z correction internal: The Defender takeaway says, as CERT-FR does, that a factory reset removes the compromised instance's persistence, instead of 'the implant'.
  572  … 2026-10-25T03:37:30Z update: ANSSI's director general told the French Senate on 2026-10-21 that elementary flaws were exploited, starting with controllers directly on the internet, administered without particular protection, and weak passwords, not vulnerabilities researchers had published, so a firmware update alone does not close the exposure. Forescout, on 2026-10-22, counts 12,976 exposed service observations in 99 countries, 3,762 exposed Danfoss StoreView observations on AK-SM 800A units, 80 percent of the 4,697 StoreView observations, on firmware older than 4.3.1, and over 20 hacktivist-claimed refrigeration attacks since January 2026, and says the French access vector remains unconfirmed.
  584  … 2026-10-25T13:39:27Z correction internal: The 2026-10-25 section said Forescout's 20-plus claimed refrigeration attacks were mostly by Z-Pentest Alliance and NoName057(16); Forescout calls them the most active groups, and the sentence now says so.
  593  … 2026-11-02T03:47:57Z update: Reuters reports that the Pentagon treats late-August freezer failures at at least six US military commissaries as a suspected hack, with Cyber Command and Army investigators in touch with their French counterparts, and Nextgov adds that two people familiar with the matter say US officials suspect Iran-linked hackers; neither says how the intruders got in, and no official has attributed the activity on the record.
  603  … 2026-11-03T03:45:49Z update: The attacks returned on 2026-11-02 across Belgium, Luxembourg, the Netherlands, Sweden, Ireland and Estonia, and Finland per The Guardian: BleepingComputer counts more than 115 stores and says it is unclear whether the attacks were coordinated, Sabcobel says its sites were hit through the same vulnerability as in France, Euronews names Danfoss as the software supplier in both incidents while CyberInsider says the manufacturer and access method of the new wave remain unknown, and Coop Switzerland says attempts against it failed.
  614  … 2026-11-04T03:30:36Z update: The attacks reached Germany: heise reports an Edeka market in Reisbach whose cooling systems were heated to 50 degrees overnight into 2 November, WDR quotes a CAP supermarket manager saying the attack hit the firm that maintains the cooling plants remotely and reports that Rewe's head office confirmed an attack aimed at Danfoss; SentinelLABS says responsibility has not been publicly established; and Le Canard enchaîné reports that cold rooms of a contractor of the French blood service were programmed to 110 degrees overnight on 1 to 2 November, with no source tying that case to these controllers.
  626  … 2026-11-05T04:02:44Z update: The French blood service EFS confirmed that an incident at its refrigeration supplier on 2 November altered the temperature and defrost thresholds of cold rooms at three of its sites, caught by its own alarms with no loss of blood products, so the case no longer rests on Le Canard enchaîné alone; ENISA, the European Commission, Europol and the CSIRTs Network advised organisations on 2026-11-04 to take immediate action, CSIRT Italia issued cold-chain measures, and no source ties the blood-service case to the Danfoss, Copeland or Dixell controllers.
  637  … 2026-11-06T03:44:30Z update: SRF reported on 2026-11-05 the first publicly known cases of the refrigeration attacks in Switzerland, a butcher in Köniz whose freezer reached 50 to 70 degrees and three Volg stores with changed cooling parameters; BACS has received one reportable notification about an attack on commercial refrigeration, and CISA, FBI, HHS, USDA and DOT published a joint fact sheet on refrigeration and cold-chain controllers that names no vendor, CVE or actor. No source names the controller make or the access route in the Swiss cases.
  643  … 2026-11-07T03:53:29Z update: NCSC Switzerland updated its advisory on 2026-11-06 with the Swiss incidents, Copeland and Dixell XWEB and healthcare, a four-point checklist for refrigeration management systems across all relevant operations, supplier-managed equipment included, and the statement that the public information does not establish a common attack method or confirm exploitation of the Danfoss CVEs it lists. Ransom-ISAC published the event log of one internet-reachable Copeland XWEB Pro compromise (743 parameter writes in two administrator sessions, default credentials claimed without published evidence), and Unit 42 counts over 5,000 exposed devices across countries on 5 and 6 November and a falling count in France since October.
  656  … 2026-11-10T03:42:41Z update: France's foreign ministry and the C4 crisis cell attributed the 11 to 12 October refrigeration-controller campaign to Iran on 2026-11-09, naming the Revolutionary Guard unit Shahid Kaveh, and the Paris prosecutor requested arrest warrants against its leader and two deputies; the French documents cover that campaign only, and the later waves and the Swiss cases are not attributed in them.
  666  … 2026-11-11T03:52:45Z update: BACS published its own public warning on 2026-11-10: it says Switzerland is affected and that the controllers also run in butchers, restaurants, pharmacies, doctors' practices, laboratories, logistics, industry and farms, many of whose operators do not know their plants are reachable from the internet, and it repeats that security updates for the AK-SM 800A and 8xxA family exist and that newer firmware enforces HTTPS.
  676  … 2026-11-14T03:55:09Z update: Midnight Blue reported on 2026-11-11 six pre-authentication remote-code-execution flaws in all Danfoss AK-SM 800A firmware up to 5.3.2, with no CVE identifier, no fixed version and no known exploitation (BSI); CCB says updating, new passwords and Strict mode are insufficient and removing internet exposure comes first, and BSI will not rule out flaws in firmware 5.4.0 (heise).
  685  … 2026-11-15T14:57:28Z correction internal: The French foreign ministry quote's French original drops a stray word so it matches the page, one section no longer points to another by its timestamp, and two news sources that no sentence cites are removed.
  694  … 2026-11-21T04:39:53Z update: Danfoss published CVE ids for two controller flaws: CVE-2026-129713 (CVSS 9.3, unauthenticated stack overflow in AK-SM 8xxA firmware 5.4.0 and earlier, fix only in a coming 5.5.x) and CVE-2026-127057 (CVSS 9.9, documented default credentials on every legacy AK-SC 355 and AK-SM 800, no fix). BSI's version 1.1 warning reports exploitation attempts against two Copeland XWEB EVO flaws.
  703  … 2026-11-22T14:59:41Z improvement: The early report that ANSSI had found a flaw in the vendor's software comes from a person close to the French Prime Minister, quoted by AFP; the campaign reached at least six more European countries.
  710  … 2026-11-26T05:06:30Z update: CISA added two 2023 Danfoss AK-SM 800A flaws, CVE-2023-25914 (file read through the XML interface) and CVE-2023-25915 (command execution), and the 2025 authentication bypass CVE-2025-41450 to its Known Exploited Vulnerabilities catalogue on 2026-11-25 without naming a campaign; no source ties the listing to the refrigeration attacks. The 2023 flaws are fixed in software 3.3, and CISA's advisory for CVE-2026-129713 says no known public exploitation specifically targeting that vulnerability has been reported to it.
  720  … 2026-11-29T14:50:05Z update: Midnight Blue now places its six pre-authentication AK-SM 800A flaws in every version up to and including 5.4.0, lists them under CVE-2026-129713, which CISA credits to it, and says a working exploit has been developed; no released firmware closes them. A Reuters statement on the French attribution is attributed to Reuters, not the prosecutor.
  729  … 2026-12-06T14:57:44Z correction internal: The sourcing note no longer says the Midnight Blue page's metadata carries 2026-11-07: the page prints only November 2026, and the 2026-11-11 date the entry uses is the one BSI gives. The sourcing note is also cut to two sentences on the entry's source base, dropping the per-source caveats it listed.
  739  … 2026-12-11T04:45:10Z update: BACS's report of 2026-12-10 puts the Swiss impact of the second wave at one company briefly closed and about half a dozen supermarkets with attempts or early-caught manipulations, with two reports to BACS in November. BACS assesses it as cybersabotage without ransom demand or sensitive-data theft and reports that the attackers' approach was in most cases described as unsophisticated, through default credentials or missing basic precautions, with newly found authentication-bypass flaws a second possible route.
  750    - at: "2026-12-13T15:06:49Z"
  751      run_id: 2026-12-13T1406Z-audit
  752      type: update
  753      summary: >
  754        Danfoss revised DSA-2026-12-02 on 2026-11-30 to say it is aware of reports that CVE-2026-127057, the
  755        default passwords on legacy AK-SC 355 and AK-SM 800 units, has been actively exploited in the wild,
  756        and CERT-FR closed its alert on 2026-12-01 while stressing that only the update protects. Midnight
  757        Blue's working exploit is for the session-control flaw behind Strict mode.
  758      fields: [actions, body, cves, evidence, sources, summary, title]
  759  migrated_from: null
  760  ---
  761  
  762  Coopérative U, Intermarché and E. Leclerc confirmed to AFP on 2026-10-12 a cyberattack on their refrigeration systems ([AFP, 2026-10-12](https://www.khaleejtimes.com/world/europe/french-supermarkets-refrigerator-shutdown-cyberattack)). CERT-FR knows of numerous compromises of Danfoss AK-SM and AK-SC controllers and of Copeland xweb and Dixell xweb ([CERT-FR, 2026-10-16](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/)); NCSC Switzerland rates the activity actively exploited ([NCSC Switzerland, 2026-10-13](https://security-hub.ncsc.admin.ch/#/posts/13054)). On 2026-11-09 France's foreign ministry attributed the 11 to 12 October campaign, and only that campaign, to the Iranian unit Shahid Kaveh ([French foreign ministry, 2026-11-09](https://www.diplomatie.gouv.fr/fr/presse-et-ressources/decouvrir-et-informer/actualites/declaration-d-attribution-a-l-iran-de-cyberattaques-visant-la-france)).
  763  
  764  Midnight Blue reports six pre-authentication remote-code-execution stack overflows in every Danfoss AK-SM 800A firmware up to and including 5.4.0 ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)). Danfoss assigned CVE-2026-129713 (CVSS 9.3) to an unauthenticated stack overflow in AK-SM 8xxA firmware 5.4.0 and earlier, fixed only in a coming 5.5.x, without saying if it is one of the six ([Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/)). CCB says the research also finds a flaw in session control, so Strict mode does not remove the risk ([CCB, 2026-11-12](https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action)). BSI reports exploitation attempts against two Copeland XWEB EVO flaws (translated from German) ([BSI, 2026-11-17](https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-306525-1032.pdf?__blob=publicationFile&v=2)).
  765  
  766  On 2026-11-02 refrigeration failures reached retailers in at least six more countries ([BleepingComputer, 2026-11-02](https://www.bleepingcomputer.com/news/security/hackers-disrupt-refrigeration-systems-at-european-supermarkets/)) and the first German cases followed ([heise, 2026-11-03](https://www.heise.de/news/Cyberangriffe-auf-Kuehlschraenke-Erste-deutsche-Faelle-in-Bayern-und-NRW-11508922.html)); SRF reported on 2026-11-05 the first publicly known Swiss cases, at a butcher in Köniz and three Volg stores ([SRF, 2026-11-05](https://www.srf.ch/news/schweiz/kuehlanlage-manipuliert-berner-metzgerei-opfer-von-hackerangriff-auch-volg-betroffen)).
  767  
  768  **Exposure:** a Danfoss AK-SM or AK-SC refrigeration controller, or a Copeland or Dixell xweb unit, whose management interface is reachable from the internet, legacy units above all, since Danfoss told AFP that most affected units no longer receive updates ([AFP, 2026-10-12](https://www.khaleejtimes.com/world/europe/french-supermarkets-refrigerator-shutdown-cyberattack)); the six new flaws are reported for the AK-SM 800A ([CCB, 2026-11-12](https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action)). BACS says Switzerland is affected too and that the controllers also run in butchers, restaurants, pharmacies, doctors' practices, laboratories and farms, many of whose operators do not know they are reachable from the internet (translated from German) ([BACS, 2026-11-10](https://www.bacs.admin.ch/de/warnung-kuehlanlagen-de)).
  769  
  770  **Detection:** on the controller, defrost, setpoint and account changes outside a maintenance window, and defrost duration, which Le Monde reports the attackers lengthened from one hour to eight (translated from French) ([Le Monde, 2026-10-12](https://www.lemonde.fr/economie/article/2026/10/12/journee-noire-dans-les-supermarches-francais-apres-une-cyberattaque-massive_6792763_3234.html)); in firewall, provider VPN or ISP logs, inbound connections to the management interface from addresses other than the contractor's. Midnight Blue says an attacker with code execution could hide the activity from any system logs ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)), and CSIRT Italia says to check actual temperatures and alarms with instruments independent of the supervision platform ([CSIRT Italia, 2026-11-04](https://www.acn.gov.it/portale/w/misure-urgenti-di-verifica-e-mitigazione-per-operatori-della-distribuzione-alimentare-e-della-filiera-del-freddo)).
  771  
  772  **Triage:** a defrost cycle is normal; BFMTV reports that installations can be programmed for two hours of defrost per 24 hours, whereas the reported attack is a continuous forced defrost at a 50-degree setpoint (translated from French) ([BFMTV, 2026-10-12](https://www.bfmtv.com/economie/consommation/la-temperature-est-montee-jusqu-a-50-degres-une-cyberattaque-contre-les-systemes-frigorifiques-provoque-la-destruction-de-produits-frais-dans-des-centaines-d-intermarche-et-de-super-u_AN-202610120327.html)).
  773  
  774  **Defender takeaway:** take any Danfoss AK-SM or AK-SC, Copeland xweb or Dixell xweb management interface off the internet and restore access only through a secure VPN or protected network, as CERT-FR advises ([CERT-FR, 2026-10-13](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/)). For the AK-SM 800A, patching and Strict mode do not close the exposure: CCB calls updating, new passwords and Strict mode insufficient on their own ([CCB, 2026-11-12](https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action)), while BSI asks operators to take internet-reachable devices offline and, on suspicion of compromise, to change all credentials (translated from German) ([BSI, 2026-11-17](https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-306525-1032.pdf?__blob=publicationFile&v=2)). The legacy AK-SM 800 and AK-SC 355 have no fix and accept documented default credentials (CVE-2026-127057); Danfoss says to move to the AK-SM 800A ([NCSC Switzerland, 2026-10-13](https://security-hub.ncsc.admin.ch/#/posts/13054); [Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/)).
  775  
  776  ## Update — 2026-10-14T03:44:00Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 289 words, lines 776-779
  780  ## Improvement — 2026-10-15T03:49:00Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 209 words, lines 780-783
  784  ## Update — 2026-10-18T03:33:00Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 343 words, lines 784-789
  790  ## Correction — 2026-10-19T04:06:00Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 318 words, lines 790-795
  796  ## Update — 2026-10-25T03:37:30Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 386 words, lines 796-801
  802  ## Update — 2026-11-02T03:47:57Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 236 words, lines 802-807
  808  ## Update — 2026-11-03T03:45:49Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 220 words, lines 808-811
  812  ## Update — 2026-11-04T03:30:36Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 263 words, lines 812-815
  816  ## Update — 2026-11-05T04:02:44Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 441 words, lines 816-823
  824  ## Update — 2026-11-06T03:44:30Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 359 words, lines 824-829
  830  ## Update — 2026-11-07T03:53:29Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 402 words, lines 830-837
  838  ## Update — 2026-11-10T03:42:41Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 421 words, lines 838-845
  846  ## Update — 2026-11-11T03:52:45Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 260 words, lines 846-851
  852  ## Update — 2026-11-14T03:55:09Z
  853  
  854  Midnight Blue published on 2026-11-11 a report on six pre-authentication remote-code-execution flaws in the Danfoss AK-SM 800A, which it says it found within an hour of manual investigation and which affect all versions up to and including 5.3.2 ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)). It says the exploited application runs as root, that the controller does not use the processor's secure-boot features, which makes malicious firmware that survives a factory reset or bricks a device feasible, and that the strict session-control mechanism also has at least one trivial pre-authentication memory-corruption flaw; it recommends against spending scarce effort on patching and in favour of reducing exposure ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)). At that date no CVE identifiers existed yet and technical details were withheld during coordinated disclosure with Danfoss ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)).
  855  
  856  BSI's first notice of 2026-11-13 (version 1.0, since revised), criticality 3 (Orange), listed no fixed version, said nothing was known about active exploitation and warned that the report may give attackers enough hints; its worst case is a remote attacker loading malicious firmware that leaves the devices unusable until they are replaced or restored by hand (translated from German) ([BSI, 2026-11-13](https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-306525-1032.pdf?__blob=publicationFile&v=2)). CCB's advisory of 2026-11-12 relays the research, says no patches were available and that removing direct public internet exposure must not wait for them, and says Strict mode does not eliminate the risk because the research identifies a flaw in the session-control mechanism itself ([CCB, 2026-11-12](https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action)). heise reports that BSI told it that it does not want to rule out vulnerabilities in firmware 5.4.0 either ([heise, 2026-11-13](https://www.heise.de/news/Supermarkt-Angriffe-Danfoss-Kuehlsteuerungen-blieben-trotz-Updates-angreifbar-11524376.html)). Danfoss's advisories page lists no advisory on the six as of 2026-11-14 ([Danfoss, read 2026-11-14](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/)), and the readme for software release 5.4.0 says an update from 4.x leaves the security settings unchanged and names no vulnerability ([Danfoss, read 2026-11-14](https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/license-agreement/)). BACS's statement of 2026-11-10 that updates fix the known flaws ([BACS, 2026-11-10](https://www.bacs.admin.ch/de/warnung-kuehlanlagen-de)) predates the report and does not address these six.
  857  
  858  ## Update — 2026-11-21T04:39:53Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 187 words, lines 858-861
  862  ## Improvement — 2026-11-22T14:59:41Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 47 words, lines 862-865
  866  ## Update — 2026-11-26T05:06:30Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 211 words, lines 866-871
  872  ## Update — 2026-11-29T14:50:05Z
  873  
  874  Midnight Blue has revised its report: it now lists the six pre-authentication flaws under CVE-2026-129713 (CVSS 9.8) and gives the affected range as all versions up to and including 5.4.0, saying that version 5.4.0, released after its first publication, still contains them, and that a working proof-of-concept exploit has since been developed for the pre-authentication flaw in its session-control component ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)). CISA's advisory ICSA-26-328-03 credits Carlo Meijer of Midnight Blue with reporting CVE-2026-129713 ([CISA, 2026-11-24](https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-328-03.json)), while Danfoss's own advisory does not tie the CVE to the six ([Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/)). The two disagree on privilege: Midnight Blue says the exploited application runs as root, Danfoss speaks of hypothetical code execution with web-server privileges. No released firmware closes the flaws, so taking the management interface off the internet remains the protection. On the French attribution, the statement that the determination's basis could not be established is Reuters' own, not the Paris prosecutor's ([Reuters via NBC News, 2026-11-09](https://www.nbcnews.com/world/france/france-supermarket-cyberattacks-iran-revolutionary-guard-corps-accused-rcna608354)).
  875  
  876  ## Update — 2026-12-11T04:45:10Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 158 words, lines 876-881
  882  ## Update — 2026-12-13T15:06:49Z
  883  
  884  Danfoss revised its advisory DSA-2026-12-02 on 2026-11-30. For CVE-2026-127057, the default or known passwords on every legacy AK-SC 355 and AK-SM 800, it now says it "is aware of reports indicating that this vulnerability has been actively exploited in the wild"; its remediation is still to install units without public IP exposure and to move the fleet to the AK-SM 800A series ([Danfoss, 2026-11-30](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/)). Danfoss's own advisory for CVE-2025-41450 rates that flaw 8.2 and fixes it with patch 4.2 ([Danfoss, 2025-03-24](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01/)).
  885  
  886  CERT-FR closed its alert on 2026-12-01, adding that the closure does not mean the threat is over and that only applying the update protects against exploitation of the vulnerability (translated from French) ([CERT-FR, 2026-12-01](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/)).
  887  
  888  Midnight Blue's working proof-of-concept exploit is for the pre-authentication flaw in the session-control component that Strict mode relies on; the demonstration exploit for its first flaws targeted firmware 3.3.0 ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4 +4 @@ kind: incident
title: "Danfoss [-AK-SM and AK-SC,-]{+AK-SM/AK-SC,+} Copeland xweb and Dixell xweb refrigeration controllers compromised in[-France, at least six more European countries and Switzerland, with-] France [-blaming the IRGC unit Shahid Kaveh for the October campaign; Midnight Blue reports-]{+and Switzerland;+} six [-unpatched pre-authentication-]{+pre-auth+} flaws in AK-SM 800A [-firmware up to and including 5.4.0, now with a working exploit"-]{+firmware"+}
@@ -7 +7 @@ summary: >
… under CVE-2026-129713 and says a working proof-of-concept exploit has been [-developed,-]{+developed for the one in the session-control component behind Strict mode,+} while Danfoss published that CVE on 2026-11-20 (CVSS 9.3, an … credentials on every legacy AK-SC 355 and AK-SM 800, no [-fix);-]{+fix), which Danfoss revised on 2026-11-30 to say it is aware of reports of active exploitation in the wild;+} CCB says updating, new passwords and Strict mode are insufficient, …
@@ -9 +9 @@ discovered_at: "2026-10-13T03:41:00Z"
updated_at: [-"2026-12-11T04:45:10Z"-]{+"2026-12-13T15:06:49Z"+}
@@ -36 +36 @@ cves:
    status: [-[no-patch,-]{+[exploited, no-patch,+} mitigation-only]
@@ -322,0 +323,12 @@ sources:
  {+- url: "https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01/"+}
{+    publisher: "Danfoss (DSA-2025-03-01)"+}
{+    date: "2025-03-24"+}
{+    role: corroborating+}
{+  - url: "https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/"+}
{+    publisher: "Danfoss (DSA-2026-12-02, update of 2026-11-30)"+}
{+    date: "2026-11-30"+}
{+    role: corroborating+}
{+  - url: "https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/"+}
{+    publisher: "CERT-FR (alert CERTFR-2026-ALE-012, closing version)"+}
{+    date: "2026-12-01"+}
{+    role: corroborating+}
@@ -500,0 +513,3 @@ evidence:
  {+- quote: "Danfoss is aware of reports indicating that this vulnerability has been actively exploited in the wild."+}
{+    publisher: "Danfoss (DSA-2026-12-02, update of 2026-11-30)"+}
{+    source_url: "https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/"+}
@@ -523 +538 @@ actions:
… 800A firmware, 5.4.0 included, closes the pre-authentication flaws Midnight Blue [-reports-]{+reports,+} and a working exploit {+exists+} for [-them exists."-]{+at least one of them, the flaw in the session-control component behind Strict mode."+}
@@ -734,0 +750,9 @@ updates:
  {+- at: "2026-12-13T15:06:49Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Danfoss revised DSA-2026-12-02 on 2026-11-30 to say it is aware of reports that CVE-2026-127057, the+}
{+      default passwords on legacy AK-SC 355 and AK-SM 800 units, has been actively exploited in the wild,+}
{+      and CERT-FR closed its alert on 2026-12-01 while stressing that only the update protects. Midnight+}
{+      Blue's working exploit is for the session-control flaw behind Strict mode.+}
{+    fields: [actions, body, cves, evidence, sources, summary, title]+}
@@ -832 +856 @@ Midnight Blue published on 2026-11-11 a report on six pre-authentication remote-
… does not want to rule out vulnerabilities in firmware 5.4.0[-of 12 November-] either ([heise, 2026-11-13](https://www.heise.de/news/Supermarkt-Angriffe-Danfoss-Kuehlsteuerungen-blieben-trotz-Updates-angreifbar-11524376.html)). Danfoss's advisories page lists no advisory on …
@@ -850 +874 @@ Danfoss's advisory for the two 2023 flaws lists AK-SM 800A software below 3.3 as
… and that a working proof-of-concept exploit has since been developed {+for the pre-authentication flaw in its session-control component+} ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)). CISA's advisory ICSA-26-328-03 credits Carlo Meijer of …
@@ -856,0 +881,8 @@ BACS assesses the attacks as cybersabotage: the attackers made no ransom demand

{+## Update — 2026-12-13T15:06:49Z+}

{+Danfoss revised its advisory DSA-2026-12-02 on 2026-11-30. For CVE-2026-127057, the default or … (81 words, whole in the current state above) … rates that flaw 8.2 and fixes it with patch 4.2 ([Danfoss, 2025-03-24](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2025-03-01/)).+}

{+CERT-FR closed its alert on 2026-12-01, adding that the closure does not mean the threat is over and that only applying the update protects against exploitation of the vulnerability (translated from French) ([CERT-FR, 2026-12-01](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/)).+}

{+Midnight Blue's working proof-of-concept exploit is for the pre-authentication flaw in the session-control component that Strict mode relies on; the demonstration exploit for its first flaws targeted firmware 3.3.0 ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)).+}

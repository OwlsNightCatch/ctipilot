# review entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 66/66, evidence 53/53, updates 26/27, sections 20/23 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Danfoss AK-SM/AK-SC, Copeland xweb and Dixell xweb refrigeration controllers compromised in France, Switzerland and at least six more countries; six pre-auth flaws in AK-SM 800A firmware"
    5  headline: "Danfoss says AK-SM 800A 5.5.2 fixes CVE-2026-129713; legacy controllers still have no fix; France blames IRGC"
    6  summary: >
    7    A remotely forced defrost hit hundreds of French supermarkets on 11 to 12 October 2026, which France attributed to the Iranian unit Shahid Kaveh; later waves reached stores in at least six more countries, including Switzerland. Compromised controllers include Danfoss AK-SM and AK-SC and Copeland and Dixell xweb units. Danfoss said on 2026-12-22 that software 5.5.2 fixes CVE-2026-129713 in the AK-SM 800A, under which Midnight Blue says its six pre-authentication flaws are registered; the legacy AK-SM 800 and AK-SC 355 have no fix.
    8  discovered_at: "2026-10-13T03:41:00Z"
    9  updated_at: "2026-12-23T04:28:05Z"
   10  event_date: "2026-10-12"
   11  run_id: 2026-10-13T0256Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [ot-ics, actively-exploited, nation-state, vulnerabilities, zero-day, rce, pre-auth, no-patch, patch-available, cisa-kev]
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
   27      status: [patch-available]
   28      affected: "Danfoss AK-SM 8xxA firmware 5.4.0 and earlier"
   29      fixed: "software 5.5.2 (DSA-2026-12-01, revised 2026-12-22)"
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
        … 66 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 67-330
  331  closed_sources: []
  332  evidence:
        … 53 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 333-514
  515  verification: multi-source
  516  sourcing_note: >-
  517    The October campaign rests on CERT-FR's alert and the French government's attribution
  518    (Revolutionary Guard as sponsor, Shahid Kaveh as executing unit, for 11 to 12 October
  519    only), while the second wave of 2026-11-02 and the German and blood-service cases rest on
  520    victim statements and press, and BACS reports the Swiss cases and describes the attackers' approach in most cases as
  521    unsophisticated. The six AK-SM 800A flaws trace to
  522    Midnight Blue's report alone, which CCB and BSI relay; its page prints only "November, 2026", so
  523    the 2026-11-11 date is BSI's.
  524  confidence: high
  525  references:
  526    - 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce
  527    - 2026-08-28/claroty-copeland-xweb-pro-refrigeration-unauth-root-rce
  528  deep_dive: false
  529  deep_dive_category: null
  530  org_triage: null
  531  classification:
  532    reliability: A
  533    credibility: 2
  534  watchlist_hit: false
  535  actions:
  536    - "Find every Danfoss AK-SM and AK-SC, Copeland xweb and Dixell xweb refrigeration controller, and any other refrigeration controller with a remote management interface because not every second-wave site's vendor is confirmed, in facilities you own or that a contractor manages for you and take its management interface off the internet now, restoring access only through a secure VPN or protected network (filtering to the contractor's source addresses is an emergency stop-gap, and CERT-FR asks you to check your insurance conditions before cutting the contractor's data uplink); an end-of-life unit that gets no fixes needs replacing, because a factory reset leaves it vulnerable and probably compromised again."
  537    - "On every such controller that was reachable from the internet, check the configuration (defrost ranges, alarm thresholds, notification recipients, user accounts) against the intended one, verify the actual temperatures and test that alarms reach staff, factory-reset any Danfoss unit that may have been taken over and change all passwords before restoring access only through a VPN or protected network. Update every AK-SM 800A, exposed or not, to software 5.5.2, which Danfoss says fixes CVE-2026-129713, because a working exploit exists for at least one of the pre-authentication flaws."
  538  updates:
  539  … 2026-10-14T03:44:00Z update: CERT-FR revised its alert on 2026-10-13 to add Copeland xweb and Dixell xweb to the compromised controllers, says campaigns are probably still running, and says a factory reset alone is insufficient on an unpatched end-of-life unit. NCSC Switzerland published an advisory rating the activity actively exploited and naming the current AK-SM 800A on outdated firmware, and Danfoss says that is the case for the affected current units. Blick reports that Migros uses the same Danfoss systems in a limited number of Swiss stores and sees no sign they were targeted.
  545  … 2026-10-15T03:49:00Z improvement: Censys's exposure report of 2026-10-14 points to three published 2025 AK-SM 800A flaws that Danfoss patched more than a year earlier and gives their firmware boundaries (4.3.1 or later fixes all three; Danfoss has not confirmed the vector), and shows exposed French controllers falling about 71 percent in three days with patched and unpatched builds leaving at the same rate, which Censys reads as operators taking units offline rather than patching.
  551  … 2026-10-18T03:33:00Z update: CERT-FR's alert has a third version dated 2026-10-16 whose guidance differs for compromised and uncompromised units: the whole configuration, defrost ranges included, is to be checked, and a compromised Danfoss unit is to be restarted or otherwise factory-reset and reconfigured, with a caution to check insurance conditions before cutting the contractor's data uplink. The Dixell France operator guide that the alert links says any XWEB PRO on firmware 1.12.1 or earlier must be updated without delay, that XWEB units ship with a factory Admin account, and that remote access must go through an encrypted VPN; neither document names an entry vector.
  557  … 2026-10-19T04:06:00Z correction: The Dixell France guide that CERT-FR links was replaced on 2026-10-18 and now carries Copeland's own bulletin of 14 October 2026, which acknowledges the vulnerability on a discontinued, end-of-life generation of XWEB EVO controllers, says to remove every XWEB EVO from the public internet at once, gives a restore procedure and says to check product temperatures in the cabinets directly; the earlier statements about XWEB PRO firmware 1.12.1, a CISA advisory and a March 2024 bulletin are no longer on that page and are removed. Le Monde's report that the defrost operation was lengthened from one hour to eight so that alarms trigger late, and SecurityWeek's figure of about 700 supermarkets, the prosecutor's report of fires and the absence of a claim or ransom demand, are added, with Cybersecurity Dive's report that Copeland confirmed the flaw was found in discontinued controllers.
  563  … 2026-10-19T21:00:14Z correction internal: The Defender takeaway says, as CERT-FR does, that a factory reset removes the compromised instance's persistence, instead of 'the implant'.
  571  … 2026-10-25T03:37:30Z update: ANSSI's director general told the French Senate on 2026-10-21 that elementary flaws were exploited, starting with controllers directly on the internet, administered without particular protection, and weak passwords, not vulnerabilities researchers had published, so a firmware update alone does not close the exposure. Forescout, on 2026-10-22, counts 12,976 exposed service observations in 99 countries, 3,762 exposed Danfoss StoreView observations on AK-SM 800A units, 80 percent of the 4,697 StoreView observations, on firmware older than 4.3.1, and over 20 hacktivist-claimed refrigeration attacks since January 2026, and says the French access vector remains unconfirmed.
  583  … 2026-10-25T13:39:27Z correction internal: The 2026-10-25 section said Forescout's 20-plus claimed refrigeration attacks were mostly by Z-Pentest Alliance and NoName057(16); Forescout calls them the most active groups, and the sentence now says so.
  592  … 2026-11-02T03:47:57Z update: Reuters reports that the Pentagon treats late-August freezer failures at at least six US military commissaries as a suspected hack, with Cyber Command and Army investigators in touch with their French counterparts, and Nextgov adds that two people familiar with the matter say US officials suspect Iran-linked hackers; neither says how the intruders got in, and no official has attributed the activity on the record.
  602  … 2026-11-03T03:45:49Z update: The attacks returned on 2026-11-02 across Belgium, Luxembourg, the Netherlands, Sweden, Ireland and Estonia, and Finland per The Guardian: BleepingComputer counts more than 115 stores and says it is unclear whether the attacks were coordinated, Sabcobel says its sites were hit through the same vulnerability as in France, Euronews names Danfoss as the software supplier in both incidents while CyberInsider says the manufacturer and access method of the new wave remain unknown, and Coop Switzerland says attempts against it failed.
  613  … 2026-11-04T03:30:36Z update: The attacks reached Germany: heise reports an Edeka market in Reisbach whose cooling systems were heated to 50 degrees overnight into 2 November, WDR quotes a CAP supermarket manager saying the attack hit the firm that maintains the cooling plants remotely and reports that Rewe's head office confirmed an attack aimed at Danfoss; SentinelLABS says responsibility has not been publicly established; and Le Canard enchaîné reports that cold rooms of a contractor of the French blood service were programmed to 110 degrees overnight on 1 to 2 November, with no source tying that case to these controllers.
  625  … 2026-11-05T04:02:44Z update: The French blood service EFS confirmed that an incident at its refrigeration supplier on 2 November altered the temperature and defrost thresholds of cold rooms at three of its sites, caught by its own alarms with no loss of blood products, so the case no longer rests on Le Canard enchaîné alone; ENISA, the European Commission, Europol and the CSIRTs Network advised organisations on 2026-11-04 to take immediate action, CSIRT Italia issued cold-chain measures, and no source ties the blood-service case to the Danfoss, Copeland or Dixell controllers.
  636  … 2026-11-06T03:44:30Z update: SRF reported on 2026-11-05 the first publicly known cases of the refrigeration attacks in Switzerland, a butcher in Köniz whose freezer reached 50 to 70 degrees and three Volg stores with changed cooling parameters; BACS has received one reportable notification about an attack on commercial refrigeration, and CISA, FBI, HHS, USDA and DOT published a joint fact sheet on refrigeration and cold-chain controllers that names no vendor, CVE or actor. No source names the controller make or the access route in the Swiss cases.
  642  … 2026-11-07T03:53:29Z update: NCSC Switzerland updated its advisory on 2026-11-06 with the Swiss incidents, Copeland and Dixell XWEB and healthcare, a four-point checklist for refrigeration management systems across all relevant operations, supplier-managed equipment included, and the statement that the public information does not establish a common attack method or confirm exploitation of the Danfoss CVEs it lists. Ransom-ISAC published the event log of one internet-reachable Copeland XWEB Pro compromise (743 parameter writes in two administrator sessions, default credentials claimed without published evidence), and Unit 42 counts over 5,000 exposed devices across countries on 5 and 6 November and a falling count in France since October.
  655  … 2026-11-10T03:42:41Z update: France's foreign ministry and the C4 crisis cell attributed the 11 to 12 October refrigeration-controller campaign to Iran on 2026-11-09, naming the Revolutionary Guard unit Shahid Kaveh, and the Paris prosecutor requested arrest warrants against its leader and two deputies; the French documents cover that campaign only, and the later waves and the Swiss cases are not attributed in them.
  665  … 2026-11-11T03:52:45Z update: BACS published its own public warning on 2026-11-10: it says Switzerland is affected and that the controllers also run in butchers, restaurants, pharmacies, doctors' practices, laboratories, logistics, industry and farms, many of whose operators do not know their plants are reachable from the internet, and it repeats that security updates for the AK-SM 800A and 8xxA family exist and that newer firmware enforces HTTPS.
  675  … 2026-11-14T03:55:09Z update: Midnight Blue reported on 2026-11-11 six pre-authentication remote-code-execution flaws in all Danfoss AK-SM 800A firmware up to 5.3.2, with no CVE identifier, no fixed version and no known exploitation (BSI); CCB says updating, new passwords and Strict mode are insufficient and removing internet exposure comes first, and BSI will not rule out flaws in firmware 5.4.0 (heise).
  684  … 2026-11-15T14:57:28Z correction internal: The French foreign ministry quote's French original drops a stray word so it matches the page, one section no longer points to another by its timestamp, and two news sources that no sentence cites are removed.
  693  … 2026-11-21T04:39:53Z update: Danfoss published CVE ids for two controller flaws: CVE-2026-129713 (CVSS 9.3, unauthenticated stack overflow in AK-SM 8xxA firmware 5.4.0 and earlier, fix only in a coming 5.5.x) and CVE-2026-127057 (CVSS 9.9, documented default credentials on every legacy AK-SC 355 and AK-SM 800, no fix). BSI's version 1.1 warning reports exploitation attempts against two Copeland XWEB EVO flaws.
  702  … 2026-11-22T14:59:41Z improvement: The early report that ANSSI had found a flaw in the vendor's software comes from a person close to the French Prime Minister, quoted by AFP; the campaign reached at least six more European countries.
  709  … 2026-11-26T05:06:30Z update: CISA added two 2023 Danfoss AK-SM 800A flaws, CVE-2023-25914 (file read through the XML interface) and CVE-2023-25915 (command execution), and the 2025 authentication bypass CVE-2025-41450 to its Known Exploited Vulnerabilities catalogue on 2026-11-25 without naming a campaign; no source ties the listing to the refrigeration attacks. The 2023 flaws are fixed in software 3.3, and CISA's advisory for CVE-2026-129713 says no known public exploitation specifically targeting that vulnerability has been reported to it.
  719  … 2026-11-29T14:50:05Z update: Midnight Blue now places its six pre-authentication AK-SM 800A flaws in every version up to and including 5.4.0, lists them under CVE-2026-129713, which CISA credits to it, and says a working exploit has been developed; no released firmware closes them. A Reuters statement on the French attribution is attributed to Reuters, not the prosecutor.
  728  … 2026-12-06T14:57:44Z correction internal: The sourcing note no longer says the Midnight Blue page's metadata carries 2026-11-07: the page prints only November 2026, and the 2026-11-11 date the entry uses is the one BSI gives. The sourcing note is also cut to two sentences on the entry's source base, dropping the per-source caveats it listed.
  738  … 2026-12-11T04:45:10Z update: BACS's report of 2026-12-10 puts the Swiss impact of the second wave at one company briefly closed and about half a dozen supermarkets with attempts or early-caught manipulations, with two reports to BACS in November. BACS assesses it as cybersabotage without ransom demand or sensitive-data theft and reports that the attackers' approach was in most cases described as unsophisticated, through default credentials or missing basic precautions, with newly found authentication-bypass flaws a second possible route.
  749  … 2026-12-13T15:06:49Z update: Danfoss updated DSA-2026-12-02 on 2026-11-30, and it now says it is aware of reports that CVE-2026-127057, the default passwords on legacy AK-SC 355 and AK-SM 800 units, has been actively exploited in the wild, and CERT-FR closed its alert on 2026-12-01 while stressing that only the update protects. Midnight Blue's working exploit is for the session-control flaw behind Strict mode. The shortened title names France, Switzerland and at least six more countries.
  759  … 2026-12-20T15:28:34Z update: Danfoss's software page as of 2026-12-20 lists AK-SM 800A software 5.5.2, which makes Strict session control and HTTPS mandatory, while its advisory still names an upcoming 5.5.x as the fix and does not say 5.5.2 closes the flaw, so no fix is confirmed.
  767  … 2026-12-23T04:28:05Z update: Danfoss revised its advisory on 2026-12-22 and now says software 5.5.2 fixes CVE-2026-129713 in the AK-SM 800A, the id under which, Midnight Blue says, its six pre-authentication overflows are registered; Danfoss also says it will remove the option to disable Strict mode.
  775    - at: "2026-12-31T07:44:21Z"
  776      run_id: 2026-12-27T1406Z-audit
  777      type: correction
  778      summary: >
  779        The two flaws of August 2025 could allow authenticated users to run commands, and CVE-2025-41450
  780        could let an attacker generate a web report with internal data. CSIRT Italia asks for independent
  781        instruments where they are available.
  782      fields: [body]
  783  migrated_from: null
  784  ---
  785  
  786  Coopérative U, Intermarché and E. Leclerc confirmed to AFP on 2026-10-12 a cyberattack on their refrigeration systems ([AFP, 2026-10-12](https://www.khaleejtimes.com/world/europe/french-supermarkets-refrigerator-shutdown-cyberattack)). CERT-FR knows of numerous compromises of Danfoss AK-SM and AK-SC controllers and of Copeland xweb and Dixell xweb ([CERT-FR, 2026-10-16](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/)); NCSC Switzerland rates the activity actively exploited ([NCSC Switzerland, 2026-10-13](https://security-hub.ncsc.admin.ch/#/posts/13054)). On 2026-11-09 France's foreign ministry attributed the 11 to 12 October campaign, and only that campaign, to the Iranian unit Shahid Kaveh ([French foreign ministry, 2026-11-09](https://www.diplomatie.gouv.fr/fr/presse-et-ressources/decouvrir-et-informer/actualites/declaration-d-attribution-a-l-iran-de-cyberattaques-visant-la-france)).
  787  
  788  Midnight Blue reports six pre-authentication remote-code-execution stack overflows in every Danfoss AK-SM 800A firmware up to and including 5.4.0 ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)). Midnight Blue says they are registered together as CVE-2026-129713 ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)), which Danfoss's advisory, in its revision of 22 December, lists as fixed in AK-SM 8xxA software 5.5.2 ([Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/)). CCB said on 2026-11-12 that the research also finds a flaw in session control, so Strict mode does not remove the risk ([CCB, 2026-11-12](https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action)). BSI reports exploitation attempts against two Copeland XWEB EVO flaws (translated from German) ([BSI, 2026-11-17](https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-306525-1032.pdf?__blob=publicationFile&v=2)).
  789  
  790  On 2026-11-02 refrigeration failures reached retailers in at least six more countries ([BleepingComputer, 2026-11-02](https://www.bleepingcomputer.com/news/security/hackers-disrupt-refrigeration-systems-at-european-supermarkets/)) and the first German cases followed ([heise, 2026-11-03](https://www.heise.de/news/Cyberangriffe-auf-Kuehlschraenke-Erste-deutsche-Faelle-in-Bayern-und-NRW-11508922.html)); SRF reported on 2026-11-05 the first publicly known Swiss cases, at a butcher in Köniz and three Volg stores ([SRF, 2026-11-05](https://www.srf.ch/news/schweiz/kuehlanlage-manipuliert-berner-metzgerei-opfer-von-hackerangriff-auch-volg-betroffen)).
  791  
  792  **Exposure:** a Danfoss AK-SM or AK-SC refrigeration controller, or a Copeland or Dixell xweb unit, whose management interface is reachable from the internet, legacy units above all, since Danfoss told AFP that most affected units no longer receive updates ([AFP, 2026-10-12](https://www.khaleejtimes.com/world/europe/french-supermarkets-refrigerator-shutdown-cyberattack)); the six new flaws are reported for the AK-SM 800A ([CCB, 2026-11-12](https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action)). BACS says Switzerland is affected too and that the controllers also run in butchers, restaurants, pharmacies, doctors' practices, laboratories and farms, many of whose operators do not know they are reachable from the internet (translated from German) ([BACS, 2026-11-10](https://www.bacs.admin.ch/de/warnung-kuehlanlagen-de)).
  793  
  794  **Detection:** on the controller, defrost, setpoint and account changes outside a maintenance window, and defrost duration, which Le Monde reports the attackers lengthened from one hour to eight (translated from French) ([Le Monde, 2026-10-12](https://www.lemonde.fr/economie/article/2026/10/12/journee-noire-dans-les-supermarches-francais-apres-une-cyberattaque-massive_6792763_3234.html)); in firewall, provider VPN or ISP logs, inbound connections to the management interface from addresses other than the contractor's. Midnight Blue says an attacker with code execution could hide the activity from any system logs ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)), and CSIRT Italia says to check actual temperatures and alarms, where available with instruments independent of the supervision platform ([CSIRT Italia, 2026-11-04](https://www.acn.gov.it/portale/w/misure-urgenti-di-verifica-e-mitigazione-per-operatori-della-distribuzione-alimentare-e-della-filiera-del-freddo)).
  795  
  796  **Triage:** a defrost cycle is normal; BFMTV reports that installations can be programmed for two hours of defrost per 24 hours, whereas the reported attack is a continuous forced defrost at a 50-degree setpoint (translated from French) ([BFMTV, 2026-10-12](https://www.bfmtv.com/economie/consommation/la-temperature-est-montee-jusqu-a-50-degres-une-cyberattaque-contre-les-systemes-frigorifiques-provoque-la-destruction-de-produits-frais-dans-des-centaines-d-intermarche-et-de-super-u_AN-202610120327.html)).
  797  
  798  **Defender takeaway:** take any Danfoss AK-SM or AK-SC, Copeland xweb or Dixell xweb management interface off the internet and restore access only through a secure VPN or protected network, as CERT-FR advises ([CERT-FR, 2026-10-13](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/)). Update the AK-SM 800A to software 5.5.2, which Danfoss says, since its 22 December revision, fixes CVE-2026-129713 ([Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/)), and keep it off the internet, since CCB calls updating, new passwords and Strict mode insufficient on their own ([CCB, 2026-11-12](https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action)). BSI asks to change all credentials on suspicion of compromise ([BSI, 2026-11-17](https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-306525-1032.pdf?__blob=publicationFile&v=2)). The legacy AK-SM 800 and AK-SC 355 have no fix and accept documented default credentials (CVE-2026-127057); Danfoss says to move to the AK-SM 800A ([NCSC Switzerland, 2026-10-13](https://security-hub.ncsc.admin.ch/#/posts/13054); [Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/)).
  799  
  800  ## Update — 2026-10-14T03:44:00Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 274 words, lines 800-803
  804  ## Improvement — 2026-10-15T03:49:00Z
  805  
  806  Censys, which scans for Danfoss StoreView control panels, says Danfoss has not confirmed the initial access vector and points to three AK-SM 800A flaws that Danfoss patched more than a year earlier: CVE-2025-41450 (March 2025), which Censys says allowed an unauthenticated actor to log in as an administrator with a code computed from the current calendar date, and CVE-2025-41451 and CVE-2025-41452 (August 2025), which it says could allow authenticated users to run commands and disrupt the management interface ([Censys, 2026-10-14](https://censys.com/blog/frostbitten-in-france-a-danfoss-storeview-internet-exposure-report/)). Censys maps the firmware by build: below 4.2 carries all three, 4.2.4 fixes only the date-based login and still carries the two later ones, and 4.3.1 or later fixes all three ([Censys, 2026-10-14](https://censys.com/blog/frostbitten-in-france-a-danfoss-storeview-internet-exposure-report/)). Its scan counted 1,825 exposed StoreView panels in France on 2026-10-11 and 537 on 2026-10-14, a fall of 71 percent, with builds below 4.2, build 4.2.4 and builds from 4.3.1 leaving at about the same rate, which it reads as operators taking controllers off the internet rather than patching them ([Censys, 2026-10-14](https://censys.com/blog/frostbitten-in-france-a-danfoss-storeview-internet-exposure-report/)). Outside France the count fell from 1,166 to 966, and in ten of the twelve countries with the most exposed hosts more than 60 percent of the hosts run a build below 4.3.1, led by Poland at 81 percent and Romania at 80 percent ([Censys, 2026-10-14](https://censys.com/blog/frostbitten-in-france-a-danfoss-storeview-internet-exposure-report/)).
  807  
  808  ## Update — 2026-10-18T03:33:00Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 321 words, lines 808-813
  814  ## Correction — 2026-10-19T04:06:00Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 301 words, lines 814-819
  820  ## Update — 2026-10-25T03:37:30Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 364 words, lines 820-825
  826  ## Update — 2026-11-02T03:47:57Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 226 words, lines 826-831
  832  ## Update — 2026-11-03T03:45:49Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 198 words, lines 832-835
  836  ## Update — 2026-11-04T03:30:36Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 253 words, lines 836-839
  840  ## Update — 2026-11-05T04:02:44Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 417 words, lines 840-847
  848  ## Update — 2026-11-06T03:44:30Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 337 words, lines 848-853
  854  ## Update — 2026-11-07T03:53:29Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 384 words, lines 854-861
  862  ## Update — 2026-11-10T03:42:41Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 395 words, lines 862-869
  870  ## Update — 2026-11-11T03:52:45Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 256 words, lines 870-875
  876  ## Update — 2026-11-14T03:55:09Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 297 words, lines 876-881
  882  ## Update — 2026-11-21T04:39:53Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 181 words, lines 882-885
  886  ## Improvement — 2026-11-22T14:59:41Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 45 words, lines 886-889
  890  ## Update — 2026-11-26T05:06:30Z
  891  
  892  CISA added three Danfoss AK-SM 800A flaws to its Known Exploited Vulnerabilities catalogue on 2026-11-25 ([CISA, 2026-11-25](https://www.cisa.gov/news-events/alerts/2026/11/25/cisa-adds-10-known-exploited-vulnerabilities-catalog)): CVE-2023-25914, a path traversal that could let an attacker read system files of the underlying server through the XML interface, CVE-2023-25915, an improper input validation that could let a remote attacker run arbitrary commands, and CVE-2025-41450, an authentication bypass that could let an attacker generate a web report exposing internal IP addresses, usernames and store names ([CISA KEV catalogue, 2026-11-25](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). CISA names no campaign, actor or victim and cites Danfoss's advisories as the vendor source for them, so no source ties the listing to the October and November attacks. The catalogue's description of CVE-2025-41450 as a web-report disclosure differs from Censys's account of a date-derived administrator login ([Censys, 2026-10-14](https://censys.com/blog/frostbitten-in-france-a-danfoss-storeview-internet-exposure-report/)).
  893  
  894  Danfoss's advisory for the two 2023 flaws lists AK-SM 800A software below 3.3 as affected, fixed by software 3.3, scores them 7.5 and 9.8 and does not state whether authentication is needed ([Danfoss, 2023-08-21](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2023-08-01/)); the discoverer Synacktiv calls CVE-2023-25914 unauthenticated and says CVE-2023-25915 needs authentication, and has described the pair as a chain since 2023-10-31 ([Synacktiv, 2023-10-31](https://www.synacktiv.com/sites/default/files/2023-10/synacktiv-danfoss-sm800a-multiple-vulnerabilities.pdf)). CISA's ICS advisory of 2026-11-24 covers CVE-2026-129713 only, scores it CVSS 3.1 9.8 and says no known public exploitation specifically targeting the vulnerabilities it covers has been reported to CISA ([CISA, 2026-11-24](https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-328-03.json)).
  895  
  896  ## Update — 2026-11-29T14:50:05Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 149 words, lines 896-899
  900  ## Update — 2026-12-11T04:45:10Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 145 words, lines 900-905
  906  ## Update — 2026-12-13T15:06:49Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 139 words, lines 906-913
  914  ## Update — 2026-12-20T15:28:34Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 92 words, lines 914-917
  918  ## Update — 2026-12-23T04:28:05Z   … unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, 61 words, lines 918-921
  922  ## Correction — 2026-12-31T07:44:21Z
  923  
  924  Censys says CVE-2025-41451 and CVE-2025-41452 could allow authenticated users to run commands and disrupt the management interface ([Censys, 2026-10-14](https://censys.com/blog/frostbitten-in-france-a-danfoss-storeview-internet-exposure-report/)). CISA says CVE-2025-41450 could let an attacker generate a web report with internal IP addresses, usernames and store names ([CISA KEV catalogue, 2026-11-25](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). CSIRT Italia asks operators to check temperatures and alarms with independent instruments where they are available ([CSIRT Italia, 2026-11-04](https://www.acn.gov.it/portale/w/misure-urgenti-di-verifica-e-mitigazione-per-operatori-della-distribuzione-alimentare-e-della-filiera-del-freddo)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -774,0 +775,8 @@ updates:
  {+- at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      The two flaws of August 2025 could allow authenticated users to run commands, and CVE-2025-41450+}
{+      could let an attacker generate a web report with internal data. CSIRT Italia asks for independent+}
{+      instruments where they are available.+}
{+    fields: [body]+}
@@ -786 +794 @@ On 2026-11-02 refrigeration failures reached retailers in at least six more coun
… 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)), and CSIRT Italia says to check actual temperatures and [-alarms-]{+alarms, where available+} with instruments independent of the supervision platform ([CSIRT Italia, 2026-11-04](https://www.acn.gov.it/portale/w/misure-urgenti-di-verifica-e-mitigazione-per-operatori-della-distribuzione-alimentare-e-della-filiera-del-freddo)).
@@ -798 +806 @@ CERT-FR revised its alert on 2026-10-13: the list of compromised remote controll
… more than a year earlier: CVE-2025-41450 (March 2025), which Censys [-describes as letting-]{+says allowed+} an unauthenticated actor {+to+} log in as an administrator with a code computed from … date, and CVE-2025-41451 and CVE-2025-41452 (August 2025), which it says [-let-]{+could allow+} authenticated users {+to+} run commands and disrupt the management interface ([Censys, 2026-10-14](https://censys.com/blog/frostbitten-in-france-a-danfoss-storeview-internet-exposure-report/)). Censys …
@@ -884 +892 @@ The early report that ANSSI had found a flaw in the vendor's software comes from
… attacker run arbitrary commands, and CVE-2025-41450, an authentication bypass that [-generates-]{+could let an attacker generate+} a web report exposing internal IP addresses, usernames and store …
@@ -912,0 +921,4 @@ Danfoss revised its advisory DSA-2026-12-01 on 2026-12-22 ([Danfoss, 2026-11-20]

{+## Correction — 2026-12-31T07:44:21Z+}

{+Censys says CVE-2025-41451 and CVE-2025-41452 could allow authenticated users to run commands … (61 words, whole in the current state above) … and alarms with independent instruments where they are available ([CSIRT Italia, 2026-11-04](https://www.acn.gov.it/portale/w/misure-urgenti-di-verifica-e-mitigazione-per-operatori-della-distribuzione-alimentare-e-della-filiera-del-freddo)).+}

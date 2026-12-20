# review entries/2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 65/66, evidence 52/52, updates 24/25, sections 19/21 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Danfoss AK-SM/AK-SC, Copeland xweb and Dixell xweb refrigeration controllers compromised in France, Switzerland and at least six more countries; six pre-auth flaws in AK-SM 800A firmware"
    5  headline: "Danfoss AK-SM 800A: six pre-auth RCE flaws, no confirmed fix, Strict mode does not remove them; France blames IRGC"
    6  summary: >
    7    A remotely forced defrost hit hundreds of French supermarkets overnight on 11 to 12 October 2026, which France
    8    attributed to the Iranian unit Shahid Kaveh; later waves reached stores in at least six more countries, including
    9    Switzerland, and, through a refrigeration supplier, the French blood service. CERT-FR reports compromised Danfoss AK-SM and AK-SC, Copeland xweb and
   10    Dixell xweb controllers. Midnight Blue reports six pre-authentication code-execution flaws in every AK-SM 800A firmware
   11    up to and including 5.4.0, with a working exploit for one; no Danfoss advisory confirms a fix, so removing internet exposure comes
   12    first.
   13  discovered_at: "2026-10-13T03:41:00Z"
   14  updated_at: "2026-12-20T15:28:34Z"
   15  event_date: "2026-10-12"
   16  run_id: 2026-10-13T0256Z-intel
   17  priority: high
   18  immediate_action: null
   19  tags: [ot-ics, actively-exploited, nation-state, vulnerabilities, zero-day, rce, pre-auth, no-patch, cisa-kev]
   20  regions: [europe, switzerland]
   21  sectors: [retail, healthcare]
   22  entities: ["incident:danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack-2026-10", "actor:shahid-kaveh", "actor:cyberav3ngers", "product:danfoss-ak-sm-800", "product:danfoss-ak-sc-355", "product:danfoss-ak-sm-800a", "product:copeland-xweb", "product:dixell-xweb"]
   23  techniques: [T1190, T1133, T1078, T1078.001, T1595.001, T1596.005]
   24  affected_products: ["Danfoss AK-SM 800", "Danfoss AK-SC 355", "Danfoss AK-SM 800A", "Copeland xweb", "Dixell xweb"]
   25  cves:
   26    - id: CVE-2026-129713
   27      cvss: "9.3"
   28      epss: null
   29      type: memory-corruption
   30      vector: zero-click
   31      auth: pre-auth
   32      status: [no-patch, mitigation-only]
   33      affected: "Danfoss AK-SM 8xxA firmware 5.4.0 and earlier"
   34      fixed: "none confirmed; DSA-2026-12-01 announces a 5.5.x release, and Danfoss's software page lists 5.5.2 without saying it closes this flaw"
   35    - id: CVE-2026-127057
   36      cvss: "9.9"
   37      epss: null
   38      type: auth-bypass
   39      vector: zero-click
   40      auth: default-config
   41      status: [exploited, no-patch, mitigation-only]
   42      affected: "Danfoss legacy AK-SC 355 and AK-SM 800, all versions"
   43      fixed: "none; Danfoss tells owners to replace the units with the AK-SM 800A series"
   44    - id: CVE-2025-41450
   45      cvss: "8.2"
   46      epss: null
   47      type: auth-bypass
   48      vector: user-interaction
   49      auth: pre-auth
   50      status: [cisa-kev, exploited, patch-available]
   51      affected: "Danfoss AK-SM 8xxA series prior to 4.2"
   52      fixed: "4.2"
   53    - id: CVE-2023-25914
   54      cvss: "7.5"
   55      epss: null
   56      type: path-traversal
   57      vector: zero-click
   58      auth: pre-auth
   59      status: [cisa-kev, exploited, patch-available]
   60      affected: "Danfoss AK-SM 800A, all series, software below 3.3"
   61      fixed: "software 3.3"
   62    - id: CVE-2023-25915
   63      cvss: "9.8"
   64      epss: null
   65      type: rce
   66      vector: zero-click
   67      auth: post-auth
   68      status: [cisa-kev, exploited, patch-available]
   69      affected: "Danfoss AK-SM 800A, all series, software below 3.3"
   70      fixed: "software 3.3"
   71  sources:
        … 53 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 72-283
  284    - url: "https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/"
  285      publisher: "Danfoss (AK-SM 800A software page)"
  286      date: null
  287      role: primary
        … 12 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 288-335
  336  closed_sources: []
  337  evidence:
        … 52 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 338-516
  517  verification: multi-source
  518  sourcing_note: >-
  519    The October campaign rests on CERT-FR's alert and the French government's attribution
  520    (Revolutionary Guard as sponsor, Shahid Kaveh as executing unit, for 11 to 12 October
  521    only), while the second wave of 2026-11-02 and the German and blood-service cases rest on
  522    victim statements and press, and BACS reports the Swiss cases and describes the attackers' approach in most cases as
  523    unsophisticated. The six AK-SM 800A flaws trace to
  524    Midnight Blue's report alone, which CCB and BSI relay; its page prints only "November, 2026", so
  525    the 2026-11-11 date is BSI's.
  526  confidence: high
  527  references:
  528    - 2026-08-28/claroty-danfoss-ak-sm-800a-code-of-the-day-rce
  529    - 2026-08-28/claroty-copeland-xweb-pro-refrigeration-unauth-root-rce
  530  deep_dive: false
  531  deep_dive_category: null
  532  org_triage: null
  533  classification:
  534    reliability: A
  535    credibility: 2
  536  watchlist_hit: false
  537  actions:
  538    - "Find every Danfoss AK-SM and AK-SC, Copeland xweb and Dixell xweb refrigeration controller, and any other refrigeration controller with a remote management interface because not every second-wave site's vendor is confirmed, in facilities you own or that a contractor manages for you and take its management interface off the internet now, restoring access only through a secure VPN or protected network (filtering to the contractor's source addresses is an emergency stop-gap, and CERT-FR asks you to check your insurance conditions before cutting the contractor's data uplink); an end-of-life unit that gets no fixes needs replacing, because a factory reset leaves it vulnerable and probably compromised again."
  539    - "On every such controller that was reachable from the internet, check the configuration (defrost ranges, alarm thresholds, notification recipients) against the intended one, verify the actual temperatures and test that alarms reach staff, and factory-reset any Danfoss unit that may have been taken over before restoring access only through a VPN or protected network, because no Danfoss advisory confirms a released AK-SM 800A firmware that closes the pre-authentication flaws Midnight Blue reports (5.4.0 does not), and a working exploit exists for at least one of them, the flaw in the session-control component behind Strict mode."
  540  updates:
  541  … 2026-10-14T03:44:00Z update: CERT-FR revised its alert on 2026-10-13 to add Copeland xweb and Dixell xweb to the compromised controllers, says campaigns are probably still running, and says a factory reset alone is insufficient on an unpatched end-of-life unit. NCSC Switzerland published an advisory rating the activity actively exploited and naming the current AK-SM 800A on outdated firmware, and Danfoss says that is the case for the affected current units. Blick reports that Migros uses the same Danfoss systems in a limited number of Swiss stores and sees no sign they were targeted.
  547  … 2026-10-15T03:49:00Z improvement: Censys's exposure report of 2026-10-14 points to three published 2025 AK-SM 800A flaws that Danfoss patched more than a year earlier and gives their firmware boundaries (4.3.1 or later fixes all three; Danfoss has not confirmed the vector), and shows exposed French controllers falling about 71 percent in three days with patched and unpatched builds leaving at the same rate, which Censys reads as operators taking units offline rather than patching.
  553  … 2026-10-18T03:33:00Z update: CERT-FR's alert has a third version dated 2026-10-16 whose guidance differs for compromised and uncompromised units: the whole configuration, defrost ranges included, is to be checked, and a compromised Danfoss unit is to be restarted or otherwise factory-reset and reconfigured, with a caution to check insurance conditions before cutting the contractor's data uplink. The Dixell France operator guide that the alert links says any XWEB PRO on firmware 1.12.1 or earlier must be updated without delay, that XWEB units ship with a factory Admin account, and that remote access must go through an encrypted VPN; neither document names an entry vector.
  559  … 2026-10-19T04:06:00Z correction: The Dixell France guide that CERT-FR links was replaced on 2026-10-18 and now carries Copeland's own bulletin of 14 October 2026, which acknowledges the vulnerability on a discontinued, end-of-life generation of XWEB EVO controllers, says to remove every XWEB EVO from the public internet at once, gives a restore procedure and says to check product temperatures in the cabinets directly; the earlier statements about XWEB PRO firmware 1.12.1, a CISA advisory and a March 2024 bulletin are no longer on that page and are removed. Le Monde's report that the defrost operation was lengthened from one hour to eight so that alarms trigger late, and SecurityWeek's figure of about 700 supermarkets, the prosecutor's report of fires and the absence of a claim or ransom demand, are added, with Cybersecurity Dive's report that Copeland confirmed the flaw was found in discontinued controllers.
  565  … 2026-10-19T21:00:14Z correction internal: The Defender takeaway says, as CERT-FR does, that a factory reset removes the compromised instance's persistence, instead of 'the implant'.
  573  … 2026-10-25T03:37:30Z update: ANSSI's director general told the French Senate on 2026-10-21 that elementary flaws were exploited, starting with controllers directly on the internet, administered without particular protection, and weak passwords, not vulnerabilities researchers had published, so a firmware update alone does not close the exposure. Forescout, on 2026-10-22, counts 12,976 exposed service observations in 99 countries, 3,762 exposed Danfoss StoreView observations on AK-SM 800A units, 80 percent of the 4,697 StoreView observations, on firmware older than 4.3.1, and over 20 hacktivist-claimed refrigeration attacks since January 2026, and says the French access vector remains unconfirmed.
  585  … 2026-10-25T13:39:27Z correction internal: The 2026-10-25 section said Forescout's 20-plus claimed refrigeration attacks were mostly by Z-Pentest Alliance and NoName057(16); Forescout calls them the most active groups, and the sentence now says so.
  594  … 2026-11-02T03:47:57Z update: Reuters reports that the Pentagon treats late-August freezer failures at at least six US military commissaries as a suspected hack, with Cyber Command and Army investigators in touch with their French counterparts, and Nextgov adds that two people familiar with the matter say US officials suspect Iran-linked hackers; neither says how the intruders got in, and no official has attributed the activity on the record.
  604  … 2026-11-03T03:45:49Z update: The attacks returned on 2026-11-02 across Belgium, Luxembourg, the Netherlands, Sweden, Ireland and Estonia, and Finland per The Guardian: BleepingComputer counts more than 115 stores and says it is unclear whether the attacks were coordinated, Sabcobel says its sites were hit through the same vulnerability as in France, Euronews names Danfoss as the software supplier in both incidents while CyberInsider says the manufacturer and access method of the new wave remain unknown, and Coop Switzerland says attempts against it failed.
  615  … 2026-11-04T03:30:36Z update: The attacks reached Germany: heise reports an Edeka market in Reisbach whose cooling systems were heated to 50 degrees overnight into 2 November, WDR quotes a CAP supermarket manager saying the attack hit the firm that maintains the cooling plants remotely and reports that Rewe's head office confirmed an attack aimed at Danfoss; SentinelLABS says responsibility has not been publicly established; and Le Canard enchaîné reports that cold rooms of a contractor of the French blood service were programmed to 110 degrees overnight on 1 to 2 November, with no source tying that case to these controllers.
  627  … 2026-11-05T04:02:44Z update: The French blood service EFS confirmed that an incident at its refrigeration supplier on 2 November altered the temperature and defrost thresholds of cold rooms at three of its sites, caught by its own alarms with no loss of blood products, so the case no longer rests on Le Canard enchaîné alone; ENISA, the European Commission, Europol and the CSIRTs Network advised organisations on 2026-11-04 to take immediate action, CSIRT Italia issued cold-chain measures, and no source ties the blood-service case to the Danfoss, Copeland or Dixell controllers.
  638  … 2026-11-06T03:44:30Z update: SRF reported on 2026-11-05 the first publicly known cases of the refrigeration attacks in Switzerland, a butcher in Köniz whose freezer reached 50 to 70 degrees and three Volg stores with changed cooling parameters; BACS has received one reportable notification about an attack on commercial refrigeration, and CISA, FBI, HHS, USDA and DOT published a joint fact sheet on refrigeration and cold-chain controllers that names no vendor, CVE or actor. No source names the controller make or the access route in the Swiss cases.
  644  … 2026-11-07T03:53:29Z update: NCSC Switzerland updated its advisory on 2026-11-06 with the Swiss incidents, Copeland and Dixell XWEB and healthcare, a four-point checklist for refrigeration management systems across all relevant operations, supplier-managed equipment included, and the statement that the public information does not establish a common attack method or confirm exploitation of the Danfoss CVEs it lists. Ransom-ISAC published the event log of one internet-reachable Copeland XWEB Pro compromise (743 parameter writes in two administrator sessions, default credentials claimed without published evidence), and Unit 42 counts over 5,000 exposed devices across countries on 5 and 6 November and a falling count in France since October.
  657  … 2026-11-10T03:42:41Z update: France's foreign ministry and the C4 crisis cell attributed the 11 to 12 October refrigeration-controller campaign to Iran on 2026-11-09, naming the Revolutionary Guard unit Shahid Kaveh, and the Paris prosecutor requested arrest warrants against its leader and two deputies; the French documents cover that campaign only, and the later waves and the Swiss cases are not attributed in them.
  667  … 2026-11-11T03:52:45Z update: BACS published its own public warning on 2026-11-10: it says Switzerland is affected and that the controllers also run in butchers, restaurants, pharmacies, doctors' practices, laboratories, logistics, industry and farms, many of whose operators do not know their plants are reachable from the internet, and it repeats that security updates for the AK-SM 800A and 8xxA family exist and that newer firmware enforces HTTPS.
  677  … 2026-11-14T03:55:09Z update: Midnight Blue reported on 2026-11-11 six pre-authentication remote-code-execution flaws in all Danfoss AK-SM 800A firmware up to 5.3.2, with no CVE identifier, no fixed version and no known exploitation (BSI); CCB says updating, new passwords and Strict mode are insufficient and removing internet exposure comes first, and BSI will not rule out flaws in firmware 5.4.0 (heise).
  686  … 2026-11-15T14:57:28Z correction internal: The French foreign ministry quote's French original drops a stray word so it matches the page, one section no longer points to another by its timestamp, and two news sources that no sentence cites are removed.
  695  … 2026-11-21T04:39:53Z update: Danfoss published CVE ids for two controller flaws: CVE-2026-129713 (CVSS 9.3, unauthenticated stack overflow in AK-SM 8xxA firmware 5.4.0 and earlier, fix only in a coming 5.5.x) and CVE-2026-127057 (CVSS 9.9, documented default credentials on every legacy AK-SC 355 and AK-SM 800, no fix). BSI's version 1.1 warning reports exploitation attempts against two Copeland XWEB EVO flaws.
  704  … 2026-11-22T14:59:41Z improvement: The early report that ANSSI had found a flaw in the vendor's software comes from a person close to the French Prime Minister, quoted by AFP; the campaign reached at least six more European countries.
  711  … 2026-11-26T05:06:30Z update: CISA added two 2023 Danfoss AK-SM 800A flaws, CVE-2023-25914 (file read through the XML interface) and CVE-2023-25915 (command execution), and the 2025 authentication bypass CVE-2025-41450 to its Known Exploited Vulnerabilities catalogue on 2026-11-25 without naming a campaign; no source ties the listing to the refrigeration attacks. The 2023 flaws are fixed in software 3.3, and CISA's advisory for CVE-2026-129713 says no known public exploitation specifically targeting that vulnerability has been reported to it.
  721  … 2026-11-29T14:50:05Z update: Midnight Blue now places its six pre-authentication AK-SM 800A flaws in every version up to and including 5.4.0, lists them under CVE-2026-129713, which CISA credits to it, and says a working exploit has been developed; no released firmware closes them. A Reuters statement on the French attribution is attributed to Reuters, not the prosecutor.
  730  … 2026-12-06T14:57:44Z correction internal: The sourcing note no longer says the Midnight Blue page's metadata carries 2026-11-07: the page prints only November 2026, and the 2026-11-11 date the entry uses is the one BSI gives. The sourcing note is also cut to two sentences on the entry's source base, dropping the per-source caveats it listed.
  740  … 2026-12-11T04:45:10Z update: BACS's report of 2026-12-10 puts the Swiss impact of the second wave at one company briefly closed and about half a dozen supermarkets with attempts or early-caught manipulations, with two reports to BACS in November. BACS assesses it as cybersabotage without ransom demand or sensitive-data theft and reports that the attackers' approach was in most cases described as unsophisticated, through default credentials or missing basic precautions, with newly found authentication-bypass flaws a second possible route.
  751  … 2026-12-13T15:06:49Z update: Danfoss updated DSA-2026-12-02 on 2026-11-30, and it now says it is aware of reports that CVE-2026-127057, the default passwords on legacy AK-SC 355 and AK-SM 800 units, has been actively exploited in the wild, and CERT-FR closed its alert on 2026-12-01 while stressing that only the update protects. Midnight Blue's working exploit is for the session-control flaw behind Strict mode. The shortened title names France, Switzerland and at least six more countries.
  761    - at: "2026-12-20T15:28:34Z"
  762      run_id: 2026-12-20T1406Z-audit
  763      type: update
  764      summary: >
  765        Danfoss's software page as of 2026-12-20 lists AK-SM 800A software 5.5.2, which makes Strict session control and
  766        HTTPS mandatory, while its advisory still names an upcoming 5.5.x as the fix and does not say 5.5.2
  767        closes the flaw, so no fix is confirmed.
  768      fields: [actions, body, cves, headline, sources, summary]
  769  migrated_from: null
  770  ---
  771  
  772  Coopérative U, Intermarché and E. Leclerc confirmed to AFP on 2026-10-12 a cyberattack on their refrigeration systems ([AFP, 2026-10-12](https://www.khaleejtimes.com/world/europe/french-supermarkets-refrigerator-shutdown-cyberattack)). CERT-FR knows of numerous compromises of Danfoss AK-SM and AK-SC controllers and of Copeland xweb and Dixell xweb ([CERT-FR, 2026-10-16](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/)); NCSC Switzerland rates the activity actively exploited ([NCSC Switzerland, 2026-10-13](https://security-hub.ncsc.admin.ch/#/posts/13054)). On 2026-11-09 France's foreign ministry attributed the 11 to 12 October campaign, and only that campaign, to the Iranian unit Shahid Kaveh ([French foreign ministry, 2026-11-09](https://www.diplomatie.gouv.fr/fr/presse-et-ressources/decouvrir-et-informer/actualites/declaration-d-attribution-a-l-iran-de-cyberattaques-visant-la-france)).
  773  
  774  Midnight Blue reports six pre-authentication remote-code-execution stack overflows in every Danfoss AK-SM 800A firmware up to and including 5.4.0 ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)). Danfoss assigned CVE-2026-129713 (CVSS 9.3) to an unauthenticated stack overflow in AK-SM 8xxA firmware 5.4.0 and earlier, with a fix announced for a 5.5.x release, without saying if it is one of the six ([Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/)). CCB says the research also finds a flaw in session control, so Strict mode does not remove the risk ([CCB, 2026-11-12](https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action)). BSI reports exploitation attempts against two Copeland XWEB EVO flaws (translated from German) ([BSI, 2026-11-17](https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-306525-1032.pdf?__blob=publicationFile&v=2)).
  775  
  776  On 2026-11-02 refrigeration failures reached retailers in at least six more countries ([BleepingComputer, 2026-11-02](https://www.bleepingcomputer.com/news/security/hackers-disrupt-refrigeration-systems-at-european-supermarkets/)) and the first German cases followed ([heise, 2026-11-03](https://www.heise.de/news/Cyberangriffe-auf-Kuehlschraenke-Erste-deutsche-Faelle-in-Bayern-und-NRW-11508922.html)); SRF reported on 2026-11-05 the first publicly known Swiss cases, at a butcher in Köniz and three Volg stores ([SRF, 2026-11-05](https://www.srf.ch/news/schweiz/kuehlanlage-manipuliert-berner-metzgerei-opfer-von-hackerangriff-auch-volg-betroffen)).
  777  
  778  **Exposure:** a Danfoss AK-SM or AK-SC refrigeration controller, or a Copeland or Dixell xweb unit, whose management interface is reachable from the internet, legacy units above all, since Danfoss told AFP that most affected units no longer receive updates ([AFP, 2026-10-12](https://www.khaleejtimes.com/world/europe/french-supermarkets-refrigerator-shutdown-cyberattack)); the six new flaws are reported for the AK-SM 800A ([CCB, 2026-11-12](https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action)). BACS says Switzerland is affected too and that the controllers also run in butchers, restaurants, pharmacies, doctors' practices, laboratories and farms, many of whose operators do not know they are reachable from the internet (translated from German) ([BACS, 2026-11-10](https://www.bacs.admin.ch/de/warnung-kuehlanlagen-de)).
  779  
  780  **Detection:** on the controller, defrost, setpoint and account changes outside a maintenance window, and defrost duration, which Le Monde reports the attackers lengthened from one hour to eight (translated from French) ([Le Monde, 2026-10-12](https://www.lemonde.fr/economie/article/2026/10/12/journee-noire-dans-les-supermarches-francais-apres-une-cyberattaque-massive_6792763_3234.html)); in firewall, provider VPN or ISP logs, inbound connections to the management interface from addresses other than the contractor's. Midnight Blue says an attacker with code execution could hide the activity from any system logs ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)), and CSIRT Italia says to check actual temperatures and alarms with instruments independent of the supervision platform ([CSIRT Italia, 2026-11-04](https://www.acn.gov.it/portale/w/misure-urgenti-di-verifica-e-mitigazione-per-operatori-della-distribuzione-alimentare-e-della-filiera-del-freddo)).
  781  
  782  **Triage:** a defrost cycle is normal; BFMTV reports that installations can be programmed for two hours of defrost per 24 hours, whereas the reported attack is a continuous forced defrost at a 50-degree setpoint (translated from French) ([BFMTV, 2026-10-12](https://www.bfmtv.com/economie/consommation/la-temperature-est-montee-jusqu-a-50-degres-une-cyberattaque-contre-les-systemes-frigorifiques-provoque-la-destruction-de-produits-frais-dans-des-centaines-d-intermarche-et-de-super-u_AN-202610120327.html)).
  783  
  784  **Defender takeaway:** take any Danfoss AK-SM or AK-SC, Copeland xweb or Dixell xweb management interface off the internet and restore access only through a secure VPN or protected network, as CERT-FR advises ([CERT-FR, 2026-10-13](https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-012/)). For the AK-SM 800A, patching and Strict mode do not close the exposure: CCB calls updating, new passwords and Strict mode insufficient on their own ([CCB, 2026-11-12](https://ccb.belgium.be/advisories/warning-six-new-danfoss-vulnerabilities-refrigeration-controllers-risk-immediate-action)), while BSI asks operators to take internet-reachable devices offline and, on suspicion of compromise, to change all credentials (translated from German) ([BSI, 2026-11-17](https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-306525-1032.pdf?__blob=publicationFile&v=2)). The legacy AK-SM 800 and AK-SC 355 have no fix and accept documented default credentials (CVE-2026-127057); Danfoss says to move to the AK-SM 800A ([NCSC Switzerland, 2026-10-13](https://security-hub.ncsc.admin.ch/#/posts/13054); [Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-02/)).
  785  
  786  ## Update — 2026-10-14T03:44:00Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 289 words, lines 786-789
  790  ## Improvement — 2026-10-15T03:49:00Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 209 words, lines 790-793
  794  ## Update — 2026-10-18T03:33:00Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 343 words, lines 794-799
  800  ## Correction — 2026-10-19T04:06:00Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 318 words, lines 800-805
  806  ## Update — 2026-10-25T03:37:30Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 386 words, lines 806-811
  812  ## Update — 2026-11-02T03:47:57Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 236 words, lines 812-817
  818  ## Update — 2026-11-03T03:45:49Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 220 words, lines 818-821
  822  ## Update — 2026-11-04T03:30:36Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 263 words, lines 822-825
  826  ## Update — 2026-11-05T04:02:44Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 441 words, lines 826-833
  834  ## Update — 2026-11-06T03:44:30Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 359 words, lines 834-839
  840  ## Update — 2026-11-07T03:53:29Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 402 words, lines 840-847
  848  ## Update — 2026-11-10T03:42:41Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 421 words, lines 848-855
  856  ## Update — 2026-11-11T03:52:45Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 260 words, lines 856-861
  862  ## Update — 2026-11-14T03:55:09Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 314 words, lines 862-867
  868  ## Update — 2026-11-21T04:39:53Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 187 words, lines 868-871
  872  ## Improvement — 2026-11-22T14:59:41Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 47 words, lines 872-875
  876  ## Update — 2026-11-26T05:06:30Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 211 words, lines 876-881
  882  ## Update — 2026-11-29T14:50:05Z
  883  
  884  Midnight Blue has revised its report: it now lists the six pre-authentication flaws under CVE-2026-129713 (CVSS 9.8) and gives the affected range as all versions up to and including 5.4.0, saying that version 5.4.0, released after its first publication, still contains them, and that a working proof-of-concept exploit has since been developed for the pre-authentication flaw in its session-control component ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)). CISA's advisory ICSA-26-328-03 credits Carlo Meijer of Midnight Blue with reporting CVE-2026-129713 ([CISA, 2026-11-24](https://raw.githubusercontent.com/cisagov/CSAF/develop/csaf_files/OT/white/2026/icsa-26-328-03.json)), while Danfoss's own advisory does not tie the CVE to the six ([Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/)). The two disagree on privilege: Midnight Blue says the exploited application runs as root, Danfoss speaks of hypothetical code execution with web-server privileges. No Danfoss advisory confirms a firmware that closes the flaws, so taking the management interface off the internet remains the protection. On the French attribution, the statement that the determination's basis could not be established is Reuters' own, not the Paris prosecutor's ([Reuters via NBC News, 2026-11-09](https://www.nbcnews.com/world/france/france-supermarket-cyberattacks-iran-revolutionary-guard-corps-accused-rcna608354)).
  885  
  886  ## Update — 2026-12-11T04:45:10Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 158 words, lines 886-891
  892  ## Update — 2026-12-13T15:06:49Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 148 words, lines 892-899
  900  ## Update — 2026-12-20T15:28:34Z
  901  
  902  Danfoss's AK-SM 800A software page as of 2026-12-20 lists software version 5.5.2, which makes Strict session control the only supported mode and HTTPS the only communication ([Danfoss](https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/)). Danfoss's advisory DSA-2026-12-01 still says the flaw will be addressed in an upcoming 5.5.x version and does not say whether 5.5.2 closes CVE-2026-129713 or the six flaws Midnight Blue reports ([Danfoss, 2026-11-20](https://www.danfoss.com/en/service-and-support/coordinated-vulnerability-disclosure/danfoss-security-advisories/dsa-2026-12-01/)), and Midnight Blue says a working exploit exists for the flaw in the session-control component behind Strict mode ([Midnight Blue, 2026-11-11](https://www.midnightblue.nl/blog/multiple-rce-danfoss-aksm800a)), so moving to 5.5.2 is not a confirmed fix and the management interface stays off the internet.

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "Danfoss AK-SM/AK-SC, Copeland xweb and Dixell xweb refrigeration control
headline: "Danfoss AK-SM 800A: six[-unpatched-] pre-auth RCE flaws, {+no confirmed fix,+} Strict mode does not remove them; France blames IRGC"
@@ -7 +7,6 @@ summary: >
  [-Coopérative U, Intermarché and E. Leclerc confirmed a cyberattack on their refrigeration systems overnight on 11 to 12 October 2026, a-]{+A+} remotely forced defrost [-at-]{+hit+} hundreds of French [-stores, and-]{+supermarkets overnight+} on [-2026-11-09 France's foreign ministry-]{+11 to 12 October 2026, which France+}
  attributed[-that campaign, and only that campaign,-] to the Iranian unit Shahid [-Kaveh. More followed: more than 115-]{+Kaveh; later waves reached+} stores in at least six more [-countries and the first German shops on 2026-11-02, altered cold-room settings at three sites of the French blood service-]{+countries, including+}
{+  Switzerland, and,+} through a {+refrigeration+} supplier, [-and, per SRF on 2026-11-05, a Köniz butcher and three Volg stores in Switzerland.-]{+the French blood service.+} CERT-FR reports [-numerous compromises of-]{+compromised+} Danfoss AK-SM and [-AK-SC controllers and of-]{+AK-SC,+} Copeland xweb and
  Dixell [-xweb, and NCSC Switzerland rates the activity actively exploited. On 2026-11-11-]{+xweb controllers.+} Midnight Blue [-reported-]{+reports+} six pre-authentication [-remote-code-execution-]{+code-execution+} flaws in [-Danfoss-]{+every+} AK-SM 800A [-firmware; it now says they remain in every version-]{+firmware+}
  up to and including 5.4.0, [-lists them under CVE-2026-129713 and says-]{+with+} a working[-proof-of-concept-] exploit[-has been developed-] for [-the one in the session-control component behind Strict mode, while Danfoss published that CVE on 2026-11-20 (CVSS 9.3, an unauthenticated stack overflow in AK-SM 8xxA firmware 5.4.0 and earlier, fix only in an announced 5.5.x) and CVE-2026-127057 (CVSS 9.9, default credentials on every legacy AK-SC 355 and AK-SM 800,-]{+one;+} no[-fix), which-] Danfoss [-updated on 2026-11-30 and which now says it is aware of reports of active exploitation in the wild; CCB says updating, new passwords and Strict mode are insufficient,-]{+advisory confirms a fix,+} so removing internet exposure comes
  [-first, and BACS's statement of 2026-11-10 that updates fix the known flaws predates the report and does not cover the six. CISA added three older AK-SM 800A flaws (CVE-2023-25914, CVE-2023-25915 and CVE-2025-41450) to its exploited-vulnerabilities catalogue on 2026-11-25 without tying them to this campaign.-]{+first.+}
@@ -9 +14 @@ discovered_at: "2026-10-13T03:41:00Z"
updated_at: [-"2026-12-13T15:06:49Z"-]{+"2026-12-20T15:28:34Z"+}
@@ -29 +34 @@ cves:
    fixed: "none [-yet; Danfoss-]{+confirmed; DSA-2026-12-01+} announces a 5.5.x [-release that is not yet published"-]{+release, and Danfoss's software page lists 5.5.2 without saying it closes this flaw"+}
@@ -278,0 +284,4 @@ sources:
  {+- url: "https://www.danfoss.com/en/service-and-support/downloads/dcs/adap-kool-software/ak-sm-800a/"+}
{+    publisher: "Danfoss (AK-SM 800A software page)"+}
{+    date: null+}
{+    role: primary+}
@@ -530 +539 @@ actions:
… access only through a VPN or protected network, because no {+Danfoss advisory confirms a+} released AK-SM 800A [-firmware, 5.4.0 included,-]{+firmware that+} closes the pre-authentication flaws Midnight Blue [-reports,-]{+reports (5.4.0 does not),+} and a working exploit exists for at least one of …
@@ -751,0 +761,8 @@ updates:
  {+- at: "2026-12-20T15:28:34Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Danfoss's software page as of 2026-12-20 lists AK-SM 800A software 5.5.2, which makes Strict session control and+}
{+      HTTPS mandatory, while its advisory still names an upcoming 5.5.x as the fix and does not say 5.5.2+}
{+      closes the flaw, so no fix is confirmed.+}
{+    fields: [actions, body, cves, headline, sources, summary]+}
@@ -757 +774 @@ Coopérative U, Intermarché and E. Leclerc confirmed to AFP on 2026-10-12 a cyb
… unauthenticated stack overflow in AK-SM 8xxA firmware 5.4.0 and earlier, [-fixed only in-]{+with a fix announced for+} a [-coming 5.5.x,-]{+5.5.x release,+} without saying if it is one of the six ([Danfoss, …
@@ -867 +884 @@ Danfoss's advisory for the two 2023 flaws lists AK-SM 800A software below 3.3 as
… Danfoss speaks of hypothetical code execution with web-server privileges. No [-released-]{+Danfoss advisory confirms a+} firmware {+that+} closes the flaws, so taking the management interface off the …
@@ -881,0 +899,4 @@ Midnight Blue's working proof-of-concept exploit is for the pre-authentication f

{+## Update — 2026-12-20T15:28:34Z+}

{+Danfoss's AK-SM 800A software page as of 2026-12-20 lists software version 5.5.2, … (97 words, whole in the current state above) … not a confirmed fix and the management interface stays off the internet.+}

# S4#1
title: 'Swiss wastewater plant: office network compromised for months, found only through a file on a computer seized
  in Germany; whole office IT replaced, control system and backups untouched'
sources:
- url: https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542
  publisher: 20 Minuten (Flurin Pestalozzi), quoting the plant's manager
  date: '2026-12-03'
  role: primary
discovery_trace: 'first seen at: news-search (''Cyberangriff'', country CH, de, 2 d) 2026-12-03 03:36Z, 20 Minuten
  line without resolved URL → pivot: 20min.ch news sitemap https://www.20min.ch/sitemaps/de/news.xml (url read,
  grep ''klaeranlage'') gave the story URL → primary: 20 Minuten article, URL https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542
  (read with extract). Authorities (Kantonspolizei, fedpol, BACS) decline comment per the article, so no second
  source exists.'
summary: 'A Swiss wastewater treatment plant (operator, canton and location withheld at the manager''s request)
  says hackers

  penetrated its office network after months of attempts. The manager told 20 Minuten that the cantonal police warned
  the

  plant in mid-August 2026, after a file found on a computer seized in Germany pointed to an intrusion in Switzerland:
  Interpol

  informed fedpol, fedpol passed the notice to the cantonal police, which warned the plant. The investigations show
  the first

  attacks began months earlier without the plant noticing, so the plant did not detect the intrusion itself. The
  plant took the

  office network offline, was without its office IT for two weeks, and replaced the entire office IT including firewall
  and router;

  the manager puts the damage, with staff effort, at CHF 60,000 to 80,000. The control system (Leitsystem) and the
  backups stayed

  intact, and per the plant no data was stolen and no ransom was demanded. The entry point is still unclear: per
  the plant''s current

  knowledge the attack did not come through a browser, and the plant is now reviewing its digital interfaces to
  municipalities,

  suppliers and other operators, including maintenance interfaces that automatically dispatch a maintenance team,
  as a possible

  way in (a hypothesis the plant is checking, not a finding). Cantonal police, fedpol and BACS declined further
  comment. The

  public statement came about 3.5 months after the warning because the authorities'' first investigations had to
  finish first.

  Single source: the operator''s own account relayed by one outlet; the claims about data theft and absent ransom
  demands are the

  operator''s, not an authority''s.

  '
claims:
- text: The warning came from the cantonal police in mid-August after a suspicious file was found in Germany (plant
    manager's account)
  kind: claim
  owner: plant manager via 20 Minuten
  source_url: https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542
  passage: Die Warnung kam Mitte August von der Kantonspolizei, nachdem in Deutschland eine verdächtige Datei gefunden
    wurde.
- text: The notification chain ran Germany seizure to Interpol to fedpol to the cantonal police to the plant
  kind: claim
  owner: plant manager via 20 Minuten
  source_url: https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542
  passage: Interpol habe daraufhin das Bundesamt für Polizei (Fedpol) informiert.
- text: Investigations show the first attacks started months before the warning, unnoticed by the plant
  kind: claim
  owner: plant manager via 20 Minuten
  source_url: https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542
  passage: Die ersten Angriffe hatten bereits Monate zuvor begonnen, ohne dass der Betrieb etwas davon bemerkte.
- text: The plant had to replace its whole office IT including firewall and router; damage CHF 60,000 to 80,000
  kind: claim
  owner: plant manager via 20 Minuten
  source_url: https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542
  passage: Der Betrieb musste die gesamte Büro-IT ersetzen, darunter auch die Firewall und den Router.
- text: The control system stayed unaffected
  kind: claim
  owner: plant manager via 20 Minuten
  source_url: https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542
  passage: Das Leitsystem, über das die Kläranlage gesteuert wird, blieb hingegen verschont.
- text: No data stolen and no ransom demand, per the plant
  kind: claim
  owner: plant via 20 Minuten
  source_url: https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542
  passage: Nach Angaben des Betriebs wurden weder Daten gestohlen noch Lösegeldforderungen gestellt.
- text: How the attackers got into the office network is still unclear
  kind: fact
  owner: 20 Minuten
  source_url: https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542
  passage: Wie sich die Hacker Zugang zum Büronetzwerk verschafften, ist weiterhin unklar.
- text: The plant is checking whether a partner or maintenance interface was the entry point
  kind: claim
  owner: plant via 20 Minuten
  source_url: https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542
  passage: Der Betrieb prüft nun, ob die Hacker eine solche Verbindung als Einfallstor genutzt haben.
- text: Cantonal police, fedpol and the federal cybersecurity office gave no further information
  kind: fact
  owner: 20 Minuten
  source_url: https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542
  passage: Die zuständige Kantonspolizei, fedpol und das Bundesamt für Cybersicherheit können auf Anfrage keine
    weiteren Auskünfte zum Vorfall geben.
evidence:
- quote: Die Warnung kam Mitte August von der Kantonspolizei, nachdem in Deutschland eine verdächtige Datei gefunden
    wurde.
  attribution: 20 Minuten, summarising the plant manager's account
  source_url: https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542
- quote: Wie sich die Hacker Zugang zum Büronetzwerk verschafften, ist weiterhin unklar.
  attribution: 20 Minuten
  source_url: https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542
region_nexus: 'Switzerland: a Swiss wastewater treatment plant (canton and operator undisclosed), warned by a cantonal
  police via fedpol and Interpol'
primary_sector_nexus: 'direct-adjacent: Swiss wastewater infrastructure; most Swiss treatment plants are communal
  or inter-communal, but the article does not say who operates this one'
sector: water / wastewater (critical infrastructure), public-sector adjacent
cves: []
techniques: []
affected_products: []
entity_keys: []
new_entities:
- key: incident:swiss-wastewater-plant-office-network-intrusion-2026-08
  type: incident
  name: Swiss wastewater plant office-network intrusion (disclosed December 2026)
  aliases:
  - Cyberangriff auf Schweizer Kläranlage
  summary: A Swiss wastewater treatment plant says its office network was compromised for months and that a cantonal
    police warning in mid-August 2026, traced to a file found on a computer seized in Germany, revealed it; the
    entry point is unknown (20 Minuten, 2026-12-03).
relation_suggestions: []
verification: SINGLE-SOURCE-VICTIM
confidence: MEDIUM
novelty: new
extended_notes: 'Transferable points the source supports: (1) detection came from outside, through a law-enforcement
  chain (foreign seizure, Interpol, fedpol,

  cantonal police), months after the intrusion began: defenders of municipal utilities cannot count on their own
  telemetry having seen it and should know which

  cantonal police or BACS contact such a notice arrives through. (2) Office network and control system were separated
  well enough that the Leitsystem stayed

  untouched, and backups were intact. (3) The plant''s own working hypothesis is a partner or maintenance interface
  (automatic dispatch of maintenance teams,

  access for municipalities and suppliers); the source offers no technique, tool, actor or product, so no ATT&CK
  id is stated. Analyst reading, not source-stated:

  the useful hunt after a notice like this is a review of external partner and maintenance accounts and of edge
  firewall and router logs for the months before

  the warning, and a reset of credentials the office network held. Timing note: the warning is from mid-August,
  the first public statement is 2026-12-03,

  so the news is the disclosure and the lessons, not a fresh intrusion.

  '

# S1#1
title: 'NFS2ROOT CVE-2026-99362: Red Hat now ships a fixed RHEL 7 Extended Lifecycle Support kernel (RHSA-2026:107000
  and :107001, 2026-12-02); RHEL 6 and OpenShift CoreOS images still affected'
sources:
- url: https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json
  publisher: Red Hat Product Security (CVE record)
  date: '2026-12-02'
  role: primary
- url: https://access.redhat.com/errata/RHSA-2026:107000
  publisher: Red Hat (RHSA-2026:107000)
  date: '2026-12-02'
  role: corroborating
discovery_trace: 'first seen at: revision watch of slice.S1.md (changed advisory https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json,
  +7/-3 lines since 2026-12-02T1823Z-intel) → primary: Red Hat CVE record, URL https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json
  → errata: Red Hat, URL https://access.redhat.com/errata/RHSA-2026:107000'
summary: 'Red Hat''s CVE record for CVE-2026-99362 (the Linux kernel nfsd out-of-bounds write over NFSv4.1 and 4.2
  behind NFS2ROOT) gained its first RHEL 7 rows. It lists Red Hat Enterprise Linux 7 Extended Lifecycle Support
  as fixed by RHSA-2026:107000 (kernel-3.10.0-1160.172.1.el7) and, for the real-time channel, RHSA-2026:107001 (kernel-rt-3.10.0-1160.172.1.rt56.1324.el7),
  both released 2026-12-02. The errata page for RHSA-2026:107000 is a Critical kernel update whose fix list names
  the nfsd out-of-bounds write. The same record still lists RHEL 6 (kernel, extended lifecycle support cpe) and
  the OpenShift Container Platform 4 and 5 CoreOS images as Affected. The covered entry (as of its 2026-12-02 text)
  says RHEL 6, RHEL 7 extended lifecycle support and the OpenShift CoreOS images remain unfixed, so only the RHEL
  7 half of that sentence is out of date. Defender consequence: an RHEL 7 ELS host that exports NFS can now take
  a fixed kernel instead of relying only on the port 2049 restriction or the NFSv4.1/4.2 switch-off the entry already
  gives; the kernel update needs a reboot. No change in exploitation status: the entry''s existing wording (exploit
  private, no KEV listing) stands, and CVE-2026-99362 is still not in the CISA KEV catalogue version 2026.11.30
  read this run.

  '
claims:
- text: Red Hat's CVE record lists a fixed RHEL 7 Extended Lifecycle Support kernel, kernel-3.10.0-1160.172.1.el7
    (RHSA-2026:107000), released 2026-12-02
  kind: fact
  owner: Red Hat Product Security
  source_url: https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json
  passage: kernel-0:3.10.0-1160.172.1.el7
- text: RHSA-2026:107000 is a Critical kernel update for RHEL 7 Extended Lifecycle Support issued 2026-12-02 whose
    fix list names the nfsd out-of-bounds write CVE-2026-99362
  kind: fact
  owner: Red Hat
  source_url: https://access.redhat.com/errata/RHSA-2026:107000
  passage: 'kernel: kernel: Out-of-bounds write in nfsd via crafted SEQUENCE compound requests (CVE-2026-99362)'
- text: The same Red Hat record still lists RHEL 6 as Affected for the kernel package
  kind: fact
  owner: Red Hat Product Security
  source_url: https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json
  passage: '"product_name" : "Red Hat Enterprise Linux 6", "fix_state" : "Affected"'
- text: 'Red Hat''s own mitigation text for the flaw: disable the NFS server service if sharing is not required,
    restrict network access to port 2049 to trusted networks, or disable NFSv4.1 and NFSv4.2'
  kind: fact
  owner: Red Hat Product Security
  source_url: https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json
  passage: Disable the NFS server service if NFS sharing is not required on the system, restrict network access
    to port 2049 to trusted networks, or disable the NFSv4.1 and NFSv4.2 protocol versions on the NFS server.
evidence:
- quote: 'kernel: kernel: Out-of-bounds write in nfsd via crafted SEQUENCE compound requests (CVE-2026-99362)'
  attribution: Red Hat, RHSA-2026:107000
  source_url: https://access.redhat.com/errata/RHSA-2026:107000
region_nexus: global; Linux NFS servers, including RHEL 7 extended-support hosts that Swiss public-sector storage
  and file services may still run (no source names a Swiss host)
primary_sector_nexus: indirect
sector: public-sector
cves:
- CVE-2026-99362
techniques:
- T1190
affected_products:
- Red Hat Enterprise Linux 7 Extended Lifecycle Support (kernel, kernel-rt)
- Red Hat Enterprise Linux 6 (kernel, no fix listed)
- Red Hat OpenShift Container Platform 4 and 5 CoreOS images (no fix listed)
entity_keys:
- trend:nfs2root-linux-nfsd-cve-2026-99362
- product:linux-kernel
new_entities: []
relation_suggestions: []
verification: SINGLE-SOURCE-OTHER
confidence: HIGH
novelty: update-of:2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
borderline: true
borderline_reason: 'small delta on a covered entry: one more distribution family gets a fixed kernel; the fix status
  of RHEL 7 ELS is the only change, Red Hat is the sole (first-party) source and the entry''s mitigation advice
  is unchanged'
extended_notes: 'Revision-watch hit: the Red Hat record changed by +7/-3 lines since 2026-12-02T1823Z-intel, adding
  the two RHEL 7 ELS advisories (release_date 2026-12-02T00:00:00Z) and an expanded mitigation block (firewall-cmd
  rich-rule example restricting the nfs service to a trusted source). The mitigation text is Red Hat''s own and
  matches what the entry already says (port 2049 restriction, NFSv4.1/4.2 off). Red Hat''s statement in the same
  record: default RHEL configurations do not run or enable nfsd, so only hosts configured to export NFSv4.1 or 4.2
  shares are exposed.

  '
cve_table:
- cve: CVE-2026-99362
  product: Linux kernel nfsd (Red Hat RHEL 7 ELS kernel and kernel-rt)
  cvss: null
  epss: null
  kev: false
  exploited: no exploitation reported in the record read; the covered entry carries the private-exploit claim
  affected: RHEL 6 (kernel) and OpenShift 4/5 CoreOS images still Affected per Red Hat
  fixed: RHEL 7 ELS kernel-0:3.10.0-1160.172.1.el7 (RHSA-2026:107000) and kernel-rt-0:3.10.0-1160.172.1.rt56.1324.el7
    (RHSA-2026:107001), both 2026-12-02
  type: out-of-bounds write (CWE-787) in nfsd SEQUENCE handling
  vector: network, NFSv4.1/4.2 on TCP 2049
  auth: none
  source: https://access.redhat.com/hydra/rest/securitydata/cve/CVE-2026-99362.json

# S3#1
title: 'Microsoft Threat Intelligence confirms the SoftwareOK Q-Dir and DesktopOK compromise from its own telemetry:
  updater and package-manager paths ran the tampered build, a Python RAT (DeviceSync) plus a second native plugin
  backdoor followed'
sources:
- url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  publisher: Microsoft Threat Intelligence (Microsoft Security Research)
  date: '2026-12-03'
  role: primary
discovery_trace: 'first seen at: msft-ti probe (planner), URL https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  (feed stamp 2026-12-03T02:34Z, URL path 2026/12/02, JSON-LD datePublished 2026-12-03) → primary (no pivot needed);
  covered entry 2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat cites AhnLab ASEC as its primary'
summary: 'Microsoft Threat Intelligence, which says it investigated this software supply-chain compromise as of
  2026-11-09 (about two weeks before AhnLab ASEC''s public report that the covered entry carries), states that threat
  actors tampered with installers and updaters of Q-Dir and DesktopOK on SoftwareOK''s official download and update
  channel. This is a first-party endpoint-telemetry source independent of ASEC, and it resolves the open question
  in the covered entry: SoftwareOK''s release notes call the Q-Dir 12.84 and 12.85 alerts false positives, while
  Microsoft describes execution of the tampered build on real devices. Microsoft observed execution after a package-manager
  update to Q-Dir 12.83.0, after an older Q-Dir installation launched its updater, and from portable copies on synchronised
  folders, repositories and file shares; in the managed-deployment path the package ran silently without a user
  prompt. It says the upstream modification mechanism remains unconfirmed and that it has not attributed the activity
  to a named actor. The tampered outer installer launches the real utility as cover, fetches a portable Python 3.9
  runtime through a legitimate 7-Zip extractor, and runs a Python RAT that Microsoft names DeviceSync (the script
  self-identifies as VmBaseTool 5.17.6). Persistence is a current-user Run value plus a scheduled task disguised
  as Microsoft Edge, both relaunching the bundled interpreter at sign-in, so removing the utility does not remove
  the RAT. Command and control uses a WebSocket on a high TCP port over plain ws:// with application-layer AES-GCM
  and no TLS, a terminal handler that passes server-supplied commands to cmd.exe, and a plugin handler that runs
  server-supplied Python source in a child interpreter. Observed operator activity was discovery (ver, whoami /groups,
  ipconfig /all), a process check for ToDesk, and a PowerShell search of Python site-packages for AI and machine-learning
  tooling (ollama, vllm, langchain, llama_index, mlflow); Microsoft says this inventoried software and does not
  establish collection of models or training data. On some devices a separate native backdoor followed, launched
  through PowerShell from a temp or Public path, which loads its payload from an embedded buffer in memory and runs
  plugins through short-lived KKKD.PluginHost child processes that exchange modules and results with the parent
  over a named pipe. Microsoft''s Defender detection names for the installer carry a GlassWorm family label; the
  post draws no link to the GlassWorm campaign, so treat the label as a signature name only. The post gives no victim
  count, sector or geography.

  '
claims:
- text: Microsoft Threat Intelligence investigated the Q-Dir and DesktopOK supply-chain compromise as of 2026-11-09
  kind: fact
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: As of November 9, 2026, Microsoft Threat Intelligence investigated a software supply chain compromise
    affecting Q-Dir and DesktopOK
- text: Microsoft states the installers and updaters were tampered with on SoftwareOK's official download and update
    channel
  kind: claim
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: threat actors tampered with installers and updaters for these two third-party utilities on the vendor’s
    official SoftwareOK download and update channel
- text: Execution was observed after a package-manager update to Q-Dir 12.83.0 and after an older install's updater
    fetched the tampered build
  kind: fact
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: Microsoft observed execution after a package-manager updates to Q-Dir 12.83.0. An older Q-Dir installation
    also launched an updater that retrieved the tampered build.
- text: Portable copies on synchronised folders, repositories and file shares extended distribution
  kind: fact
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: Portable copies ran from synchronized folders, repositories, and file shares, extending distribution
    beyond the original download location.
- text: In the managed-deployment path the package ran silently without a user prompt
  kind: fact
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: In the managed-deployment path, the package ran silently without an additional user prompt.
- text: The upstream modification mechanism is unconfirmed
  kind: fact
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: the specific upstream modification mechanism remains unconfirmed
- text: Microsoft has not attributed the activity to a named actor
  kind: fact
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: Microsoft has not attributed this activity to a named threat actor.
- text: The altered installers silently install DeviceSync, a Python RAT
  kind: claim
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: silently installing DeviceSync, a Python-based remote access trojan (RAT)
- text: Closing or replacing the utility does not remove the threat because persistence relaunches the backdoor
    at sign-in
  kind: claim
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: Closing or replacing the utility does not remove the threat, due to persistence techniques allowing the
    backdoor to relaunch during Windows sign-in.
- text: On some devices a separate native backdoor with its own C2 and plugin execution was deployed
  kind: claim
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: On some devices, attackers also deployed a separate native backdoor that maintained its own C2 connections
    and supported plugin execution
- text: C2 application messages use AES-GCM but the transport is not TLS
  kind: fact
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: The recovered code applied Advanced Encryption Standard in Galois/Counter Mode (AES-GCM) to application
    messages, but the transport itself was not protected by Transport Layer Security (TLS).
- text: Discovery commands launched by the bundled Python runtime
  kind: fact
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: Endpoint telemetry showed the bundled DeviceSync Python runtime launch cmd.exe with commands including
    ver, whoami /groups, and ipconfig /all.
- text: A PowerShell task searched Python site-packages for AI and machine-learning tools
  kind: fact
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: A subsequent PowerShell task searched Python’s site-packages directories for AI and machine-learning
    tools.
- text: The native backdoor runs plugins through short-lived KKKD.PluginHost child processes
  kind: fact
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: To run a native plugin, it starts a short-lived child whose name begins with KKKD.PluginHost.
- text: A publisher signature on the embedded utility does not authenticate the surrounding installer
  kind: claim
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: a publisher signature on an embedded utility does not authenticate the surrounding installer or the components
    it downloads
- text: Microsoft recommends App Control for Business to restrict installers and portable runtimes in writable locations
  kind: claim
  owner: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
  passage: to restrict unapproved installers and interpreters, including portable runtimes in writable locations.
evidence:
- quote: threat actors tampered with installers and updaters for these two third-party utilities on the vendor’s
    official SoftwareOK download and update channel
  attribution: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
- quote: Closing or replacing the utility does not remove the threat, due to persistence techniques allowing the
    backdoor to relaunch during Windows sign-in.
  attribution: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
- quote: Microsoft observed execution after a package-manager updates to Q-Dir 12.83.0. An older Q-Dir installation
    also launched an updater that retrieved the tampered build.
  attribution: Microsoft Threat Intelligence
  source_url: https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/
region_nexus: global; no victim, sector or geography named in the post, no Swiss victim; Windows endpoints and software-distribution
  systems that carry Q-Dir or DesktopOK
primary_sector_nexus: 'indirect: admin and desktop utilities pushed through package managers, deployment shares
  and synchronised folders in any public-sector Windows estate'
sector: cross-sector
cves: []
techniques:
- T1195.002
- T1547.001
- T1053.005
- T1036.005
- T1059.006
- T1059.003
- T1105
- T1573.001
- T1071.001
- T1082
- T1033
- T1016
- T1057
- T1518
- T1620
affected_products:
- SoftwareOK Q-Dir (12.83.0 named by Microsoft as observed)
- SoftwareOK DesktopOK
entity_keys:
- incident:softwareok-q-dir-desktopok-tampered-installers-2026-11
- product:softwareok-q-dir
- product:softwareok-desktopok
new_entities:
- key: malware:devicesync-python-rat
  type: malware
  name: DeviceSync
  aliases:
  - VmBaseTool 5.17.6
  - Trojan:Python/VmBaseTool
  summary: Python-based remote access trojan Microsoft Threat Intelligence names DeviceSync, installed by the tampered
    Q-Dir and DesktopOK installers; the script self-identifies as VmBaseTool 5.17.6 (Microsoft, 2026-12-03).
relation_suggestions:
- subject: malware:devicesync-python-rat
  object: incident:softwareok-q-dir-desktopok-tampered-installers-2026-11
  basis: Microsoft states the altered files silently install DeviceSync, a Python-based RAT (Microsoft Threat Intelligence,
    2026-12-03)
verification: MULTI-SOURCE
confidence: HIGH
novelty: update-of:2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat
extended_notes: 'Delta for the covered entry: (1) independent first-party corroboration of ASEC''s report, with
  execution observed through the updater and package-manager paths (the entry holds SoftwareOK''s false-positive
  denial as an open contradiction; the Microsoft post does not address that denial); (2) Microsoft was investigating
  from 2026-11-09, so exposure may predate the covered entry''s 2026-10-28 hunt start only if earlier telemetry
  exists, which the post does not state; (3) a second-stage native backdoor on some devices means hosts cleaned
  of the Python RAT alone are not cleared; (4) the post gives no victim count and no fixed or clean installer version,
  so the covered entry''s hash-check advice still rests on SoftwareOK''s download page.

  Detection concepts (behaviour, from the source): process creation with parent lineage (outer installer named like
  Q-Dir spawning a 7-Zip extractor and a portable python.exe or pythonw.exe from a Microsoft-looking folder under
  ProgramData); Run-key and scheduled-task creation with Microsoft-style names that launch an interpreter at sign-in;
  cmd.exe children of that interpreter running ver, whoami /groups, ipconfig /all; PowerShell searching site-packages
  for ollama, vllm, langchain, llama_index, mlflow; PowerShell launching executables from a temp or Public path;
  processes whose name starts with KKKD.PluginHost; outbound non-TLS WebSocket traffic on high ports from python.exe.
  Benign lookalikes: legitimate Python on developer hosts (differentiate by path under ProgramData, parent being
  an installer, and the Run or task name), and the real Q-Dir outer files shipping under several file names (match
  by hash, check the signature of the file that actually runs).

  Microsoft supplies Defender XDR advanced-hunting queries (DeviceProcessEvents for the bundled interpreter, DeviceRegistryEvents
  for the Run value and task, AI-software discovery, native plugin workers); the post lists network indicators that
  were deliberately not reproduced here.

  '


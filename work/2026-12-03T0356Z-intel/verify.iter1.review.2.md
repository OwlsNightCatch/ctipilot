# review entries/2026-11-27/softwareok-q-dir-desktopok-tampered-installers-python-rat.md against da8f0270e6aceb54f1986382ce5f4c936b4e1097 for 2026-12-03T0356Z-intel: current state and every change whole; collapsed: evidence 2/4, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "SoftwareOK Q-Dir and DesktopOK: installers and updaters from the vendor's official channel tampered to install a Python RAT, on some devices a native backdoor"
    5  headline: "Q-Dir and DesktopOK tampered: Python RAT, then a native backdoor on some hosts; reinstalling removes neither"
    6  summary: >
    7    AhnLab ASEC and Microsoft Threat Intelligence report that Q-Dir and DesktopOK installers and updaters on SoftwareOK's
    8    official channel were tampered with to install a Python remote-access tool, which Microsoft names DeviceSync and
    9    which survives removal of the utility. Microsoft saw it run after package-manager updates, from an older installation's
   10    own updater and from portable copies, with a second native backdoor on some devices; neither source has found how
   11    the files were replaced and Microsoft names no actor. SoftwareOK's release notes call the alerts for Q-Dir 12.84
   12    and 12.85 false positives.
   13  discovered_at: "2026-11-27T04:41:00Z"
   14  updated_at: "2026-12-03T04:14:35Z"
   15  event_date: "2026-11-25"
   16  run_id: 2026-11-27T0355Z-intel
   17  priority: notable
   18  immediate_action: null
   19  tags: [supply-chain]
   20  regions: [global]
   21  sectors: []
   22  entities: ["incident:softwareok-q-dir-desktopok-tampered-installers-2026-11", "malware:devicesync", "product:softwareok-q-dir", "product:softwareok-desktopok"]
   23  techniques: [T1195.002, T1204.002, T1036.005, T1105, T1059.006, T1059.003, T1059.001, T1053.005, T1547.001, T1518.001, T1518, T1113, T1082, T1033, T1016, T1057, T1041, T1071.001, T1573.001, T1559]
   24  affected_products: ["SoftwareOK Q-Dir", "SoftwareOK DesktopOK"]
   25  cves: []
   26  sources:
   27    - url: "https://asec.ahnlab.com/en/96827/"
   28      publisher: "AhnLab ASEC"
   29      date: "2026-11-25"
   30      role: primary
   31    - url: "https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/"
   32      publisher: "Microsoft Threat Intelligence"
   33      date: "2026-12-03"
   34      role: corroborating
   35    - url: "https://www.softwareok.com/?seite=Freeware/Q-Dir/History"
   36      publisher: "SoftwareOK"
   37      date: "2026-11-21"
   38      role: corroborating
   39    - url: "https://www.softwareok.com/?seite=Freeware/DesktopOK/History"
   40      publisher: "SoftwareOK"
   41      date: "2026-11-26"
   42      role: corroborating
   43    - url: "https://www.softwareok.com/?Download=Q-Dir"
   44      publisher: "SoftwareOK"
   45      date: "2026-11-27"
   46      role: corroborating
   47  closed_sources: []
   48  evidence:
        … 2 evidence record(s) unchanged since da8f0270e6aceb54f1986382ce5f4c936b4e1097, lines 49-54
   55    - quote: "Microsoft observed execution after a package-manager updates to Q-Dir 12.83.0. An older Q-Dir installation also launched an updater that retrieved the tampered build."
   56      publisher: "Microsoft Threat Intelligence"
   57      source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/"
   58    - quote: "Closing or replacing the utility does not remove the threat, due to persistence techniques allowing the backdoor to relaunch during Windows sign-in."
   59      publisher: "Microsoft Threat Intelligence"
   60      source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/"
   61  verification: multi-source
   62  sourcing_note: "ASEC and Microsoft Threat Intelligence each report the tampering and the behaviour from their own analysis, and neither has found how the files were replaced. SoftwareOK's release notes are cited for release dates and for the vendor's own reading of the Windows alerts, which contradicts ASEC's account of Q-Dir 12.84 and 12.85."
   63  confidence: high
   64  references: []
   65  deep_dive: false
   66  deep_dive_category: null
   67  org_triage: null
   68  classification:
   69    reliability: B
   70    credibility: 1
   71  watchlist_hit: false
   72  actions:
   73    - "Inventory every Windows endpoint, package-manager source, deployment share and synchronised folder that installed, updated or held Q-Dir or DesktopOK since 2026-10-28, compare each installer's SHA-256 with the value on SoftwareOK's download page, and isolate any host with a bundled Python interpreter under ProgramData or a Run value or scheduled task that starts one, treating its credentials as stolen and checking it for a second native backdoor, because Microsoft says reinstalling the utility removes neither malicious component."
   74  updates:
   75  … 2026-11-29T14:52:53Z improvement: SoftwareOK's release notes attribute Q-Dir 12.84 and 12.85, two of the versions ASEC reports tampered, to false-positive Windows virus alerts, the 12.84 note adding that no virus was present, which contradicts ASEC's account.
   83    - at: "2026-12-03T04:14:35Z"
   84      run_id: 2026-12-03T0356Z-intel
   85      type: update
   86      summary: >
   87        Microsoft Threat Intelligence confirms from its own telemetry that tampered Q-Dir and DesktopOK
   88        installers and updaters ran on devices through package-manager updates, an older installation's
   89        updater and portable copies, installing a Python RAT it names DeviceSync and, on some devices, a
   90        separate native backdoor that reinstalling the utility does not remove.
   91      fields: [actions, body, classification, confidence, entities, evidence, headline, sources, sourcing_note, summary, techniques, title, verification]
   92  migrated_from: null
   93  ---
   94  
   95  AhnLab's ASEC reports that Q-Dir 12.83.0.0, 12.84.0.0 and 12.85.0.0 and DesktopOK 12.82.0.0 and 12.85.0.0 were replaced with tampered installers on SoftwareOK's official distribution path, that malicious files were also generated when installed copies updated, and that some downloads did not match the SHA-256 posted on the download page ([ASEC, 2026-11-25](https://asec.ahnlab.com/en/96827/)). Microsoft Threat Intelligence, investigating as of 2026-11-09, independently says threat actors tampered with installers and updaters on SoftwareOK's official download and update channel, and calls the upstream modification mechanism unconfirmed ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). ASEC has not identified how the files were replaced ([ASEC, 2026-11-25](https://asec.ahnlab.com/en/96827/)).
   96  
   97  The tampered installer runs the genuine, correctly signed utility as cover, downloads the legitimate 7-Zip console extractor and a package holding a Python runtime and a remote-access tool, and persists through a scheduled task, named to look like Edge, that runs the interpreter; the tool runs shell commands and Python code, transfers files, takes screenshots and compares running processes with 1,206 security-product names ([ASEC, 2026-11-25](https://asec.ahnlab.com/en/96827/)). Microsoft names it DeviceSync, adds a current-user Run value beside the task, says both relaunch the interpreter at sign-in, and has not attributed the activity to a named actor ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).
   98  
   99  ASEC gives no distribution window. SoftwareOK dates Q-Dir 12.83, 12.84 and 12.85 to 4, 13 and 21 November, and says its 12.84 and 12.85 updates answered false-positive virus alerts, the 12.84 note adding that no virus was actually present ([SoftwareOK, 2026-11-21](https://www.softwareok.com/?seite=Freeware/Q-Dir/History)). It dates DesktopOK 12.82 and 12.85 to 28 October and 19 November ([SoftwareOK, 2026-11-26](https://www.softwareok.com/?seite=Freeware/DesktopOK/History)); these dates bound only when the versions could first have reached users. Its Q-Dir download page carries no tampering notice as of 2026-11-27 ([SoftwareOK, 2026-11-27](https://www.softwareok.com/?Download=Q-Dir)).
  100  
  101  **Exposure:** any Windows endpoint on which the listed versions were installed or updated since 2026-10-28, the date of the earliest listed release ([SoftwareOK, 2026-11-26](https://www.softwareok.com/?seite=Freeware/DesktopOK/History)); it came from the download page, a package manager, an older installation's own updater or a portable copy on a synchronised folder or file share, in a managed deployment the package ran without a user prompt, and the same tampered binary appeared under several file names, so match copies by hash ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).
  102  
  103  **Detection:** software-inventory telemetry for the listed versions. In process, registry and scheduled-task telemetry, a bundled interpreter started by the installer, a Run value or a task, launching discovery shells (Windows version, group membership, network configuration), a remote-desktop process check and a PowerShell search of Python package directories for AI tooling; in network telemetry, egress from that interpreter over a WebSocket on a high TCP port in plain ws://, with encrypted messages but no TLS ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). Where a second native backdoor ran, PowerShell started it and it runs plugins in short-lived child workers talking to their parent over a named pipe ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).
  104  
  105  **Triage:** a valid publisher signature on a Q-Dir or DesktopOK executable does not clear a host: it covers the embedded utility, not the installer or what it downloads, so check the hash of the file that actually runs ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).
  106  
  107  **Defender takeaway:** treat every host that ran an affected installer or updater as compromised: isolate it, remove the Python tool and its startup entry, check separately for the native backdoor and rotate its credentials from a clean system, because reinstalling the utility removes neither; pull the affected packages from deployment shares, package-manager caches and synchronised folders ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).
  108  
  109  ## Improvement — 2026-11-29T14:52:53Z   … unchanged since da8f0270e6aceb54f1986382ce5f4c936b4e1097, 85 words, lines 109-112
  113  ## Update — 2026-12-03T04:14:35Z
  114  
  115  Microsoft Threat Intelligence, investigating as of 2026-11-09, describes the tampered build running on devices through three paths: after a package-manager update to Q-Dir 12.83.0, after an older Q-Dir installation launched an updater that retrieved the tampered build, and from portable copies on synchronised folders, repositories and file shares; in the managed-deployment path the package ran without a user prompt ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). It names the Python tool DeviceSync and says its persistence, a current-user Run value and a scheduled task, relaunches the packaged interpreter at sign-in, so closing or replacing the utility does not remove it ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).
  116  
  117  Observed operator activity was discovery (the Windows version, group membership and network configuration) and a process-list check for a remote-desktop application, followed by a PowerShell search of Python package directories for AI and machine-learning tooling, which Microsoft says inventoried software and does not establish collection of models or training data ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). On some devices a separate native backdoor followed, with its own command connections and plugin execution ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). Microsoft gives no victim count, sector or geography and has not attributed the activity to a named actor ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). Its Defender signature names for the installer and the Python payload carry the labels GlassWorm and VmBaseTool; the post draws no link between this activity and a GlassWorm campaign ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain da8f0270e6aceb54f1986382ce5f4c936b4e1097: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -4,2 +4,2 @@ kind: incident
title: [-"SoftwareOK:-]{+"SoftwareOK+} Q-Dir[-12.83 to 12.85 and DesktopOK 12.82-] and [-12.85-]{+DesktopOK:+} installers {+and updaters+} from the vendor's official [-site carried-]{+channel tampered to install+} a Python [-remote-access tool, ASEC says the update function may have been affected too, and reinstalling may not remove it"-]{+RAT, on some devices a native backdoor"+}
headline: [-"SoftwareOK Q-Dir-]{+"Q-Dir+} and DesktopOK [-installers carried a-]{+tampered:+} Python [-RAT; check hashes,-]{+RAT, then a native backdoor on some hosts;+} reinstalling [-may not remove it"-]{+removes neither"+}
@@ -7,5 +7,6 @@ summary: >
  AhnLab ASEC [-reports-]{+and Microsoft Threat Intelligence report+} that Q-Dir[-12.83.0.0 to 12.85.0.0-] and DesktopOK[-12.82.0.0 and 12.85.0.0-] installers [-distributed from-]{+and updaters on+} SoftwareOK's
  official [-site-]{+channel+} were tampered with [-and-]{+to+} install a Python remote-access [-tool that-]
[-  compares running processes with 1,206 security-product names. ASEC says copies updated through-]{+tool, which Microsoft names DeviceSync and+}
{+  which survives removal of+} the [-update-]
[-  function may be affected,-]{+utility. Microsoft saw it run after package-manager updates, from an older installation's+}
{+  own updater+} and {+from portable copies, with a second native backdoor on some devices; neither source+} has[-not-] found how
  the files were [-replaced.-]{+replaced and Microsoft names no actor.+} SoftwareOK's release notes [-publish no tampering notice and attribute-]{+call the alerts for+} Q-Dir 12.84
  and 12.85 [-to false-positive virus alerts on Windows, the 12.84 note adding that no virus was actually present.-]{+false positives.+}
@@ -13 +14 @@ discovered_at: "2026-11-27T04:41:00Z"
updated_at: [-null-]{+"2026-12-03T04:14:35Z"+}
@@ -21,2 +22,2 @@ sectors: []
entities: [-["incident:softwareok-q-dir-desktopok-tampered-installers-2026-11"]-]{+["incident:softwareok-q-dir-desktopok-tampered-installers-2026-11", "malware:devicesync", "product:softwareok-q-dir", "product:softwareok-desktopok"]+}
techniques: [T1195.002, T1204.002, T1036.005, T1105, T1059.006, {+T1059.003, T1059.001,+} T1053.005, {+T1547.001,+} T1518.001, {+T1518,+} T1113, T1082, [-T1041]-]{+T1033, T1016, T1057, T1041, T1071.001, T1573.001, T1559]+}
@@ -29,0 +31,4 @@ sources:
  {+- url: "https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/"+}
{+    publisher: "Microsoft Threat Intelligence"+}
{+    date: "2026-12-03"+}
{+    role: corroborating+}
@@ -50,3 +55,9 @@ evidence:
  {+- quote: "Microsoft observed execution after a package-manager updates to Q-Dir 12.83.0. An older Q-Dir installation also launched an updater that retrieved the tampered build."+}
{+    publisher: "Microsoft Threat Intelligence"+}
{+    source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/"+}
{+  - quote: "Closing or replacing the utility does not remove the threat, due to persistence techniques allowing the backdoor to relaunch during Windows sign-in."+}
{+    publisher: "Microsoft Threat Intelligence"+}
{+    source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/"+}
verification: [-single-source-]{+multi-source+}
sourcing_note: "ASEC[-is the only analyst-] and {+Microsoft Threat Intelligence each report+} the [-only source for the tampering,-]{+tampering and+} the behaviour {+from their own analysis,+} and {+neither has found how+} the [-versions; the malware.news copy of the post is an automated relay of it.-]{+files were replaced.+} SoftwareOK's release notes are cited for release dates and for the vendor's own reading of the Windows alerts, which contradicts ASEC's account of [-the same versions."-]{+Q-Dir 12.84 and 12.85."+}
confidence: [-medium-]{+high+}
@@ -59 +70 @@ classification:
  credibility: [-2-]{+1+}
@@ -62 +73 @@ actions:
  - "Inventory every Windows [-endpoint-]{+endpoint, package-manager source, deployment share and synchronised folder+} that [-installed or-]{+installed,+} updated {+or held+} Q-Dir or DesktopOK since 2026-10-28, compare each installer's SHA-256 with the value on SoftwareOK's download page, and isolate any host with a bundled Python interpreter under ProgramData or a {+Run value or+} scheduled task that [-runs-]{+starts+} one, treating its credentials as [-stolen,-]{+stolen and checking it for a second native backdoor,+} because [-ASEC-]{+Microsoft+} says[-simply uninstalling and-] reinstalling the [-program may not remove a Python RAT already installed."-]{+utility removes neither malicious component."+}
@@ -71,0 +83,9 @@ updates:
  {+- at: "2026-12-03T04:14:35Z"+}
{+    run_id: 2026-12-03T0356Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Microsoft Threat Intelligence confirms from its own telemetry that tampered Q-Dir and DesktopOK+}
{+      installers and updaters ran on devices through package-manager updates, an older installation's+}
{+      updater and portable copies, installing a Python RAT it names DeviceSync and, on some devices, a+}
{+      separate native backdoor that reinstalling the utility does not remove.+}
{+    fields: [actions, body, classification, confidence, entities, evidence, headline, sources, sourcing_note, summary, techniques, title, verification]+}
@@ -75 +95,3 @@ migrated_from: null
AhnLab's ASEC reports that Q-Dir 12.83.0.0, 12.84.0.0 and 12.85.0.0 and DesktopOK 12.82.0.0 and 12.85.0.0 were replaced with tampered installers on SoftwareOK's official distribution path, {+that malicious files were also generated when installed copies updated,+} and that[-the SHA-256 of-] some [-files downloaded from the official site-]{+downloads+} did not match the [-value-]{+SHA-256+} posted on[-its download page. ASEC says the evidence indicates malicious files were also generated during-] the [-update process of installed copies, a point it later hedges (users-]{+download page ([ASEC, 2026-11-25](https://asec.ahnlab.com/en/96827/)). Microsoft Threat Intelligence, investigating as+} of [-the-]{+2026-11-09, independently says threat actors tampered with installers and updaters on SoftwareOK's official download and+} update [-function "may have been affected"),-]{+channel,+} and [-that it-]{+calls the upstream modification mechanism unconfirmed ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). ASEC+} has not identified how the files were replaced ([ASEC, 2026-11-25](https://asec.ahnlab.com/en/96827/)).

{+The tampered installer runs the genuine, correctly signed utility as cover, downloads the legitimate 7-Zip console extractor and a package holding a Python runtime and a remote-access tool, and persists through a scheduled task, named to look like Edge, that runs the interpreter; the tool runs shell commands and Python code, transfers files, takes screenshots and compares running processes with 1,206 security-product names ([ASEC, 2026-11-25](https://asec.ahnlab.com/en/96827/)). Microsoft names it DeviceSync, adds a current-user Run value beside the task, says both relaunch the interpreter at sign-in, and has not attributed the activity to a named actor ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).+}
@@ -77 +99 @@ AhnLab's ASEC reports that Q-Dir 12.83.0.0, 12.84.0.0 and 12.85.0.0 and DesktopO
[-The tampered installer embeds the genuine, correctly signed-]{+ASEC gives no distribution window. SoftwareOK dates+} Q-Dir [-or DesktopOK executable-]{+12.83, 12.84+} and [-runs it from the public user folder so the program appears-]{+12.85+} to [-work. It then downloads the legitimate 7-Zip console extractor-]{+4, 13+} and [-a package holding a Python runtime-]{+21 November,+} and [-a remote-access tool, unpacks it under a Microsoft-looking folder in ProgramData-]{+says its 12.84+} and [-persists through a scheduled task, named to look like Edge, that runs-]{+12.85 updates answered false-positive virus alerts,+} the [-windowless Python interpreter. The tool runs shell commands and Python code, transfers files, takes screenshots and collects system information, and it compares running processes with a list of 1,206 security-product process names-]{+12.84 note adding that no virus was actually present ([SoftwareOK, 2026-11-21](https://www.softwareok.com/?seite=Freeware/Q-Dir/History)). It dates DesktopOK 12.82+} and [-sends the matches-]{+12.85+} to [-its server. ASEC does not describe the server protocol, names no malware family or actor,-]{+28 October+} and [-reads Chinese-language comments in the code-]{+19 November ([SoftwareOK, 2026-11-26](https://www.softwareok.com/?seite=Freeware/DesktopOK/History)); these dates bound+} only {+when the versions could first have reached users. Its Q-Dir download page carries no tampering notice+} as [-a hint ([ASEC, 2026-11-25](https://asec.ahnlab.com/en/96827/)).-]{+of 2026-11-27 ([SoftwareOK, 2026-11-27](https://www.softwareok.com/?Download=Q-Dir)).+}
@@ -79 +101 @@ The tampered installer embeds the genuine, correctly signed Q-Dir or DesktopOK e
[-ASEC gives no distribution window. SoftwareOK's release pages-]{+**Exposure:** any Windows endpoint on which the listed versions were installed or updated since 2026-10-28, the+} date [-Q-Dir 12.83 to 4 November, 12.84 to 13 November and 12.85 to 21 November-]{+of the earliest listed release+} ([SoftwareOK, [-2026-11-21](https://www.softwareok.com/?seite=Freeware/Q-Dir/History)), and say 12.84 and 12.85 were necessitated by-]{+2026-11-26](https://www.softwareok.com/?seite=Freeware/DesktopOK/History)); it came from the download page, a package manager, an older installation's own updater or+} a [-false-positive virus alert-]{+portable copy+} on [-Windows,-]{+a synchronised folder or file share, in a managed deployment+} the [-12.84 note adding that no virus was actually present ([SoftwareOK, 2026-11-21](https://www.softwareok.com/?seite=Freeware/Q-Dir/History)). The DesktopOK release page dates 12.82 to 28 October-]{+package ran without a user prompt,+} and[-12.85 to 19 November ([SoftwareOK, 2026-11-26](https://www.softwareok.com/?seite=Freeware/DesktopOK/History)). The release dates bound only when-] the [-listed versions could first have reached users, and SoftwareOK's Q-Dir download page carries no notice about tampering as of 2026-11-27 ([SoftwareOK, 2026-11-27](https://www.softwareok.com/?Download=Q-Dir)).-]{+same tampered binary appeared under several file names, so match copies by hash ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).+}
@@ -81 +103 @@ ASEC gives no distribution window. SoftwareOK's release pages date Q-Dir 12.83 t
[-**Exposure:** any Windows endpoint on which-]{+**Detection:** software-inventory telemetry for+} the listed [-versions were installed or updated since 2026-10-28; ASEC adds that other versions installed or updated while the tampered files were distributed may be affected. The installed program is-]{+versions. In process, registry and scheduled-task telemetry, a bundled interpreter started by+} the [-genuine signed one, so-]{+installer,+} a [-signature-]{+Run value or a task, launching discovery shells (Windows version, group membership, network configuration), a remote-desktop process+} check {+and a PowerShell search of Python package directories for AI tooling; in network telemetry, egress from that interpreter over a WebSocket+} on {+a high TCP port in plain ws://, with encrypted messages but no TLS ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). Where a second native backdoor ran, PowerShell started+} it [-passes; the check that finds the tampering is the installer's SHA-256 against the vendor page.-]{+and it runs plugins in short-lived child workers talking to their parent over a named pipe ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).+}
@@ -83 +105 @@ ASEC gives no distribution window. SoftwareOK's release pages date Q-Dir 12.83 t
[-**Detection:** software-inventory telemetry for the listed versions; in scheduled-task creation and process-creation telemetry,-]{+**Triage:**+} a [-task running-]{+valid publisher signature on+} a [-bundled Python interpreter from under ProgramData and an extractor tool started by an installer; and egress from that interpreter. After removal ASEC says to look for-]{+Q-Dir or DesktopOK executable does not clear a host: it covers the embedded utility, not+} the [-Python environment, scheduled tasks, related files and external connections.-]{+installer or what it downloads, so check the hash of the file that actually runs ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).+}
@@ -85 +107 @@ ASEC gives no distribution window. SoftwareOK's release pages date Q-Dir 12.83 t
**Defender takeaway:** treat every host that ran an affected installer or updater as compromised: isolate it, remove the {+Python+} tool and [-rotate-]{+its startup entry, check separately for+} the {+native backdoor and rotate its+} credentials [-used on it,-]{+from a clean system,+} because[-ASEC says uninstalling and-] reinstalling the utility [-may not remove-]{+removes neither; pull+} the [-remote-access tool.-]{+affected packages from deployment shares, package-manager caches and synchronised folders ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).+}
@@ -89,0 +112,6 @@ SoftwareOK's own release notes for Q-Dir 12.84 (13 November) and 12.85 (21 Novem

{+## Update — 2026-12-03T04:14:35Z+}

{+Microsoft Threat Intelligence, investigating as of 2026-11-09, describes the tampered build running on devices through three paths: after a package-manager update to Q-Dir 12.83.0, after an older Q-Dir installation launched an updater that retrieved the tampered build, and from portable copies on synchronised folders, repositories and file shares; in the managed-deployment path the package ran without a user prompt ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). It names the Python tool DeviceSync and says its persistence, a current-user Run value and a scheduled task, relaunches the packaged interpreter at sign-in, so closing or replacing the utility does not remove it ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).+}

{+Observed operator activity was discovery (the Windows version, group membership and network configuration) and a process-list check for a remote-desktop application, followed by a PowerShell search of Python package directories for AI and machine-learning tooling, which Microsoft says inventoried software and does not establish collection of models or training data ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). On some devices a separate native backdoor followed, with its own command connections and plugin execution ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). Microsoft gives no victim count, sector or geography and has not attributed the activity to a named actor ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). Its Defender signature names for the installer and the Python payload carry the labels GlassWorm and VmBaseTool; the post draws no link between this activity and a GlassWorm campaign ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).+}

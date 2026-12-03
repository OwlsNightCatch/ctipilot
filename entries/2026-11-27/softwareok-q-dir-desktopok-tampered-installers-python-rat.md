---
schema: 1
kind: incident
title: "SoftwareOK Q-Dir and DesktopOK: installers and updaters from the vendor's official channel tampered to install a Python RAT, on some devices a native backdoor"
headline: "Q-Dir and DesktopOK tampered: Python RAT, then a native backdoor on some hosts; reinstalling removes neither"
summary: >
  AhnLab ASEC and Microsoft Threat Intelligence report that Q-Dir and DesktopOK installers and updaters on SoftwareOK's
  official channel were tampered with to install a Python remote-access tool, which Microsoft names DeviceSync and
  which survives removal of the utility. Microsoft saw it run after package-manager updates, from an older installation's
  own updater and from portable copies, with a second native backdoor on some devices; neither source has found how
  the files were replaced and Microsoft names no actor. SoftwareOK's release notes call the alerts for Q-Dir 12.84
  and 12.85 false positives.
discovered_at: "2026-11-27T04:41:00Z"
updated_at: "2026-12-03T04:14:35Z"
event_date: "2026-11-25"
run_id: 2026-11-27T0355Z-intel
priority: notable
immediate_action: null
tags: [supply-chain]
regions: [global]
sectors: []
entities: ["incident:softwareok-q-dir-desktopok-tampered-installers-2026-11", "malware:devicesync", "product:softwareok-q-dir", "product:softwareok-desktopok"]
techniques: [T1195.002, T1204.002, T1036.005, T1105, T1059.006, T1059.003, T1059.001, T1053.005, T1547.001, T1518.001, T1518, T1113, T1082, T1033, T1016, T1057, T1041, T1071.001, T1573.001, T1559]
affected_products: ["SoftwareOK Q-Dir", "SoftwareOK DesktopOK"]
cves: []
sources:
  - url: "https://asec.ahnlab.com/en/96827/"
    publisher: "AhnLab ASEC"
    date: "2026-11-25"
    role: primary
  - url: "https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/"
    publisher: "Microsoft Threat Intelligence"
    date: "2026-12-03"
    role: corroborating
  - url: "https://www.softwareok.com/?seite=Freeware/Q-Dir/History"
    publisher: "SoftwareOK"
    date: "2026-11-21"
    role: corroborating
  - url: "https://www.softwareok.com/?seite=Freeware/DesktopOK/History"
    publisher: "SoftwareOK"
    date: "2026-11-26"
    role: corroborating
  - url: "https://www.softwareok.com/?Download=Q-Dir"
    publisher: "SoftwareOK"
    date: "2026-11-27"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Evidence indicates that malicious files were generated not only when users downloaded the programs directly from the official download page but also during the update process of previously installed legitimate programs."
    publisher: "AhnLab ASEC"
    source_url: "https://asec.ahnlab.com/en/96827/"
  - quote: "However, simply uninstalling and reinstalling the program may not remove a Python RAT that has already been installed."
    publisher: "AhnLab ASEC"
    source_url: "https://asec.ahnlab.com/en/96827/"
  - quote: "Microsoft observed execution after a package-manager updates to Q-Dir 12.83.0. An older Q-Dir installation also launched an updater that retrieved the tampered build."
    publisher: "Microsoft Threat Intelligence"
    source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/"
  - quote: "Closing or replacing the utility does not remove the threat, due to persistence techniques allowing the backdoor to relaunch during Windows sign-in."
    publisher: "Microsoft Threat Intelligence"
    source_url: "https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/"
verification: multi-source
sourcing_note: "ASEC and Microsoft Threat Intelligence each report the tampering and the behaviour from their own analysis, and neither has found how the files were replaced. SoftwareOK's release notes are cited for release dates and for the vendor's own reading of the Windows alerts, which contradicts ASEC's account of Q-Dir 12.84 and 12.85."
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "Inventory every Windows endpoint, package-manager source, deployment share and synchronised folder that installed, updated or held Q-Dir or DesktopOK since 2026-10-28, compare each installer's SHA-256 with the value on SoftwareOK's download page, and isolate any host with a bundled Python interpreter under ProgramData or a Run value or scheduled task that starts one, treating its credentials as stolen and checking it for a second native backdoor, because Microsoft says reinstalling the utility removes neither malicious component."
updates:
  - at: "2026-11-29T14:52:53Z"
    run_id: 2026-11-29T1406Z-audit
    type: improvement
    summary: >
      SoftwareOK's release notes attribute Q-Dir 12.84 and 12.85, two of the versions ASEC reports
      tampered, to false-positive Windows virus alerts, the 12.84 note adding that no virus was present,
      which contradicts ASEC's account.
    fields: [summary, sourcing_note, body]
  - at: "2026-12-03T04:14:35Z"
    run_id: 2026-12-03T0356Z-intel
    type: update
    summary: >
      Microsoft Threat Intelligence confirms from its own telemetry that tampered Q-Dir and DesktopOK
      installers and updaters ran on devices through package-manager updates, an older installation's
      updater and portable copies, installing a Python RAT it names DeviceSync and, on some devices, a
      separate native backdoor.
    fields: [actions, body, confidence, entities, evidence, headline, sources, sourcing_note, summary, techniques, title, verification]
migrated_from: null
---

AhnLab's ASEC reports that Q-Dir 12.83.0.0, 12.84.0.0 and 12.85.0.0 and DesktopOK 12.82.0.0 and 12.85.0.0 were replaced with tampered installers on SoftwareOK's official distribution path, that malicious files were also generated when installed copies updated, and that some downloads did not match the SHA-256 posted on the download page ([ASEC, 2026-11-25](https://asec.ahnlab.com/en/96827/)). Microsoft Threat Intelligence, investigating as of 2026-11-09, says threat actors tampered with installers and updaters on SoftwareOK's official download and update channel, and calls the upstream modification mechanism unconfirmed ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). ASEC has not identified how the files were replaced ([ASEC, 2026-11-25](https://asec.ahnlab.com/en/96827/)).

The tampered installer runs the genuine, correctly signed utility as cover, downloads the legitimate 7-Zip extractor and a package holding a Python runtime and a remote-access tool, and persists through a scheduled task, named to look like Edge, that runs the interpreter; it runs shell commands and Python code, transfers files, takes screenshots and compares running processes with 1,206 security-product names ([ASEC, 2026-11-25](https://asec.ahnlab.com/en/96827/)). Microsoft names it DeviceSync, adds a current-user Run value beside the task, says both relaunch the interpreter at sign-in, and has not attributed the activity to a named actor ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).

SoftwareOK dates Q-Dir 12.83, 12.84 and 12.85 to 4, 13 and 21 November, and says its 12.84 and 12.85 updates answered false-positive virus alerts, the 12.84 note adding that no virus was actually present ([SoftwareOK, 2026-11-21](https://www.softwareok.com/?seite=Freeware/Q-Dir/History)). It dates DesktopOK 12.82 and 12.85 to 28 October and 19 November ([SoftwareOK, 2026-11-26](https://www.softwareok.com/?seite=Freeware/DesktopOK/History)); these dates bound only when the versions could first have reached users. Its Q-Dir download page carries no tampering notice as of 2026-11-27 ([SoftwareOK, 2026-11-27](https://www.softwareok.com/?Download=Q-Dir)).

**Exposure:** any Windows endpoint on which the listed versions were installed or updated since 2026-10-28, the date of the earliest listed release ([SoftwareOK, 2026-11-26](https://www.softwareok.com/?seite=Freeware/DesktopOK/History)); it came from the download page, a package manager, an older installation's own updater or a portable copy on a synchronised folder or file share, in a managed deployment the package ran without a user prompt, and the same tampered binary appeared under several file names, so match copies by hash ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).

**Detection:** software-inventory telemetry for the listed versions. In process, registry and scheduled-task telemetry, the bundled interpreter, started by the installer, a Run value or a task, launching discovery shells (Windows version, group membership, network configuration), a remote-desktop process check and a PowerShell search of Python package directories for AI tooling; in network telemetry, egress from that interpreter over a WebSocket on a high TCP port in plain ws:// without TLS ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). Where a second native backdoor ran, PowerShell started it and it runs plugins in short-lived child workers talking to their parent over a named pipe ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).

**Triage:** a valid publisher signature on a Q-Dir or DesktopOK executable does not clear a host: it covers the embedded utility, not the installer or what it downloads, so check the hash of the file that actually runs ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).

**Defender takeaway:** treat every host that ran an affected installer or updater as compromised: isolate it, remove the Python tool and its startup entry, check for the native backdoor and rotate its credentials from a clean system, because ASEC says reinstalling may not remove the tool ([ASEC, 2026-11-25](https://asec.ahnlab.com/en/96827/)). Microsoft says reinstalling removes neither malicious component and that affected packages should leave deployment shares, package-manager caches and synchronised folders ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).

## Improvement — 2026-11-29T14:52:53Z

SoftwareOK's own release notes for Q-Dir 12.84 (13 November) and 12.85 (21 November), two of the versions ASEC reports tampered, say each update was necessitated by a false-positive virus alert on Windows, and the 12.84 note adds that it was performed solely for security reasons even though no virus was actually present ([SoftwareOK, 2026-11-21](https://www.softwareok.com/?seite=Freeware/Q-Dir/History)). The vendor's reading of those alerts contradicts ASEC's account; a Windows security alert on a SoftwareOK installer from that period is a lead to examine, not a false positive to dismiss.

## Update — 2026-12-03T04:14:35Z

Microsoft Threat Intelligence, investigating as of 2026-11-09, describes the tampered build running on devices through three paths: after a package-manager update to Q-Dir 12.83.0, after an older Q-Dir installation launched an updater that retrieved the tampered build, and from portable copies on synchronised folders, repositories and file shares; in the managed-deployment path the package ran without a user prompt ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). It names the Python tool DeviceSync and says its persistence, a current-user Run value and a scheduled task, relaunches the packaged interpreter at sign-in, so closing or replacing the utility does not remove it ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).

Observed operator activity was discovery (the Windows version, group membership and network configuration) and a process-list check for a remote-desktop application, followed by a PowerShell search of Python package directories for AI and machine-learning tooling, which Microsoft says inventoried software and does not establish collection of models or training data ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). On some devices a separate native backdoor followed, with its own command connections and plugin execution ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). Microsoft gives no victim count, sector or geography and has not attributed the activity to a named actor ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)). Its Defender signature names for the installer and the Python payload carry the labels GlassWorm and VmBaseTool; the post draws no link between this activity and a GlassWorm campaign ([Microsoft, 2026-12-03](https://www.microsoft.com/en-us/security/blog/2026/12/02/unpacking-the-softwareok-attack-chain-a-python-rat-and-native-backdoor/)).

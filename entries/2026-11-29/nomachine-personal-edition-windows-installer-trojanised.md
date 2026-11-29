---
schema: 1
kind: incident
title: "NoMachine Personal Edition 10.2.3 for Windows: the installer offered on an official download server from 2026-11-19 13:43 UTC to 2026-11-20 10:00 UTC was replaced with a trojanised, unsigned copy that adds a hidden Python environment and a hidden scheduled task; the vendor says its hosting provider was compromised and automatic updates were not affected"
headline: "NoMachine Personal Edition 10.2.3 Windows installer trojanised for about 20 hours on 19 and 20 November"
summary: >
  NoMachine says that between 2026-11-19 13:43 UTC and 2026-11-20 10:00 UTC the Windows installer of Personal Edition 10.2.3 on one
  of its download servers was replaced with a trojanised, unsigned copy, through a compromise at the hosting-provider level, whose
  mechanism it said on 2026-11-20 was under investigation. The copy unpacks a bundled Python environment and creates a hidden scheduled task that runs every minute; NoMachine
  says only that package was affected, automatic updates were not, and the safest remedy for an installed copy is reinstalling
  Windows.
discovered_at: "2026-11-29T04:36:00Z"
updated_at: null
event_date: "2026-11-19"
run_id: 2026-11-29T0355Z-intel
priority: routine
immediate_action: null
tags: [supply-chain]
regions: [global]
sectors: [technology]
entities: ["incident:nomachine-personal-edition-windows-installer-compromise-2026-11", "product:nomachine-personal-edition"]
techniques: [T1195.002, T1204.002, T1059.006, T1053.005, T1036.004, T1071.001]
affected_products: ["NoMachine Personal Edition"]
cves: []
sources:
  - url: "https://www.nomachine.com/SU11X00294"
    publisher: "NoMachine"
    date: "2026-11-20"
    role: primary
  - url: "https://www.nomachine.com/SU11X00295"
    publisher: "NoMachine"
    date: "2026-11-24"
    role: corroborating
  - url: "https://kb.nomachine.com/AR11X01397"
    publisher: "NoMachine"
    date: "2026-11-26"
    role: corroborating
  - url: "https://www.acn.gov.it/portale/w/supply-chain-attack-installer-malevolo-di-nomachine-personal-edition-per-windows-distribuito-attraverso-il-server-ufficiale-di-download"
    publisher: "CSIRT Italia (ACN)"
    date: "2026-11-24"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The compromise occurred at the hosting provider level rather than through vulnerabilities in NoMachine code itself."
    publisher: "NoMachine"
    source_url: "https://www.nomachine.com/SU11X00294"
  - quote: "automatic updates were not affected by this incident"
    publisher: "NoMachine"
    source_url: "https://www.nomachine.com/SU11X00295"
verification: single-source-victim
sourcing_note: >
  NoMachine is the disclosing party for its own distribution channel and its first advisory said the mechanism was under investigation. CSIRT Italia's
  bulletin restates the vendor's account and adds, in some cases, a second hidden scheduled task and an extra dropped file that the vendor pages do not list.
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: A
  credibility: 2
watchlist_hit: false
actions: []
updates:
  - at: "2026-11-29T14:53:34Z"
    run_id: 2026-11-29T1406Z-audit
    type: improvement
    summary: >
      CSIRT Italia lists, in some cases, a second hidden scheduled task with a browser-cache-service name
      and an extra dropped extractor, so the detection covers every hidden task the installer created.
    fields: [sourcing_note, body]
migrated_from: null
---

NoMachine reports that malicious actors modified the Windows installer of NoMachine Personal Edition 10.2.3, offered on one of its download servers between 2026-11-19 13:43 UTC and 2026-11-20 10:00 UTC; the compromise happened at the hosting-provider level and not through a flaw in NoMachine code, and the mechanism is under investigation ([NoMachine, 2026-11-20](https://www.nomachine.com/SU11X00294)). The tampered installer is unsigned, unpacks a hidden password-protected archive with a bundled Python 3.9 environment into the NoMachine program folder, starts pythonw.exe from it and creates a hidden scheduled task, named like a Windows update service, that runs every minute ([NoMachine, 2026-11-20](https://www.nomachine.com/SU11X00294)). NoMachine describes the payload as a remote-access tool that can run commands with administrator rights and read, copy, change and delete files and view the screen ([NoMachine, 2026-11-26](https://kb.nomachine.com/AR11X01397)), says only this package was affected and automatic updates were not ([NoMachine, 2026-11-24](https://www.nomachine.com/SU11X00295)) and names no actor; CSIRT Italia restated the incident on 2026-11-24 ([CSIRT Italia, 2026-11-24](https://www.acn.gov.it/portale/w/supply-chain-attack-installer-malevolo-di-nomachine-personal-edition-per-windows-distribuito-attraverso-il-server-ufficiale-di-download)).

**Exposure:** Windows computers that ran that installer after downloading it from NoMachine's site in those 20 hours; other editions and platforms, and installs delivered by the built-in updater, are outside it ([NoMachine, 2026-11-26](https://kb.nomachine.com/AR11X01397)). A python folder inside the NoMachine program folder, which NoMachine does not install, or a pythonw.exe process that returns after each sign-in with an administrator account, shows an installed copy ([NoMachine, 2026-11-26](https://kb.nomachine.com/AR11X01397)).

**Detection:** proxy or download logs and software inventory for that installer in the window; endpoint telemetry for a Python interpreter running from the NoMachine folder, a scheduled task with a Windows-update-like name that fires every minute, and network connections to a CDN host, including a websocket ([NoMachine, 2026-11-20](https://www.nomachine.com/SU11X00294)). The task is hidden from the Task Scheduler window, so rely on process and file telemetry ([NoMachine, 2026-11-26](https://kb.nomachine.com/AR11X01397)); CSIRT Italia lists, in some cases, a second hidden task with a browser-cache-service name and a 7-Zip extractor among the dropped files, so look for every hidden task the installer created rather than one name ([CSIRT Italia, 2026-11-24](https://www.acn.gov.it/portale/w/supply-chain-attack-installer-malevolo-di-nomachine-personal-edition-per-windows-distribuito-attraverso-il-server-ufficiale-di-download)).

**Triage:** NoMachine installs no python folder and its genuine installer carries NoMachine S.à r.l.'s digital signature, so either the folder or an unsigned installer separates the tampered copy from a normal install ([NoMachine, 2026-11-26](https://kb.nomachine.com/AR11X01397)).

**Defender takeaway:** check download and inventory records for that installer in the window; take any computer that ran it off the network, treat what was typed on it and the NoMachine connection passwords and SSH keys saved on it as exposed, change them from a clean machine and reinstall Windows as NoMachine advises, because removing the python folder is only a stop-gap ([NoMachine, 2026-11-26](https://kb.nomachine.com/AR11X01397)).

## Improvement — 2026-11-29T14:53:34Z

CSIRT Italia's bulletin lists hidden scheduled tasks created during installation, the update-like one and, in some cases, a second with a browser-cache-service name, and a 7-Zip extractor among the dropped files; neither appears on NoMachine's pages ([CSIRT Italia, 2026-11-24](https://www.acn.gov.it/portale/w/supply-chain-attack-installer-malevolo-di-nomachine-personal-edition-per-windows-distribuito-attraverso-il-server-ufficiale-di-download)). A check for the single update-like task name can miss an infected host.

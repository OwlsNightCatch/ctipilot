---
schema: 1
kind: threat
title: "Lupovis: a crew's server files show a domain-admin-to-Rhysida intrusion with data upload, deleted backups and GPO launch"
headline: "Rhysida crew's own files show data upload, Defender and Sophos killed, backups deleted, GPO launch"
summary: >
  A ransomware crew's own server files show an intrusion at a US car dealership group. The crew queued 807 GB for
  upload, killed Defender and Sophos, deleted backups and launched Rhysida through services and Group Policy.
discovered_at: "2027-01-02T04:39:03Z"
updated_at: null
event_date: "2026-12-20"
run_id: 2027-01-02T0355Z-intel
priority: notable
immediate_action: null
tags: [ransomware, organized-crime]
regions: [us]
sectors: [retail]
entities: ["actor:rhysida", "product:microsoft-active-directory", "product:microsoft-hyper-v", "product:microsoft-defender-antivirus"]
techniques: [T1078.002, T1053.005, T1572, T1090.001, T1003.002, T1003.003, T1003.006, T1518.001, T1685, T1068, T1489, T1021.002, T1569.002, T1490, T1484.001, T1567.002, T1486]
affected_products: []
cves: []
sources:
  - url: "https://www.lupovis.io/blog/dealership-domain-admin-to-rhysida-ransomware-kill-chain"
    publisher: "Lupovis"
    date: "2027-01-01"
    role: primary
closed_sources: []
evidence:
  - quote: "We cannot show from these files whether encryption completed on every target."
    publisher: "Lupovis"
    source_url: "https://www.lupovis.io/blog/dealership-domain-admin-to-rhysida-ransomware-kill-chain"
verification: single-source
sourcing_note: "Single source: Lupovis analysis of files from the crew's server. The victim is not named and no second account was found."
confidence: medium
references: ["2026-12-27/rhysida-affiliate-built-its-intrusion-framework"]
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
surface_hit: false
actions: []
updates: []
migrated_from: null
---

A crew holding full control of a US car dealership group's domain worked from a Linux server with impacket through SOCKS proxies. SYSTEM scheduled tasks on a domain controller ran a PowerShell SOCKS proxy and a reverse SSH tunnel. The crew inventoried antivirus state, switched Defender off, stopped 23 security services and killed Defender and Sophos processes with a signed vulnerable kernel driver ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/dealership-domain-admin-to-rhysida-ransomware-kill-chain)). An uploader queued about 807 GB for an Azure Blob container, and its log shows a 674 MB database leaving on 20 December; how much more left is unknown ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/dealership-domain-admin-to-rhysida-ransomware-kill-chain)).

The crew then forced off virtual machines, deleted backup sets and launched the Rhysida encryptor as services on hypervisors, on whole server drives, on workstation profiles over SMB and through a startup script added to Group Policy. How the crew first got in, and whether encryption completed, are not in the files ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/dealership-domain-admin-to-rhysida-ransomware-kill-chain)).

**Exposure:** Windows domains where one account reaches servers, hypervisors and workstations. Tamper protection makes Defender ignore most of the crew's preference and policy changes; against its driver fallback, enable the vulnerable driver block list on servers too ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/dealership-domain-admin-to-rhysida-ransomware-kill-chain)).

**Detection:**

- Audit logs: a service install (System 7045, Security 4697) whose image path is `cmd.exe /c` running a batch file, followed by 7009 or 7000; 4698 for PowerShell tasks with `-ExecutionPolicy Bypass` from `C:\ProgramData`; 5136 on `gPCMachineExtensionNames` ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/dealership-domain-admin-to-rhysida-ransomware-kill-chain)).
- Process creation: `ssh.exe` started by PowerShell under SYSTEM on a domain controller; any binary run with `-d <path> -sr -nobg`, reported options of Rhysida's encryptor ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/dealership-domain-admin-to-rhysida-ransomware-kill-chain)).
- Network telemetry: `curl.exe` on a server sending PUT requests to `*.blob.core.windows.net` with `comp=block`, for hours ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/dealership-domain-admin-to-rhysida-ransomware-kill-chain)).
- Registry: `DisableAntiSpyware`, `DisableRealtimeMonitoring` or `DisableBehaviorMonitoring` set under `HKLM\SOFTWARE\Policies\Microsoft\Windows Defender` (the last two in `Real-Time Protection`), whatever sets them ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/dealership-domain-admin-to-rhysida-ransomware-kill-chain)).
- Audit logs: a new kernel-driver service (System 7045) or a driver load (Sysmon event 6) from `C:\Windows\Temp` or another user-writable path ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/dealership-domain-admin-to-rhysida-ransomware-kill-chain)).

**Triage:** an outbound SSH client on a domain controller has no normal cause, and Defender Operational event 5013 (tamper protection blocked a change) on a server means someone is trying to change protected settings ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/dealership-domain-admin-to-rhysida-ransomware-kill-chain)).

**Defender takeaway:** where this chain is found, reset the used account first, rotate `krbtgt` twice (replicating between), then reset every privileged and service account; remove the proxy and tunnel tasks and any planted startup script, bumping the policy version before any reboot ([Lupovis, 2027-01-01](https://www.lupovis.io/blog/dealership-domain-admin-to-rhysida-ransomware-kill-chain)).

---
schema: 1
kind: threat
title: "SynkLoader: a Teams message from a lookalike tenant, an MSI called 'PowerShell Cleaner', and a six-module toolkit whose fake lock screen harvests a password that its tunnel could use from the victim's IP"
headline: "SynkLoader pairs a fake Windows lock screen with a backconnect proxy, so a stolen password can be used from the victim's own address"
summary: >
  Expel documented SynkLoader on 2026-08-20, a loader delivered by a Microsoft Teams message from a company-styled
  onmicrosoft.com address that impersonates the target's own IT service desk and talks the user into installing an MSI
  hosted on Azure blob storage. Its six modules include a counterfeit Windows lock screen that harvests the password and
  a backconnect proxy. With both, Expel says, the operator can sign in to internal and external company systems without
  triggering alerts based on unknown addresses or geolocations. Expel assesses at low to medium confidence that the
  toolkit belongs to a ransomware group or an access broker.
discovered_at: "2026-08-24T09:13:00Z"
updated_at: "2026-12-31T04:47:44Z"
event_date: "2026-08-20"
run_id: 2026-08-24T0410Z-intel
priority: high
immediate_action: null
tags: [phishing, identity, infostealer, ransomware, organized-crime, cloud]
regions: [global, europe]
sectors: [public-sector, technology, finance]
entities:
  - malware:synkloader
techniques: [T1566.003, T1684.001, T1204.002, T1036.005, T1620, T1059.001, T1056.002, T1090, T1113, T1082, T1057, T1007, T1018, T1078, T1053.005, T1566.004, T1567.002]
affected_products: ["Microsoft Teams"]
cves: []
sources:
  - url: "https://expel.com/blog/synkloader-when-you-throw-in-everything-but-the-kitchen-sink/"
    publisher: "Expel"
    date: "2026-08-20"
    role: primary
  - url: "https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-29-Fake-IT-Support-Campaign-Delivers-SynkLoader-Variants-and-28-Extension-Cloud-Exfiltration.txt"
    publisher: "Palo Alto Networks Unit 42"
    date: "2026-12-29"
    role: corroborating
closed_sources: []
evidence:
  - quote: "The loader ships a long chain of attack tools, which bridge multiple separate programming languages, with some modules using as many as three programming languages at once."
    publisher: "Expel"
  - quote: "It can enable the threat actors to connect to internet services using the infected machine IP address, bypassing corporate IP allow-listing."
    publisher: "Expel"
  - quote: "When combined with the system password phishing model, threat actors can use the infected user’s username and password to log into both internal and external company systems, all without triggering alerts based on logins from unknown IPs or geolocations."
    publisher: "Expel"
  - quote: "Since our Dec. 9, 2026 TTI post on fake IT support scams, this wave deploys SynkLoader (nn.py) variants."
    publisher: "Palo Alto Networks Unit 42"
    source_url: "https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-29-Fake-IT-Support-Campaign-Delivers-SynkLoader-Variants-and-28-Extension-Cloud-Exfiltration.txt"
verification: multi-source
sourcing_note: >
  Expel found SynkLoader in its own incident work and reverse-engineered it; its ransomware or access-broker
  assessment is its own. Unit 42 later saw SynkLoader variants in intrusions at one organisation.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions:
  - "Restrict external and cross-tenant Microsoft Teams chat to an allow-list of federated domains, or disable it — the delivery depends on an unsolicited message from an outside tenant reaching an end user, and this is a tenant setting rather than a detection."
updates:
  - at: "2026-12-31T04:47:44Z"
    run_id: 2026-12-31T0355Z-intel
    type: update
    summary: >
      Unit 42 reports a fake IT-support campaign deploying SynkLoader variants: three confirmed intrusions
      at one organisation, with bulk upload of files to attacker storage in two.
    fields: [body, evidence, sources, sourcing_note, techniques, verification]
  - at: "2026-12-27T15:15:54Z"
    run_id: 2026-12-27T1406Z-audit
    type: correction
    summary: >
      Expel describes what the operators can do with a captured password and the tunnel, not a use it
      observed.
    fields: [body, headline, sourcing_note, summary, techniques, title]
migrated_from: null
---

Expel published an analysis on 2026-08-20 of **SynkLoader**, a loader it found on 2026-08-18 while investigating an endpoint-detection alert on a scheduled task in a client network, and for which it could find no prior public reference ([Expel, 2026-08-20](https://expel.com/blog/synkloader-when-you-throw-in-everything-but-the-kitchen-sink/)). The name is a play on its breadth — Expel describes it as an "everything but the kitchen sink" approach — and the reason it belongs in front of a public-sector defender is the delivery, not the tooling: the operator arrives over **Microsoft Teams**, from a `<username>@<company>.onmicrosoft.com` address (the default mail domain Microsoft 365 assigns a tenant), posing as the target's own **IT service desk** under a fabricated staff name, and persuades the user to download and install an MSI presented as a "PowerShell Cleaner" and hosted on Azure blob storage — giving the download the appearance of coming from Microsoft. That inverts the direction staff are trained to be suspicious in: the lure is not an external email but an internal-looking chat from support.

Six modules follow, and Expel notes the chain "ships a long chain of attack tools, which bridge multiple separate programming languages, with some modules using as many as three programming languages at once" ([Expel, 2026-08-20](https://expel.com/blog/synkloader-when-you-throw-in-everything-but-the-kitchen-sink/)). A **system profiler** loads a C# module carrying the name of a Microsoft Visual C++ runtime library, which exports functions to run PowerShell in memory through an embedded Python interpreter, and collects hostname, current user, privilege level, running processes, installed services, the Active Directory domain name and — the detail Expel leans on — a **count of AD-joined computers**. A **persistence module** is reached through a second fake-runtime-named DLL that maps libraries into memory without writing them to disk, and the way it installs its scheduled task is a deliberate evasion rather than an implementation detail: Expel documents it registering the task through the Task Scheduler **COM interface** rather than the command-line utility, specifically to sidestep behavioural detections that inspect command-line arguments or watch for the scheduled-task binary being invoked. That matters for hunting, because the usual high-value signal — a suspicious `schtasks` command line — is exactly what this build avoids producing. **PhishLocker** renders a counterfeit full-screen Windows lock screen to steal the user's system login credentials, going as far as retrieving the machine's real lock-screen background image from its own on-disk location and re-focusing itself to defeat Alt+Tab; Expel calls the missing background blur, which Windows applies when the password prompt has focus, the clearest giveaway; other mismatches showed only because its analysis system ran Windows 10 and the fake imitates Windows 11 ([Expel, 2026-08-20](https://expel.com/blog/synkloader-when-you-throw-in-everything-but-the-kitchen-sink/)). **TrafficRedirector** is a backconnect proxy using a protocol resembling HTTP CONNECT: it dials out to the operator, waits for an address and port, and then forwards traffic — which Expel states "can enable the threat actors to connect to internet services using the infected machine IP address, bypassing corporate IP allow-listing," and equally lets the operator reach internal services that only listen on the LAN. An **interactive shell** polls one endpoint for commands and posts results to another. A **screen-streaming module** written in Python connects outward rather than listening, compresses screenshots and forwards mouse and keyboard input into the live session — notably *not* a hidden-desktop implementation, so the activity would be visible to a logged-on user; Expel assesses from its unusually formal comments and the absence of any matching open-source project that it was likely AI-assisted.

The two halves that matter together are PhishLocker and TrafficRedirector. Expel's own framing: "When combined with the system password phishing model, threat actors can use the infected user's username and password to log into both internal and external company systems, all without triggering alerts based on logins from unknown IPs or geolocations" ([Expel, 2026-08-20](https://expel.com/blog/synkloader-when-you-throw-in-everything-but-the-kitchen-sink/)). A cleartext domain password is also worth more than a hash here because single sign-on turns it into access to federated applications, without the constraints of pass-the-hash or Kerberos relay. Expel assesses at low-to-medium confidence that the toolkit belongs to a ransomware group or an initial-access broker selling to one, resting that on the AD-computer count — which matters most to an actor whose profit scales with the size of the network it disrupts — and on the loader's resemblance to others previously used by such groups. Build timestamps place the components around late July 2026, and one module's debug path leaked the developer's local account name.

**Triage:** a real IT service desk contacting a user over Teams and asking them to install something is not unusual, which is what makes this work — the discriminators are tenant and provenance, not behaviour. Genuine internal support messages come from a sender inside the organisation's own verified domain, not from an `onmicrosoft.com` default-domain address belonging to a different tenant, and genuine software arrives through the organisation's own management or software-distribution channel rather than as an operator-supplied link to consumer-facing cloud storage. On the endpoint, an MSI that installs an embedded Python interpreter and DLLs bearing Visual C++ runtime names outside a legitimate application directory is the anomaly; the runtime names are the masquerade, so the signal is the location and the installing parent, not the filename. For the lock-screen module, the missing background blur behind the focused password prompt is the clearest giveaway, and the fake screen accepts any input as the password ([Expel, 2026-08-20](https://expel.com/blog/synkloader-when-you-throw-in-everything-but-the-kitchen-sink/)).

**Defender takeaway:** the strongest control here is a tenant configuration rather than a detection, because the chain depends on an unsolicited external Teams message reaching a user at all — restricting or disabling external and cross-tenant Teams chat removes the path Expel saw, and an allow-list of genuinely federated partner domains is usually workable. Where the message does land, the highest-value telemetry is not the MSI but the two later stages: an outbound, long-lived connection from a workstation that then carries inbound-initiated traffic to internal services is the proxy, and a successful interactive logon from an internal workstation's own address to systems that user has no history of reaching is the stolen password in use — which is exactly the case an unknown-location rule will not raise. Because the profiler enumerates AD domain and machine counts from a standard user context, an unusual burst of domain and host enumeration from a single workstation shortly after a Teams conversation with an external tenant is a good pivot.

## Update — 2026-12-31T04:47:44Z

Unit 42 reports a fake IT-support campaign, 20 November to 10 December, deploying SynkLoader variants: actors pose as help-desk staff over external chat and voice calls. Of three confirmed intrusions at one organisation, two ran the same azcopy upload of files with 28 extensions to attacker storage, about 43.8 GB on 27 November ([Unit 42, 2026-12-29](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-29-Fake-IT-Support-Campaign-Delivers-SynkLoader-Variants-and-28-Extension-Cloud-Exfiltration.txt)). Watch for python(w).exe in a random 9-character folder under %LOCALAPPDATA%, and azcopy.exe from Downloads with `--include-after` and a long extension list ([Unit 42, 2026-12-29](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-29-Fake-IT-Support-Campaign-Delivers-SynkLoader-Variants-and-28-Extension-Cloud-Exfiltration.txt)).

## Correction — 2026-12-27T15:15:54Z

Expel describes what the operators can do with a captured password and the tunnel, not a use it observed. The clearest sign of the fake lock screen is the missing background blur, on Windows 11 as well ([Expel, 2026-08-20](https://expel.com/blog/synkloader-when-you-throw-in-everything-but-the-kitchen-sink/)).

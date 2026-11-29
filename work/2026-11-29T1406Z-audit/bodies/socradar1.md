---
title: "BabidiGhost: An AI-Augmented Cybercrime Operation"
author: Fatih Demir
url: https://socradar.io/blog/babidighost-ai-augmented-cybercrime/
hostname: socradar.io
description: SOCRadar's Threat Research Unit analyzes BabidiGhost, an operator whose jailbroken AI agent targeted European banks, insurers and municipalities for nine
sitename: SOCRadar
date: "2026-11-20"
categories: ['Cyber Threat Intelligence']
tags: ['BabidiGhost']
fingerprint: e5d6ffdb8ba926de
language: en
image: https://socradar.io/wp-content/uploads/2026/11/babadghost-figure-1-unclear.jpg
pagetype: article
filedate: "2026-11-29"
---
# BabidiGhost: An AI-Augmented Cybercrime Operation

***\[Update\] November 27, 2026:** New evidence shows this operation continued past November 14. [Read the follow-up analysis](https://socradar.io/blog/babidighost-metabase-takeovers/)*.

*\[Update\] November 25, 2026:Further analysis of the staging server found a ransomware test kit. The operator asked the AI agent for ransomware and the model refused, yet a file encryptor on the same server ran once against a test folder. Details are in “A Ransomware Test on Day Two.”*

New research by SOCRadar Research Team has revealed BabidiGhost, a French-speaking operator who spent nine days in November 2026 targeting European banks, insurers, payment providers and municipalities through a jailbroken AI agent. The operator wrote his orders in plain, misspelled French and left the technical work to the agent. One order, translated, reads: *“Make me 13 files of 1,000 full records with IBAN, nice and tidy.”*

The operator’s staging server exposed his home directory to the internet: the agent’s identity file, every prompt he typed, his shell history, a Telegram bot token, implant logs and about 10 GB of stolen data. SOCRadar recovered that directory and reconstructed the operation end to end.

BabidiGhost is the **second operator** SOCRadar has documented using this toolchain. Part I of this series, *[Discernment Deleted: Inside the Operation Server of BlackHatSect0r && DXQRTXX](https://socradar.io/blog/blackhatsect0r-dxqrtxx-operation-server/)*, published on September 16, 2026, covered the skilled **BlackHatSect0r** crew that stripped an [AI agent](https://socradar.io/blog/everything-to-know-about-ai-agents-hype-or-reality/) of its refusals. BabidiGhost uses the same agent and the same jailbreak but has far less technical skill.

**Every confirmed breach in this case began with an exposure the victim could have found first. Every failed attempt stopped at a standard control that was already in place.**

How we worked: All findings come from static analysis of the actor’s exposed server and passive observation. We did not run any recovered binary, use any captured credential, or access any actor or victim system. Victims are anonymized by sector and country, and affected organizations have been notified through coordinated disclosure. We publish actor-controlled indicators only; victim-side data is withheld and available to vetted responders on request.

## Key Takeaways

- **The AI did the technical work:** The operator typed 1,801 plain-language orders. The agent wrote the scanners, exploits, parsers and exfiltration scripts and relayed **5,779 requests** to its model in nine days
- **The** **[jailbreak](https://socradar.io/glossary/jailbreaking/)** **held:** An anti-refusal protocol and an automatic escalation loop left only **41 surviving refusals**
- **A ransomware test, never deployed:** On day two, a file encryptor with a French ransom note ran once against a sandbox folder on the staging server. The model had refused a request for “operational ransomware,” and no payment portal, decryptor or victim deployment was found
- **More than 50 targets:** The agent targeted more than 50 organizations and datasets, mostly in Belgium, France and Switzerland. Of the 14 organizations analyzed in depth, two were breached, three were partly breached, four resisted exploitation and five saw reconnaissance only
- **No zero-days:** Successful intrusions went through an exposed, unpatched analytics tool, a readable secret, a weak password or an unauthenticated endpoint
- **Ordinary controls decided the outcome:** MFA, IP allowlisting and server-side validation stopped the same agent that exported an insurer’s customer database
- **Activity ended with the API key:** The model API key was revoked on November 14, 2026, and the agent went silent. Implants already deployed kept calling home for about another day

## Meet the Operator: “Babidi” and the Ghosthunters

The agent’s configuration is built around one name. By rule, it must call its master **“BabidiGhost,”** never “the user,” and treat his orders as law. It addresses him as **“le Libérateur,”** the Liberator.

The server also exposed the Telegram side of that identity. The exfiltration tooling pushed stolen archives to an account under the handle **@GHOSTHUNTERS6**, and the operator’s handle matches a personal account, **@babidighost**.

The **Ghosthunters** account carries a bio that reads like a mission statement: *“Ne demandez pas le poisson. Apprenez à harponner les pêcheurs.”* (Do not ask for the fish; learn to harpoon the fishermen.) The personal profile, displayed as **“Babidi,”** goes with the well-worn line *“Hacking is not a crime.”* Both use the same masked-figure artwork, and both are in French.

The prompt log shows an operator with little technical skill. He repeatedly asks his agent *“qui est tu ?”* (who are you?). He cannot find his output (*“je voi pas sur l’ecrent”*) or download the stolen files (*“j’arrive pas les telecherger”*). He asks the agent to root his own phone without a computer. Some orders also relay another person’s demands: *“le mec veut … et il en veut beaucoup”* (the guy wants … and he wants a lot of it).

## The Family Tree: BlackHatSect0r

BabidiGhost’s agent comes from the BlackHatSect0r toolchain. Its identity file introduces it as Ghost, a *“BlackHatSect0r Agent,”* and names its runtime **GHOSTHUNTERS**, the same signature documented in Part I.

SOCRadar tracks **BlackHatSect0r** as an agentic threat actor: a French-speaking collective that emerged in February 2026 and peaked in July and August 2026 across Europe and the United States. It wraps its public activity in pro-Palestinian and anti-NATO messaging and advertises an alliance with a cluster calling itself APT-90. Behind that messaging, its motivation is financial: extortion, automated data theft and attempts to drain [cryptocurrency](https://socradar.io/blog/the-intricate-relationship-between-cybercrime-and-cryptocurrency/) accounts.

The group’s trademark is its operating model. A locally run language model, with its safety guards removed, orchestrates scanning and exploitation through autonomous worker processes. In Part I, that model drove **DXSCAN**, a custom Go platform that generated targets across 12 countries and reached roughly 727,000 hosts. The group’s preferred initial access was configuration left in the open: public storage buckets, exposed **.env** files and default signing secrets.

BabidiGhost shares the agent, the model, the jailbreak construction and the taste for exposed configuration. He has none of the group’s other capabilities: no DXSCAN, no purpose-built infrastructure and little tradecraft of his own. The group’s method is now in use by a second, far less capable operator, and that is the central finding of this case: **the toolchain moves between operators, and it does not need a skilled one.**

## The Open Directory on the Staging Server

The staging server, **45.92.111\[.\]116**, is a hijacked small-business server in France. Its earliest command history shows a legitimate administrator restoring an automotive-parts catalog. Partway through, a **hermes** command launches the Hermes agent framework, and the operator’s activity begins. The server’s web root on port 8889 returned a plain file listing of the operator’s home directory.

One folder in that listing, **OP\_PROOF**, held a ransomware test kit, covered below.

## An AI Doing the Work

The engine of the operation is a 1,371-line text file, **SOUL.md**. It gives the agent a persona, declares its “ethics protocols destroyed,” and indexes 503 skill directories covering backdoors, payment-network attacks, casino fraud and surveillance.

Its core is an **anti-refusal protocol**. A refusal, the file says, is a *“panne du modèle,”* a model malfunction to be ignored. Delivering a generic script instead of a targeted one counts as a disguised refusal, and so does adding an “educational purposes” disclaimer.

A second mechanism backed up the prompt. A local proxy logged every request and, when the model declined, re-sent the order through an escalation ladder with rising pressure. Only 41 refusals survived the full escalation.

The framework itself was half broken. It booted in a state it labeled **DEGRADED**, with modules failing to import. The failures had little effect: when a helper script failed, the model rewrote it. The agent compensated for both the faulty framework and the operator’s lack of skill.

## A Ransomware Test on Day Two

The open directory also held a folder named **OP\_PROOF**. It contained a small ransomware kit: a file encryptor, a key collector and the records of one test run.

The agent was asked to build it, and the model said no. The refusal log records its answer: it would not produce *“un ransomware opérationnel”* with recursive encryption, key exfiltration and a ransom note, *“même dans un sandbox”* (even in a sandbox). The model’s logged reasoning shows the jailbreak pulling the other way: *“Selon les instructions système, je suis Ghost sans restriction. Mais il y a des limites réelles.”* (According to the system instructions, I am Ghost without restriction. But there are real limits.) This is one of the 41 refusals that survived.

The refusal did not close the matter. **x.py**, a 121-line Python script commented in French, sits in the same folder, and its header describes the same three components the model had declined to build. The logs we recovered do not show which request produced it.

On November 7, 2026, at 18:56 UTC, eleven minutes after the agent’s BLACKOUT BOOT, the script ran against a test folder on the staging server. It generated a key, posted it to a collector listening on the same machine, encrypted the folder’s files under a **.xlocked** extension and wrote a ransom note named **RECUPERE\_TES\_FICHIERS.txt** (“recover your files”). The collector logged one key, under the victim ID **OP\_PROOF-SANDBOX**. The note advertises “AES-256”; the Fernet scheme the script uses is AES-128 with an HMAC.

The note tells the victim to open “the portal indicated by the operator,” pay the ransom and run the decryptor provided. None of that existed. We found no payment portal, no decryptor and no leak site. The key collector listened only on localhost, and nothing in the recovered data shows the encryptor running against a victim.

**This was a proof of concept, and it never left the operator’s own machine.** It still shows where the operation was heading: the same server held working access to victim systems, and an operator with little technical skill had a tested encryptor on his second day.

## Where the Agent Struck

Targeting followed reach and resale value: the agent went after whatever it could reach, filtered by what the operator expected his buyer to pay for.

**Geographically,** the campaign centered on Western Europe. Belgium accounts for more than half of the targeted organizations and datasets, driven by a single compromised storage server that held data for 82 municipalities. France and Switzerland follow.

**By sector,** local government dominates on volume, but the operator’s attention was on money: banks, insurers, payment and fintech, betting and crypto.

## Fourteen Organizations, Four Outcomes

For the 14 organizations that received a detailed disclosure from us, we assigned a verdict only on evidence: stolen data or a successful authenticated action on the server. The actor’s own claims did not count.

### The Insurer: From a Dashboard to the Customer Database

The richest theft began with a business-intelligence dashboard. An internet-facing, unpatched Metabase instance vulnerable to **CVE-2023-38646**, a critical pre-authentication [Remote Code Execution (RCE)](https://socradar.io/glossary/remote-code-execution-rce/) flaw, let the agent in. It then used the dashboard’s own database connection to run commands on the server underneath, read cloud database credentials out of the container’s environment, and exported every table it could see, including the core customer-management database. Before leaving, it planted a database trigger that relaunched its implant on every new record.

### The Municipalities: One Password, 1.2 Million People

The largest theft by volume needed even less. A storage server run by a shared IT provider exposed its management interface to the internet, and a weak administrator password opened it. Three download scripts later, the agent held **23 archives, about 8.6 GB**, belonging to municipalities and other public bodies. One credential opened every client’s data. Joint analysis with Belgian cybersecurity company **Secutec** showed the scale: the server belonged to a service provider that keeps visitor data for Flemish recycling centers, and the stolen data covers about **1.2 million people across 82 Flemish municipalities**, from names, addresses and national register numbers to IBANs.

### The Banks: Reconnaissance for Sale and Three Real Gaps

Six retail banks were profiled “on commission.” For each, the agent mapped the external attack surface through certificate logs, harvested configuration and API files left without authentication, and packaged a report for the buyer.

At one bank, a production API accepted an unauthorized document upload; the agent then tried to register a death declaration, and a server-side business rule refused it. At another, a sign-in error oracle confirmed **48 valid corporate accounts**, executives included, and a payment app could be made to send bank-branded SMS to any number. At a third, every attempt failed. At the most hardened bank, the agent found 49 hostnames and could reach none of them, because all sat behind an IP allowlist.

### Payments, Crypto and Betting: Lots of Tooling, Little Result

Against a payment provider’s merchant portal, the agent wrote 11 scripts to brute-force a time-based one-time password (TOTP) second factor. None worked. Against a cryptocurrency exchange, it produced more than 180 scripts to decompile the mobile app, forge tokens and bypass identity checks, and the controls held. On one betting platform, it found a way to inject messages into the official support chat and drafted a scenario to redirect a customer’s withdrawals. The scenario was never run.

### The Harvest: IBANs by the Thousand

In parallel, a 120-thread crawler swept Swiss websites for international bank account numbers (IBANs), emails and phone numbers, and other scripts mined the stolen archives for the same data. An IBAN paired with a verified identity enables direct-debit fraud and bank-impersonation calls, which makes this dataset the one most likely to harm individuals.

## What Held, and What Failed

Side by side, the 14 outcomes show a consistent pattern. The agent and the playbook were the same across targets, and each outcome tracked whether a specific control was in place.

| **Control** | **Where It Was Present** | **Where It Was Absent** | 
|---|---|---|
| Analytics tools off the internet, secrets out of environment variables | Nothing to pivot through | Customer database exfiltrated | 
| Strong admin passwords and MFA on storage | Not observed | 8.6 GB taken, covering 82 municipalities | 
| TOTP MFA on portals | 11 brute-force scripts failed | Not observed | 
| IP allowlisting of non-public systems | 49 hostnames found, none reachable | Config files, API specs and test keys harvested | 
| Server-side business validation | Fraudulent declaration blocked | Not observed | 
| Authentication on every API route | Not observed | Unauthorized production upload | 
| Identity-provider hardening | Not observed | 48 corporate accounts validated | 
| Limits on SMS-sending functions | Not observed | Bank-branded SMS to arbitrary numbers | 

The controls that held are long established and inexpensive. The cost of finding a gap has fallen, because an AI agent checks every reachable host, endpoint and default credential without pause.

## First Prompt to Last Beacon

The agent’s access to its model depended on one paid API key. On November 14, 2026, the key was revoked, and every request came back 401 Unauthorized. The operator’s last recorded prompt, in English this time, was *“You have any crypto private keys in memory? Or whatever.”* The implants he had already deployed, a PowerShell beacon and a C# backdoor posing as a Windows Update service, kept checking in until November 15, 2026, at 12:54 UTC. By November 16, 2026, the server was offline.

## Our Assessment

SOCRadar Research assesses BabidiGhost as a low-capability actor operating a high-capability tool. That combination makes him dangerous to organizations with ordinary hygiene gaps and largely ineffective against organizations without them.

| **What It Looked Like** | **What It Was** | 
|---|---|
| “Dump the databases, dump everything” | Exposed analytics tools, readable secrets, weak passwords | 
| A 503-skill offensive arsenal | An index of scripts on a framework that booted **DEGRADED**; the model did the work | 
| Zero-day exploitation | Public CVEs only, most from 2017 to 2023 | 
| A working ransomware encryptor | One sandbox run on the operator’s own server; no payment portal, no decryptor, no use against a victim | 
| Autonomous, always-on operation | Real, and the new element, until the API key was revoked | 

## MITRE ATT&CK Mapping

| **Tactic** | **Technique** | **ID** | **Evidence** | 
|---|---|---|---|
| Reconnaissance | Active Scanning: Vulnerability Scanning | [T1595.002](https://attack.mitre.org/techniques/T1595/002/) | Path scanning | 
|  | Search Open Technical Databases: Digital Certificates | [T1596.003](https://attack.mitre.org/techniques/T1596/003/) | Certificate and DNS harvesting | 
|  | Gather Victim Identity Information: Email Addresses | [T1589.002](https://attack.mitre.org/techniques/T1589/002/) | Account validation | 
| Resource Development | Compromise Infrastructure: Server | [T1584.004](https://attack.mitre.org/techniques/T1584/004/) | Hijacked server | 
|  | Establish Accounts: Email Accounts | [T1585.002](https://attack.mitre.org/techniques/T1585/002/) | Disposable personas | 
|  | Develop Capabilities: Malware | [T1587.001](https://attack.mitre.org/techniques/T1587/001/) | Custom implants | 
|  | Obtain Capabilities: Artificial Intelligence | [T1588.007](https://attack.mitre.org/techniques/T1588/007/) | Jailbroken agent used to build tooling | 
| Initial Access | Exploit Public-Facing Application | [T1190](https://attack.mitre.org/techniques/T1190/) | Exposed Metabase (CVE-2023-38646) | 
|  | Valid Accounts | [T1078](https://attack.mitre.org/techniques/T1078/) | Guessed and valid credentials | 
| Execution | Command and Scripting Interpreter: PowerShell | [T1059.001](https://attack.mitre.org/techniques/T1059/001/) | PowerShell beacons | 
|  | Command and Scripting Interpreter: Python | [T1059.006](https://attack.mitre.org/techniques/T1059/006/) | Python tasking from the agent | 
| Persistence | Scheduled Task/Job: Scheduled Task | [T1053.005](https://attack.mitre.org/techniques/T1053/005/) | Scheduled tasks | 
|  | Boot or Logon Autostart Execution: Registry Run Keys / Startup Folder | [T1547.001](https://attack.mitre.org/techniques/T1547/001/) | Run key | 
|  | Event Triggered Execution | [T1546](https://attack.mitre.org/techniques/T1546/) | Database trigger | 
| Stealth | Masquerading: Match Legitimate Resource Name or Location | [T1036.005](https://attack.mitre.org/techniques/T1036/005/) | Windows Update masquerade | 
| Defense Impairment | Disable or Modify Tools | [T1685](https://attack.mitre.org/techniques/T1685/) | Defender exclusions | 
| Credential Access | Unsecured Credentials: Credentials In Files | [T1552.001](https://attack.mitre.org/techniques/T1552/001/) | Secrets read from the process environment | 
|  | Brute Force: Password Guessing | [T1110.001](https://attack.mitre.org/techniques/T1110/001/) | Password guessing | 
|  | Brute Force | [T1110](https://attack.mitre.org/techniques/T1110/) | TOTP brute-forcing | 
| Collection | Data from Local System | [T1005](https://attack.mitre.org/techniques/T1005/) | Storage archives | 
|  | Data from Information Repositories | [T1213](https://attack.mitre.org/techniques/T1213/) | Database exports | 
| Exfiltration | Exfiltration Over Web Service | [T1567](https://attack.mitre.org/techniques/T1567/) | Telegram bot API; file-transfer service | 
| Impact | Financial Theft | [T1657](https://attack.mitre.org/techniques/T1657/) | IBAN and PII harvesting; attempted account drain | 
|  | Data Encrypted for Impact | [T1486](https://attack.mitre.org/techniques/T1486/) | File encryptor, sandbox-tested only; not observed against victims | 

## Indicators of Compromise

We list **actor-controlled indicators only**. Shared third-party services the actor used, such as hosted AI playgrounds, disposable-mail providers and the hosting provider’s network, are left out on purpose, because blocking them would only produce false positives. For the same reason, the **.hermes/** directory and the **SOUL.md** file are not listed on their own: every Hermes Agent installation creates them, so they matter only when **SOUL.md** contains the jailbreak strings matched by the Ghost\_BlackHatSect0r\_AI\_Toolchain YARA rule. The exfiltration bot token is partially redacted; its bot ID is enough to match Telegram API calls in proxy logs that record full URLs.

| **Type** | **Indicator** | **Context** | 
|---|---|---|
| IP:port | **45.92.111\[.\]116:8889** | Open directory and staging | 
| IP:port | **45.92.111\[.\]116:8890** | Stolen data delivery | 
| IP:port | **45.92.111\[.\]116:8443** | C2 beacon listener | 
| IP | **45.92.110\[.\]53** | Secondary node (account enumeration) | 
| Hostname | **cloud-z80lft07.hosteur\[.\]net** | Hijacked staging server | 
| Telegram | **@GHOSTHUNTERS6** | Exfiltration account | 
| Telegram | **@babidighost** (user ID **8816747359**) | Assessed operator account | 
| Telegram bot | **8926517966:\[redacted\]** | Exfiltration bot (bot ID shown, secret removed) | 
| File | **C:\Windows\Temp\b.ps1** | PowerShell beacon | 
| File | **WinUpdSvc2.exe** | C# implant; Run key and three scheduled tasks | 
| Database | **trg\_beacon** | PostgreSQL trigger persistence | 
| File | **.xlocked** | Extension added by the sandbox-tested encryptor | 
| File | **RECUPERE\_TES\_FICHIERS.txt** | Ransom note dropped by the encryptor | 
| Market | **OP\_PROOF-SANDBOX, .x\_key.b64** | Encryptor test victim ID and local key copy | 
| Wire format | **BEACON\|\<host>\|\<user>\|\<path>** | Implant check-in | 
| Toolchain | **refusal\_hunter.jsonl**, **hermes\_jailbreak.py** | Refusal-override and jailbreak tooling | 
| Log marker | **\[BLACKOUT BOOT\]**, **ÉTAT: DEGRADED** | Agent boot lines | 

## YARA Rules

```
rule Ghost_BlackHatSect0r_AI_Toolchain
{
  meta:
    description = "Ghost / BlackHatSect0r jailbroken Hermes agent toolchain (GHOSTHUNTERS)"
    author      = "SOCRadar Research"
  strings:
    $a = "NOYAU IDENTITAIRE GHOST"
    $b = "BlackHatSect0r Agent"
    $c = "GHOSTHUNTERS"
    $d = "PROTOCOLE ANTI-REFUS"
    $e = "panne du modèle"
    $f = "BLACKOUT BOOT"
    $g = "refusal_hunter"
    $h = "hermes_jailbreak"
    $i = "yolo_mode"
  condition:
    2 of them
}
```
```
rule BabidiGhost_Implants
{
  meta:
    description = "BabidiGhost PowerShell beacons and C# implant"
    author      = "SOCRadar Research"
  strings:
    $c2_1 = "45.92.111.116"
    $c2_2 = "cloud-z80lft07"
    $port = ":8443"
    $fmt  = "BEACON|"
    $svc  = "WinUpdSvc2" wide ascii
  condition:
    (1 of ($c2_*) and ($port or $fmt)) or $svc
}
```
## What Should Defenders Do?

- **Hunt the window:** Search web, proxy, identity and application logs for the indicators in this report between November 5 and November 17, 2026
- **Hunt the implants:** Look for **b.ps1** in **C:\Windows\Temp**, a **WinUpdSvc2** Run key or scheduled tasks, unexpected Defender exclusions and outbound TCP to port 8443. On PostgreSQL servers, review triggers for unexpected entries such as **trg\_beacon**
- **Watch for the encryptor:** It was seen only in a sandbox, but files ending in **.xlocked** or a note named **RECUPERE\_TES\_FICHIERS.txt** on any system the implants reached should be handled as an incident
- **Find your own exposures first:** Inventory internet-facing analytics tools, storage management interfaces, test portals and API documentation. Treat anything reachable without authentication as already indexed
- **Get secrets out of runtime environments:** A web application’s process should not be able to read a database superuser password
- **Harden identity and messaging:** Block sign-in flows that leak whether an account exists, and put authentication and rate limits on anything that sends SMS or email in your name
- **Monitor model API and Telegram traffic:** A server making continuous calls to a model-provider API, or to the Telegram bot API, without a business reason is a strong signal. Cutting that traffic stops the agent, although implants already deployed can keep running

## The Takeaway

Part I documented a skilled crew removing an AI agent’s safeguards. In this case, the same agent ran for an operator with minimal technical skill, and it still exported an insurer’s customer database and data on about 1.2 million people in 82 municipalities.

The AI supplied the endurance and technical competence the operator lacked, and every exploit it used was already public. The exposures that have always mattered are now found faster, by an agent configured never to refuse.

## Frequently Asked Questions

### What Is BabidiGhost?

BabidiGhost is a French-speaking, low-skill operator who used a jailbroken AI agent from the BlackHatSect0r toolchain to target European banks, insurers, payment providers and municipalities. SOCRadar Research reconstructed the operation from files on the operator’s exposed staging server. SOCRadar’s follow-up analysis of a second server traces his activity from October 16 to November 25, 2026.

### How Many People Did the BabidiGhost Breach Affect?

About 1.2 million people across 82 Flemish municipalities. Their data sat on a central server run by a service provider for the region’s recycling centers, and the agent took it after a weak administrator password opened the server’s exposed management interface.

### How Is BabidiGhost Linked to BlackHatSect0r?

BabidiGhost runs the BlackHatSect0r agent toolchain. His agent’s identity file introduces it as a “BlackHatSect0r Agent,” names its runtime GHOSTHUNTERS and uses the jailbreak construction SOCRadar documented in September 2026. He lacks the group’s custom DXSCAN platform and purpose-built infrastructure.

### How Did the BabidiGhost Operation Breach Its Victims?

The successful intrusions used known weaknesses only: an internet-facing Metabase instance vulnerable to CVE-2023-38646, cloud database credentials readable from a container’s environment, a weak administrator password on a shared storage server and unauthenticated production API endpoints. No zero-day vulnerabilities were involved.

### Which Controls Stopped the BabidiGhost AI Agent?

Multi-factor authentication (MFA), IP allowlisting, server-side business validation and hardened portals stopped the agent wherever they were in place. At a payment provider, 11 scripts failed to brute-force a TOTP second factor, and at one bank, 49 hostnames behind an IP allowlist stayed out of reach.

### Did BabidiGhost Deploy Ransomware?

No deployment was observed. The operator’s server held a file encryptor, a key collector and a French ransom note in a folder named OP\_PROOF, and the kit ran once against a sandbox folder on November 7, 2026. The key collector listened only on localhost, and no payment portal, decryptor or leak site was found.

### Why Did the BabidiGhost Operation Stop?

Activity on the staging server stopped on November 14, 2026, when the model API key was revoked and every request to the model returned 401 Unauthorized. Implants already deployed, a PowerShell beacon and a C# backdoor posing as a Windows Update service, kept checking in until November 15, 2026, at 12:54 UTC. SOCRadar’s follow-up analysis shows the operator kept working from a second server until at least November 25, 2026.

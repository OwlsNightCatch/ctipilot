# review entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md against a34395d0dccc3a5acd60aab2b8928286e7ff39fe for 2026-12-18T0355Z-intel: current state and every change whole; collapsed: sources 28/31, evidence 20/20, updates 12/13, sections 11/12 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "ARTEX: Microsoft reports Storm-0940, a China-state aligned actor, running an open-source multi-agent LLM penetration-testing framework against hundreds of organizations, with privileged cloud access in under three hours in some cases, and Expel sees the same infrastructure abuse Okta self-service registration"
    5  headline: "FBI: various actors run ARTEX against many sectors, government included; Microsoft now names six users"
    6  summary: >
    7    Microsoft reports that since at least September 2026 Storm-0940, a China-state aligned actor, has used ARTEX, an open-source
    8    multi-agent LLM penetration-testing framework, to automate scanning, password spraying and OAuth-application abuse against hundreds
    9    of organizations across many industries including government, reaching privileged cloud access in under three hours in several
   10    cases; Expel saw the same infrastructure create its own accounts through Okta self-service registration. Google Threat Intelligence
   11    Group and Mandiant report on 2026-10-31 that since late August they have seen ARTEX, PentAGI and CAIRN operated in incident-response
   12    cases, with ARTEX adopted by extortion groups and suspected PRC-nexus clusters whose victims include US government organizations, and
   13    that the original ARTEX repository was taken down in October while forks keep it in circulation. CrowdStrike and Recorded Future document
   14    another actor using the framework, and Seoul police referred a criminal group's leader to prosecutors on 2026-10-23 for extorting 38
   15    of more than 90 organizations, with the same framework according to BleepingComputer. Microsoft adds on 2026-11-06
   16    another cluster, the Cambodia-based, financially motivated Storm-3358 targeting financial organisations, and Check Point reads
   17    ten exposed operator consoles that show near-autonomous, opportunistic ARTEX campaigns. CERT-EU says AI-driven activity against the
   18    EU institutions it protects highly likely involved ARTEX. The FBI's FLASH of 2026-11-13 says a variety of actors have used ARTEX
   19    since at least August against sectors including financial services, government, technology and defense, and lists the observed
   20    techniques, among them cloud-trust and vendor-credential pivots, Kudu abuse and Active Directory credential theft. Microsoft's defender guide of 2026-11-25 widens its named ARTEX users
   21    to six, adding the North Korean clusters Onyx Sleet and Pearl Sleet and the clusters Crystal Typhoon and Salt Typhoon, says ThreatBook now
   22    sells an ARTEX Pro, and lists detections on the web server, in identity logs and on egress. Wiz shows that ARTEX and Cairn write a numeric intent ID into names they create in victim environments, ARTEX's drawn from a per-installation counter it does not reset by default, a hunt pivot, and Huntback's exposed console shows a Global Administrator takeover at a South Korean university.
   23  discovered_at: "2026-10-22T03:45:00Z"
   24  updated_at: "2026-12-18T04:46:55Z"
   25  event_date: "2026-10-21"
   26  run_id: 2026-10-22T0256Z-intel
   27  priority: notable
   28  immediate_action: null
   29  tags: [nation-state, espionage, identity, cloud, ai-abuse, china-nexus, north-korea-nexus]
   30  regions: [global]
   31  sectors: [public-sector]
   32  entities: ["actor:storm-0940", "actor:unc7228", "actor:storm-3358", "tool:artex", "tool:adaptixc2", "incident:connectwise-cloud-backup-skykick-app-credential-abuse-2026-10", "product:microsoft-entra-id", "product:okta", "actor:onyx-sleet", "actor:pearl-sleet", "actor:crystal-typhoon", "actor:salt-typhoon", "tool:cairn-exploitation-engine", "actor:o-unc-103", "actor:inception-cl-cri-1331"]
   33  techniques: [T1595, T1110.003, T1078, T1078.004, T1098.001, T1098.003, T1136.003, T1098.005, T1087.002, T1087.004, T1588.007, T1505.003, T1580, T1190, T1105, T1219, T1199, T1195, T1133, T1606.002, T1552.001, T1552.005, T1558.003, T1003.006, T1555, T1518.001, T1114.002, T1530, T1572, T1090.003, T1550.003, T1550.002, T1021.006, T1059.001, T1003.008, T1651, T1102.002, T1213.003, T1110.002, T1550.001]
   34  affected_products: ["Microsoft Entra ID", "Okta"]
   35  cves: []
   36  sources:
        … 28 sources record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 37-148
  149    - url: "https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/"
  150      publisher: "Okta Threat Intelligence"
  151      date: "2026-12-17"
  152      role: corroborating
  153    - url: "https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-15-ARTEX-use-in-CL-CRI-1331-activity.txt"
  154      publisher: "Palo Alto Networks Unit 42 (timely threat intel repository)"
  155      date: "2026-12-15"
  156      role: corroborating
  157    - url: "https://www.theregister.com/cyber-crime/2026/12/17/inception-joins-the-artex-hacking-party/5317534"
  158      publisher: "The Register"
  159      date: "2026-12-17"
  160      role: corroborating
  161  closed_sources: []
  162  evidence:
        … 20 evidence record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 163-223
  224  verification: multi-source
  225  sourcing_note: >
  226    The Storm-0940 and Storm-3358 attributions are Microsoft's from its own telemetry, UNC7228 and its
  227    overlap with Storm-0940 rest on Google Threat Intelligence Group and Mandiant's report alone, and
  228    Wiz states no method for its actor's overlap with Storm-0940 beyond an indicator table marking
  229    three addresses Microsoft attributes to that group. CrowdStrike and Recorded Future describe a
  230    different, financially motivated user of the framework, Seoul police's statements come through
  231    Yonhap and BleepingComputer, and the FBI's FLASH of 2026-11-13 consolidates the reports it cites.
  232  confidence: medium
  233  references:
  234    - "2026-10-18/connectwise-cloud-backup-skykick-m365-app-credential-abuse"
  235    - "2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries"
  236  deep_dive: false
  237  deep_dive_category: null
  238  org_triage: null
  239  classification:
  240    reliability: B
  241    credibility: 2
  242  watchlist_hit: false
  243  actions:
  244    - "In every Okta org that allows self-service registration, review the accounts created since 2026-10-13 and every Okta Verify enrollment on them, and remove self-created accounts that nobody provisioned."
  245  updates:
  246  … 2026-10-24T03:45:02Z improvement: Wiz Research independently reports an ARTEX-using actor overlapping with Storm-0940 against software vendors in October, and adds log signatures that mark the agent: source-map-then-route sequences, unsigned-JWT SSO probes and one-second-cadence spray bursts with a user agent per burst.
  254  … 2026-10-27T03:45:25Z update: Seoul police referred the leader of a criminal group to prosecutors on 2026-10-23 for stealing 8.2 million records from more than 90 organizations, hospitals and universities among them, and extorting 38; BleepingComputer reports that the group used ARTEX, so the framework is now documented in criminal extortion use as well as in Storm-0940's state-aligned activity.
  263  … 2026-11-01T03:29:45Z update: Google Threat Intelligence Group and Mandiant report that since late August they have seen ARTEX, PentAGI and CAIRN operated inside incident-response cases, with ARTEX adopted by extortion groups and suspected PRC-nexus clusters whose victims include US government organizations; they track the Wiz-observed ARTEX campaign as UNC7228, overlapping Storm-0940, and say the original ARTEX repository was taken down in October while forks keep spreading it. The agent's log signature is bursts of roughly 2 to 25 seconds, error-driven retries and, in one case, MySQL general-log changes likely intended to write JSP web shells.
  275  … 2026-11-07T03:50:15Z update: Microsoft reports that Storm-3358, a Cambodia-based, financially motivated cluster, has used ARTEX since October 2026 against financial organisations, pairing it with conventional scanners and installing the open-source remote access tools WISP, vshell and AdaptixC2; Check Point Research reads ten exposed operator consoles showing campaigns that run almost autonomously once a goal is set, and Microsoft says honeypots, decoys, tarpits and fake wins helped reduce the attack traffic reaching real assets.
  286  … 2026-11-08T14:11:58Z update: CERT-EU says it has observed AI-driven activity against the EU institutions that highly likely involved ARTEX and expects the framework's public forks to accelerate adoption; in Switzerland, the co-head of GovCERT at the Federal Office for Cybersecurity said no case of autonomous AI agents hacking someone had been reported to the office so far.
  295  … 2026-11-16T04:29:57Z update: The FBI's FLASH of 2026-11-13 says a variety of actors have used ARTEX since at least August against sectors including government, with more than 1,600 exposed consoles in early November. It lists the observed steps (cloud-trust and vendor-credential pivots, Kudu abuse, Active Directory credential theft, exfiltration preparation), the telemetry to check and the attack-surface hardening it recommends.
  305  … 2026-11-20T05:12:58Z update: The European Commission confirmed an AI-generated cyber campaign against its internal systems, which it says it detected on 2026-10-22, with its HR and medical-reimbursement systems disrupted for more than 10 days per POLITICO; only an anonymous EU official names ARTEX, POLITICO places CERT-EU's finding of ARTEX use at a different date, and no access vector is stated.
  314  … 2026-11-22T15:01:12Z improvement: Exposure by source: Microsoft ties ARTEX's speed-up to Microsoft 365 tenants whose applications already hold access, Wiz saw the sprays hit Entra and Okta sign-in, and Expel's case needed only Okta self-service registration.
  322  … 2026-11-26T05:05:00Z update: Microsoft's defender guide of 2026-11-25 names six ARTEX users, adding the North Korean clusters Onyx Sleet and Pearl Sleet and the clusters Crystal Typhoon and Salt Typhoon, says ThreatBook sells an ARTEX Pro, and lists web-server, identity and egress detections; ThreatBook's own release presents the commercial edition as its product, which GTIG's fork description does not state.
  330  … 2026-11-27T04:54:00Z update: Wiz shows that ARTEX writes a numeric intent ID from a per-installation counter it does not reset by default, and Cairn a per-project one, into AWS and Azure resource names, session names and comments, a pivot for hunting and linking activity; Wiz ties ARTEX-Harvester to more than a dozen organisations, Huntback's exposed console shows a Global Administrator takeover at a South Korean university, and DIVD's forensic report finds the same numbering in its own breach.
  339  … 2026-12-10T05:02:41Z update: The New York Times reported, citing US officials, that China-linked hackers most likely used ARTEX in US government intrusions, the FBI's National Crime Information Center and the Agriculture Department likely among them, relayed by Gulf News and The Next Web. SpyCloud Labs's analysis of exposed ARTEX operator servers confirms with high confidence the Agriculture Department among the victims and describes the chain: a tunnel from agency address space, Kerberoasting, an administrator-level Kubernetes client certificate and Bitbucket data theft.
  350  … 2026-12-13T15:12:59Z improvement internal: The sourcing note now says that Wiz states no method for its actor's overlap with Storm-0940 beyond an indicator table marking three addresses Microsoft attributes to that group, where before it said Wiz names no method at all, and the note was cut to two sentences of provenance.
  359    - at: "2026-12-18T04:46:55Z"
  360      run_id: 2026-12-18T0355Z-intel
  361      type: update
  362      summary: >
  363        Okta Threat Intelligence reports a likely PRC-aligned cluster, O-UNC-103, running ARTEX and similar
  364        frameworks against identity systems of US semiconductor and media firms, with identity-layer
  365        behaviours a defender can hunt. Palo Alto Networks Unit 42 ties ARTEX use to the Com-affiliated
  366        extortion brand Inception (CL-CRI-1331).
  367      fields: [entities, references, sources, techniques]
  368  migrated_from: null
  369  ---
  370  
  371  Microsoft Threat Intelligence reports that as early as September 2026 Storm-0940, a China-state aligned actor active since 2021, used the agentic penetration-testing framework ARTEX to automate attacks on hundreds of organizations across many industries, government and military among them; ARTEX is an open-source multi-agent LLM system that runs a penetration test from reconnaissance to exfiltration with little human involvement ([Microsoft, 2026-10-21](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)). Microsoft says ARTEX accelerated the abuse of compromised applications already granted access to Microsoft 365 tenants, and most targeting failed, yet several cases went from first targeting to privileged cloud access in under three hours ([Microsoft, 2026-10-21](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)).
  372  
  373  Expel saw Storm-0940 infrastructure scan a customer and, from 2026-10-13, abuse its Okta self-service registration with no ConnectWise application involved: the attacker created five accounts, enrolled Okta Verify on three of them about a minute after activation and ran a password spray that Okta ThreatInsight blocked ([Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)). Expel says the shared source address is its only link to Storm-0940, and the activity alone does not prove ARTEX was used ([Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)). CrowdStrike saw another actor use ARTEX against South Korean financial institutions from late September; Recorded Future tracks it as TAG-217 ([CrowdStrike, 2026-10-07](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/); [Recorded Future, 2026-10-16](https://www.recordedfuture.com/blog/tag-217-artex-south-korean-banks)).
  374  
  375  Wiz tracked an actor using ARTEX-associated tooling, overlapping with Storm-0940, against IT and software vendors in October 2026, focused on identity providers and Microsoft 365 integrations; most attempts failed and none of the techniques is novel ([Wiz, 2026-10-22](https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors)).
  376  
  377  **Exposure:** Microsoft 365 tenants with applications already granted access, whose abuse ARTEX sped up ([Microsoft, 2026-10-21](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)); Entra and Okta sign-in, which the sprays target ([Wiz, 2026-10-22](https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors)); and any Okta org with self-service registration enabled, where not using ConnectWise does not exclude exposure ([Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)).
  378  
  379  **Detection:** in every identity provider's authentication logs, bursts of failed logons and lockouts spread over many accounts; in the Okta system log, newly self-registered accounts that enrol Okta Verify and start single sign-on within minutes; and in the Entra audit log, credentials or certificates added to applications that nobody on your team created and any application that assigns itself a directory role ([Microsoft, 2026-10-21](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/); [Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)). A clean audit log is not proof of no access, because Microsoft Graph directory reads leave no Entra audit record ([Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)). In web access logs, Wiz points to source-map and OpenAPI downloads followed minutes later by calls to internal routes found only in those files, and in sign-in telemetry to a new user agent per burst at a one-second cadence ([Wiz, 2026-10-22](https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors)). Wiz also reports that ARTEX and Cairn write a numeric intent ID into names the agent creates (ARTEX `i<N>`, a per-installation counter unreset by default; Cairn `i001`, reset per project), visible in AWS role session names, SSM comments, tags and Azure resource names; pair it with an anchor ([Wiz, 2026-11-25](https://www.wiz.io/blog/agentic-offensive-frameworks-intent-ids-artex-cairn)).
  380  
  381  **Triage:** Python and curl user agents match common legitimate automation, so Expel treats them as supporting evidence only, and on the two ConnectWise applications Huntress reviewed, which call Graph with a .NET SDK, a Python user agent is the anomaly ([Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)).
  382  
  383  **Defender takeaway:** Expel's reading is that the framework adds speed, not a new vulnerability, so the levers are identity controls: least privilege on multi-tenant application permissions and consent grants, alerting on credential additions and privileged role assignments by applications, and a review of self-registered Okta accounts since 2026-10-13 ([Microsoft, 2026-10-21](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/); [Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)).
  384  
  385  ## Improvement — 2026-10-24T03:45:02Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 140 words, lines 385-388
  389  ## Update — 2026-10-27T03:45:25Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 227 words, lines 389-392
  393  ## Update — 2026-11-01T03:29:45Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 269 words, lines 393-398
  399  ## Update — 2026-11-07T03:50:15Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 278 words, lines 399-404
  405  ## Update — 2026-11-08T14:11:58Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 161 words, lines 405-408
  409  ## Update — 2026-11-16T04:29:57Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 460 words, lines 409-416
  417  ## Update — 2026-11-20T05:12:58Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 197 words, lines 417-420
  421  ## Improvement — 2026-11-22T15:01:12Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 57 words, lines 421-424
  425  ## Update — 2026-11-26T05:05:00Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 626 words, lines 425-434
  435  ## Update — 2026-11-27T04:54:00Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 421 words, lines 435-444
  445  ## Update — 2026-12-10T05:02:41Z   … unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, 237 words, lines 445-450
  451  ## Update — 2026-12-18T04:46:55Z
  452  
  453  Okta Threat Intelligence tracks an active cluster, O-UNC-103, that uses agentic offensive frameworks including ARTEX against a large number of organizations concentrated in the US semiconductor and media industries, and assesses it is likely aligned with the interests of the PRC ([Okta Threat Intelligence, 2026-12-17](https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/)). Okta notes that some of the cluster's TTPs and infrastructure are similar to CrowdStrike's reporting on VAPOR PANDA, but it clusters the activity on its own visibility and cannot attribute it to any entity ([Okta Threat Intelligence, 2026-12-17](https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/)). Okta adds that several IP addresses identified in Wiz's ARTEX research are also part of the O-UNC-103 cluster ([Okta Threat Intelligence, 2026-12-17](https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/)).
  454  
  455  Okta describes identity-layer behaviour. In one intrusion the attacker conducted reconnaissance and created fraudulent accounts over 36 hours before first access ([Okta Threat Intelligence, 2026-12-17](https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/)). Initial access most commonly came through compromised credentials for highly privileged accounts, such as API, service-account or session tokens, and Okta does not know how they were obtained, though it also saw compromises through misconfigurations such as unintended multifactor-authentication bypass conditions or broken access control in a targeted web application; in every intrusion event where an account password provided access, multifactor authentication was not required in policy ([Okta Threat Intelligence, 2026-12-17](https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/)). The agents sought further secrets, including reading OAuth client secrets for application integrations, which only a highly privileged Okta administrator can do, so the secrets add no access but give persistence if the credential used for initial access was identified and rotated ([Okta Threat Intelligence, 2026-12-17](https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/)). Okta also saw sessions that an agent established with one set of credentials on one operating system completed on a different operating system within a few seconds, and in several intrusions attempts to reach applications failed because the user was not assigned to them, which Okta calls a detection opportunity: an attempt to reach an unassigned application creates a System Log event, and repeated failures and application access at machine speed can form the basis of detections ([Okta Threat Intelligence, 2026-12-17](https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/)).
  456  
  457  Unit 42 tracks Inception (CL-CRI-1331), a Com-affiliated extortion brand, and says its use of ARTEX introduces the possibility that defenders who see ARTEX in their environment are dealing with a Com-affiliated extortion actor ([Unit 42, 2026-12-15](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-15-ARTEX-use-in-CL-CRI-1331-activity.txt)). Unit 42 told The Register it made the connection from stolen data posted to Inception's leak site and shared with the victim, with artifacts including user-agent strings matching ARTEX use, and that either Inception now uses ARTEX itself or partners with other ARTEX operators ([The Register, 2026-12-17](https://www.theregister.com/cyber-crime/2026/12/17/inception-joins-the-artex-hacking-party/5317534)). Unit 42 says Com-affiliated clusters typically gain initial access through vishing and phish kits tailored to victim login portals ([Unit 42, 2026-12-15](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-15-ARTEX-use-in-CL-CRI-1331-activity.txt)), but The Register reports that the threat hunters do not know whether the intruders in this case got in through a fake IT help-desk call or by using the framework to find and exploit vulnerabilities ([The Register, 2026-12-17](https://www.theregister.com/cyber-crime/2026/12/17/inception-joins-the-artex-hacking-party/5317534)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain a34395d0dccc3a5acd60aab2b8928286e7ff39fe: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -24 +24 @@ discovered_at: "2026-10-22T03:45:00Z"
updated_at: [-"2026-12-10T05:02:41Z"-]{+"2026-12-18T04:46:55Z"+}
@@ -32,2 +32,2 @@ sectors: [public-sector]
… "actor:storm-3358", "tool:artex", "tool:adaptixc2", "incident:connectwise-cloud-backup-skykick-app-credential-abuse-2026-10", "product:microsoft-entra-id", "product:okta", "actor:onyx-sleet", "actor:pearl-sleet", "actor:crystal-typhoon", "actor:salt-typhoon", [-"tool:cairn-exploitation-engine"]-]{+"tool:cairn-exploitation-engine", "actor:o-unc-103", "actor:inception-cl-cri-1331"]+}
… T1572, T1090.003, T1550.003, T1550.002, T1021.006, T1059.001, T1003.008, T1651, T1102.002, T1213.003, [-T1110.002]-]{+T1110.002, T1550.001]+}
@@ -148,0 +149,12 @@ sources:
  {+- url: "https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/"+}
{+    publisher: "Okta Threat Intelligence"+}
{+    date: "2026-12-17"+}
{+    role: corroborating+}
{+  - url: "https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-15-ARTEX-use-in-CL-CRI-1331-activity.txt"+}
{+    publisher: "Palo Alto Networks Unit 42 (timely threat intel repository)"+}
{+    date: "2026-12-15"+}
{+    role: corroborating+}
{+  - url: "https://www.theregister.com/cyber-crime/2026/12/17/inception-joins-the-artex-hacking-party/5317534"+}
{+    publisher: "The Register"+}
{+    date: "2026-12-17"+}
{+    role: corroborating+}
@@ -222,0 +235 @@ references:
  {+- "2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries"+}
@@ -345,0 +359,9 @@ updates:
  {+- at: "2026-12-18T04:46:55Z"+}
{+    run_id: 2026-12-18T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Okta Threat Intelligence reports a likely PRC-aligned cluster, O-UNC-103, running ARTEX and similar+}
{+      frameworks against identity systems of US semiconductor and media firms, with identity-layer+}
{+      behaviours a defender can hunt. Palo Alto Networks Unit 42 ties ARTEX use to the Com-affiliated+}
{+      extortion brand Inception (CL-CRI-1331).+}
{+    fields: [entities, references, sources, techniques]+}
@@ -427,0 +450,8 @@ SpyCloud Labs analysed exposed ARTEX operator servers and confirms with high con

{+## Update — 2026-12-18T04:46:55Z+}

{+Okta Threat Intelligence tracks an active cluster, O-UNC-103, that uses agentic offensive … (105 words, whole in the current state above) … research are also part of the O-UNC-103 cluster ([Okta Threat Intelligence, 2026-12-17](https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/)).+}

{+Okta describes identity-layer behaviour. In one intrusion the attacker conducted reconnaissance and … (223 words, whole in the current state above) … machine speed can form the basis of detections ([Okta Threat Intelligence, 2026-12-17](https://www.okta.com/blog/threat-intelligence/state-aligned-artex-operator-targets-chipmakers-and-newsmakers/)).+}

{+Unit 42 tracks Inception (CL-CRI-1331), a Com-affiliated extortion brand, and says its … (143 words, whole in the current state above) … by using the framework to find and exploit vulnerabilities ([The Register, 2026-12-17](https://www.theregister.com/cyber-crime/2026/12/17/inception-joins-the-artex-hacking-party/5317534)).+}

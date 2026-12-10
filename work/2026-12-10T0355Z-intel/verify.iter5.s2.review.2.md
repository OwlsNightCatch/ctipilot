# review entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md against 91098b5e37fa886adc72c0ab0830c5799de1c850 for 2026-12-10T0355Z-intel: current state and every change whole; collapsed: sources 25/28, evidence 20/20, updates 10/11, sections 10/11 (Read the file at those lines for any of them)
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
   24  updated_at: "2026-12-10T05:02:41Z"
   25  event_date: "2026-10-21"
   26  run_id: 2026-10-22T0256Z-intel
   27  priority: notable
   28  immediate_action: null
   29  tags: [nation-state, espionage, identity, cloud, ai-abuse, china-nexus, north-korea-nexus]
   30  regions: [global]
   31  sectors: [public-sector]
   32  entities: ["actor:storm-0940", "actor:unc7228", "actor:storm-3358", "tool:artex", "tool:adaptixc2", "incident:connectwise-cloud-backup-skykick-app-credential-abuse-2026-10", "product:microsoft-entra-id", "product:okta", "actor:onyx-sleet", "actor:pearl-sleet", "actor:crystal-typhoon", "actor:salt-typhoon", "tool:cairn-exploitation-engine"]
   33  techniques: [T1595, T1110.003, T1078, T1078.004, T1098.001, T1098.003, T1136.003, T1098.005, T1087.002, T1087.004, T1588.007, T1505.003, T1580, T1190, T1105, T1219, T1199, T1195, T1133, T1606.002, T1552.001, T1552.005, T1558.003, T1003.006, T1555, T1518.001, T1114.002, T1530, T1572, T1090.003, T1550.003, T1550.002, T1021.006, T1059.001, T1003.008, T1651, T1102.002, T1213.003, T1110.002]
   34  affected_products: ["Microsoft Entra ID", "Okta"]
   35  cves: []
   36  sources:
        … 25 sources record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 37-136
  137    - url: "https://spycloud.com/blog/artex-analysis-ai-driven-intrusion-and-targeting/"
  138      publisher: "SpyCloud Labs"
  139      date: "2026-12-03"
  140      role: corroborating
  141    - url: "https://gulfnews.com/world/americas/china-linked-hackers-used-ai-to-breach-us-government-agencies-reports-1.500771999"
  142      publisher: "Gulf News"
  143      date: "2026-12-05"
  144      role: corroborating
  145    - url: "https://thenextweb.com/news/artex-hackers-china-cia-fbi-breaches-nyt"
  146      publisher: "The Next Web"
  147      date: "2026-12-06"
  148      role: corroborating
  149  closed_sources: []
  150  evidence:
        … 20 evidence record(s) unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, lines 151-211
  212  verification: multi-source
  213  sourcing_note: >
  214    The Storm-0940 attribution and the target list are Microsoft's assessment from its own telemetry; Expel relays Microsoft for the
  215    attribution and links its own Okta observation to Storm-0940 only through a shared source address. CrowdStrike and Recorded
  216    Future describe a different, financially motivated user of the same framework. Wiz Research tracks an ARTEX-using actor that overlaps with Storm-0940 against software vendors from its own telemetry, and states the overlap without naming how it was established. Seoul police's statements are reported by Yonhap and BleepingComputer, and the ARTEX name for the system the police describe is BleepingComputer's. Wiz's intent-ID mechanism is its own reading of ARTEX and Cairn code and of victim logs, and it calls the numbers corroborating, not attributing; Huntback documents one intrusion from an operator's exposed files, with untested queries. Google Threat Intelligence Group and Mandiant describe their own incident-response telemetry; the UNC7228 designation and its overlap with Storm-0940 rest on that report alone, and its introduction lists ARTEX, Hexstrike and CAIRN while its observations list ARTEX, PentAGI and CAIRN. The Storm-3358 attribution and its tooling are Microsoft's from its own telemetry; Check Point does not name Storm-3358 and bases its operator picture on ten consoles that exposed their database. The FBI's FLASH of 2026-11-13 rests on the Akamai, Microsoft, GTIG and Mandiant, Censys, CrowdStrike, Zscaler, CERT-EU and Check Point reports it cites and does not say which of them supports each row of its technique table, so the table is read as the FBI's consolidation, not as independent telemetry.
  217  confidence: medium
  218  references:
  219    - "2026-10-18/connectwise-cloud-backup-skykick-m365-app-credential-abuse"
  220  deep_dive: false
  221  deep_dive_category: null
  222  org_triage: null
  223  classification:
  224    reliability: B
  225    credibility: 2
  226  watchlist_hit: false
  227  actions:
  228    - "In every Okta org that allows self-service registration, review the accounts created since 2026-10-13 and every Okta Verify enrollment on them, and remove self-created accounts that nobody provisioned."
  229  updates:
  230  … 2026-10-24T03:45:02Z improvement: Wiz Research independently reports an ARTEX-using actor overlapping with Storm-0940 against software vendors in October, and adds log signatures that mark the agent: source-map-then-route sequences, unsigned-JWT SSO probes and one-second-cadence spray bursts with a user agent per burst.
  238  … 2026-10-27T03:45:25Z update: Seoul police referred the leader of a criminal group to prosecutors on 2026-10-23 for stealing 8.2 million records from more than 90 organizations, hospitals and universities among them, and extorting 38; BleepingComputer reports that the group used ARTEX, so the framework is now documented in criminal extortion use as well as in Storm-0940's state-aligned activity.
  247  … 2026-11-01T03:29:45Z update: Google Threat Intelligence Group and Mandiant report that since late August they have seen ARTEX, PentAGI and CAIRN operated inside incident-response cases, with ARTEX adopted by extortion groups and suspected PRC-nexus clusters whose victims include US government organizations; they track the Wiz-observed ARTEX campaign as UNC7228, overlapping Storm-0940, and say the original ARTEX repository was taken down in October while forks keep spreading it. The agent's log signature is bursts of roughly 2 to 25 seconds, error-driven retries and, in one case, MySQL general-log changes likely intended to write JSP web shells.
  259  … 2026-11-07T03:50:15Z update: Microsoft reports that Storm-3358, a Cambodia-based, financially motivated cluster, has used ARTEX since October 2026 against financial organisations, pairing it with conventional scanners and installing the open-source remote access tools WISP, vshell and AdaptixC2; Check Point Research reads ten exposed operator consoles showing campaigns that run almost autonomously once a goal is set, and Microsoft says honeypots, decoys, tarpits and fake wins helped reduce the attack traffic reaching real assets.
  270  … 2026-11-08T14:11:58Z update: CERT-EU says it has observed AI-driven activity against the EU institutions that highly likely involved ARTEX and expects the framework's public forks to accelerate adoption; in Switzerland, the co-head of GovCERT at the Federal Office for Cybersecurity said no case of autonomous AI agents hacking someone had been reported to the office so far.
  279  … 2026-11-16T04:29:57Z update: The FBI's FLASH of 2026-11-13 says a variety of actors have used ARTEX since at least August against sectors including government, with more than 1,600 exposed consoles in early November. It lists the observed steps (cloud-trust and vendor-credential pivots, Kudu abuse, Active Directory credential theft, exfiltration preparation), the telemetry to check and the attack-surface hardening it recommends.
  289  … 2026-11-20T05:12:58Z update: The European Commission confirmed an AI-generated cyber campaign against its internal systems, which it says it detected on 2026-10-22, with its HR and medical-reimbursement systems disrupted for more than 10 days per POLITICO; only an anonymous EU official names ARTEX, POLITICO places CERT-EU's finding of ARTEX use at a different date, and no access vector is stated.
  298  … 2026-11-22T15:01:12Z improvement: Exposure by source: Microsoft ties ARTEX's speed-up to Microsoft 365 tenants whose applications already hold access, Wiz saw the sprays hit Entra and Okta sign-in, and Expel's case needed only Okta self-service registration.
  306  … 2026-11-26T05:05:00Z update: Microsoft's defender guide of 2026-11-25 names six ARTEX users, adding the North Korean clusters Onyx Sleet and Pearl Sleet and the clusters Crystal Typhoon and Salt Typhoon, says ThreatBook sells an ARTEX Pro, and lists web-server, identity and egress detections; ThreatBook's own release presents the commercial edition as its product, which GTIG's fork description does not state.
  314  … 2026-11-27T04:54:00Z update: Wiz shows that ARTEX writes a numeric intent ID from a per-installation counter it does not reset by default, and Cairn a per-project one, into AWS and Azure resource names, session names and comments, a pivot for hunting and linking activity; Wiz ties ARTEX-Harvester to more than a dozen organisations, Huntback's exposed console shows a Global Administrator takeover at a South Korean university, and DIVD's forensic report finds the same numbering in its own breach.
  323    - at: "2026-12-10T05:02:41Z"
  324      run_id: 2026-12-10T0355Z-intel
  325      type: update
  326      summary: >
  327        The New York Times reported, citing US officials, that China-linked hackers most likely used ARTEX
  328        in US government intrusions, the FBI's National Crime Information Center and the Agriculture
  329        Department likely among them, relayed by Gulf News and The Next Web. SpyCloud Labs's analysis of
  330        exposed ARTEX operator servers confirms with high confidence the Agriculture Department among the
  331        victims and describes the chain: a tunnel from agency address space, Kerberoasting, an
  332        administrator-level Kubernetes client certificate and Bitbucket data theft.
  333      fields: [body, sources, techniques]
  334  migrated_from: null
  335  ---
  336  
  337  Microsoft Threat Intelligence reports that as early as September 2026 Storm-0940, a China-state aligned actor active since 2021, used the agentic penetration-testing framework ARTEX to automate attacks on hundreds of organizations across many industries, government and military among them; ARTEX is an open-source multi-agent LLM system that runs a penetration test from reconnaissance to exfiltration with little human involvement ([Microsoft, 2026-10-21](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)). Microsoft says ARTEX accelerated the abuse of compromised applications already granted access to Microsoft 365 tenants, and most targeting failed, yet several cases went from first targeting to privileged cloud access in under three hours ([Microsoft, 2026-10-21](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)).
  338  
  339  Expel saw Storm-0940 infrastructure scan a customer and, from 2026-10-13, abuse its Okta self-service registration with no ConnectWise application involved: the attacker created five accounts, enrolled Okta Verify on three of them about a minute after activation and ran a password spray that Okta ThreatInsight blocked ([Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)). Expel says the shared source address is its only link to Storm-0940, and the activity alone does not prove ARTEX was used ([Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)). CrowdStrike saw another actor use ARTEX against South Korean financial institutions from late September; Recorded Future tracks it as TAG-217 ([CrowdStrike, 2026-10-07](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/); [Recorded Future, 2026-10-16](https://www.recordedfuture.com/blog/tag-217-artex-south-korean-banks)).
  340  
  341  Wiz tracked an actor using ARTEX-associated tooling, overlapping with Storm-0940, against IT and software vendors in October 2026, focused on identity providers and Microsoft 365 integrations; most attempts failed and none of the techniques is novel ([Wiz, 2026-10-22](https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors)).
  342  
  343  **Exposure:** Microsoft 365 tenants with applications already granted access, whose abuse ARTEX sped up ([Microsoft, 2026-10-21](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)); Entra and Okta sign-in, which the sprays target ([Wiz, 2026-10-22](https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors)); and any Okta org with self-service registration enabled, where not using ConnectWise does not exclude exposure ([Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)).
  344  
  345  **Detection:** in every identity provider's authentication logs, bursts of failed logons and lockouts spread over many accounts; in the Okta system log, newly self-registered accounts that enrol Okta Verify and start single sign-on within minutes; and in the Entra audit log, credentials or certificates added to applications that nobody on your team created and any application that assigns itself a directory role ([Microsoft, 2026-10-21](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/); [Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)). A clean audit log is not proof of no access, because Microsoft Graph directory reads leave no Entra audit record ([Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)). In web access logs, Wiz points to source-map and OpenAPI downloads followed minutes later by calls to internal routes found only in those files, and in sign-in telemetry to a new user agent per burst at a one-second cadence ([Wiz, 2026-10-22](https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors)). Wiz also reports that ARTEX and Cairn write a numeric intent ID into names the agent creates (ARTEX `i<N>`, a per-installation counter unreset by default; Cairn `i001`, reset per project), visible in AWS role session names, SSM comments, tags and Azure resource names; pair it with an anchor ([Wiz, 2026-11-25](https://www.wiz.io/blog/agentic-offensive-frameworks-intent-ids-artex-cairn)).
  346  
  347  **Triage:** Python and curl user agents match common legitimate automation, so Expel treats them as supporting evidence only, and on the two ConnectWise applications Huntress reviewed, which call Graph with a .NET SDK, a Python user agent is the anomaly ([Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)).
  348  
  349  **Defender takeaway:** Expel's reading is that the framework adds speed, not a new vulnerability, so the levers are identity controls: least privilege on multi-tenant application permissions and consent grants, alerting on credential additions and privileged role assignments by applications, and a review of self-registered Okta accounts since 2026-10-13 ([Microsoft, 2026-10-21](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/); [Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)).
  350  
  351  ## Improvement — 2026-10-24T03:45:02Z   … unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, 140 words, lines 351-354
  355  ## Update — 2026-10-27T03:45:25Z   … unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, 227 words, lines 355-358
  359  ## Update — 2026-11-01T03:29:45Z   … unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, 269 words, lines 359-364
  365  ## Update — 2026-11-07T03:50:15Z   … unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, 278 words, lines 365-370
  371  ## Update — 2026-11-08T14:11:58Z   … unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, 161 words, lines 371-374
  375  ## Update — 2026-11-16T04:29:57Z   … unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, 460 words, lines 375-382
  383  ## Update — 2026-11-20T05:12:58Z   … unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, 197 words, lines 383-386
  387  ## Improvement — 2026-11-22T15:01:12Z   … unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, 57 words, lines 387-390
  391  ## Update — 2026-11-26T05:05:00Z   … unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, 626 words, lines 391-400
  401  ## Update — 2026-11-27T04:54:00Z   … unchanged since 91098b5e37fa886adc72c0ab0830c5799de1c850, 421 words, lines 401-410
  411  ## Update — 2026-12-10T05:02:41Z
  412  
  413  The New York Times reported, citing US officials, that hackers linked to China are suspected of using ARTEX against several US government agencies, and linked suspected intrusions at the FBI's National Crime Information Center and Agriculture Department systems to its use ([Gulf News, 2026-12-05](https://gulfnews.com/world/americas/china-linked-hackers-used-ai-to-breach-us-government-agencies-reports-1.500771999)). Some officials and experts said China-linked hackers using ARTEX look likely to have hit both and that AI most likely let them carry out several intrusions in quick succession, the Times noted it was not clear how significant the breaches were, and China's embassy rejected the claims ([The Next Web, 2026-12-06](https://thenextweb.com/news/artex-hackers-china-cia-fbi-breaches-nyt)). Investigators had not established whether particularly sensitive information was obtained ([Gulf News, 2026-12-05](https://gulfnews.com/world/americas/china-linked-hackers-used-ai-to-breach-us-government-agencies-reports-1.500771999)).
  414  
  415  SpyCloud Labs analysed exposed ARTEX operator servers and confirms with high confidence the Agriculture Department among the victims ([SpyCloud, 2026-12-03](https://spycloud.com/blog/artex-analysis-ai-driven-intrusion-and-targeting/)). On 2026-10-29 a host egressing from the department's address space ran a chisel tunnel client back to an ARTEX server, and through reverse tunnels the operator reached six domain controllers, extracted 239 Kerberoast hashes for 89 accounts plus two NetNTLMv2 responses with crackers written for both, obtained an administrator-level Kubernetes client certificate and exfiltrated configuration and deployment files from an agency Bitbucket server ([SpyCloud, 2026-12-03](https://spycloud.com/blog/artex-analysis-ai-driven-intrusion-and-targeting/)). SpyCloud does not attribute the activity to a named actor or country: several observations fit a China-nexus operator, but the same activity runs from roughly 04:00 to 13:00 in Moscow, the logs cover only two days and an agent can run unattended ([SpyCloud, 2026-12-03](https://spycloud.com/blog/artex-analysis-ai-driven-intrusion-and-targeting/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 91098b5e37fa886adc72c0ab0830c5799de1c850: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -24 +24 @@ discovered_at: "2026-10-22T03:45:00Z"
updated_at: [-"2026-11-27T04:54:00Z"-]{+"2026-12-10T05:02:41Z"+}
@@ -33 +33 @@ entities: ["actor:storm-0940", "actor:unc7228", "actor:storm-3358", "tool:artex"
… T1114.002, T1530, T1572, T1090.003, T1550.003, T1550.002, T1021.006, T1059.001, T1003.008, T1651, [-T1102.002]-]{+T1102.002, T1213.003, T1110.002]+}
@@ -136,0 +137,12 @@ sources:
  {+- url: "https://spycloud.com/blog/artex-analysis-ai-driven-intrusion-and-targeting/"+}
{+    publisher: "SpyCloud Labs"+}
{+    date: "2026-12-03"+}
{+    role: corroborating+}
{+  - url: "https://gulfnews.com/world/americas/china-linked-hackers-used-ai-to-breach-us-government-agencies-reports-1.500771999"+}
{+    publisher: "Gulf News"+}
{+    date: "2026-12-05"+}
{+    role: corroborating+}
{+  - url: "https://thenextweb.com/news/artex-hackers-china-cia-fbi-breaches-nyt"+}
{+    publisher: "The Next Web"+}
{+    date: "2026-12-06"+}
{+    role: corroborating+}
@@ -310,0 +323,11 @@ updates:
  {+- at: "2026-12-10T05:02:41Z"+}
{+    run_id: 2026-12-10T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      The New York Times reported, citing US officials, that China-linked hackers most likely used ARTEX+}
{+      in US government intrusions, the FBI's National Crime Information Center and the Agriculture+}
{+      Department likely among them, relayed by Gulf News and The Next Web. SpyCloud Labs's analysis of+}
{+      exposed ARTEX operator servers confirms with high confidence the Agriculture Department among the+}
{+      victims and describes the chain: a tunnel from agency address space, Kerberoasting, an+}
{+      administrator-level Kubernetes client certificate and Bitbucket data theft.+}
{+    fields: [body, sources, techniques]+}
@@ -386,0 +410,6 @@ DIVD's forensic report on its own September breach says the attacker was likely

{+## Update — 2026-12-10T05:02:41Z+}

{+The New York Times reported, citing US officials, that hackers linked to … (108 words, whole in the current state above) … had not established whether particularly sensitive information was obtained ([Gulf News, 2026-12-05](https://gulfnews.com/world/americas/china-linked-hackers-used-ai-to-breach-us-government-agencies-reports-1.500771999)).+}

{+SpyCloud Labs analysed exposed ARTEX operator servers and confirms with high confidence … (129 words, whole in the current state above) … cover only two days and an agent can run unattended ([SpyCloud, 2026-12-03](https://spycloud.com/blog/artex-analysis-ai-driven-intrusion-and-targeting/)).+}

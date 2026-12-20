# review entries/2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 31/34, evidence 20/20, updates 13/14, sections 12/13 (Read the file at those lines for any of them)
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
   24  updated_at: "2026-12-20T16:00:56Z"
   25  event_date: "2026-10-21"
   26  run_id: 2026-10-22T0256Z-intel
   27  priority: notable
   28  immediate_action: null
   29  tags: [nation-state, espionage, identity, cloud, ai-abuse, china-nexus, north-korea-nexus]
   30  regions: [global]
   31  sectors: [public-sector]
   32  entities: ["actor:storm-0940", "actor:unc7228", "actor:storm-3358", "tool:artex", "tool:adaptixc2", "incident:connectwise-cloud-backup-skykick-app-credential-abuse-2026-10", "product:microsoft-entra-id", "product:okta", "actor:onyx-sleet", "actor:pearl-sleet", "actor:crystal-typhoon", "actor:salt-typhoon", "tool:cairn-exploitation-engine", "actor:o-unc-103", "actor:inception-cl-cri-1331"]
   33  techniques: [T1595, T1110.003, T1078, T1078.004, T1098.001, T1098.003, T1136.003, T1098.005, T1087.002, T1087.004, T1588.007, T1505.003, T1580, T1190, T1105, T1219, T1199, T1195, T1133, T1606.002, T1552.001, T1552.005, T1558.003, T1003.006, T1555, T1518.001, T1114.002, T1530, T1572, T1090.003, T1550.003, T1550.002, T1021.006, T1059.001, T1003.008, T1651, T1102.002, T1213.003, T1110.002, T1550.001, T1573.001, T1528, T1070.009]
   34  affected_products: ["Microsoft Entra ID", "Okta"]
   35  cves: []
   36  sources:
        … 31 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 37-160
  161    - url: "https://www.atos.ai/en/news-insights/blog/cybershield/artex-encrypted-php-webshells-real-world-intrusions"
  162      publisher: "Atos Threat Research Center"
  163      date: "2026-12-15"
  164      role: corroborating
  165    - url: "https://www.atos.ai/sites/default/files/2026-12/atos-tirc-research-artex-php-implants_0.pdf"
  166      publisher: "Atos Threat Research Center (report)"
  167      date: null
  168      role: corroborating
  169    - url: "https://www.okta.com/blog/threat-intelligence/agentic-attacks-target/"
  170      publisher: "Okta Threat Intelligence (Auth0 advisory)"
  171      date: "2026-12-15"
  172      role: corroborating
  173  closed_sources: []
  174  evidence:
        … 20 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 175-235
  236  verification: multi-source
  237  sourcing_note: >
  238    The Storm-0940 and Storm-3358 attributions are Microsoft's from its own telemetry, UNC7228 and its
  239    overlap with Storm-0940 rest on Google Threat Intelligence Group and Mandiant's report alone, and
  240    Wiz states no method for its actor's overlap with Storm-0940 beyond an indicator table marking
  241    three addresses Microsoft attributes to that group. CrowdStrike and Recorded Future describe a
  242    different, financially motivated user of the framework, Seoul police's statements come through
  243    Yonhap and BleepingComputer, and the FBI's FLASH of 2026-11-13 consolidates the reports it cites.
  244  confidence: medium
  245  references:
  246    - "2026-10-18/connectwise-cloud-backup-skykick-m365-app-credential-abuse"
  247    - "2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries"
  248  deep_dive: false
  249  deep_dive_category: null
  250  org_triage: null
  251  classification:
  252    reliability: B
  253    credibility: 2
  254  watchlist_hit: false
  255  actions:
  256    - "In every Okta org that allows self-service registration, review the accounts created since 2026-10-13 and every Okta Verify enrollment on them, and remove self-created accounts that nobody provisioned."
  257  updates:
  258  … 2026-10-24T03:45:02Z improvement: Wiz Research independently reports an ARTEX-using actor overlapping with Storm-0940 against software vendors in October, and adds log signatures that mark the agent: source-map-then-route sequences, unsigned-JWT SSO probes and one-second-cadence spray bursts with a user agent per burst.
  266  … 2026-10-27T03:45:25Z update: Seoul police referred the leader of a criminal group to prosecutors on 2026-10-23 for stealing 8.2 million records from more than 90 organizations, hospitals and universities among them, and extorting 38; BleepingComputer reports that the group used ARTEX, so the framework is now documented in criminal extortion use as well as in Storm-0940's state-aligned activity.
  275  … 2026-11-01T03:29:45Z update: Google Threat Intelligence Group and Mandiant report that since late August they have seen ARTEX, PentAGI and CAIRN operated inside incident-response cases, with ARTEX adopted by extortion groups and suspected PRC-nexus clusters whose victims include US government organizations; they track the Wiz-observed ARTEX campaign as UNC7228, overlapping Storm-0940, and say the original ARTEX repository was taken down in October while forks keep spreading it. The agent's log signature is bursts of roughly 2 to 25 seconds, error-driven retries and, in one case, MySQL general-log changes likely intended to write JSP web shells.
  287  … 2026-11-07T03:50:15Z update: Microsoft reports that Storm-3358, a Cambodia-based, financially motivated cluster, has used ARTEX since October 2026 against financial organisations, pairing it with conventional scanners and installing the open-source remote access tools WISP, vshell and AdaptixC2; Check Point Research reads ten exposed operator consoles showing campaigns that run almost autonomously once a goal is set, and Microsoft says honeypots, decoys, tarpits and fake wins helped reduce the attack traffic reaching real assets.
  298  … 2026-11-08T14:11:58Z update: CERT-EU says it has observed AI-driven activity against the EU institutions that highly likely involved ARTEX and expects the framework's public forks to accelerate adoption; in Switzerland, the co-head of GovCERT at the Federal Office for Cybersecurity said no case of autonomous AI agents hacking someone had been reported to the office so far.
  307  … 2026-11-16T04:29:57Z update: The FBI's FLASH of 2026-11-13 says a variety of actors have used ARTEX since at least August against sectors including government, with more than 1,600 exposed consoles in early November. It lists the observed steps (cloud-trust and vendor-credential pivots, Kudu abuse, Active Directory credential theft, exfiltration preparation), the telemetry to check and the attack-surface hardening it recommends.
  317  … 2026-11-20T05:12:58Z update: The European Commission confirmed an AI-generated cyber campaign against its internal systems, which it says it detected on 2026-10-22, with its HR and medical-reimbursement systems disrupted for more than 10 days per POLITICO; only an anonymous EU official names ARTEX, POLITICO places CERT-EU's finding of ARTEX use at a different date, and no access vector is stated.
  326  … 2026-11-22T15:01:12Z improvement: Exposure by source: Microsoft ties ARTEX's speed-up to Microsoft 365 tenants whose applications already hold access, Wiz saw the sprays hit Entra and Okta sign-in, and Expel's case needed only Okta self-service registration.
  334  … 2026-11-26T05:05:00Z update: Microsoft's defender guide of 2026-11-25 names six ARTEX users, adding the North Korean clusters Onyx Sleet and Pearl Sleet and the clusters Crystal Typhoon and Salt Typhoon, says ThreatBook sells an ARTEX Pro, and lists web-server, identity and egress detections; ThreatBook's own release presents the commercial edition as its product, which GTIG's fork description does not state.
  342  … 2026-11-27T04:54:00Z update: Wiz shows that ARTEX writes a numeric intent ID from a per-installation counter it does not reset by default, and Cairn a per-project one, into AWS and Azure resource names, session names and comments, a pivot for hunting and linking activity; Wiz ties ARTEX-Harvester to more than a dozen organisations, Huntback's exposed console shows a Global Administrator takeover at a South Korean university, and DIVD's forensic report finds the same numbering in its own breach.
  351  … 2026-12-10T05:02:41Z update: The New York Times reported, citing US officials, that China-linked hackers most likely used ARTEX in US government intrusions, the FBI's National Crime Information Center and the Agriculture Department likely among them, relayed by Gulf News and The Next Web. SpyCloud Labs's analysis of exposed ARTEX operator servers confirms with high confidence the Agriculture Department among the victims and describes the chain: a tunnel from agency address space, Kerberoasting, an administrator-level Kubernetes client certificate and Bitbucket data theft.
  362  … 2026-12-13T15:12:59Z improvement internal: The sourcing note now says that Wiz states no method for its actor's overlap with Storm-0940 beyond an indicator table marking three addresses Microsoft attributes to that group, where before it said Wiz names no method at all, and the note was cut to two sentences of provenance.
  371  … 2026-12-18T04:46:55Z update: Okta Threat Intelligence reports a likely PRC-aligned cluster, O-UNC-103, running ARTEX and similar frameworks against identity systems of US semiconductor and media firms, with identity-layer behaviours a defender can hunt. Palo Alto Networks Unit 42 ties ARTEX use to the Com-affiliated extortion brand Inception (CL-CRI-1331).
  380    - at: "2026-12-20T16:00:56Z"
  381      run_id: 2026-12-20T1406Z-audit
  382      type: update
  383      summary: >
  384        Atos's Threat Research Center traced two encrypted PHP web shells recovered in incident response to
  385        ARTEX's web-shell generator and published how to hunt them; Okta assesses that agentic
  386        reconnaissance against Auth0 was almost certainly conducted with pentest2browser, and describes a
  387        tenant compromise it calls very likely linked to that framework, which used the Implicit Grant, a
  388        misplaced Client Credentials grant and over-broad scopes.
  389      fields: [sources, techniques, body]
  390  migrated_from: null
  391  ---
  392  
  393  Microsoft Threat Intelligence reports that as early as September 2026 Storm-0940, a China-state aligned actor active since 2021, used the agentic penetration-testing framework ARTEX to automate attacks on hundreds of organizations across many industries, government and military among them; ARTEX is an open-source multi-agent LLM system that runs a penetration test from reconnaissance to exfiltration with little human involvement ([Microsoft, 2026-10-21](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)). Microsoft says ARTEX accelerated the abuse of compromised applications already granted access to Microsoft 365 tenants, and most targeting failed, yet several cases went from first targeting to privileged cloud access in under three hours ([Microsoft, 2026-10-21](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)).
  394  
  395  Expel saw Storm-0940 infrastructure scan a customer and, from 2026-10-13, abuse its Okta self-service registration with no ConnectWise application involved: the attacker created five accounts, enrolled Okta Verify on three of them about a minute after activation and ran a password spray that Okta ThreatInsight blocked ([Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)). Expel says the shared source address is its only link to Storm-0940, and the activity alone does not prove ARTEX was used ([Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)). CrowdStrike saw another actor use ARTEX against South Korean financial institutions from late September; Recorded Future tracks it as TAG-217 ([CrowdStrike, 2026-10-07](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/); [Recorded Future, 2026-10-16](https://www.recordedfuture.com/blog/tag-217-artex-south-korean-banks)).
  396  
  397  Wiz tracked an actor using ARTEX-associated tooling, overlapping with Storm-0940, against IT and software vendors in October 2026, focused on identity providers and Microsoft 365 integrations; most attempts failed and none of the techniques is novel ([Wiz, 2026-10-22](https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors)).
  398  
  399  **Exposure:** Microsoft 365 tenants with applications already granted access, whose abuse ARTEX sped up ([Microsoft, 2026-10-21](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)); Entra and Okta sign-in, which the sprays target ([Wiz, 2026-10-22](https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors)); and any Okta org with self-service registration enabled, where not using ConnectWise does not exclude exposure ([Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)).
  400  
  401  **Detection:** in every identity provider's authentication logs, bursts of failed logons and lockouts spread over many accounts; in the Okta system log, newly self-registered accounts that enrol Okta Verify and start single sign-on within minutes; and in the Entra audit log, credentials or certificates added to applications that nobody on your team created and any application that assigns itself a directory role ([Microsoft, 2026-10-21](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/); [Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)). A clean audit log is not proof of no access, because Microsoft Graph directory reads leave no Entra audit record ([Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)). In web access logs, Wiz points to source-map and OpenAPI downloads followed minutes later by calls to internal routes found only in those files, and in sign-in telemetry to a new user agent per burst at a one-second cadence ([Wiz, 2026-10-22](https://www.wiz.io/blog/artex-in-the-wild-storm-0940-expands-targeting-of-it-and-software-vendors)). Wiz also reports that ARTEX and Cairn write a numeric intent ID into names the agent creates (ARTEX `i<N>`, a per-installation counter unreset by default; Cairn `i001`, reset per project), visible in AWS role session names, SSM comments, tags and Azure resource names; pair it with an anchor ([Wiz, 2026-11-25](https://www.wiz.io/blog/agentic-offensive-frameworks-intent-ids-artex-cairn)).
  402  
  403  **Triage:** Python and curl user agents match common legitimate automation, so Expel treats them as supporting evidence only, and on the two ConnectWise applications Huntress reviewed, which call Graph with a .NET SDK, a Python user agent is the anomaly ([Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)).
  404  
  405  **Defender takeaway:** Expel's reading is that the framework adds speed, not a new vulnerability, so the levers are identity controls: least privilege on multi-tenant application permissions and consent grants, alerting on credential additions and privileged role assignments by applications, and a review of self-registered Okta accounts since 2026-10-13 ([Microsoft, 2026-10-21](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/); [Expel, 2026-10-21](https://expel.com/blog/storm-0940-artex-attacks-connectwise-app-abuse-and-okta-sign-ups/)).
  406  
  407  ## Improvement — 2026-10-24T03:45:02Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 140 words, lines 407-410
  411  ## Update — 2026-10-27T03:45:25Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 227 words, lines 411-414
  415  ## Update — 2026-11-01T03:29:45Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 269 words, lines 415-420
  421  ## Update — 2026-11-07T03:50:15Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 278 words, lines 421-426
  427  ## Update — 2026-11-08T14:11:58Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 161 words, lines 427-430
  431  ## Update — 2026-11-16T04:29:57Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 460 words, lines 431-438
  439  ## Update — 2026-11-20T05:12:58Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 197 words, lines 439-442
  443  ## Improvement — 2026-11-22T15:01:12Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 57 words, lines 443-446
  447  ## Update — 2026-11-26T05:05:00Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 626 words, lines 447-456
  457  ## Update — 2026-11-27T04:54:00Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 421 words, lines 457-466
  467  ## Update — 2026-12-10T05:02:41Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 237 words, lines 467-472
  473  ## Update — 2026-12-18T04:46:55Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 471 words, lines 473-480
  481  ## Update — 2026-12-20T16:00:56Z
  482  
  483  Atos's Threat Research Center analysed two encrypted PHP web shells recovered during incident response investigations linked to real-world ARTEX-related intrusions ([Atos TRC, 2026-12-15](https://www.atos.ai/en/news-insights/blog/cybershield/artex-encrypted-php-webshells-real-world-intrusions)), and traced them to the framework's web-shell generator, validating the findings against the generator's source template ([Atos TRC report](https://www.atos.ai/sites/default/files/2026-12/atos-tirc-research-artex-php-implants_0.pdf)). Commands travel in the raw HTTP request body rather than in URLs or form fields, leaving no readily recognizable plaintext indicators in the request; each shell selects AES-256-GCM when the server supports it, falls back to AES-256-CBC, and a field in the decrypted request selects one of four operations: a liveness probe, execution of Base64-decoded PHP code through eval(), file read and file write ([Atos TRC report](https://www.atos.ai/sites/default/files/2026-12/atos-tirc-research-artex-php-implants_0.pdf)). Atos says the encrypted-shell generator is not present in the mainstream public ARTEX code it examined, that the generator also builds an encrypted JSP shell from a second template, and that the match identifies the generator and the shell family but does not establish which build or operator produced the recovered shells ([Atos TRC report](https://www.atos.ai/sites/default/files/2026-12/atos-tirc-research-artex-php-implants_0.pdf)). For web servers and file-integrity monitoring, Atos's hunt is behavioural: PHP that processes the raw request body, selects a cipher at runtime, decrypts, dispatches on JSON across the four operations and returns an encrypted response, a request, decrypt, eval, encrypt and echo shape it calls rare in legitimate web code, and high-entropy PHP with randomized identifiers and no readable application logic in a web root that the application's deployment pipeline or file-integrity baseline does not track ([Atos TRC report](https://www.atos.ai/sites/default/files/2026-12/atos-tirc-research-artex-php-implants_0.pdf)).
  484  
  485  Okta Threat Intelligence says that since late October 2026 it has observed increasingly aggressive reconnaissance against Auth0 tenants, which it assesses is almost certainly executed by AI agents guided by multi-agent autonomous penetration-testing frameworks; it observed one or more threat actors using the agentic pentest2browser tool and testing frameworks such as ARTEX, and assesses that the activity was almost certainly conducted using pentest2browser, citing ARTEX as a framework seen in prior attacks with the same patterns ([Okta, 2026-12-15](https://www.okta.com/blog/threat-intelligence/agentic-attacks-target/)). The actors created accounts across dozens of targeted Auth0 tenants and interacted with every available authentication flow to learn each tenant's configuration, including whether passwordless authentication and email verification were enabled and whether the Implicit Grant could be used to query the Management API, then deleted the accounts using curl in a likely attempt to evade detection ([Okta, 2026-12-15](https://www.okta.com/blog/threat-intelligence/agentic-attacks-target/)). In at least one tenant, multiple misconfigurations enabled the compromise: the deprecated Implicit Grant let the operator use a newly created account to obtain a token with scopes to access the Management API, an application with the Client Credentials grant enabled although it was not a machine-to-machine application had its compromised client credentials used to obtain a Management API token, and regular web applications held broadly permissive scopes giving administrative control over nearly every core component of the tenant ([Okta, 2026-12-15](https://www.okta.com/blog/threat-intelligence/agentic-attacks-target/)). Okta's hardening is to move applications from the Implicit Grant to the Authorization Code flow with PKCE or disable it, keep the browser from talking to the Management API directly, avoid overly broad scopes on clients with Management API access and block disposable email domains at registration ([Okta, 2026-12-15](https://www.okta.com/blog/threat-intelligence/agentic-attacks-target/)). Its hunt table works on the tenant's logs: groups of new sign-ups sharing one uncommon or disposable email domain, high volumes of passwordless codes or magic links from one IP address, successful logins that used the Implicit Grant to request the Management API audience, client credentials exchanges by applications that are not machine-to-machine, Management API reads in which one client reads the configuration and secrets of others, administrative changes made by an application token, and accounts deleted shortly after creation ([Okta, 2026-12-15](https://www.okta.com/blog/threat-intelligence/agentic-attacks-target/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -24 +24 @@ discovered_at: "2026-10-22T03:45:00Z"
updated_at: [-"2026-12-18T04:46:55Z"-]{+"2026-12-20T16:00:56Z"+}
@@ -33 +33 @@ entities: ["actor:storm-0940", "actor:unc7228", "actor:storm-3358", "tool:artex"
… T1090.003, T1550.003, T1550.002, T1021.006, T1059.001, T1003.008, T1651, T1102.002, T1213.003, T1110.002, [-T1550.001]-]{+T1550.001, T1573.001, T1528, T1070.009]+}
@@ -160,0 +161,12 @@ sources:
  {+- url: "https://www.atos.ai/en/news-insights/blog/cybershield/artex-encrypted-php-webshells-real-world-intrusions"+}
{+    publisher: "Atos Threat Research Center"+}
{+    date: "2026-12-15"+}
{+    role: corroborating+}
{+  - url: "https://www.atos.ai/sites/default/files/2026-12/atos-tirc-research-artex-php-implants_0.pdf"+}
{+    publisher: "Atos Threat Research Center (report)"+}
{+    date: null+}
{+    role: corroborating+}
{+  - url: "https://www.okta.com/blog/threat-intelligence/agentic-attacks-target/"+}
{+    publisher: "Okta Threat Intelligence (Auth0 advisory)"+}
{+    date: "2026-12-15"+}
{+    role: corroborating+}
@@ -367,0 +380,10 @@ updates:
  {+- at: "2026-12-20T16:00:56Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: update+}
{+    summary: >+}
{+      Atos's Threat Research Center traced two encrypted PHP web shells recovered in incident response to+}
{+      ARTEX's web-shell generator and published how to hunt them; Okta assesses that agentic+}
{+      reconnaissance against Auth0 was almost certainly conducted with pentest2browser, and describes a+}
{+      tenant compromise it calls very likely linked to that framework, which used the Implicit Grant, a+}
{+      misplaced Client Credentials grant and over-broad scopes.+}
{+    fields: [sources, techniques, body]+}
@@ -457,0 +480,6 @@ Unit 42 tracks Inception (CL-CRI-1331), a Com-affiliated extortion brand, and sa

{+## Update — 2026-12-20T16:00:56Z+}

{+Atos's Threat Research Center analysed two encrypted PHP web shells recovered during … (243 words, whole in the current state above) … application's deployment pipeline or file-integrity baseline does not track ([Atos TRC report](https://www.atos.ai/sites/default/files/2026-12/atos-tirc-research-artex-php-implants_0.pdf)).+}

{+Okta Threat Intelligence says that since late October 2026 it has observed … (349 words, whole in the current state above) … by an application token, and accounts deleted shortly after creation ([Okta, 2026-12-15](https://www.okta.com/blog/threat-intelligence/agentic-attacks-target/)).+}

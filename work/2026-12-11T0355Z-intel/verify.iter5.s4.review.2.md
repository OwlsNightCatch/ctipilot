# review entries/2026-10-30/vapor-panda-artex-agentic-campaign-foreign-ministries.md against 2e9ce722997bc98ff3c6cc85d20d6146224932a7 for 2026-12-11T0355Z-intel: current state and every change whole; collapsed: sources 1/2, evidence 3/3, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "VAPOR PANDA: China-nexus actor runs the ARTEX agent framework against about 290 organisations in almost 60 countries, European foreign ministries among them"
    5  headline: "CrowdStrike: VAPOR PANDA runs ARTEX against about 290 organisations, European foreign ministries among them"
    6  summary: >
    7    CrowdStrike reports that from 2026-10-17 the China-nexus actor VAPOR PANDA used the ARTEX agent framework, driven mainly by the DeepSeek model, against about 290 organisations in almost 60 countries by the count of its report of 2026-12-10 (more than 200 on 2026-10-29), with the controller CrowdStrike saw directing exploitation in at least 14 countries, including foreign ministries in Europe, a European country's presidency, prime minister's office and defence, justice, finance and intelligence entities, and a Greek government entity.
    8    CrowdStrike confirmed post-exploitation at nine organisations, with the BLOODALCHEMY backdoor loaded by a renamed legitimate binary, and says this campaign is separate from the Storm-0940 ARTEX activity Microsoft reported.
    9    The December report adds identity-layer tradecraft: signed SAML responses harvested from SSO debug logs and a forged golden ticket at one telecommunications provider, and a device-code phishing page against a government entity in North America.
   10  discovered_at: "2026-10-30T03:48:00Z"
   11  updated_at: "2026-12-11T04:46:19Z"
   12  event_date: "2026-10-29"
   13  run_id: 2026-10-30T0255Z-intel
   14  priority: notable
   15  immediate_action: null
   16  tags: [nation-state, espionage, ai-abuse, china-nexus]
   17  regions: [global, europe]
   18  sectors: [public-sector]
   19  entities: ["actor:vapor-panda", "malware:bloodalchemy", "tool:artex"]
   20  techniques: [T1588.007, T1190, T1078, T1133, T1651, T1505.003, T1134.001, T1574.001, T1036.005, T1552.005, T1555, T1606.002, T1606, T1110.003, T1518.001, T1114.002, T1090.003, T1572, T1558.001, T1566.002]
   21  affected_products: []
   22  cves: []
   23  sources:
        … 1 sources record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 24-27
   28    - url: "https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/"
   29      publisher: "CrowdStrike Intelligence"
   30      date: "2026-12-10"
   31      role: corroborating
   32  closed_sources: []
   33  evidence:
        … 3 evidence record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 34-42
   43  verification: single-source
   44  sourcing_note: >
   45    Two reports from a single vendor, built on CrowdStrike's own telemetry and on transcripts recovered from an exposed ARTEX controller; the attribution to VAPOR PANDA is CrowdStrike's assessment from infrastructure links, and no second source has reported the campaign yet.
   46  confidence: medium
   47  references: ["2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse", "2026-10-26/jpcert-nict-app-to-backend-api-attacks-ai-scanning-japan"]
   48  deep_dive: false
   49  deep_dive_category: null
   50  org_triage: null
   51  classification:
   52    reliability: B
   53    credibility: 3
   54  watchlist_hit: false
   55  actions: []
   56  updates:
   57  … 2026-11-01T13:44:53Z improvement internal: The Exposure and Defender takeaway lines now cite the CrowdStrike report that carries their targeting, hardening and outlook statements; no statement changed.
   65    - at: "2026-12-11T04:46:19Z"
   66      run_id: 2026-12-11T0355Z-intel
   67      type: update
   68      summary: >
   69        CrowdStrike now counts about 290 targeted organisations in almost 60 countries, up from more than
   70        200, and adds identity-layer tradecraft: signed SAML responses harvested from SSO debug logs and a
   71        forged golden ticket at one telecommunications provider, and a device-code phishing page against a
   72        government entity in North America. It names the new implants Pressgang and Graphode and advises
   73        blocking the device code flow where unneeded, disabling SAML debug logging and resetting krbtgt
   74        twice after a suspected domain compromise.
   75      fields: [body, headline, sources, summary, techniques, title, sourcing_note]
   76  migrated_from: null
   77  ---
   78  
   79  CrowdStrike OverWatch reports that from 2026-10-17 a single ARTEX controller linked to VAPOR PANDA infrastructure directed exploitation against entities in at least 14 countries over 11 days ([CrowdStrike, 2026-10-29](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)). A follow-up of 2026-12-10 counts about 290 targeted organisations in almost 60 countries and territories, foreign ministries across Europe, Asia, South America and the Middle East among them ([CrowdStrike, 2026-12-10](https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/)). One engagement focused on a single European country, its foreign ministry, presidency, prime minister's office and defence, justice, finance and intelligence entities, and another targeted 19 US organisations in pharmaceuticals, semiconductors, defence, nuclear and finance ([CrowdStrike, 2026-10-29](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)). CrowdStrike confirmed post-exploitation at nine organisations and password spraying and credential scanning against at least 12 more, among them government entities in Europe ([CrowdStrike, 2026-10-29](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)). CrowdStrike states that the campaign is separate from the Storm-0940 ARTEX activity Microsoft reported ([CrowdStrike, 2026-10-29](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)).
   80  
   81  The framework ran mainly on the DeepSeek model, with a human operator steering the agents at decision points while they pursued web, cloud, container, Active Directory, mail and VPN paths in parallel ([CrowdStrike, 2026-10-29](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)). In transcripts at a US pharmaceutical company the agent chained an unsigned SAML assertion with an XML external entity flaw to query the cloud instance metadata service and obtain a role that could issue administration commands to thousands of instances; at a second it deployed web shells, abused an unauthenticated orchestration service for root in a container environment, read LAPS passwords and abused resource-based constrained delegation ([CrowdStrike, 2026-10-29](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)). Against a Greek government entity the operator supplied a 2022 directory export from the mail server whose authentication keys had likely not been rotated; the agent forged an administrator token, read mailboxes and used VPN configurations from a user's sent mail, with a VPN client key the operator described as coming from a May 2024 email leak, to reach the internal network ([CrowdStrike, 2026-10-29](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)). The operator also told the agents to find domain Windows hosts without the CrowdStrike Falcon sensor ([CrowdStrike, 2026-10-29](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)). At a Middle East interior ministry and a Latin American foreign ministry the actor loaded the BLOODALCHEMY backdoor through a legitimate GameHook binary renamed svchost.exe that loads a malicious DLL ([CrowdStrike, 2026-10-29](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)). No Swiss target is named.
   82  
   83  **Exposure:** government, mail, identity and VPN estates where a directory export or backup holding authentication keys has never been rotated, SAML service providers that accept unsigned assertions, and cloud instances that still allow instance metadata service version 1; CrowdStrike names foreign ministries and government entities in Europe among the targets ([CrowdStrike, 2026-10-29](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)).
   84  
   85  **Detection:** telemetry classes are authentication logs (password spraying and credential scanning against many accounts, an administrator token minted outside the identity provider, VPN logins that use a configuration or key from an old mailbox or leak), cloud control-plane audit (administration commands issued to many instances through the cloud systems manager, instance metadata queries from an application), process lineage (a legitimate GameHook binary renamed svchost.exe loading a malicious DLL) and endpoint inventory queries for hosts without the security agent; CrowdStrike lists ARTEX-named command-line parameters, cloud roles and a directory under ProgramData as hunt markers ([CrowdStrike, 2026-10-29](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)).
   86  
   87  **Defender takeaway:** rotate keys held in old directory exports and backups, require signed SAML assertions and IMDSv2, and hunt authentication and cloud audit logs for the parallel, many-target pattern an operator-steered agent produces; CrowdStrike expects China-nexus actors to keep adopting agent frameworks ([CrowdStrike, 2026-10-29](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)).
   88  
   89  ## Update — 2026-12-11T04:46:19Z
   90  
   91  CrowdStrike's follow-up of 2026-12-10 calls the campaign one of the largest agentic offensive-framework attacks to date ([CrowdStrike, 2026-12-10](https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/)). Its targets include critical-minerals and rare-earth mining entities in Australia, Belgium, Canada, Germany, India, Japan, Norway, the US and the UK ([CrowdStrike, 2026-12-10](https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/)). CrowdStrike assesses that a single operator likely directed the campaign ([CrowdStrike, 2026-12-10](https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/)), and reports that in a subset of recovered transcripts the agents wrote roughly 5,900 Python scripts while common tools such as sqlmap and nuclei were nearly absent, which it says likely limits the value of tool-name and hash-based detections ([CrowdStrike, 2026-12-10](https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/)). It observed no attempt to tamper with or uninstall its sensor ([CrowdStrike, 2026-12-10](https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/)). Two newly discovered implants are named: Pressgang, a Linux implant compiled with Zig that masquerades as a process with the command line systemd --user and mimics WordPress URIs in its command-and-control requests, and Graphode, a Windows backdoor that uses OneDrive and the Graph API for command and control; CrowdStrike also newly reports Cobalt Strike staged in an open directory, with no deployment directly observed ([CrowdStrike, 2026-12-10](https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/)).
   92  
   93  The report adds identity-layer tradecraft. At one targeted telecommunications provider the actor harvested signed SAML responses from verbose SSO debug logs on two identity provider servers, and also obtained the domain's krbtgt account hash, forged a golden ticket and reached a likely domain controller through a reverse SSH tunnel to its infrastructure ([CrowdStrike, 2026-12-10](https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/)). In late November 2026 it crafted two phishing pages against a North America-based government entity, one requesting account passwords and the other abusing the Microsoft 365 device code flow ([CrowdStrike, 2026-12-10](https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/)). CrowdStrike advises blocking the Microsoft Entra ID device code flow with Conditional Access where it is not required, disabling SAML debug logging on SSO identity providers and resetting the krbtgt account password twice after any suspected domain compromise ([CrowdStrike, 2026-12-10](https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e9ce722997bc98ff3c6cc85d20d6146224932a7: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: threat
title: "VAPOR PANDA:[-CrowdStrike reports a-] China-nexus actor [-running-]{+runs+} the ARTEX agent framework against [-more than 200-]{+about 290+} organisations [-from 17 October, among them-]{+in almost 60 countries, European+} foreign ministries [-in Europe and a Greek government entity, and deploying the BLOODALCHEMY backdoor"-]{+among them"+}
headline: "CrowdStrike: VAPOR PANDA runs ARTEX against [-200+-]{+about 290+} organisations, European foreign ministries among them"
@@ -7,2 +7 @@ summary: >
… ARTEX agent framework, driven mainly by the DeepSeek model, against [-more-]{+about 290 organisations in almost 60 countries by the count of its report of 2026-12-10 (more+} than 200 [-organisations-]
[-  worldwide,-]{+on 2026-10-29),+} with the controller CrowdStrike saw directing exploitation in at least …
@@ -9,0 +9 @@ summary: >
  {+The December report adds identity-layer tradecraft: signed SAML responses harvested from SSO debug logs and a forged golden ticket at one telecommunications provider, and a device-code phishing page against a government entity in North America.+}
@@ -11 +11 @@ discovered_at: "2026-10-30T03:48:00Z"
updated_at: [-null-]{+"2026-12-11T04:46:19Z"+}
@@ -20 +20 @@ entities: ["actor:vapor-panda", "malware:bloodalchemy", "tool:artex"]
… T1574.001, T1036.005, T1552.005, T1555, T1606.002, T1606, T1110.003, T1518.001, T1114.002, T1090.003, [-T1572]-]{+T1572, T1558.001, T1566.002]+}
@@ -27,0 +28,4 @@ sources:
  {+- url: "https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/"+}
{+    publisher: "CrowdStrike Intelligence"+}
{+    date: "2026-12-10"+}
{+    role: corroborating+}
@@ -41 +45 @@ sourcing_note: >
  [-A-]{+Two reports from a+} single [-vendor report-]{+vendor,+} built on CrowdStrike's own telemetry and on transcripts recovered from …
@@ -60,0 +65,11 @@ updates:
  {+- at: "2026-12-11T04:46:19Z"+}
{+    run_id: 2026-12-11T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CrowdStrike now counts about 290 targeted organisations in almost 60 countries, up from more than+}
{+      200, and adds identity-layer tradecraft: signed SAML responses harvested from SSO debug logs and a+}
{+      forged golden ticket at one telecommunications provider, and a device-code phishing page against a+}
{+      government entity in North America. It names the new implants Pressgang and Graphode and advises+}
{+      blocking the device code flow where unneeded, disabling SAML debug logging and resetting krbtgt+}
{+      twice after a suspected domain compromise.+}
{+    fields: [body, headline, sources, summary, techniques, title, sourcing_note]+}
@@ -64 +79 @@ migrated_from: null
… exploitation against entities in at least 14 countries over 11 [-days,-]{+days ([CrowdStrike, 2026-10-29](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)). A follow-up of 2026-12-10 counts about 290 targeted organisations in almost 60 countries+} and [-that the campaign reached more than 200 organisations, including-]{+territories,+} foreign ministries [-in Europe-]{+across Europe, Asia, South America and the Middle East among them+} ([CrowdStrike, [-2026-10-29](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)).-]{+2026-12-10](https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/)).+} One engagement focused on a single European country, its foreign … campaign is separate from the Storm-0940 ARTEX activity Microsoft reported[-and is VAPOR PANDA's first observed use of AI-driven tooling-] ([CrowdStrike, 2026-10-29](https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/)).
@@ -72,0 +88,6 @@ The framework ran mainly on the DeepSeek model, with a human operator steering t

{+## Update — 2026-12-11T04:46:19Z+}

{+CrowdStrike's follow-up of 2026-12-10 calls the campaign one of the largest agentic … (173 words, whole in the current state above) … staged in an open directory, with no deployment directly observed ([CrowdStrike, 2026-12-10](https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/)).+}

{+The report adds identity-layer tradecraft. At one targeted telecommunications provider the actor … (125 words, whole in the current state above) … the krbtgt account password twice after any suspected domain compromise ([CrowdStrike, 2026-12-10](https://www.crowdstrike.com/en-us/blog/new-details-vapor-panda-global-artex-campaign/)).+}

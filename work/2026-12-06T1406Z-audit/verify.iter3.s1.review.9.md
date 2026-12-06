# review entries/2026-11-28/sap-github-environment-intrusion-project-granite.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 6/7, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "SAP: suspicious activity in its GitHub development platform (Project Granite), with reports that employee authentication tokens were stolen and source code copied or modified; SAP says it found no evidence of unauthorized access to customer business data and has not said whether any delivered software is affected"
    5  headline: "SAP confirms suspicious activity; GitHub, Project Granite and token theft reported; no customer-data access found"
    6  summary: >
    7    SAP told dpa and BleepingComputer on 2026-11-26 and 2026-11-27 that it identified suspicious activity, took measures to protect customers and has found no evidence of unauthorized access to customer business data; a letter that dpa saw in part places the activity in SAP's GitHub developer platform. DER SPIEGEL's insider reports, without SAP's confirmation, stolen employee authentication tokens and copied and possibly modified source code, and heise, relaying Handelsblatt's company circles, reports restricted GitHub access, paused development workflows and replaced signing keys. SAP has not said how the attackers got in, who they are, or whether any software delivered to customers or any signing key customers verify is affected.
    8  discovered_at: "2026-11-28T05:06:00Z"
    9  updated_at: null
   10  event_date: "2026-11-26"
   11  run_id: 2026-11-28T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [supply-chain, data-breach, identity]
   15  regions: [europe, switzerland]
   16  sectors: [technology, public-sector]
   17  entities: ["incident:sap-github-project-granite-2026-11"]
   18  techniques: [T1528, T1213.003]
   19  affected_products: []
   20  cves: []
   21  sources:
   22    - url: "https://www.bleepingcomputer.com/news/security/sap-confirms-security-incident-after-suspicious-github-activity/"
   23      publisher: "BleepingComputer"
   24      date: "2026-11-27"
   25      role: primary
   26    - url: "https://www.channelpartner.de/article/4253972/sap-meldet-verdachtige-aktivitaten.html"
   27      publisher: "ChannelPartner (dpa wire)"
   28      date: "2026-11-27"
   29      role: corroborating
   30    - url: "https://www.spiegel.de/netzwelt/sap-wird-opfer-von-hackerangriff-a-6648b5ce-5d74-48dc-86ea-9469705bb91d"
   31      publisher: "DER SPIEGEL"
   32      date: "2026-11-26"
   33      role: corroborating
   34    - url: "https://www.handelsblatt.com/technik/ki/sap-it-sicherheitsvorfall-kunden-fordern-lueckenlose-aufklaerung/100273138.html"
   35      publisher: "Handelsblatt"
   36      date: "2026-11-27"
   37      role: corroborating
   38    - url: "https://www.heise.de/news/IT-Vorfall-bei-SAP-Entwicklungssysteme-betroffen-11539973.html"
   39      publisher: "heise online"
   40      date: "2026-11-27"
   41      role: corroborating
   42    - url: "https://www.securityweek.com/sap-confirms-cyberattack-source-code-reportedly-compromised/"
   43      publisher: "SecurityWeek"
   44      date: "2026-11-27"
   45      role: corroborating
   46    - url: "https://www.efk.admin.ch/en/audit/dti-key-project-superb-finance-project/"
   47      publisher: "Swiss Federal Audit Office (EFK)"
   48      date: "2023-05-10"
   49      role: corroborating
   50    - url: "https://www.inside-it.ch/zuercher-finanzverwaltung-vergibt-auftrag-fuer-sap-migration-20261127"
   51      publisher: "Inside IT"
   52      date: "2026-11-27"
   53      role: corroborating
   54    - url: "https://1password.com/blog/update-on-nov-2026-security-incident"
   55      publisher: "1Password"
   56      date: "2026-11-25"
   57      role: corroborating
   58  closed_sources: []
   59  evidence:
        … 3 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 60-68
   69    - quote: "within our platform for developer productivity and software delivery GitHub"
   70      original: "innerhalb unserer Plattform für Entwicklerproduktivität und Softwarebereitstellung GitHub"
   71      publisher: "ChannelPartner (dpa wire)"
   72      source_url: "https://www.channelpartner.de/article/4253972/sap-meldet-verdachtige-aktivitaten.html"
        … 3 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 73-83
   84  verification: multi-source
   85  sourcing_note: >
   86    Three first-hand strands exist: SAP's own statement (quoted by BleepingComputer and dpa; no SAP-hosted page was found), DER SPIEGEL's insider and internal memo, and Handelsblatt's company circles, plus a letter that dpa saw in part; the other outlets restate them. DER SPIEGEL's article is paywalled, so its token-theft, source-code and AI claims were read only through relays. The containment steps (restricted GitHub access, paused workflows, replaced signing keys) are attributed to Handelsblatt by heise and others, but the Handelsblatt text readable now does not contain them and SAP has not confirmed them. SAP confirmed suspicious activity and an incident, not an attack, and it did not address token theft, code copying or modification, or the AI possibility, which comes from SPIEGEL's company sources. No source says SPIEGEL's memo and dpa's letter are one document.
   87  confidence: medium
   88  references:
   89    - 2026-11-26/1password-employee-github-account-backend-compromise
   90  deep_dive: false
   91  deep_dive_category: null
   92  org_triage: null
   93  classification:
   94    reliability: B
   95    credibility: 2
   96  watchlist_hit: false
   97  actions: []
   98  updates:
   99  … 2026-11-29T14:37:44Z correction: The WirtschaftsWoche quotation that SAP left open whether customers must act is not on the cited page and is removed with its source; the open question rests on BleepingComputer. Handelsblatt is credited with its own company sources for the Project Granite name.
  107    - at: "2026-12-06T15:16:04Z"
  108      run_id: 2026-12-06T1406Z-audit
  109      type: improvement
  110      internal: true
  111      summary: >
  112        The dpa report that tagesschau.de carried now resolves to a section landing page, so its citations
  113        point to the same dpa text on ChannelPartner of 2026-11-27, which carries every quoted sentence.
  114      fields: [body, evidence, sources]
  115  migrated_from: null
  116  ---
  117  
  118  SAP told BleepingComputer and dpa that it identified suspicious activity, promptly took the necessary measures to protect its customers, and found no evidence of unauthorized access to customer business data on the investigation to date; it gave no vector, actor, discovery date or list of affected systems ([BleepingComputer, 2026-11-27](https://www.bleepingcomputer.com/news/security/sap-confirms-security-incident-after-suspicious-github-activity/); [ChannelPartner (dpa), 2026-11-27](https://www.channelpartner.de/article/4253972/sap-meldet-verdachtige-aktivitaten.html); [Handelsblatt, 2026-11-27](https://www.handelsblatt.com/technik/ki/sap-it-sicherheitsvorfall-kunden-fordern-lueckenlose-aufklaerung/100273138.html)). A letter that dpa saw in part places the activity within SAP's platform for developer productivity and software delivery on GitHub and asks staff to check whether they must change credentials (translated from German) ([ChannelPartner (dpa), 2026-11-27](https://www.channelpartner.de/article/4253972/sap-meldet-verdachtige-aktivitaten.html)). Handelsblatt, citing company circles, says SAP detected the incident the week before and that software development was attacked (translated from German) ([Handelsblatt, 2026-11-27](https://www.handelsblatt.com/technik/ki/sap-it-sicherheitsvorfall-kunden-fordern-lueckenlose-aufklaerung/100273138.html)).
  119  
  120  Reported by media from internal sources and not confirmed by SAP: DER SPIEGEL's insider says the attacker stole authentication tokens of SAP employees and used them to copy and also modify SAP source code on GitHub, and that the attackers may have had help from AI systems; heise, relaying Handelsblatt, reports that SAP restricted access to GitHub, stopped automated processes in software development and replaced signing keys; BleepingComputer and heise add that, according to SPIEGEL, SAP tracks the incident internally as Project Granite ([BleepingComputer, 2026-11-27](https://www.bleepingcomputer.com/news/security/sap-confirms-security-incident-after-suspicious-github-activity/); [DER SPIEGEL, 2026-11-26](https://www.spiegel.de/netzwelt/sap-wird-opfer-von-hackerangriff-a-6648b5ce-5d74-48dc-86ea-9469705bb91d); [heise online, 2026-11-27](https://www.heise.de/news/IT-Vorfall-bei-SAP-Entwicklungssysteme-betroffen-11539973.html)), a name Handelsblatt gives from its own company sources ([Handelsblatt, 2026-11-27](https://www.handelsblatt.com/technik/ki/sap-it-sicherheitsvorfall-kunden-fordern-lueckenlose-aufklaerung/100273138.html)) and SAP has not confirmed. SecurityWeek notes that none of the reports indicate tampered code reached software delivered to SAP customers ([SecurityWeek, 2026-11-27](https://www.securityweek.com/sap-confirms-cyberattack-source-code-reportedly-compromised/)). SAP is part of the Swiss public sector's estate: the Federal Audit Office says the federal administration runs SAP R/3, supported until the end of 2027 and being replaced with S/4HANA, and Inside IT reports an existing S/4HANA landscape in the canton of Zurich's administration; no Swiss impact is reported ([EFK, 2023-05-10](https://www.efk.admin.ch/en/audit/dti-key-project-superb-finance-project/); [Inside IT, 2026-11-27](https://www.inside-it.ch/zuercher-finanzverwaltung-vergibt-auftrag-fuer-sap-migration-20261127)).
  121  
  122  **Exposure:** organisations that consume SAP-delivered code, packages or updates, or verify SAP signatures; SAP has said nothing on which artifacts or keys are in scope, and no source says delivered software is affected ([SecurityWeek, 2026-11-27](https://www.securityweek.com/sap-confirms-cyberattack-source-code-reportedly-compromised/)).
  123  
  124  **Detection:** the reported behaviour is use of stolen employee tokens against a source-control platform; for SAP customers the observable is on their side of the boundary, namely the provenance of SAP-delivered artifacts and any signing-key change in SAP's own communications.
  125  
  126  **Defender takeaway:** SAP customers should watch SAP's own security communications for which artifacts or signing keys are in scope and verify any key change through SAP's channel; no customer action has been published, and SAP declined to say whether customers pulling SAP code from GitHub should act ([BleepingComputer, 2026-11-27](https://www.bleepingcomputer.com/news/security/sap-confirms-security-incident-after-suspicious-github-activity/)). For your own pipelines, 1Password disclosed on 2026-11-25 an intrusion through an employee's corporate GitHub account ([1Password, 2026-11-25](https://1password.com/blog/update-on-nov-2026-security-incident)); review how employee tokens reach source control and CI.
  127  
  128  ## Correction — 2026-11-29T14:37:44Z
  129  
  130  The WirtschaftsWoche article earlier cited for SAP leaving open whether customers must act does not carry that statement in its readable text, and it is no longer cited; the open question rests on BleepingComputer, which reports that SAP declined to say whether customers pulling SAP code from GitHub should act ([BleepingComputer, 2026-11-27](https://www.bleepingcomputer.com/news/security/sap-confirms-security-incident-after-suspicious-github-activity/)). Handelsblatt gives the Project Granite name from its own company sources, not from SPIEGEL ([Handelsblatt, 2026-11-27](https://www.handelsblatt.com/technik/ki/sap-it-sicherheitsvorfall-kunden-fordern-lueckenlose-aufklaerung/100273138.html)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -26,2 +26,2 @@ sources:
  - url: [-"https://www.tagesschau.de/wirtschaft/unternehmen/sap-hacker-angriff-100.html"-]{+"https://www.channelpartner.de/article/4253972/sap-meldet-verdachtige-aktivitaten.html"+}
    publisher: [-"tagesschau.de (dpa)"-]{+"ChannelPartner (dpa wire)"+}
@@ -71,2 +71,2 @@ evidence:
    publisher: [-"tagesschau.de (dpa)"-]{+"ChannelPartner (dpa wire)"+}
    source_url: [-"https://www.tagesschau.de/wirtschaft/unternehmen/sap-hacker-angriff-100.html"-]{+"https://www.channelpartner.de/article/4253972/sap-meldet-verdachtige-aktivitaten.html"+}
@@ -106,0 +107,8 @@ updates:
  {+- at: "2026-12-06T15:16:04Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      The dpa report that tagesschau.de carried now resolves to a section landing page, so its citations+}
{+      point to the same dpa text on ChannelPartner of 2026-11-27, which carries every quoted sentence.+}
{+    fields: [body, evidence, sources]+}
@@ -110 +118 @@ migrated_from: null
SAP told BleepingComputer and dpa that it identified suspicious activity, promptly took the necessary measures to protect its customers, and found no evidence of unauthorized access to customer business data on the investigation to date; it gave no vector, actor, discovery date or list of affected systems ([BleepingComputer, 2026-11-27](https://www.bleepingcomputer.com/news/security/sap-confirms-security-incident-after-suspicious-github-activity/); [-[tagesschau.de, 2026-11-27](https://www.tagesschau.de/wirtschaft/unternehmen/sap-hacker-angriff-100.html);-]{+[ChannelPartner (dpa), 2026-11-27](https://www.channelpartner.de/article/4253972/sap-meldet-verdachtige-aktivitaten.html);+} [Handelsblatt, 2026-11-27](https://www.handelsblatt.com/technik/ki/sap-it-sicherheitsvorfall-kunden-fordern-lueckenlose-aufklaerung/100273138.html)). A letter that dpa saw in part places the activity within SAP's platform for developer productivity and software delivery on GitHub and asks staff to check whether they must change credentials (translated from German) [-([tagesschau.de, 2026-11-27](https://www.tagesschau.de/wirtschaft/unternehmen/sap-hacker-angriff-100.html)).-]{+([ChannelPartner (dpa), 2026-11-27](https://www.channelpartner.de/article/4253972/sap-meldet-verdachtige-aktivitaten.html)).+} Handelsblatt, citing company circles, says SAP detected the incident the week before and that software development was attacked (translated from German) ([Handelsblatt, 2026-11-27](https://www.handelsblatt.com/technik/ki/sap-it-sicherheitsvorfall-kunden-fordern-lueckenlose-aufklaerung/100273138.html)).

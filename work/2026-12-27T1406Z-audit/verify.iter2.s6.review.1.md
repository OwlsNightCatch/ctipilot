# review entries/2026-08-08/dprk-contagious-interview-blast-radius-flemish-government.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 2/2, evidence 3/3, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Contagious Interview: a researcher inside the DPRK actors' servers counts 1,640 affected organisations, and a Flemish Government agency confirms a compromise"
    5  headline: "22 months inside North Korean C2 servers: a victim count, and a Flemish Government agency that confirms a compromise"
    6  summary: >
    7    Researcher Vangelis Stykas disclosed at Black Hat USA on 2026-08-05 that 22 months of access to North Korean
    8    actors' servers let him identify 1,640 impacted organisations across 57 countries, 700 to 800 of them with
    9    intrusions he calls "really damaging". Digitaal Vlaanderen, part of the Flemish Government in Belgium, confirmed
   10    to WIRED that Belgium's Centre for Cybersecurity notified it on 2026-03-03, that the affected workstation was
   11    isolated and potentially exposed credentials rotated. The dominant access route is the fake-job-interview lure.
   12    Stykas says seemingly compromised contractors widened the reach, a couple of them with access to up to 30
   13    companies.
   14  discovered_at: "2026-08-08T04:57:00Z"
   15  updated_at: null
   16  event_date: "2026-08-05"
   17  run_id: 2026-08-08T0409Z-intel
   18  priority: high
   19  immediate_action: null
   20  tags: [nation-state, espionage, data-breach, phishing, supply-chain]
   21  regions: [europe, global]
   22  sectors: [public-sector, technology, finance, healthcare]
   23  entities: [incident:nk-contagious-interview-flemish-government-2026-08, campaign:contagious-interview]
   24  techniques: [T1566, T1204.002, T1199, T1078.004]
   25  affected_products: []
   26  cves: []
   27  sources:
        … 2 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 28-35
   36  closed_sources: []
   37  evidence:
        … 3 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 38-43
   44  verification: single-source
   45  sourcing_note: "The victim count and the detail on the actors rest on one researcher's access, reported by WIRED, which also carries the statements of the Flemish government and Japan's CERT. DataBreaches.net relays the report."
   46  confidence: medium
   47  references: []
   48  deep_dive: false
   49  deep_dive_category: null
   50  org_triage: null
   51  classification:
   52    reliability: B
   53    credibility: 2
   54  watchlist_hit: false
   55  actions:
   56    - "Enumerate which external contractors, their personally-managed devices and your own developers' machines currently hold developer keys or standing access to your systems, and scope each one by what a compromise of that single device would reach. The researcher saw a couple of contractors with access to up to 30 companies."
   57  updates:
   58    - at: "2026-12-31T07:44:21Z"
   59      run_id: 2026-12-27T1406Z-audit
   60      type: correction
   61      summary: >
   62        The Flemish government does not say that a contractor's workstation was compromised, as the first
   63        version did.
   64      fields: [actions, body, headline, sourcing_note, summary, title, verification]
   65  migrated_from: null
   66  ---
   67  
   68  The interesting number in this disclosure is not the victim count. Researcher Vangelis Stykas told Black Hat USA on 2026-08-05 that nearly two years of maintained access to North Korean actors' servers — in some cases reaching the operators' own infected workstations — let him identify "1,640 companies across 57 countries" affected by the country's operations, with around 700 to 800 of them suffering intrusions he describes as "really damaging": company access, root access to servers, root access to AWS ([WIRED, 2026-08-05](https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/)).
   69  
   70  The number that changes a defender's model is 30. For many of the impacted organisations, Stykas says, seemingly compromised external contractors — who often held developer keys or access to multiple systems — vastly increased the potential blast radius of a successful attack: "I have seen a couple of contractors that had access to up to 30 companies" ([WIRED, 2026-08-05](https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/)). The initial access is the long-documented one: developers lured with fake job offers at high salaries and asked to download a program as a coding test, which silently installs malware — the technique Microsoft tracks as the Contagious Interview campaign, running since as early as 2022 ([WIRED, 2026-08-05](https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/)).
   71  
   72  Two European public bodies are named, Digitaal Vlaanderen and Italy's Supreme Judicial Council, and the Flemish one has confirmed. A spokesperson for the Flemish government told WIRED: "We can confirm that we were notified of this incident on March 3, 2026 by the Centre for Cybersecurity Belgium (CCB), following the researcher's disclosure," adding that the affected workstation was isolated, potentially exposed credentials and access were revoked and rotated, and that on its investigation the incident has been contained and remediated ([WIRED, 2026-08-05](https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/)). Japan's CERT says it confirmed the researcher's findings and worked with AEON Smart Technology on remediation ([WIRED, 2026-08-05](https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/)). Boston Children's Hospital, also named, says the incident involved a former contractor's personal device rather than its own systems ([DataBreaches.net, 2026-08-07](https://databreaches.net/2026/08/07/boston-childrens-hospital-named-in-north-korean-hacking-operation/)). Several other named organisations did not respond to WIRED. Stykas attributes broadly to North Korean operations and names no tracked cluster.
   73  
   74  **Triage:** this campaign's initial access looks like ordinary developer behaviour by design — an engineer running an unfamiliar project as part of a hiring process is a developer running an unfamiliar project. The discriminator available in telemetry is not the execution itself but its provenance and timing: a build or interpreter chain originating from a freshly cloned repository or a downloaded archive that no ticket, project or repository in the organisation accounts for, on an endpoint belonging to someone who is not being onboarded to that work.
   75  
   76  **Defender takeaway:** the Flemish statement speaks of one affected workstation and does not say whose it was. The agency learned of its own compromise from its national CERT relaying an outside researcher, five months before the public disclosure. Coinbase, by contrast, says its own controls flagged risks in a contractor's set-up before the researcher's tip ([WIRED, 2026-08-05](https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/)). For a public-sector estate the practical question is not "are our contractors trained against fake recruiters" but "what would one compromised contractor device reach".
   77  
   78  ## Correction — 2026-12-31T07:44:21Z
   79  
   80  The Flemish government does not say that a contractor's workstation was compromised, as the first version did. Its statement names only "the affected workstation" and potentially exposed credentials that were revoked and rotated ([WIRED, 2026-08-05](https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/)). The contractor's personal device belongs to the case of Boston Children's Hospital.

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: incident
title: [-"A Flemish Government agency confirms a DPRK compromise reached it through a contractor's workstation — one of 1,640 organisations-]{+"Contagious Interview:+} a researcher[-counted from-] inside the {+DPRK+} actors' [-own servers"-]{+servers counts 1,640 affected organisations, and a Flemish Government agency confirms a compromise"+}
headline: [-"Two years-]{+"22 months+} inside North Korean C2 [-infrastructure produces-]{+servers:+} a victim count,[-an EU government confirmation,-] and a [-contractor with access to 30 companies"-]{+Flemish Government agency that confirms a compromise"+}
@@ -7,7 +7,7 @@ summary: >
… Vangelis Stykas disclosed at Black Hat USA on 2026-08-05 that [-nearly two years-]{+22 months+} of[-maintained-] access to North Korean
  actors' servers let him identify 1,640 impacted organisations across 57 countries, 700 to 800 of them with
  intrusions he calls "really damaging". Digitaal Vlaanderen, part of the Flemish Government in Belgium, confirmed
  to WIRED that Belgium's Centre for Cybersecurity notified it on 2026-03-03, that the affected workstation was
  isolated and {+potentially+} exposed credentials [-rotated, and that the-]
[-  incident is contained.-]{+rotated.+} The dominant access route is the fake-job-interview [-lure, and the multiplier is-]{+lure.+}
{+  Stykas says seemingly+} compromised[-external-] contractors [-— Stykas saw some holding-]{+widened the reach, a couple of them with+} access to up to 30
  companies.
@@ -14,0 +15 @@ discovered_at: "2026-08-08T04:57:00Z"
{+updated_at: null+}
@@ -43,2 +44,2 @@ evidence:
verification: [-multi-source-]{+single-source+}
sourcing_note: "The[-primary disclosure is dated 2026-08-05, inside the developing-story window rather than the 26-hour window; it reached this run through a 2026-08-07 pickup and the story is still producing named-victim statements. The-] victim count and the[-actors' internal-] detail {+on the actors+} rest on one researcher's access, reported by [-WIRED;-]{+WIRED, which also carries the statements of+} the [-Belgian-]{+Flemish+} government[-confirmation-] and Japan's [-CERT confirmation are independent statements from-]{+CERT. DataBreaches.net relays+} the [-affected parties."-]{+report."+}
@@ -46 +46,0 @@ confidence: medium
[-update_of: null-]
@@ -56 +56,9 @@ actions:
  - "Enumerate which external [-contractors and-]{+contractors,+} their personally-managed devices {+and your own developers' machines+} currently hold developer keys or standing access to your systems, … one by what a compromise of that single device would [-reach — this campaign's blast radius came from-]{+reach. The researcher saw a couple of+} contractors [-holding-]{+with+} access to [-many organisations at once,-]{+up to 30 companies."+}
{+updates:+}
{+  - at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      The Flemish government does+} not [-from breaching each organisation separately."-]{+say that a contractor's workstation was compromised, as the first+}
{+      version did.+}
{+    fields: [actions, body, headline, sourcing_note, summary, title, verification]+}
@@ -62 +70 @@ The interesting number in this disclosure is not the victim count. Researcher Va
… is 30. For many of the impacted organisations, Stykas says, {+seemingly+} compromised external contractors — who often held developer keys or access to multiple systems — vastly increased the {+potential+} blast radius of a[-single-] successful attack: "I have seen a couple of contractors that …
@@ -64,3 +72 @@ The number that changes a defender's model is 30. For many of the impacted organ
[-One-]{+Two+} European [-government body is named-]{+public bodies are named, Digitaal Vlaanderen+} and {+Italy's Supreme Judicial Council, and the Flemish one+} has confirmed. A spokesperson for the Flemish government told WIRED: … the researcher's findings and worked with AEON Smart Technology on [-remediation.-]{+remediation ([WIRED, 2026-08-05](https://www.wired.com/story/a-security-pro-hacked-north-korean-hackers-he-found-theyd-breached-hundreds-of-networks-worldwide/)).+} Boston Children's Hospital, also named, says the incident involved a … contractor's personal device rather than its own systems ([DataBreaches.net, 2026-08-07](https://databreaches.net/2026/08/07/boston-childrens-hospital-named-in-north-korean-hacking-operation/)). [-Other-]{+Several other+} named organisations did not respond to WIRED. Stykas attributes broadly to North Korean operations and names no tracked cluster.[-**Defender takeaway:** the Belgian case is the shape to plan against, and it is the mundane one — not a breach of the agency's perimeter, but a contractor's workstation that held access to it. The disclosure route is worth noting too: the agency learned of its own compromise from its national CERT relaying an outside researcher, five months before the public disclosure, which is the realistic detection path for this class rather than internal telemetry. For a public-sector estate the practical question is not "are our contractors trained against fake recruiters" but "what would one compromised contractor device reach", and the answer is usually broader than the contract implies, because the same person is working for several other organisations at the same time.-]
@@ -68,0 +75,6 @@ One European government body is named and has confirmed. A spokesperson for the

{+**Defender takeaway:** the Flemish statement speaks of one affected workstation and does … (81 words, whole in the current state above) … trained against fake recruiters" but "what would one compromised contractor device reach".+}

{+## Correction — 2026-12-31T07:44:21Z+}

{+The Flemish government does not say that a contractor's workstation was compromised, … (47 words, whole in the current state above) … The contractor's personal device belongs to the case of Boston Children's Hospital.+}

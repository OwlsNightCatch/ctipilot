# review entries/2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap.md against 4deca8cb30a3f11e30ef24249d8694d56786546f for 2026-12-15T0355Z-intel: current state and every change whole; collapsed: sources 7/9, evidence 3/4, updates 3/4, sections 3/4 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "Booba ransomware: a new brand that hit a US water plant and then the local government behind it, from a segment its MDR provider could not see"
    5  headline: "Booba ransomware hit a water plant, then the local government behind it, from a segment outside MDR coverage"
    6  summary: >
    7    ThreatDown reports that Booba ransomware hit a US East Coast water plant in November 2026 and from there reached the local government that oversees it, from a segment its MDR agent did not cover; the encryption came from a computer that never had the agent.
    8    No victim has confirmed an entry route, and no water-supply interruption is reported.
    9    Booba has also hit a Thurgau primary school (discovered 2026-11-21, ransom refused, data restored) and a French water utility (information system down from 2026-12-03, data extracted); Unit 42 says it does not appear to run a RaaS programme.
   10  discovered_at: "2026-11-29T04:34:00Z"
   11  updated_at: "2026-12-15T04:37:10Z"
   12  event_date: "2026-11-25"
   13  run_id: 2026-11-29T0355Z-intel
   14  priority: notable
   15  immediate_action: null
   16  tags: [ransomware]
   17  regions: [us, switzerland, europe]
   18  sectors: [public-sector, water, education]
   19  entities: ["actor:booba", "incident:booba-water-plant-local-government-2026-11", "incident:primarschule-wilen-booba-2026-12", "incident:rese-eau17-booba-ransomware-2026-12"]
   20  techniques: [T1486, T1657, T1078, T1133, T1021.001, T1047]
   21  affected_products: []
   22  cves: []
   23  sources:
        … 7 sources record(s) unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, lines 24-51
   52    - url: "https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214"
   53      publisher: "Inside IT (school presidency's statement)"
   54      date: "2026-12-14"
   55      role: corroborating
   56    - url: "https://unit42.paloaltonetworks.com/booba-project-extortion/"
   57      publisher: "Palo Alto Networks Unit 42"
   58      date: "2026-12-14"
   59      role: corroborating
   60  closed_sources: []
   61  evidence:
        … 3 evidence record(s) unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, lines 62-70
   71    - quote: "This group does not appear to be using ransomware-as-a-service (RaaS) operations at this time."
   72      publisher: "Palo Alto Networks Unit 42"
   73      source_url: "https://unit42.paloaltonetworks.com/booba-project-extortion/"
   74  verification: single-source
   75  sourcing_note: "The water-plant incident rests on ThreatDown alone: the victims are unnamed and ThreatDown had no forensic access to the plant's systems. The group's profile rests on Proven Data, The Record and Unit 42, of which the first two differ on when it first posted victims and on the Frag link that Proven Data rates a low-confidence hypothesis; the Swiss school case rests on the school's statement plus the group's own claim, and the French utility case on the victim's statement."
   76  confidence: medium
   77  references: []
   78  deep_dive: false
   79  deep_dive_category: null
   80  org_triage: null
   81  classification:
   82    reliability: B
   83    credibility: 2
   84  watchlist_hit: false
   85  actions: []
   86  updates:
   87  … 2026-12-12T04:35:54Z update: A Thurgau primary school confirmed a cyberattack to Keystone-SDA that the leak-site index ransomware.live attributes to Booba Project; the report states no entry vector, data or ransom demand. It also dates the group's first activity to the end of June 2026 and lists two earlier Swiss company listings.
   96  … 2026-12-13T04:22:53Z update: RESE, the public water utility of Charente-Maritime, France, names Booba as the ransomware that stopped its whole information system from 2026-12-03 with data extracted, and says drinking-water production and wastewater treatment are unaffected, though ICI reports that the data link between its sites was cut. It is a further public-sector victim of the group.
  104  … 2026-12-13T15:08:27Z correction: The researcher report Proven Data relays describes fileless PowerShell execution on a host without EDR in at least one case, not in exactly one.
  111    - at: "2026-12-15T04:37:10Z"
  112      run_id: 2026-12-15T0355Z-intel
  113      type: update
  114      summary: >
  115        The Primarschule Wilen's own account, as Inside IT quotes its presidency, dates discovery to
  116        2026-11-21 and says data were encrypted, the ransom demand was refused and the data restored; Unit
  117        42 tracks Booba as CL-CRI-1316, says it does not appear to run a ransomware-as-a-service programme
  118        and lists stolen credentials, exposed RDP and compromised VPN access as typical entries.
  119      fields: [body, evidence, sources, sourcing_note, summary, techniques]
  120  migrated_from: null
  121  ---
  122  
  123  ThreatDown, whose MDR service covered the local government's side, says Booba ransomware hit an East Coast US water treatment plant in November and from there reached the network of the local government that oversees it ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). The network was split in two: the local government's side, which held its records and personal data, ran ThreatDown MDR, while the plant's side was managed by a separate provider without ThreatDown's agent, and that is where ThreatDown says the attack was staged and launched ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). The first alerts showed nearly every file on one monitored machine renamed to a new extension while the encryption came from another computer on the same network that had never had the agent; ThreatDown isolated 40 workstations and eight servers in one step, three machines were already encrypted and 45 were saved ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). ThreatDown had no forensic access to the plant's systems and says no indicator points to a nation-state actor ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)).
  124  
  125  Booba steals data before encrypting and publishes the names and data of organisations that do not engage, and from 2026-09-22 it posted mostly healthcare providers, county governments and schools, including a public university ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)). Merrimack County, New Hampshire, a listed victim, lost its dispatchers' access to criminal data ([The Record, 2026-10-05](https://therecord.media/ransomware-university-illinois-chicago)). SentinelOne's Brett Williams said the group appears to be a rebrand of the Frag ransomware ([The Record, 2026-10-05](https://therecord.media/ransomware-university-illinois-chicago)), which Proven Data treats as a low-confidence hypothesis; no victim confirms a route, though an unconfirmed researcher report that Proven Data relays names exposed RDP and phishing and, in at least one case, fileless execution through an interactive PowerShell session on a host with no EDR agent ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).
  126  
  127  **Exposure:** a municipal, cantonal or institutional network whose segments include another provider's estate, such as a utility, a school or a hospital run by a third party, where one provider's agent or monitoring does not cover every host; the ThreatDown case shows the lateral step crossing exactly that line ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)).
  128  
  129  **Detection:** endpoint ransomware alerts for mass file renames to a new extension on a monitored host whose writes arrive over the network from another machine; the machine to find is the remote writer, so compare the hosts that appear as network sources of file writes with the inventory of hosts that run the agent ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). No victim has confirmed an entry route, so the earlier signal is unknown; the unconfirmed reports point to exposed RDP and phishing, and Unit 42 names credentials from infostealer logs and compromised VPN access as typical entries ([Palo Alto Networks Unit 42, 2026-12-14](https://unit42.paloaltonetworks.com/booba-project-extortion/)).
  130  
  131  **Defender takeaway:** list the hosts and segments that sit outside your detection coverage, networks shared with a utility or another provider first, and give them an agent or an isolation path before an intruder finds them. When an incident hits one side of a split network, keep the covered side disconnected until the other side is confirmed clean, as ThreatDown advised its customer ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). Proven Data's checklist for the group, built on those unconfirmed routes, is phishing-resistant MFA on all remote access and RDP taken off the internet or placed behind a VPN or gateway that requires such MFA ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).
  132  
  133  ## Update — 2026-12-12T04:35:54Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 189 words, lines 133-138
  139  ## Update — 2026-12-13T04:22:53Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 165 words, lines 139-144
  145  ## Correction — 2026-12-13T15:08:27Z   … unchanged since 4deca8cb30a3f11e30ef24249d8694d56786546f, 33 words, lines 145-148
  149  ## Update — 2026-12-15T04:37:10Z
  150  
  151  Inside IT quotes Barbara Jaeger of the Primarschule Wilen's presidency: the school discovered the attack on 21 November, data were also encrypted, and devices and the IT infrastructure were unusable or restricted for some days, while teaching largely went on as usual ([Inside IT, 2026-12-14](https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214)). That discovery precedes the attack date ransomware.live gave, the Wednesday before Nau.ch's article of 2026-12-11 ([Nau.ch, 2026-12-11](https://www.nau.ch/news/schweiz/cyberkriminelle-greifen-ostschweizer-primarschule-an-67214550)). The school reported the incident to the police with its IT provider and filed a complaint against unknown persons, and says it did not give in to the ransom demand and could restore the data ([Inside IT, 2026-12-14](https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214)). Booba claims a 28 GB data package and threatens to publish it on the dark web; the school says it is still unclear whether data of teachers and pupils left ([Inside IT, 2026-12-14](https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214)). Inside IT counts 95 victims published by 14 December, three of them Swiss ([Inside IT, 2026-12-14](https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214)).
  152  
  153  Unit 42 tracks the group as cluster CL-CRI-1316 and says it does not appear to run a ransomware-as-a-service programme, and that researchers found no public affiliate recruitment posts, dark web forum presence or Telegram channels tied to the group ([Palo Alto Networks Unit 42, 2026-12-14](https://unit42.paloaltonetworks.com/booba-project-extortion/)). It describes initial access as typically compromised credentials from infostealer logs, exposed RDP or compromised VPN access, with RDP and Windows Management Instrumentation for lateral movement ([Palo Alto Networks Unit 42, 2026-12-14](https://unit42.paloaltonetworks.com/booba-project-extortion/)). In its ordering of victim countries the United States leads with roughly 70% of the geographically identified victims, then Canada and Switzerland, and it counts over a dozen municipal and county bodies among the victims ([Palo Alto Networks Unit 42, 2026-12-14](https://unit42.paloaltonetworks.com/booba-project-extortion/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 4deca8cb30a3f11e30ef24249d8694d56786546f: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7,7 +7,3 @@ summary: >
  ThreatDown reports that Booba [-ransomware, a brand that appeared this summer,-]{+ransomware+} hit a US East Coast water plant in November 2026 and from there reached the[-network of the-] local government that oversees [-it; ThreatDown says the attack was staged and launched on the plant side, which-]{+it, from a segment+} its MDR agent did not [-cover, and that-]{+cover;+} the encryption came from a computer that never had the [-agent; it isolated 48 machines on the-]
[-  government side and saved 45.-]{+agent.+}
  No victim has confirmed an entry [-route-]{+route,+} and no {+water-supply+} interruption[-of water supply-] is [-reported; Proven Data says the group-]{+reported.+}
{+  Booba+} has [-posted mostly healthcare providers,-]
[-  county governments and schools since 2026-09-22.-]
[-  A-]{+also hit a+} Thurgau primary school [-confirmed to Keystone-SDA, as reported on 2026-12-11,-]{+(discovered 2026-11-21, ransom refused, data restored) and+} a [-cyberattack that ransomware.live attributes to Booba Project. RESE, the public-]{+French+} water utility [-of Charente-Maritime, France, names Booba as the ransomware that stopped its whole information-]{+(information+} system {+down+} from [-2026-12-03 with-]{+2026-12-03,+} data [-extracted, and-]{+extracted); Unit 42+} says [-water production and treatment are unaffected, though ICI reports that the data link between its sites was cut.-]{+it does not appear to run a RaaS programme.+}
@@ -15 +11 @@ discovered_at: "2026-11-29T04:34:00Z"
updated_at: [-"2026-12-13T04:22:53Z"-]{+"2026-12-15T04:37:10Z"+}
@@ -24 +20 @@ entities: ["actor:booba", "incident:booba-water-plant-local-government-2026-11",
techniques: [T1486, [-T1657]-]{+T1657, T1078, T1133, T1021.001, T1047]+}
@@ -55,0 +52,8 @@ sources:
  {+- url: "https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214"+}
{+    publisher: "Inside IT (school presidency's statement)"+}
{+    date: "2026-12-14"+}
{+    role: corroborating+}
{+  - url: "https://unit42.paloaltonetworks.com/booba-project-extortion/"+}
{+    publisher: "Palo Alto Networks Unit 42"+}
{+    date: "2026-12-14"+}
{+    role: corroborating+}
@@ -66,0 +71,3 @@ evidence:
  {+- quote: "This group does not appear to be using ransomware-as-a-service (RaaS) operations at this time."+}
{+    publisher: "Palo Alto Networks Unit 42"+}
{+    source_url: "https://unit42.paloaltonetworks.com/booba-project-extortion/"+}
@@ -68,2 +75 @@ verification: single-source
sourcing_note: [->-]
[-  The-]{+"The+} water-plant incident rests on ThreatDown alone: the victims are unnamed … to the plant's systems. The group's profile rests on Proven [-Data and-]{+Data,+} The [-Record,-]{+Record and Unit 42, of+} which {+the first two+} differ on when it first posted victims and on [-how firmly it is tied to Frag, which-]{+the Frag link that+} Proven Data rates a low-confidence [-hypothesis,-]{+hypothesis;+} the Swiss school case rests on the school's {+statement plus the group's+} own [-confirmation relayed by Keystone-SDA and on ransomware.live's attribution,-]{+claim,+} and the French utility case[-rests-] on [-RESE's own communiqué.-]{+the victim's statement."+}
@@ -104,0 +111,9 @@ updates:
  {+- at: "2026-12-15T04:37:10Z"+}
{+    run_id: 2026-12-15T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      The Primarschule Wilen's own account, as Inside IT quotes its presidency, dates discovery to+}
{+      2026-11-21 and says data were encrypted, the ransom demand was refused and the data restored; Unit+}
{+      42 tracks Booba as CL-CRI-1316, says it does not appear to run a ransomware-as-a-service programme+}
{+      and lists stolen credentials, exposed RDP and compromised VPN access as typical entries.+}
{+    fields: [body, evidence, sources, sourcing_note, summary, techniques]+}
@@ -110 +125 @@ ThreatDown, whose MDR service covered the local government's side, says Booba ra
… 2026-10-05](https://therecord.media/ransomware-university-illinois-chicago)), which Proven Data treats as a low-confidence hypothesis; no[-public investigation has reconstructed how Booba gets in, and no-] victim confirms a route, though an unconfirmed researcher report that …
@@ -114 +129 @@ Booba steals data before encrypting and publishes the names and data of organisa
… is unknown; the unconfirmed reports point to exposed RDP and [-phishing.-]{+phishing, and Unit 42 names credentials from infostealer logs and compromised VPN access as typical entries ([Palo Alto Networks Unit 42, 2026-12-14](https://unit42.paloaltonetworks.com/booba-project-extortion/)).+}
@@ -132,0 +148,6 @@ The researcher report Proven Data relays describes fileless execution through an

{+## Update — 2026-12-15T04:37:10Z+}

{+Inside IT quotes Barbara Jaeger of the Primarschule Wilen's presidency: the school … (149 words, whole in the current state above) … victims published by 14 December, three of them Swiss ([Inside IT, 2026-12-14](https://www.inside-it.ch/cyberkriminelle-greifen-primarschule-wilen-an-20261214)).+}

{+Unit 42 tracks the group as cluster CL-CRI-1316 and says it does … (118 words, whole in the current state above) … and county bodies among the victims ([Palo Alto Networks Unit 42, 2026-12-14](https://unit42.paloaltonetworks.com/booba-project-extortion/)).+}

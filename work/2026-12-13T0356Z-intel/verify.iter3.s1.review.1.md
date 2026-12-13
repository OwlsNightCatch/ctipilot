# review entries/2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap.md against 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec for 2026-12-13T0356Z-intel: current state and every change whole; collapsed: sources 4/7, evidence 3/3, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "Booba ransomware: a new brand that hit a US water plant and then the local government behind it, from a segment its MDR provider could not see"
    5  headline: "Booba ransomware hit a water plant, then the local government behind it, from a segment outside MDR coverage"
    6  summary: >
    7    ThreatDown reports that Booba ransomware, a brand that appeared this summer, hit a US East Coast water plant in November 2026 and
    8    from there reached the network of the local government that oversees it; ThreatDown says the attack was staged and launched on the plant side, which its
    9    MDR agent did not cover, and that the encryption came from a computer that never had the agent; it isolated 48 machines on the
   10    government side and saved 45. No victim has confirmed an
   11    entry route and no interruption of water supply is reported; Proven Data says the group has posted mostly healthcare providers,
   12    county governments and schools since 2026-09-22.
   13    A Thurgau primary school confirmed to Keystone-SDA, as reported on 2026-12-11, a cyberattack that ransomware.live attributes to Booba Project. RESE, the public water utility of Charente-Maritime, France, names Booba as the ransomware that stopped its whole information system from 2026-12-03 with data extracted, and says water production and treatment are unaffected, though ICI reports that the data link between its sites was cut.
   14  discovered_at: "2026-11-29T04:34:00Z"
   15  updated_at: "2026-12-13T04:22:53Z"
   16  event_date: "2026-11-25"
   17  run_id: 2026-11-29T0355Z-intel
   18  priority: notable
   19  immediate_action: null
   20  tags: [ransomware]
   21  regions: [us, switzerland, europe]
   22  sectors: [public-sector, water, education]
   23  entities: ["actor:booba", "incident:booba-water-plant-local-government-2026-11", "incident:primarschule-wilen-booba-2026-12", "incident:rese-eau17-booba-ransomware-2026-12"]
   24  techniques: [T1486, T1657]
   25  affected_products: []
   26  cves: []
   27  sources:
        … 4 sources record(s) unchanged since 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec, lines 28-43
   44    - url: "https://www.rese.fr/actualites/cyberattaque"
   45      publisher: "RESE (Eau 17 syndicate)"
   46      date: "2026-12-11"
   47      role: corroborating
   48    - url: "https://www.ici.fr/nouvelle-aquitaine/charente-maritime-17/le-service-d-eau-potable-de-charente-maritime-victime-d-une-cyberattaque-1033203"
   49      publisher: "ICI (Radio France)"
   50      date: "2026-12-11"
   51      role: corroborating
   52    - url: "https://fuitesinfos.fr/article/2026-12-11-rese"
   53      publisher: "Fuites Infos"
   54      date: "2026-12-12"
   55      role: corroborating
   56  closed_sources: []
   57  evidence:
        … 3 evidence record(s) unchanged since 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec, lines 58-66
   67  verification: single-source
   68  sourcing_note: >
   69    The water-plant incident rests on ThreatDown alone: the victims are unnamed and ThreatDown had no forensic access to the plant's systems. The group's profile rests on Proven Data and The Record, which differ on when it first posted victims and on how firmly it is tied to Frag, which Proven Data rates a low-confidence hypothesis, the Swiss school case rests on the school's own confirmation relayed by Keystone-SDA and on ransomware.live's attribution, and the French utility case rests on RESE's own communiqué.
   70  confidence: medium
   71  references: []
   72  deep_dive: false
   73  deep_dive_category: null
   74  org_triage: null
   75  classification:
   76    reliability: B
   77    credibility: 2
   78  watchlist_hit: false
   79  actions: []
   80  updates:
   81  … 2026-12-12T04:35:54Z update: A Thurgau primary school confirmed a cyberattack to Keystone-SDA that the leak-site index ransomware.live attributes to Booba Project; the report states no entry vector, data or ransom demand. It also dates the group's first activity to the end of June 2026 and lists two earlier Swiss company listings.
   90    - at: "2026-12-13T04:22:53Z"
   91      run_id: 2026-12-13T0356Z-intel
   92      type: update
   93      summary: >
   94        RESE, the public water utility of Charente-Maritime, France, names Booba as the ransomware that
   95        stopped its whole information system from 2026-12-03 with data extracted, and says drinking-water
   96        production and wastewater treatment are unaffected, though ICI reports that the data link between its sites was cut. It is a further public-sector victim of the group
   97        and the first of the named victims whose own statement names the ransomware.
   98      fields: [body, entities, regions, sources, sourcing_note, summary]
   99  migrated_from: null
  100  ---
  101  
  102  ThreatDown, whose MDR service covered the local government's side, says Booba ransomware hit an East Coast US water treatment plant in November and from there reached the network of the local government that oversees it ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). The network was split in two: the local government's side, which held its records and personal data, ran ThreatDown MDR, while the plant's side was managed by a separate provider without ThreatDown's agent, and that is where ThreatDown says the attack was staged and launched ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). The first alerts showed nearly every file on one monitored machine renamed to a new extension while the encryption came from another computer on the same network that had never had the agent; ThreatDown isolated 40 workstations and eight servers in one step, three machines were already encrypted and 45 were saved ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). ThreatDown had no forensic access to the plant's systems, found no evidence that water operations were disrupted and says no indicator points to a nation-state actor ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)).
  103  
  104  Booba steals data before encrypting and publishes the names and data of organisations that do not engage, and from 2026-09-22 it posted mostly healthcare providers, county governments and schools, including a public university ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)). Merrimack County, New Hampshire, a listed victim, lost its dispatchers' access to criminal data ([The Record, 2026-10-05](https://therecord.media/ransomware-university-illinois-chicago)). SentinelOne's Brett Williams said the group appears to be a rebrand of the Frag ransomware ([The Record, 2026-10-05](https://therecord.media/ransomware-university-illinois-chicago)), which Proven Data treats as a low-confidence hypothesis; no public investigation has reconstructed how Booba gets in, and no victim confirms a route, though an unconfirmed researcher report that Proven Data relays names exposed RDP and phishing and, in one case, fileless execution through an interactive PowerShell session on a host with no EDR agent ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).
  105  
  106  **Exposure:** a municipal, cantonal or institutional network whose segments include another provider's estate, such as a utility, a school or a hospital run by a third party, where one provider's agent or monitoring does not cover every host; the ThreatDown case shows the lateral step crossing exactly that line ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)).
  107  
  108  **Detection:** endpoint ransomware alerts for mass file renames to a new extension on a monitored host whose writes arrive over the network from another machine; the machine to find is the remote writer, so compare the hosts that appear as network sources of file writes with the inventory of hosts that run the agent ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). No victim has confirmed an entry route, so the earlier signal is unknown; the unconfirmed reports point to exposed RDP and phishing.
  109  
  110  **Defender takeaway:** list the hosts and segments that sit outside your detection coverage, networks shared with a utility or another provider first, and give them an agent or an isolation path before an intruder finds them. When an incident hits one side of a split network, keep the covered side disconnected until the other side is confirmed clean, as ThreatDown advised its customer ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). Proven Data's checklist for the group, built on those unconfirmed routes, is phishing-resistant MFA on all remote access and RDP taken off the internet or placed behind a VPN or gateway that requires such MFA ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).
  111  
  112  ## Update — 2026-12-12T04:35:54Z   … unchanged since 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec, 189 words, lines 112-117
  118  ## Update — 2026-12-13T04:22:53Z
  119  
  120  RESE, the public water and sanitation utility of the Eau 17 syndicate in Charente-Maritime, France, says on its own site that it detected a sophisticated ransomware attack, identified under the name Booba, on Thursday 2026-12-03 at 16:30, combining intrusion, data extraction and system encryption ([RESE, 2026-12-11](https://www.rese.fr/actualites/cyberattaque)). RESE says its entire information system is stopped and the whole operating perimeter affected, that drinking-water production and wastewater treatment installations are not affected, and that regulatory declarations were made to ANSSI and the CNIL because of a personal-data extraction ([RESE](https://www.rese.fr/actualites/cyberattaque)).
  121  
  122  ICI reports that data from the sites no longer reached the water manager, and Eau 17's director general told it that, even with an IT intrusion, there is no takeover of the installations; RESE does not yet know the nature or scale of the stolen data and calls its 186,000 customers to vigilance ([ICI, 2026-12-11](https://www.ici.fr/nouvelle-aquitaine/charente-maritime-17/le-service-d-eau-potable-de-charente-maritime-victime-d-une-cyberattaque-1033203)). No entry route is stated in the sources, and as of 2026-12-12 Fuites Infos had spotted no claim against RESE ([Fuites Infos, 2026-12-12](https://fuitesinfos.fr/article/2026-12-11-rese)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 6a5743d1d3466a1e6ce1e9d19e7d123dabfca0ec: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -11 +11 @@ summary: >
  entry route and no [-water-service disruption-]{+interruption of water supply+} is reported; Proven Data says the group has posted mostly …
@@ -13 +13 @@ summary: >
… on 2026-12-11, a cyberattack that ransomware.live attributes to Booba Project. {+RESE, the public water utility of Charente-Maritime, France, names Booba as the … (44 words, whole in the current state above) … though ICI reports that the data link between its sites was cut.+}
@@ -15 +15 @@ discovered_at: "2026-11-29T04:34:00Z"
updated_at: [-"2026-12-12T04:35:54Z"-]{+"2026-12-13T04:22:53Z"+}
@@ -21 +21 @@ tags: [ransomware]
regions: [us, [-switzerland]-]{+switzerland, europe]+}
@@ -23 +23 @@ sectors: [public-sector, water, education]
entities: ["actor:booba", "incident:booba-water-plant-local-government-2026-11", [-"incident:primarschule-wilen-booba-2026-12"]-]{+"incident:primarschule-wilen-booba-2026-12", "incident:rese-eau17-booba-ransomware-2026-12"]+}
@@ -43,0 +44,12 @@ sources:
  {+- url: "https://www.rese.fr/actualites/cyberattaque"+}
{+    publisher: "RESE (Eau 17 syndicate)"+}
{+    date: "2026-12-11"+}
{+    role: corroborating+}
{+  - url: "https://www.ici.fr/nouvelle-aquitaine/charente-maritime-17/le-service-d-eau-potable-de-charente-maritime-victime-d-une-cyberattaque-1033203"+}
{+    publisher: "ICI (Radio France)"+}
{+    date: "2026-12-11"+}
{+    role: corroborating+}
{+  - url: "https://fuitesinfos.fr/article/2026-12-11-rese"+}
{+    publisher: "Fuites Infos"+}
{+    date: "2026-12-12"+}
{+    role: corroborating+}
@@ -57 +69 @@ sourcing_note: >
… tied to Frag, which Proven Data rates a low-confidence hypothesis,[-and-] the Swiss school case rests on the school's own confirmation relayed by Keystone-SDA and on ransomware.live's [-attribution.-]{+attribution, and the French utility case rests on RESE's own communiqué.+}
@@ -77,0 +90,9 @@ updates:
  {+- at: "2026-12-13T04:22:53Z"+}
{+    run_id: 2026-12-13T0356Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      RESE, the public water utility of Charente-Maritime, France, names Booba as the ransomware that+}
{+      stopped its whole information system from 2026-12-03 with data extracted, and says drinking-water+}
{+      production and wastewater treatment are unaffected, though ICI reports that the data link between its sites was cut. It is a further public-sector victim of the group+}
{+      and the first of the named victims whose own statement names the ransomware.+}
{+    fields: [body, entities, regions, sources, sourcing_note, summary]+}
@@ -95,0 +117,6 @@ The article dates the group's first activity to the end of June 2026 ([Nau.ch, 2

{+## Update — 2026-12-13T04:22:53Z+}

{+RESE, the public water and sanitation utility of the Eau 17 syndicate … (87 words, whole in the current state above) … made to ANSSI and the CNIL because of a personal-data extraction ([RESE](https://www.rese.fr/actualites/cyberattaque)).+}

{+ICI reports that data from the sites no longer reached the water … (78 words, whole in the current state above) … 2026-12-12 Fuites Infos had spotted no claim against RESE ([Fuites Infos, 2026-12-12](https://fuitesinfos.fr/article/2026-12-11-rese)).+}

# review entries/2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 7/7, evidence 3/3, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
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
        … 7 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 28-55
   56  closed_sources: []
   57  evidence:
        … 3 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 58-66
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
   90  … 2026-12-13T04:22:53Z update: RESE, the public water utility of Charente-Maritime, France, names Booba as the ransomware that stopped its whole information system from 2026-12-03 with data extracted, and says drinking-water production and wastewater treatment are unaffected, though ICI reports that the data link between its sites was cut. It is a further public-sector victim of the group.
   98    - at: "2026-12-13T15:08:27Z"
   99      run_id: 2026-12-13T1406Z-audit
  100      type: correction
  101      summary: >
  102        The researcher report Proven Data relays describes fileless PowerShell execution on a host without
  103        EDR in at least one case, not in exactly one.
  104      fields: [body]
  105  migrated_from: null
  106  ---
  107  
  108  ThreatDown, whose MDR service covered the local government's side, says Booba ransomware hit an East Coast US water treatment plant in November and from there reached the network of the local government that oversees it ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). The network was split in two: the local government's side, which held its records and personal data, ran ThreatDown MDR, while the plant's side was managed by a separate provider without ThreatDown's agent, and that is where ThreatDown says the attack was staged and launched ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). The first alerts showed nearly every file on one monitored machine renamed to a new extension while the encryption came from another computer on the same network that had never had the agent; ThreatDown isolated 40 workstations and eight servers in one step, three machines were already encrypted and 45 were saved ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). ThreatDown had no forensic access to the plant's systems and says no indicator points to a nation-state actor ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)).
  109  
  110  Booba steals data before encrypting and publishes the names and data of organisations that do not engage, and from 2026-09-22 it posted mostly healthcare providers, county governments and schools, including a public university ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)). Merrimack County, New Hampshire, a listed victim, lost its dispatchers' access to criminal data ([The Record, 2026-10-05](https://therecord.media/ransomware-university-illinois-chicago)). SentinelOne's Brett Williams said the group appears to be a rebrand of the Frag ransomware ([The Record, 2026-10-05](https://therecord.media/ransomware-university-illinois-chicago)), which Proven Data treats as a low-confidence hypothesis; no public investigation has reconstructed how Booba gets in, and no victim confirms a route, though an unconfirmed researcher report that Proven Data relays names exposed RDP and phishing and, in at least one case, fileless execution through an interactive PowerShell session on a host with no EDR agent ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).
  111  
  112  **Exposure:** a municipal, cantonal or institutional network whose segments include another provider's estate, such as a utility, a school or a hospital run by a third party, where one provider's agent or monitoring does not cover every host; the ThreatDown case shows the lateral step crossing exactly that line ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)).
  113  
  114  **Detection:** endpoint ransomware alerts for mass file renames to a new extension on a monitored host whose writes arrive over the network from another machine; the machine to find is the remote writer, so compare the hosts that appear as network sources of file writes with the inventory of hosts that run the agent ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). No victim has confirmed an entry route, so the earlier signal is unknown; the unconfirmed reports point to exposed RDP and phishing.
  115  
  116  **Defender takeaway:** list the hosts and segments that sit outside your detection coverage, networks shared with a utility or another provider first, and give them an agent or an isolation path before an intruder finds them. When an incident hits one side of a split network, keep the covered side disconnected until the other side is confirmed clean, as ThreatDown advised its customer ([ThreatDown, 2026-11-25](https://www.threatdown.com/blog/ransomware-water-plant-local-government/)). Proven Data's checklist for the group, built on those unconfirmed routes, is phishing-resistant MFA on all remote access and RDP taken off the internet or placed behind a VPN or gateway that requires such MFA ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).
  117  
  118  ## Update — 2026-12-12T04:35:54Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 189 words, lines 118-123
  124  ## Update — 2026-12-13T04:22:53Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 165 words, lines 124-129
  130  ## Correction — 2026-12-13T15:08:27Z
  131  
  132  The researcher report Proven Data relays describes fileless execution through an interactive PowerShell session on a host with no EDR agent in at least one case, not in exactly one ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -97,0 +98,7 @@ updates:
  {+- at: "2026-12-13T15:08:27Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      The researcher report Proven Data relays describes fileless PowerShell execution on a host without+}
{+      EDR in at least one case, not in exactly one.+}
{+    fields: [body]+}
@@ -103 +110 @@ ThreatDown, whose MDR service covered the local government's side, says Booba ra
… Proven Data relays names exposed RDP and phishing and, in {+at least+} one case, fileless execution through an interactive PowerShell session on …
@@ -121,0 +129,4 @@ ICI reports that data from the sites no longer reached the water manager, and Ea

{+## Correction — 2026-12-13T15:08:27Z+}

{+The researcher report Proven Data relays describes fileless execution through an interactive PowerShell session on a host with no EDR agent in at least one case, not in exactly one ([Proven Data, 2026-10-16](https://www.provendata.com/blog/booba-project-ransomware)).+}

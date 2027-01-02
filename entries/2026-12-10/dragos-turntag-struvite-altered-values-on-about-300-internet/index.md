---
schema: 1
kind: threat
title: "Dragos names TURNTAG, the tenth ICS malware, and the STRUVITE group that altered values on about 300 internet-exposed CompactLogix PLCs"
headline: "Dragos: STRUVITE ran TURNTAG against about 300 internet-exposed Rockwell PLCs with no exploit or credentials"
summary: >
  Dragos reports that a group it tracks as STRUVITE ran two waves in late July 2026 against internet-exposed Rockwell Automation controllers, first locking operators out of nearly 2,000 MicroLogix controllers, then running a new tool, TURNTAG, against about 300 CompactLogix PLCs, about 97 percent of which show altered values; TURNTAG needs no exploit and no credentials.
  Controllers reachable from the internet are the exposure, and Dragos recommends reviewing EtherNet/IP and CIP sessions between controllers and external addresses.
discovered_at: "2026-12-10T04:51:22Z"
updated_at: null
event_date: "2026-12-09"
run_id: 2026-12-10T0355Z-intel
priority: notable
immediate_action: null
tags: [ot-ics]
regions: [global, us]
sectors: [water, energy]
entities: ["malware:turntag", "actor:struvite"]
techniques: [T1059.006, T1565.001]
affected_products: ["Rockwell Automation CompactLogix", "Rockwell Automation MicroLogix"]
cves: []
sources:
  - url: "https://www.dragos.com/blog/turntag-ics-malware-struvite"
    publisher: "Dragos"
    date: "2026-12-09"
    role: primary
  - url: "https://thehackernews.com/2026/12/new-turntag-malware-alters-alarm-and.html"
    publisher: "The Hacker News"
    date: "2026-12-09"
    role: corroborating
closed_sources: []
evidence:
  - quote: "Dragos discovered that TURNTAG requires no exploit or credentials to run its attacks."
    publisher: "Dragos"
    source_url: "https://www.dragos.com/blog/turntag-ics-malware-struvite"
verification: single-source
sourcing_note: >
  Dragos's own post is the only first-hand account read; its full technical analysis and group profile are offered to its xOT Threat Intelligence customers. The Hacker News relays the post and quotes more of Dragos's report.
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 3
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---

Dragos names TURNTAG, which it counts as the tenth known ICS malware, and a group it tracks as STRUVITE that ran two waves against internet-exposed Rockwell Automation controllers in late July 2026 ([Dragos, 2026-12-09](https://www.dragos.com/blog/turntag-ics-malware-struvite)). The first wave locked operators out of nearly 2,000 MicroLogix controllers, and the second, dated July 28-31, 2026 on Dragos's timeline, ran TURNTAG against over 300 CompactLogix PLCs, about 97 percent of which show altered values ([Dragos, 2026-12-09](https://www.dragos.com/blog/turntag-ics-malware-struvite)). The Hacker News says the first wave targeted about 1,800 MicroLogix controllers ([The Hacker News, 2026-12-09](https://thehackernews.com/2026/12/new-turntag-malware-alters-alarm-and.html)). Dragos says TURNTAG requires no exploit or credentials, and that the controllers it affected were those the adversary could reach from the internet ([Dragos, 2026-12-09](https://www.dragos.com/blog/turntag-ics-malware-struvite)). Impacts span the water, oil and gas and electric sectors in more than two dozen countries, predominantly the United States, and Dragos has not corroborated a CyberAv3ngers connection and tracks STRUVITE as a separate group ([Dragos, 2026-12-09](https://www.dragos.com/blog/turntag-ics-malware-struvite)), while The Hacker News reports an overlap with Cyber Aveng3rs that Dragos's own post does not corroborate ([The Hacker News, 2026-12-09](https://thehackernews.com/2026/12/new-turntag-malware-alters-alarm-and.html)). The Hacker News, relaying Dragos, calls TURNTAG a small Python tool that reads and writes controller configuration values the way an operator would ([The Hacker News, 2026-12-09](https://thehackernews.com/2026/12/new-turntag-malware-alters-alarm-and.html)).

**Exposure:** a Rockwell controller reachable from the internet is the exposed set, with MicroLogix 1100 and 1400 and CompactLogix the families Dragos names as hit, because the tool needs no exploit or credentials, and Dragos says the activity matters most to owners with controllers at small or remote sites behind cellular gateways ([Dragos, 2026-12-09](https://www.dragos.com/blog/turntag-ics-malware-struvite)). The first wave hit MicroLogix 1100 and 1400 controllers and the second CompactLogix PLCs, and The Hacker News adds that TURNTAG fails against CompactLogix controllers where CIP Security is enabled ([Dragos, 2026-12-09](https://www.dragos.com/blog/turntag-ics-malware-struvite); [The Hacker News, 2026-12-09](https://thehackernews.com/2026/12/new-turntag-malware-alters-alarm-and.html)). Without a known-good record of controller values an owner cannot easily confirm that values changed ([Dragos, 2026-12-09](https://www.dragos.com/blog/turntag-ics-malware-struvite)).

**Detection:** network telemetry on the controller segment: Dragos recommends reviewing EtherNet/IP and CIP sessions between controllers and external addresses, and its timeline records that the first wave changed controller passwords and IP addresses ([Dragos, 2026-12-09](https://www.dragos.com/blog/turntag-ics-malware-struvite)). Dragos's Jay Deen says TURNTAG extended alarm and fault timers, forced bypass and shutdown-status bits, moved limits out of range, switched equipment on and turned alarm notifications off or redirected them, which are the values to compare first ([The Hacker News, 2026-12-09](https://thehackernews.com/2026/12/new-turntag-malware-alters-alarm-and.html)).

**Defender takeaway:** know which Rockwell controllers are reachable from the internet and which sources communicate with them, and for controllers that were reachable compare current values with a known-good record ([Dragos, 2026-12-09](https://www.dragos.com/blog/turntag-ics-malware-struvite)).

**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-13T04:31:44Z · ended_at=2026-12-13T04:37:33Z · duration_seconds=349

## Verification report: 2026-12-13T0356Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim b92ee1ebac · "([Sophos CTU, 2026-12-11](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys)); sources[] date: "2026-12-11""
  The Sophos page's JSON-LD datePublished is 2026-12-09 and its body opens the log with 'December 9: Initial release'; the Weaxor passage sits in a 'December 11 21:06 UTC' in-place update. The citation label and the sources[] record carry 2026-12-11, two days off the publication date, and the clause does not name the update. Label it 2026-12-09 (sources[] date too) and say in the prose that Sophos's post was updated on 2026-12-11 with the ransomware telemetry.
  class: date

#3 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 325575e0a1 · "532 internet-facing IIS servers in 56 countries (United States 155, Iran 73, China 59, United Kingdom 33, Netherlands 29)"
  SOCRadar's page gives the per-country figures as loader endpoints, not servers: 'loaders were in place on 532 hosts across 594 host and port endpoints' and 'The United States had the most loader endpoints (155), followed by Iran (73), China (59), the United Kingdom (33) and the Netherlands (29).' The entry hangs endpoint counts under the 532-server figure. Say 'loader endpoints' for the parenthesis.
  class: count

#4 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · claim 8d503d6dcf · "Eau 17's director general told ICI that data from the sites no longer reached the water manager and that, even with an IT intrusion, there is no takeover of the installations"
  On the ICI page 'Les données ne remontaient plus au gestionnaire de l'eau potable' is the reporter's own sentence after 'La cyberattaque a en revanche impacté la transmission d'information entre les différents sites de la RESE'; Hortense Bret's quoted words are 'On a redéployé des agents sur le terrain' and 'Même s'il y a une intrusion informatique, il n'y a pas de prise en main de nos installations'. Attribute only the no-takeover statement to her and give the data-transmission loss as ICI's report.
  class: attribution

### F4 Unsupported / hallucinated facts

#2 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 325575e0a1 · "the counts come from the operator's own files and no second vendor confirms them"
  The entry's own Hudson Rock source reports the same operator workspace with the same figures: '594 distinct application endpoints were marked successful, spanning 532 host identifiers', '576 endpoints across 514 distinct host identifiers were marked accessible', '25,405 Initial target entries' (SOCRadar: '532 hosts with a loader, 576 of 594 endpoints alive', '25,405 internet-facing IIS endpoints', last check 19:45 UTC on 2026-12-10, Hudson Rock checks 19:11 to 19:45 UTC the same day). So a second vendor does report these counts, from the same operator files; the record summary itself says 'SOCRadar and Hudson Rock describe a second operator's loaders', and the body presents the 532 hosts and the 527 hosts as separate datasets. Replace with 'no victim-side confirmation; Hudson Rock reports the same workspace from the same files' and state that the two posts describe one operator.
  class: scope

#5 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · claim fb71bc4efb · "It is a third public-sector victim of the group and the first whose own statement names it."
  The entry's own body and cited pages list more public-sector victims than three: 'Merrimack County, New Hampshire, a listed victim' (The Record: 'small county governments, including Merrimack County'), the University of Illinois Chicago College of Medicine (The Record: 'The attack was claimed ... by a ransomware gang known as Booba'), Proven Data's 'county governments and schools, including a public university', plus the US local government and the Thurgau school. The count is derived from the entry's three tracked incidents but reads as the group's victim count and no cited page states it. Drop the ordinal ('a further public-sector victim') and scope the 'first whose own statement names it' to the victims this entry covers.
  class: count

### F7 Drop

#7 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · "(low confidence) Booba entry title: 'a new brand that hit a US water plant and then the local government behind it, from a segment its MDR provider could not see'"
  (low confidence) The RESE (Charente-Maritime) ransomware is a separate incident in another country with no MDR-coverage angle, filed as an update under a title and headline about the US MDR gap, and it has its own registry key (incident:rese-eau17-booba-ransomware-2026-12). Consider a new entry for it, or at least retitle the entry as the actor's victim record so the update does not read as a new finding about the MDR gap.

### F9 Surface contradiction

#6 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · claim caefdc193d · "(low confidence) No victim has confirmed an entry route and no water-service disruption is reported"
  (low confidence) The summary now also covers RESE, where ICI reports 'Les données ne remontaient plus au gestionnaire de l'eau potable' and agents were redeployed, and RESE says 'le fonctionnement quotidien des services est fortement perturbé' (supply itself uninterrupted). 'No water-service disruption is reported' reads against that unless it is scoped to the US plant, or reworded to 'no interruption of water supply'.
  class: scope

### Verdict

NEEDS_FIXES (truth: 5, editorial: 0, advisory: 2)

Coverage: no missed angle found (one WebSearch for a Swiss NemesIIS angle returned nothing in-window beyond the covered CERT-EU, NCSC-UK, Neuchatel items; run-record notes checked: KEV 2026.12.11 newest entry Vite, DIA and watchTowr php FAQ 404s reproduced on fresh extract, wastewater backlog row open to 2026-12-21 as stated, source-health sweep of 374 sources matches state/source_health.json)
Claims: 28 in scope, 28 with a verdict row (F3 2, F4 2, ok 24)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: b92ee1ebac
  url_or_quote: "([Sophos CTU, 2026-12-11](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys)); sources[] date: \"2026-12-11\""
  summary: "The Sophos page's JSON-LD datePublished is 2026-12-09 and its body opens the log with 'December 9: Initial release'; the Weaxor passage sits in a 'December 11 21:06 UTC' in-place update. The citation label and the sources[] record carry 2026-12-11, two days off the publication date, and the clause does not name the update. Label it 2026-12-09 (sources[] date too) and say in the prose that Sophos's post was updated on 2026-12-11 with the ransomware telemetry."
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: 325575e0a1
  url_or_quote: "the counts come from the operator's own files and no second vendor confirms them"
  summary: "The entry's own Hudson Rock source reports the same operator workspace with the same figures: '594 distinct application endpoints were marked successful, spanning 532 host identifiers', '576 endpoints across 514 distinct host identifiers were marked accessible', '25,405 Initial target entries' (SOCRadar: '532 hosts with a loader, 576 of 594 endpoints alive', '25,405 internet-facing IIS endpoints', last check 19:45 UTC on 2026-12-10, Hudson Rock checks 19:11 to 19:45 UTC the same day). So a second vendor does report these counts, from the same operator files; the record summary itself says 'SOCRadar and Hudson Rock describe a second operator's loaders', and the body presents the 532 hosts and the 527 hosts as separate datasets. Replace with 'no victim-side confirmation; Hudson Rock reports the same workspace from the same files' and state that the two posts describe one operator."
- code: F3
  category: claim-not-supported
  class: count
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: 325575e0a1
  url_or_quote: "532 internet-facing IIS servers in 56 countries (United States 155, Iran 73, China 59, United Kingdom 33, Netherlands 29)"
  summary: "SOCRadar's page gives the per-country figures as loader endpoints, not servers: 'loaders were in place on 532 hosts across 594 host and port endpoints' and 'The United States had the most loader endpoints (155), followed by Iran (73), China (59), the United Kingdom (33) and the Netherlands (29).' The entry hangs endpoint counts under the 532-server figure. Say 'loader endpoints' for the parenthesis."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
  claim_id: 8d503d6dcf
  url_or_quote: "Eau 17's director general told ICI that data from the sites no longer reached the water manager and that, even with an IT intrusion, there is no takeover of the installations"
  summary: "On the ICI page 'Les données ne remontaient plus au gestionnaire de l'eau potable' is the reporter's own sentence after 'La cyberattaque a en revanche impacté la transmission d'information entre les différents sites de la RESE'; Hortense Bret's quoted words are 'On a redéployé des agents sur le terrain' and 'Même s'il y a une intrusion informatique, il n'y a pas de prise en main de nos installations'. Attribute only the no-takeover statement to her and give the data-transmission loss as ICI's report."
- code: F4
  category: hallucinated-fact
  class: count
  entry: 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
  claim_id: fb71bc4efb
  url_or_quote: "It is a third public-sector victim of the group and the first whose own statement names it."
  summary: "The entry's own body and cited pages list more public-sector victims than three: 'Merrimack County, New Hampshire, a listed victim' (The Record: 'small county governments, including Merrimack County'), the University of Illinois Chicago College of Medicine (The Record: 'The attack was claimed ... by a ransomware gang known as Booba'), Proven Data's 'county governments and schools, including a public university', plus the US local government and the Thurgau school. The count is derived from the entry's three tracked incidents but reads as the group's victim count and no cited page states it. Drop the ordinal ('a further public-sector victim') and scope the 'first whose own statement names it' to the victims this entry covers."
- code: F9
  category: surface-contradiction
  class: scope
  entry: 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
  claim_id: caefdc193d
  url_or_quote: "(low confidence) No victim has confirmed an entry route and no water-service disruption is reported"
  summary: "(low confidence) The summary now also covers RESE, where ICI reports 'Les données ne remontaient plus au gestionnaire de l'eau potable' and agents were redeployed, and RESE says 'le fonctionnement quotidien des services est fortement perturbé' (supply itself uninterrupted). 'No water-service disruption is reported' reads against that unless it is scoped to the US plant, or reworded to 'no interruption of water supply'."
- code: F7
  category: drop
  entry: 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
  url_or_quote: "(low confidence) Booba entry title: 'a new brand that hit a US water plant and then the local government behind it, from a segment its MDR provider could not see'"
  summary: "(low confidence) The RESE (Charente-Maritime) ransomware is a separate incident in another country with no MDR-coverage angle, filed as an update under a title and headline about the US MDR gap, and it has its own registry key (incident:rese-eau17-booba-ransomware-2026-12). Consider a new entry for it, or at least retitle the entry as the actor's victim record so the update does not read as a new finding about the MDR gap."
```

## Retro

The ledger passage for the Sophos claims pointed at the same ransomware sentence for four claims and the JSON-LD date is only in the cached extract header; a per-page 'datePublished vs citation label' line in the scope would save the separate raw-HTML probe.
A 'same figures as another cited page' pointer (cross-page number overlap) would have surfaced the SOCRadar and Hudson Rock identity without reading both pages whole.

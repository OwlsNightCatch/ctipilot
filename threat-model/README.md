# The organization's threat model: how to add to it

This directory holds what the organization wants to know, what is coming up for it, and how it expects to be attacked. Every fire reads it and collects against it. The weekly audit checks it. The other two parts of the model need no file here: the organization itself is described in [`config/org-profile.yaml`](../config/org-profile.yaml), and the landscape is derived from the entries.

The model ranks, explains and directs collection. A match never publishes an item by itself, and a missing match never drops one.

## Four kinds of record

| Record | Put it in | Use it when |
|---|---|---|
| `PIR-001` priority intelligence requirement | `requirements/PIR-001.md` | The organization always wants to know this |
| `RFI-2026-001` request for information | `requirements/RFI-2026-001.md` | Somebody needs an answer by a date |
| `EVT-2027-<name>` event | `events/EVT-2027-<name>.md` | Something on the calendar changes the threat: a vote, a summit, a migration, a legal deadline |
| `SCN-<name>` scenario | `scenarios/SCN-<name>.md` | You expect a way of being attacked |

The file name is the id plus `.md`. Take the next free number. Copy the matching example, change it, run the check, commit.

```
python3 tools/threat_model.py check
python3 tools/threat_model.py digest
```

The next fire picks the record up. It needs no other step and no fixed schedule.

## Rules

- **Your record stays yours.** A file without `origin: agent` belongs to the operator. No agent and no tool changes a word of it. They only append to `evidence`, `answers` and `changes`, and the gate checks that. Your comments stay too.
- **Agents add events and scenarios, never requirements.** Such a record says `origin: agent` and names its source. The audit confirms, corrects or retires it. To take one over, set `origin: operator`.
- **Dates decide, not fires.** An event is over after `ends`. A request expires after `ltiov`. A question is due again after `every_days`. After missed fires the next one asks everything that is due and looks back to the last time it was asked. A question counts as asked when a research agent left its id in the findings, or a fire wrote an answer or evidence. One that was only printed comes back in the next fire.
- **To end a record**, set `status`: `retired` (requirement, scenario), `closed` (request), `cancelled` (event). Or delete the file.
- **Everything here is shown.** The website shows every record and everything the profile configures: products, suppliers, services and scope exclusions. Every agent reads it too. There is no switch that hides a part. Host the site where only its intended readers can open it. In a public repository, or with a public site, write nothing you would not publish. Name a requester by role.
- **What the profile lists, the fires watch.** Named products become a duty of the vulnerability agent, suppliers and services a duty of the incident agent. The planner also searches the press for supplier names. That search sends the names to Google News.
- **No indicators.** No addresses, hashes or domains to look for. Describe behavior.

## Fields every record has

| Field | Meaning | Default |
|---|---|---|
| `id`, `type`, `title`, `created_at` | `type` is `pir`, `rfi`, `event` or `scenario` | required |
| `status` | see above | the open or active one |
| `priority` | `high`, `medium` or `low`: the order questions are asked in | `medium` |
| `review_by` | the day somebody should check the record again. After it the check warns | none |
| `sources` | pages behind the record: `url`, `publisher`, `date` | none |
| `changes` | written by the tools | none |

Research domains, where a field takes one: `S1` vulnerabilities and exploitation, `S2` home region, authorities and sector, `S3` research, actors and techniques, `S4` incidents and disclosures. Without one the tool picks it from the words of the question.

## Priority intelligence requirement

```yaml
---
id: PIR-001
type: pir
title: "Attacks on our remote access"
priority: high
created_at: "2026-12-25"
review_by: "2027-06-25"
question: "How do attackers get in through the kind of remote access we run?"
elements:                       # optional: the sub-questions that answer it
  - question: "Which VPN gateway or remote desktop flaws are exploited now, and from which version is one safe?"
    domain: S1                  # optional
    every_days: 1               # optional, default 7: ask again after this many days
  - question: "Which groups buy or use stolen VPN accounts against public bodies?"
    domain: S3
search_terms: ["VPN gateway", "remote desktop"]   # optional: finds what the store already says
---

Optional text: why the organization asks.
```

## Request for information

```yaml
---
id: RFI-2026-001
type: rfi
title: "Exposure of the case management product"
priority: high
requester: "Head of application operations"   # a role, not a name
created_at: "2026-12-25"
ltiov: "2027-01-15"             # latest time the information is of value
question: "Has anyone reported exploitation of Example Case Manager 7, and through which component?"
search_terms: ["Example Case Manager"]
---

Background: the upgrade decision is due on 18 January.
```

Agents append `answers`. Each says `answered`, `partial` or `nothing-found`. An answer names the published entries that carry it and says only what they say. A finding that became no entry appears as a lead, a title and a link without a claim. `nothing-found` says what was searched. The request counts as answered with the first complete answer. An audit or a later fire corrects a wrong answer with a new one that says what was wrong (`answer … --why`). The new answer stands, and the old one stays in the file. If the answer does not help you, open a new request that says what is missing.

Write a version with its product or the word version before it (`Example Gateway 15.1.2.2`). Four bare numbers read as an address, and the check refuses addresses.

## Event

```yaml
---
id: EVT-2027-example-vote
type: event
title: "Federal vote of 14 March 2027"
priority: medium
created_at: "2026-12-25"
starts: "2027-03-14"
ends: "2027-03-14"
lead_days: 28                   # optional, default 14: collect from this many days before
why: "Voting services and party websites draw denial of service and disinformation."
hypotheses:                     # what you expect, so that a fire can test it
  - "Hacktivists overload cantonal websites on the day of the vote."
  - "Fraudulent messages imitate the electronic voting service."
watch_terms: ["Volksabstimmung", "votation fédérale", "e-voting"]   # at most 6, in the languages of the press
domain: S2                      # optional
actions:                        # optional, at most 3: what a team does before it starts
  - "Confirm the scrubbing contact of the web hoster and test the switch."
---
```

Choose watch terms that mostly appear in news about the event. The fire searches them beside security words in the home country's languages. A town or a sport word brings noise.

## Scenario

```yaml
---
id: SCN-supplier-to-tenant
type: scenario
title: "A managed service provider's admin account opens our tenant"
priority: high
created_at: "2026-12-25"
review_by: "2027-06-25"
actor_class: "Extortion groups and access brokers"
actors: []                      # optional: keys of entities/registry.yaml, such as "actor:akira"
motive: "Extortion"
vectors: ["T1199", "T1078"]     # the way in, ATT&CK ids
techniques: ["T1657"]
product_classes: ["identity", "cloud-saas"]   # ids of site/product_classes.yaml
tags: []                        # optional: theme tags of site/taxonomy.yaml that mark a home-region incident as a case
services: ["Citizen portal"]
suppliers: []
impact: "Loss of the portal and of the personal data behind it."
actions: []
evidence: []                    # entry ids. Agents append the cases they find
---

Optional text: the course of events you expect.
```

An entry is a case of a scenario when it names one of its `actors`, or when it shows one of its `vectors` or `techniques` at one of its `product_classes`, or when it is an incident in the home region with one of its `tags`. A narrow scenario is worth more than a broad one.

# 0072. Rules in a config file decide what becomes an entry and what a lead

- **Status:** accepted, amended by 0082, 0089
- **Date:** 2026-12-27
- **Deciders:** operator (decisions D1, D17, D19, D22, D23 and D28 of 2026-12-27), platform review session of 2026-12-27 (design and defaults)

## Context

[0049](0049-a-rule-of-the-organization-admits-an-advisory-as-a-verified.md) made one exception to the relevance gate: a rule of the profile over the organization's own products, with a priority set by the tool. The public profile names no product, so there the exception never applied. On 2026-12-27 the operator widened it, step by step, each after seeing the result of the one before:

- **D1:** "Priority is decided by the agent rendering the vulnerability into an entry." "Another rule should select some that lead to entries without triage by an agent. The agent only renders the entry and decides priority and similar. There should be a certain way on how to ensure that e.g. a vulnerability with CVSS above 9.0 gets an entry for certain well known producs."
- **D17**, after the first replay: "By default only well known public products should be used, that require imminent actions from defender perspective. The browser example is good, as these are often auto update and require no action. This is only needed if there is something to do for the defender or if the knowledge is relevant to defend. The leads should be used to search and maybe discover something interesting."
- **D19:** "Apple macOS, iOS and iPad OS, keep only if there is something critical to do. M365 leads sounds good. These rules do not apply if there is critical exploitation or similar that demands defenders actions, then the information is crucial. Ensure that SharePoint OnPrem still notifies, as this could be a crucial application and hast a history of critical bugs."
- **D22**, on about 40 findings of the last 30 days without an entry: "Do not add entries for past vulnerabilities, this also sounds like a lot of new information, maybe we need to tighten the criteria to actively exploited for them to be an entry automatically."
- **D23:** "So first of all this should be configurable in the config with some kind of query rules for what becomes entry and what becomes leads. This should be a configurable query for CVSS, Exploited, Products, ... including searches for attack surfaces and so on. Also it should be configurable on how new and exploitable. Like if it is older than 90 days we would expect to be patched for example. Then SharePoint is not that crucial and remove all special treatment. I want to see this only in configs. Like the fork should be able to configure multiple rules like OpenCVE for certain vulnerabilities that lead to certain actions or consequences. This must not be hardcoded into the scripts but a config setting. Clearly document how this works and what the possible actions are. Maybe later development add further actions."
- **On what the entry rule is for,** the same day: "It is not just a safety net, this mechanism may be faster than the agents searching and already publish that there is something until a later agent can enrich it with further information and details arising over time."

## Decision

**Every rule stands in `config/vulnerability-rules.yaml`.** A rule has a name, a query (`when`) and an action (`then`). The scripts know the words of a query and what an action does. They hold no rule, no threshold and no product. The bounds of a fire (8 due findings, 30 leads) stand in the same file. A file that is missing or cannot be read makes no entry and no lead, and nothing takes its place.

**Three actions.** `entry`: the next fire publishes an entry without triage. `lead`: a research agent looks at the flaw, and the relevance gate decides. `ignore`: the flaw makes no lead. When several rules hold, `entry` wins, then `ignore`, then `lead`, and within one action the first rule in the file. So `ignore` keeps a flaw out of the leads and never out of an entry, and it never applies to an exploited flaw. For an own product whose version nobody can tell, an `entry` rule makes a lead, and only an `ignore` rule that names that case stops it.

**What ships.** One rule about any CVE makes an entry: an exploited flaw in a well-known product, published at most 90 days ago. It leaves out services that the vendor runs and patches itself, and flaws for which Microsoft says that customers have nothing to do. Everything else that is severe or exploited is a lead. No product is treated on its own. Eight more rules are about the products of `attack_surface`, the defaults that 0049 had in the profile. They hold nothing until the profile names a product.

**`config/well-known-products.yaml` holds named groups of products** that a rule can ask for. It says nothing about what happens with a flaw. It names no organization's systems, and nothing that decides about the organization reads it ([0030](0030-attack-surface-from-configuration-only.md)).

**What the action `entry` is for.** It is the fast path. The watch reads the six sources three times a day without an agent, and `/vulnerabilities/` shows the flaw as "Entry due" from that read on. The next fire publishes the entry and waits for no research agent to find the story. The entry holds what the public records and the vendor's advisory support at that moment, short if that is all there is. Later fires add what comes up, as dated `update` records on the same entry. No entry is held back for more detail.

**What follows from it.** The rows of one vendor, product group and day, or of one advisory, are one due finding. The agent composes it, sets the priority by the same bars as for every entry, and the verifier reads it like every entry. Nobody judges its relevance. A finding ends as an entry, an update, or with a recorded word: `covered`, `wait` (no page can be cited) or `mismatch` (the record is about another product, and it becomes a lead). The tool adds `scope` for a scope exclusion of the profile, never on an exploited flaw ([0054](0054-a-guess-about-the-estate-never-decides-the-drop-of-an.md)), `withdrawn`, and `rule-no-longer-met` when the public record changed so that no `entry` rule holds any more. An entry settles a finding only when it carries every CVE of it. The gate warns about an open one and FAILs an id that no rule made.

**For the organization's own products** 0049 holds as written, without the priority. The rule admits the advisory, so nobody weighs, drops or changes it. An entry needs an affected version, and "cannot tell" makes a lead. The agent composes it with the block `rule_advisory`. Without a page that can be cited, `advisory-wait` notes what was tried, and the next fire lists it again. Rule lines of an older profile are still read and added to the rules of the file.

**Nothing old is worked off.** The seed of the rows admits nothing, and no fire takes up flaws that were public before the rows began. An edit of the rules or the groups raises nothing old either.

[0028](0028-a-drop-names-its-precondition.md) and [0017](0017-volume-follows-relevance.md) hold as written. In the shipped rules a score alone admits nothing.

**Defaults of the build session, which the operator may overrule:**

- **The 90 days** come from the operator's example. The age is counted from publication.
- **Q2, the list.** Twelve groups of products in wide use, and two that a rule uses to leave something out (`self-updating`, `vendor-run`).
- **Who changes what.** The operator edits the rules and the groups. The audit corrects only a spelling in the product list, after a replay. Everything else it writes as a recommendation with the replay's numbers.
- **Q8, the score.** The record's author counts first, in the newest CVSS version it gives, then CISA, then EUVD. The highest of several is never picked.
- **Q10, the priority.** Any priority, by the usual bars. The critical bar of [0027](0027-exploited-edge-flaws-are-critical.md) stays.

## Consequences

An organization states its own policy in one file, tries it with `vuln.py replay --rules <file>` and changes no code. A new action is one row in a table, one function and its text.

The replay of the shipped rules, one fire a day:

| | 2026-11-27 to 12-27 | 2026-10-28 to 11-27 |
|---|---|---|
| Findings, all distinct | 25, 0.83 a day | 17, 0.57 a day |
| Without an entry in the store today | 0 | 0 |
| Leads a day | 28.7 | 28.9 |
| Distinct findings with the first version, by score or exploitation | 78 | 73 |

All 25 and all 17 findings have an entry in the store today. Against the day of the store's first entry: the rule was earlier for 9 of the 25 findings and for 4 of the 17, each time by one day, on the same day for 6 and 1, and later for 10 and 12. Later means that the store had an entry before one of the six sources marked the flaw as exploited: the entry was published at disclosure, or a fire reported the exploitation before the sources did (one such case is checked, a ServiceNow flaw whose entry of 2026-12-20 reported exploitation two days before CISA listed it). The replay counts in whole days, and the watch reads three times a day, so it does not show a lead of hours.

The public learns of an exploited flaw in a well-known product at the next read, and gets a first entry at the next fire. That entry can be thin, and later updates have to fill it. The age bound took 9 findings out of the later window. They are leads. A severe flaw that nobody exploits can be judged away again, under 0028. The leads carry the load: 807 of 861 in the later window come from the rule `severe-over-the-network-without-a-login`, and with one fire a day 45 of them wait at the end. An old flaw that is newly exploited is a lead, not an entry: CISA listed 22 flaws on 2026-12-16, several of them years old. A rule is asked when a fact of a flaw changes, so another day or a new EPSS value alone raises nothing.

## Alternatives rejected

Built on 2026-12-27 and replaced the same day:

- **A score of 9.0 and up as an entry** for a listed product: 2.83 and 2.47 findings a day, 1.10 and 0.93 of them without an entry. These numbers count second findings on a flaw that was due already. The table above counts distinct ones, 2.60 and 2.43 a day. Most were not exploited. D22 ended it.
- **A mark on each family and product** that said what makes an entry (`entry` or `exploited`): the policy stood half in the list and half in the code. D23 ended it.
- **SharePoint Server kept apart** as the one product with the wider mark: "remove all special treatment" (D23).

Never built, or left out:

- A priority set by the tool, as in 0049: the operator gave it to the agent.
- No list, so every flaw of 9.0: 58 CVEs a day.
- The profile's attack surface as the list: it says what one organization runs, and the public one is empty.
- `ignore` as the weakest action: then it changes nothing that another rule raises, and the operator could not use it to keep something out of the leads.
- `ignore` as the strongest action: a broad line could hide an entry.
- Rules to fall back to when the file is damaged: the platform would then follow rules that nobody can see in the file.
- The Linux kernel, Red Hat Enterprise Linux, OpenShift, Android, Xen, SpamAssassin and Teams on the list: mostly records of single packages, or fixes that arrive another way. An exploited flaw in one of them is a lead.
- The highest score of several, or a wait for CISA's assessment: the first inflates, the second is late.
- A word for "not relevant" on a due finding: the rule has decided that, and a second judgement would hide its mistakes.
- For the organization's own products, as in 0049: an advisory outside the entries, the computed text published as an entry, an agent that may drop it, an entry for "cannot tell".

## Reopen when

The operator wants something that the words or the three actions cannot say. The audit finds an exploited flaw in a listed product, at most 90 days old, without an entry. A severe flaw in a listed product was dropped as a lead and exploited later. The entry rules make more than three findings a day over 30 days, more than one in 20 ends as `mismatch`, or findings wait for a page in more than one of five cases over a month. An entry about an organization's own product turns out wrong twice in three months for a reason its record did not show.

## Links

Supersedes [0049](0049-a-rule-of-the-organization-admits-an-advisory-as-a-verified.md) · CHANGELOG 4.166 · `config/vulnerability-rules.yaml`, `config/well-known-products.yaml` · `tools/vuln_rules.py` (`WORDS`, `ACTIONS`, `Judge`, `decide`), `tools/vuln_stream.py` (`RAISES`, `replay`), `tools/vuln_known.py` · `docs/vulnerability-rules.md` · `prompts/rule-admitted.md`, `prompts/computed-advisory.md` · `tools/check_run.py` (`rule-admissions`, `rule-advisories`) · `docs/pipeline.md` "Rule admission" · `work/platform-review-2026-12-27/decisions.md` D1, D17, D19, D22, D23, D28, `lanes/w3-rules.md`, `lanes/w3-fix.md` · [0071](0071-every-cve-is-a-row-and-a-rule-chooses-the-leads.md)

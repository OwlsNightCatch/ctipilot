# 0065. An outage without an attacker has a kind of its own

- **Status:** accepted
- **Date:** 2026-12-27
- **Deciders:** operator (decision D3 of 2026-12-27), platform review session of 2026-12-27 (design)

## Context

The operator decided: "Outages without an attacker are in scope as they are relevant cyber information as availability is impacted." Nothing banned them before, but nothing fitted either. The relevance gate asked for an attacker, the gate FAILs an `incident` without a technique ([0009](0009-attack-in-metadata-from-a-pinned-dataset.md)), and no kind or tag said "outage". Eleven audits asked how to treat them. Nine drop lines since November name outages, among them the Microsoft 365 outage of 12 November and the emergency numbers of Schaffhausen.

## Decision

An outage in which no cited source states an attack is published as `kind: outage`. Its `techniques[]` is always empty and it names no actor, campaign, malware or tool. It says who rules out an attack and as of when, or "cause not stated". It passes the relevance gate when it hit a public body of the home region, a critical service there or a service the constituency depends on, and a cited source states that it lasted an hour or more, that the public could not use the service, or that an authority warned the public. Press coverage alone does not count, and a provider's short status notice carries no entry. Sources, word bounds and priority bars are those of every entry. The size bar is the build session's reading, and the operator may overrule it. A cited source that states an attack makes it an `incident`. While an attack is only suspected, the entry stays an `outage` and names who suspects it and as of when, because an `incident` without a stated technique fails the gate and the fire would have to invent one. An outage later shown to be an attack becomes an `incident` through a changelog record on the same entry, and on an entry older than 30 days that record returns it to the feed only under the rule of [0067](0067-an-update-returns-an-entry-older-than-30-days-only-when-it.md).

## Consequences

An outage never counts as an attack in the threat model, the hunt list, the ATT&CK pages or the exports, because code that asks for an incident does not see it. The gate FAILs an outage with a technique or an attacker. The size bar is a sentence for the agent and no check. In the replay the nine drop lines are five events. Three of them would get an entry (Microsoft 365, Schaffhausen, the university hospital of Geneva), in 57 days. The other two miss the bar: one lies outside the home region, and the other names no institution in it. That is a lower bound, because no agent was asked for outages. Consumers of the data files meet a new value of `kind`.

## Alternatives rejected

- An `incident` with a marker: every place that reads an incident as an attack has to learn the marker, and one that is missed teaches the threat model an attack that never happened. It also needs a second exception from the technique rule.
- The kind `policy` as a stopgap, as on the DENIC entry of 2026-05-09: it means a regulatory action.
- A tag alone: it fails for the same reason as the marker.
- Every outage the press reports: a press article is how a fire learns of an outage, so that bar would let all of them in.

## Reopen when

More than four outage entries appear in a month, or an entry of this kind turns out to have been an attack that a cited source had already stated.

## Links

Extends [0009](0009-attack-in-metadata-from-a-pinned-dataset.md) (no mapping without behaviour) and [0017](0017-volume-follows-relevance.md) (what passes the relevance gate) · CHANGELOG 4.165 · `prompts/cti-run.md` PD-11 (c) and Phase 4 "The incident floor" · `check_outage_form` in `tools/check_run.py` · `site/content_model.py` · `work/platform-review-2026-12-27/lanes/w2-design.md` section A

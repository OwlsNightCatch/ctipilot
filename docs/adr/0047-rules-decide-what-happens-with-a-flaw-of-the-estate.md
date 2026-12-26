# 0047. Rules decide what happens with a flaw of the estate

- **Status:** superseded by 0049
- **Date:** 2026-12-26
- **Deciders:** operator (request for a deterministic stream, rules and uniform names), session_01L6RbRT2QeEauGKTr7kDpoJ (platform review, design)

## Context

Step one of the layer ([0044](0044-a-computed-vulnerability-layer-beside-the-entries.md)) computes which CVEs concern the configured products and lists them. The operator wants two more things from fixed rules: some results analysed by an agent for relevance and exploitation, and some that become an advisory without agent judgement, for example CVSS above 9 on a product of the external attack surface.

## Decision

`vulnerability_layer.rules` in the profile holds one rule a line, `outcome: word + word`. The outcomes are `advisory` (a computed advisory without an agent), `analyse` (a lead for the next fire) and `ignore`. The strongest wins, and `ignore` never hides an exploited flaw. Only an affected version gives an advisory. When the answer is "cannot tell", the flaw goes to the agents. An advisory groups the CVEs of one component by update and contains only sentences that a field of a public record states. It is marked as computed and not reviewed, stands under `state/vuln/`, and never becomes an entry or enters the feed. An empty list means eight default rules. The older key `urgent` keeps its meaning where no rules stand.

## Consequences

An organization decides in one readable line what needs a person, an agent or nobody. With 22 made-up products and 90 days the defaults gave 9 advisories with 21 CVEs and 48 rows for agents. An advisory is as right as the CVE record and the version in the profile, and it does not know what a vendor asks for besides the update. Rules can be written too wide, and nothing but their output shows it.

## Alternatives rejected

- A query language: more power, but nobody reads it a year later, and it needs a parser that can be wrong.
- An advisory for "cannot tell" as well: it would state something the record does not say.
- Computed advisories as entries: an entry is the only reviewed statement of the platform, and readers could not tell the two apart.
- A model that writes the advisory text: not repeatable, and it adds sentences no field supports.
- Rules in the tool instead of the profile: each organization has another idea of urgent.

## Reopen when

An advisory turns out wrong for a reason its record did not show, twice in three months, or an organization needs a condition the words cannot express.

## Links

`docs/vulnerability-layer.md` § Rules for your products · `tools/vuln_rules.py` · `tools/compose_prompts.py` (validation) · `config/org-profile.yaml` · `work/platform-review-2026-12-25/wave5/V5.md` part C, `V6.md` · [0044](0044-a-computed-vulnerability-layer-beside-the-entries.md) · [0045](0045-not-affected-needs-a-tested-rule-or-the-vendors-word.md)

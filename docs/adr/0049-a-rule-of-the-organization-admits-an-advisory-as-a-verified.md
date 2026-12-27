# 0049. A rule of the organization admits an advisory as a verified entry

- **Status:** superseded by 0072
- **Date:** 2026-12-26
- **Deciders:** operator (request of 2026-12-26: vendor sources, composed advisories, triage history), session_01L6RbRT2QeEauGKTr7kDpoJ (platform review, design)

## Context

Record [0047](0047-rules-decide-what-happens-with-a-flaw-of-the-estate.md) let fixed rules turn some flaws of the configured products into a computed advisory. The advisory stood beside the feed, held only sentences that a field of a public record states, and never became an entry. On 2026-12-26 the operator asked for more: an agent researches such an advisory and writes its text, and does not triage it. A computed advisory knows the version and the fix. It does not know what the vendor asks for besides the update, who is attacked and what a responder looks for. With three made-up products and 90 days the default rules gave 4 advisories with 22 CVEs, and 143 rows for agents.

## Decision

The rules stay as 0047 set them. `vulnerability_layer.rules` in the profile holds one rule a line with the outcome `advisory`, `analyse` or `ignore`, the strongest wins, `ignore` never hides an exploited flaw, an affected version is needed for an advisory, "cannot tell" goes to the agents, and an empty list means the eight default rules.

New is what follows an advisory. The rule admits it, so nobody weighs its relevance, drops it or changes the outcome. `tools/vuln.py advisories` lists it to the fire with its priority: `high` when a CVE is exploited or the rule holds `exposed` with a score of 9 or more, else `notable`. `cti-research` researches it, the main agent composes a normal entry with the block `rule_advisory`, and the verifier reads it like every entry. Without a page that can be cited there is no entry: `advisory-wait` notes what was tried and the next fire lists it again. The first ten are due in each fire, and the gate warns about one that has neither an entry nor a note. A profile without products has none of these steps.

Record [0028](0028-a-drop-names-its-precondition.md) stands. A score alone admits nothing. Here the organization's own rule admits a flaw in a version it says it runs.

## Consequences

A reader gets a text with sources, conditions and detection ideas for each flaw the organization called urgent, in the same feed as everything else. The block and a line on the page say that a rule admitted it. The computed row can be repeated, the text beside it cannot. Each advisory costs research and verification, at most ten a fire. A rule written too wide now costs work and fills the feed, and only its output shows it. The entry is as right as the version in the profile.

## Alternatives rejected

- Keep the advisory outside the entries, as 0047 did: it named two reasons, that readers could not tell the two apart and that a model adds sentences no field supports. The block and the line on the page answer the first, citations and the verifier the second.
- An agent that may drop an advisory: the organization has decided already, and a second judgement would hide its mistakes from it.
- Publishing the computed text as an entry: it has no source page, and the verifier would have nothing to read.
- An entry for "cannot tell": it would state something no source says.
- A priority chosen by the agent: the same rule would then give different priorities on two days.

## Reopen when

Advisories wait for a page in more than one of five cases over a month, ten a fire are not enough for a week, or an entry of this kind turns out wrong twice in three months for a reason its record did not show.

## Links

CHANGELOG 4.161 · `prompts/computed-advisory.md` · `docs/vulnerability-layer.md` · `docs/pipeline.md` · `tools/vuln_rules.py` · `site/content_model.py` (`rule_advisory`) · `tools/check_run.py` (`rule-advisories`) · `work/platform-review-2026-12-25/wave6/D6.md` section 2, `V7.md` · [0044](0044-a-computed-vulnerability-layer-beside-the-entries.md) · [0045](0045-not-affected-needs-a-tested-rule-or-the-vendors-word.md) · [0047](0047-rules-decide-what-happens-with-a-flaw-of-the-estate.md)

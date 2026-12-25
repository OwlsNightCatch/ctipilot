# 0029. Scope exclusions name technology only, and never hide a critical or an exploited high

- **Status:** accepted
- **Date:** 2026-12-25
- **Deciders:** operator (request), session_01L6RbRT2QeEauGKTr7kDpoJ (design)

## Context

The operator asked for a way to leave out software and topics that an organization does not run or care about. Fires had been guessing: Movable Type was dropped on 2026-12-23 for "no known Swiss public-sector use" and published the next day. The review replayed technology and threat-class rules on 15 fires and compared regions with the 76 new entries.

## Decision

`scope_exclusions` in the profile lists technology that the organization states it does not run, each rule with a reason and a review date at most 12 months away. A rule applies only when every affected product is excluded. It never covers a critical item, a high item with confirmed or suspected exploitation, a supply-chain path into something in use, or a campaign that also targets the constituency. The tool marks a match and the agent decides. A drop is logged with the rule's id. Threat class, region and sector are not dimensions. The list ships empty.

## Consequences

An organization can cut noise with a stated, dated reason that an audit can sample. The saving is modest: six sample rules matched 8 of 76 new entries and about 17 of 676 USD of verifier cost over 15 fires. The rules were written after seeing those fires.

## Alternatives rejected

- Threat classes: 19 theme matches, one published entry among them, and that was a false match.
- Regions: the breach gate covers them. Two of 76 entries lay outside, both kept for a transferable technique.
- Sectors: PD-11 and `additional_sectors` cover them. Not measured.
- "Confirmed exploited" as the limit: it would have dropped SonicWall SMA 1000 while exploitation was only suspected.
- Lower the priority instead: priority states how severe the facts are, and other agents rely on it.

## Reopen when

The audit's sample (item 18) finds a scope drop that should have shipped, or a real deployment shows a need that technology rules cannot express.

## Links

CHANGELOG 4.157 · `tools/scope_rules.py` · `docs/customization.md` · `work/platform-review-2026-12-25/lanes/L9.md` · [0030](0030-attack-surface-from-configuration-only.md)

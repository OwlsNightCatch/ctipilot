# 0028. Dropping a flaw that gives control needs a reason from its mechanics

- **Status:** accepted
- **Date:** 2026-12-25
- **Deciders:** session_01L6RbRT2QeEauGKTr7kDpoJ (platform review)

## Context

Of 39 critical or high entries since 2026-11-27, nine had been seen and dropped by an earlier fire. They came 76 hours after the first public report at the median, the others after 28.6. The drop lines rested on "patch cycle", "no exploitation" or "not in KEV". Five of the nine now record exploitation. A tenth case, MongoDB Ops Manager, was still missing.

## Decision

The rule covers a flaw that gives an unauthenticated network attacker control of an edge, mail, identity or management product. The drop line names the precondition that stops the attack, such as a setting that is off by default. If none can be named, the composer judges the flaw against the own-mechanics test in PD-11 (b) and names the part that fails, or publishes. The rule sharpens how a judgement is reasoned and logged. It does not widen PD-11, and nothing passes automatically. Research agents apply the same rule to what they return.

## Consequences

Generic reasons become visible, and the gate warns about them (9 of 232 past drop lines, 5 of them known wrong drops). Research returns more items, at a cost nobody has measured. The warning's patterns were fitted to known cases.

## Alternatives rejected

- Publish whenever no precondition is known: this was the first wording. The cold review found that it widened the inclusion gate.
- Admit every flaw of CVSS 9.0 or more: a high score alone says nothing about urgency here.
- Only a tool warning: it runs after the composer has decided.

## Reopen when

The audit's item 16 still finds critical or high items that were dropped first, or finds the warning wrong on new fires.

## Links

CHANGELOG 4.157 · `prompts/cti-run.md` Phase 2 item 8 · `docs/audits/2026-12-25-platform-review.md` section 2.1 · ledger F65 and review round 1 · [0017](0017-volume-follows-relevance.md)

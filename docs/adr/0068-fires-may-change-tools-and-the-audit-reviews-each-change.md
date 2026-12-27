# 0068. Fires may change tools and the audit reviews each change

- **Status:** accepted
- **Date:** 2026-12-27
- **Deciders:** operator (decision D7 of 2026-12-27), platform review session of 2026-12-27 (design)

## Context

A fire may change tools and prompts, and its branch merges to `main` without a person or a gate in between ([0003](0003-feature-branch-and-auto-merge.md), [0059](0059-the-ruleset-of-main-stops-deletion-and-force-pushes-the-rest.md)). The architecture challenge of 2026-12-26 asked whether that should stay (its question 4). No step of the audit read what fires had changed, and the commit titles do not show it. The operator answered on 2026-12-27: "Fires are allowed to modify and adopt tools. The audit should then review them or even make them better than the fire could."

## Decision

A fire may change `tools/`, `prompts/`, `.claude/` with its hooks, and `site/` when its own work needs the change, by the rules of `prompts/cti-run.md` § META. The weekly audit reads every such commit since the last full audit, runs the tests of what it touched, improves it where it can, and reports each as kept, improved or reverted with the reason. `tools/fire_changes.py` finds them by the `Claude-Session:` trailer that joins the commits of one session.

## Consequences

Each change gets a second reader, up to a week after it is live. Until then it runs unattended. That the operator accepts this is the build session's reading of the decision, and the operator may overrule it. Since 2026-10-01 the tool finds 25 commits of fires on these paths, and 15 fires among them touched a tool or a hook. 0059 counted 11 of 83 runs, and nobody looked into the difference. Since 2026-12-20 there are two commits. A commit without the trailer is not attributed, and the tool prints how many there are.

## Alternatives rejected

- Hold such changes for a person: rejected in [0038](0038-the-trust-boundary-of-a-fire.md), and the operator allows them.
- Split the merge by path, so that tools wait and entries go: pointless once fires may change tools.
- Find the commits by their title: one fire of 2026-12-25 made two under other titles than its run.
- Leave it to the check on whether a shipped fix worked: it reads `prompts/CHANGELOG.md`, and a tool change needs no version.

## Reopen when

An audit reverts a fire's change that had already done harm, or fires change so much that one audit cannot read each commit.

## Links

Answers question 4 of `docs/audits/2026-12-26-architecture-challenge.md` · builds on [0038](0038-the-trust-boundary-of-a-fire.md) and [0059](0059-the-ruleset-of-main-stops-deletion-and-force-pushes-the-rest.md) · CHANGELOG 4.165 · `prompts/quality-audit.md` Phase 3 item 20 · `CLAUDE.md` "Self-evolution" · `tools/fire_changes.py` · `work/platform-review-2026-12-27/lanes/w2-t.md`

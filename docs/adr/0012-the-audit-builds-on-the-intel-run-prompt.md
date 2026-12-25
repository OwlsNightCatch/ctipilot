# 0012. A weekly audit is the second routine, and it builds on the intel-run prompt

- **Status:** accepted
- **Date:** 2026-07-12
- **Deciders:** operator

## Context

The first full audit (2026-07-11) found three published errors, one coverage miss and five defects in the machinery. It ran only because a person asked. Before v3, two master prompts had carried copies of the same rules, and the copies drifted apart.

## Decision

The quality audit is a scheduled routine, usually weekly. It verifies published entries again, sweeps the window independently for misses, reviews the machinery, and ships fixes with a report. `prompts/quality-audit.md` reads `prompts/cti-run.md` at run time and holds only what differs. Shared rules (guards, prime directives, composition, gate, verifier loop, publishing) are edited only in `cti-run.md`. Both prompts carry the same version number.

## Consequences

A rule has one home, and an audit checks fires against the text they ran on. The audit has found most published errors: 57 of 58 corrections between 2026-11-27 and 2026-12-25. It is also the most expensive run (202 USD on 2026-12-20). An edit to a phase of `cti-run.md` can break a reference in the audit prompt, so the editor checks both.

## Alternatives rejected

- A self-contained audit prompt: this is the drift that v3 removed.
- Audits on request only: improvement would depend on somebody remembering.
- A separate monthly run for priority calibration: it was folded into the audit instead of becoming one more routine.

## Reopen when

Proposed at backfill: when two audits in a row find no error that a fire's own verifier missed.

## Links

CHANGELOG 3.22, 4.0, 4.156 · `.claude/rules/prompt-editing.md` · `docs/audits/2026-07-11-intelligence-quality-audit.md` · [0021](0021-one-audit-at-a-time-over-the-trailing-week.md)

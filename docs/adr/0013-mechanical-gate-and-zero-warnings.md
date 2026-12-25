# 0013. A mechanical gate before every commit, with zero standing warnings

- **Status:** accepted
- **Date:** 2026-07-18
- **Deciders:** operator

## Context

Checks once stood as shell snippets in the prompt, and agents ran them imperfectly. `tools/check_run.py` (v2.28 as `check_brief.py`) replaced them. In July the store still showed eight standing gate warnings and two build warnings. All were old, and clearing them was nobody's job. A permanent warning trains everyone to ignore the next one.

## Decision

`check_run.py` must exit 0 before any commit that adds entries or a run record. It only reads. The gate runs before the verifier, so expensive reading never chases what a script can find. A warning is a defect with a deadline: the fire fixes its own, and the audit brings the rest to zero. Only settled history that cannot be fixed honestly may be acknowledged, with a reason, by an audit and never by the run that caused it.

## Consequences

A green gate means something, and a new warning stands out. The gate has grown into a large tool that needs its own tests, and a new check can push a composer into a wrong fix. On 2026-12-25 a dedup warning had forced two unrelated references. The audit therefore reads findings that were declined because of the gate.

## Alternatives rejected

- Checks described in the prompt only: runs reproduced them differently each time.
- Edit old run records until they pass: it would falsify history.
- Tolerate known warnings: they bury new ones.

## Reopen when

Proposed at backfill: when the audit counts more findings declined because of the gate than defects the gate caught in the same window.

## Links

CHANGELOG 2.28, 2.46, 3.28 · `tools/check_run.py` · `state/warning_acknowledgments.json` · `prompts/check-run-fixes.md`

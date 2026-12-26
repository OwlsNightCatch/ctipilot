# Lane `steps`: the information step ledger (Phase 1)

Read `work/architecture-challenge-2026-12-26/spawn.common.md` first. It holds the rules and the output contract. One difference for you: the step ledger does not exist yet. You build it. Your report file is `work/architecture-challenge-2026-12-26/lanes/steps.md` and may run to 260 lines because it is a table.

## Goal

Before any judgment, map what happens. Build a table of every step a piece of information takes, in order, from the organization profile to the reader. Eleven challenge lanes start from your table, so it must be exact and complete. It also goes into the operator's report.

## Method

Read the prompts (`prompts/cti-run.md`, `prompts/quality-audit.md`, `prompts/verification.md`, `prompts/computed-advisory.md`), `docs/architecture.md`, the tools the steps call, and **two recent fires end to end**: `2026-12-26T0355Z-intel` and one other fire of the last five days of your choice. For each fire read its run record (`runs/<date>/<run-id>.md`), its retrospective (`retros/<date>/<run-id>.md`) and its `work/<run-id>/` files. Take time and cost from these two fires (run-record telemetry, timestamp checkpoints, `python3 tools/fire_review.py --since 2026-12-20`, `python3 tools/retro.py digest --since 2026-12-20 --prompt`). Also read the latest audit's run record for the feedback steps.

## One row per step

| Field | Meaning |
|---|---|
| Step | What happens, in five words |
| Phase of the intelligence cycle | Direction, collection, processing, analysis, dissemination or feedback |
| Input and output | The files or records |
| Who decides | A tool by rule, an agent by judgment, or the operator |
| The rule | Where it stands (`path:line`) and the decision record behind it (`docs/adr/NNNN`) |
| What is lost | What this step drops, and whether the drop is recorded and can come back |
| Time and cost | Measured from the two fires: minutes, tokens, calls. Write "not measured" where the fires hold no number |
| Evidence that it works | A test, a replay, a metric, or "none" |

## Steps to find at least

- Direction: the profile, the threat model.
- Collection: the sweep plan, the sources, the CVE stream, the vendor lists, the watch between fires (revision watch, KEV diff, any other), the intel drops (`intel/`).
- Processing: the fetch ladder, the coverage lookup, the entity registry.
- Triage: the inclusion gate (PD-11), the leads, the drop reasons, the rule advisories (`prompts/computed-advisory.md`), the priority.
- Analysis: composition, classification (Admiralty), the ATT&CK mapping, the actions.
- Verification: the mechanical gate (`tools/check_run.py`), the verifier loop.
- Dissemination: the site, the feeds, the data files, the STIX export, push notifications.
- Feedback: the audit, the retrospectives, the triage history (`state/cve_history.jsonl`), the threat model's update, the calibration.

Add every step you find beyond these. Keep the order a piece of information travels.

## Marks

After the table, three short lists. They feed the lanes:

1. **No evidence:** every step where the evidence column says "none".
2. **Silent loss:** every step where information is lost without a record, or with a record nobody reads.
3. **Done twice:** every step that two components do (two tools, a tool and an agent, the fire and the audit), with both `path:line`.

Then a fourth list, at most ten lines: the steps where the two fires spent the most time or tokens, with the numbers.

Do not judge the design. Map it. The lanes judge.

## Return message

At most 25 lines: the number of steps, the three mark lists in short form (step names only), the cost ranking, and anything in the two fires that contradicts what the prompts say should happen.

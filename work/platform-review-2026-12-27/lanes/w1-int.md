# Lane w1-int: Wave 1 integrated as v4.164

**Result.** The version is written and the four checks pass. One handed-over edit is not made: the sandbox refuses writes to `.claude/agents/`.

## Open: one edit for the commander

`.claude/agents/cti-research.md` line 67. A Bash write failed with "Operation not permitted". I did not try another tool. Lane w1-a calls the edit optional, because the slice text already says it.

- Replace: ``Triage each on those lines and the entry (`coverage_lookup.py check <run-id> <url>` prints it)``
- With: ``Triage each on those lines and every entry named under it (`coverage_lookup.py check <run-id> <url>` prints them, an older one as one STORE line: read its file)``

The CHANGELOG does not mention this edit. If it is made, add to the "Revision watch" item: "The research definition says the same. It replaces "and the entry"."

## Changed by this lane

- `prompts/cti-run.md`, `prompts/quality-audit.md`, `prompts/platform-review.md`, `prompts/architecture-challenge.md`: banner v4.164. `quality-audit.md` also item 15.
- `prompts/CHANGELOG.md`: entry 4.164.
- `docs/architecture.md`: the new bullet. `docs/operating.md`: the cost sentences.
- `tools/check_run.py`: the message near line 561. No test pinned the old words.
- `tools/test_prompt_commands.py`: the pattern, and a new test for the quoted and unquoted forms.
- `.claude/memory/operator-directive-2026-12-26-cve-history-and-advisories.md`: the sentence on the run between fires.

## The test fix

Cause: argparse of Python 3.13.3 prints `(choose from first, post-fix)` without quotes, and the pattern required one. So the stand-in "3" was swapped for "3" again and the command was reported as broken. The proposed pattern reads both forms. Before 6/7, after 8/8 with the new test.

## Checks

- `compose_prompts.py --check`: four files in sync
- `test_prompt_commands.py`: 8/8 passed
- `test_check_run.py`: 98/98 passed
- `adr.py check`: 64 records, 0 problems

`check_run.py --all` and the site build were not run. The tests of the other lanes were not run again.

## Notes

- No decision record is created or reversed. Record 0028 stands, only its check reads more.
- The CHANGELOG takes its measured numbers from the lane reports. They were not measured again.
- Item 1.1: the entry and the backlog row show no change in git. `lanes/w1-e.md` still says the record was written. The ledger has the present state.
- `docs/pipeline.md` near line 1449 could also say that the digest prints the operator's figure. Not in scope, not edited.

**Skills.** `engineering:debug`, `engineering:documentation`.

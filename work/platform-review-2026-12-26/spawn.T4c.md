# Fix set T4c: the age limit of C3, and the fire review lists returned corrections

Read `work/platform-review-2026-12-26/spawn.common.md` first. It holds the rules and the output contract. Then read `work/platform-review-2026-12-26/contracts.md` (C3 and C3a) and `impl/T4b.md` (what stands). Your report file is `work/platform-review-2026-12-26/impl/T4c.md`.

**Your files:** `tools/check_run.py`, `tools/test_check_run.py`, `tools/entry_record.py`, `tools/test_entry_record.py`, `tools/fire_review.py`, `tools/test_fire_review.py`. Not yours: `site/`, prompts, docs (a text integrator works on them now from the same contract).

## Items

1. **C3a.** Build the age limit in the entry tool (`add`, `amend`, `apply`, the batch form) and in the gate, from one shared constant. Tests first: an entry 29 days old (line required), 31 days old (line refused, record passes without one), the boundary, an old entry whose correction lowers the priority (passes as in v4.162). Messages say what to do. Replay over the corrections since 2026-10-01: how many would return with the limit (without it: 80 since 10-01, 17 since 10-26), and the largest number on one day.
2. **`tools/fire_review.py`, `updates()`:** it lists only `type: update`, so the audit does not see returned corrections. Let a `correction` with a `change` block through and print the type. Test.
3. Check that nothing else in the tools assumes that only an `update` carries a change line (`grep -n '"change"\|change_kind' tools/*.py`), and that `content_model.entry_activity_ts` (which the site implementer changed, and which the coverage index and `tools/lookup.py` use) does what the tools expect for a returned correction. Report what you find. Fix it only in your files.

Run `python3 tools/test_check_run.py`, `python3 tools/test_entry_record.py`, `python3 tools/test_fire_review.py`, and once at the end `python3 tools/check_run.py --all --no-link-check` (report the summary line).

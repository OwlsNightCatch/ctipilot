# Owner K: core tools (phase B)

Read `work/platform-review-2026-12-25/wave2/common.md`. Your exclusive files: `tools/check_run.py`, `tools/publish_run.py`, `tools/fire_review.py`, `tools/retro.py`, `tools/findings_close.py`, `tools/entry_record.py`, `tools/claim.py`, `tools/test_prompt_commands.py`, and their tests. Report to `wave2/K.md`.

Apply the requests addressed to K in the "Requests" sections of `wave2/T.md`, `C2.md`, `F.md`, `A2.md`, `Q.md`, `N.md` and `I.md` (ideas 1, 2, 5 and hygiene H9). The commander's rulings in `wave2/rulings.md` override any request. Read that file first.

Rules for this set:
- Tests first. A new gate check starts as a run-scope WARN for fires from v4.158 on, unless the request shows a broken store or a broken record (then FAIL). No new check may warn or fail on the store as it is: `python3 tools/check_run.py --all` stays at 0 warn and 0 fail. Other owners edit at the same time, so run `--all` once at the end and report the summary line. If a failure comes from another owner's file, name it and do not fix it.
- The secret scan in `push` (idea 2) compares the staged diff against the values of the container's own key variables, prints only the variable name and the file, never the value, and stops the push.
- The publish modes of `wave2/F.md` must leave the default behaviour byte-identical for this repository: prove it with the existing `tools/test_publish_run.py` plus new cases per mode.
- The renamed threat model state file and the `threat-model/` directory are staged by `push`.

Return at most 25 lines: per source report the requests applied, changed or declined with the reason, the tests and the gate summary.

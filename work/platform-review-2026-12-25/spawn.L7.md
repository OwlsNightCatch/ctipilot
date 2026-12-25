# Lane L7: store and format health

Read `work/platform-review-2026-12-25/common.md` first. It carries the rules, working style and output contract that bind this lane. Your report file is `lanes/L7.md`.

**Goal.** Confirm the content store and the build are clean, and return only defects.

**Run.** `python3 tools/check_run.py --all` (alone, it runs every test suite), `python3 tools/window_review.py --since 2026-11-27`, `python3 site/build.py` (warnings), `python3 site/test_build.py`, `python3 tools/compose_prompts.py --check`, `python3 tools/state_edit.py check`. Redirect each output to a scratch file and read only the summary and the WARN and FAIL lines.

**Return.** For each command: exit code, the summary line, and every WARN, FAIL or failing test verbatim. If all are clean, say so in three lines. Restore any tracked file a command changed (`git status --short`, then `git checkout -- <path>`), and say which.

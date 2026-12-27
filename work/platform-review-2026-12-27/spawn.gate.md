# Lane gate: run the gates on the tree as it stands

Read `work/platform-review-2026-12-27/spawn.common.md` first. You change nothing. You run and you report.

Run these from the repository root, one after another, each with `JINA_API_KEYS= JINA_API_KEY=` in front, and capture only the tail of each:

1. `python3 tools/compose_prompts.py --check`
2. `python3 tools/state_edit.py check`
3. `python3 tools/adr.py check`
4. `python3 tools/check_run.py --all` (alone, it runs every test suite and takes minutes. Give the call a long timeout. Its last line counts: pass, warn, fail, acknowledged)
5. `python3 site/build.py` (give it a long timeout. Report every line that says warning, and the size line)
6. `python3 site/test_build.py`

For every WARN or FAIL print the full line. For a failing test suite print the failing test's name and its assertion message, at most 15 lines each. Do not fix anything. If a command cannot run in the sandbox (a port it cannot bind, a host it cannot reach), say which and what it printed. Note that `site/test_build.py` skips its browser check with exit 77 when no Playwright is installed: say whether it ran or skipped.

After the runs, `git status --short | grep -v "work/platform-review"` and report any file the runs themselves changed or created (a build output folder that is ignored does not count).

**Skills.** `engineering:debug` only to name the cause of a failure in one line each, not to fix it.

**Output.** `work/platform-review-2026-12-27/lanes/<name the spawn message gives>.md`. Return at most 25 lines: one line per gate with its result line, then the failures.

# Gate run for the v4.161 commit (mechanical)

Repo root `/home/user/ctipilot`. Run the checks below in this order, each alone, never two at once, each with the reader keys blank (prefix `JINA_API_KEYS= JINA_API_KEY=`). Edit nothing. Run every command under `timeout 900` (the full gate and the build under `timeout 1500`). Write the exact last lines of each output to `work/platform-review-2026-12-25/wave6/G6.md` with the UTC time of each run.

1. `python3 tools/compose_prompts.py --check`
2. `python3 tools/state_edit.py check`
3. `python3 tools/adr.py check`
4. `python3 tools/fork_sync.py check`
5. `python3 tools/test_prompt_commands.py`
6. Every `tools/test_*.py`, one after the other, in a loop that prints for each the file, the exit code and the last line. Report the count that passed and each one that did not.
7. `python3 tools/vuln.py check` (must exit 0)
8. `python3 tools/check_run.py --all` (with link checks, alone. The last line must read `0 warn · 0 fail`)
9. `python3 site/test_build.py` and `python3 site/test_cve_pages.py`
10. `python3 site/build.py` (must exit 0 and print no line with WARN or warning), then `du -sm site/_site | cut -f1` (report the number of MB)
11. `git status --short | wc -l`, and `git status --short -- entries runs retros threat-model | grep -v "README.md" | wc -l` (must be 0: the two README files under `entries/` and `runs/` are documentation and may change), and `git status --short -- .claude/settings.json .github | wc -l` (must be 0), and `git status --short | grep -c "settings.local"` (must be 0), and `git status --short -- state .cache | cat` (report the lines: expected are `state/cve_history.jsonl` as new and nothing else), and `git status --short -- work | grep -v "platform-review-2026-12-25" | grep -v "^ D work/cleanup/" | wc -l` (must be 0).
12. `grep -c "4.161" prompts/cti-run.md prompts/quality-audit.md prompts/CHANGELOG.md` (each at least 1), and `python3 -c "import yaml,sys; yaml.safe_load(open('config/product-names.yaml')); yaml.safe_load(open('config/org-profile.yaml')); print('yaml ok')"`.

A check that fails: run it once more alone after 60 seconds. If it fails again, go on with the other checks and report the failing lines at the end. Return: one line per check with pass or fail and the last output line, and for a failure the lines that name the cause.

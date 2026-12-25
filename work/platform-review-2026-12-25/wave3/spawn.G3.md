# Gate run for the v4.159 commit (mechanical)

Repo root `/home/user/ctipilot`. Run the checks below in this order, each alone, never two at once, each with the reader keys blank (prefix `JINA_API_KEYS= JINA_API_KEY=`). Edit nothing. Run every command under `timeout 900` (the full gate and the build under `timeout 1500`). Write the exact last lines of each output to `work/platform-review-2026-12-25/wave3/G3.md` with the UTC time of each run.

1. `python3 tools/compose_prompts.py --check`
2. `python3 tools/state_edit.py check`
3. `python3 tools/adr.py check`
4. `python3 tools/fork_sync.py check`
5. `python3 tools/test_prompt_commands.py`
6. `python3 tools/test_filled_profile.py`
7. `python3 tools/check_run.py --all` (with link checks, alone: wait until no other python process runs a test)
8. `python3 site/test_build.py`
9. `python3 site/build.py` (must exit 0 and print no line with WARN or warning)
10. `python3 tools/test_vuln.py`
11. `git status --short | wc -l`, and `git status --short -- entries runs retros threat-model | wc -l` (must be 1: only `entries/README.md`), and `git status --short -- .claude/settings.json .github | wc -l` (must be 0), and `git status --short | grep -c "settings.local"` (must be 0), and `git status --short -- state/vuln .cache | wc -l` (must be 0: the computed layer writes nothing into the public example).

A check that fails: run it once more alone after 60 seconds. If it fails again, stop and report the failing lines. Return: one line per check with pass or fail, and for a failure the output that names the cause.

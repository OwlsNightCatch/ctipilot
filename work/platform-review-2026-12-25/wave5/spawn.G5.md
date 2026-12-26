# Gate run for the v4.160 commit (mechanical)

Repo root `/home/user/ctipilot`. Run the checks below in this order, each alone, never two at once, each with the reader keys blank (prefix `JINA_API_KEYS= JINA_API_KEY=`). Edit nothing. Run every command under `timeout 900` (the full gate and the build under `timeout 1500`). Write the exact last lines of each output to `work/platform-review-2026-12-25/wave5/G5.md` with the UTC time of each run.

1. `python3 tools/compose_prompts.py --check`
2. `python3 tools/state_edit.py check`
3. `python3 tools/adr.py check`
4. `python3 tools/fork_sync.py check`
5. `python3 tools/test_prompt_commands.py`
6. `python3 tools/test_filled_profile.py`
7. `python3 tools/test_vuln.py`
8. `python3 tools/test_check_run.py`
9. `python3 tools/test_publish_run.py`
10. `python3 tools/test_merge_state.py`
11. `python3 tools/test_entry_record.py`, `python3 tools/test_claim_ledger.py`, `python3 tools/test_word_budget.py`, `python3 tools/test_scope_rules.py`
12. `python3 tools/vuln.py check` (must exit 0)
13. `python3 tools/check_run.py --all` (with link checks, alone: wait until no other python process runs a test. The last line must read `0 warn · 0 fail`)
14. `python3 site/test_build.py`
15. `python3 site/build.py` (must exit 0 and print no line with WARN or warning)
16. `git status --short | wc -l`, and `git status --short -- entries runs retros threat-model | wc -l` (must be 0), and `git status --short -- .claude/settings.json .github | wc -l` (must be 0), and `git status --short | grep -c "settings.local"` (must be 0), and `git status --short -- state .cache | wc -l` (must be 1: only `state/coverage_backlog.md`, one queued row), and `git status --short --ignored -- work | grep -c "cve-stream"` (must be 0).
17. `grep -c "4.160" prompts/cti-run.md prompts/quality-audit.md prompts/CHANGELOG.md` (each at least 1) and `grep -rn "—\|;" docs/adr/0046*.md docs/adr/0047*.md docs/adr/0048*.md | wc -l` (report the number).

A check that fails: run it once more alone after 60 seconds. If it fails again, stop and report the failing lines. Return: one line per check with pass or fail, and for a failure the output that names the cause.

# Gates before the commit of release v4.163

Work in `/home/user/ctipilot`. You run the gates and report their output. Change no tracked file, fix nothing, do not commit or push. If a gate fails, report the failure exactly and stop.

Run each command alone, one after the other, with the reader keys blanked, and keep the full output in `/tmp/pr-gates/<n>.txt`:

1. `JINA_API_KEYS= JINA_API_KEY= python3 tools/compose_prompts.py --check`
2. `JINA_API_KEYS= JINA_API_KEY= python3 tools/state_edit.py check`
3. `JINA_API_KEYS= JINA_API_KEY= python3 tools/check_run.py --all` (the full gate with link checks and every test suite: it can take many minutes, give the call a timeout of 600000 ms and run it in the background with a wait if it needs longer)
4. `JINA_API_KEYS= JINA_API_KEY= python3 tools/test_prompt_commands.py`
5. `JINA_API_KEYS= JINA_API_KEY= python3 tools/adr.py check`
6. `JINA_API_KEYS= JINA_API_KEY= python3 site/build.py` (warnings count, and the `site size:` line)
7. `JINA_API_KEYS= JINA_API_KEY= python3 site/test_build.py`
8. `git status --short | wc -l` and `git status --short` (so the commander sees every changed and untracked path), and `git diff --stat origin/main | tail -1`.

Return, in at most 25 lines: for each command its exit code and its last summary line verbatim, every WARN or FAIL line verbatim, and the output of step 8 in full (it may exceed the 25 lines). Then delete `/tmp/pr-gates/`.

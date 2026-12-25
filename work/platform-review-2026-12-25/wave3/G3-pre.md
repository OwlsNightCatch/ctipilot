# G3 first pass (pre-commit gate, v4.159), UTC 2026-12-25

All checks ran with `JINA_API_KEYS= JINA_API_KEY=`. Other sessions were editing files and running tests in the tree during this pass.

| # | Check | Result | Time (UTC) | Last lines |
|---|---|---|---|---|
| 1 | compose_prompts.py --check | pass (exit 0) | 18:55:22 | `in-sync:` prompts/cti-run.md, prompts/verification.md, cti-research.md, cti-verification.md |
| 2 | state_edit.py check | pass | 18:55:23 | `state/cves_seen.json: canonical` / `sources/sources.json: canonical` |
| 3 | adr.py check | pass | 18:55:23 | `45 records, 0 problems` |
| 4 | fork_sync.py check | pass | 18:55:23 | `check: ok (upstream, 29663 paths classified)` |
| 5 | test_prompt_commands.py | pass | 18:55:37 | `7/7 passed` |
| 6 | test_filled_profile.py | pass on 3rd run (see below) | 18:55:37 fail, 18:56:57 fail, 18:57:23 pass | `46/46 passed in 12 s` |
| 7 | check_run.py --all (links on) | pass | 18:57:38 to 18:59:04 | see below |
| 8 | site/test_build.py | pass | 18:59:10 to 18:59:17 | `All tests passed.` |
| 9 | site/build.py | pass, 0 WARN/warning lines | 18:59:21 to 19:00:13 | `built .../site/_site · entries=1307 days=225 updates=1212 entities=4143 cves=1967 sources=390 ... writes=8 skips=19486` |
| 10 | test_vuln.py | pass | 19:00:13 to 19:00:18 | `46/46 passed` |
| 11 | git status | pass | 19:00:18 | total 89; entries/runs/retros/threat-model 1 (`entries/README.md`); settings.json + .github 0; settings.local 0; state/vuln + .cache 0 |

## Check 6, the two failed runs

```
FAIL filled: tools/test_entry_record.py
  FAIL test_no_value_of_the_store_that_opens_with_no_names_a_fix: AssertionError([])
  33/34 passed
45/46 passed
```

`tools/test_entry_record.py` was modified by another session at 18:57:02, after both failed runs had started. The third run (18:57:23) passed. `python3 tools/test_entry_record.py` in the real tree also gave `34/34 passed` (exit 0) between the runs.

## Check 7, full output (the run printed only these 2 lines)

```
check_run.py — scope: --all (whole content store)
summary: 37 pass · 0 warn · 0 fail · 30 acknowledged
```

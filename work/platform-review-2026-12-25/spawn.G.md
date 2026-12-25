# Gate run before the commit

Working directory `/home/user/ctipilot`. You run the gates of a platform review and report pass or fail lines. You edit nothing and fix nothing.

Blank the reader keys first: `export JINA_API_KEYS= JINA_API_KEY=`. Run these four, one after the other, each with its output redirected to a file under `work/platform-review-2026-12-25/scratch/G/` (use the `.out.md` suffix, not `.txt` or `.log`), and read only the summary and any WARN, FAIL, error or traceback lines:
1. `python3 tools/compose_prompts.py --check`
2. `python3 tools/state_edit.py check`
3. `python3 tools/check_run.py --all` (alone, it runs every `tools/test_*.py` suite and `site/test_build.py`, allow ten minutes)
4. `python3 site/build.py` (allow five minutes)

Then: `git status --short | grep -v "work/platform-review-2026-12-25/"` and report any file that is not a tracked modification or one of these expected new files: `retros/dispositions/session_01L6RbRT2QeEauGKTr7kDpoJ.yaml`, `site/product_classes.yaml`, `site/threat_map_model.py`, `tools/scope_rules.py`, `tools/test_scope_rules.py`, `tools/test_threat_map.py`, `tools/threat_map.py`, `docs/audits/2026-12-25-platform-review.md`. Also report whether any file under `entries/` or `runs/` shows as changed (none may), and whether the site build left generated output that git sees as untracked.

Return at most 12 lines: per command its exit code and summary line, every WARN, FAIL or traceback verbatim, and the two git checks.

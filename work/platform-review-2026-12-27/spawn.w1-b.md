# Lane w1-b: the drop check reads the field `auth` (item 1.3)

Read `work/platform-review-2026-12-27/spawn.common.md` first.

**Goal and why.** `_unauthenticated_criticals` in `tools/check_run.py` never reads the field `auth`. On the fire `2026-12-27T0355Z-intel` three authentication bypasses scored 9.1 to 9.8 passed the drop check (`python3 tools/check_run.py <run-id> --drops`) without a named precondition. Make the check question a dropped flaw whose record says no authentication is needed or that is an authentication bypass, so that a drop text has to name the precondition that makes it not relevant.

**Where to look.** `work/platform-review-2026-12-27/review/pipeline.md` § "T2. Drop check (Apinizer)" (lines 43 to 55). The drop check's rules: `python3 tools/prompt_section.py cti-run --list`, then the Phase 2 section that names `--drops`. The decision record that covers the drop check under `docs/adr/` (§ Reopen when).

**Scope.** `tools/check_run.py` and the test file that covers `--drops` (find it under `tools/test_*.py`). Nothing else. If a prompt sentence must change, give it in your return.

**Done when.** Both drop texts of the fire of 12-27 that the review names are questioned. A replay of `--drops` over every December fire under `work/2026-12-*` shows how many new questions the change raises per fire (before and after). The replay writes nothing into those folders (check `git status --short work/` after it and restore anything it touched).

**Skills.** `engineering:testing-strategy` before you write tests. `engineering:debug` on a failing test.

**Output.** `lanes/w1-b.md`, return as the common brief says.

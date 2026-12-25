# Lane L8: publish chain and operations

Read `work/platform-review-2026-12-25/common.md` first. It carries the rules, working style and output contract that bind this lane. Your report file is `lanes/L8.md`.

**Goal.** Find weaknesses in the path from a fire's commit to the live site, and prepare the one known workflow fix as a patch file for the operator.

**Where to look.** `.github/workflows/`, `tools/publish_run.py`, `.claude/hooks/`, `.claude/settings.json`, `.claude/memory/scheduler-and-workflow-races.md`, and the `publish_status` and `publish_note` fields of the run records since 2026-11-27 (`grep -h publish_ runs/2026-1[12]-*/*.md`). The retro of run 2026-12-25T0355Z-intel records a publish race.

**Questions.** Publish races, failed merges, cancelled deploys, stop-hook turns: how often in the window, and the cause of each. Known open item: `deploy-site.yml` needs its `concurrency` block at job level, and `auto-merge-claude.yml` should exit 0 when the branch is gone and its commit is already in `main`. Check both claims against the files. The repo's token cannot push workflow files, so write the change as a unified diff to `work/platform-review-2026-12-25/operator-workflow.patch.md` (a fenced diff the operator can apply with `git apply`), without editing the workflow files themselves. Anything else that could stop the site from updating is a finding.

# Lane w1-f: stale documents (item 1.6)

Read `work/platform-review-2026-12-27/spawn.common.md` first.

**Goal and why.** On 2026-12-27 the operator applied items 1, 2, 3 and 6 of `docs/operator-patches.md` (the fire watch, the publishing patch, the CVE watch, the removal of the weekly source check) and deleted the old branches (item 5). Item 7 (a rule that refuses direct pushes to `main`) is answered with no: the ruleset stays as record 0059 has it. `docs/architecture.md`, `docs/operating.md`, `site/README.md` and `docs/vulnerability-layer.md` still describe the weekly source check or call the CVE watch a patch.

**Where to look.** `work/platform-review-2026-12-27/review/pipeline.md` § "Stale documents found on the way" (lines 217 to 223). `work/platform-review-2026-12-27/review/site.md` § 10. `work/platform-review-2026-12-27/decisions.md` § "What the operator told us". `ls .github/workflows/` is the truth for which workflows exist. `grep -rn` each workflow name and "source check" across `docs/`, `site/README.md`, `README.md`.

**Scope.** `docs/architecture.md`, `docs/operating.md`, `site/README.md`, `docs/vulnerability-layer.md`, `docs/operator-patches.md`, and any other file under `docs/` (not `docs/adr/`, not `docs/audits/`) that describes a workflow that is gone or calls an applied one open. Not `CLAUDE.md`, not `prompts/`, not `.claude/`. If one of those is stale too, give the exact sentence in your return.

**Done when.** No document describes a workflow that is gone or calls an applied one open. `docs/operator-patches.md` marks items 1, 2, 3, 5 and 6 as applied on 2026-12-27 and item 7 as answered with no, in the file's own form. Return the grep that proves it.

**Skills.** `engineering:documentation` before you edit.

**Output.** `lanes/w1-f.md`, return as the common brief says.

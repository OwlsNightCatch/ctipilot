# Lane w1-d: what the fires cost (item 1.5)

Read `work/platform-review-2026-12-27/spawn.common.md` first.

**Goal and why.** The operator's usage reports and the recorded costs disagree. Three defects. (1) `python3 tools/retro.py usage` drops the cost of today's report format. (2) The retrospective of 2026-12-26 has no usage in its facts although `work/2026-12-26T0355Z-intel/usage.json` exists. (3) Haiku calls are not priced. Fix the first two. Decide the third (price them from the tool's own price table if the family is known there, otherwise say what is missing) and say what you decided. Then attach the nine reports the way `review/costs.md` § "The reports, for `python3 tools/retro.py usage`" says.

**Where to look.** `work/platform-review-2026-12-27/review/costs.md` (75 lines, read it whole). `python3 tools/retro.py --help` and `usage --help`. `tools/session_usage.py` only if the defect is there.

**Scope.** `tools/retro.py`, `tools/session_usage.py` if needed, their tests under `tools/`, and the files `retro.py usage` itself writes when you attach the nine reports. A retrospective's own answers are not rewritten: only the usage facts the tool attaches. Another lane runs `python3 tools/retro.py dispose` once during your work, so keep the file importable between edits where you can.

**Done when.** `JINA_API_KEYS= JINA_API_KEY= python3 tools/retro.py digest --since 2026-12-20` shows a cost line for every run with the operator's figure beside it. Paste those lines in your report.

**Rule to keep in mind.** The usage reports are the operator's own cost figures and belong in the repository. Nothing from the site's analytics does.

**Skills.** `engineering:testing-strategy` before you write tests. `engineering:debug` on a failing test.

**Output.** `lanes/w1-d.md`, return as the common brief says.

# Lane w1-int: integrate Wave 1 as version v4.164

Read `work/platform-review-2026-12-27/spawn.common.md` first. For this lane its rule "No banner, no CHANGELOG" is lifted: you are the integration step. You still do not commit.

**Goal.** Six lanes built Wave 1 (repairs) in the working tree. Apply the small edits they handed over, then write the version: banner bump and `prompts/CHANGELOG.md` entry, by `.claude/rules/prompt-editing.md` (read it).

**Read the lane returns** in `work/platform-review-2026-12-27/lanes/w1-a.md` to `w1-f.md` (the part "changes other files need" and the CHANGELOG text each offers, not the whole reports). `git diff --stat` shows what stands.

**Apply these edits.**
1. From w1-a: `prompts/quality-audit.md` item 15, `docs/architecture.md` § What the revision watch does (new bullet), `.claude/agents/cti-research.md` near line 67 ("and every entry named under it"). Exact text is in `lanes/w1-a.md`.
2. `tools/check_run.py` near line 561: the message names "the weekly source-health action", which is gone. Make it say that the source check of a fire writes the file. Check that no test pins the old words.
3. `tools/test_prompt_commands.py` near line 210: on Python 3.13 argparse prints choices without quotes, so the suite is 6 of 7 here. Lane w1-d proposes `(?: \(choose from '?([^',)]*))?` for the last group. Check it yourself with `engineering:debug`, fix it so that the suite passes on this Python and still parses the quoted form, and run it.
4. `.claude/memory/operator-directive-2026-12-26-cve-history-and-advisories.md` line 28 says the CVE watch workflow is one of the patches. The operator applied it on 2026-12-27. Change that one sentence to the current state and keep the rest.
5. `docs/operating.md` § Cost (or where costs are described): one sentence that `python3 tools/retro.py digest` shows the operator's reported figure beside the estimate when a usage report is attached, and that Haiku calls are not priced because they are not in the transcripts (detail in `lanes/w1-d.md`).
6. Item 1.1 (Danfoss) was not written by this session, and the backlog row stays open. Write nothing for it.

**Then the version.** Bump the banner to v4.164 in every file that carries `Prompt version` (find them: `grep -ln "Prompt version" prompts/*.md .claude/agents/*.md`), in lockstep. Write the `prompts/CHANGELOG.md` entry `## 4.164 — 2026-12-27 (...)` at the head in the form of the entry below it, with `### Why`, `### What changed`, `### What stays`. It names for each rule added the text it replaces (lanes w1-a and w1-c give theirs). Items to cover: 1.2 revision watch names every citing entry (17 more today, no extra page), 1.3 the drop check reads `auth` (questions over December 23 to 26, the Apinizer drops questioned), 1.4 a fix logged as applied prints with the current sentence and a CHECK (75 of 1,994 over December, 3 of 4 known unmade fixes), retro suggestion `2026-12-24#R3` adopted, 1.5 costs (cost line 9 of 9 runs, operator's figure beside each, Haiku not priced and why, a new drift WARN in `retro.py check`), 1.6 stale documents, 1.7 the Microsoft IIS tombstone, the test fix of point 3. Say that 1.1 was left to a fire or audit and why (a record needs a run id that resolves to a run record). No decision record is created or reversed in this wave: say so if that is what you find, and if you find that one is, stop and report it.

The CHANGELOG body has no em dashes and no semicolons. The one exception is the `## X.Y — date` heading, whose dash the gate parses.

**Checks.** `python3 tools/compose_prompts.py --check`. `python3 tools/test_prompt_commands.py`. `python3 tools/test_check_run.py`. `python3 tools/adr.py check`.

**Scope.** The files named above. Nothing else.

**Skills.** `engineering:documentation` for the CHANGELOG entry and the doc sentences. `engineering:debug` for point 3.

**Output.** `lanes/w1-int.md`, return as the common brief says, with the list of every file you touched.

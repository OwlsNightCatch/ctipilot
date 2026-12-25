# Platform review 2026-12-25: common brief for implementers

You implement one fix set of a platform review of ctipilot.ch (repo root `/home/user/ctipilot`). A commander session decided what ships. Other implementers work in the same tree at the same time on other files. Read `CLAUDE.md` § "Hard rules" and the lane report sections your brief names (print one section with `python3 tools/prompt_section.py <path> "<heading>"`, or a narrow grep, not whole files).

## Rules that bind you

- **Your file set is exclusive.** Edit only the files your brief lists (and new files it names). If a fix needs a change in another set's file, do not make it: describe the change in your report and the commander routes it.
- Do not commit, push, or edit `CLAUDE.md`, `prompts/CHANGELOG.md` or the version banners of `prompts/cti-run.md` and `prompts/quality-audit.md`. An integration agent writes those from your report.
- Never hand-edit an `ORG-PROFILE` managed block in a prompt or agent definition. `python3 tools/compose_prompts.py --write` renders them.
- Do not rework past content: no edit to any file under `entries/`, `runs/`, `retros/`. Never delete one.
- Never pass a past fire's run id to a tool that writes under `work/<run-id>/`. Replays read past fires' artifacts read-only, or copy them to `work/platform-review-2026-12-25/scratch/<set>/`. If a tool regenerates a tracked artifact, restore it with `git checkout -- <path>`.
- Blank the reader keys for every command: `export JINA_API_KEYS= JINA_API_KEY=`.
- Hard invariants may get cheaper or sharper, never weaker: AI-content transparency, no IOCs, two-source verification, English output, feature-branch publishing, the mechanical gate, the verifier loop, the entry lifecycle, the entity registry, relevance discipline, run records and retros, memory commits.
- No scanning, probing or enumeration of any organization, ever. Organization facts come only from `config/org-profile.yaml`. The shipped profile is a generic demo and names no real organization's systems: every new config block ships empty.
- Stdlib only. Install no dependency. Name models by family alias (`opus`, `sonnet`).
- User-facing text, comments, docs and reports: English, no em dashes, no semicolons, short active sentences.
- Keep it simple. The smallest change that fixes the measured defect. Tools own mechanics (scope, sizing, counting), prose keeps one principle.

## How to work

- Write or update the tests first, then the code. Run your own test suites (`python3 tools/test_<name>.py`, `python3 site/test_build.py`) and, when you touched a tool command line or its flags, `python3 tools/test_prompt_commands.py`. Do not run `python3 tools/check_run.py --all` while other implementers are mid-edit, since it runs every suite. A gate agent runs it later.
- Where a change touches a fire's behaviour, replay it against recent fires' artifacts under `work/2026-12-1*`/`work/2026-12-2*` and report the measured effect: flags, calls or tokens before and after.
- Keep each tool output small. Use narrow search terms and print only the few lines or the one section you need. Widen only if the first look misses.
- Treat warnings from other agents, notes and your own earlier plans as things to check, not rules. Finish what you were asked for, and report minor side effects instead of stopping.
- When several tool calls do not depend on each other, make them in one message.

## Output contract

Write the full report to `work/platform-review-2026-12-25/impl/<set>.md`: per fix its finding id, the files and functions changed, tests added, the measured effect, and a section "For the prompts" with the exact command lines, flags and output shapes that prompt text must name. Then return a message of at most 25 lines: what shipped per finding id, test results (suite and count), measured effects, anything you could not do and why, and every change you need in another set's file.

# Lane review: cold review of one wave's diff

Read `work/platform-review-2026-12-27/spawn.common.md` first. You built none of this. You change nothing: you read and you report.

**Goal.** One wave of the build stands uncommitted in the working tree. Read the whole diff cold, against `CLAUDE.md` (hard rules, § Self-evolution invariants), `.claude/rules/prompt-editing.md`, `.claude/rules/decision-records.md` and the rules of the common brief. Find what is wrong before it reaches `main`, where two unattended routines run on it every day.

**The diff.** `git status --short` and `git diff` (plus untracked files outside `work/platform-review-2026-12-27/`). Read it file by file, not as one dump: `git diff --stat` first, then `git diff -- <path>` per file. Skip the generated usage blocks under `retros/` after you have checked two of them and confirmed with `git diff --stat -- retros/` that no line was removed.

**What the wave was meant to do** is in the spawn message that sent you here (the wave's item list in `work/platform-review-2026-12-27/brief.md`). The lane reports under `work/platform-review-2026-12-27/lanes/` say what each builder claims. Treat them as claims to test, not as facts. Do not read them before you have read the diff.

**Look for.**
- Correctness: a wrong condition, an unhandled empty or missing field, a regular expression that matches too much or too little, a test that cannot fail, a changed message that a test or a prompt still quotes.
- What a fire or an audit meets: a new WARN or FAIL the routines will hit on their next run, a command in a prompt that no longer parses, output that grew in a way that costs every fire tokens.
- Rules: a hard invariant weakened, a published entry or run record changed outside the lifecycle, a banner without its CHANGELOG entry or the reverse, a decision made without a record, an `ORG-PROFILE` block touched by hand, an IOC, a site-identity literal in `site/build.py`, anything from the site's analytics, a key or a token in a file.
- Text: an em dash or a semicolon in operator-facing text the wave wrote, a dated model id, a sentence that is no longer true after the change.
- Run the tests of the touched tools yourself (`python3 tools/test_<name>.py`), keys blanked. Do not run `python3 tools/check_run.py --all` (a gate agent runs it).

**Scope.** No edits. If you must try a fix to prove a defect, do it in a copy under `$TMPDIR`.

**Skills.** `engineering:code-review` before you start.

**Output.** `work/platform-review-2026-12-27/lanes/<name the spawn message gives>.md`. Return at most 30 lines: each defect with `path:line`, why it is wrong, the fix, and a severity (blocks the wave, fix before ship, note). Say plainly when a file is clean. End with one line: ship, or ship after fixes, or do not ship.

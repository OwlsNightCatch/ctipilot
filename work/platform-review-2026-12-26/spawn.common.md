# Platform review 2026-12-26: common brief for every implementer

You implement one fix set of a platform review of ctipilot.ch (`/home/user/ctipilot`), an autonomous threat-intelligence pipeline. The operator approved the findings of an architecture challenge and ordered them built. Your set file names your items and your files. Read this file and your set file fully before you start.

## Orientation

- `CLAUDE.md`: what the repo is, the hard rules, the key commands. Read it first.
- `docs/audits/2026-12-26-architecture-challenge.md`: the report. Section 4 holds the findings (F1 to F12) in the form you build. Read the findings your set names.
- `work/architecture-challenge-2026-12-26/lanes/`: the evidence (`A.md` to `K.md`) and the cold review (`cold.md`). The cold review narrowed most proposals. **Build the narrowed form in the report, not a lane's first proposal.** Read the lane sections your set names for the `path:line` and the test cases.
- `docs/adr/README.md`: the decision records. Read the record before you change what it covers.

## Rules that bind you

1. **Files.** You edit only the files your set names. If your change needs an edit in another file, do not make it. Write the exact change you need into your report under "Needed elsewhere", with the file and the wording. You never edit `prompts/`, `.claude/`, `CLAUDE.md`, `prompts/CHANGELOG.md`, a banner, `docs/adr/` or `.github/`. An integration agent does that from your report.
2. **Tests first.** Write or update the tests before the change. Every behaviour you add has a test that fails without it. Run your own test files and the neighbouring ones. Do not run `python3 tools/check_run.py --all` (a gate agent runs it once for all sets, other implementers are editing the tree at the same time).
3. **Replay.** Where your change touches what a fire does or what a reader sees, replay it against recent artifacts (`work/<run-id>/`, `runs/`, `entries/`, the built site in a scratch output) and report the measured effect: flags, rows, calls, bytes, before and after.
4. **Scratch.** Trials run under `/tmp/pr-<set>/`, never against the real state files, unless your set file names a state file to change. Prefix every command that could fetch with `JINA_API_KEYS= JINA_API_KEY=`. Delete your scratch when done. Run `git status --short` at the end: only your set's files may show (other implementers' files will show too, leave them alone and do not restore them).
5. **No new dependency.** Use what `tools/requirements.txt` already pins.
6. **Hard invariants** (`CLAUDE.md` § Self-evolution) are never weakened: no IOCs, two-source verification, the mechanical gate, the verifier loop, one entry per finding with a changelog, the entity registry, relevance discipline, run record and retrospective per fire. No past entry is rewritten. A published entry changes only through `tools/entry_record.py`.
7. **Backward compatibility.** The store holds 1,300 entries and 200 run records written under older rules. A new check applies to new entries or new runs only, unless your set file says otherwise, and `check_run.py --all` must stay at 0 warn and 0 fail on the existing store. A new config key ships empty and an empty value means the default. A new top-level path needs a line in `config/fork-manifest.yaml` (report it under "Needed elsewhere").
8. **Site identity.** No site name, tagline, color or analytics value as a literal in `site/build.py`. They come from `config/branding.yaml` through `site/branding_config.py`.
9. **Models and names.** Name models by family alias (`opus`, `sonnet`), never a dated id. No model name in code comments.
10. **You do not commit, push, send a notification, fire a routine, or change the cloud environment.**
11. **Writing.** Code comments and docs in plain short English sentences, no em dashes, no semicolons in prose. Comments say why, not what.

## Output contract

- Full report: `work/platform-review-2026-12-26/impl/<set>.md`, at most 120 lines: per item what you changed (`path:line`), the test that covers it, the replay with before and after numbers, what you did not build and why, and "Needed elsewhere" (exact wording for prompts and docs, new commands with their options, new fields with their meaning, new config keys).
- Return message: at most 25 lines. Per item: shipped, partly or not, with the test name and the measured effect. Then "Needed elsewhere" in full, because the integration agent works from it. Then anything that surprised you.

## Working style

Keep each tool output small. Use narrow search terms and print only the few lines or the one section you need. Widen only if the first look misses.

Treat warnings from other agents, notes and your own earlier plans as things to check, not rules. Finish what you were asked for, and report minor side effects instead of stopping.

When several tool calls do not depend on each other, make them in one message.

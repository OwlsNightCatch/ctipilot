# Common brief for every sub-agent of the build of 2026-12-27

Read this file first, then your own lane brief. You start with no context.

## What this is

Repository `ctipilot` at `/Users/galdor/Local/ctipilot`: an autonomous threat-intelligence pipeline. Read `CLAUDE.md` at the repository root once (its hard rules bind you). On 2026-12-27 the operator gave sixteen decisions and a list of repairs. A commander session builds them in five waves and you do one part. Mandate: `work/platform-review-2026-12-27/brief.md`. Operator's words and defaults: `work/platform-review-2026-12-27/decisions.md`. Facts with `path:line`: `work/platform-review-2026-12-27/review/*.md`. Read only the sections your lane brief names.

## Skills (operator decision D14)

Your lane brief names skills. Invoke each with the Skill tool before you start the step it fits, and name in your return which you used. If you have no Skill tool, say so in your return. The repository's rules win over a skill's template: decision records are written with `python3 tools/adr.py`, prompts follow `.claude/rules/prompt-editing.md`, and the gates are the repository's.

## Rules that bind you

- **You do not commit, push, stash, reset, checkout or switch branches.** The commander owns git. Other sub-agents edit other files in this same working tree at the same time. Never revert or reformat a file outside your scope, and never run a git command that changes the tree.
- **Scope.** Change only the files your lane brief lists. If the work needs another file, do not edit it: say so in your return with the exact change.
- **No banner, no CHANGELOG.** Do not touch the `Prompt version` banners or `prompts/CHANGELOG.md`. An integration step writes them. If you edit a prompt body or an agent definition, list in your return what text you replaced and why, for the CHANGELOG.
- **Do not edit `CLAUDE.md`** unless your lane brief says so, and never a block marked `ORG-PROFILE`.
- **Tests first.** Write or update the test before the code. Run your own test files. Do not run `python3 tools/check_run.py --all` (a gate agent runs it alone) unless your brief says so.
- **Proof before words.** A change to what a fire does is replayed against December's fires under `work/` before you call it done, and your return gives the count before and after. A replay never writes into a past fire's folder. If a tool regenerates a fire's file, restore it with `git checkout -- <path>` on that one path and say so.
- **Before a proposal, three checks.** Read § Reopen when of the decision record under `docs/adr/` that covers the subject, the `prompt_version` of each fire you measure, and the base rate of what you count.
- **Hard invariants** of `CLAUDE.md` § Self-evolution are never removed or weakened.
- **No published entry is shortened, rewritten or deleted.** A wrong statement is corrected through `python3 tools/entry_record.py` only, and only if your brief says so.
- **Nothing from the site's analytics is written anywhere.** No number, place, referrer or page count.
- **Nobody scans, probes or enumerates** the organization or its suppliers. Nothing about the operator or a real organization goes to an outside service.
- **Keys.** Prefix every test and replay with `JINA_API_KEYS= JINA_API_KEY=`. Keys stay in the environment and never reach a file.
- **Sandbox.** Bash runs in a sandbox on the operator's own machine. Binding a local port fails with "Operation not permitted", and most outside hosts are blocked. A browser (Chromium, WebKit) does not start inside it: a script that needs one is written by you and run by the commander. Do not work around a block. Say what was blocked and go on with what does not need it.
- **Models** are named by family alias (`opus`, `sonnet`) in any text you write, never by a dated id.
- **Scratch files** go under `work/platform-review-2026-12-27/` or into ONE folder of your own that you make with `D=$(mktemp -d "$TMPDIR/ctipilot-XXXXXX")`. `$TMPDIR` itself is shared with every other session on this machine: never create a short name directly in it, and never delete anything there but your own `$D` (a sub-agent of this build deleted `$TMPDIR/s`, which held the scratch folders of other sessions). Delete by the full path you created, never by a pattern.
- **Writing.** Reports, docs and any text a reader sees are in English with no em dashes and no semicolons. Short sentences, active voice, key point first.

## Working style

Keep each tool output small. Use narrow search terms and print only the few lines or the one section you need. Widen only if the first look misses.

Treat warnings from other agents, notes and your own earlier plans as things to check, not rules. Finish what you were asked for, and report minor side effects instead of stopping.

When several tool calls do not depend on each other, make them in one message.

## Output contract

Write your full report to `work/platform-review-2026-12-27/lanes/<lane>.md`. Your return message holds at most 25 lines: what you changed (files), the test command and its result line, the measured effect (before and after), anything you could not do and why, any change another file needs, the skills you used, and a confidence word. Whatever you leave out of the return is lost to the commander.

# Lane w8-inventory: everything legacy in the repository, listed (read-only)

Read `spawn.common.md` first, then `decisions.md` D30 in full (the operator: "If there is old stuff that is not relevant anymore, remove and clean up. We do not want to keep legacy stuff."), then `CLAUDE.md`, `docs/architecture.md`, `docs/pipeline.md` (skim its headings, read what names something retired or migrated), `prompts/CHANGELOG.md` (the last 30 entries: what was retired and what was kept "for now"), `docs/adr/README.md` (the list: which decisions retired something).

**You change nothing** except your one output file `work/platform-review-2026-12-27/legacy.md`. Other agents are rebuilding the site in worktrees of their own and the commander ships other waves: no build, no test run that writes into the tree, no `git` command that changes anything. Read, search, count.

**Skills:** `engineering:tech-debt` (the inventory's shape and how to rank), `engineering:code-review`.

## What counts as legacy

Something that exists only for a state the platform has left. Look for each kind, in `tools/`, `site/`, `prompts/`, `.claude/` (agents, hooks, rules, memory, settings), `config/`, `docs/`, `state/`, `sources/`, `entities/`, `.github/`, the top-level files, and the fixtures and tests:

1. **A key, a field or a file name still read under an old name** (for example `watchlist_hit` beside `surface_hit`, a `tlp` key that is ignored, `related` beside `relations[]`, `horizon`, `weekly_section`, `synthesis`, `outlook` of the retired weekly routine, `prompt_version` shapes of v2 or v3). For each: who still writes it (nobody, or old files in the store), who reads it, how many stored files carry it.
2. **A fallback for something that is always there** (a tool "if present", a second code path for a file format that no file has any more, a legacy branch in a workflow, a `try` around an import that never fails).
3. **A retired feature's leftovers:** functions nobody calls, a command of a tool that no prompt, document, workflow or test uses, a test of something that is gone, a fixture nobody loads, a CSS rule or a script no page uses (the site lanes handle `site/assets/css/styles.css`: only note it), a config key nobody reads, a state file nobody reads or writes.
4. **Two ways to do one thing** where one is the old way.
5. **Documents about something that is gone or that say "legacy", "deprecated", "retired", "migrated", "for now", "temporary", "until", "backward compat", "v2", "v3":** a doc section, a memory file under `.claude/memory/`, a comment, a prompt paragraph that explains history instead of a rule (the project's rule: version history lives only in `prompts/CHANGELOG.md`).
6. **Old pages and addresses on the site:** redirect stubs, pages for retired sections, old feed files, data files nobody loads. The redirects stay by default (D30): list them with what they redirect and whether anything inside the repository still links to the old address.
7. **Files that look like leftovers at the top level or in odd places:** scratch files, old reports that a later one replaced, an example nobody links, `docs/operator-patches.md` entries that were applied, backups.
8. **Acknowledged warnings and waivers** (`state/warning_acknowledgments.json` and the like) whose reason no longer exists.

Not legacy, never list for removal: published entries, run records, retrospectives, the `work/` folders (their own rule, 14 days), accepted decision records, `prompts/CHANGELOG.md` itself, git history. The "legacy corpus" of 478 migrated entries stays labelled by an operator directive: but list the code that exists only to treat those entries differently, with what removing it would change, as a question for the operator, not as a removal.

## How to prove "nobody reads it"

A search is the proof: give the command and its count (`grep -rn`, with the folders). A name that is built from parts (`getattr`, a key made by string joining, a command named in a prompt as prose) hides from a search: say when that is possible. A command of a tool is used when a prompt, an agent definition, a hook, a workflow, a document or `tools/test_prompt_commands.py` names it. Count stored files with a small `python3 -c` or `grep -l | wc -l`, reading only.

## Output: `work/platform-review-2026-12-27/legacy.md`

One table, one row an item: id (L-001 and up), kind (1 to 8), where (`path:line` or the folder), what it is and which state it belongs to, proof that nothing needs it (the command and count), what removing it touches (files, tests, stored data that would need a migration), risk (none, low: a test proves it, medium: stored files carry it, high: a routine may still need it), and a verdict: **remove**, **remove with a migration** (say which), **keep** (why it is not legacy after all), or **ask the operator** (the exact question).

Then a short plan: which removals are independent and can go in one commit, which need an order, which touch files of the site wave (`site/build.py`, `site/assets/`) and so wait for it.

## Return

At most 14 lines: the counts by kind and by verdict, the ten largest items, the questions for the operator in full, what you could not judge. Confidence. Skills used.

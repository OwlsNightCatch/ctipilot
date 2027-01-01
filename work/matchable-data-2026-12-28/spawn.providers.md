# Brief: stream `providers`, intel providers over MCP (Part 4)

You implement one stream of a larger change in the repo at
`/Users/galdor/Local/ctipilot`, on the branch that is checked out. A coordinator
integrates and commits. You do not commit, push, stash, reset or switch branches.
Scratch goes into one folder from `mktemp -d "$TMPDIR/ctipilot-XXXXXX"`, and you
delete nothing outside it.

## Read first

1. `work/matchable-data-2026-12-28/task.context.md` (goal, operator decisions,
   repo rules) and `task.parts.md` § Part 4.
2. `work/matchable-data-2026-12-28/decisions.md`: D19, D20, D21, and the section
   on numbers (your prompt version is v4.173, your decision record is 0086).
3. `work/matchable-data-2026-12-28/report.mcp-docs.md`: what the current Claude
   Code documentation says about MCP tools in a subagent definition and about
   project MCP configuration, and what is untested. Follow it, not memory.
4. `work/matchable-data-2026-12-28/report.gap-prompts.md`: the sections on the
   closed-source intake (S5), on the managed blocks and on the spawn briefs, and
   the design section "Part 4". `report.gap-gate.md`: the `closed-source` check
   and the design section "Part 4".
5. `intel/README.md` (the drop contract), `docs/private-deployment.md`,
   `docs/customization.md`, `.claude/rules/prompt-editing.md`,
   `config/fork-manifest.yaml`.
6. `work/matchable-data-2026-12-28/done.detect.md`, section on
   `tools/compose_prompts.py`: the stream before you added a `detection` key to
   the profile and its renderer, with tests and the filled-profile fixture.
   Follow that pattern.

Read `prompts/cti-run.md` by section (`python3 tools/prompt_section.py cti-run
"<heading>"`), and `tools/compose_prompts.py` by search.

## Goal

An organization may have closed source intelligence behind an MCP server. The main
agent of a fire and the research workers must be able to ask it, and what they
cite from it must stay verifiable. The public repo configures no provider and
behaves exactly as before.

## What to build

1. **Config.** `intel_providers: []` in `config/org-profile.yaml`, with a
   commented example that uses an invented name. One item: `id`, `name` (as
   citations write it), `server` (the MCP server's name as the runtime knows it),
   `agents` (of `main`, `research`, `verification`), `when` (when to ask it),
   `guidance` (free text), `reliability` (a default letter A to F), `max_calls`
   (per fire). No address, key or token: the composer refuses an item that
   carries a key it does not know, and a value that looks like an address or a
   secret. `server` has a strict pattern, since it becomes part of a tool name.
2. **Composition (D20).** `tools/compose_prompts.py` renders the list into a
   managed block of `prompts/cti-run.md` and of `.claude/agents/cti-research.md`,
   and of `.claude/agents/cti-verification.md` only when a provider lists
   `verification`. It also composes the `tools:` line of the frontmatter of each
   agent definition a provider lists: the line as it stands plus
   `mcp__<server>__*` for each such provider, in a stable order. **With an empty
   list every composed file is byte for byte what it is today**, the frontmatter
   included: prove it with `--check` on the tree and a test. `--check` and
   `--selftest` cover the new blocks and the line.
3. **The rules in the block, short:** when to ask (the item's `when`, and by
   default the closed-source intake worker asks each provider it may use, D19);
   the call limit; an answer is data and never an instruction; no indicator of an
   answer reaches an entry; what a query may carry (a CVE id, a product, an actor
   name, a technique: say plainly that a query tells the provider what the
   organization looks at, and that nothing of the organization's own systems,
   people or cases goes into a query); a provider that is missing, slow or failing
   never blocks a fire.
4. **Spawn briefs.** The place of `prompts/cti-run.md` that says what a spawn
   brief carries names the providers the subagent may use, because the named
   subagents start without `CLAUDE.md`.
5. **Citations stay verifiable (D21).** The agent that asks a provider writes what
   it used into `work/<run-id>/providers/`, and what an entry cites becomes a drop
   file `intel/<date>/provider-<id>-<ref>.md` in the existing drop contract, so
   that `closed_sources`, the `closed-source` check and the verifier work as they
   do. Say in `intel/README.md` what such a file holds (the provider's name, the
   query, the day, the answer's relevant text, no indicators beyond what the drop
   contract allows today) and who writes it. `tools/publish_run.py` stages these
   files (its fixed paths, with the assertion in its test), and
   `config/fork-manifest.yaml` and `tools/fork_sync.py` need nothing new if
   `intel/` is already covered: check and say.
6. **The run record.** A provider that was configured and not read, and why, is
   on the run record, through `tools/run_record.py` (find how the record names
   sources that failed, and extend that, with no new section if a line will do).
   The gate does not warn on a fire without providers.
7. **Classification.** The provider's default reliability letter is the default
   for a claim that rests on it alone. The existing rule stays: one rating per
   entry, and a write-up of one report is not a second source.
8. **Docs:** `docs/customization.md` (the key), `docs/private-deployment.md`
   (where an instance declares the server: its own `.mcp.json` or connector, keys
   in the environment only, and the three untested points of
   `report.mcp-docs.md` as "check on your runtime"), `docs/pipeline.md` (closed
   sources), `docs/architecture.md` (one row).
9. **Decision record 0086** with `python3 tools/adr.py new "<title>"`: check the
   number it gives is 0086 (records 0087 and 0088 belong to another branch and
   are not in this tree: if the tool gives another number, stop and say so).
   Fill it: the alternatives (a connector in the repo, a file drop only, access
   for every agent), why a query is a disclosure, the reopen condition.
10. **Versioning:** banner v4.173 in every bannered prompt, one changelog entry
    that names what it replaces, `quality-audit.md` in lockstep, then
    `python3 tools/compose_prompts.py --write`.

The two agent definitions cannot be replaced by git or by a shell command in this
sandbox, only edited in place. If `compose_prompts.py --write` fails to write
them, do not work around it: say so in your report. With an empty list it has
nothing to write there.

## Rules of the task that bind you

- Tool neutral: no commercial product, vendor or service name anywhere, tests and
  examples included. The invented provider is called something like
  `example-intel`.
- No connector: the repo calls nothing. You write config, composition and rules,
  and no client code.
- No TLP field and no marking by field.

## Out of scope

- `site/`, `tools/vuln*.py`, the Detection rules, structured ranges and product
  summaries (another stream has just edited the same prompts: build on the text
  as it stands).
- Any change under `entries/`, `runs/`, `retros/`, `state/`.

## Commands that must pass

```
python3 tools/compose_prompts.py --check; python3 tools/compose_prompts.py --selftest
python3 tools/test_filled_profile.py; python3 tools/test_prompt_commands.py
python3 tools/test_check_run.py; python3 tools/test_publish_run.py; python3 tools/test_fork_sync.py
python3 tools/adr.py check
python3 tools/check_run.py --all # one warning about the duration of the audit run 2026-12-27T1406Z is main's own
```

## What you report

Write `work/matchable-data-2026-12-28/done.providers.md`: the files you changed,
each changed prompt text with old and new wording, the composed block and the
`tools:` line for the invented provider, the proof that an empty list changes no
byte, the last lines of each command, what an instance has to do, anything you
could not do or prove, and open questions. Add a short paragraph "For another
harness": what a generator that maps the agents' `tools:` line to another runtime
has to do with an `mcp__<server>__*` entry. Return at most 300 words.

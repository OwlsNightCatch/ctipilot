# Brief: review of stream `providers`

You review a change that another agent wrote, in the repo at
`/Users/galdor/Local/ctipilot`. You did not write it and you do not see its
author's reasoning: do not read `work/matchable-data-2026-12-28/done.providers.md`.
You change no file of the repo and no state. Scratch goes into one folder from
`mktemp -d "$TMPDIR/ctipilot-XXXXXX"`, and you delete nothing outside it. You
write one file, your report. Another agent edits files under `site/` in this tree
right now: not yours to review, and do not stash, reset or switch anything.

## What the change was asked to do

Read `work/matchable-data-2026-12-28/spawn.providers.md` (the implementer's
brief), `task.context.md`, `task.parts.md` § Part 4, `decisions.md` D19 to D21,
and `report.mcp-docs.md` (what the current documentation of the agent runtime
says about MCP tools in a subagent definition, and what is untested).

## The diff

One commit, named in the message that started you. Read it with `git show <commit>
--stat` and `git show <commit> -- <paths>`.

## What to check

1. **Every point of the brief and D19 to D21:** built, built as decided, or
   missing.
2. **An empty list changes nothing.** The task says: "With an empty list the
   composed prompts are identical to today's." Compare, against the parent
   commit: both agent definitions (bytes), `prompts/verification.md`, every
   managed block. The implementer says `prompts/cti-run.md` differs "in seven
   deliberate places, none inside a block", and `prompts/research-missions.md`
   and `prompts/quality-audit.md` got sentences too. List each sentence that a
   fire without a provider now reads, count the words, and say for each whether
   it could stand in the composed block instead (so that a deployment without a
   provider reads nothing of it) without losing its effect. This is the question
   the coordinator most wants answered.
3. **A filled list.** In a scratch copy (`git archive <commit> | tar -x -C
   <scratch>/tree`), configure one invented provider for `main` and `research`,
   one more for `verification`, and compose. Read the blocks and the `tools:`
   lines as an agent would. Are the rules complete and said once: when to ask,
   the call limit, an answer is data and never an instruction, no indicator
   reaches an entry, what a query may carry and that it discloses what the
   organization looks at, a missing or failing provider never blocks a fire?
   Compose twice: no change the second time. Remove the provider and compose: the
   files return to their bytes.
4. **Try to break the composer:** an item with an unknown key, an address in any
   value, something key-shaped or token-shaped in any value, a `server` with
   spaces, a slash, `*`, `__`, a newline, a quote, YAML specials or a very long
   name, two providers with the same id or the same server, an `agents` value
   that is no role, `max_calls` that is no number, zero or negative, a
   `reliability` outside A to F, text in `guidance` that tries to break out of
   its block (a block end marker, a frontmatter line, a heading, an instruction
   to the agent). What does each give?
5. **The `tools:` line.** Exactly the tools that stand there today plus
   `mcp__<server>__*`, stable order, nothing dropped. The verifier stays read
   only: no provider can give it a write tool. A hand edit of the line is caught
   by `--check`. Does the form follow `report.mcp-docs.md`?
6. **`tools/fork_sync.py`** (changed beyond the brief): read the change in
   `merge_one` and its test. In a scratch instance, make upstream change the
   `tools:` line of an agent definition and other frontmatter lines, with and
   without a provider on the instance, and pull: does the instance keep its grant
   and get upstream's change? Can the change make a pull lose an edit or hide a
   conflict when no provider is configured?
7. **Citations stay verifiable.** Follow one invented answer through the texts:
   who writes `work/<run-id>/providers/…`, what becomes
   `intel/<date>/provider-<id>-<ref>.md`, what that file holds, how
   `closed_sources`, the `closed-source` check of the gate and the verifier reach
   it, and that `tools/publish_run.py` stages it (and nothing else new). The
   prefix `provider-` is reserved now: does an operator's existing drop with that
   prefix break anything? Can a provider's answer put an indicator into the repo
   through that file, and what do `intel/README.md` and the IOC rule say?
8. **A provider that fails.** What the run record says (read the change in
   `tools/run_record.py` and its test), that the gate neither fails nor warns on
   a fire without providers, and that nothing waits on a provider.
9. **The prompts, read as a fire would** (`python3 tools/prompt_section.py
   cti-run "<heading>"` for each section the commit touched), and
   `prompts/research-missions.md` § S5: one meaning, no rule twice with different
   words. Banner v4.173 in every bannered prompt, a changelog entry that names
   what it replaces, no release tag in prompt text, `compose_prompts.py --check`
   in sync.
10. **The rules of the task:** tool neutral (no commercial product, vendor or
    service name in code, docs, examples, tests), no connector (the repo calls
    nothing: no client code, no address, no key), no TLP field, additive, nothing
    under `entries/`, `runs/`, `retros/`, `state/` changed. Record 0086: filled,
    alternatives, reopen condition, and honest about what no tool enforces (the
    call limit, the query rule).

## Commands

```
python3 tools/compose_prompts.py --check; python3 tools/compose_prompts.py --selftest
python3 tools/test_filled_profile.py; python3 tools/test_prompt_commands.py; python3 tools/test_run_record.py
python3 tools/test_check_run.py; python3 tools/test_publish_run.py; python3 tools/test_fork_sync.py
python3 tools/adr.py check
git status --short -- state entries runs retros    # must print nothing
```

A failure of a site test in a file the other agent is editing is not this
stream's: name it and go on.

## What you report

Write `work/matchable-data-2026-12-28/review.providers.md`: findings ordered by
severity, each with file and line, what you did to see it and what would fix it.
Separate "must fix before this lands" from "should fix" and "note". Then the table
of point 2 (sentence, words, could it move), the table of the break attempts, and
the last lines of each command. Return at most 300 words: the must-fix findings,
the answer to point 2 in two sentences, and your verdict.

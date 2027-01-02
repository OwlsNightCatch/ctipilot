# Memory cleanup 2027-01-02: brief for one group of notes

You work in the repository at your working directory, a git worktree of ctipilot. It is an interactive platform session, not a pipeline fire. Run no `git` command that changes anything, push nothing, and use no network.

## What this is

The notes under `.claude/memory/` were written by Claude Code sessions over eight months. The operator ordered (2027-01-02): put them into a structured format that Claude Code and OpenCode both use, remove everything legacy, and remove what is remembered elsewhere. The notes move to a new top-level folder `memory/`. You handle the files named in your task message. Other agents handle the other files at the same time.

## Your job, per old file

Take the file apart into its single statements (a rule, a fact, an order, a recipe). Give each one exactly one verdict:

- **elsewhere**: the same rule or fact stands in `AGENTS.md`, a file under `prompts/` (not `CHANGELOG.md`), `agents/`, `docs/` (an accepted record under `docs/adr/` counts), `config/`, a `README.md`, or a tool or test enforces it (name the check). You must cite `path:line` and the words there. A mention in `prompts/CHANGELOG.md` alone does not count: nobody reads it at work.
- **legacy**: it describes something that no longer exists or no longer matters: a tool, flag, file, field or feature that is gone, a transition that is finished, a one-off event, a count that has since changed, a workaround for a defect that is fixed. Say what shows it (for example: the file is gone, `python3 tools/x.py --help` has no such option, a later record reversed it).
- **keep**: it is still true, a session would act differently for knowing it, and it stands nowhere else. Check that every tool, option, file and field it names exists today (`ls`, `grep`, `--help`).

When you cannot tell, the verdict is keep. Never invent a reason and never add a claim the old file does not make. Keep technical content exact: commands, host names, numbers, dates.

## What you write

1. **New notes**, only for what is kept. One topic per file, under `memory/` or `memory/operator/`. Keep the old file name unless it carries a version tag or no longer fits. Several old files may become one note, and one old file may be dropped whole.
   - `memory/operator/`: an order or decision of this operator, or a fact about this deployment only (its account, its budget, its old entries, a permission it gave). These do not go to another organization's copy.
   - `memory/`: a lesson that holds for every deployment (sources, verification, composition, tooling, the site).
2. **Your report** `work/memory-cleanup-2027-01-02/triage-<your letter>.md`: per old file a table `statement (short) | verdict | evidence (path:line and the words, or what shows it is gone) | new place (the new note, or none)`. Then a list `old file -> new file(s) or dropped`. Then a list of what you were unsure about.

Do not delete or change any old file, and touch nothing outside `memory/` and your report.

## Format of a note

```markdown
---
name: <the file name without .md>
description: <when to open this note, at most 170 characters, never its content>
type: feedback | project | reference | user
area: pipeline | sources | operations | site
---

# <Title>

## Rules

- **<What to do, one sentence>.** Why: <the reason, with its date when the old note gives one>.

## Facts

Dated facts, measurements and recipes that a rule rests on. `###` headings are free here.

## Recorded elsewhere

- [0019](../docs/adr/0019-no-time-limits-structural-termination.md): the decision and its reasons.
```

- `type` as Claude Code defines it: `feedback` (how to work: a correction or a confirmed way), `project` (work, goals, constraints not derivable from the code), `reference` (where something is), `user` (who the operator is).
- A note under `memory/operator/` has no `area` and uses `## Order` (what was ordered or decided, with its date, in the operator's words where the old file kept them), `## How to apply`, and `## Recorded elsewhere`.
- Only these `##` headings exist: `Rules`, `Facts`, `Order`, `How to apply`, `Recorded elsewhere`. Leave out a section that would be empty.
- A decision and its reasons belong to `docs/adr/`. Where a record holds them, the note keeps only how to apply it and links the record. Where an operator's order has no record and is not in `AGENTS.md` or a prompt, keep it.
- Links are relative to the note: `../docs/...` from `memory/`, `../../docs/...` from `memory/operator/`.

## Wording

Short plain sentences. No em dash. No version tags such as `v4.26`: say what holds now. Absolute dates. Name a tool by what it does when the old note uses a Claude Code name: the read tool, the write tool, the edit tool, a shell call, the fetch tool, a web search, spawn a sub-agent, the sub-agent model. A path keeps its name. `.claude/memory/<x>.md` becomes `memory/<x>.md` or `memory/operator/<x>.md`. The rule files and the instruction file are `AGENTS.md` (not `CLAUDE.md`) and `agents/<role>.md` (the sources of the definitions).

## Your final message

Five lines at most: how many statements per verdict, which files you wrote, which old files are dropped whole, and anything the session must decide.

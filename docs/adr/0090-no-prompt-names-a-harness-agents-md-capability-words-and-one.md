# 0090. No prompt names a harness: AGENTS.md, capability words and one generated sheet per harness

- **Status:** accepted
- **Date:** 2027-01-02
- **Deciders:** operator (order of 2027-01-02: "Have OpenCode as an equal quality harness as Claude Code. The repo should be designed for both to run the CTI runs."), session local-runner (design)

## Context

Record 0087 let a fire run under two harnesses, Claude Code and OpenCode, and kept one text of every prompt. It did so by leaving the text in the words of one of them. The prompts, `CLAUDE.md` and the two agent definitions named Claude Code's tools and mechanisms, the definitions lived under `.claude/agents/`, and OpenCode got a copy of each definition and a hand-written sheet that translated the names. A count on 2027-01-02 over the prompts, `CLAUDE.md`, the definitions and the rules files found 129 mentions of a Claude Code tool (`WebFetch` 30, `WebSearch` 22, the file tools 48, `Bash` 15, the rest 14) and about 90 of its paths, hooks, variables and model names.

That made one harness the original and the other a translation. An agent under OpenCode read a rule in another harness's words and had to map it on every step, and a rule that is only true of one harness (a summarising fetch tool, a stop hook, a model line in the system prompt) stood in the text both read.

What each harness reads as the project's instruction file, tested with Claude Code 2.1.358 and OpenCode 2.6.7 and checked against the documentation:

- OpenCode reads `AGENTS.md`. Only where a directory has none does it read `CLAUDE.md`.
- Claude Code reads `CLAUDE.md`. It reads `AGENTS.md` by itself only where no `CLAUDE.md` exists (from 2.1.277 on). Its documentation recommends, for a repository that uses `AGENTS.md`, a `CLAUDE.md` whose line `@AGENTS.md` imports it. An import of a file inside the project needs no approval step.
- A sub-agent here starts without the instruction file in both harnesses, so what it needs stands in its definition.

## Decision

The repository is written for both harnesses, and neither is the original.

- **`AGENTS.md` is the one project instruction file.** `CLAUDE.md` is generated and small: the line `@AGENTS.md` and the sheet of its harness.
- **A prompt, `AGENTS.md` and an agent definition name no tool and no mechanism of a harness.** They use capability words: the read, write and edit tools, file and text search, a shell call, the fetch tool, the search tool, a spawn and a continuation of a sub-agent, the task list, the notify tool. The gate refuses a harness name in these files.
- **`config/harnesses.yaml` holds what differs,** one record per harness: the tool and its usage note per capability, the frontmatter of a sub-agent, the model behind each model role, and one text per topic (waiting, turns, start, compaction, results, identity, limits, models). A harness that lacks a capability or a topic is refused.
- **`tools/harness_files.py` generates from it** one sheet per harness with the same headings, and from the neutral definitions under `agents/` the copy each harness reads (`.claude/agents/`, `.opencode/agents/`). Nobody edits a generated file, and drift fails the gate.
- **A sheet reaches every agent of its harness:** under Claude Code through `CLAUDE.md` and, for a sub-agent, through its generated definition. Under OpenCode through `instructions` of `opencode.jsonc`.

What a cloud fire under Claude Code can do does not change: its generated definitions keep `tools:`, `model: sonnet` ([0018](0018-models-by-alias-at-high-effort.md)), `color` and `omitClaudeMd: true`, and every rule is still in the context of the agent it binds.

## Consequences

A rule is written once and is true in both harnesses, and what is true of one only stands in that harness's record. A third harness is a record in the config file and a generator branch, not a second reading of every prompt. OpenCode no longer reads a translation.

An agent reads one indirection more: a capability word in the prompt, the tool in its sheet. Nobody has measured what that costs a fire in quality. The first cloud fires on this version are the measurement, and the weekly audit compares them with the fires before.

`CLAUDE.md` and the definitions under `.claude/agents/` are generated now. A session that edits one by habit gets a failed check that names the source to edit.

Not done by this record, and still in one harness's words: the paths `.claude/memory/`, `.claude/hooks/`, `.claude/rules/` and `.claude/settings.json`, an intel provider under OpenCode, and usage figures under OpenCode.

## Alternatives rejected

- One harness chosen in the config, and the prompts composed for it: the checked-in prompts would fit one harness, and a repository that serves a cloud routine under one and a local runner under the other needs both from the same commit.
- `CLAUDE.md` as a full generated copy of `AGENTS.md`: it cannot fail where an import is not followed, but it doubles a file every session loads, and the import is the documented way.
- No `CLAUDE.md` at all: Claude Code then reads `AGENTS.md` by itself, but only from 2.1.277 on, the version of the cloud sessions is not ours to set, and the sheet of the harness would need another way in.
- Keep the definitions under `.claude/agents/` as the source and generate only OpenCode's copy (what 0087 did): it keeps one harness as the original.
- A placeholder in the prompt text that a composer fills per harness: the main agent reads `prompts/cti-run.md` as a file, so one file must serve both.

## Reopen when

When fires on this version lose quality against the fires before it in what the audit measures (entries with a factual error per audit, verifier iterations per fire, fetch failures recorded under `Coverage gaps`), and the loss traces to an agent that mapped a capability word wrongly. Or when a harness changes what it reads as its instruction file.

## Links

CHANGELOG v4.175 · `AGENTS.md`, `agents/`, `config/harnesses.yaml`, `tools/harness_files.py`, `tools/test_harness_files.py` · [0087](0087-a-fire-runs-on-the-operator-s-own-hardware-through-one.md), which this record amends: its rule "no `AGENTS.md` at the root" and its hand-written sheet for one harness no longer hold · [0018](0018-models-by-alias-at-high-effort.md) · [docs/local-runner.md](../local-runner.md)

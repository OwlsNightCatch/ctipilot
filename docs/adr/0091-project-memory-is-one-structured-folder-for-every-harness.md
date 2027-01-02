# 0091. Project memory is one structured folder for every harness

- **Status:** accepted
- **Date:** 2027-01-02
- **Deciders:** operator (order of 2027-01-02: "clean up the claude code memory into more structured format like ADR or similar that both agents can use. Remove everything legacy and clean up or remove the memory when these findings are remembered elsewhere."), session local-runner (design)

## Context

Record 0004 put the project memory into the repository, under `.claude/memory/`, in the form Claude Code's memory feature writes: one file per topic and a hand-kept index `MEMORY.md`. Record 0090 made the prompts and rules neutral to the harness and left this folder for later.

On 2027-01-02 the folder held 46 notes with 183 KB and an index of 7 KB. Three things were wrong with it:

- **One harness owned it.** Claude Code loaded the index into every main session through a link. OpenCode loaded nothing: its sheet told it to read and write the folder, and no rule made it open the index first. The folder stood under `.claude/`, where Claude Code asks for a permission rule per path, and the settings file carried 19 such rules for it.
- **It had no format a tool could check.** The front blocks came in two shapes (the type at the top in 38 notes, under `metadata` in 8, with keys of the harness in five), the index was edited by hand and drifted from the files, and which note goes to another organization's copy was decided by five file name patterns in the fork manifest.
- **It only grew.** Notes kept the order of an operator beside the record that holds the same decision, plans for things that are built since, and workarounds for defects that are fixed. Nothing removed a line.

## Decision

The project memory is one folder, `memory/`, with one format for every harness.

- **A note is one topic in one file** with a front block (`name`, `description`: when to open it, `type`, `area`) and a body of fixed sections: `Rules`, `Facts`, `Order`, `How to apply`, `Recorded elsewhere`.
- **The place says who it is for.** `memory/<name>.md` holds for every deployment. `memory/operator/<name>.md` is an order or a fact of this deployment and never goes to another organization's copy.
- **The index `memory/MEMORY.md` is generated** from the front blocks by `python3 tools/memory.py index` and never edited. `python3 tools/memory.py new` writes the frame of a note, and `python3 tools/memory.py check` runs in the gate: the format, links that resolve, an index that matches and fits what a harness loads, and no note left under `.claude/memory/`.
- **Both harnesses load the index at the start of a main session:** Claude Code through its memory link, which now points at `memory/`, OpenCode as an instruction file of `opencode.jsonc`. Sub-agents get it in neither.
- **A note keeps what stands nowhere else.** A decision and its reasons go to `docs/adr/`, a rule every session needs to `AGENTS.md`, a rule of one phase to its prompt. A line that is recorded elsewhere or no longer holds is removed.

The notes of 2027-01-02 were read statement by statement against the records, the documents, the prompts and the tools. The tables with the evidence for every statement that left stand in `work/memory-cleanup-2027-01-02/`.

The rest of record 0004 stays in force: memory is committed, and memory that does not reach the main branch did not happen.

## Consequences

A session under either harness starts with the same index and writes the same form. A note that breaks the form, a dead link and a stale index fail the gate. The fork manifest has two lines for memory in place of six. The 19 permission rules for `.claude/memory/` in `.claude/settings.json` match nothing any more. They are the operator's to remove.

A note that Claude Code's memory feature writes by itself arrives in that harness's own form, without `area`. The gate then fails until the session adds it and writes the index again. That is one more step for a fire that learned something.

Older records name notes as `.claude/memory/<name>.md` in their links. Accepted records are not rewritten, so such a link means `memory/<name>.md` or `memory/operator/<name>.md`, and where the note is gone, what it said is in the record itself or in the git history of that path.

An instance that pulls this change loses upstream's notes under `.claude/memory/` and gets them under `memory/`. A note it wrote or changed itself stays in the old place, and the check tells it to move the note.

## Alternatives rejected

- Keep `.claude/memory/` and only change the format: the folder would stay under one harness's directory, with its permission rules, and 0090 would stay unfinished for the one path every session writes.
- One numbered record per lesson, like `docs/adr/`: a record is never rewritten, and a lesson about a source or a tool changes as the source and the tool change. A topic file that is edited in place fits that, and the git history keeps what it said before.
- The fork class in the front block (`scope: instance`): the fork manifest decides by path everywhere else, and a folder shows at a glance what stays home.
- Lessons only in `AGENTS.md` and the prompts: every session would read all of them, needed or not. Record 0004 rejected that and it still holds.

## Reopen when

A harness the platform supports cannot load an index file at the start of a session, or the index passes what a harness loads (200 lines or 25 KB, which the check enforces) although notes were merged and pruned.

## Links

CHANGELOG 4.176 · `tools/memory.py`, `tools/test_memory.py` · `.claude/hooks/setup-memory.sh` · `config/harnesses.yaml` (§ Session start of both sheets) · `config/fork-manifest.yaml` · `work/memory-cleanup-2027-01-02/` · [0004](0004-memory-in-the-repository.md) · [0090](0090-no-prompt-names-a-harness-agents-md-capability-words-and-one.md)

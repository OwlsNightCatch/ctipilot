# Lane L4: prompt and rule health

Read `work/platform-review-2026-12-25/common.md` first. It carries the rules, working style and output contract that bind this lane. Your report file is `lanes/L4.md`.

**Goal.** Find rules in the prompts, agent definitions and memory that cost more than they save, so the commander can delete or merge them. Long lists of "never" rules make a model over-cautious and every line is re-read on every turn.

**Where to look.** The last 60 entries of `prompts/CHANGELOG.md` (headings `## X.Y`, read the `### Why` lines, not whole entries). Sizes and structure of `prompts/*.md`, `.claude/agents/*.md`, `CLAUDE.md` and `.claude/memory/` (`MEMORY.md` is the index). `tools/check_run.py` check names, to see which rules a tool already enforces.

**Questions.** Rules rewritten three or more times (an unstable design: name the rule, the versions, and what a stable design would be). Rules that contradict each other. Rules a tool already enforces mechanically, where the prose can shrink to one line. Memory notes whose reason no longer holds. Sections of `prompts/cti-run.md` and the agent definitions that could move behind a tool or a read-on-demand section. Give a concrete deletion or merge list with line ranges and the tokens each saves. Mark each proposal with its risk.

**Ruled out.** Do not edit anything. The hard invariants in common.md stay.

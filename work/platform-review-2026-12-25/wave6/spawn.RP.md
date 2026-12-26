# Lane RP: review of all prompts, agent definitions and session rules (read-only)

Read `work/platform-review-2026-12-25/wave6/common.md` first. You write only `wave6/RP.md` and scratch under `/tmp/RP/`. About 45 minutes.

Scope: every file under `prompts/`, `.claude/agents/`, `.claude/rules/`, `.claude/hooks/`, `.claude/memory/` (the index and whether each note is still true and used), `CLAUDE.md`, and the composed `ORG-PROFILE` blocks against `config/org-profile.yaml`.

Read each file in full, as the agent that must follow it. Find:
1. Instructions that are false today: a command, flag, file, check name, phase or heading that does not exist (test each quoted command with `--help`, and run `python3 tools/test_prompt_commands.py -v`).
2. Contradictions between two files or two places of one file, and rules stated twice with different words.
3. Instructions that are unsafe when a tool fails (the unattended fire must always reach its run record).
4. Whole files or sections nothing uses: is `prompts/cleanup-coordinator.md`, `prompts/research-missions.md`, `prompts/platform-review.md`, `prompts/verification.md`, `prompts/entry-template.md` read by a routine, a tool, a doc or a person, and is each up to date.
5. Stories of past fires, release tags and history that an agent does not need to act.
6. Words that a cold reader cannot follow, and long sentences that hide a rule.
7. Memory notes that contradict the prompts or name things that are gone.
8. What a world-class pipeline prompt would have that this lacks, at most five points, each with its cost in bytes.

For each finding: file and line, the text, why, and the replacement text ready to paste. Class them blocker (a fire can fail or publish something false), major, minor. Do not propose rewrites for taste. Say what you found sound. Return at most 15 lines, counts first.

---
name: compaction-window
description: Open before changing a compaction window in .claude/settings.json, or to measure a cloud fire's calls and cost from outside its container
type: project
area: operations
---

# Compaction window of the fires

## Rules

- **Revisit the window when a compacted fire's retrospective or verifier iterations show a lost decision, and note why here.** Why: a repeated finding, a re-applied declined fix or a re-done step is the sign that the summary drops what the fire needs (2026-12-04).

## Facts

### Per-model keys

- Claude Code's settings schema defines `modelSettings.<model>.autoCompactWindow` (tokens, at least 100000, or "auto"), keyed by the canonical model name. It replaces the top-level `autoCompactWindow` for that model (checked 2026-12-04).

### What compaction did, measured

- First compacted intel fire, 2026-12-05 03:55Z: the main agent compacted twice (peak 303K). It made 206 calls for 9.58 USD against 168 for 9.88 USD on 2026-12-04, 21% cheaper per call, with 37M cache reads against 58M. One-hour cache writes rose from 0.56M to 0.85M and output to 245K (summaries and re-reads). No decision was lost.
- The 2026-12-06 audit: 22 compactions, no finding repeated across five verifier iterations, all 1,433 truth-pass claims answered. It billed 112.13 USD against 175.13 USD for the audit of 2026-11-29.
- The cost that compaction carries is re-reads.

### Measure a fire's call sequence without its container

1. `get_trigger` on the intel routine gives `last_run.session_id`.
2. `list_events` with kinds `["result"]` gives the billed totals.
3. A sub-agent pages kinds `["assistant"]` and writes a per-call table, so that the raw events stay out of the reviewing context: merge events by `message.id`, skip events that carry `parent_tool_use_id`.

## Recorded elsewhere

- [settings.json](../.claude/settings.json): the top-level window and the per-model keys.
- [AGENTS.md](../AGENTS.md) § Operational guardrails: the window is 400K, compaction engages near 300K, re-read after a compaction.
- [operating.md](../docs/operating.md) § Limits to be aware of: why the window is set.
- [precompact.sh](../.claude/hooks/precompact.sh) and both agent definitions: what survives a compaction.
- [The context anatomy of one fire](../docs/measurements/2026-12-02-context-anatomy.md): method of reading a session's events.

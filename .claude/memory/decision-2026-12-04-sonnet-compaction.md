---
name: decision-2026-12-04-sonnet-compaction
description: "v4.66 (2026-12-04): the Sonnet intel main agent compacts near 400K like the Opus audit, how it was measured and what would make it go back"
type: project
---

# Sonnet compaction for the intel main agent (v4.66, 2026-12-04)

**Decision:** `.claude/settings.json` `modelSettings.claude-sonnet-5-5.autoCompactWindow: 400000`, alongside the Opus key from 2026-12-02.

**Evidence:** the 2026-12-04 03:55Z fire's call table (174 main-agent calls, extracted from the routine session `cse_01L6RbRTQJmLvA36Nv2XbrHw` with `list_events kinds ["assistant"]` by a sub-agent, so the raw events stayed out of the reviewing context). 75 calls ran at 400K to 568K and read 36M of the 62M cache tokens, all of them in the verifier loop and the close-out. A replay with a compaction at the first call at or above 367K (call 88) and a 90K restart reads 24M fewer tokens, about 2.40 USD before the summary and re-reads (roughly 0.50 USD). The 2026-11-29 Opus audit compacted once at 784K and finished cleanly. Smaller fires never reach the threshold (2026-12-03 main peaked at 315K, research agents at 340K, verifiers at 190K).

**Key confirmed (2026-12-04):** the installed Claude Code's settings schema defines `modelSettings.<model>.autoCompactWindow` (tokens, at least 100000, or "auto"), which replaces the top-level `autoCompactWindow` for that model, keyed by the canonical model name. A routine's first fire on it is still the proof that it engages.

**Safety net:** PreCompact hook (`.claude/hooks/precompact.sh`), CLAUDE.md's re-read rule for the main agent, a re-read rule in both sub-agent definitions (they start without CLAUDE.md), and the mechanical gate (a skipped confirmation pass FAILs `verification-confirmation`, a stale clock FAILs `run-clock`).

**Go back when:** a compacted fire's retro or verifier iterations show a lost decision (a repeated finding, a re-applied declined fix, a re-done step). Then remove the Sonnet key and note why here.

**How to measure a fire's call sequence without its container:** `get_trigger` on the intel routine gives `last_run.session_id`, `list_events` with kinds `["result"]` gives the billed totals, and a sub-agent paging kinds `["assistant"]` can write a per-call table (merge events by `message.id`, skip events carrying `parent_tool_use_id`).

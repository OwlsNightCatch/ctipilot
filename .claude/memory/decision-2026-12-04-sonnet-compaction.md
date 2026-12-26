---
name: decision-2026-12-04-sonnet-compaction
description: "v4.66 (2026-12-04): the Sonnet intel main agent compacts near 400K like the Opus audit, how it was measured and what would make it go back"
type: project
---

# Sonnet compaction for the intel main agent (v4.66, 2026-12-04)

**Decision:** `.claude/settings.json` `modelSettings.<model>.autoCompactWindow: 400000` for each Sonnet and Opus generation in use. A new generation needs its own key: check the newest run record's `model_id` against the keys.

**Evidence:** the 2026-12-04 03:55Z fire's call table (174 main-agent calls, extracted from the routine session `cse_01L6RbRTQJmLvA36Nv2XbrHw` with `list_events kinds ["assistant"]` by a sub-agent, so the raw events stayed out of the reviewing context). 75 calls ran at 400K to 568K and read 36M of the 62M cache tokens, all of them in the verifier loop and the close-out. A replay with a compaction at the first call at or above 367K (call 88) and a 90K restart reads 24M fewer tokens, about 2.40 USD before the summary and re-reads (roughly 0.50 USD). The 2026-11-29 Opus audit compacted once at 784K and finished cleanly. Smaller fires never reach the threshold (2026-12-03 main peaked at 315K, research agents at 340K, verifiers at 190K).

**Key confirmed (2026-12-04):** the installed Claude Code's settings schema defines `modelSettings.<model>.autoCompactWindow` (tokens, at least 100000, or "auto"), which replaces the top-level `autoCompactWindow` for that model, keyed by the canonical model name. A routine's first fire on it is still the proof that it engages.

**Safety net:** PreCompact hook (`.claude/hooks/precompact.sh`), CLAUDE.md's re-read rule for the main agent, a re-read rule in both sub-agent definitions (they start without CLAUDE.md), and the mechanical gate (a skipped confirmation pass FAILs `verification-confirmation`, a stale clock FAILs `run-clock`).

**Go back when:** a compacted fire's retro or verifier iterations show a lost decision (a repeated finding, a re-applied declined fix, a re-done step). Then remove the Sonnet key and note why here.

**How to measure a fire's call sequence without its container:** `get_trigger` on the intel routine gives `last_run.session_id`, `list_events` with kinds `["result"]` gives the billed totals, and a sub-agent paging kinds `["assistant"]` can write a per-call table (merge events by `message.id`, skip events carrying `parent_tool_use_id`).

**First compacted fire (2026-12-05 03:55Z, v4.66): keep the key.** It engaged in the main agent (2 compactions, peak 303K), S1 (2) and S2 (1). Main agent: 206 calls for 9.58 USD against 168 for 9.88 on 12-04, 21% cheaper per call, cache reads 37M against 58M, while the 1h cache writes rose to 0.85M (from 0.56M) and output to 245K (summaries and re-reads). No decision was lost: the verifier loop ran 4 iterations with no repeated finding and the retro was written before the late compaction. The costs it does carry: the main agent re-read cti-run.md 10 times (4.2M token-reads), S1 re-read its 58K-character slice after each compaction and once read its own transcript to rebuild its ledger. v4.67 gives research agents a progress file for that. The fire still billed 36.54 USD (34.58 on 12-04) because S1 made 195 calls (Zimbra's 60-row tracker), not because of compaction.

**Second check (2026-12-06 audit, v4.81): keep both keys.** 22 compactions (Opus main 4, Sonnet sub-agents 18), every compacted agent peaked between 297K and 304K, so the trigger sits near 300K, not the 367K first assumed. No lost decision: no finding repeated across the five verifier iterations, the five truth passes answered all 1,433 claims, G2 wrote its findings from its progress file and the body cache after compacting. The cost it carries is re-reads (G1 read its slice three times, truth pass TB its two largest entries twice). Audit billed 112.13 USD against 175.13 on 2026-11-29.

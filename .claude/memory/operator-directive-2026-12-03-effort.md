---
name: operator-directive-2026-12-03-effort
description: "Operator decision 2026-12-03: keep the research and verifier sub-agents at their current reasoning effort and do not lower effort to save tokens"
type: feedback
---

# Operator directive 2026-12-03: keep current reasoning effort

Asked whether to lower the research sub-agents' reasoning effort (thinking was about 16% of the 2026-12-03 03:56Z fire's 11.78 USD Sonnet bill, 191K of 380K output tokens), the operator chose **keep current effort**. Do not add an `effort:` key to `.claude/agents/*.md` or an `effort` argument to fire spawns to cut cost, and do not re-propose the lever in retros or audits unless the operator raises it. The cost anatomy and the levers measured and left are in `docs/measurements/2026-12-03-fire-cost-trend.md`.

The same day the operator chose to validate prompts v4.62 to v4.64 on the scheduled 2026-12-04 03:55Z fire rather than an extra validation fire.

# Lane L1: cost and telemetry

Read `work/platform-review-2026-12-25/common.md` first. It carries the rules, working style and output contract that bind this lane. Your report file is `lanes/L1.md`.

**Goal.** Find where a fire and an audit spend their tokens and which spend buys no quality. The commander decides from your report which cost fixes to ship.

**Where to look.** `python3 tools/retro.py digest --since 2026-11-27` (one cost line per fire). Each fire's committed `work/<run-id>/usage.json` for per-agent detail (calls, peak context, cache reads and writes, costliest context additions). `docs/measurements/` for earlier analyses (check their conclusions against the newest fires). The audit runs under `work/*-audit/`.

**Questions.** Cost per fire and per published entry, and the trend over the window. Split by main agent, research agents and verifier passes. Peak context and compactions. The heaviest reads. Which prompt text does every fire re-read (sizes of `prompts/cti-run.md`, the agent definitions, `CLAUDE.md`), and could a tool carry a rule instead? Where would a 30% cut come from and what would it cost in quality? Name the three largest avoidable costs with numbers.

**Ruled out.** Do not propose lowering the effort level or dropping the verifier loop.

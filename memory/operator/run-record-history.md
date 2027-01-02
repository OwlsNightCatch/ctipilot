---
name: run-record-history
description: Open before reading run records older than late August 2026 for durations, end times or the models of the sub-agents
type: reference
---

# What old run records do not say truly

## Facts

- Before 2026-07-09: records that show uniform Opus across pinned sub-agents are measurement artifacts of the old environment variable protocol for naming the model.
- Before 2026-08-24: `duration_seconds` and `completed` are a floor. They were stamped before the verifier loop, and the worst skew was 125 minutes. Since then the gate checks the run clock (`run-clock` in `tools/check_run.py`).

---
name: classifier-trips-on-spawns
description: Open when a sub-agent spawn dies with a safeguards or refusal message, or before starting a recovery spawn
type: feedback
area: operations
---

# Classifier trips on spawns

## Rules

- **Reframe the role of an agent if that helps, but never hide what the work is.** Why: reframing the role is legitimate, hiding the work is not.
- **Report a blocked spawn as a classifier trip with its retry count, never as "the mechanism failed".**
- **Before you start a recovery spawn, check that it can still advance the gate it exists to protect.**

## Facts

- This is about the content classifier on Claude models: a spawn ends at once with "safeguards flagged this message", a reaction to offensive security vocabulary and no fault in the structure. A decline can carry `stop_reason: refusal` with a category (`cyber`, `reasoning_extraction`, `general_harms`).

## Recorded elsewhere

- [prompts/cti-run.md](../prompts/cti-run.md), "A blocked spawn": the retry and reframing ladder, what is recorded, a failed spawn never counts as CLEAN, and no agent is asked to write out its reasoning.
- [prompts/cti-run.md](../prompts/cti-run.md), guard 2: a quiet stretch is normal, and only 60 minutes without a write and without a completion is a stall.

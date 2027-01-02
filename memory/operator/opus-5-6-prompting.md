---
name: opus-5-6-prompting
description: Open before adding prompt text meant for Opus 5.6, and when a quality audit on Opus 5.6 judges how much its agents read
type: project
---

# Prompt text for Opus 5.6

## Order

2026-12-25, with the move of the audit to Opus 5.6: no prompting text for Opus 5.6 was added. The operator wants only behaviour confirmed on 5.6 fixed.

## How to apply

- First thing to look for in a 5.6 audit: reading more than the task needs. The model guide's section "Keep research focused" has a snippet against it, which slightly lowered web research scores in testing.

## Recorded elsewhere

- [quality-audit.md](../../prompts/quality-audit.md): the baseline an audit runs when run records change `model_id`, and that it never changes effort.
- [0018](../../docs/adr/0018-models-by-alias-at-high-effort.md): model families, alias pins and effort.

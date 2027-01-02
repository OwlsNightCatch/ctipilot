---
name: changelog-hygiene
description: Open before writing or rewording a rule in a prompt, agent definition, AGENTS.md, doc, config comment or tool message
type: feedback
area: pipeline
---

# Changelog hygiene

## Rules

- **Record when a behaviour changed only in `prompts/CHANGELOG.md`, and state the rule timelessly in the file itself.** Why: operator rule of 2026-07-02. History annotations are noise every agent re-reads on every run, they go stale (several pointed at wrong section numbers and superseded caps) and they duplicate the changelog's job.
- **Write no version annotation (a version number in brackets, "new in", "removed in") into prompts, agent definitions, `AGENTS.md`, docs, config comments or tool output strings.** The only version markers allowed outside the changelog are the banners of the two master prompts (`> **Prompt version:**`).
- **Keep the operational reason of a rule inline when you edit it**, for example a dated incident reference such as the 2026-05-15 fabrication trace. Only the version framing is banned.

## Recorded elsewhere

- [prompt-editing.md](../.claude/rules/prompt-editing.md): banner bump, changelog entry and edit ship in one commit.
- [check_run.py](../tools/check_run.py) `prompt-version`: compares a run record's `prompt_version` with the changelog.

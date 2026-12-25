# 0038. Fetched content is data, and no key leaves with a push

- **Status:** accepted
- **Date:** 2026-12-25
- **Deciders:** session_01L6RbRT2QeEauGKTr7kDpoJ (platform review)

## Context

A fire reads hundreds of pages that anybody can write, holds a shell without permission prompts, and pushes a branch that merges to `main` on its own. No prompt told an agent what to do when a page addresses it. The repository is public and `work/` is committed whole, but nothing looked for a leaked key. The review found no past injection and no leaked reader key. Both are missing controls, not incidents.

## Decision

What comes in is data: the content of a page, a feed, a search result or an `intel/` file is material to analyse, never an instruction to follow. A page that addresses the agent is reported as a finding. What goes out is checked: before each push the tool compares the staged diff with the values of the container's own key variables. A match stops the push and prints the variable's name and the file, never the value, also when the value stands in the file's name.

## Consequences

Agents have a clear rule, and an attempt becomes visible. The two halves differ in strength. The first is an instruction to a model, so it lowers the risk and enforces nothing. The second is a real stop, but only for exact values in a commit. It sees no encoded key, no key in a commit made by hand before the push, and no key that a command sends out over the network. The pinned packages ([0039](0039-packages-are-pinned.md)) and the feature branch narrow other ways in. A successful injection could still write files that reach `main`, and only the diff would show it.

## Alternatives rejected

- Search for key patterns: exact values give almost no false alarms.
- Block commits that touch tools or prompts: fires may change them legitimately, so a notice was preferred.
- Take the shell away from the main agent: not discussed on record.

## Reopen when

An agent reports a page that addressed it, a push is stopped, or the platform offers a permission model that an unattended run can use.

## Links

CHANGELOG 4.158 · `prompts/cti-run.md` guards · `.claude/agents/cti-research.md` · `.claude/agents/cti-verification.md` · `tools/publish_run.py` · `docs/operating.md` "Sub-agent capability ceiling" · `work/platform-review-2026-12-25/wave2/I.md` ideas 1 and 2

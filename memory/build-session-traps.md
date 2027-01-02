---
name: build-session-traps
description: Open before an interactive build session that uses sub-agents, parallel branches, merges or browser tests
type: feedback
area: operations
---

# Traps of a build session

## Rules

- **Run the gates on the merged tree, not on each side.** Why: on 2026-12-27 three faults existed only after `main` was merged into the site branch: a field that one side removed from the schema while old records named it, and two timeouts.
- **Give every brief one scratch folder from `mktemp -d "$TMPDIR/ctipilot-XXXXXX"` and allow no delete outside it.** Why: every session on the machine shares `$TMPDIR`, and a sub-agent's `rm -rf` of a short name under it deleted the scratch folders of other sessions.
- **Have a sub-agent print the process id of a local server it starts, and give the operator the `kill` line. Never stop the server for the agent.** Why: in Claude Code the sandbox hides the process from the next command, so the sub-agent cannot stop it.
- **Run the browser parts of the site tests in the operator's Terminal panel.** Why: a green gate in the sandbox says nothing about them. With a browser installed, `site/test_build.py` takes minutes.
- **Before a merge that replaces `.claude/agents/*.md` or `.claude/rules/*.md`, bring those files to the bytes of `main` with the edit tool.** Then compare with `cmp`, commit, remove the leftovers that `cmp` proves identical, merge, and tell the operator. Why: in Claude Code's sandboxed shell such a merge fails ("unable to unlink old ... Operation not permitted") and leaves copies of the new files of `main` untracked. The sandbox protects paths that change how an agent behaves: the edit tool passes the permission check, a shell write does not.
- **After a union merge of a stylesheet, count the braces.** Why: git's union merge drops a shared closing brace when two lanes append to the end of the same `@media` block.
- **In the review of a cleanup, search every removed name in tools, site, prompts, hooks and workflows, and replay old and new run records through the gate.** Why: a removal wave fails by what it leaves behind.
- **Before `tools/adr.py new` or a banner bump in a session that runs beside another, read the other branch and agree who takes which numbers** (`git ls-tree --name-only <branch> docs/adr/` and the head of its `prompts/CHANGELOG.md`). Why: on 2026-12-31 two branches took the same record numbers and the same prompt version. `tools/adr.py check` fails on a gap, so the branch with the higher numbers is green only after the other one is on `main`: it lands second.

## Recorded elsewhere

- [site/README.md](../site/README.md): which browser checks to run after a change of the site, and that the gate skips the browser parts.
- [tools/check_run.py](../tools/check_run.py) (`_judged`): the era of a record comes from the day in the run id, never from `prompt_version`.

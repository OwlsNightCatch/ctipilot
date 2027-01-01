---
name: build-session-traps
description: Traps of an interactive build session with sub-agents on the operator's machine (sandbox, merges, browser tests, shared scratch), found on 2026-12-27
metadata:
  type: feedback
---

Found in the platform build of 2026-12-27 (commander with sub-agents in worktrees, on the operator's machine). Each cost time once.

- **A merge that replaces `.claude/agents/*.md` or `.claude/rules/*.md` fails in the sandboxed shell** ("unable to unlink old ... Operation not permitted") and leaves copies of main's new files untracked. Bring those files to main's bytes with the Edit tool first, compare with `cmp`, commit, remove the leftovers that `cmp` proves identical, then merge. Tell the operator.
  **Why:** the sandbox protects paths that can change an agent's behaviour. The Edit tool passes the permission check, a shell write does not.
- **Run the gates on the merged tree, not on each side.** Three faults existed only after the merge of `main` into the site branch: a field one side removed from the schema and old records named, and two timeouts.
- **`site/test_build.py` drives a real browser where one is installed** and then takes minutes. The gate (`check_run.py`) and `tools/test_filled_profile.py` set `SITE_TEST_NO_BROWSER=1`. Whoever changes the site runs the test without it and `node site/browser_check.js site/_site` on a fresh build. No workflow does.
  **How to apply:** a green gate in the sandbox says nothing about the browser parts. Run them in the operator's Terminal panel.
- **`$TMPDIR` is shared by every session on the machine.** A sub-agent's `rm -rf $TMPDIR/<short name>` deleted other sessions' scratch folders. Every brief orders one folder from `mktemp -d "$TMPDIR/ctipilot-XXXXXX"` and no delete outside it.
- **A sub-agent cannot stop a local server it started** (the sandbox hides the process from the next command). Have it print the process id, and give the operator the `kill` line. Never stop it for the agent.
- **Git's union merge drops a shared closing brace** when two lanes append to the end of the same `@media` block in a stylesheet. Count braces after every such merge.
- **A removal wave fails by what it leaves behind.** The cold review of a cleanup searches every removed name in tools, site, prompts, hooks and workflows, and replays old and new run records through the gate. The era of a record never comes from a field the fire types (`prompt_version`): take the day in the run id.
- **Two unpushed branches take the same record numbers and prompt version** (2026-12-31: both took 0083, 0084 and v4.171). Before `tools/adr.py new` or a banner bump in a session that runs beside another, read the other branch (`git ls-tree --name-only <branch> docs/adr/`, the head of its `prompts/CHANGELOG.md`) and agree who takes which numbers. `tools/adr.py check` fails on a gap, so the branch with the higher numbers is green only after the other one is on `main`: it lands second.

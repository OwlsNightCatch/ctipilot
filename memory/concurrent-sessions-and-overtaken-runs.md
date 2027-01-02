---
name: concurrent-sessions-and-overtaken-runs
description: Open when another session shares your working tree, when files seem to be gone, or when a later fire published while yours was running
type: feedback
area: operations
---

# Two sessions on one tree, and runs that were overtaken

## Rules

- **Commit destructive work the moment it is coherent.** Why: a commit is the only thing another session's `git checkout` cannot undo, and a staged deletion is not safe (2026-08-29).
- **Before you restore anything that looks like corruption, run `git status` and look for staged deletions.** Why: another session may be in the middle of a task.
- **Agree on who owns which paths with a session in the same tree.** Use the tool that lists running sessions and send that session a message.
- **When a later fire published while yours ran, find duplicates by reading its entries, not by an index.** Why: on 2026-08-22 two of eight duplicates had no CVE and no shared entity key. Look before you publish: the gate fails only on a shared CVE, or a shared primary source together with a shared name or title.
- **Before you append to an entry that another fire or an audit may have touched, re-read it on the main branch for a newer record.** A second correction of the same defect is no record at all.
- **When a dropped entry held an extra fact that asks for no action, add a correction-owed row to `state/coverage_backlog.md`.**
- **Check your changes to a tool against the main branch by reading, not only by merging.** Why: your fix may be a rediscovery of a better one that is already there.
- **When `python3 tools/merge_state.py resolve` says an entity was edited on both sides and one block was kept, check that entity.**

## Facts

### Seen 2026-08-29, two local sessions in one tree

A session saw the store drop from 1222 to 829 files in the middle of a build, took it for filesystem corruption and ran `git checkout HEAD -- entries/ entities/registry.yaml`. That discarded another session's staged deletion of 393 files and every unstaged edit under those paths.

Untracked conflict copies such as `site/build 2.py` or `styles 2.css` make a healthy tree look corrupted. They are noise, not signal.

### Seen 2026-08-22, three fires past one run

8 of its 16 entries stood down. An overtaking fire's window reaches back to the last published run, so it covers the slower run's whole window.

## Recorded elsewhere

- [cti-run.md](../prompts/cti-run.md): a later fire is caught at the publish step, and a duplicate is folded or kept as an update record.
- [AGENTS.md](../AGENTS.md): conflicts of the shared state files are merged by `tools/merge_state.py`, never whole file.
- [0035](../docs/adr/0035-work-is-due-by-elapsed-time.md): how a fire's window is computed.

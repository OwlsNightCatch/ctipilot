---
name: auto-publish-routine-fixes
description: Open when a routine in-repo fix is ready to commit, when you wonder whether to ask before pushing, or when a push gets no merge run
type: feedback
---

# Autonomous publishing of routine fixes

## Order

Routine in-repo fixes (`site/build.py`, tools, prompt edits with a version bump, docs) go end to end without pausing. Never stop at "ready to commit and push" to ask: the permissions are pre-authorized. The operator runs this repository in auto mode and treats the full chain as the finish line, so stopping mid-chain is pure friction.

## How to apply

- The chain: sync the main branch, stage named files, commit, sync again, push with retry, wait for the auto-merge, wait for the site deploy (`deploy-site.yml`), probe the live URL.
- Still pause for destructive operations (force-push, deleting a branch or a state file), shared-infrastructure changes (workflows, branch protection, `CNAME`) and editorial-policy changes without a clear request.
- `.claude/settings.json` sets `permissions.defaultMode: "bypassPermissions"`. Do not remove it.
- A push to `claude/**` can get no auto-merge run (seen 2026-12-02, when a push re-created a branch another run had just deleted). First poll `git merge-base --is-ancestor <commit> origin/main` for a few minutes, because most pushes do trigger the workflow. Only then dispatch it through REST: `gh api -X POST repos/OwlsNightCatch/ctipilot/actions/workflows/auto-merge-claude.yml/dispatches -f ref=main -f 'inputs[branch]=<branch>'`. `gh workflow run` uses GraphQL, which is blocked in Claude Code sessions.
- A dispatch for a branch that an earlier run already merged and deleted fails. That failure is harmless.

## Recorded elsewhere

- [AGENTS.md](../../AGENTS.md) § Branching and publishing: feature branch only, sync, push with retry, commit `memory/`, how a fire verifies its publish.
- [0003](../../docs/adr/0003-feature-branch-and-auto-merge.md): everything reaches the main branch through the auto-merge.

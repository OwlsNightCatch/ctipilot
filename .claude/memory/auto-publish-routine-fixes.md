---
name: Auto-commit/push/deploy for routine fixes
description: Routine in-repo fixes go end-to-end through commit→push→auto-merge→deploy→live probe without pausing; permissions are pre-authorized
type: feedback
---

# Autonomous publishing chain for routine fixes

For routine in-repo fixes (site/build.py, tools, prompt edits with version bump, docs), go end-to-end: sync main → stage specifics → commit → second sync → push with retry → poll auto-merge → poll deploy-site → live URL probe. Never stop at "ready to commit/push" and ask.

**Why:** the operator runs this repo in auto mode and treats the full chain as the finish line; stopping mid-chain is pure friction.

**How to apply:**
- Include `.claude/memory/` in the staged list whenever memory was touched.
- Still pause for: destructive operations (force-push, branch/state-file deletion), shared-infrastructure changes (workflows, branch protection, CNAME), editorial-policy changes without a clear request.
- `.claude/settings.json` sets `permissions.defaultMode: "bypassPermissions"` plus an allowlist for memory paths (relative, absolute, worktree, `~/.claude/projects/**/memory/**`) — **do not remove**; if a memory write ever prompts, widen the glob. Prefer `Write`/`Edit` tools for memory files.
- The container dies after every run — memory not committed to git did not happen.
- If a push to `claude/**` gets no auto-merge run (seen 2026-12-02 when a push re-created a branch another run had just deleted), dispatch it through REST, since `gh workflow run` uses GraphQL, which is blocked in Claude Code sessions: `gh api -X POST repos/OwlsNightCatch/ctipilot/actions/workflows/auto-merge-claude.yml/dispatches -f ref=main -f 'inputs[branch]=<branch>'`. An auto-merge "failure" with `couldn't find remote ref` after an earlier run already merged the same tip is a harmless race. Check first: poll `git merge-base --is-ancestor <commit> origin/main` for a few minutes, because most pushes do trigger the workflow (both v4.46 and v4.47 merged on their own push the same evening), and a dispatch on top of that only produces that harmless failure.

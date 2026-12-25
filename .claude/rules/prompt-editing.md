---
paths:
  - "prompts/**"
  - ".claude/agents/**"
---

# Editing the master prompts and agent definitions

Moved verbatim from the root `CLAUDE.md` (2026-08-27) — loads only when a session works with files under `prompts/` or `.claude/agents/`.

## Editing the master prompts — versioning rule (ALWAYS)

Any edit to a `prompts/*.md` (`CHANGELOG.md` excepted) or a `.claude/agents/*.md` MUST ship all three of: banner bump + `prompts/CHANGELOG.md` entry (`### Why` / `### What changed` / `### What stays`) + the edit itself, in the same commit. An edit that adds a rule names, in its CHANGELOG entry, the text it replaces, or says why nothing could go: every fire re-reads these files, and rules that only accumulate end up contradicting each other. An edit that creates or reverses a recorded decision ships its record under `docs/adr/` in the same commit, and the CHANGELOG entry names it. Both banner-versioned master prompts (`cti-run.md`, `quality-audit.md`) move in lockstep. **Exemption:** ORG-PROFILE block regeneration after a config-value change is not a prompt edit. `check_run.py` cross-checks the run record's `prompt_version` against the CHANGELOG head and FAILs on mismatch.

**In an instance** (`config/instance.yaml` exists) this rule does not apply: the banner, `prompts/CHANGELOG.md` and `docs/adr/` belong to upstream and arrive with `python3 tools/fork_sync.py pull`, so a local prompt edit changes none of them, and it stays small because every pull merges it again (`docs/private-deployment.md` § What never to edit).

### Intel-run ↔ audit — shared machinery lives in one place; the lens stays divergent (ALWAYS)

v3 ended the v2 copy-drift problem structurally, and v4 keeps the pattern with one dependent: `prompts/quality-audit.md` **builds on** `prompts/cti-run.md` (it instructs a runtime `Read` of the intel-run prompt and defines only the audit divergences — retrospective truth passes, coverage re-sweeps, systemic review, the fix classes, the report). Shared machinery (anti-crash guards, PD-1…13, composition discipline incl. § Updating an existing entry, state lifecycle, gate, verifier loop, publishing chain) is edited ONLY in `cti-run.md`. When an edit to `cti-run.md` changes a phase contract the audit references, re-read `quality-audit.md` in the same commit to confirm the reference still holds.

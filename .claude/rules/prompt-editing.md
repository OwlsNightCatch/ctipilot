---
paths:
  - "prompts/**"
  - "agents/**"
  - ".claude/agents/**"
  - "config/harnesses.yaml"
---

# Editing the master prompts and agent definitions

Loads only when a session works with files under `prompts/` or `agents/`, or with `config/harnesses.yaml`. A harness without path-scoped rules does not load it: read it before such an edit.

## Editing the master prompts — versioning rule (ALWAYS)

Any edit to a `prompts/*.md` (`CHANGELOG.md` excepted), an `agents/*.md` or a sheet text of `config/harnesses.yaml` MUST ship all three of: banner bump + `prompts/CHANGELOG.md` entry (`### Why` / `### What changed` / `### What stays`) + the edit itself, in the same commit. An edit that adds a rule names, in its CHANGELOG entry, the text it replaces, or says why nothing could go: every fire re-reads these files, and rules that only accumulate end up contradicting each other. An edit that creates or reverses a recorded decision ships its record under `docs/adr/` in the same commit, and the CHANGELOG entry names it. Both banner-versioned master prompts (`cti-run.md`, `quality-audit.md`) move in lockstep. **Exemption:** ORG-PROFILE block regeneration after a config-value change is not a prompt edit. `check_run.py` cross-checks the run record's `prompt_version` against the CHANGELOG head and FAILs on mismatch.

**No prompt names a harness** ([0090](../../docs/adr/0090-no-prompt-names-a-harness-agents-md-capability-words-and-one.md)). A prompt, `AGENTS.md` and a definition under `agents/` name a tool by its capability word (`capabilities` in `config/harnesses.yaml`) and a model by its role. What is true of one harness only goes into that harness's record in `config/harnesses.yaml`, and the other harness gets its own text for the same topic. `python3 tools/harness_files.py --names` lists every harness name, and the gate refuses one.

The definitions under `.claude/agents/` and `.opencode/agents/`, `CLAUDE.md` and `.opencode/instructions/harness.md` are generated: edit `agents/*.md`, `AGENTS.md` or `config/harnesses.yaml`, run `python3 tools/compose_prompts.py --write` and stage the generated files in the same commit.

**In an instance** (`config/instance.yaml` exists) the rule applies as it stands, with the instance's own numbers: nothing is merged with upstream ([0091](../../docs/adr/0091-an-instance-reads-upstream-and-builds-what-fits-nothing.md)), so the banner and `prompts/CHANGELOG.md` of the copy are its own, and an edit built for an upstream change names the upstream commit in its entry. Upstream's banner and changelog are never copied. A decision of the instance goes to `docs/decisions/`, never to `docs/adr/`.

### Intel-run ↔ audit — shared machinery lives in one place; the lens stays divergent (ALWAYS)

`prompts/quality-audit.md` **builds on** `prompts/cti-run.md` (it instructs a runtime read of the intel-run prompt and defines only the audit divergences — retrospective truth passes, coverage re-sweeps, systemic review, the fix classes, the report). Shared machinery (anti-crash guards, PD-1…13, composition discipline incl. § Updating an existing entry, state lifecycle, gate, verifier loop, publishing chain) is edited ONLY in `cti-run.md`. When an edit to `cti-run.md` changes a phase contract the audit references, re-read `quality-audit.md` in the same commit to confirm the reference still holds.

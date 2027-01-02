# 0087. A fire runs on the operator's own hardware through one launcher, under Claude Code or OpenCode

- **Status:** accepted, amended by 0090
- **Date:** 2026-12-31
- **Deciders:** operator (brief of 2026-12-28: "harness-neutral local runner"), session local_b3baec8d (design)

## Context

The platform ran in one place: a Claude Code routine on Anthropic's cloud, with hosted models. An organization that must keep inference on its own hardware could not run a fire. Two harnesses can drive a local model without a terminal: Claude Code against a local endpoint, and OpenCode. They differ in tool names, in the form of an agent definition, in what a sub-agent is told at start and in how they report a failed run. Probes against a mock inference server on 2026-12-31 (Claude Code 2.1.358, OpenCode 2.6.7) showed the differences that matter:

- OpenCode skips an agent file in Claude Code's form whole, with a warning in a log only.
- OpenCode gives `CLAUDE.md` to every sub-agent. The definitions here start without it (`omitClaudeMd: true`).
- With no provider configured, OpenCode falls back to a hosted model.
- Neither harness ends with a useful exit code. OpenCode exits 0 after a refused permission and after a failed sub-agent. `claude -p` stops waiting for background sub-agents after ten idle minutes and exits 0.
- Both must run with approvals off, because nobody answers a prompt.

## Decision

A fire on the operator's own hardware starts through one launcher, `tools/fire.sh <claude|opencode> <cti-run|quality-audit>`, from the same prompts, the same agent definitions and the same gate as the cloud routine.

1. **One text.** No prompt and no definition has a second variant. What a harness needs in another form is generated from the single source (`tools/harness_files.py` writes `.opencode/agents/*.md` and `opencode.jsonc`), and `compose_prompts.py --check` fails on drift. What only OpenCode must know stands in `.opencode/instructions/harness.md`, which only OpenCode loads. No `AGENTS.md` exists at the root: OpenCode would read it in place of `CLAUDE.md`.
2. **Deployment values are environment only.** The endpoint, the model ids and names, the context window, the spawn slots, the search backend and the stall window are variables of the launcher's environment. None is tracked. `model: sonnet` stays in the definitions ([0018](0018-models-by-alias-at-high-effort.md)): under Claude Code the launcher maps the alias to the local model, under OpenCode the session model applies.
3. **OpenCode may reach only the provider named `local`.** `opencode.jsonc` says so, and without the launcher's values a run stops with "No model is available" and sends nothing.
4. **The sub-agents keep their ceiling in both harnesses.** The `tools:` line of a definition is the one list per role. Under OpenCode the verifier has no tool that edits or writes, and research may write only under `work/`. The shell stays, as `Bash` does under Claude Code. Its deny rules for git commands that write stop a mistake and not an agent that works around them.
5. **The launcher refuses to start outside a container**, because approvals are off. The operator's image declares itself, or the launcher finds the usual marks. The documentation requires an egress allowlist around it.
6. **The launcher is the watchdog and the judge.** It ends a harness whose checkout shows no change for the stall window (75 minutes as shipped: the 60-minute rule of the fire plus a margin), by inactivity and never by total time. It judges a fire by what it left (a run record, a pushed branch), never by the exit code alone.
7. **The launcher names the model.** `CTIPILOT_HARNESS`, `CTIPILOT_MODEL_NAME` and `CTIPILOT_MODEL_ID` go into the run record whatever an agent types. The site shows a model that is not Claude by its name.
8. **Search is a tool of the repository.** The harness's own web search is off on a local run. `python3 tools/fetch_source.py search` asks the backend the environment names (SearXNG as shipped). It is the operator's own service, so it is exempt from the check that refuses private addresses for fetched pages. Without a backend the run record names the loss once (`web-search` in its coverage gaps).

## Consequences

An organization can run a fire without a hosted model and without the Claude GitHub App. The cloud routine sets none of the variables and reads nothing of the OpenCode layer or the launcher. What it runs anew is `tools/ci.py` and `tools/gitconf.py` in Phase 0 ([0088](0088-remotes-branches-and-the-publish-mode-are-deployment.md)), and the gate now also fails when an OpenCode copy differs from its definition.

The price: a second harness to keep in step. The OpenCode layer rests on behaviour of one version (the order of permission rules, the header of an agent file, an experimental plugin field), so the pin moves only with a new run of the proof. The plugin fails soft: without it a sub-agent reads `CLAUDE.md` too.

What this record does not claim. No fire has run on a real local model: every proof used a mock inference server, on macOS. Nothing here says that a local model composes entries the verifier passes. The quality audit on a local model is not tested. The launcher's refusal as root and its container check are tested with made-up marks, not in a real container.

## Alternatives rejected

- A second set of prompts for local models: two texts drift, and the gate and the audit would judge only one.
- An `AGENTS.md` for OpenCode: it replaces `CLAUDE.md` there, so the rules of every session would exist twice.
- Provider and model in the tracked `opencode.jsonc`: a deployment's address would stand in the platform, and a fork would inherit it.
- Trust the harness's exit code: both exit 0 on runs that did not finish.
- A time limit for a slow run: the operator's order of 2026-09-29 forbids one. Inactivity is the only signal.
- Leave the harness's web search on: against a local endpoint its answer is undefined, and an invented result would look like a real one.
- Run with approvals on: an unattended fire stops at the first prompt.

## Reopen when

A pinned harness changes the behaviour the proof rests on, a fire on real hardware shows a stall the watchdog does not see or ends one that was working, or the operator wants the audit on a local model.

## Links

CHANGELOG v4.174 · `tools/fire.sh`, `tools/fire.py`, `tools/harness_files.py`, `.opencode/`, `opencode.jsonc` · `tools/test_fire.py`, `tools/test_harness_files.py` · [local-runner.md](../local-runner.md) · [0088](0088-remotes-branches-and-the-publish-mode-are-deployment.md) (where a fire reads and pushes) · related [0018](0018-models-by-alias-at-high-effort.md), [0020](0020-extract-first-reading.md), [0038](0038-the-trust-boundary-of-a-fire.md), [0064](0064-incident-press-search-stays-on-one-news-engine.md)

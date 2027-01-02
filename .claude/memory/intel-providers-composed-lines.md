---
name: intel-providers-composed-lines
description: Traps of `intel_providers` (2026-12-31, docs/adr/0086): the composed `tools:` line, the fork merge, where a rule about providers may stand, how a fire's file is told from a drop
type: project
---

# Intel providers: what a later session gets wrong

The decision and its reasons: `docs/adr/0086-…`. This file keeps only how to apply it.

- **The `tools:` line of both agent definitions is composed, not edited.** `tools/compose_prompts.py --write` keeps the entries that are no MCP tool and appends `mcp__<server>__*` per provider. Every other `mcp__` entry is drift and leaves the line on the next `--write`. An MCP tool for a subagent that is no intel provider needs a change of that rule, never a hand edit.
- **The composer keeps no list of a definition's tools.** The line itself is the list. So a built-in tool added by hand passes `--check`, except `Write`, `Edit` or `NotebookEdit` on a definition whose `description` says read-only (the verifier): that stops `--check` and `--write` with exit 2. Do not delete the word "Read-only" from that description.
- **A sentence about providers never goes into the static text of a prompt.** With `intel_providers: []` the prompts must read word for word as without the feature, so every rule stands in `_render_providers` for the role that needs it (`main`, `research`, `verification`). The first build put static sentences into three prompts and the review sent all of them back.
- **A fire's file under `intel/` is known by `run:` in its front matter, never by its name.** A drop of an operator may start with `provider-`. `tools/publish_run.py` stages only files that name its own run. A test that writes such a file needs the front matter, not just the name.
- **Keep the `capabilities:` line plain: names and commas.** The composer refuses to join a grant to a line in another form (a block list, quotes, a comment). Nothing merges with upstream any more (record 0091): `tools/upstream_review.py` compares a definition without the grants of the copy's own providers, so an instance with a provider still sees it as unchanged.
- **Nothing was ever asked.** No provider exists here, so the grant, the call limit and the time limit per call are untested. `docs/private-deployment.md` § Connect an intel provider lists the four checks an instance runs first.

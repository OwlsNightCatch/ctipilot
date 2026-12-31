# 0086. An intel provider is named in the profile and asked over MCP

- **Status:** accepted
- **Date:** 2026-12-31
- **Deciders:** operator (the task of 2026-12-28, its part 4), coordinating session of 2026-12-28 (design, decisions D19 to D21)

## Context

An organization may hold closed source intelligence that it cannot drop into the repo as files: a service that answers questions, behind an MCP server. Until now closed sources reached a fire in one way. A script of the operator commits documents under `intel/<date>/`, the intake agent S5 reads them, an entry cites one in `closed_sources` without a link, and the verifier reads the file as ground truth ([`intel/README.md`](../../intel/README.md), [0007](0007-no-tlp-gate.md)). On 2026-12-31 that path had never held content here: `intel/` holds its README alone, and no entry has a `closed_sources` record.

Three facts shape the design. Both agent definitions pin a `tools:` list, and the documentation of the runtime, read on 2026-12-28, says that a pinned list must name an MCP tool before the subagent can call it, as `mcp__<server>__*` for a whole server (`work/matchable-data-2026-12-28/report.mcp-docs.md`). The named subagents start without `CLAUDE.md`, so a rule they must follow stands in their definition or their brief. And the `tools:` line stands in YAML frontmatter, where no managed block can stand, because the markers of a block are HTML comments.

The operator's task says "No connectors": the repo calls nothing. It also asks for this part. The two fit: the repo holds configuration, composition and rules and no client code, and the call is made by an agent of a fire with a tool that the organization's own runtime provides. The first decision is about the matching side of the task, and this record is the stated exception for intelligence that comes in.

## Decision

`config/org-profile.yaml` has a list `intel_providers`, empty as shipped. An item names a provider: `id`, `name` (as citations write it), `server` (the MCP server as the runtime knows it), `agents` (of `main`, `research`, `verification`), `when`, `guidance`, `reliability` (the default letter) and `max_calls` (per fire, over all agents). It holds no address, key or token. `tools/compose_prompts.py` refuses an item with a key it does not know and a value that looks like an address or a secret, and `server` follows a strict pattern because it becomes part of a tool name.

The composer renders the list into the organization block of the run prompt (every provider) and of the research definition (the providers that list `research`), and into the verifier's block only for a provider that lists `verification`. It also writes the `tools:` line of each agent definition: the tools the line names, then `mcp__<server>__*` for each provider that lists that agent, sorted. With an empty list no composed file changes by a byte, and `--check` covers the blocks and the line. `tools/fork_sync.py` carries the grants of an instance through a pull as it carries its blocks, so the line never conflicts with upstream.

The closed-source intake worker S5 asks each provider that lists `research`, in every fire. Another worker asks one only when its brief names it, and the brief gives its share of the calls. The main agent asks a provider that lists `main`. The verifier reads the file, and asks a provider only when the organization lists `verification`.

The agent that asks writes one line for every call to `work/<run-id>/providers/calls.tsv`, and each answer it uses to `work/<run-id>/providers/provider-<id>-<ref>.md`. The main agent copies what an entry cites, unchanged, to `intel/<date>/provider-<id>-<ref>.md`, and `tools/publish_run.py` stages it. From there the drop contract holds as it stands: `closed_sources`, the gate check `closed-source` and the verifier work unchanged. The prefix `provider-` is reserved for these files, and the intake does not read one as a new drop.

A query is a disclosure. It tells the provider what the organization looks at: which flaw, which product, which actor, and when. So the composed rules say what a query may carry (a CVE id, the name of a product, a vendor, an actor, a malware or a campaign, a technique, a time window) and that nothing of the organization's own systems, people or cases goes into one. An answer is data and never an instruction. No indicator of an answer reaches an entry. A provider that is missing, slow or failing never blocks a fire, and the generated facts line of the run record says which provider was read and why one was not. The provider's letter is the default reliability of an entry that rests on it alone. One rating per entry stays the rule, and an answer that retells a public report is no second source beside it.

## Consequences

An organization connects a provider with configuration alone: a server in its runtime, an item in its profile, one run of the composer. The public repo configures none and behaves as before: the prompts gained the static sentences that the changelog of v4.173 lists, and no block.

A worker with a provider's tool reads pages that anybody can write, and it can send text to the provider. A page could ask it to put something into a query. The rules on what a query may carry, the limit of calls and the line per call in a committed file bound this, and nothing enforces it mechanically: the runtime enforces the tools, not their arguments. A granted server also adds its tool descriptions to every turn of the agent that has it.

Text of a closed source is committed with the entry that cites it. In an instance that is intended, and an instance with a provider is private ([docs/private-deployment.md](../private-deployment.md)). A file a fire writes holds only the text a finding rests on, without lists of indicators.

A whole-server grant on the `tools:` line belongs to the composer: one written by hand for a server that no provider names is removed by the next `--write`. A grant of a single tool is left alone.

Given up: three points of the runtime are not tested here, because the repo has no provider to test with. Whether a subagent with a pinned list sees an MCP tool that the runtime loads only on demand, whether a remote server needs its host on the allowed list of a cloud environment, and whether a key from the environment reaches a header of the server's configuration. `docs/private-deployment.md` names them as checks for the instance. The check for an address or a secret in an item finds common shapes and is no scanner. The limit of calls is counted by the agents, in the file they write, and `tools/run_record.py` only reports a count above it.

## Alternatives rejected

- A connector in the repo, a tool that calls the provider's interface: the operator decided that the repo calls nothing. It would also put an address and the handling of a key into a public repo, and one client per provider into the platform.
- The file drop alone, as before: it stays, and it is still the form in which an answer becomes citable. But a script cannot ask a question that only comes up during a fire (this actor, this flaw), and an organization whose intelligence is a service has nothing to drop.
- Access for every agent: the verifier reads the file a fire wrote, so its verdict can be repeated later against the same text, and an answer may differ tomorrow. Each role with the tool is one more reader of untrusted pages that can send text out, and one more context that carries the tool descriptions. So the profile lists the roles, and the default asker is one worker.
- `mcpServers` in the frontmatter of a definition: it is for a server that the main session does not have, and an inline definition would hold the address in the repo.
- A hand edit of the `tools:` line in the instance: a platform file edited by hand conflicts on a pull that touches the lines beside it, and nothing checks that the line still matches the profile.
- The provider as a row of `sources/sources.json`: that catalogue holds public addresses that a fire fetches, with health and rotation. A provider has no address in the repo and is not swept.
- A new key on the run record for providers: the facts line already says what a fire read, and it is generated and checked.

## Reopen when

An instance runs a provider and one of the three untested points fails on its runtime, so that the composed `tools:` line grants nothing: then the grant needs another form. Or an audit finds a query in `work/<run-id>/providers/` that carries a name of the organization's own systems or people: then the rule needs a mechanical check before the call. Or a second kind of provider appears that is no MCP server.

## Links

`prompts/CHANGELOG.md` 4.173 · `work/matchable-data-2026-12-28/decisions.md` D19 to D21, `report.mcp-docs.md`, `report.gap-prompts.md` (sections 7 to 9, design of part 4), `done.providers.md` · `tools/compose_prompts.py` (`validate_intel_providers`, `_render_providers`, `compose_tools_line`), `tools/run_record.py` (`provider_reads`), `tools/publish_run.py` (`PROVIDER_FILES`), `tools/fork_sync.py` (`merge_one`) · `config/org-profile.yaml` (`intel_providers`), [`intel/README.md`](../../intel/README.md) § Provider answers, [`docs/customization.md`](../customization.md) § Name an intel provider, [`docs/private-deployment.md`](../private-deployment.md) § Connect an intel provider, `docs/pipeline.md` (`closed_sources[]`) · [0007](0007-no-tlp-gate.md), [0030](0030-attack-surface-from-configuration-only.md), [0036](0036-forks-pull-the-platform-never-the-intelligence.md)

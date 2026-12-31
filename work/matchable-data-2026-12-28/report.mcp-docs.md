# Report: MCP tools for subagents, from the Claude Code documentation

Read on 2026-12-28 by a documentation subagent from `code.claude.com/docs/en/`
(pages `sub-agents`, `mcp`, `permissions`, `settings-reference`, `errors`,
`routines`, `cloud-environments`, `headless`, `env-vars`). The subagent could not
write files, so the coordinator condensed its report here. Quotes are the
documentation's words.

## Subagent definitions (`sub-agents`)

- "Subagents inherit the built-in tools and MCP tools available in the main
  conversation, narrowed by two filters." With `tools:` omitted a subagent
  "inherits every tool available to subagents".
- A pinned `tools:` line takes a whole server as `mcp__<server>__*` and one tool as
  `mcp__<server>__<tool>`. The bare form `mcp__<server>` is documented for
  `disallowedTools` only, so use `mcp__<server>__*`.
- `mcpServers` in the frontmatter exists: it gives a subagent "access to MCP
  servers that aren't available in the main conversation", by the name of a
  configured server or an inline definition, and it adds to what the subagent
  inherits. An inline definition in a project agent file loads only in a trusted
  folder. Not needed when the main session has the server.

## A listed tool whose server is missing (`errors`, `sub-agents`)

- The launch is refused only "when nothing in the `tools` list resolves to a
  tool". An entry such as `mcp__example__*` with no such server matches nothing,
  and the subagent still starts while built-in entries resolve.
- The documentation is silent on a warning for a partly unresolved list.

## Project configuration (`mcp`, `settings-reference`)

- `.mcp.json` at the project root, top level key `mcpServers`. A remote entry
  needs `type` (`http`) and `url`, and accepts `headers`, `timeout`, `alwaysLoad`.
- `${VAR}` and `${VAR:-default}` expand in `command`, `args`, `env`, `url` and
  `headers`. Variables with well-known credential names (for example
  `ANTHROPIC_API_KEY`, cloud provider credentials) read as empty in `url` and
  `headers`: use a variable name of your own.
- An interactive session asks before it uses a project scoped server. `claude -p`,
  the Agent SDK and cloud sessions load them without asking.
  `enabledMcpjsonServers` in user settings approves named servers. The same key in
  the project's own settings is ignored in an untrusted folder.

## Unattended and cloud runs (`routines`, `cloud-environments`)

- A cloud routine includes the account's connectors by default, and a routine
  with one repository can "declare the server in a committed `.mcp.json`".
- Connector traffic needs no allowed domain. For a remote `.mcp.json` host under
  limited network access the documentation is silent (probably needs the domain).
- Keys: stored as secrets of the environment. Silent on whether a `${VAR}` header
  gets them.

## Names, permissions, limits (`permissions`, `mcp`, `env-vars`)

- Tool name: `mcp__<server>__<tool>`. Characters such as `.` or a space in the
  server name become `_`. A name over 128 characters is left out.
- MCP tools are deferred by default and found with tool search. Silent on whether
  a subagent with a pinned `tools:` line without `ToolSearch` sees a deferred
  tool. `alwaysLoad: true` on the server avoids the question.
- Allow rule: `mcp__<server>__*` or the full tool name. `mcp__*` alone is skipped
  as an allow rule.
- `MAX_MCP_OUTPUT_TOKENS` default 25000 (a larger answer is saved to a file).
  `MCP_TIMEOUT` 30 s for startup. A per-server `timeout` caps a call.

## What follows for this change

1. The repo ships no `.mcp.json` entry for a provider and no MCP entry in a
   `tools:` line. An instance declares its server in its own `.mcp.json` (or as a
   connector) and the composition adds `mcp__<server>__*` to the `tools:` line of
   the agents the provider lists.
2. A composed entry for a server that is not connected is safe: the subagent
   still starts.
3. Untested and to say so in the docs: deferred tools under a pinned list, the
   allowed domain for a remote server in a cloud environment, keys in headers.

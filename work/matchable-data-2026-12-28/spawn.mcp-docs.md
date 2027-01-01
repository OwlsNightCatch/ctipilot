# Brief: what the current Claude Code documentation says about MCP tools for subagents

## Goal

A repo runs a scheduled Claude Code routine (a cloud routine, and sometimes a local
session). Its main agent spawns two named subagents defined in
`.claude/agents/cti-research.md` and `.claude/agents/cti-verification.md`. Both pin
a `tools:` list in their frontmatter (for example `Read, WebFetch, WebSearch, Bash,
Write, Edit, Grep, Glob`) and set `omitClaudeMd: true`.

An organization that runs its own copy may have a closed source intelligence
provider behind an MCP server. The repo will get a config list of such providers
(an id and the name of the MCP server as the runtime knows it). The main agent and
the research subagent must be able to call the provider's tools. The public repo
configures no provider and must behave exactly as today.

Answer from the current official documentation, not from memory. Quote the
sentence and give the address of the page for each answer. Where the documentation
is silent, say so. Do not guess.

## Questions

1. **Subagent definitions.** How does a subagent get access to MCP tools? If
   `tools:` is pinned, must each MCP tool be listed, and in which form
   (`mcp__<server>__<tool>`)? Is a form for a whole server allowed
   (`mcp__<server>` or `mcp__<server>__*`)? What happens when `tools:` is omitted?
   Is there a `disallowedTools` key? Is there an `mcpServers` key in a subagent's
   frontmatter, what does it take (a name of a configured server, an inline
   definition), and does it add to or replace the tools list?
2. **A tool that is listed but whose server is not configured.** Does a subagent
   definition that lists `mcp__example__search` still load and run when no server
   `example` exists? This decides whether a composed `tools:` line is safe.
3. **Project MCP configuration.** `.mcp.json` at the project root: its shape,
   scopes (project, user, local), environment variable expansion for keys and
   addresses (`${VAR}` and defaults), and the approval a project scoped server
   needs. How `enabledMcpjsonServers` / `enableAllProjectMcpServers` in settings
   work.
4. **Unattended and cloud runs.** How MCP servers are made available to a
   scheduled cloud routine or Claude Code on the web (connectors, `.mcp.json` in
   the repo, network access), and to headless runs (`--mcp-config`,
   `--strict-mcp-config`). What an operator has to do so that a server works
   without an interactive approval.
5. **Tool names.** How the runtime builds the tool name from the server name
   (normalization of characters), and how an agent can find which tools a server
   offers (deferred tools, tool search).
6. **Permissions.** How permission rules name MCP tools (`mcp__server`,
   `mcp__server__tool`), so that a routine can allow a provider without prompts.
7. **Limits.** Anything on output size limits of MCP tools (`MAX_MCP_OUTPUT_TOKENS`)
   and timeouts (`MCP_TIMEOUT`, `MCP_TOOL_TIMEOUT`).

## What you return

Write the answers, with quotes and page addresses, to
`work/matchable-data-2026-12-28/report.mcp-docs.md` in the repo at
`/Users/galdor/Local/ctipilot` if you can write files. If you cannot, return the
full report as your answer. Either way end with a summary of at most 250 words:
the smallest way to give a pinned subagent access to a configured MCP server, and
what stays safe when no server is configured.

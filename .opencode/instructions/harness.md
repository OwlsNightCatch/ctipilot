# Harness: OpenCode

You run in OpenCode, not in Claude Code. The prompts, `CLAUDE.md` and the agent definitions name Claude Code's tools. This file says what each one is here. Where it and a prompt differ about a tool name or about waiting, this file wins. On everything else the prompt wins.

## Tool names

- `Agent` → `subagent`. `subagent_type: X` is `agent: "X"`, with a short `description` and the whole `prompt`. Only `cti-research` and `cti-verification` may be spawned. Never pass `model`.
- `Bash` → `shell`. `timeout` is in milliseconds: 120000 when you leave it out, 600000 at most. A command that runs longer is not stopped. It moves to the background and its output arrives later as a `<background-result kind="shell">` message.
- `Read` → `read`. One call returns about 50 KB. When the result ends with `[Output truncated. Continue reading with offset: N]`, call it again with that `offset` until the note is gone.
- `Write`, `Edit` → `write` (`path`, `content`) and `edit` (`path`, `oldString`, `newString`).
- `Glob`, `Grep` → `glob`, `grep`.
- `WebFetch` → `webfetch` (`url`). It returns the page itself as markdown. There is no summariser and no prompt, so the outbound-links template that the definitions require for `WebFetch` does not apply: the links are in the page. The fetch ladder is unchanged, `python3 tools/fetch_source.py` comes first.
- `WebSearch` → `python3 tools/fetch_source.py --run <run-id> search "<query>"` in `shell`, unless a `websearch` tool is in your tool list. Exit 4 means that no search backend is configured: record the loss under `coverage_gaps` and go on.
- `TodoWrite` → no such tool. Keep the plan in `work/<run-id>/todo.md` and change it with `edit`.
- `SendMessage` → call `subagent` again with the `sessionID` that the first call returned. That continues the same sub-agent. Without the id, make the one scoped spawn the prompt names.
- `PushNotification` → no such tool. Record what the prompt says for that case: `--failed <entry-id> "no PushNotification tool"`.

A tool result holds about 50 KB. `shell` cuts the middle out of a longer output and names a file that holds all of it: read that file, or ask for less.

## Sub-agents and waiting (main agent)

- A sub-agent always runs in the background here. "In the foreground" in a prompt means: put the `subagent` calls in one message, then wait.
- Wait exactly as the prompt says: `python3 tools/wait_agents.py <run-id> <name>…` in a `shell` call, and again while it exits 3. The call must carry `timeout: 600000`. Without it the command moves to the background after 120 seconds and your turn goes on without its answer.
- The result of `subagent` says that you may end your response and must not poll. Do not follow that here. A turn that ends while work is owed can end the fire.
- A `<background-result>` message arrives inside your turn, after the next tool result, and any tool call collects all that are pending. It is a notice and changes nothing: go on with the step you were at. The next `wait_agents.py` call sees the agent's `.ended_at` file.
- End a turn without a tool call only after the Output block of the last phase. Make at least one tool call between the end of the last sub-agent and that message: a result that arrives after your final text costs one more full turn.
- When the kick-off message names how many sub-agents may run at a time, spawn that many, wait for them, then spawn the next.

## What differs from Claude Code

- There is no stop hook and no "commit your work" message.
- Hooks do not run. The launcher installed the dependencies. There is no auto-memory link: read and write `.claude/memory/` directly.
- After a compaction only the summary is left of the conversation. Re-read the governing prompt section and your work files, as the prompt says.
- A sub-agent starts without `CLAUDE.md`, as under Claude Code. What it needs is in its definition and its brief.
- Nobody answers a question, and a refused tool call stays refused. Do the work another way inside the rules, or record what was lost.
- `opencode_worktree_remove` may stand in your tool list. Never call it: a fire removes no worktree.
- No intel provider is connected: your tool list holds no `mcp__<server>__` tool. Where a prompt names a provider, its rule for that case applies.

## Model identity

The `# Your Model` block of your system prompt names your model: `Name` is the friendly name, `Model ID` the id. It stands in for the line "You are powered by the model …" that the prompts and the definitions quote. The launcher also sets `CTIPILOT_MODEL_NAME` and `CTIPILOT_MODEL_ID` (for sub-agents `CTIPILOT_SUBAGENT_MODEL_NAME` and `CTIPILOT_SUBAGENT_MODEL_ID`), and `tools/run_record.py` writes those into the run record whatever you pass. Never write a model name from memory.

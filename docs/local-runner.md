# Local runner, another host, another CI

This page is for an operator who runs a fire on hardware of their own, keeps the repository on a git host that is not GitHub, or starts the pipeline steps from another scheduler. It says what to set, which command each job runs and what each command needs.

What this page does not claim:

- **No quality claim for a local model.** No fire has run on a local model. Nobody has measured what one finds, misses or gets wrong. The cloud routine on Claude Code is the only setup with a record of published runs.
- **The quality audit on a local model is not tested and not supported.**
- **Nothing is easier for a local run.** The prompts are the same, and so is the gate: `tools/check_run.py` must exit 0 and the verification loop runs, whatever harness and model do the work.

The decisions behind it: [0087](adr/0087-a-fire-runs-on-the-operator-s-own-hardware-through-one.md) for the local runner, [0090](adr/0090-no-prompt-names-a-harness-agents-md-capability-words-and-one.md) for the texts both harnesses read, [0088](adr/0088-remotes-branches-and-the-publish-mode-are-deployment.md) for the git settings and the pipeline commands. What is not proven stands in [one list](#not-proven) at the end.

## The launcher

One command starts a fire on any host: a timer, a CI job, a person in a container.

```sh
tools/fire.sh <claude|opencode> <cti-run|quality-audit> [--fresh] [--dry-run] [--env-file FILE]
```

`tools/fire.sh` needs git, bash and python3 (3.9 or newer). It checks that it runs in a container, installs `tools/requirements.txt` when a package is missing, and hands over to `tools/fire.py`. `python3 tools/fire.py --help` is the reference for every setting, the result lines and the exit codes.

The launcher reads its settings from the environment. A file of `KEY=value` lines can supply them (`--env-file`, or `CTIPILOT_ENV_FILE`). The environment wins over the file. Keep the file outside the repository: a tracked file is refused.

What it does, in order:

1. It checks every setting and prints the ones in force, with keys masked. A value that cannot be used ends it with exit 2 and the name of the variable.
2. It refuses to start outside a container, as root under Claude Code, and while another fire runs in the same state directory.
3. It makes the checkout fit: `python3 tools/ci.py config`, `prepare` and `sync`, as in [The checkout of a runner](#the-checkout-of-a-runner).
4. It checks the harness and its version. Another version than the tested one is a warning. OpenCode 1 stops the start.
5. It starts the harness with one message and no terminal. The message is the routine's start line, then only the facts that differ from the cloud routine: the harness, the number of sub-agents at a time, the search command, the publish mode. It holds no key, no address and no model name.
6. It watches the session, see [Slow inference](#slow-inference-and-how-every-run-still-ends).
7. It decides by the run record what the fire achieved, never by the exit code of the harness. In publish mode `merge` it then merges, see [Publish mode](#publish-mode-branch-or-merge).

**`--fresh`.** The launcher clones the main branch into its state directory and runs the fire there with the clone's own code, as a cloud fire does. The checkout it was started from is not touched. A timer uses `--fresh`. The clone is removed after a fire that published and kept after one that failed (the newest three).

**Without `--fresh`** the fire runs in the checkout the launcher stands in. A checkout with files that no commit holds is refused, because the fire would publish them as its own.

**`--dry-run`** does everything up to the start and prints the command, the variables it would set and the message. It starts nothing. It does prepare the checkout, so an in-place dry run leaves the checkout on a new, empty fire branch. With `--fresh` that is a clone, and it is removed.

**The launcher never commits and never pushes a fire's work.** When a session dies with files that no commit holds, they stay where they are, and the launcher says so.

**The state directory** (`CTIPILOT_STATE_DIR`, default `$XDG_STATE_HOME/ctipilot`, else `~/.local/state/ctipilot`) holds the output of each fire's harness, the harness's own state and transcripts, the fresh clones and the lock. It must lie outside the checkout. Key values are masked in the logs.

**Tested versions.** Claude Code 2.1.358 and OpenCode 2.6.7. OpenCode 2 is the npm package `@opencode/cli`. The package `opencode-ai` is OpenCode 1, which cannot read the agent files or the configuration and is refused.

### A first fire on real hardware

Inside the container, with the settings of your deployment. Run the dry run first and read what it prints: the command, every variable with keys masked, and the message.

```sh
export CTIPILOT_ENDPOINT=http://llm.internal:8080 CTIPILOT_MODEL_ID=<served id> CTIPILOT_CONTEXT_TOKENS=262144
export CTIPILOT_GIT_TOKEN=<token for fire branches> CTIPILOT_COMMIT_NAME="CTI Runner" CTIPILOT_COMMIT_EMAIL=cti-runner@example.org
export CTIPILOT_PUBLISH=merge CTIPILOT_MERGE_TOKEN=<token for the main branch> CTIPILOT_SEARCH_BACKEND=searxng CTIPILOT_SEARCH_URL=http://searx.internal:8888

tools/fire.sh claude cti-run --fresh --dry-run      # then: tools/fire.sh claude cti-run --fresh
tools/fire.sh opencode cti-run --fresh --dry-run    # then: tools/fire.sh opencode cti-run --fresh
```

With `CTIPILOT_PUBLISH=merge`, set `deployment.confirm: main` in `config/org-profile.yaml` before the first fire. `confirm` has no variable. A server that serves one request at a time also needs `CTIPILOT_SPAWN_SLOTS=1`.

## One repository for both harnesses

The prompts, `AGENTS.md` and the sub-agent definitions under `agents/` are written for both harnesses. They name no tool and no mechanism of either. A prompt says "the fetch tool", "a shell call" or "spawn the sub-agent `cti-research`", and a model by its role (`strong`, `fast`, the sub-agent model).

What differs stands in one file, `config/harnesses.yaml`, with one record per harness: the tool behind each capability word and how to call it, the frontmatter of a sub-agent, the model behind each role, and one text per topic (waiting for sub-agents, turns, session start, compaction, tool results, model identity, limits). Both records must hold every capability and every topic, so neither harness gets less.

`tools/harness_files.py` generates from it, and nobody edits these files by hand:

| File | What it is | Who reads it |
|---|---|---|
| `CLAUDE.md` | a note, the line `@AGENTS.md`, the Claude Code sheet | Claude Code, main agent |
| `.claude/agents/<role>.md` | `agents/<role>.md` with Claude Code's frontmatter, then the Claude Code sheet | Claude Code, sub-agent |
| `.opencode/instructions/harness.md` | the OpenCode sheet | OpenCode, every agent |
| `.opencode/agents/<role>.md` | `agents/<role>.md` with OpenCode's frontmatter and permissions | OpenCode, sub-agent |
| `opencode.jsonc` | the platform part of OpenCode's configuration | OpenCode |

How `AGENTS.md` reaches each harness: OpenCode reads it by itself. Claude Code reads `CLAUDE.md`, and only where none exists `AGENTS.md`, so the generated `CLAUDE.md` imports it. A sub-agent starts without `AGENTS.md` in both.

`python3 tools/compose_prompts.py --write` writes all of them, and `--check` fails when one differs. `python3 tools/harness_files.py --sheet claude-code` (or `opencode`) prints a sheet, and `--names` lists every harness name in a prompt, in `AGENTS.md` or in a definition. The gate refuses one.

**What is not equal yet.** An intel provider is connected under Claude Code only. Usage figures exist under Claude Code only. Hooks run under Claude Code only: under OpenCode the launcher installs the dependencies. Memory is equal: both harnesses load the index `memory/MEMORY.md` at the start (Claude Code through its memory link, OpenCode as an instruction file) and read and write the same notes. The platform review spawns general sub-agents, which the OpenCode layer does not allow. The paths `.claude/hooks/`, `.claude/rules/` and `.claude/settings.json` keep their names.

## Claude Code with a local endpoint

**Claude Code with a local endpoint needs environment variables only.** Set `CTIPILOT_ENDPOINT`, `CTIPILOT_MODEL_ID` and `CTIPILOT_CONTEXT_TOKENS`. The server must speak the Anthropic Messages protocol at `<endpoint>/v1/messages`. The launcher sets Claude Code's own variables from these. No file of the repository changes, and the agent definitions keep `model: sonnet` ([0018](adr/0018-models-by-alias-at-high-effort.md)): the launcher points that alias at `CTIPILOT_SUBAGENT_MODEL_ID`, which is the main model unless you set it.

| The launcher sets | To | When |
|---|---|---|
| `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS` | `0` | always. A headless run otherwise stops waiting for a background sub-agent after 10 minutes |
| `ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN` | the endpoint, and its key or `none` | with an endpoint |
| `ANTHROPIC_MODEL`, `ANTHROPIC_DEFAULT_OPUS_MODEL` | the main model id | with an endpoint |
| `ANTHROPIC_DEFAULT_SONNET_MODEL`, `ANTHROPIC_DEFAULT_HAIKU_MODEL` | the sub-agent model id | with an endpoint |
| `CLAUDE_CODE_MAX_CONTEXT_TOKENS` | `CTIPILOT_CONTEXT_TOKENS` | with an endpoint |
| `CLAUDE_CODE_AUTO_COMPACT_WINDOW` | `CTIPILOT_COMPACT_TOKENS`, else the context window | with an endpoint, from 100000 on |
| `CLAUDE_CODE_MAX_OUTPUT_TOKENS` | `CTIPILOT_OUTPUT_TOKENS` | when set |
| `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` | `1` | with an endpoint |
| `CLAUDE_CONFIG_DIR` | `<state directory>/claude` | with an endpoint. The transcripts land there, and `tools/session_usage.py` reads them |
| `API_TIMEOUT_MS`, `CLAUDE_STREAM_IDLE_TIMEOUT_MS`, `CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS`, `CLAUDE_CODE_MAX_RETRIES` | from the settings for slow inference | see [Slow inference](#slow-inference-and-how-every-run-still-ends) |
| `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` | `CTIPILOT_SPAWN_SLOTS` | when set |
| `CLAUDE_CODE_MAX_TOOL_USE_CONCURRENCY`, `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS` | `1` | `CTIPILOT_SERIAL=1` |
| `CLAUDE_CODE_EFFORT_LEVEL`, `MAX_THINKING_TOKENS` | `unset`, `0` | `CTIPILOT_SERVER_STRICT=1` |

The command is `claude -p "<message>" --dangerously-skip-permissions --output-format stream-json --verbose`. With an endpoint three flags join it: `--include-partial-messages`, `--disallowedTools WebSearch` and `--settings '{"skipWebFetchPreflight": true}'`.

With an endpoint the launcher also:

- takes `ANTHROPIC_API_KEY` and `CLAUDE_CODE_OAUTH_TOKEN` out of the session, so no Anthropic credential reaches another server,
- switches the harness's web search off, because that tool needs Anthropic's backend. The agents search with [the search command](#web-search-without-the-harness),
- switches off the check that `WebFetch` makes with Anthropic for each host before it reads a page.

A server that rejects fields it does not know needs `CTIPILOT_SERVER_STRICT=1`: Claude Code then sends no effort level and no thinking field.

**Without `CTIPILOT_ENDPOINT`** the launcher starts Claude Code against Anthropic with the login or the key of the machine. The message is then the routine's start line alone, no model variable is mapped, and no `harness` key is written, so the record reads like a cloud fire. One variable is still set, `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0`.

Claude Code refuses to run without approvals as root, so the launcher refuses root under `claude`. Start the container as another user.

## OpenCode

OpenCode 2 only (npm `@opencode/cli`, tested with 2.6.7). Set `CTIPILOT_ENDPOINT`, `CTIPILOT_MODEL_ID` and `CTIPILOT_CONTEXT_TOKENS`. The server must speak the OpenAI chat protocol at `<endpoint>/v1/chat/completions`. The launcher never starts OpenCode without an endpoint.

**The OpenCode layer is generated**, like the Claude Code layer ([above](#one-repository-for-both-harnesses)). Its files:

| File | What it is |
|---|---|
| `.opencode/agents/cti-research.md`, `cti-verification.md` | generated. The body of the definition under `agents/`, byte for byte, with OpenCode's frontmatter. The permissions come from the definition's `capabilities:` line |
| `opencode.jsonc` | generated. The instruction file, the main agent's permissions, the rule that only the provider `local` may be used, compaction. No provider, no model, no address, no key |
| `.opencode/instructions/harness.md` | generated. The OpenCode sheet: the tool behind each capability word of the prompts, and how this harness waits, ends a turn, starts and compacts |
| `.opencode/plugins/ctipilot.ts` | written by hand. It starts the sub-agents without `AGENTS.md` and adds the text of the PreCompact hook at a compaction |

`python3 tools/compose_prompts.py --write` regenerates the layer together with the composed prompts, and `python3 tools/harness_files.py --check` fails when a generated file differs from its source. The gate runs that check. OpenCode reads `AGENTS.md` and, where that exists, never `CLAUDE.md`. The prompts and `AGENTS.md` are read as they are.

The launcher passes the deployment's part at start, in `OPENCODE_CONFIG_CONTENT`: the provider `local` with the address, the model entries with their limits, and the timeouts. The key is passed by reference (`{env:CTIPILOT_ENDPOINT_KEY}`) and never by value. Every provider but `local` is refused by policy, in the tracked file and again by the launcher. Without that rule OpenCode falls back to a hosted model of its maker. A run of OpenCode in this repository without the launcher finds no model and stops.

The command is `opencode --standalone run --auto --model "local/<model id>" --format json "<message>"`. The launcher also sets `HOME` and the four `XDG_*_HOME` variables to folders in the state directory, so OpenCode's state does not live in the home of the user, and it switches off OpenCode's update and its fetch of the model list.

Before the start the launcher checks that the generated files match their sources and that `opencode --standalone debug agents` lists `cti-research` and `cti-verification`.

OpenCode's own web search stays off unless `CTIPILOT_OPENCODE_SEARCH_PROVIDER` names a provider whose key is in the environment. The agents otherwise search with [the search command](#web-search-without-the-harness). `CTIPILOT_REASONING_EFFORT` sends `reasoning_effort` with every request.

An intel provider of the profile is not connected under OpenCode. The entry `provider:<server>` that the composer writes on a `capabilities:` line gives no rule in the OpenCode copy, the generated configuration refuses an MCP server, and each agent writes the provider's `skipped` line as its prompt says for a tool list without it.

What differs for the agents, and the OpenCode sheet tells them: a sub-agent always runs in the background, there is no stop hook and no hook at all, a `read` returns about 50 KB a call, and there is no task list tool and no question tool. After an update of OpenCode, run one fire with `CTIPILOT_PLUGIN_TRACE=<file>`: the plugin then writes one line per call, and a sub-agent line with an empty `cut` means that sub-agents read `AGENTS.md` again.

## What a sub-agent can do in each harness

Approvals are off in both harnesses, so every command a model writes is executed. What limits a sub-agent is its tool list. The list has one source, the `capabilities:` line of the definition in `agents/`. `tools/harness_files.py` turns it into the `tools:` line that Claude Code enforces and into the permissions of the OpenCode copy.

| | Claude Code | OpenCode |
|---|---|---|
| `cti-verification` | `Read`, `Grep`, `Glob`, `WebFetch`, `WebSearch`, `Bash`. No `Write`, no `Edit` | `read`, `grep`, `glob`, `webfetch`, `shell`. No `write` and no `edit` tool at all |
| `cti-research` | the same plus `Write` and `Edit`. Only under `work/<run-id>/` by contract, not enforced | the same plus `write` and `edit`, held to paths under `work/` by the text of the path (a link under `work/` that points elsewhere is followed) |
| Main agent | the full toolset | `read`, `grep`, `glob`, `shell`, `write`, `edit`, `webfetch`, and `subagent` for the two roles only |
| Web search | off with an endpoint: the launcher disallows the tool | off unless the launcher configures a provider |
| A sub-agent spawns another | no | no |
| A sub-agent asks a question or loads a skill | no | no |
| A sub-agent starts with `AGENTS.md` | no | no, through the plugin |
| Git writes and publishing tools in a sub-agent's shell | not refused | the plain forms are refused: `git commit`, `git push`, `git add`, `git checkout` and the other git commands that write, also behind `-C` or `-c`, and `python3 tools/publish_run.py` and `python3 tools/ci.py` |
| **What the shell can still do** | **anything** | **anything** |

**`Bash` and `shell` can write any file and run any program, in both harnesses.** A verifier without a write tool can still redirect a command's output into an entry. Under OpenCode the refusals match the text of a command, so `sh -c 'git commit …'`, `/usr/bin/git commit`, `git  push` with two spaces, `python3 ./tools/publish_run.py`, `python3 -c` and a redirect into `entries/` all run. The path rule of `write` and `edit` matches text too: after `ln -s ../entries work/lnk` the research agent's `write` reached `entries/`. This was tested. The deny rules stop a mistake. They do not stop a sub-agent that follows an instruction from a page it read.

So in both harnesses only the environment bounds the shell: [the container](#the-container-and-the-egress-allowlist), its egress allowlist and the credentials you put into it. The table by role, with what each role does by contract, stands in [operating.md](operating.md#sub-agent-capability-ceiling).

Two edges of OpenCode's rules: a sub-agent is also refused a few git commands that only read (`git remote -v`, `git config --get`, `git stash list`), and a tool `opencode_worktree_remove` stands in the list of every agent that may edit. No rule takes it out, and the OpenCode sheet tells the agents never to call it.

## Slow inference and how every run still ends

**No clock ends a fire.** There is no limit on the total time, by decision ([0019](adr/0019-no-time-limits-structural-termination.md)). What ends a fire is a finite list of work, count bounds, and inactivity. An agent that keeps working without ever ending is not stopped by anything.

Three settings matter on slow hardware:

- `CTIPILOT_STALL_MINUTES` (default 60). A sub-agent that wrote nothing for this long counts as stalled, and the fire goes on without it. `tools/wait_agents.py` reads the same variable. The launcher ends the whole session after this plus 15 minutes without a sign of life. Set it above the longest single answer you expect from the model.
- `CTIPILOT_REQUEST_TIMEOUT_SECONDS` (default 1800 with an endpoint). How long one request to the server may stay silent, before its first byte and between two. `0` means no limit.
- `CTIPILOT_SPAWN_SLOTS`. How many sub-agents run at a time. **Set 1 for a server that serves one request at a time.** The message then tells the main agent to spawn one sub-agent, wait for it and spawn the next. Without it the sub-agents of one phase queue at the server, write nothing while they wait and are called stalled.
- `CTIPILOT_SERIAL=1` is the strict form under Claude Code: one model request at a time. A spawn blocks until its sub-agent has returned, and the tool calls of one message run one after the other. OpenCode has no such switch. Its sub-agents always run in the background, so there the sentence in the message and the server's own queue do the work.

A sign of life is a changed file under `work/`, `runs/`, `entries/`, `retros/` or `state/`, a changed transcript of the harness, or a line of its output. With an endpoint Claude Code prints every streamed token, so a slow answer counts as life. A stalled session gets SIGTERM and, 30 seconds later, SIGKILL for the harness and its process group. The launcher then exits 4, unless the run record had already reached the remote. The next fire takes its window from the last record on the main branch, so nothing is skipped.

A timer that starts a fire while one still runs is normal with slow inference. The second start is refused with exit 2, and the fire after it catches the window up.

What ends a run in each case. The defaults of the two harnesses in the second column are from their documentation and were not measured:

| Bound | Where it lives | What slow inference does to it | What the launcher sets | What remains |
|---|---|---|---|---|
| A sub-agent without a write for 60 minutes has stalled | the prompts, `tools/wait_agents.py` | a healthy sub-agent in one long turn, or queued behind others, looks stalled. The fire goes on without its findings | `CTIPILOT_STALL_MINUTES`, and `CTIPILOT_SPAWN_SLOTS=1` removes the queue | the choice of the number is yours |
| Claude Code ends a sub-agent without a stream event for 10 minutes | the harness | a queued request is silent for longer | `CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS`, to the stall rule | set as documented, not run |
| `claude -p` waits 10 minutes for background work | the harness | background sub-agents are dropped at the end of the main turn | `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0`, always | a hung background sub-agent is ended by the launcher's watchdog only |
| The wait for the first byte of an answer | the harness: 10 minutes in Claude Code, 5 in OpenCode | reading a large context takes longer. The request is cut and starts again from zero | `CTIPILOT_REQUEST_TIMEOUT_SECONDS`: `API_TIMEOUT_MS`, or `headerTimeout` | a server that never answers is ended by the watchdog |
| Silence inside a stream | the harness: 5 minutes in Claude Code on another address, 15 in OpenCode | hidden thinking cuts the stream | the same timeout: `CLAUDE_STREAM_IDLE_TIMEOUT_MS`, or `chunkTimeout`. Above 30 minutes Claude Code's stream watchdogs are switched off, because they cannot be set higher | set as documented, not run |
| Retries of a failed request | Claude Code, 10 | each retry repeats a slow request | `CTIPILOT_REQUEST_RETRIES` | 10 retries of 30 minutes are 5 hours. Finite |
| One shell command, 10 minutes | the prompts' `timeout: 600000` | nothing by the speed of the model. The gate and the site build are CPU work: on a machine that also serves the model they can pass the limit | nothing | a model that forgets the `timeout` gets 2 minutes |
| The poll for the publication, 9 minutes, two calls | `tools/publish_run.py live` | nothing. In publish mode `merge` the call in the session looks once and does not wait | the launcher runs `live` after its merge | with `confirm: site` and nobody building the site it waits out both calls |
| 8 verifier passes, one continuation per research domain, one retry per fetch | the prompts | each pass takes longer. The count is the same | nothing | a fire of many hours meets the next start of the timer, which is refused |
| No sign of life for 75 minutes | the launcher | one answer of the main agent that takes longer. Under Claude Code the streamed tokens count as life, under OpenCode only what it prints | `CTIPILOT_STALL_MINUTES` plus 15 | under OpenCode one long answer can be called stalled: raise the variable |
| Total time | nowhere, by decision | an agent that loops with activity never ends | nothing | no bound exists |

**The context window.** The main agent holds about 130,000 tokens before its first step: about 81,000 at its start and 45,000 to 50,000 for the prompt. `CTIPILOT_CONTEXT_TOKENS` tells the harness the window of the served model. A model with a window of 262,144 tokens has about half of it left and compacts early and several times in one fire. After each compaction the prompt text is gone and the agent reads its sections again. A model with a window near 131,072 tokens cannot hold the start and the prompt, so it cannot run the main agent. Where between the two the limit lies is not known: these numbers are counts of text, and none was measured with a real model. The sub-agents start smaller. `CTIPILOT_COMPACT_TOKENS` moves the point of compaction for Claude Code, `compaction.buffer` in `opencode.jsonc` for OpenCode.

## The container and the egress allowlist

**Approvals are off in both harnesses: every command the model writes is executed.** So the launcher starts only in a container. It finds one by `/.dockerenv`, `/run/.containerenv`, a container name in `/proc/1/cgroup` or a non-empty variable `container`. A throw-away VM or a CI sandbox that is one says so with `CTIPILOT_CONTAINER=1` in its own environment. A settings file cannot say it. Outside a container the launcher exits 2 before it installs or writes anything.

**The container is half of the boundary. The other half is the network, and it is required: put an egress allowlist around the container.** The launcher cannot check that one exists. A fire reads pages that anybody can write, and a page can try to steer the agent. The prompts treat fetched text as data. The allowlist limits what a steered agent could reach.

What must be on the list:

| Destination | Why |
|---|---|
| The inference endpoint | every model request |
| The git remote | the fire reads the main branch and pushes its branch |
| The search backend | [the search command](#web-search-without-the-harness) |
| The hosts a fire reads | the sources of `sources/sources.json`, the public sources of the vulnerability stream, the reader of the fetch ladder if you give it a key (`JINA_API_KEYS`), and every page a lead points to |
| Anthropic's API | only when Claude Code runs without `CTIPILOT_ENDPOINT` |
| The package index | only for the first install. `CTIPILOT_SKIP_INSTALL=1` with an image that brings the packages needs none |

**What an allowlist can and cannot narrow.** The first three rows are a few fixed addresses. The fourth is not: a fire follows a news item to the vendor's advisory, wherever that is, so for page reads the list is the open web. You have two honest choices:

- **Open web for page reads, everything else closed.** Allow outbound http and https to public addresses, and close every private range, the cloud metadata address and every other port, except the endpoint, the git remote and the search backend by name. This protects your network from a steered agent. It does not stop the agent from sending what is in the container to a public website.
- **A list of named hosts.** Allow the hosts of the sources and what you add. This narrows where data can go. It also makes a fire worse: a read of a host outside the list fails, the agent goes on without the page, and the finding that needed it is dropped or held back. Nobody has measured how much a fire loses this way.

Either way, keep the damage small from the other side: give the container only the credentials of this deployment (the git token, the endpoint key, the search key), mount no home directory and no SSH agent, and with publish mode `branch` give the fire a token that cannot push the main branch ([Minimum rights per job](#minimum-rights-per-job)).

A shell command that the harness started can outlive a killed harness. The container ends with the launcher, and that ends those too. Run one fire per container.

An example with podman and a systemd timer. It is text only: nobody has run it. `ctipilot-egress` is a network of yours that carries the allowlist. The image holds git, bash, python3, the harness at the tested version and a clone of the repository at `/repo` whose remote carries no token. `/etc/ctipilot/fire.env` has mode 600 and holds the `CTIPILOT_*` values.

```sh
podman run --rm --network ctipilot-egress --user 1000:1000 \
  --env-file /etc/ctipilot/fire.env --env CTIPILOT_FRESH=1 \
  --env CTIPILOT_STATE_DIR=/state --volume ctipilot-state:/state \
  ctipilot-runner:latest /repo/tools/fire.sh opencode cti-run
```

```ini
# /etc/systemd/system/ctipilot-fire.service
[Unit]
Description=ctipilot intel fire on local hardware
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
TimeoutStartSec=infinity
ExecStart=/usr/bin/podman run --rm --name ctipilot-fire --network ctipilot-egress --user 1000:1000 \
  --env-file /etc/ctipilot/fire.env --env CTIPILOT_FRESH=1 \
  --env CTIPILOT_STATE_DIR=/state --volume ctipilot-state:/state \
  ctipilot-runner:latest /repo/tools/fire.sh opencode cti-run

# /etc/systemd/system/ctipilot-fire.timer
[Unit]
Description=ctipilot intel fire, four times a day

[Timer]
OnCalendar=*-*-* 00/6:17:00
Persistent=true

[Install]
WantedBy=timers.target
```

`TimeoutStartSec=infinity` because no clock ends a fire. systemd does not start the service a second time while a fire runs.

## Model names on the run record and the site

A local model that is asked for its name may say anything, also "Claude". So on a local run the record takes the model from the launcher and never from an agent.

| Variable | Goes into |
|---|---|
| `CTIPILOT_HARNESS` | `harness` of the run record (`claude-code` or `opencode`). The value is not checked, so a new harness never stops a fire |
| `CTIPILOT_MODEL_NAME`, `CTIPILOT_MODEL_ID` | `model` and `model_id` of the main agent |
| `CTIPILOT_SUBAGENT_MODEL_NAME`, `CTIPILOT_SUBAGENT_MODEL_ID` | `model` and `model_id` of every sub-agent and verifier pass. Without them the main agent's pair is used |

Rules of `tools/run_record.py`:

- The cloud routine sets none of these. Its records carry no `harness` key, and the model is what the agent read from its own system prompt, as before.
- With the variables set, they win over whatever an agent typed. An id without a name is used as the name. A name without an id gives `model_id: unknown`: the id is never filled from what an agent said.
- When an agent typed another model, the tool prints one line that names both, and the record keeps the launcher's value. The agent's own words stay in its files under `work/<run-id>/`.

**The record trusts the launcher, so the launcher has to name the model that really ran.** `tools/fire.py` sets these variables from the same values it gives the harness: the sub-agent label is the id that the `sonnet` alias, or OpenCode's agent entry, points to. It sets them with an endpoint only.

On the site:

- An id of the form `claude-<family>-<n>`, also behind a provider name, is shown as the Claude model it names.
- Any other id is another model, and the model keeps its own name. On a record with `harness` every id counts. Without `harness` the id needs a digit.
- A name that contains "Claude" beside another model's id is not believed. The id is shown.
- The page of a local run reads "The main agent ran on Qwen3 Coder 30B in OpenCode." A record without `harness` has the sentence without the last two words.

**Cost.** A local model has no price. Its calls and tokens are counted as far as the inference server reports them, the cost is unknown and never zero, and `/ops/` shows the run as "Not priced" and leaves it out of the median. OpenCode writes no transcripts that `tools/session_usage.py` reads, so under `CTIPILOT_HARNESS=opencode` there is nothing to measure.

## Web search without the harness

The web search of Claude Code runs on Anthropic's side. A harness on a local inference server has none. One command stands in for it and asks a search backend that you run:

```sh
python3 tools/fetch_source.py --run <run-id> search "<query>" --count 10 --days 7 --lang de
```

| Option | Meaning |
|---|---|
| `--count N` | results to print, 10 by default. One result page is read, so there may be fewer |
| `--days D` | ask for the last D days, rounded up to a day, a week, a month or a year. Only engines with a time filter apply it, and the output says so |
| `--lang CODE` | language of the results. Left out, the instance's own default applies |
| `--json` | the structured form |
| `--run <run-id>` | a global option, before `search`. It marks a result whose story a published entry of the window already carries. Never needed |

The backend comes from the environment and never from an argument: a text an agent read must not be able to send its queries elsewhere.

| Variable | Meaning |
|---|---|
| `CTIPILOT_SEARCH_BACKEND` | `searxng`. Empty or `none`: no backend |
| `CTIPILOT_SEARCH_URL` | the address of the instance, `http(s)://host[:port][/path]`. A private address is allowed here, because you named it. A user, a password, a query or a fragment in it is refused |
| `CTIPILOT_SEARCH_KEY` | optional, for a proxy in front of the instance. Sent as `Authorization: Bearer <key>`, or as it stands when it names its scheme (`Basic …`). SearXNG itself has no key |

| Exit | Meaning |
|---|---|
| 0 | the backend answered, also when it found nothing |
| 1 | the configured backend failed. One line on stderr |
| 2 | wrong arguments |
| 4 | no usable backend: none is set, or a setting does not read. The line names the variable and never its value |

What to know:

- **Results are leads, never a source.** The agent reads a result with `extract` and cites that page. Reading goes through the fetch tool's own checks as always.
- **No secret in the output.** Neither the key nor the host name of the instance is printed, errors included, because an agent's return and the run record are published. No redirect is followed, because it would carry the key to another address.
- **Dead engines are a failure.** No result while engines did not answer is exit 1 and not an empty result. With results, the silent engines are named in one line.
- **Three tries.** The socket timeout is 20 seconds. A call is tried three times when nothing answers or the backend says 429 or 5xx. Another 4xx is not tried again.

**What the SearXNG instance needs:**

- `json` in `search.formats` of its `settings.yml`. Only `html` is on by default, and the instance answers 403 without it.
- Its limiter off (`server.limiter`, off by default), or the runner's address in `pass_ip` of `limiter.toml`. With the limiter on, an address gets four such calls an hour.
- Where the container reaches the network through a proxy, name the instance in `NO_PROXY`. A private certificate authority goes in through `SSL_CERT_FILE`.
- Queries reach whatever engines the instance has switched on. Choose them with that in mind.

**Without a backend.** On exit 4 or 1 the agent goes on without search and works its slice, the structured recipes and `news-search`. It leaves one coverage gap for the whole sweep, and the run record then says so once, in the `Coverage gaps:` line of its notes, as `web-search (<reason>)`. A run without a backend is therefore visible as such and is not a failed run.

To try an instance:

```sh
CTIPILOT_SEARCH_BACKEND=searxng CTIPILOT_SEARCH_URL=http://<host>:<port> \
  python3 tools/fetch_source.py search "CVE-2026-20182 Cisco" --days 7; echo "exit $?"
```

## Another host or CI

Where a fire reads and pushes is a setting. Each pipeline step is one command of `tools/ci.py` that reads `CTIPILOT_*` names and nothing of a host, so the same call works in a GitHub workflow, a GitLab job, a cron line and the launcher. A pipeline file only maps its host's variables to these and calls one command. With every setting empty, the tools behave as they did when `origin`, `main` and `claude/` stood in the code.

```sh
python3 tools/ci.py config     # every setting in force and where it came from. Exit 2 names a bad one
```

[docs/deploy-examples/](deploy-examples/README.md) has two pipeline files to copy.

### Settings of `deployment`

In `config/org-profile.yaml`. A variable of the environment wins over its key. A value of the environment that cannot be used is an error (exit 2, the variable is named).

| Key | Variable | Empty means | Takes |
|---|---|---|---|
| `pull_remote` | `CTIPILOT_PULL_REMOTE` | `origin` | the name of a remote, or an address. The fire reads the main branch from it |
| `push_remote` | `CTIPILOT_PUSH_REMOTE` | the pull remote | the same. The fire pushes its branch there, and a merge pushes the main branch there |
| `main_branch` | `CTIPILOT_MAIN_BRANCH` | `main` | a branch name that does not lie under the prefix |
| `branch_prefix` | `CTIPILOT_BRANCH_PREFIX` | `claude/` | letters, digits, `.`, `_`, `-` and `/`. It ends with `/` |
| `commit_name` | `CTIPILOT_COMMIT_NAME` | what git is configured with | one line |
| `commit_email` | `CTIPILOT_COMMIT_EMAIL` | what git is configured with | a mail address |
| `publish` | `CTIPILOT_PUBLISH` | `branch` | `branch` or `merge`, see [Publish mode](#publish-mode-branch-or-merge) |
| `site_url` | none | no site is polled | the address of the site. The key must be there, also when empty |
| `confirm` | none | `site` with a `site_url`, else `main` | `site`, `main` or `none`, see [Without a site or without GitHub](#without-a-site-or-without-github) |
| `notify` | none | no channel, a fire sends nothing | the name of a channel |

An http(s) address carries no user and no password. One that does is refused, and the message does not repeat it. An ssh address keeps its `git@`.

### Variables of the environment only

| Variable | Read by | Meaning |
|---|---|---|
| `CTIPILOT_GIT_TOKEN` | every tool that calls git on a remote | the token for http(s) remotes. See [Credentials](#credentials) |
| `CTIPILOT_GIT_USER` | the same | the user that goes with the token. Default `x-access-token` |
| `CTIPILOT_MERGE_TOKEN` | the launcher | publish mode `merge`: the token of the launcher's own merge. The harness and the agents never get it. Empty means `CTIPILOT_GIT_TOKEN` |
| `CTIPILOT_OUTPUT` | `tools/ci.py`, the launcher | a file the `key=value` result lines are appended to (on GitHub: `$GITHUB_OUTPUT`) |
| `CTIPILOT_FIRE_MAX_AGE_HOURS` | `ci.py fire-watch` | the threshold in hours. Default 36 |
| `CTIPILOT_SITE_OUT` | `ci.py site`, `site/build.py` | where the site is written. Default `site/_site/` |
| `CTIPILOT_GITHUB_REPO` | the site build, `tools/reader_issues.py`, the token lookup of the CVE sources | `owner/name`, wins over `site.github_repo` of `config/branding.yaml`. `none` means no repository on GitHub. Empty is "not set" |
| `CTIPILOT_GITHUB_TOKEN` | the CVE sources (`tools/vuln_feeds.py`) | a token for GitHub's advisory feed. Sent to `api.github.com` and to no other host |
| `CTIPILOT_GITHUB_ANNOTATIONS` | the CVE watch | any value: a failure to read the rules is also printed as a `::warning` line, which the page of a GitHub job shows |
| `CTIPILOT_SEARCH_BACKEND`, `CTIPILOT_SEARCH_URL`, `CTIPILOT_SEARCH_KEY` | `fetch_source.py search` | see [Web search without the harness](#web-search-without-the-harness) |
| `CTIPILOT_HARNESS`, `CTIPILOT_MODEL_NAME`, `CTIPILOT_MODEL_ID`, `CTIPILOT_SUBAGENT_MODEL_NAME`, `CTIPILOT_SUBAGENT_MODEL_ID` | `tools/run_record.py` | see [Model names on the run record and the site](#model-names-on-the-run-record-and-the-site) |

The launcher's own settings. Each is optional unless marked:

| Variable | Default | Meaning |
|---|---|---|
| `CTIPILOT_ENV_FILE` | none | a file of `KEY=value` lines, read first. The environment wins. A tracked file is refused |
| `CTIPILOT_STATE_DIR` | `$XDG_STATE_HOME/ctipilot`, else `~/.local/state/ctipilot` | logs, the harness's state, fresh clones, the lock. Never inside the checkout |
| `CTIPILOT_CONTAINER` | not set | `1`: the image says that it is a container. `0`: it is none. From the process environment only, never from the settings file |
| `CTIPILOT_SKIP_INSTALL` | not set | `1`: `tools/fire.sh` installs nothing, the image brings the packages |
| `CTIPILOT_FRESH` | not set | `1`: the same as `--fresh` |
| `CTIPILOT_HARNESS_BIN` | `claude` or `opencode` | the executable of the harness, a name or a path |
| `CTIPILOT_ENDPOINT` | none | the address of the model server, without `/v1`. Required under `opencode`, and under `claude` for a local model |
| `CTIPILOT_ENDPOINT_KEY` | `none` is sent | the server's key, a secret |
| `CTIPILOT_MODEL_ID` | none | the id the server serves the main agent's model under. Required with an endpoint |
| `CTIPILOT_MODEL_NAME` | the id | its name for the run record |
| `CTIPILOT_SUBAGENT_MODEL_ID`, `CTIPILOT_SUBAGENT_MODEL_NAME` | the main pair | the same for the sub-agents |
| `CTIPILOT_CONTEXT_TOKENS` | none | the context window of the served model. Required with an endpoint |
| `CTIPILOT_OUTPUT_TOKENS` | the harness's 32000 | the most tokens one answer may have |
| `CTIPILOT_COMPACT_TOKENS` | the context window | Claude Code: compact at this fill, 100000 or more |
| `CTIPILOT_SERVER_STRICT` | not set | `1`, Claude Code: send no effort level and no thinking field |
| `CTIPILOT_REASONING_EFFORT` | none | OpenCode: send `reasoning_effort` with this value |
| `CTIPILOT_OPENCODE_PROVIDER_PACKAGE` | `@opencode/ai/providers/openai-compatible` | OpenCode: the provider package |
| `CTIPILOT_OPENCODE_SEARCH_PROVIDER` | none: the harness's search is off | OpenCode: a web search provider whose key is in the environment |
| `CTIPILOT_SPAWN_SLOTS` | none: as the prompt says | sub-agents at a time. 1 for a server with one slot |
| `CTIPILOT_SERIAL` | not set | `1`, Claude Code: one model request at a time |
| `CTIPILOT_STALL_MINUTES` | 60 | minutes without a write after which a sub-agent counts as stalled. The launcher's own window is 15 minutes more |
| `CTIPILOT_REQUEST_TIMEOUT_SECONDS` | 1800 with an endpoint | how long one model request may stay silent. `0`: no limit |
| `CTIPILOT_REQUEST_RETRIES` | the harness's 10 | Claude Code: retries of a failed request |

The launcher passes the git settings, the search variables, `JINA_API_KEYS` and the rest of the environment on to the harness as they are. With an endpoint it sets `CTIPILOT_HARNESS` and the four model variables for the run record itself, from the values above. It reads no `GITHUB_*` and no `CI_*` variable.

### The jobs and their commands

Exit codes are the same for every step of `tools/ci.py`:

| Exit | Meaning |
|---|---|
| 0 | done |
| 1 | the step ran and the answer is no: a conflict that could not be merged, a red gate, a fire that is too old or missing, a watch or a build that failed. Nothing was pushed |
| 2 | usage, a setting or the state of the checkout. The message names the setting to change |
| 3 | the remote: a fetch or a push did not go through, or a push lost its race three times |

Every step prints plain lines and ends its stdout with `key=value` lines. The same lines are appended to the file that `CTIPILOT_OUTPUT` names. A step that can change the main branch (`merge`, `cve-watch`) prints `main_changed=true` or `main_changed=false` as its last line when it ends with exit 0. `merge` prints no such line on another exit: it pushed nothing then. That is what the pipeline reads to decide whether the site build runs next.

**The fire.** The job that runs the agent:

```sh
tools/fire.sh <claude|opencode> <cti-run|quality-audit>
```

The launcher is described in [The launcher](#the-launcher). The job must run in a container. Its last lines of stdout, also appended to the file `CTIPILOT_OUTPUT` names, with `main_changed` last:

| Line | Meaning |
|---|---|
| `fire=published` | the run record is on the main branch (publish mode `merge`) |
| `fire=pushed` | the run record is on the fire branch of the remote, and a merge job brings it to the main branch |
| `fire=committed` | the run record is committed in the checkout, and the remote does not have it |
| `fire=no-record` | the session ended without a committed run record |
| `fire=stalled` | the watchdog ended the session, and no run record reached the remote |
| `fire=refused` | nothing was started |
| `fire=dry-run` | `--dry-run`: everything was checked and nothing was started |
| `run_id=` | the fire's run id, empty without a run record |
| `branch=` | the fire branch |
| `stalled=true\|false` | whether the watchdog ended the session |
| `harness_exit=` | the exit code of the harness, negative for the signal that ended it. Telemetry only |
| `log=` | the harness's output, in the state directory |
| `main_changed=true\|false` | whether this command changed the main branch. `true` only in publish mode `merge`. In publish mode `branch` the merge job prints its own |

| Exit | Meaning |
|---|---|
| 0 | the fire left a run record and the remote has it. In publish mode `merge`: the main branch has it. Also a dry run |
| 1 | the session ended without a run record on the remote, or the merge said no: a conflict, a red gate, a key in a commit. The tree and the branch are left as they are |
| 2 | usage, a setting, no container, root, a pre-flight check, a fire already running. Nothing started |
| 3 | the remote: prepare, sync, the fresh clone or the merge could not reach it, or it did not answer when asked for the fire's branch |
| 4 | stalled: the watchdog ended the session, and no run record reached the remote |
| 130 | the launcher itself was told to stop. It ended the harness the same way |

The exit code of the harness never decides: both harnesses can exit 0 after a failed run. A session that exits 1 after its record is pushed is exit 0 of the launcher, and a stalled session whose record is on the remote is exit 0 with `stalled=true`.

**Merge one fire branch.** Start it on every push of a branch under the prefix:

```sh
python3 tools/ci.py merge --sha "$SHA" -- "$BRANCH"
```

It brings the branch to the main branch of the push remote and deletes the branch there, only while it still points at the commit that was merged. `--sha` is the commit of the push that started the job: when the branch is gone and that commit is in the main branch already, an earlier job took it, and the step ends with 0. The `--` keeps a name that begins with a dash from being read as an option. A name that is not under the prefix, or holds another character than letters, digits and `._/-`, is refused with exit 2.

| Case | `merged=` |
|---|---|
| The branch holds everything the main branch holds | `fast-forward` |
| The main branch holds the branch already | `already-merged` |
| Both moved, and git merges them cleanly | `merge-commit` |
| Both moved and changed a shared state file. `tools/merge_state.py` merges it by its records, and a whole side is never taken | `state-merge` |

Result lines: `branch=`, `merged=`, `main_sha=`, `runs=` (the run ids the merge brought, comma separated), `branch_deleted=`, `main_changed=`. Exit 1 is a conflict nobody could merge, or a red gate: nothing was pushed and the branch stays for a person. A push that loses a race against another push starts again from the new main branch, three times at most. `--gate` runs the store gate on the merged tree before the push. It is off by default ([0088](adr/0088-remotes-branches-and-the-publish-mode-are-deployment.md) says why). The step needs the whole history and completes a shallow clone itself. Two merges at once have no lock of their own, so let your CI run one at a time.

**CVE watch.** On a timer, between two fires:

```sh
python3 tools/ci.py cve-watch
```

It runs `python3 tools/vuln.py watch`, commits what the watch wrote and pushes it to the main branch. When the push loses a race, it drops its commit, moves to the new main branch and reads again, three times at most. It never merges. The checkout must stand on the main branch, or on no branch, without changes of its own. Result lines: `pushed=`, `attempts=`, `main_sha=`, `main_changed=`. Exit 1: the watch itself failed. Exit 2: the checkout is on another branch or has changes or commits of its own. Exit 3: the fetch failed, or the push failed three times. It starts no site build: the pipeline reads `main_changed`.

**Fire watch.** On a timer:

```sh
python3 tools/ci.py fire-watch --max-age-hours 36
```

It reads the names of the run records under `runs/` on the main branch and nothing else. Exit 1 means that the newest intel fire is older than the threshold, or that there is none: let the job fail, and let your CI tell you. The threshold is the option, else `CTIPILOT_FIRE_MAX_AGE_HOURS`, else 36. `--no-fetch` reads what the checkout holds and does not ask the remote. Result lines: `newest=`, `age_hours=`, `max_age_hours=`, `fire_ok=`. Exit 2: the threshold is no whole number of hours from 1 to 9999. Exit 3: the main branch could not be read.

**Site build into a directory.** After every change of the main branch:

```sh
python3 tools/ci.py site --out <directory>
```

It runs `python3 site/build.py` into the directory, else into what `CTIPILOT_SITE_OUT` names, else into `site/_site/`. It reads no remote and needs no token. The build removes every file of the directory that it did not write, so the directory must be new, empty or an earlier build of this site. Anything else is refused with exit 2. Result line: `site_out=`. Exit 1: the build failed. Copying the directory to a web server is your pipeline's step.

### Minimum rights per job

Give each job its own token where your host allows it.

| Job | Reads | Writes | Note |
|---|---|---|---|
| The fire (`publish_run.py push`, `live`, `notified` inside the session) | pull remote, push remote | fire branches on the push remote | never the main branch |
| Merge (`ci.py merge`) | push remote | the main branch, and the deletion of fire branches | no force push. The delete alone carries a lease |
| CVE watch (`ci.py cve-watch`) | push remote | the main branch | plus the network of the CVE sources |
| Fire watch (`ci.py fire-watch`), `ci.py sync` | pull remote | nothing | |
| `ci.py prepare` | pull remote, and the push remote where it is another | nothing on a remote | |
| Site build (`ci.py site`), `ci.py config` | nothing of a remote | nothing | the build needs no token at all |

In publish mode `merge` the launcher runs the merge after the session, so the fire job must hold a token that may push the main branch. Give it as `CTIPILOT_MERGE_TOKEN`: the launcher keeps that variable out of the harness and uses it for its own merge only, and `CTIPILOT_GIT_TOKEN` then needs the right to push fire branches alone. With one token for both, the agent's shell holds a token that can push the main branch during the session, and only the rule keeps it from doing so.

### The checkout of a runner

A CI runner hands over a checkout that a fire cannot use as it is: no branch is checked out, the clone is shallow, and the remote is the runner's own address. One command repairs it:

```sh
python3 tools/ci.py prepare --branch <name>
```

- It fetches the main branch into its remote-tracking ref. Every fetch names its refspec, so a single-branch clone moves that ref too.
- It deepens a shallow clone until the checkout and the main branch share a commit. `--full` fetches the whole history, which an audit reads.
- It checks that git knows who commits.
- It puts the checkout on a fire branch: the one it is on, `--branch <name>` under the configured prefix, or `<prefix>run-<UTC time>`. `--keep` with `--branch` stays on a fire branch that is checked out already.
- It merges nothing. `python3 tools/ci.py sync` does: it fetches the main branch and merges it, and a conflict in a shared state file is merged by its records.

Result lines: `shallow=`, `main_ref=`, `head=`, `branch=` (last). On a normal clone that stands on a fire branch it changes nothing.

It stops with exit 2, and the message names the setting to change, when:

- the checkout has no remote of the configured name (add it, or set the variable to an address),
- the checkout and the main branch share no commit (give the job a full clone: the clone depth in the settings of your CI),
- git knows no name and mail address for a commit (`CTIPILOT_COMMIT_NAME`, `CTIPILOT_COMMIT_EMAIL`),
- the branch name is no name for a fire branch, or a branch of that name exists at another commit.

It stops with exit 3 when the remote could not be read.

A remote may be an address without `git remote add`: `CTIPILOT_PUSH_REMOTE=https://git.example.org/cti.git` is enough. For a clone a script makes itself, `python3 tools/ci.py git -- clone <address> <directory>` hands git the token without writing it anywhere.

### Credentials

- **A credential comes from the environment only and never stands in a file.** `CTIPILOT_GIT_TOKEN` is handed to git for the hosts of the two configured remotes and for no other host. It is not written to `.git/config`, and no tool prints it. What git prints is shown without the token and without what stands before the `@` of an address.
- With a token set, the machine's own credential helpers are not asked for those hosts, and git never prompts. Without a token nothing is added: git behaves as it is configured, which is how the cloud routine and an ssh remote work.
- `CTIPILOT_GIT_USER` is the user that goes with the token. The default `x-access-token` is the form GitHub takes. GitLab's documentation says that a project access token takes any non-blank user name. For another host, read its documentation.
- The key scan of `publish_run.py push` knows the token and stops a push whose staged diff holds it.
- Store the token as a masked secret of your CI. Never put it into a remote address, the profile or a pipeline file.

### Publish mode: `branch` or `merge`

`deployment.publish` says who brings a fire's branch to the main branch.

| | `branch` (default) | `merge` |
|---|---|---|
| Who merges | a merge job, started by the push of the fire branch | the launcher, after the agent's session has ended |
| For | a host with a pipeline (GitHub with the shipped workflow, any CI that runs `ci.py merge`) | a host without a merge job: a timer on one machine |
| `publish_run.py <run-id> live` in the session | polls what `confirm` names: the main branch, then the site | looks once, prints `publish: pending` with the reason, writes nothing and exits 0 |
| Who may push the main branch | the merge job only | the launcher's process too |

In both modes the agent's session works on a fire branch and never pushes the main branch. In mode `merge` the fire still pushes its branch, so its work is on the remote if the launcher dies after the session.

The sequence the launcher runs after the agent's process has ended, in the fire's clone, on the fire branch:

```sh
BRANCH="$(git branch --show-current)"
python3 tools/ci.py merge --local -- "$BRANCH"   # 0: merged, prints runs=<run-id> and main_changed=
                                                 # 1: conflict or red gate, nothing pushed, the branch stays for a person
                                                 # 3: the remote. Try again later, nothing is lost
RUN_ID="..."                                     # the runs= value, from stdout or the CTIPILOT_OUTPUT file
python3 tools/publish_run.py "$RUN_ID" live      # exit 3: call it a second time, which is final
python3 tools/ci.py merge --local -- "$BRANCH"   # carries the publish-status amendment, a fast-forward
```

`--local` takes the branch from the clone and not from the remote, so a fire whose last push failed is still merged. When `runs=` is empty, the session wrote no run record, and the last two steps are skipped. With `confirm: site` the `live` call waits for the site, which only changes once your pipeline has built and deployed it. The launcher builds no site, so with `site` the call waits out both polls for a site nobody built and then reports `pending`. **With publish mode `merge`, set `deployment.confirm: main`.**

### Without a site or without GitHub

`deployment.confirm` says what a fire polls before it reports `ok`:

| `confirm` | The fire reports `ok` when | Use it when |
|---|---|---|
| `site` | the run record is on the main branch and the run shows at `site_url` | the fire can reach the site. Default with a `site_url` |
| `main` | the run record is on the main branch | there is no site, the site is internal, or another system builds it. Default without a `site_url` |
| `none` | the branch is pushed. Nothing is polled | a person or another system merges later. Merge before the next fire, or it researches the same stories again |

### GitHub-only extras and how each switches off

One setting says whether this deployment's repository is on GitHub: `site.github_repo` in `config/branding.yaml`, or `CTIPILOT_GITHUB_REPO`, which wins. Empty the key, or set the variable to `none`, and nothing ties the instance to GitHub as its host. Anything else that is no `owner/name` stops the build with one error.

| Extra | With a repository | Without one |
|---|---|---|
| Links from the site to its own repository (header, footer, files, the 404 page) | shown | left out, words without a link, or a link to `/about/` |
| Feedback links on each finding and in the footer | open an issue form | none |
| The number of stars | one call to `api.github.com` per build | no call |
| `security.txt` | names GitHub's private reporting | `Contact:` names `/about/` |
| `data/site.json`, key `github` | filled | `{}` |
| The platform's own address in the documents on the site | shown | replaced by `<address of the upstream repository>` |
| `python3 tools/reader_issues.py list` | reads the open issues | says that reader issues are off, exit 0, no call |
| `GITHUB_TOKEN` and `GH_TOKEN` in the CVE sources | used when `CTIPILOT_GITHUB_TOKEN` is empty | not read |

Two switches work alone:

- `site.github_stars: "off"` leaves out the number and the build's one call to GitHub, and keeps the links. Use it for a build on a network without a way out.
- `CTIPILOT_GITHUB_TOKEN` is read first and whatever the repository setting says. An instance that reads GitHub's advisory feed from another host passes its token under this name.

The variable `GITHUB_REPO` is no longer read. A pipeline that set it sets `CTIPILOT_GITHUB_REPO`. An empty `GITHUB_REPO` used to mean "no repository": that is `none` now.

Links to github.com in findings and sources stay. They are public sources of others and have nothing to do with where the instance lives.

Three things stay and harm nothing on another host: the build writes `.nojekyll`, copies `CNAME`, and warns when the site passes 700 MiB with a reason that names GitHub Pages.

On GitHub itself nothing has to change: the shipped workflows call these same commands.

## Not proven

The platform has run only as Claude Code routines on GitHub. Everything on this page was tested against local repositories, fixtures and a stub server, on macOS. What that leaves open:

- **A real git server.** A fetch and a push over https with `CTIPILOT_GIT_TOKEN` are untested. Proven without a server: git gets the token for the configured hosts and for no other, and nothing is written to `.git/config`.
- **Token users of other hosts.** Only the default is in use, on GitHub. The line on GitLab above is from its documentation and was not tried.
- **The reduced workflows on GitHub.** The commands were compared with the bash of the workflows on identical local repositories. Nobody has run the reduced workflows in a GitHub job.
- **A large shallow clone.** `merge` and `prepare --full` complete the history. One fetch may take 900 seconds at most. The time on the real repository was not measured.
- **Two merges at once.** There is no lock. A lost push race is retried three times, and that is tested.
- **A live SearXNG instance.** The search was built from SearXNG's documentation and source and tested on fixtures. Whether a self-hosted instance finds what a fire needs, and whether its engines survive the queries of several agents at once without a CAPTCHA, is unknown.
- **An agent that uses the search command.** No fire has run with it.
- **Usage of a local model.** No transcript of Claude Code against a local server was available. That such a server leaves out token counts is handled and tested on fixtures, not observed.
- **OpenCode and the variables.** That the shell calls of OpenCode inherit the launcher's variables was seen on macOS, with the real binary and a stub server.
- **The model line of Claude Code for an unknown model.** What Claude Code tells an agent about a model id it does not know was not checked. The record does not depend on it.
- **The star count and the advisory feed against GitHub.** Both ran against canned answers only.
- **Links to the platform's repository inside an entry.** Only documents and run records pass through the address rewrite. No entry links the repository today.
- **A real model and a real inference server.** The launcher drove the real Claude Code 2.1.358 and the real OpenCode 2.6.7 to a pushed fire branch against a scripted stub server, on macOS. No model answered. Every statement about slow inference comes from documentation and probes, none from a slow run. The timeouts are set as documented and were never reached.
- **A whole fire.** The stub session wrote a run record and pushed it. No session has run the prompt from its first phase to its last under the launcher.
- **A model that follows its harness sheet.** That an agent maps the capability words of the prompts to its tools is shown as possible with a scripted server, under both harnesses, not as the behaviour of a model. No fire has run on these prompts yet, in the cloud or locally.
- **The import in a cloud session.** That Claude Code resolves `@AGENTS.md` was seen with 2.1.358 on a local machine against a stub server. A cloud session was not tried.
- **Equal quality.** Both harnesses get the same rules and a sheet with the same headings. Whether a fire under OpenCode finds and writes what one under Claude Code does is not measured.
- **A sub-agent spawn under the launcher with a real binary.** The pieces were proven apart: the model of the sub-agents under OpenCode, the `sonnet` alias under Claude Code.
- **`CTIPILOT_SERIAL`.** Its three variables never ran together with a real binary.
- **The watchdog against a real harness.** It was tested with stand-ins. That both binaries end on SIGTERM was probed.
- **Root.** The refusal is the launcher's own, from the documentation. Claude Code was not run as root.
- **Linux and a real container.** Everything ran on macOS. The package install of `tools/fire.sh` did not run. The podman and systemd example was never started.
- **An egress allowlist.** None was built or tested, and the launcher cannot see whether one exists.
- **Publish mode `merge` with a real harness and a real run record.** The sequence ran with stand-in sessions.
- **A fresh clone from a real https remote with a token.**
- **The fallback of OpenCode to a hosted model.** That it happens without the provider policy rests on one probe. With the policy, a run without the launcher made no request.
- **A compaction inside a sub-agent, and a real overflow of the window.** The compaction was triggered by a scripted token count. The `compaction` values in `opencode.jsonc` are a starting point.
- **The plugin after an update of OpenCode.** It reads a field that OpenCode marks as experimental. Both of its hooks fail soft.
- **OpenCode's web search with a real provider.** Only whether the tool is offered was tested.

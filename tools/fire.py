#!/usr/bin/env python3
"""One fire of the pipeline, started headless in Claude Code or OpenCode.

    tools/fire.sh <claude|opencode> <cti-run|quality-audit> [--fresh] [--dry-run] [--env-file FILE]

Start it through tools/fire.sh (it checks git, python3 and the container and
installs tools/requirements.txt, then runs this file). What happens, in order:

  1. Settings. They come from the environment only, and optionally from a
     file of `KEY=value` lines (`--env-file`, or CTIPILOT_ENV_FILE). The
     environment wins over the file. The file is never a tracked one. The
     effective settings are printed once, secrets masked. A value that cannot
     be used ends the launcher with exit 2 and the name of the variable.
  2. Refusals. Outside a container nothing starts: approvals are off in both
     harnesses, so the container is the boundary (docs: the image also needs
     an egress allowlist). A container is /.dockerenv, /run/.containerenv, a
     container name in /proc/1/cgroup, a non-empty variable `container`, or
     the image's own CTIPILOT_CONTAINER=1 (also for a throw-away VM or a
     sandbox of a CI runner). CTIPILOT_CONTAINER=0 says "not a container".
     Under Claude Code the launcher also refuses root: the harness refuses
     `--dangerously-skip-permissions` there. A second fire in the same state
     directory is refused while the first runs.
  3. Checkout. It works in the checkout it stands in: `tools/ci.py prepare`
     (a detached or shallow checkout of a CI runner is repaired, or the
     setting to change is named) and `tools/ci.py sync`. With `--fresh` it
     first clones the pull remote into the state directory and runs the
     clone's own tools/fire.sh, so the fire runs the code of the main branch,
     as a cloud fire does. A timer uses `--fresh`. A clone is removed after a
     published fire and kept after a failed one (the newest three).
  4. Harness. The harness's own variables are set from ours (the table
     below), and the installed version is compared with the tested one
     (another version warns, OpenCode 1 stops). Under OpenCode the generated
     layer must match its sources (`tools/harness_files.py --check`) and
     `opencode --standalone debug agents` must list `cti-research` and
     `cti-verification`.
  5. Kick-off message: the routine's start line of docs/routines.md, then
     "Facts about this runner" with only what differs from the cloud routine.
     With nothing set under `claude` it is the start line alone.
  6. The session. The harness runs as a child in its own process group, its
     output goes to a log in the state directory (secret values masked), and
     the launcher watches it: the run is alive while a file under work/,
     runs/, entries/, retros/, state/, the harness's transcripts or its
     output changed within the stall window (with an endpoint, Claude Code
     prints every streamed token, so a slow answer counts as life). There is no limit on the total
     time (ADR 0019). A stalled harness gets SIGTERM, 30 seconds, then
     SIGKILL for it and its group.
  7. Verdict by what is on disk, never by the harness's exit code: the run
     record the fire committed on its branch, and whether the remote has it.
     With `deployment.publish: merge` the launcher then merges
     (`tools/ci.py merge --local`, `tools/publish_run.py <run-id> live`, the
     merge again). Work that no commit holds is never committed by the
     launcher: it is reported and the tree is left as it is.

`--dry-run` does all of 1 to 5, prints the command line, the variables it
would set (secrets masked) and the kick-off message, and starts nothing. It
does prepare the checkout, so a checkout it ran in stands on a new, empty
fire branch afterwards (with `--fresh` that is a clone, and it is removed).

Settings (all optional unless marked, all from the environment):

  the launcher
    CTIPILOT_ENV_FILE          a file of KEY=value lines, read first
    CTIPILOT_STATE_DIR         logs, harness state, fresh clones, the lock (default $XDG_STATE_HOME/ctipilot,
                               else ~/.local/state/ctipilot). Never inside the checkout
    CTIPILOT_CONTAINER         1: the image says it is a container. 0: it is none. Process environment only
    CTIPILOT_SKIP_INSTALL      1: tools/fire.sh installs nothing (the image brings the packages)
    CTIPILOT_FRESH             1: the same as --fresh
    CTIPILOT_HARNESS_BIN       the harness executable, a name or a path (default `claude` or `opencode`)
    CTIPILOT_OUTPUT            a file the result lines are appended to (as tools/ci.py)
  the model server (required under opencode, and under claude for a local model)
    CTIPILOT_ENDPOINT          address of the server without `/v1` (a trailing `/v1` is dropped). Claude Code
                               calls <address>/v1/messages, OpenCode <address>/v1/chat/completions. Empty under
                               claude: Anthropic itself with the operator's own login or ANTHROPIC_API_KEY,
                               and no variable of the harness is mapped
    CTIPILOT_ENDPOINT_KEY      its key, a secret (default `none`)
    CTIPILOT_MODEL_ID          the id the server serves the main agent's model under. Required with an endpoint
    CTIPILOT_MODEL_NAME        its name for the run record (default the id)
    CTIPILOT_SUBAGENT_MODEL_ID, CTIPILOT_SUBAGENT_MODEL_NAME
                               the same for the sub-agents (default the main pair)
    CTIPILOT_CONTEXT_TOKENS    the context window of the served model. Required with an endpoint
    CTIPILOT_OUTPUT_TOKENS     the most tokens one answer may have (default: the harness's 32000)
    CTIPILOT_COMPACT_TOKENS    Claude Code: compact at this fill (100000 or more, default the context window)
    CTIPILOT_SERVER_STRICT     1, Claude Code: send no effort level and no thinking field
    CTIPILOT_REASONING_EFFORT  OpenCode: send `reasoning_effort: <value>` (a model variant)
    CTIPILOT_OPENCODE_PROVIDER_PACKAGE   default @opencode/ai/providers/openai-compatible
    CTIPILOT_OPENCODE_SEARCH_PROVIDER    a web search provider of OpenCode whose key is in the environment.
                               Empty: the harness search is off
  slow inference
    CTIPILOT_SPAWN_SLOTS       sub-agents at a time (1 for a server with one slot). Empty: as the prompt says
    CTIPILOT_SERIAL            1, Claude Code: one model request at a time. A spawn blocks until its sub-agent
                               has returned, and the tool calls of one message run one after the other
    CTIPILOT_STALL_MINUTES     minutes without a write after which a sub-agent counts as stalled (default 60,
                               tools/wait_agents.py reads it). The launcher's own window is 15 minutes more
    CTIPILOT_REQUEST_TIMEOUT_SECONDS   how long one model request may stay silent, before its first byte and
                               between two (default 1800 with an endpoint, 0: no limit)
    CTIPILOT_REQUEST_RETRIES   Claude Code: retries of a failed request (default the harness's 10)
    CTIPILOT_MERGE_TOKEN       publish mode `merge`: the token the launcher's own merge pushes the main branch
                               with. The harness and the agents' shells never get it. Without it the merge uses
                               CTIPILOT_GIT_TOKEN, which the session holds too: then only the rule keeps an agent
                               from pushing the main branch
  passed on as they are
    the git settings of tools/gitconf.py (CTIPILOT_PULL_REMOTE, CTIPILOT_PUSH_REMOTE, CTIPILOT_MAIN_BRANCH,
    CTIPILOT_BRANCH_PREFIX, CTIPILOT_COMMIT_NAME, CTIPILOT_COMMIT_EMAIL, CTIPILOT_PUBLISH, CTIPILOT_GIT_TOKEN,
    CTIPILOT_GIT_USER), the search path of tools/fetch_source.py (CTIPILOT_SEARCH_BACKEND, CTIPILOT_SEARCH_URL,
    CTIPILOT_SEARCH_KEY), JINA_API_KEYS and everything else the environment holds

What the harness gets (with an endpoint):

  Claude Code   ANTHROPIC_BASE_URL, ANTHROPIC_AUTH_TOKEN, ANTHROPIC_MODEL, ANTHROPIC_DEFAULT_OPUS_MODEL (the
                main model), ANTHROPIC_DEFAULT_SONNET_MODEL and ANTHROPIC_DEFAULT_HAIKU_MODEL (the sub-agent
                model: the agent definitions say `model: sonnet`), CLAUDE_CODE_MAX_CONTEXT_TOKENS,
                CLAUDE_CODE_AUTO_COMPACT_WINDOW, CLAUDE_CODE_MAX_OUTPUT_TOKENS, CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1,
                CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1, CLAUDE_CONFIG_DIR (state directory), API_TIMEOUT_MS,
                CLAUDE_STREAM_IDLE_TIMEOUT_MS, CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS, CLAUDE_CODE_MAX_RETRIES,
                and for a strict server CLAUDE_CODE_EFFORT_LEVEL=unset and MAX_THINKING_TOKENS=0. The flags
                `--include-partial-messages`, `--disallowedTools WebSearch` and
                `--settings '{"skipWebFetchPreflight": true}'`.
                ANTHROPIC_API_KEY and CLAUDE_CODE_OAUTH_TOKEN are taken out, so no Anthropic credential
                reaches another server. Always: CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0,
                CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS from the spawn slots, and for CTIPILOT_SERIAL
                CLAUDE_CODE_MAX_TOOL_USE_CONCURRENCY=1 and CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1
  OpenCode      HOME and the four XDG_* variables (state directory), OPENCODE_DISABLE_AUTOUPDATE=1,
                OPENCODE_DISABLE_MODELS_FETCH=1, and OPENCODE_CONFIG_CONTENT: the provider `local` with its
                package, `settings.baseURL`, `apiKey` as `{env:CTIPILOT_ENDPOINT_KEY}`, `headerTimeout`,
                `chunkTimeout`, the model entries with `name` and `limit`, `policies` that allow this
                provider alone (without one OpenCode falls back to a hosted model), and `websearch`
                denied, or with a search provider the rules of `tools/harness_files.py
                --websearch-config`. The model is always named: `--model local/<id>`
  both          CTIPILOT_HARNESS (`claude-code` or `opencode`), CTIPILOT_MODEL_NAME, CTIPILOT_MODEL_ID,
                CTIPILOT_SUBAGENT_MODEL_NAME, CTIPILOT_SUBAGENT_MODEL_ID for the run record, and the commit
                identity of the deployment as GIT_AUTHOR_* and GIT_COMMITTER_*

Result for a pipeline: the last lines of stdout, also appended to the file
CTIPILOT_OUTPUT names. `main_changed` is always the last line.

    fire=published|pushed|committed|no-record|stalled|refused|dry-run
        published  the run record is on the main branch (publish mode `merge`)
        pushed     the run record is on the fire branch of the remote (a merge job brings it to the main branch)
        committed  the run record is committed here and the remote does not have it
        no-record  the session ended without a committed run record
        stalled    the watchdog ended the session, and no run record reached the remote
        refused    nothing was started
        dry-run    `--dry-run`: everything was checked and nothing was started
    run_id=        the fire's run id, empty without a run record
    branch=        the fire branch
    stalled=true|false         whether the watchdog ended the session
    harness_exit=  the exit code of the harness, negative for the signal that ended it (telemetry
                   only: both harnesses exit 0 after failures)
    log=           the harness's output, in the state directory
    main_changed=true|false    whether this command changed the main branch

Exit codes:

    0    the fire left a run record and the remote has it (and the main branch, in publish mode `merge`)
    1    the session ended without a run record on the remote, or the merge said no (a conflict, a red
         gate, a key in a commit). The tree and the branch are left as they are
    2    usage, a setting, no container, root, a pre-flight check, a fire already running: nothing started
    3    the remote: prepare, sync, the fresh clone or the merge could not reach it, or it did not
         answer when asked for the fire's branch
    4    stalled: the watchdog ended the session and no run record reached the remote
    130  the launcher itself was told to stop (SIGINT or SIGTERM). It ended the harness the same way

Python standard library only: this file runs before any package is installed.
Flags and variables of the harnesses are the documented ones, checked against
Claude Code 2.1.358 (https://code.claude.com/docs/en/cli-reference,
/env-vars, /headless, /network-config) and OpenCode 2.6.7
(https://opencode.ai/docs/cli/, /config/, /providers/, /models/).
"""
from __future__ import annotations

import argparse
import fcntl
import json
import os
import re
import shutil
import signal
import site
import stat
import subprocess
import sys
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
TOOLS = Path(__file__).resolve().parent
PY = sys.executable

HARNESSES = ("claude", "opencode")
# The start line of each routine, as docs/routines.md has it. The cloud routine sends exactly this.
START = {"cti-run": "Read prompts/cti-run.md and execute it.",
         "quality-audit": "Read prompts/quality-audit.md and execute it."}
RECORD_KIND = {"cti-run": "intel", "quality-audit": "audit"}
BIN = {"claude": "claude", "opencode": "opencode"}
HARNESS_LABEL = {"claude": "claude-code", "opencode": "opencode"}   # what the site knows (site/build.py)
PINNED = {"claude": "2.1.358", "opencode": "2.6.7"}
PIN_NOTE = "the version the platform was tested with (docs/local-runner.md, docs/adr/0087-*.md)"
OPENCODE_PACKAGE = "@opencode/ai/providers/openai-compatible"
PROVIDER = "local"                      # the provider id an OpenCode agent reads in its model block

STALL_MINUTES = 60.0                    # guard 2 of prompts/cti-run.md, tools/wait_agents.py
MARGIN_MINUTES = 15.0                   # the launcher waits this much longer than the agents' own stall rule
REQUEST_SECONDS = 1800                  # default silence of one model request on a local endpoint
POLL_SECONDS = 30.0                     # how often the watchdog looks
GRACE_SECONDS = 30.0                    # between the signal and SIGKILL
# How a harness is told to stop. Both end at once on SIGTERM and take their shell commands with them
# (probes of 2026-12-31, Claude Code 2.1.358: exit 143, OpenCode 2.6.7: exit 143).
STOP_SIGNAL = {"claude": signal.SIGTERM, "opencode": signal.SIGTERM}
WATCHED = ("work", "runs", "entries", "retros", "state")
KEEP_CLONES = 3                         # failed fresh clones kept for a person to read
STEP_MAX = 1800                         # seconds for one step of tools/ci.py (a first fetch can be the whole history)
LIVE_MAX = 700                          # seconds for one `publish_run.py live` (it ends inside 585 by itself)

PARTIAL = b'"type":"stream_event"'       # a line of `--include-partial-messages`: one streamed piece of an answer

CONTAINER_FILES = ("/.dockerenv", "/run/.containerenv")
CGROUP_FILES = ("/proc/1/cgroup",)
CGROUP_WORDS = ("docker", "kubepods", "containerd", "libpod", "podman", "lxc", "crio")
CONTAINER_VAR = "CTIPILOT_CONTAINER"

# The naming rule of tools/publish_run.py for a variable that holds a key.
KEY_VAR_RE = re.compile(r"(?:^|_)(?:API_?KEYS?|KEYS?|TOKENS?|SECRETS?|PASSWORDS?|PASSWD|PASS|PAT|CREDENTIALS?)$")
MASK_MIN = 8                            # a shorter value is a placeholder and stays readable
LEAK_MIN = 16                           # as tools/publish_run.py: a shorter value is no key
RUN_RE = re.compile(r"^runs/\d{4}-\d{2}-\d{2}/(\d{4}-\d{2}-\d{2}T\d{4}Z-[A-Za-z0-9-]+)\.md$")
ENV_LINE_RE = re.compile(r"^(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)=(.*)$")
# Set by the launcher for the clone it starts, never by a person.
CLONE_VAR, LOCK_VAR = "CTIPILOT_FIRE_CLONE", "CTIPILOT_FIRE_LOCK_FD"
# Ours alone: the harness and the agents' shells do not get them.
NOT_FOR_CHILD = ("CTIPILOT_OUTPUT", "CTIPILOT_ENV_FILE", "CTIPILOT_FRESH", "CTIPILOT_HARNESS_BIN", CLONE_VAR, LOCK_VAR,
                 "CTIPILOT_MERGE_TOKEN")


class Refuse(Exception):
    """Nothing was started. Exit 2, the message names what to change."""
    code = 2


class Remote(Refuse):
    """The remote could not be reached before anything started. Exit 3."""
    code = 3


class Stop(Exception):
    """The launcher itself was told to stop."""


def say(text: str = "") -> None:
    print(text, flush=True)


def note(text: str) -> None:
    print(f"fire: {text}", file=sys.stderr, flush=True)


# --------------------------------------------------------------------------- secrets

def secret_values(env: dict, least: int = MASK_MIN) -> dict[str, str]:
    """Value -> variable name, for every variable whose name says it holds a key."""
    found = {}
    for name, value in env.items():
        if KEY_VAR_RE.search(name):
            for part in re.split(r"[\s,;]+", str(value)):
                part = part.strip("\"'")
                if len(part) >= least and not os.path.exists(part):
                    found[part] = name
    return found


def mask(text: str, env: dict) -> str:
    for value in sorted(secret_values(env), key=len, reverse=True):
        text = text.replace(value, "***")
    return text


# --------------------------------------------------------------------------- the settings file

def read_env_file(path: str, root: Path) -> dict[str, str]:
    """`KEY=value` lines. `#` starts a comment line, `export ` may stand in
    front, one pair of quotes around the value is dropped. Nothing is expanded.
    A line that is no pair is an error by its number, never by its text."""
    f = Path(path).expanduser()
    if not f.is_file():
        raise Refuse(f"the settings file {path} (CTIPILOT_ENV_FILE or --env-file) does not exist")
    tracked = subprocess.run(["git", "ls-files", "--error-unmatch", "--", str(f.resolve())], cwd=root,
                             capture_output=True, text=True)
    if tracked.returncode == 0:
        raise Refuse(f"the settings file {path} is tracked by git: it holds keys, so keep it outside the repository")
    if f.stat().st_mode & (stat.S_IRGRP | stat.S_IROTH):
        note(f"WARNING: the settings file {path} can be read by other users of this machine (chmod 600)")
    got: dict[str, str] = {}
    for n, raw in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = ENV_LINE_RE.match(line)
        if not m:
            raise Refuse(f"line {n} of the settings file {path} is no KEY=value line")
        value = m.group(2).strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        got[m.group(1)] = value
    if CONTAINER_VAR in got:
        raise Refuse(f"{CONTAINER_VAR} stands in the settings file {path}: the image declares that it is a container "
                     "(its own environment), a file of deployment values does not")
    return got


# --------------------------------------------------------------------------- the container

def _uid() -> int:
    return os.geteuid()


def container(env: dict) -> tuple[bool, str]:
    """(found, what was found or what was looked for)."""
    said = str(env.get(CONTAINER_VAR, "")).strip()
    looked = (f"{', '.join(CONTAINER_FILES)}, a container name in {', '.join(CGROUP_FILES)} "
              f"({', '.join(CGROUP_WORDS)}), a non-empty variable `container`, or {CONTAINER_VAR}=1 set by the image")
    if said == "0":
        return False, f"{CONTAINER_VAR}=0 says this is no container"
    if said == "1":
        return True, f"{CONTAINER_VAR}=1"
    for f in CONTAINER_FILES:
        if os.path.exists(f):
            return True, f
    if str(env.get("container", "")).strip():
        return True, "the variable `container`"
    for f in CGROUP_FILES:
        try:
            text = Path(f).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        hit = next((w for w in CGROUP_WORDS if w in text), "")
        if hit:
            return True, f"`{hit}` in {f}"
    return False, f"looked for {looked}"


def need_container(env: dict) -> None:
    found, what = container(env)
    if not found:
        raise Refuse("this is no container, and the harness runs every command without asking: nothing was started "
                     f"({what}). Run the launcher in a container with an egress allowlist. An image, a throw-away VM "
                     f"or a CI sandbox that is one says so with {CONTAINER_VAR}=1 in its own environment")


# --------------------------------------------------------------------------- settings

def _whole(env: dict, name: str, least: int, most: int | None = None) -> int | None:
    raw = str(env.get(name, "")).strip()
    if not raw:
        return None
    if not re.fullmatch(r"[0-9]{1,10}", raw) or int(raw) < least or (most is not None and int(raw) > most):
        raise Refuse(f"{name} must be a whole number from {least}" + (f" to {most}" if most is not None else ""))
    return int(raw)


def _flag(env: dict, name: str) -> bool:
    raw = str(env.get(name, "")).strip()
    if raw not in ("", "0", "1"):
        raise Refuse(f"{name} must be 1, 0 or empty")
    return raw == "1"


def _word(env: dict, name: str, pattern: str, what: str) -> str:
    raw = str(env.get(name, "")).strip()
    if raw and not re.fullmatch(pattern, raw):
        raise Refuse(f"{name} must be {what}")
    return raw


def state_dir(env: dict) -> Path:
    given = str(env.get("CTIPILOT_STATE_DIR", "")).strip()
    if given:
        return Path(given).expanduser().resolve()
    base = str(env.get("XDG_STATE_HOME", "")).strip() or str(Path.home() / ".local" / "state")
    return (Path(base).expanduser() / "ctipilot").resolve()


def settings(env: dict, harness: str, prompt: str, root: Path) -> dict:
    """The launcher's own settings, checked. Raises Refuse with the variable's name."""
    c: dict = {"harness": harness, "prompt": prompt}
    endpoint = str(env.get("CTIPILOT_ENDPOINT", "")).strip().rstrip("/")
    if endpoint:
        url = urlsplit(endpoint)
        if url.scheme not in ("http", "https") or not url.hostname or url.query or url.fragment:
            raise Refuse("CTIPILOT_ENDPOINT must be an http(s) address such as http://127.0.0.1:8080")
        if url.username or url.password:
            raise Refuse("CTIPILOT_ENDPOINT carries a user or a password: the key has its own variable, CTIPILOT_ENDPOINT_KEY")
        endpoint = re.sub(r"/v1$", "", endpoint)
    c["endpoint"] = endpoint
    c["key"] = str(env.get("CTIPILOT_ENDPOINT_KEY", "")).strip()
    ident = r"[^\s#\"'\\]{1,200}"
    c["model_id"] = _word(env, "CTIPILOT_MODEL_ID", ident, "a model id without spaces, quotes or `#`")
    c["sub_id"] = _word(env, "CTIPILOT_SUBAGENT_MODEL_ID", ident, "a model id without spaces, quotes or `#`") or c["model_id"]
    name = lambda key: " ".join(str(env.get(key, "")).split())[:120]  # noqa: E731
    c["model_name"] = name("CTIPILOT_MODEL_NAME") or c["model_id"]
    c["sub_name"] = name("CTIPILOT_SUBAGENT_MODEL_NAME") or (c["model_name"] if c["sub_id"] == c["model_id"] else c["sub_id"])
    if harness == "opencode" and not endpoint:
        raise Refuse("under opencode the launcher needs CTIPILOT_ENDPOINT, the address of the model server")
    if endpoint and not c["model_id"]:
        raise Refuse("CTIPILOT_ENDPOINT is set, so CTIPILOT_MODEL_ID must name the model the server serves")
    c["context"] = _whole(env, "CTIPILOT_CONTEXT_TOKENS", 8000)
    if endpoint and not c["context"]:
        raise Refuse("CTIPILOT_ENDPOINT is set, so CTIPILOT_CONTEXT_TOKENS must give the context window of the served "
                     "model: without it the harness assumes a window and overflows a smaller one")
    c["output"] = _whole(env, "CTIPILOT_OUTPUT_TOKENS", 256)
    c["compact"] = _whole(env, "CTIPILOT_COMPACT_TOKENS", 100000)
    if c["compact"] and c["context"] and c["compact"] > c["context"]:
        raise Refuse("CTIPILOT_COMPACT_TOKENS is larger than CTIPILOT_CONTEXT_TOKENS")
    c["strict"] = _flag(env, "CTIPILOT_SERVER_STRICT")
    c["effort"] = _word(env, "CTIPILOT_REASONING_EFFORT", r"[A-Za-z0-9_-]{1,32}", "one word such as high")
    c["package"] = _word(env, "CTIPILOT_OPENCODE_PROVIDER_PACKAGE", r"[A-Za-z0-9@/._-]{1,200}", "a package name") or OPENCODE_PACKAGE
    c["search_provider"] = _word(env, "CTIPILOT_OPENCODE_SEARCH_PROVIDER", r"[a-z0-9-]{1,40}", "a provider id such as tavily")
    c["slots"] = _whole(env, "CTIPILOT_SPAWN_SLOTS", 1, 64)
    c["serial"] = _flag(env, "CTIPILOT_SERIAL")
    if c["serial"] and c["slots"] not in (None, 1):
        raise Refuse("CTIPILOT_SERIAL=1 means one sub-agent at a time: CTIPILOT_SPAWN_SLOTS must be 1 or empty")
    if c["serial"]:
        c["slots"] = 1
    raw = str(env.get("CTIPILOT_STALL_MINUTES", "")).strip()
    if raw and not re.fullmatch(r"[0-9]{1,6}(\.[0-9]{1,4})?", raw) or raw and float(raw) <= 0:
        raise Refuse("CTIPILOT_STALL_MINUTES must be a number of minutes above 0")
    c["stall_given"] = bool(raw)
    c["stall"] = float(raw) if raw else STALL_MINUTES
    c["window"] = (c["stall"] + MARGIN_MINUTES) * 60          # seconds without a sign of life
    timeout = _whole(env, "CTIPILOT_REQUEST_TIMEOUT_SECONDS", 0, 2_000_000)
    c["timeout"] = timeout if timeout is not None else (REQUEST_SECONDS if endpoint else None)
    if c["timeout"] and c["timeout"] >= c["window"]:
        raise Refuse(f"one model request may stay silent for {c['timeout']} s (CTIPILOT_REQUEST_TIMEOUT_SECONDS), and the "
                     f"launcher ends a session after {int(c['window'])} s without a sign of life (CTIPILOT_STALL_MINUTES "
                     f"plus {int(MARGIN_MINUTES)} minutes): raise CTIPILOT_STALL_MINUTES or lower the timeout")
    c["retries"] = _whole(env, "CTIPILOT_REQUEST_RETRIES", 0, 15)
    c["fresh"] = _flag(env, "CTIPILOT_FRESH")
    c["bin"] = str(env.get("CTIPILOT_HARNESS_BIN", "")).strip() or BIN[harness]
    c["state"] = state_dir(env)
    # The harness's own web search: Anthropic's backend under Claude Code, a keyed provider under OpenCode.
    c["search_off"] = bool(endpoint) and not (harness == "opencode" and c["search_provider"])
    return c


def show(c: dict, env: dict) -> None:
    def val(v) -> str:
        return "(not set)" if v in (None, "", False) else str(v)
    rows = [("harness", c["harness"], ""), ("prompt", c["prompt"], ""),
            ("endpoint", c["endpoint"] or "(none: Anthropic, the operator's own login or key)", "CTIPILOT_ENDPOINT"),
            ("endpoint key", "set" if c["key"] else "not set", "CTIPILOT_ENDPOINT_KEY"),
            ("main model", f"{val(c['model_name'])} ({val(c['model_id'])})", "CTIPILOT_MODEL_NAME, CTIPILOT_MODEL_ID"),
            ("sub-agent model", f"{val(c['sub_name'])} ({val(c['sub_id'])})", "CTIPILOT_SUBAGENT_MODEL_NAME, CTIPILOT_SUBAGENT_MODEL_ID"),
            ("context tokens", val(c["context"]), "CTIPILOT_CONTEXT_TOKENS"),
            ("output tokens", val(c["output"]), "CTIPILOT_OUTPUT_TOKENS"),
            ("spawn slots", val(c["slots"]) if c["slots"] else "(as the prompt says)", "CTIPILOT_SPAWN_SLOTS"),
            ("stall rule", f"{c['stall']:g} min for a sub-agent, {c['window'] / 60:g} min for the session", "CTIPILOT_STALL_MINUTES"),
            ("request timeout", "(the harness's own)" if c["timeout"] is None else "none" if c["timeout"] == 0 else f"{c['timeout']} s",
             "CTIPILOT_REQUEST_TIMEOUT_SECONDS"),
            ("harness search", "off, search goes through tools/fetch_source.py search" if c["search_off"] else "on", ""),
            ("search backend", val(str(env.get("CTIPILOT_SEARCH_BACKEND", "")).strip()), "CTIPILOT_SEARCH_BACKEND"),
            ("state directory", str(c["state"]), "CTIPILOT_STATE_DIR")]
    say("fire: settings in force")
    for key, value, var in rows:
        say(f"  {key:<16} {mask(value, env)}" + (f"  [{var}]" if var else ""))


# --------------------------------------------------------------------------- the kick-off message

def kickoff(c: dict, publish: str) -> str:
    """What the harness is started with. The first line is the routine's own
    start line. The facts name only what differs from the cloud routine, and
    never a secret or an address. With no fact the message is the start line."""
    facts = []
    if c["harness"] == "opencode":
        facts.append("The harness is OpenCode. Its tool names and how it waits for sub-agents stand in your "
                     "harness sheet (.opencode/instructions/harness.md).")
    if c["slots"]:
        n = c["slots"]
        facts.append(f"Spawn at most {n} sub-agent{'s' if n > 1 else ''} at a time, and wait for "
                     f"{'them' if n > 1 else 'it'} with tools/wait_agents.py before the next spawn.")
    if c["search_off"]:
        facts.append("The harness has no web search here. Wherever a text says `WebSearch`, search with "
                     "`python3 tools/fetch_source.py search \"<query>\"`. Sub-agents do not see this message: "
                     "say it in each spawn brief.")
    if publish == "merge":
        facts.append("`deployment.publish` is `merge`: push your fire branch as always, and the launcher merges it "
                     "into the main branch after this session has ended.")
    if not facts:
        return START[c["prompt"]]
    return (START[c["prompt"]] + "\n\nFacts about this runner (the prompt was written for the cloud routine, and these "
            "differ here):\n" + "\n".join(f"- {f}" for f in facts))


# --------------------------------------------------------------------------- what each harness gets

def claude_timeouts(c: dict) -> dict:
    """https://code.claude.com/docs/en/network-config#streaming-idle-watchdogs and /env-vars.
    API_TIMEOUT_MS bounds the wait for the response headers. The stream
    watchdogs end a silent stream, and their limit cannot be set above 30
    minutes, so a longer silence switches them off: the launcher's own
    watchdog still ends a session that shows no sign of life."""
    out = {}
    t = c["timeout"]
    if t is not None:
        out["API_TIMEOUT_MS"] = str(t * 1000)
        if 0 < t <= 1800:
            out["CLAUDE_STREAM_IDLE_TIMEOUT_MS"] = str(max(300_000, t * 1000))
        else:
            out.update(CLAUDE_ENABLE_STREAM_WATCHDOG="0", CLAUDE_ENABLE_BYTE_WATCHDOG="0", API_FORCE_IDLE_TIMEOUT="0")
    if c["endpoint"] or c["stall_given"]:
        # The harness ends a sub-agent without a stream event for this long (default 10 minutes): a request
        # that waits for the one slot of a server is silent for longer. The pipeline's own rule is the bound.
        out["CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS"] = str(int(c["stall"] * 60_000))
    return out


def claude_env(c: dict) -> tuple[dict, list[str]]:
    """(variables to set, variables to take out) for Claude Code."""
    e = {"CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS": "0"}     # `claude -p` otherwise drops background work after 10 minutes
    if c["slots"]:
        e["CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS"] = str(c["slots"])   # it refuses the surplus spawn, it never queues
    if c["serial"]:
        # One model request at a time: a spawn blocks until its sub-agent has returned, and the
        # tool calls of one message run one after the other (probes E3 and 9, each tested alone).
        e.update(CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS="1", CLAUDE_CODE_MAX_TOOL_USE_CONCURRENCY="1",
                 CLAUDE_CODE_DISABLE_BACKGROUND_TASKS="1")
    if c["retries"] is not None:
        e["CLAUDE_CODE_MAX_RETRIES"] = str(c["retries"])
    e.update(claude_timeouts(c))
    if not c["endpoint"]:
        return e, []
    e.update({
        "ANTHROPIC_BASE_URL": c["endpoint"],
        "ANTHROPIC_AUTH_TOKEN": c["key"] or "none",
        "ANTHROPIC_MODEL": c["model_id"],
        "ANTHROPIC_DEFAULT_OPUS_MODEL": c["model_id"],
        # The agent definitions say `model: sonnet` (ADR 0018): the alias is the sub-agent model here.
        "ANTHROPIC_DEFAULT_SONNET_MODEL": c["sub_id"],
        "ANTHROPIC_DEFAULT_HAIKU_MODEL": c["sub_id"],
        "CLAUDE_CODE_MAX_CONTEXT_TOKENS": str(c["context"]),
        "CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS": "1",
        "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
        "CLAUDE_CONFIG_DIR": str(c["state"] / "claude"),
    })
    window = c["compact"] or c["context"]
    if window >= 100_000:                                  # the harness ignores a smaller value
        e["CLAUDE_CODE_AUTO_COMPACT_WINDOW"] = str(window)
    if c["output"]:
        e["CLAUDE_CODE_MAX_OUTPUT_TOKENS"] = str(c["output"])
    if c["strict"]:
        e.update(CLAUDE_CODE_EFFORT_LEVEL="unset", MAX_THINKING_TOKENS="0")
    return e, ["ANTHROPIC_API_KEY", "CLAUDE_CODE_OAUTH_TOKEN", "CTIPILOT_ENDPOINT_KEY"]


def claude_command(c: dict, message: str) -> list[str]:
    cmd = [c["bin"], "-p", message, "--dangerously-skip-permissions", "--output-format", "stream-json", "--verbose"]
    if c["endpoint"]:
        # Every streamed token becomes a line of output, so a slow answer is a sign of life for the
        # watchdog. The lines count and are not kept (PARTIAL): the log holds the whole messages.
        cmd.append("--include-partial-messages")
    if c["search_off"]:
        cmd += ["--disallowedTools", "WebSearch"]          # tied to Anthropic's backend, a local server has none
    if c["endpoint"]:
        # WebFetch asks claude.ai about each host first. A settings key, not a variable.
        cmd += ["--settings", json.dumps({"skipWebFetchPreflight": True})]
    return cmd


def opencode_config(c: dict) -> dict:
    """The deployment part of OpenCode's configuration, for OPENCODE_CONFIG_CONTENT.
    It merges over the tracked opencode.jsonc (the platform part), and its
    lists are added behind that file's lists. The key is a reference to our
    variable, never its value. The policies make `local` the only provider:
    without one OpenCode falls back to a hosted model of its maker."""
    silent = False if c["timeout"] == 0 else c["timeout"] * 1000
    variant = f"#{c['effort']}" if c["effort"] else ""

    def model(name: str) -> dict:
        m = {"name": name, "limit": {"context": c["context"], "output": c["output"] or min(32_000, max(1024, c["context"] // 4))}}
        if c["effort"]:
            m["variants"] = [{"id": c["effort"], "body": {"reasoning_effort": c["effort"]}}]
        return m
    models = {c["model_id"]: model(c["model_name"])}
    conf: dict = {"model": f"{PROVIDER}/{c['model_id']}{variant}"}
    if c["sub_id"] != c["model_id"]:
        models[c["sub_id"]] = model(c["sub_name"])
        conf["agents"] = {a: {"model": f"{PROVIDER}/{c['sub_id']}{variant}"} for a in ("cti-research", "cti-verification")}
    settings_ = {"baseURL": c["endpoint"] + "/v1", "headerTimeout": silent, "chunkTimeout": silent}
    if c["key"]:
        settings_["apiKey"] = "{env:CTIPILOT_ENDPOINT_KEY}"
    conf["providers"] = {PROVIDER: {"name": "Local model server", "package": c["package"], "settings": settings_, "models": models}}
    conf["policies"] = [{"action": "provider.use", "resource": "*", "effect": "deny"},
                        {"action": "provider.use", "resource": PROVIDER, "effect": "allow"}]
    if c["search_provider"]:
        # The tracked files offer no `websearch` tool. tools/harness_files.py says which rules switch it on.
        conf["websearch"] = {"provider": c["search_provider"]}
        rules = c.get("search_rules") or {}
        conf["permissions"] = conf.get("permissions", []) + list(rules.get("permissions") or [])
        for agent, block in (rules.get("agents") or {}).items():
            conf.setdefault("agents", {}).setdefault(agent, {}).update(block)
    else:
        # Off three ways: no provider, the tool out of the main agent's list, and a policy that an
        # agent file's own allow rule cannot lift.
        conf["websearch"] = False
        conf["permissions"] = [{"action": "websearch", "resource": "*", "effect": "deny"}]
        conf["policies"] += [{"action": "websearch.use", "resource": "*", "effect": "deny"},
                             {"action": "tool.use", "resource": "websearch:*", "effect": "deny"}]
    return conf


def search_rules(checkout: Path, env: dict) -> dict:
    """The rules that offer OpenCode's `websearch` tool to the main agent and to the sub-agents whose
    definition names WebSearch: `python3 tools/harness_files.py --websearch-config` owns them."""
    p = subprocess.run([PY, _tool(checkout, "harness_files.py"), "--websearch-config"], cwd=checkout, env=tool_env(env),
                       capture_output=True, text=True, stdin=subprocess.DEVNULL)
    try:
        rules = json.loads(p.stdout)
        assert p.returncode == 0 and isinstance(rules, dict)
    except (ValueError, AssertionError):
        raise Refuse("CTIPILOT_OPENCODE_SEARCH_PROVIDER is set, and `python3 tools/harness_files.py --websearch-config` "
                     f"gave no rules (exit {p.returncode}): {mask((p.stderr or p.stdout).strip()[:300], env)}") from None
    return rules


def opencode_env(c: dict, env: dict) -> tuple[dict, list[str]]:
    base = c["state"] / "opencode"
    e = {"HOME": str(base / "home"), "XDG_DATA_HOME": str(base / "data"), "XDG_CONFIG_HOME": str(base / "config"),
         "XDG_CACHE_HOME": str(base / "cache"), "XDG_STATE_HOME": str(base / "state"),
         "OPENCODE_DISABLE_AUTOUPDATE": "1", "OPENCODE_DISABLE_MODELS_FETCH": "1",
         "OPENCODE_CONFIG_CONTENT": json.dumps(opencode_config(c), separators=(",", ":"))}
    # HOME moves, and the agents' shell calls must still find what lives under the real one:
    # the packages pip installed for this user, and git's own configuration.
    try:
        e["PYTHONUSERBASE"] = env.get("PYTHONUSERBASE") or site.getuserbase()
    except Exception:  # noqa: BLE001
        pass
    gitconfig = Path(env.get("HOME") or Path.home()) / ".gitconfig"
    if not env.get("GIT_CONFIG_GLOBAL") and gitconfig.is_file():
        e["GIT_CONFIG_GLOBAL"] = str(gitconfig)
    return e, []


def opencode_command(c: dict, message: str) -> list[str]:
    variant = f"#{c['effort']}" if c["effort"] else ""
    return [c["bin"], "--standalone", "run", "--auto", "--model", f"{PROVIDER}/{c['model_id']}{variant}",
            "--format", "json", message]


def child_env(c: dict, env: dict, identity: tuple[str, str]) -> tuple[dict, dict, list[str]]:
    """(the harness's whole environment, what the launcher set in it, what it took out)."""
    sets, drop = claude_env(c) if c["harness"] == "claude" else opencode_env(c, env)
    if c["endpoint"]:
        # The run record trusts these (tools/run_record.py), so they are what the harness was given.
        sets.update(CTIPILOT_HARNESS=HARNESS_LABEL[c["harness"]], CTIPILOT_MODEL_NAME=c["model_name"],
                    CTIPILOT_MODEL_ID=c["model_id"], CTIPILOT_SUBAGENT_MODEL_NAME=c["sub_name"],
                    CTIPILOT_SUBAGENT_MODEL_ID=c["sub_id"])
    for value, what in zip(identity, ("NAME", "EMAIL")):
        if value:                                         # a commit an agent makes by hand carries it too
            sets[f"GIT_AUTHOR_{what}"] = sets[f"GIT_COMMITTER_{what}"] = value
    drop = [k for k in (*drop, *NOT_FOR_CHILD) if k in env]
    full = {k: v for k, v in env.items() if k not in drop}
    full.update(sets)
    return full, sets, drop


def link_memory(checkout: Path, config_dir: Path) -> None:
    """.claude/hooks/setup-memory.sh links the harness's memory directory to
    .claude/memory under ~/.claude. With CLAUDE_CONFIG_DIR moved, the same
    link is needed there, or what the session remembers never reaches a commit."""
    try:
        target = checkout / ".claude" / "memory"
        if not target.is_dir():
            return
        slot = config_dir / "projects" / re.sub(r"[/_.]", "-", str(checkout)) / "memory"
        if slot.is_symlink() and os.readlink(slot) == str(target):
            return
        slot.parent.mkdir(parents=True, exist_ok=True)
        if slot.is_symlink():
            slot.unlink()
        if not slot.exists():
            slot.symlink_to(target)
    except OSError as exc:
        note(f"the memory link under {config_dir} could not be made ({exc.__class__.__name__}): the session reads and "
             "writes .claude/memory/ directly, as its harness sheet says")


# --------------------------------------------------------------------------- the pipeline's own tools

def tool_env(env: dict) -> dict:
    """A step of the pipeline writes its lines to our stdout, not to the pipeline's file: ours come last."""
    return {k: v for k, v in env.items() if k not in ("CTIPILOT_OUTPUT", CLONE_VAR, LOCK_VAR)}


def merge_env(env: dict) -> dict:
    """The environment of the launcher's own merge: the merge token stands in for the fire's token, which
    the session held. A host that lets the fire's token push fire branches only then keeps an agent off
    the main branch by right, not by rule."""
    own = str(env.get("CTIPILOT_MERGE_TOKEN", "")).strip()
    return {**env, "CTIPILOT_GIT_TOKEN": own} if own else env


def _tool(checkout: Path, name: str) -> str:
    own = checkout / "tools" / name
    return str(own if own.is_file() else TOOLS / name)


def ci(checkout: Path, env: dict, *args: str, limit: int = STEP_MAX, cwd: Path | None = None) -> subprocess.CompletedProcess:
    try:
        return subprocess.run([PY, _tool(checkout, "ci.py"), "--root", str(checkout), *args], cwd=cwd or checkout,
                              env=tool_env(env), capture_output=True, text=True, timeout=limit, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(args, 3, "", f"tools/ci.py {args[0]} did not end within {limit} s")


def git(checkout: Path, *args: str) -> str:
    p = subprocess.run(["git", *args], cwd=checkout, capture_output=True, text=True)
    return p.stdout.strip() if p.returncode == 0 else ""


def relay(p: subprocess.CompletedProcess, env: dict) -> None:
    """A step's output under ours: indented, so its `key=value` lines are not read as the launcher's."""
    for line in (p.stdout or "").splitlines():
        say("  " + mask(line, env))
    for line in (p.stderr or "").splitlines():
        print("  " + mask(line, env), file=sys.stderr, flush=True)


def keys(text: str) -> dict:
    return dict(ln.split("=", 1) for ln in (text or "").splitlines() if re.match(r"^[a-z_]+=", ln))


def said(p: subprocess.CompletedProcess, env: dict) -> str:
    lines = [ln.strip() for ln in ((p.stderr or "") + "\n" + (p.stdout or "")).splitlines() if ln.strip()]
    return mask(" ".join(lines[:3])[:500], env) or f"exit {p.returncode}"


_SETTINGS: dict[tuple[str, str], str] = {}     # one fire, one answer per key


def setting(checkout: Path, env: dict, key: str) -> str:
    """One git setting in force, as `python3 tools/ci.py config --get <key>` prints it."""
    at = (str(checkout), key)
    if at not in _SETTINGS:
        p = ci(checkout, env, "config", "--get", key, limit=60)
        if p.returncode != 0:
            return ""
        _SETTINGS[at] = p.stdout.strip()
    return _SETTINGS[at]


# --------------------------------------------------------------------------- pre-flight

def pinned(checkout: Path, harness: str) -> str:
    """The version the platform was tested with. For OpenCode the generator of its layer says it
    (`OPENCODE_VERSION` in tools/harness_files.py), so one line moves with an update."""
    if harness == "opencode":
        try:
            m = re.search(r'^OPENCODE_VERSION\s*=\s*"([0-9.]+)"', Path(_tool(checkout, "harness_files.py")).read_text(encoding="utf-8"), re.M)
            if m:
                return m.group(1)
        except OSError:
            pass
    return PINNED[harness]


def harness_version(c: dict, cenv: dict, checkout: Path) -> None:
    """The executable and its version, before the checkout is touched."""
    path = shutil.which(c["bin"], path=cenv.get("PATH"))
    if not path:
        raise Refuse(f"the harness `{c['bin']}` is not installed or not on PATH (CTIPILOT_HARNESS_BIN names another "
                     "executable)")
    c["bin"] = path
    v = _harness(c, cenv, checkout, "--version")
    m = re.search(r"(\d+)\.(\d+)\.(\d+)", v.stdout + v.stderr)
    version, pin = (m.group(0) if m else ""), pinned(checkout, c["harness"])
    if c["harness"] == "opencode":
        if not m:
            raise Refuse(f"`{c['bin']} --version` printed no version, so OpenCode 1 cannot be ruled out. This platform "
                         f"needs OpenCode 2 (npm `@opencode/cli`, tested with {pin}). The package `opencode-ai` is OpenCode 1")
        if m.group(1) != "2":
            raise Refuse(f"`{c['bin']}` is OpenCode {version}. This platform needs OpenCode 2 (npm `@opencode/cli`, tested "
                         f"with {pin}): OpenCode 1 (npm `opencode-ai`) cannot read the agent files or the configuration")
    if version != pin:
        note(f"WARNING: {c['harness']} is version {version or 'unknown'}, and {pin} is {PIN_NOTE}. "
             "The fire goes on. Flags, variables and the agent files may behave differently")


def _harness(c: dict, cenv: dict, checkout: Path, *args: str) -> subprocess.CompletedProcess:
    try:
        return subprocess.run([c["bin"], *args], cwd=checkout, env=cenv, capture_output=True, text=True, timeout=120,
                              stdin=subprocess.DEVNULL)
    except (subprocess.TimeoutExpired, OSError) as exc:
        return subprocess.CompletedProcess(args, 1, "", f"{exc.__class__.__name__}")


def opencode_layer(c: dict, cenv: dict, checkout: Path, env: dict) -> None:
    """Under OpenCode, on the synced checkout: the generated layer matches its sources
    (`python3 tools/harness_files.py --check --quiet`), and OpenCode itself lists both sub-agents."""
    if (checkout / "tools" / "harness_files.py").is_file():
        p = subprocess.run([PY, str(checkout / "tools" / "harness_files.py"), "--check", "--quiet"], cwd=checkout,
                           env=tool_env(env), capture_output=True, text=True, stdin=subprocess.DEVNULL)
        if p.returncode != 0:
            relay(p, env)
            raise Refuse(f"the OpenCode layer does not match its sources (`python3 tools/harness_files.py --check` exits "
                         f"{p.returncode}): the sub-agents would run on other text than the definitions. "
                         "`python3 tools/harness_files.py --write` regenerates it, and the change is committed like any other")
    else:
        note("this checkout has no tools/harness_files.py, so the OpenCode layer was not compared with its sources")
    p = _harness(c, cenv, checkout, "--standalone", "debug", "agents")
    try:
        ids = {str(a.get("id")) for a in json.loads(p.stdout) if isinstance(a, dict)}
    except (ValueError, TypeError, AttributeError):
        raise Refuse(f"`{c['bin']} --standalone debug agents` printed no agent list (exit {p.returncode}): "
                     f"{mask((p.stderr or p.stdout).strip()[:300], cenv)}") from None
    missing = [a for a in ("cti-research", "cti-verification") if a not in ids]
    if missing:
        raise Refuse(f"OpenCode loaded no agent {' and no agent '.join(missing)} (it lists {', '.join(sorted(ids)) or 'none'}). "
                     "The files .opencode/agents/*.md are missing, or this version skips them (its stderr says which): "
                     "`python3 tools/harness_files.py --write` generates them")


# --------------------------------------------------------------------------- one fire at a time, and the fresh clone

def take_lock(state: Path, env: dict) -> int:
    """One fire per state directory. The lock is a file lock: it ends with
    the process that holds it, so a dead launcher never blocks the next fire."""
    handed = str(env.get(LOCK_VAR, ""))
    if handed.isdigit():
        try:
            os.fstat(int(handed))
            return int(handed)        # the launcher that made this clone holds it for us
        except OSError:
            pass
    state.mkdir(parents=True, exist_ok=True)
    fd = os.open(state / "fire.lock", os.O_RDWR | os.O_CREAT, 0o600)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        os.close(fd)
        raise Refuse(f"another fire is running with the state directory {state}: one fire at a time. A timer that "
                     "fires again while a fire runs is normal with slow inference, and this start is skipped") from None
    return fd


def _clean_address(url: str, env: dict, var: str) -> str:
    """An http(s) address without what stands before its `@`: a runner's own
    remote often carries its token there, and a clone would write it down."""
    parts = urlsplit(url)
    if parts.scheme in ("http", "https") and "@" in parts.netloc:
        if not env.get("CTIPILOT_GIT_TOKEN"):
            raise Refuse(f"the address of the remote carries a user or a password. Give the token in CTIPILOT_GIT_TOKEN "
                         f"and the address without it in {var}")
        return url.replace(parts.netloc, parts.netloc.rsplit("@", 1)[1], 1)
    return url


def fresh_clone(c: dict, env: dict, root: Path, args: list[str], lock: int) -> None:
    """Clone the pull remote into the state directory and run the clone's own
    tools/fire.sh there. It never returns: the clone's launcher takes over,
    with the code of the main branch, as a cloud fire has it."""
    clones = c["state"] / "clones"
    clones.mkdir(parents=True, exist_ok=True)
    for old in sorted((d for d in clones.iterdir() if d.is_dir()), key=lambda d: d.name)[:-KEEP_CLONES]:
        shutil.rmtree(old, ignore_errors=True)
    main = setting(root, env, "main_branch") or "main"
    remotes = []
    for key, var in (("pull_remote", "CTIPILOT_PULL_REMOTE"), ("push_remote", "CTIPILOT_PUSH_REMOTE")):
        name = setting(root, env, key)
        url = git(root, "remote", "get-url", *(["--push"] if key == "push_remote" else []), name)
        remotes.append((name if url else "", _clean_address(url or str(env.get(var) or name), env, var)))
    (pull_name, pull_url), (push_name, push_url) = remotes
    dest = clones / f"{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}-{c['harness']}-{c['prompt']}"
    say(f"fire: fresh clone of {mask(pull_url, env)} ({main}) into {dest}")
    p = ci(root, env, "git", "--", "clone", "--quiet", "--branch", main, *(["--origin", pull_name] if pull_name else []),
           pull_url, str(dest), cwd=clones)
    if p.returncode != 0:
        shutil.rmtree(dest, ignore_errors=True)
        raise Remote(f"the clone failed: {said(p, env)}. Check CTIPILOT_PULL_REMOTE, CTIPILOT_MAIN_BRANCH and, for an "
                     "http(s) remote, CTIPILOT_GIT_TOKEN")
    if push_name and push_name != pull_name:
        git(dest, "remote", "add", push_name, push_url)
    script = dest / "tools" / "fire.sh"
    if not script.is_file():
        shutil.rmtree(dest, ignore_errors=True)
        raise Refuse(f"the branch {main} of the remote holds no tools/fire.sh: the launcher is not merged there yet. "
                     "Run without --fresh in a checkout that has it")
    bash = shutil.which("bash")
    if not bash:
        raise Refuse("bash is not installed: tools/fire.sh needs it")
    os.set_inheritable(lock, True)
    env2 = {k: v for k, v in env.items() if k not in ("CTIPILOT_FRESH", "CTIPILOT_ENV_FILE")}
    env2.update({CLONE_VAR: str(dest), LOCK_VAR: str(lock)})
    sys.stdout.flush()
    sys.stderr.flush()
    os.chdir(dest)
    os.execve(bash, [bash, str(script), *args], env2)


# --------------------------------------------------------------------------- the session and its watchdog

def newest_change(paths: list[Path]) -> float:
    """The newest modification time of any file or directory below `paths`."""
    newest, stack = 0.0, [str(p) for p in paths]
    while stack:
        top = stack.pop()
        try:
            st = os.lstat(top)
        except OSError:
            continue
        newest = max(newest, st.st_mtime)
        if not stat.S_ISDIR(st.st_mode):
            continue
        try:
            with os.scandir(top) as entries:
                for e in entries:
                    try:
                        if e.is_dir(follow_symlinks=False):
                            stack.append(e.path)
                        else:
                            newest = max(newest, e.stat(follow_symlinks=False).st_mtime)
                    except OSError:
                        pass
        except OSError:
            pass
    return newest


def stop(proc: subprocess.Popen, harness: str) -> None:
    """End a harness the clean way: the signal to its own process (it stops
    its sub-agents and shell commands itself), a grace period, then SIGKILL
    for the process and its group. Under Claude Code a shell command survives
    the SIGKILL in a session of its own: only the container bounds that."""
    try:
        proc.send_signal(STOP_SIGNAL[harness])
    except (ProcessLookupError, OSError):
        return
    try:
        proc.wait(timeout=GRACE_SECONDS)
    except subprocess.TimeoutExpired:
        note(f"the harness did not end within {GRACE_SECONDS:g} s of the signal: SIGKILL")
        for kill in (lambda: os.killpg(proc.pid, signal.SIGKILL), proc.kill):
            try:
                kill()
            except (ProcessLookupError, PermissionError, OSError):
                pass
        proc.wait()


def session(c: dict, cmd: list[str], cenv: dict, checkout: Path, watch: list[Path], logs: tuple[Path, Path],
            env: dict) -> tuple[int, bool, bool, float]:
    """Run the harness and watch it. (exit code, stalled, interrupted, idle
    seconds at the end). Its output goes to the two log files, with the value
    of every key variable replaced."""
    hide = sorted(secret_values({**env, **cenv}), key=len, reverse=True)
    last = [time.time()]

    def pump(src, path: Path) -> None:
        with open(path, "ab") as dst:
            for line in iter(src.readline, b""):
                last[0] = time.time()
                if PARTIAL in line[:200].replace(b" ", b""):
                    continue           # a sign of life, and nothing the log needs
                for value in hide:
                    line = line.replace(value.encode(), b"***")
                dst.write(line)
                dst.flush()
        src.close()

    got, armed = [], [False]

    def told(signum, frame):  # noqa: ARG001
        got.append(signal.Signals(signum).name)
        if armed[0]:               # only while the loop below waits: never inside a step that ends the harness
            armed[0] = False
            raise Stop(got[0])
    # The handlers stand before the harness starts: a stop that comes in between must not leave it running.
    main_thread = threading.current_thread() is threading.main_thread()
    saved = {s: signal.signal(s, told) for s in (signal.SIGTERM, signal.SIGINT)} if main_thread else {}
    proc, threads = None, []
    started, stalled, interrupted, idle = time.time(), False, False, 0.0
    try:
        proc = subprocess.Popen(cmd, cwd=checkout, env=cenv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, start_new_session=True)
        threads = [threading.Thread(target=pump, args=(src, path), daemon=True) for src, path in zip((proc.stdout, proc.stderr), logs)]
        for t in threads:
            t.start()
        try:
            armed[0] = True
            if got:
                armed[0] = False
                raise Stop(got[0])
            while True:
                try:
                    proc.wait(timeout=POLL_SECONDS)
                    break
                except subprocess.TimeoutExpired:
                    pass
                now = time.time()
                idle = now - min(now, max(started, last[0], newest_change(watch)))
                if idle > c["window"]:
                    armed[0] = False
                    stalled = True
                    note(f"STALLED: no file under {', '.join(WATCHED)}, no transcript and no output of the harness changed for "
                         f"{idle / 60:.0f} min (the window is {c['window'] / 60:g} min, CTIPILOT_STALL_MINUTES plus "
                         f"{MARGIN_MINUTES:g}). Ending the harness: {STOP_SIGNAL[c['harness']].name}, then SIGKILL after {GRACE_SECONDS:g} s")
                    stop(proc, c["harness"])
                    break
        except Stop as exc:
            interrupted = True
            note(f"the launcher got {exc}: ending the harness the same way")
            stop(proc, c["harness"])
        finally:
            armed[0] = False
    finally:
        if proc is not None:
            try:                   # whatever the session left in its group does not outlive it
                os.killpg(proc.pid, signal.SIGKILL)
            except (ProcessLookupError, PermissionError, OSError):
                pass
            proc.wait()
        for t in threads:
            t.join(timeout=10)
        for s, handler in saved.items():
            signal.signal(s, handler)
    if got and not interrupted:    # it came while the harness was being ended for another reason
        interrupted = True
    return proc.returncode, stalled, interrupted, idle


# --------------------------------------------------------------------------- the verdict

def find_record(checkout: Path, base: str) -> tuple[str, str]:
    """(run id, commit) of the newest run record that a commit of this fire
    added. The fire's own commits are those the reflog of this checkout calls
    a commit: what a merge or a fast-forward of the main branch brought is
    another fire's. Without a reflog, the first-parent commits since `base`
    that are no merge. Empty without a record."""
    since = set(git(checkout, "rev-list", f"{base}..HEAD").split())
    log = git(checkout, "reflog", "show", "HEAD", "--format=%H %gs").splitlines()
    if log:
        made = [ln.split(" ", 1)[0] for ln in log if re.match(r"^[0-9a-f]+ commit(?: \(amend\)| \(initial\))?:", ln)]
        own = [sha for sha in dict.fromkeys(made) if sha in since]
        out = git(checkout, "show", "--diff-filter=A", "--name-only", "--format=", *own, "--", "runs/") if own else ""
    else:
        out = git(checkout, "log", "--first-parent", "--no-merges", "--diff-filter=A", "--name-only", "--format=", f"{base}..HEAD", "--", "runs/")
    found = sorted(m.group(1) for m in (RUN_RE.match(ln.strip()) for ln in out.splitlines()) if m)
    if not found:
        return "", ""
    rel = f"runs/{found[-1][:10]}/{found[-1]}.md"
    return found[-1], git(checkout, "log", "--diff-filter=A", "--format=%H", "-1", "--", rel)


def on_remote(checkout: Path, env: dict, branch: str, commit: str) -> bool | None:
    """Whether the push remote has the commit: on the fire branch, or on the
    main branch when a merge job was faster. None when the remote did not answer."""
    remote = setting(checkout, env, "push_remote")
    p = ci(checkout, env, "git", "--", "ls-remote", "--heads", remote, f"refs/heads/{branch}", limit=180)
    if p.returncode != 0:
        note(f"the remote did not answer: {said(p, env)}")
        return None
    tip = p.stdout.split()[0] if p.stdout.strip() else ""
    inside = lambda a, b: subprocess.run(["git", "merge-base", "--is-ancestor", a, b], cwd=checkout,  # noqa: E731
                                         capture_output=True).returncode == 0
    if tip and inside(commit, tip):
        return True
    if ci(checkout, env, "sync", "--fetch-only", limit=STEP_MAX).returncode != 0:
        return None if not tip else False
    return inside(commit, setting(checkout, env, "push_ref"))


def leaked(checkout: Path, env: dict, cenv: dict, base: str) -> list[str]:
    """Variables whose value stands in a commit the merge would publish. The
    fire's own `publish_run.py push` checks the same before it pushes: this
    covers a commit an agent made by hand. Names only, never a value."""
    known = secret_values({**env, **cenv}, LEAK_MIN)
    if not known:
        return []
    ref = setting(checkout, env, "push_ref")
    p = subprocess.run(["git", "log", "-p", "--format=%B", "HEAD", "--not", ref], cwd=checkout, capture_output=True)
    if p.returncode != 0:      # the main branch of the push remote was never fetched here: the fire's own commits
        p = subprocess.run(["git", "log", "-p", "--format=%B", f"{base}..HEAD"], cwd=checkout, capture_output=True)
    return sorted({name for value, name in known.items() if value.encode() in p.stdout})


def merge_after_session(checkout: Path, env: dict, branch: str, run_id: str) -> tuple[int, bool]:
    """Publish mode `merge`, the sequence of tools/ci.py: merge the local
    branch, let `publish_run.py live` record the status on the fire branch,
    merge that. (exit code of the first merge, whether the main branch changed)."""
    first = ci(checkout, merge_env(env), "merge", "--local", "--", branch)
    relay(first, env)
    if first.returncode != 0:
        return first.returncode, False
    got = keys(first.stdout)
    changed = got.get("main_changed") == "true"
    merged = [r for r in got.get("runs", "").split(",") if r]
    if not merged:               # no run record went to the main branch with this merge: nothing to record
        return 0, changed
    run_id = run_id if run_id in merged else merged[-1]
    live = None
    for _ in range(2):           # a first call that misses exits 3, and the second call is final
        try:
            live = subprocess.run([PY, _tool(checkout, "publish_run.py"), run_id, "live", "--root", str(checkout)], cwd=checkout,
                                  env=tool_env(env), capture_output=True, text=True, timeout=LIVE_MAX, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            live = subprocess.CompletedProcess([], 1, "", f"publish_run.py live did not end within {LIVE_MAX} s")
        relay(live, env)
        if live.returncode != 3:
            break
    second = ci(checkout, merge_env(env), "merge", "--local", "--", branch)
    relay(second, env)
    if live.returncode != 0 or second.returncode != 0:
        note(f"WARNING: the run record is on the main branch, and its publish status was not amended there "
             f"(live exit {live.returncode}, second merge exit {second.returncode}). `python3 tools/publish_run.py {run_id} live` "
             f"and `python3 tools/ci.py merge --local -- {branch}` in the checkout finish it")
    return 0, changed or keys(second.stdout).get("main_changed") == "true"


def finish(env: dict, fire: str, run_id: str = "", branch: str = "", stalled: bool = False, harness_exit: str = "",
           log: str = "", main_changed: bool = False) -> None:
    """The lines a pipeline reads: the last of stdout, and the output file."""
    lines = [f"fire={fire}", f"run_id={run_id}", f"branch={branch}", f"stalled={'true' if stalled else 'false'}",
             f"harness_exit={harness_exit}", f"log={log}", f"main_changed={'true' if main_changed else 'false'}"]
    text = mask("\n".join(lines), env)
    say(text)
    path = env.get("CTIPILOT_OUTPUT")
    if path:
        try:
            with open(path, "a", encoding="utf-8") as f:
                f.write(text + "\n")
        except OSError as exc:
            note(f"the result lines could not be written to the file CTIPILOT_OUTPUT names ({exc.__class__.__name__})")


# --------------------------------------------------------------------------- main

def parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="fire.sh", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("harness", nargs="?", choices=HARNESSES, help="the harness that runs the session")
    ap.add_argument("prompt", nargs="?", choices=sorted(START), help="the routine: its prompt is prompts/<name>.md")
    ap.add_argument("--fresh", action="store_true", help="clone the pull remote first and run the fire in that clone (a timer does)")
    ap.add_argument("--dry-run", action="store_true",
                    help="do everything up to the start of the harness, print the command, the variables and the kick-off message")
    ap.add_argument("--env-file", metavar="FILE", help="KEY=value lines, the environment wins (else CTIPILOT_ENV_FILE)")
    ap.add_argument("--check-container", action="store_true", help="say whether this is a container, and exit 0 or 2")
    ap.add_argument("--root", help=argparse.SUPPRESS)  # tests only
    return ap


def plan(c: dict, env: dict, cenv: dict, sets: dict, dropped: list[str], cmd: list[str], message: str) -> None:
    hidden = {**env, **cenv}
    shown = [("<kick-off message>" if part == message else part) for part in cmd]
    say("fire: the command")
    say("  " + mask(" ".join(json.dumps(p) if re.search(r"[\s\"'{}]", p) else p for p in shown), hidden) + " < /dev/null")
    say("fire: variables set for the harness")
    secret = set(secret_values(hidden).values())
    for key in sorted(sets):
        value = "*** (a key, not shown)" if key in secret and len(str(sets[key])) >= MASK_MIN else mask(str(sets[key]), hidden)
        say(f"  {key}={value}")
    if dropped:
        say("fire: variables taken out for the harness: " + ", ".join(sorted(dropped)))
    say("fire: the kick-off message")
    for line in message.splitlines():
        say("  | " + line)


def run(a: argparse.Namespace, root: Path, env: dict) -> int:
    need_container(env)                   # first: outside a container not even a settings file is read
    file = a.env_file or str(env.get("CTIPILOT_ENV_FILE", "")).strip()
    if file:
        for key, value in read_env_file(file, root).items():
            if not env.get(key):          # the environment wins
                env[key] = value
    _SETTINGS.clear()
    c = settings(env, a.harness, a.prompt, root)
    if c["harness"] == "claude" and _uid() == 0:
        raise Refuse("Claude Code refuses `--dangerously-skip-permissions` for root (\"cannot be used with root/sudo "
                     "privileges\"): start the container as another user (docker run --user, USER in the image)")
    if shutil.which("git") is None:
        raise Refuse("git is not installed")
    if root == c["state"] or root in c["state"].parents:
        raise Refuse(f"the state directory {c['state']} lies inside the checkout: logs and harness state would be "
                     "committed. Set CTIPILOT_STATE_DIR to a directory outside")
    if c["serial"] and c["harness"] == "opencode":
        note("WARNING: CTIPILOT_SERIAL has no effect under OpenCode (it has no such switch): the server has to queue")
    show(c, env)
    lock = take_lock(c["state"], env)
    clone = str(env.get(CLONE_VAR, "")) == str(root)
    code = 2
    try:
        conf = ci(root, env, "config", limit=60)
        say("fire: git settings (python3 tools/ci.py config)")
        relay(conf, env)
        if conf.returncode != 0:
            raise Refuse(f"a git setting cannot be used: {said(conf, env)}")
        if (a.fresh or c["fresh"]) and not clone:
            fresh_clone(c, env, root, [c["harness"], c["prompt"], *(["--dry-run"] if a.dry_run else [])], lock)
        code = fire(a, c, root, env)
        return code
    finally:
        try:
            os.close(lock)
        except OSError:
            pass
        if clone:
            if code == 0 or not c.get("started"):      # published, or nothing ran in it
                os.chdir(c["state"])
                shutil.rmtree(root, ignore_errors=True)
            else:
                note(f"the clone is kept for a person to read: {root}")


def fire(a: argparse.Namespace, c: dict, root: Path, env: dict) -> int:
    publish = setting(root, env, "publish")
    changed = git(root, "status", "--porcelain", "--untracked-files=all").splitlines()
    if changed:
        raise Refuse(f"the checkout holds {len(changed)} changed or new file(s) that no commit has "
                     f"({', '.join(ln[3:] for ln in changed[:4])}{' …' if len(changed) > 4 else ''}): a fire would publish "
                     "them as its own. They may be the work of a fire that died: read them, then commit or remove them, "
                     "or start with --fresh, which leaves this checkout alone")
    identity = (setting(root, env, "commit_name"), setting(root, env, "commit_email"))
    cenv, sets, dropped = child_env(c, env, identity)
    for key in ("HOME", "XDG_DATA_HOME", "XDG_CONFIG_HOME", "XDG_CACHE_HOME", "XDG_STATE_HOME", "CLAUDE_CONFIG_DIR"):
        if key in sets:
            Path(sets[key]).mkdir(parents=True, exist_ok=True)
    harness_version(c, cenv, root)

    stamp = datetime.now(timezone.utc)
    # A name to the second: a second start in the same second (a retry, a test) takes the next free name.
    prefix, name = setting(root, env, "branch_prefix"), f"{RECORD_KIND[c['prompt']]}-{stamp:%Y%m%dt%H%M%Sz}"
    taken = next(n for n in range(1, 100) if not git(root, "rev-parse", "-q", "--verify",
                                                     f"refs/heads/{prefix}{name}{'' if n == 1 else f'-{n}'}"))
    p = ci(root, env, "prepare", "--branch", name if taken == 1 else f"{name}-{taken}",
           *(["--full"] if c["prompt"] == "quality-audit" else []))
    relay(p, env)
    if p.returncode != 0:
        raise (Remote if p.returncode == 3 else Refuse)(f"the checkout could not be made fit for a fire: {said(p, env)}")
    prepared = keys(p.stdout)
    branch = prepared.get("branch", "")
    p = ci(root, env, "sync")
    relay(p, env)
    if p.returncode == 3:
        raise Remote(f"the main branch could not be fetched: {said(p, env)}")
    if p.returncode == 2:
        raise Refuse(f"the main branch could not be merged into the checkout: {said(p, env)}")
    if p.returncode == 1:
        note("the main branch was fetched and not merged (a conflict, the merge is undone): the fire goes on, and its "
             "own sync at the publish step meets the same conflict")
    base = git(root, "rev-parse", "HEAD")
    ahead = git(root, "rev-list", "--count", f"{prepared.get('main_ref') or setting(root, env, 'main_ref')}..HEAD")
    if ahead not in ("", "0"):
        note(f"this checkout carries {ahead} commit(s) that the main branch lacks: the fire builds on them, and a merge "
             "brings them along. --fresh starts from the main branch alone")

    if c["harness"] == "opencode":
        if c["search_provider"]:      # the rules of the synced checkout
            c["search_rules"] = search_rules(root, env)
            cenv, sets, dropped = child_env(c, env, identity)
        opencode_layer(c, cenv, root, env)
    message = kickoff(c, publish)
    cmd = claude_command(c, message) if c["harness"] == "claude" else opencode_command(c, message)
    plan(c, env, cenv, sets, dropped, cmd, message)
    if a.dry_run:
        say("fire: dry run, the harness was not started")
        finish(env, "dry-run", branch=branch)
        return 0

    # Where a sign of life shows: the fire's own folders, and the harness's transcripts.
    watch = [root / d for d in WATCHED]
    if c["harness"] == "claude":
        config = Path(cenv.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
        own = config / "projects" / re.sub(r"[/_.]", "-", str(root))
        watch.append(own if "CLAUDE_CONFIG_DIR" not in sets and own.is_dir() else config / "projects")
        if "CLAUDE_CONFIG_DIR" in sets:
            link_memory(root, config)
    else:
        watch.append(Path(sets["XDG_DATA_HOME"]) / "opencode")
    logdir = c["state"] / "logs"
    logdir.mkdir(parents=True, exist_ok=True)
    for old in sorted(logdir.iterdir(), key=lambda f: f.name)[:-80]:
        old.unlink(missing_ok=True)
    name = f"{stamp:%Y%m%dT%H%M%SZ}-{c['harness']}-{c['prompt']}"
    logs = (logdir / f"{name}.out.jsonl", logdir / f"{name}.err.log")
    say(f"fire: starting {c['harness']} on {branch}, output in {logs[0]}")
    c["started"] = True
    rc, stalled, interrupted, idle = session(c, cmd, cenv, root, watch, logs, env)
    say(f"fire: the harness ended with exit {rc}" + (" (ended by the watchdog)" if stalled else ""))

    # The verdict, by what is on disk.
    branch = git(root, "branch", "--show-current") or branch
    run_id, commit = find_record(root, base)
    out = dict(run_id=run_id, branch=branch, stalled=stalled, harness_exit=str(rc), log=str(logs[0]))
    left = git(root, "status", "--porcelain", "--untracked-files=all").splitlines()
    if left:
        note(f"{len(left)} changed or new file(s) are in the checkout without a commit. The launcher commits nothing "
             f"for a fire: the tree is left as it is ({root})")
    if not run_id:
        loose = [ln[3:] for ln in left if RUN_RE.match(ln[3:].strip())]
        note("the session ended without a committed run record" + (f" (not committed: {', '.join(loose)})" if loose else "")
             + ". The next fire takes its window from the last record on the main branch, so the gap is caught up")
        finish(env, "stalled" if stalled else "no-record", **out)
        return 130 if interrupted else 4 if stalled else 1
    there = on_remote(root, env, branch, commit)
    if interrupted:
        finish(env, "pushed" if there else "committed", **out)
        return 130
    if publish != "merge":
        if there:
            finish(env, "pushed", **out)
            return 0
        note(f"the run record {run_id} is committed on {branch}, and the remote does not have it"
             + (" (the remote did not answer)" if there is None else "")
             + f". In the checkout: `python3 tools/publish_run.py {run_id} push` pushes it after its key check")
        finish(env, "stalled" if stalled else "committed", **out)
        return 4 if stalled else 3 if there is None else 1
    names = leaked(root, env, cenv, base)
    if names:
        note(f"NOT MERGED: a commit of {branch} holds the value of {', '.join(names)}. Nothing was pushed to the main "
             "branch. Rotate the key, and remove the branch from the remote if it was pushed")
        finish(env, "pushed" if there else "committed", **out)
        return 1
    code, main_changed = merge_after_session(root, env, branch, run_id)
    if code != 0:
        note(f"the merge of {branch} did not go through (exit {code}: 1 a conflict or a red gate, 2 a refused name or an "
             f"incomplete clone, 3 the remote). The branch stays. `python3 tools/ci.py merge --local -- {branch}` tries again")
        finish(env, "pushed" if there else "committed", **out)
        return 3 if code == 3 else 1
    finish(env, "published", main_changed=main_changed, **out)
    return 0


def main(argv: list[str] | None = None) -> int:
    a = parser().parse_args(argv)
    env = dict(os.environ)
    if a.check_container:
        found, what = container(env)
        note(f"container: {'yes' if found else 'no'} ({what})")
        return 0 if found else 2
    if not a.harness or not a.prompt:
        parser().print_usage(sys.stderr)
        note("give the harness and the routine: tools/fire.sh <claude|opencode> <cti-run|quality-audit>")
        return 2
    root = Path(a.root).resolve() if a.root else ROOT
    try:
        return run(a, root, env)
    except Refuse as exc:
        note(mask(str(exc), env))
        finish(env, "refused")
        return exc.code
    except Stop as exc:
        note(f"stopped by {exc}")
        finish(env, "refused")
        return 130


if __name__ == "__main__":
    sys.exit(main())

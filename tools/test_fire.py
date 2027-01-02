#!/usr/bin/env python3
"""Offline self-test for `tools/fire.py` and `tools/fire.sh`, the launcher.

    python3 tools/test_fire.py

Every case builds a bare repository and a clone in a temp directory and puts
stand-in `claude` and `opencode` executables on a temp PATH. No network, no
real harness, no model, and no file of this checkout is touched: the launcher
is always pointed at the temp clone (`--root`). What is pinned:

- Outside a container nothing starts, and under Claude Code nothing starts for root.
- Each harness gets the documented variables and command line, the label
  variables say what the sub-agents really run on, and without an endpoint
  Claude Code gets nothing but the start line.
- No key is in a command line, in the kick-off message, in a log or in an output.
- The watchdog ends a silent session and leaves a working one alone.
- The verdict follows what is on disk and on the remote, never the exit code.
- Publish mode `merge` brings the fire to the main branch after the session.
- A detached, shallow checkout of a CI runner works, and so does `--fresh`.

That an agent's own push of the main branch is refused is tested where the
refusal lives, in tools/test_publish_run.py: the last case here checks that
those cases still exist.
"""
from __future__ import annotations

import contextlib
import fcntl
import io
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

_HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE))
for _name in [k for k in os.environ if k.startswith("CTIPILOT_")]:
    del os.environ[_name]  # a runner's own settings never reach these cases
import fire  # noqa: E402

fire.POLL_SECONDS = 0.05   # the watchdog looks often, so a case takes a second
fire.GRACE_SECONDS = 1.5
if os.geteuid() == 0:  # a cloud or CI container may run the suite as root, where fire.py rightly refuses Claude Code
    fire._uid = lambda: 1000  # the harness here is a stub. The refusal keeps its own case below, which sets 0
KEY = "sk-endpoint-5d1e0c7a9b3f4e6288aa"    # all three made up
TOKEN = "tok-77c0a9e15b3d4f62881e"
SEARCH = "srch-0f9e8d7c6b5a41327788"
SECRETS = (KEY, TOKEN, SEARCH)
WHO = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.org", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.org"}
IDENT = {"CTIPILOT_COMMIT_NAME": "CTI Runner", "CTIPILOT_COMMIT_EMAIL": "cti-runner@example.org"}
RUN = "2026-12-03T0355Z-intel"
RECORD = f"runs/{RUN[:10]}/{RUN}.md"
ENDPOINT = {"CTIPILOT_ENDPOINT": "http://127.0.0.1:18080/v1", "CTIPILOT_ENDPOINT_KEY": KEY, "CTIPILOT_MODEL_ID": "big-local-70b",
            "CTIPILOT_MODEL_NAME": "Big Local 70B", "CTIPILOT_SUBAGENT_MODEL_ID": "small-local-14b",
            "CTIPILOT_SUBAGENT_MODEL_NAME": "Small Local 14B", "CTIPILOT_CONTEXT_TOKENS": "262144"}
LINES = ("fire", "run_id", "branch", "stalled", "harness_exit", "log", "main_changed")

# The stand-in for both harnesses. It writes down how it was called, answers the pre-flight calls, and
# plays one session as STUB_MODE says. A fire's last step is the real tools/publish_run.py.
STUB = r'''#!__PYTHON__
import json, os, pathlib, signal, subprocess, sys, time
argv, name = sys.argv[1:], os.path.basename(sys.argv[0])
with open(os.environ["STUB_CALLS"], "a") as f:
    f.write(json.dumps({"bin": name, "argv": argv, "env": dict(os.environ), "cwd": os.getcwd(), "pid": os.getpid()}) + "\n")
if "--version" in argv:
    print(os.environ.get("STUB_VERSION") or ("2.1.358 (Claude Code)" if name == "claude" else "opencode v2.6.7"))
    sys.exit(0)
if argv[:3] == ["--standalone", "debug", "agents"]:
    print(os.environ.get("STUB_AGENTS") or json.dumps([{"id": i} for i in ("build", "cti-research", "cti-verification")]))
    sys.exit(0)
mode, run = os.environ.get("STUB_MODE", "none"), os.environ.get("STUB_RUN", "__RUN__")
scratch = pathlib.Path(os.environ["STUB_SCRATCH"])
print(json.dumps({"type": "system", "subtype": "init", "mode": mode}), flush=True)

def sh(*a):
    return subprocess.run(a, capture_output=True, text=True)

def record():
    for rel, text in ((f"runs/{run[:10]}/{run}.md", "---\nrun_id: x\npublish_status: pending\n---\n"), (f"work/{run}/gate.log", "log\n")):
        p = pathlib.Path(rel)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

def publish():
    (scratch / "msg.txt").write_text(f"run: {run}\n\n- test\n")
    p = sh(sys.executable, os.path.join(os.environ["STUB_TOOLS"], "publish_run.py"), run, "push", "--root", os.getcwd(),
           "--skip-checks", "--message-file", str(scratch / "msg.txt"))
    print(json.dumps({"type": "tool", "push": p.returncode, "said": (p.stdout + p.stderr)[-600:]}), flush=True)

def by_hand(push):
    sh("git", "add", "runs", "work")
    c = sh("git", "commit", "-q", "-m", f"run: {run}")
    print(json.dumps({"type": "tool", "commit": c.returncode, "said": c.stderr[-300:]}), flush=True)
    if push:
        branch = sh("git", "branch", "--show-current").stdout.strip()
        sh("git", "push", "-q", os.environ["STUB_PUSH_TO"], f"HEAD:refs/heads/{branch}")

if mode == "record":
    record(); publish()
elif mode == "shout":       # an agent that prints every key it can see
    for stream in (sys.stdout, sys.stderr):
        print(" ".join(v for k, v in sorted(os.environ.items()) if k.endswith(("_KEY", "_TOKEN"))), file=stream, flush=True)
    record(); publish()
elif mode == "commit":      # a record that never reached the remote
    record(); by_hand(False)
elif mode == "leak":        # a commit made by hand, with a key in a file
    record()
    pathlib.Path(f"work/{run}/notes.txt").write_text("the remote wants " + os.environ["CTIPILOT_GIT_TOKEN"] + "\n")
    by_hand(True)
elif mode == "ff":          # no record of its own: another fire's record arrives with a fast-forward of the main branch
    other = scratch / "other"
    sh("git", "clone", "-q", os.environ["STUB_REMOTE"], str(other))
    (other / "runs" / "2026-12-02").mkdir(parents=True, exist_ok=True)
    (other / "runs" / "2026-12-02" / "2026-12-02T2355Z-intel.md").write_text("---\nrun_id: b\n---\n")
    for a in (("add", "-A"), ("commit", "-q", "-m", "run: another fire"), ("push", "-q", "origin", "HEAD:trunk")):
        subprocess.run(("git", "-C", str(other)) + a, check=True, capture_output=True)
    sh("git", "fetch", "-q", os.environ["STUB_REMOTE"], "trunk")
    m = sh("git", "merge", "--ff-only", "FETCH_HEAD")
    print(json.dumps({"type": "tool", "merge": m.returncode}), flush=True)
elif mode == "quiet":       # a session that hangs: no output, no file
    time.sleep(120)
elif mode == "stubborn":    # one that does not even end when told to
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    time.sleep(120)
elif mode == "stream":      # one slow answer: a piece of it every 100 ms, no file, no whole message
    end = time.time() + float(os.environ.get("STUB_SECONDS", "3"))
    while time.time() < end:
        print(json.dumps({"type": "stream_event", "event": {"type": "content_block_delta", "delta": {"type": "text_delta", "text": "x"}}},
                         separators=(",", ":") if int(time.time() * 10) % 2 else None), flush=True)
        time.sleep(0.1)
elif mode == "busy":        # slow, and working: a file under work/ every 100 ms, no output
    end = time.time() + float(os.environ.get("STUB_SECONDS", "3"))
    pathlib.Path(f"work/{run}").mkdir(parents=True, exist_ok=True)
    while time.time() < end:
        pathlib.Path(f"work/{run}/S1.progress").write_text(str(time.time()))
        time.sleep(0.1)
sys.exit(int(os.environ.get("STUB_EXIT", "0")))
'''.replace("__PYTHON__", sys.executable).replace("__RUN__", RUN)

# The stand-in for tools/run_record.py behind `publish_run.py live`: it finds the record on the main
# branch and amends the status, as the real one does.
LIVE = f'''import os, pathlib, subprocess, sys
rel = {RECORD!r}
on_main = subprocess.run(["git", "cat-file", "-e", os.environ["STUB_MAIN_REF"] + ":" + rel]).returncode == 0
if not on_main:
    print("publish: pending")
    sys.exit(0)
p = pathlib.Path(rel)
p.write_text(p.read_text().replace("publish_status: pending", "publish_status: ok"))
print("publish: ok (run record on the main branch)")
'''
# The stand-in for tools/harness_files.py: the layer's check, and the rules that switch web search on.
LAYER = '''import json, os, sys
OPENCODE_VERSION = "2.6.7"
if "--websearch-config" in sys.argv:
    allow = [{"action": "websearch", "resource": "*", "effect": "allow"}]
    print(json.dumps({"agents": {"cti-research": {"permissions": allow}, "cti-verification": {"permissions": allow}}, "permissions": allow}))
elif sys.argv[1:] == ["--check", "--quiet"]:
    if os.environ.get("STUB_LAYER"):
        print("drift: .opencode/agents/cti-research.md")
        sys.exit(1)
else:
    sys.exit(2)
'''
LAUNCHER = ("fire.sh", "fire.py", "ci.py", "gitconf.py", "compose_prompts.py", "fork_sync.py", "merge_state.py")


def git(cwd: Path, *args: str, check: bool = True) -> str:
    p = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, env={**os.environ, **WHO})
    if check and p.returncode != 0:
        raise AssertionError(f"git {' '.join(args)} in {cwd.name}: {p.stderr.strip()}")
    return p.stdout.strip()


class World:
    """One made-up deployment: the remote, a clone a fire runs in, the two
    stand-in harnesses, and a state directory outside the clone."""

    def __init__(self, launcher: bool = False):
        self.tmp = Path(tempfile.mkdtemp(prefix="fire-test-")).resolve()
        self.remote_dir = self.tmp / "origin.git"
        git(self.tmp, "init", "-q", "--bare", "-b", "trunk", str(self.remote_dir))
        w = self.tmp / "writer"
        w.mkdir()
        git(w, "init", "-q", "-b", "trunk")
        git(w, "remote", "add", "origin", str(self.remote_dir))
        files = {"README": "x\n", "state/cves_seen.json": '{"last_updated": "2026-12-01", "cves": []}\n',
                 "runs/2026-11-30/2026-11-30T0355Z-intel.md": "---\nrun_id: a\n---\n", "tools/run_record.py": LIVE,
                 "tools/harness_files.py": LAYER,
                 ".gitignore": "__pycache__/\n"}
        for name in LAUNCHER if launcher else ("merge_state.py",):
            files[f"tools/{name}"] = (_HERE / name).read_text(encoding="utf-8")
        for rel, text in files.items():
            (w / rel).parent.mkdir(parents=True, exist_ok=True)
            (w / rel).write_text(text, encoding="utf-8")
        git(w, "add", "-A")
        git(w, "commit", "-q", "-m", "base")
        git(w, "push", "-q", "origin", "trunk")
        self.bin = self.tmp / "bin"
        self.bin.mkdir()
        for name in ("claude", "opencode"):
            (self.bin / name).write_text(STUB, encoding="utf-8")
            (self.bin / name).chmod(0o755)
        for d in ("home", "scratch"):
            (self.tmp / d).mkdir()
        self.state, self.calls_file, self.output = self.tmp / "state", self.tmp / "calls.jsonl", self.tmp / "output.txt"

    def close(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def env(self, **more: str) -> dict:
        """The environment of one fire: a container, the git settings of this world, no key but the made-up ones."""
        keep = {k: v for k, v in os.environ.items() if k in ("TMPDIR", "LANG", "LC_ALL")}
        if os.geteuid() == 0:
            # A cloud or CI container may run the suite as root, where fire.py rightly refuses to start Claude Code. The
            # harness here is a stub, so the fire's processes see an ordinary user. The refusal is tested in process.
            (self.tmp / "nonroot").mkdir(exist_ok=True)
            (self.tmp / "nonroot" / "sitecustomize.py").write_text("import os\nos.geteuid = lambda: 1000\n", encoding="utf-8")
            keep["PYTHONPATH"] = str(self.tmp / "nonroot")
        return {**keep, "PATH": f"{self.bin}{os.pathsep}{os.environ.get('PATH', '')}", "HOME": str(self.tmp / "home"),
                "GIT_CONFIG_NOSYSTEM": "1", "CTIPILOT_CONTAINER": "1", "CTIPILOT_SKIP_INSTALL": "1",
                "CTIPILOT_STATE_DIR": str(self.state), "CTIPILOT_OUTPUT": str(self.output), "CTIPILOT_MAIN_BRANCH": "trunk",
                "CTIPILOT_BRANCH_PREFIX": "fire/", "CTIPILOT_GIT_TOKEN": TOKEN, "CTIPILOT_SEARCH_KEY": SEARCH,
                "CTIPILOT_SEARCH_BACKEND": "searxng", **IDENT, "STUB_CALLS": str(self.calls_file), "STUB_TOOLS": str(_HERE),
                "STUB_SCRATCH": str(self.tmp / "scratch"), "STUB_MAIN_REF": "origin/trunk", "STUB_PUSH_TO": "origin", "STUB_REMOTE": str(self.remote_dir), **more}

    def clone(self, name: str = "clone") -> Path:
        git(self.tmp, "clone", "-q", str(self.remote_dir), str(self.tmp / name))
        return self.tmp / name

    def runner(self, name: str = "runner") -> Path:
        """What a CI runner hands over: one commit deep, no branch checked out."""
        root = self.tmp / name
        git(self.tmp, "clone", "-q", "--depth", "1", "--branch", "trunk", self.remote_dir.as_uri(), str(root))
        git(root, "checkout", "-q", "--detach")
        git(root, "branch", "-q", "-D", "trunk")
        assert git(root, "rev-parse", "--is-shallow-repository") == "true" and not git(root, "branch", "--show-current")
        return root

    def remote(self, *args: str) -> str:
        return git(self.remote_dir, "--git-dir=.", *args)

    def heads(self) -> list[str]:
        return self.remote("for-each-ref", "--format=%(refname:short)", "refs/heads").split()

    def calls(self) -> list[dict]:
        if not self.calls_file.exists():
            return []
        return [json.loads(ln) for ln in self.calls_file.read_text(encoding="utf-8").splitlines()]

    def session(self) -> dict:
        """The one call that started a session (not a pre-flight call)."""
        got = [c for c in self.calls() if "--version" not in c["argv"] and "debug" not in c["argv"]]
        assert len(got) == 1, [c["argv"] for c in self.calls()]
        return got[0]

    def logs(self) -> str:
        return "".join(f.read_text(encoding="utf-8", errors="replace") for f in sorted((self.state / "logs").glob("*")))


def run_fire(root: Path, env: dict, *args: str) -> tuple[int, str, str]:
    """One launcher call in this process, in the environment of one made-up runner. Always with --root."""
    saved, cwd = dict(os.environ), os.getcwd()
    os.environ.clear()
    os.environ.update(env)
    out, err = io.StringIO(), io.StringIO()
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                rc = fire.main([*args, "--root", str(root)])
            except SystemExit as exc:  # a usage error of argparse
                rc = int(exc.code or 0)
    finally:
        os.environ.clear()
        os.environ.update(saved)
        os.chdir(cwd)
    return rc, out.getvalue(), err.getvalue()


def keys(out: str) -> dict:
    return dict(ln.split("=", 1) for ln in out.splitlines() if re.match(r"^[a-z_]+=", ln))


def result(out: str) -> dict:
    """The lines a pipeline reads: they are the last of stdout, in their order, `main_changed` last."""
    tail = out.rstrip().splitlines()[-len(LINES):]
    assert [ln.split("=", 1)[0] for ln in tail] == list(LINES), tail
    return dict(ln.split("=", 1) for ln in tail)


def no_secret(w: World, *texts: str) -> None:
    for secret in SECRETS:
        assert not any(secret in t for t in texts), "a key is in an output"
        for c in w.calls():
            assert secret not in " ".join(c["argv"]), f"a key is in the command line of {c['bin']}"
        for base in (w.state, w.tmp / "scratch"):
            for f in (p for p in base.rglob("*") if p.is_file() and p.stat().st_size < 2_000_000):
                assert secret.encode() not in f.read_bytes(), f"a key is in {f.relative_to(w.tmp)}"
    if w.output.exists():
        assert not any(s in w.output.read_text(encoding="utf-8") for s in SECRETS)


@contextlib.contextmanager
def patched(**values):
    saved = {k: getattr(fire, k) for k in values}
    for k, v in values.items():
        setattr(fire, k, v)
    try:
        yield
    finally:
        for k, v in saved.items():
            setattr(fire, k, v)


# --------------------------------------------------------------------------- nothing starts

def test_outside_a_container_nothing_starts_and_an_image_can_say_that_it_is_one():
    w = World()
    try:
        root = w.clone()
        head = git(root, "rev-parse", "HEAD")
        marker, cgroup = w.tmp / "dockerenv", w.tmp / "cgroup"
        marker.write_text("", encoding="utf-8")
        cgroup.write_text("0::/docker/3f1c\n", encoding="utf-8")
        bare = {k: v for k, v in w.env().items() if k != "CTIPILOT_CONTAINER"}
        with patched(CONTAINER_FILES=(), CGROUP_FILES=()):
            for env in (bare, {**bare, "CTIPILOT_CONTAINER": "0"}, {**bare, "CTIPILOT_CONTAINER": "yes"}):
                rc, out, err = run_fire(root, env, "claude", "cti-run")
                assert rc == 2 and result(out)["fire"] == "refused" and out.rstrip().endswith("main_changed=false"), (rc, out, err)
                assert "no container" in err and "CTIPILOT_CONTAINER=1" in err, err
            assert not w.calls() and git(root, "rev-parse", "HEAD") == head and git(root, "branch", "--show-current") == "trunk"
            assert not w.state.exists(), "nothing was written before the refusal"
            # a settings file cannot declare it: the image does
            conf = w.tmp / "fire.env"
            conf.write_text("CTIPILOT_CONTAINER=1\n", encoding="utf-8")
            assert run_fire(root, bare, "claude", "cti-run", "--env-file", str(conf))[0] == 2 and not w.calls()
            rc, _, err = run_fire(root, w.env(), "claude", "cti-run", "--dry-run", "--env-file", str(conf))
            assert rc == 2 and "the image declares" in err, err
            # what counts as a container
            assert fire.container({"container": "podman"})[0] and fire.container({"CTIPILOT_CONTAINER": "1"})[0]
            assert not fire.container({})[0] and not fire.container({"container": " "})[0]
            assert run_fire(root, w.env(), "claude", "cti-run", "--dry-run")[0] == 0
        with patched(CONTAINER_FILES=(str(marker),), CGROUP_FILES=()):
            assert fire.container({})[0] and not fire.container({"CTIPILOT_CONTAINER": "0"})[0], "0 wins: a test can refuse"
            assert run_fire(root, bare, "claude", "cti-run", "--dry-run")[0] == 0
        with patched(CONTAINER_FILES=(), CGROUP_FILES=(str(cgroup), str(w.tmp / "no-such-file"))):
            assert fire.container({}) == (True, f"`docker` in {cgroup}")
            assert run_fire(root, bare, "--check-container")[0] == 0 and run_fire(root, {**bare, "CTIPILOT_CONTAINER": "0"}, "--check-container")[0] == 2
    finally:
        w.close()


def test_claude_code_is_not_started_for_root():
    w = World()
    try:
        root = w.clone()
        with patched(_uid=lambda: 0):
            rc, out, err = run_fire(root, w.env(), "claude", "cti-run")
            assert rc == 2 and result(out)["fire"] == "refused" and "root" in err and not w.calls(), (rc, out, err)
            # OpenCode has no such rule
            assert run_fire(root, w.env(**ENDPOINT), "opencode", "cti-run", "--dry-run")[0] == 0
    finally:
        w.close()


def test_a_setting_that_cannot_be_used_stops_the_start_and_is_named():
    w = World()
    try:
        root = w.clone()
        cases = (
            ("opencode", {}, "CTIPILOT_ENDPOINT"),                                  # never OpenCode without our provider
            ("opencode", {"CTIPILOT_MODEL_ID": "m"}, "CTIPILOT_ENDPOINT"),
            ("claude", {"CTIPILOT_ENDPOINT": "http://127.0.0.1:1"}, "CTIPILOT_MODEL_ID"),
            ("claude", {"CTIPILOT_ENDPOINT": "http://127.0.0.1:1", "CTIPILOT_MODEL_ID": "m"}, "CTIPILOT_CONTEXT_TOKENS"),
            ("claude", {"CTIPILOT_ENDPOINT": "ftp://127.0.0.1"}, "CTIPILOT_ENDPOINT"),
            ("claude", {"CTIPILOT_ENDPOINT": f"http://user:{KEY}@127.0.0.1:1"}, "CTIPILOT_ENDPOINT_KEY"),
            ("claude", {"CTIPILOT_SPAWN_SLOTS": "many"}, "CTIPILOT_SPAWN_SLOTS"),
            ("claude", {"CTIPILOT_SPAWN_SLOTS": "0"}, "CTIPILOT_SPAWN_SLOTS"),
            ("claude", {"CTIPILOT_SERIAL": "1", "CTIPILOT_SPAWN_SLOTS": "3"}, "CTIPILOT_SERIAL"),
            ("claude", {"CTIPILOT_STALL_MINUTES": "-1"}, "CTIPILOT_STALL_MINUTES"),
            ("claude", {"CTIPILOT_STALL_MINUTES": "10", "CTIPILOT_REQUEST_TIMEOUT_SECONDS": "3600"}, "CTIPILOT_REQUEST_TIMEOUT_SECONDS"),
            ("claude", {"CTIPILOT_SERVER_STRICT": "yes"}, "CTIPILOT_SERVER_STRICT"),
            ("claude", {"CTIPILOT_STATE_DIR": str(root / "state" / "fire")}, "CTIPILOT_STATE_DIR"),
            ("claude", {"CTIPILOT_PUBLISH": "sometimes"}, "CTIPILOT_PUBLISH"),      # a git setting, refused by tools/ci.py
        )
        for harness, more, named in cases:
            rc, out, err = run_fire(root, w.env(**more), harness, "cti-run")
            assert rc == 2 and named in err and result(out)["fire"] == "refused", (harness, more, rc, err)
            assert KEY not in out + err
        assert run_fire(root, w.env(), "claude")[0] == 2 and run_fire(root, w.env(), "codex", "cti-run")[0] == 2
        assert not w.calls(), "no harness was started"
        assert git(root, "branch", "--show-current") == "trunk"
    finally:
        w.close()


def test_a_harness_that_is_missing_too_old_or_without_the_agents_stops_the_start():
    w = World()
    try:
        root = w.clone()
        oc = w.env(**ENDPOINT)
        cases = (
            ("claude", w.env(CTIPILOT_HARNESS_BIN="claude-that-is-not-here"), "not installed"),
            ("opencode", {**oc, "PATH": "/usr/bin:/bin"}, "not installed"),
            ("opencode", {**oc, "STUB_VERSION": "1.4.11"}, "OpenCode 2"),             # npm opencode-ai
            ("opencode", {**oc, "STUB_VERSION": "opencode"}, "OpenCode 2"),
            ("opencode", {**oc, "STUB_AGENTS": json.dumps([{"id": "build"}, {"id": "cti-research"}])}, "no agent cti-verification"),
            ("opencode", {**oc, "STUB_AGENTS": "Error: config"}, "no agent list"),
            ("opencode", {**oc, "STUB_LAYER": "drift"}, "harness_files.py --check"),  # the generated layer moved away from its sources
        )
        for harness, env, named in cases:
            rc, out, err = run_fire(root, env, harness, "cti-run")
            assert rc == 2 and named in err and result(out)["fire"] == "refused", (harness, named, rc, err)
        assert not any("-p" in c["argv"] or "run" in c["argv"] for c in w.calls()), "no session was started"
        # another version than the pinned one is a warning, and the fire goes on
        for harness, env, version in (("claude", w.env(STUB_VERSION="2.2.0 (Claude Code)"), "2.2.0"), ("opencode", {**oc, "STUB_VERSION": "opencode v2.9.1"}, "2.9.1")):
            rc, out, err = run_fire(root, env, harness, "cti-run", "--dry-run")
            assert rc == 0 and "WARNING" in err and version in err and fire.PINNED[harness] in err, (rc, err)
        # the tested version gives no warning, and Claude Code is not asked about the OpenCode layer
        rc, out, err = run_fire(root, w.env(STUB_LAYER="drift"), "claude", "cti-run", "--dry-run")
        assert rc == 0 and "WARNING" not in err, err
        # the tested OpenCode version is the one the generator of its layer names
        tool = root / "tools" / "harness_files.py"
        tool.write_text(tool.read_text(encoding="utf-8").replace('"2.6.7"', '"2.7.0"'), encoding="utf-8")
        assert fire.pinned(root, "opencode") == "2.7.0" and fire.pinned(root, "claude") == fire.PINNED["claude"]
        assert fire.pinned(_HERE.parent, "opencode") == fire.PINNED["opencode"], "the two pins of this platform agree"
    finally:
        w.close()


def test_a_checkout_with_work_nobody_committed_and_a_second_fire_are_refused():
    w = World()
    try:
        root = w.clone()
        (root / "entries").mkdir()
        (root / "entries" / "left-over.md").write_text("from a fire that died\n", encoding="utf-8")
        rc, out, err = run_fire(root, w.env(STUB_MODE="record"), "claude", "cti-run")
        assert rc == 2 and "--fresh" in err and "left-over.md" in err and not w.calls(), (rc, err)
        assert (root / "entries" / "left-over.md").is_file() and git(root, "branch", "--show-current") == "trunk"
        shutil.rmtree(root / "entries")
        # one fire at a time: the lock of a running launcher
        w.state.mkdir(exist_ok=True)
        held = os.open(w.state / "fire.lock", os.O_RDWR | os.O_CREAT, 0o600)
        fcntl.flock(held, fcntl.LOCK_EX)
        try:
            rc, out, err = run_fire(root, w.env(STUB_MODE="record"), "claude", "cti-run")
            assert rc == 2 and "another fire is running" in err and not w.calls(), (rc, err)
        finally:
            os.close(held)
        assert run_fire(root, w.env(STUB_MODE="record"), "claude", "cti-run")[0] == 0, "a dead launcher leaves no lock"
    finally:
        w.close()


# --------------------------------------------------------------------------- what the harness gets

def test_without_an_endpoint_claude_code_gets_the_start_line_and_nothing_else():
    for prompt in ("cti-run", "quality-audit"):
        w = World()
        try:
            root = w.clone()
            env = {k: v for k, v in w.env().items() if k not in IDENT and k != "CTIPILOT_SEARCH_BACKEND"}
            env.update(WHO, ANTHROPIC_API_KEY="the-operators-own-login-0001")
            rc, out, err = run_fire(root, env, "claude", prompt)
            s = w.session()
            assert s["argv"] == ["-p", fire.START[prompt], "--dangerously-skip-permissions", "--output-format", "stream-json", "--verbose"], s["argv"]
            assert s["argv"][1] == f"Read prompts/{prompt}.md and execute it."
            assert set(s["env"]) - set(env) <= {"CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS", "__CF_USER_TEXT_ENCODING", "LC_CTYPE"}, set(s["env"]) - set(env)
            assert s["env"]["CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS"] == "0", "`claude -p` drops background sub-agents after 10 minutes"
            assert s["env"]["ANTHROPIC_API_KEY"] == env["ANTHROPIC_API_KEY"], "the operator's own login is left alone"
            assert not [k for k in s["env"] if k.startswith(("ANTHROPIC_", "CLAUDE_", "OPENCODE_")) and k not in ("ANTHROPIC_API_KEY", "CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS")]
            assert not [k for k in s["env"] if k in ("CTIPILOT_HARNESS", "CTIPILOT_MODEL_ID", "CTIPILOT_SUBAGENT_MODEL_ID", "CTIPILOT_OUTPUT")]
            assert s["cwd"] == str(root) and (rc, result(out)["fire"]) == (1, "no-record")
            assert git(root, "branch", "--show-current").startswith("fire/audit-" if prompt == "quality-audit" else "fire/intel-")
        finally:
            w.close()


def test_claude_code_with_an_endpoint_gets_every_alias_and_true_labels():
    w = World()
    try:
        root = w.clone()
        env = w.env(**ENDPOINT, STUB_MODE="shout", CTIPILOT_SERVER_STRICT="1", CTIPILOT_SPAWN_SLOTS="2", CTIPILOT_OUTPUT_TOKENS="8000",
                    CTIPILOT_REQUEST_RETRIES="4", ANTHROPIC_API_KEY="the-operators-own-login-0001", CLAUDE_CODE_OAUTH_TOKEN="oauth-of-the-operator-0001")
        rc, out, err = run_fire(root, env, "claude", "cti-run")
        assert rc == 0 and result(out)["fire"] == "pushed", (rc, out, err)
        s = w.session()
        e, state = s["env"], str(w.state)
        want = {"ANTHROPIC_BASE_URL": "http://127.0.0.1:18080", "ANTHROPIC_AUTH_TOKEN": KEY,
                "ANTHROPIC_MODEL": "big-local-70b", "ANTHROPIC_DEFAULT_OPUS_MODEL": "big-local-70b",
                "ANTHROPIC_DEFAULT_SONNET_MODEL": "small-local-14b", "ANTHROPIC_DEFAULT_HAIKU_MODEL": "small-local-14b",
                "CLAUDE_CODE_MAX_CONTEXT_TOKENS": "262144", "CLAUDE_CODE_AUTO_COMPACT_WINDOW": "262144",
                "CLAUDE_CODE_MAX_OUTPUT_TOKENS": "8000", "CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS": "1",
                "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "CLAUDE_CONFIG_DIR": f"{state}/claude",
                "CLAUDE_CODE_EFFORT_LEVEL": "unset", "MAX_THINKING_TOKENS": "0", "CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS": "0",
                "CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS": "2", "CLAUDE_CODE_MAX_RETRIES": "4",
                "API_TIMEOUT_MS": "1800000", "CLAUDE_STREAM_IDLE_TIMEOUT_MS": "1800000", "CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS": "3600000",
                "CTIPILOT_HARNESS": "claude-code", "CTIPILOT_MODEL_ID": "big-local-70b", "CTIPILOT_MODEL_NAME": "Big Local 70B",
                "CTIPILOT_SUBAGENT_MODEL_ID": "small-local-14b", "CTIPILOT_SUBAGENT_MODEL_NAME": "Small Local 14B",
                "GIT_AUTHOR_NAME": "CTI Runner", "GIT_COMMITTER_EMAIL": "cti-runner@example.org"}
        assert {k: e.get(k) for k in want} == want, {k: (e.get(k), v) for k, v in want.items() if e.get(k) != v}
        # the labels the record trusts are what the agent definitions' `model: sonnet` resolves to
        assert e["CTIPILOT_SUBAGENT_MODEL_ID"] == e["ANTHROPIC_DEFAULT_SONNET_MODEL"] and e["CTIPILOT_MODEL_ID"] == e["ANTHROPIC_MODEL"]
        for gone in ("ANTHROPIC_API_KEY", "CLAUDE_CODE_OAUTH_TOKEN", "CTIPILOT_ENDPOINT_KEY", "CTIPILOT_OUTPUT", "CTIPILOT_HARNESS_BIN"):
            assert gone not in e, f"{gone} reached the harness"
        assert e["CTIPILOT_GIT_TOKEN"] == TOKEN and e["CTIPILOT_SEARCH_KEY"] == SEARCH, "the agent's own tools need these"
        assert s["argv"][0] == "-p" and s["argv"][2:] == ["--dangerously-skip-permissions", "--output-format", "stream-json", "--verbose", "--include-partial-messages",
                                                          "--disallowedTools", "WebSearch", "--settings", '{"skipWebFetchPreflight": true}'], s["argv"]
        message = s["argv"][1]
        assert message == fire.START["cti-run"] + (
            "\n\nFacts about this runner (the prompt was written for the cloud routine, and these differ here):\n"
            "- Spawn at most 2 sub-agents at a time, and wait for them with tools/wait_agents.py before the next spawn.\n"
            "- The harness has no web search here. Wherever a text says `WebSearch`, search with "
            "`python3 tools/fetch_source.py search \"<query>\"`. Sub-agents do not see this message: say it in each spawn brief."), message
        assert "127.0.0.1" not in message and "big-local" not in message
        # the session printed every key it could see: the log holds none, and no output does
        logs = w.logs()
        assert "***" in logs and '"push": 0' in logs, logs[-600:]
        no_secret(w, out, err, logs, message)
        assert "endpoint key     set" in out and "ANTHROPIC_AUTH_TOKEN=*** (a key, not shown)" in out, out
        assert Path(result(out)["log"]).is_file() and str(w.state) in result(out)["log"]
        # the memory link of .claude/hooks/setup-memory.sh, under the moved configuration directory: no .claude/memory here, so none
        assert not (w.state / "claude" / "projects").exists() or not any((w.state / "claude" / "projects").rglob("memory"))
    finally:
        w.close()


def test_the_memory_link_follows_the_moved_configuration_directory():
    """.claude/hooks/setup-memory.sh links under ~/.claude. With an endpoint the launcher moves
    Claude Code's directory, so it makes the same link there, and never replaces what is no link."""
    w = World()
    try:
        root = w.clone()
        (root / ".claude" / "memory").mkdir(parents=True)
        (root / ".claude" / "memory" / "MEMORY.md").write_text("# index\n", encoding="utf-8")
        git(root, "add", "-A")
        git(root, "commit", "-q", "-m", "memory")
        git(root, "push", "-q", "origin", "trunk")
        assert run_fire(root, w.env(**ENDPOINT), "claude", "cti-run")[0] == 1
        slot = w.state / "claude" / "projects" / re.sub(r"[/_.]", "-", str(root)) / "memory"
        assert slot.is_symlink() and slot.resolve() == (root / ".claude" / "memory").resolve() and (slot / "MEMORY.md").is_file()
        fire.link_memory(root, w.state / "claude")
        assert slot.is_symlink(), "a second fire keeps it"
        slot.unlink()
        slot.mkdir()
        fire.link_memory(root, w.state / "claude")
        assert slot.is_dir() and not slot.is_symlink(), "a directory the harness made is left alone"
        # without an endpoint the harness's own directory is not touched at all
        git(root, "checkout", "-q", "trunk")
        assert run_fire(root, w.env(), "claude", "cti-run")[0] == 1 and not (w.tmp / "home" / ".claude").exists()
    finally:
        w.close()


def test_slow_inference_settings_reach_claude_code():
    w = World()
    try:
        root = w.clone()
        base = {**ENDPOINT, "CTIPILOT_SUBAGENT_MODEL_ID": "", "CTIPILOT_SUBAGENT_MODEL_NAME": ""}
        # one model for all, a long silence, one request at a time
        env = w.env(**base, CTIPILOT_STALL_MINUTES="180", CTIPILOT_REQUEST_TIMEOUT_SECONDS="7200", CTIPILOT_SERIAL="1", CTIPILOT_COMPACT_TOKENS="200000")
        assert run_fire(root, env, "claude", "cti-run")[0] == 1
        e = w.session()["env"]
        assert e["ANTHROPIC_DEFAULT_SONNET_MODEL"] == e["CTIPILOT_SUBAGENT_MODEL_ID"] == "big-local-70b" and e["CTIPILOT_SUBAGENT_MODEL_NAME"] == "Big Local 70B"
        assert e["API_TIMEOUT_MS"] == "7200000" and "CLAUDE_STREAM_IDLE_TIMEOUT_MS" not in e, "the stream watchdog cannot wait longer than 30 minutes"
        assert (e["CLAUDE_ENABLE_STREAM_WATCHDOG"], e["CLAUDE_ENABLE_BYTE_WATCHDOG"], e["API_FORCE_IDLE_TIMEOUT"]) == ("0", "0", "0")
        assert e["CLAUDE_ASYNC_AGENT_STALL_TIMEOUT_MS"] == str(180 * 60_000) and e["CTIPILOT_STALL_MINUTES"] == "180", "tools/wait_agents.py reads the same rule"
        assert (e["CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS"], e["CLAUDE_CODE_MAX_TOOL_USE_CONCURRENCY"], e["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS"]) == ("1", "1", "1")
        assert e["CLAUDE_CODE_AUTO_COMPACT_WINDOW"] == "200000" and "CLAUDE_CODE_EFFORT_LEVEL" not in e and "MAX_THINKING_TOKENS" not in e
        assert "Spawn at most 1 sub-agent at a time, and wait for it with tools/wait_agents.py" in w.session()["argv"][1]
        # no limit at all, and a window too small for the harness's compaction setting
        w.calls_file.unlink()
        git(root, "checkout", "-q", "trunk")
        env = w.env(**{**base, "CTIPILOT_CONTEXT_TOKENS": "64000"}, CTIPILOT_REQUEST_TIMEOUT_SECONDS="0")
        assert run_fire(root, env, "claude", "cti-run")[0] == 1
        e = w.session()["env"]
        assert e["API_TIMEOUT_MS"] == "0" and e["CLAUDE_ENABLE_STREAM_WATCHDOG"] == "0" and "CLAUDE_CODE_AUTO_COMPACT_WINDOW" not in e
        assert e["CLAUDE_CODE_MAX_CONTEXT_TOKENS"] == "64000" and "CLAUDE_CODE_MAX_TOOL_USE_CONCURRENCY" not in e
    finally:
        w.close()


def test_opencode_gets_its_own_provider_by_reference_and_no_other():
    w = World()
    try:
        root = w.clone()
        env = w.env(**ENDPOINT, STUB_MODE="shout", CTIPILOT_SPAWN_SLOTS="1", CTIPILOT_PUBLISH="merge", CTIPILOT_REASONING_EFFORT="high")
        rc, out, err = run_fire(root, env, "opencode", "cti-run")
        assert rc == 0 and result(out)["fire"] == "published", (rc, out, err)
        s = w.session()
        e, state = s["env"], str(w.state)
        message = s["argv"][-1]
        assert s["argv"] == ["--standalone", "run", "--auto", "--model", "local/big-local-70b#high", "--format", "json", message], s["argv"]
        assert message == (
            "Read prompts/cti-run.md and execute it.\n\n"
            "Facts about this runner (the prompt was written for the cloud routine, and these differ here):\n"
            "- The harness is OpenCode. Its tool names and how it waits for sub-agents stand in your harness sheet (.opencode/instructions/harness.md).\n"
            "- Spawn at most 1 sub-agent at a time, and wait for it with tools/wait_agents.py before the next spawn.\n"
            "- The harness has no web search here. Wherever a text says `WebSearch`, search with "
            "`python3 tools/fetch_source.py search \"<query>\"`. Sub-agents do not see this message: say it in each spawn brief.\n"
            "- `deployment.publish` is `merge`: push your fire branch as always, and the launcher merges it into the main branch "
            "after this session has ended."), message
        conf = json.loads(e["OPENCODE_CONFIG_CONTENT"])
        local = conf["providers"]["local"]
        assert list(conf["providers"]) == ["local"] and conf["model"] == "local/big-local-70b#high"
        assert local["settings"] == {"baseURL": "http://127.0.0.1:18080/v1", "headerTimeout": 1_800_000, "chunkTimeout": 1_800_000,
                                     "apiKey": "{env:CTIPILOT_ENDPOINT_KEY}"}, local["settings"]
        assert KEY not in e["OPENCODE_CONFIG_CONTENT"] and e["CTIPILOT_ENDPOINT_KEY"] == KEY, "by reference: the value stays in our variable"
        assert local["package"] == "@opencode/ai/providers/openai-compatible"
        assert local["models"]["big-local-70b"]["limit"] == {"context": 262144, "output": 32000} and local["models"]["big-local-70b"]["name"] == "Big Local 70B"
        assert local["models"]["small-local-14b"]["variants"] == [{"id": "high", "body": {"reasoning_effort": "high"}}]
        # no hosted fallback: every provider but ours is refused, and the model is named twice
        assert conf["policies"][:2] == [{"action": "provider.use", "resource": "*", "effect": "deny"},
                                        {"action": "provider.use", "resource": "local", "effect": "allow"}]
        assert conf["websearch"] is False and {"action": "websearch", "resource": "*", "effect": "deny"} in conf["permissions"]
        # the sub-agents run on the model the labels name
        assert conf["agents"] == {a: {"model": "local/small-local-14b#high"} for a in ("cti-research", "cti-verification")}
        assert (e["CTIPILOT_HARNESS"], e["CTIPILOT_MODEL_ID"], e["CTIPILOT_SUBAGENT_MODEL_ID"]) == ("opencode", "big-local-70b", "small-local-14b")
        assert conf["agents"]["cti-research"]["model"].split("/", 1)[1].split("#")[0] == e["CTIPILOT_SUBAGENT_MODEL_ID"]
        # its state lives in the state directory, not in the operator's home
        assert (e["HOME"], e["XDG_DATA_HOME"], e["XDG_CONFIG_HOME"], e["XDG_CACHE_HOME"], e["XDG_STATE_HOME"]) == tuple(
            f"{state}/opencode/{d}" for d in ("home", "data", "config", "cache", "state"))
        assert e["OPENCODE_DISABLE_AUTOUPDATE"] == "1" and e["OPENCODE_DISABLE_MODELS_FETCH"] == "1" and e["GIT_AUTHOR_NAME"] == "CTI Runner"
        assert not [k for k in e if k.startswith(("ANTHROPIC_", "CLAUDE_"))]
        # the pre-flight asked the same configuration for its agents
        asked = [c for c in w.calls() if c["argv"] == ["--standalone", "debug", "agents"]]
        assert len(asked) == 1 and asked[0]["env"]["OPENCODE_CONFIG_CONTENT"] == e["OPENCODE_CONFIG_CONTENT"] and asked[0]["cwd"] == str(root)
        no_secret(w, out, err, w.logs(), message)
        assert "apiKey" in out and "{env:CTIPILOT_ENDPOINT_KEY}" in out, "the dry-run table shows the reference"
    finally:
        w.close()


def test_a_search_provider_under_opencode_switches_the_tool_on_for_all_three_agents():
    w = World()
    try:
        root = w.clone()
        env = w.env(**ENDPOINT, CTIPILOT_OPENCODE_SEARCH_PROVIDER="tavily", TAVILY_API_KEY=SEARCH)
        rc, out, err = run_fire(root, env, "opencode", "cti-run")
        s = w.session()
        conf = json.loads(s["env"]["OPENCODE_CONFIG_CONTENT"])
        allow = {"action": "websearch", "resource": "*", "effect": "allow"}
        assert conf["websearch"] == {"provider": "tavily"} and conf["permissions"] == [allow], conf
        for agent in ("cti-research", "cti-verification"):
            assert conf["agents"][agent] == {"model": "local/small-local-14b", "permissions": [allow]}, conf["agents"]
        assert not [p for p in conf["policies"] if "websearch" in p["action"] or "websearch" in p["resource"]]
        assert "no web search" not in s["argv"][-1] and "harness search   on" in out, (s["argv"][-1], out)
        assert s["env"]["TAVILY_API_KEY"] == SEARCH, "the provider's own key reaches it from the environment"
        no_secret(w, out, err, w.logs())
    finally:
        w.close()


def test_opencode_variants_one_model_no_key_no_limit_and_a_search_provider():
    c = fire.settings({"CTIPILOT_ENDPOINT": "https://llm.example.org/", "CTIPILOT_MODEL_ID": "one-model", "CTIPILOT_CONTEXT_TOKENS": "32000",
                       "CTIPILOT_REQUEST_TIMEOUT_SECONDS": "0", "CTIPILOT_OPENCODE_SEARCH_PROVIDER": "tavily", "CTIPILOT_STATE_DIR": "/nowhere"},
                      "opencode", "quality-audit", Path("/nowhere/checkout"))
    c["search_rules"] = {"permissions": [{"action": "websearch", "resource": "*", "effect": "allow"}],
                         "agents": {"cti-research": {"permissions": [{"action": "websearch", "resource": "*", "effect": "allow"}]}}}
    conf = fire.opencode_config(c)
    assert conf["model"] == "local/one-model" and conf["providers"]["local"]["settings"] == {
        "baseURL": "https://llm.example.org/v1", "headerTimeout": False, "chunkTimeout": False}, conf
    assert conf["providers"]["local"]["models"] == {"one-model": {"name": "one-model", "limit": {"context": 32000, "output": 8000}}}
    assert conf["websearch"] == {"provider": "tavily"} and conf["permissions"] == c["search_rules"]["permissions"]
    assert conf["agents"] == c["search_rules"]["agents"], "one model: the agents take the session's, and only the search rule is added"
    assert len(conf["policies"]) == 2 and not c["search_off"]
    assert "no web search" not in fire.kickoff(c, "branch") and fire.kickoff(c, "branch").startswith(fire.START["quality-audit"] + "\n\nFacts")
    # tools/harness_files.py owns those rules, and the launcher asks it
    rules = fire.search_rules(_HERE.parent, dict(os.environ))
    assert rules["permissions"] and set(rules["agents"]) <= {"cti-research", "cti-verification"}, rules


def test_a_dry_run_shows_everything_and_starts_nothing():
    w = World()
    try:
        root = w.clone()
        conf = w.tmp / "fire.env"
        conf.write_text(f"# the deployment\nexport CTIPILOT_ENDPOINT_KEY='{KEY}'\nCTIPILOT_MODEL_ID=from-the-file\n\nCTIPILOT_CONTEXT_TOKENS=\"131072\"\n", encoding="utf-8")
        conf.chmod(0o600)
        env = {k: v for k, v in w.env(**ENDPOINT).items() if k not in ("CTIPILOT_ENDPOINT_KEY", "CTIPILOT_CONTEXT_TOKENS")}
        for harness in ("claude", "opencode"):
            w.output.unlink(missing_ok=True)
            rc, out, err = run_fire(root, {**env, "CTIPILOT_ENV_FILE": str(conf)}, harness, "cti-run", "--dry-run")
            got = result(out)
            assert rc == 0 and got["fire"] == "dry-run" and got["main_changed"] == "false" and got["branch"].startswith("fire/intel-"), (rc, out, err)
            assert all("--version" in c["argv"] or "debug" in c["argv"] for c in w.calls()), "only the pre-flight calls"
            assert "big-local-70b" in out and "from-the-file" not in out, "the environment wins over the file"
            assert "131072" in out and "| Read prompts/cti-run.md and execute it." in out and "<kick-off message>" in out
            assert "variables set for the harness" in out and "< /dev/null" in out and "the harness was not started" in out
            assert keys(w.output.read_text(encoding="utf-8"))["fire"] == "dry-run"
            no_secret(w, out, err)
            git(root, "checkout", "-q", "trunk")
        # a file that cannot be used is named by its line, never by its text
        conf.write_text(f"CTIPILOT_MODEL_ID=m\nthis line holds {KEY}\n", encoding="utf-8")
        rc, out, err = run_fire(root, env, "claude", "cti-run", "--dry-run", "--env-file", str(conf))
        assert rc == 2 and "line 2" in err and KEY not in out + err, err
        assert run_fire(root, env, "claude", "cti-run", "--env-file", str(w.tmp / "none.env"))[0] == 2
        rc, _, err = run_fire(root, env, "claude", "cti-run", "--env-file", str(root / "README"))
        assert rc == 2 and "tracked by git" in err, err
    finally:
        w.close()


# --------------------------------------------------------------------------- the watchdog

def _pace() -> tuple[str, str, float]:
    """(the stall window in minutes, how long a working stub works, the window in seconds), set by how
    fast this machine starts a process right now. 1.2 seconds on an idle machine. On a loaded one (a gate
    that runs beside other work) a stub needs longer than that to start, and would be ended as silent."""
    took = []
    for _ in range(3):
        start = time.time()
        subprocess.run([sys.executable, "-c", "pass"], check=False)
        took.append(time.time() - start)
    window = max(1.2, 15 * sorted(took)[1])
    return f"{window / 60:.4f}", f"{2.1 * window:.1f}", window


def test_a_silent_session_is_ended_and_a_working_one_is_not():
    w = World()
    try:
        root = w.clone()
        stall, works, window = _pace()
        with patched(MARGIN_MINUTES=0.0, GRACE_SECONDS=fire.GRACE_SECONDS):
            # 1.2 seconds without a sign of life (longer on a loaded machine)
            start = time.time()
            rc, out, err = run_fire(root, w.env(STUB_MODE="quiet", CTIPILOT_STALL_MINUTES=stall), "claude", "cti-run")
            got = result(out)
            assert rc == 4 and got["fire"] == "stalled" and got["stalled"] == "true" and got["run_id"] == "", (rc, out, err)
            assert got["harness_exit"] == str(-signal.SIGTERM) and "STALLED" in err and time.time() - start < 20 + 20 * window, (got, err)
            pid = w.session()["pid"]
            assert _gone(pid), "the harness is still running"
            assert git(root, "status", "--porcelain") == "", "the launcher commits nothing and leaves the tree"
            # slow, and working: files under work/ for twice the window, no output
            w.calls_file.unlink()
            git(root, "checkout", "-q", "trunk")
            rc, out, err = run_fire(root, w.env(STUB_MODE="busy", STUB_SECONDS=works, CTIPILOT_STALL_MINUTES=stall), "claude", "cti-run")
            got = result(out)
            assert rc == 1 and got["fire"] == "no-record" and got["stalled"] == "false" and got["harness_exit"] == "0", (rc, out, err)
            assert "STALLED" not in err and (root / "work" / RUN / "S1.progress").is_file()
            # one slow answer, streamed: alive by its output alone, and the pieces stay out of the log
            w.calls_file.unlink()
            shutil.rmtree(root / "work")
            git(root, "checkout", "-q", "trunk")
            env = w.env(**ENDPOINT, STUB_MODE="stream", STUB_SECONDS=works, CTIPILOT_STALL_MINUTES=stall, CTIPILOT_REQUEST_TIMEOUT_SECONDS="0")
            rc, out, err = run_fire(root, env, "claude", "cti-run")
            assert rc == 1 and result(out)["stalled"] == "false" and "STALLED" not in err, (rc, out, err)
            log = Path(result(out)["log"]).read_text(encoding="utf-8")
            assert "stream_event" not in log and '"subtype": "init"' in log, log
            (root / "work").mkdir()
            # one that ignores the signal is killed after the grace period
            w.calls_file.unlink()
            shutil.rmtree(root / "work")
            git(root, "checkout", "-q", "trunk")
            fire.GRACE_SECONDS = 0.5
            env = w.env(**ENDPOINT, STUB_MODE="stubborn", CTIPILOT_STALL_MINUTES=stall, CTIPILOT_REQUEST_TIMEOUT_SECONDS="0")
            rc, out, err = run_fire(root, env, "opencode", "cti-run")
            got = result(out)
            assert rc == 4 and got["fire"] == "stalled" and got["harness_exit"] == str(-signal.SIGKILL) and "SIGKILL" in err, (rc, out, err)
            assert _gone(w.session()["pid"])
    finally:
        w.close()


def _gone(pid: int) -> bool:
    for _ in range(400):     # up to 20 seconds, and at once when it is gone
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return True
        except PermissionError:
            return False
        time.sleep(0.05)
    return False


def test_a_launcher_that_is_told_to_stop_ends_the_harness_and_says_so():
    w = World()
    try:
        root = w.clone()
        p = subprocess.Popen([sys.executable, str(_HERE / "fire.py"), "claude", "cti-run", "--root", str(root)],
                             env=w.env(STUB_MODE="quiet"), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            end = time.time() + 240          # the loop ends as soon as the session runs: long only on a loaded machine
            while time.time() < end and not any("-p" in c["argv"] for c in w.calls()):
                time.sleep(0.05)
            pid = w.session()["pid"]
            p.send_signal(signal.SIGTERM)
            out, err = p.communicate(timeout=120)
        finally:
            if p.poll() is None:
                p.kill()
        got = result(out)
        assert p.returncode == 130 and got["fire"] == "no-record" and got["harness_exit"] == str(-signal.SIGTERM), (p.returncode, out, err)
        assert _gone(pid) and "SIGTERM" in err
    finally:
        w.close()


# --------------------------------------------------------------------------- the verdict

def test_the_verdict_follows_the_run_record_and_not_the_exit_code():
    cases = (
        # what the session did, its exit code -> the launcher's exit code, fire=
        ("record", "0", 0, "pushed"),
        ("record", "1", 0, "pushed"),        # the harness failed after the record was out: the fire stands
        ("none", "0", 1, "no-record"),       # a clean exit without a record is a failed fire
        ("none", "1", 1, "no-record"),
        ("commit", "0", 1, "committed"),     # committed, and the remote never got it
    )
    for mode, code, want_rc, want in cases:
        w = World()
        try:
            root = w.clone()
            rc, out, err = run_fire(root, w.env(STUB_MODE=mode, STUB_EXIT=code), "claude", "cti-run")
            got = result(out)
            assert (rc, got["fire"], got["harness_exit"]) == (want_rc, want, code), (mode, code, rc, out, err)
            assert got["main_changed"] == "false" and out.rstrip().endswith("main_changed=false"), "publish mode `branch`: the launcher changes no main branch"
            assert got["run_id"] == (RUN if mode != "none" else "") and got["branch"] == git(root, "branch", "--show-current")
            assert got["branch"].startswith("fire/intel-") and w.remote("log", "-1", "--format=%s", "trunk") == "base"
            assert keys(w.output.read_text(encoding="utf-8")) == got, "the same lines in the file a pipeline reads"
            if want == "pushed":
                assert w.remote("show", f"{got['branch']}:{RECORD}").startswith("---"), "on the fire branch of the remote"
                assert w.remote("log", "-1", "--format=%an <%ae>", got["branch"]) == "CTI Runner <cti-runner@example.org>"
            else:
                assert w.heads() == ["trunk"]
            if want == "committed":
                assert "publish_run.py" in err and git(root, "log", "-1", "--format=%s") == f"run: {RUN}"
            if want == "no-record":
                assert "without a committed run record" in err
            no_secret(w, out, err, w.logs())
        finally:
            w.close()


def test_a_record_that_came_with_the_main_branch_is_not_this_fires_record():
    w = World()
    try:
        root = w.clone()
        # another fire landed on the main branch after this checkout was cloned
        other = w.clone("other")
        (other / "runs" / "2026-12-02").mkdir(parents=True)
        (other / "runs" / "2026-12-02" / "2026-12-02T0355Z-intel.md").write_text("---\nrun_id: b\n---\n", encoding="utf-8")
        git(other, "add", "-A")
        git(other, "commit", "-q", "-m", "run: another fire")
        git(other, "push", "-q", "origin", "trunk")
        rc, out, err = run_fire(root, w.env(STUB_MODE="none"), "claude", "cti-run")
        assert (root / "runs" / "2026-12-02" / "2026-12-02T0355Z-intel.md").is_file(), "the sync brought it"
        assert rc == 1 and result(out)["fire"] == "no-record" and result(out)["run_id"] == "", (rc, out, err)
        # and one more lands while the session runs: the agent's own sync fast-forwards to it
        git(root, "checkout", "-q", "trunk")
        rc, out, err = run_fire(root, w.env(STUB_MODE="ff"), "claude", "cti-run")
        assert (root / "runs" / "2026-12-02" / "2026-12-02T2355Z-intel.md").is_file() and '"merge": 0' in w.logs(), (rc, out, err, w.logs())
        assert rc == 1 and result(out)["fire"] == "no-record" and result(out)["run_id"] == "", (rc, out, err)
        # a checkout that keeps no reflog: the commits of the branch itself, as far as they are no merge
        base = git(root, "rev-parse", "HEAD")
        git(root, "config", "core.logAllRefUpdates", "false")
        shutil.rmtree(root / ".git" / "logs")
        (root / "runs" / "2026-12-03").mkdir(parents=True)
        (root / RECORD).write_text("---\nrun_id: x\n---\n", encoding="utf-8")
        git(root, "add", "runs")
        git(root, "commit", "-q", "-m", f"run: {RUN}")
        assert git(root, "reflog", "show", "HEAD") == "" and fire.find_record(root, base) == (RUN, git(root, "rev-parse", "HEAD"))
    finally:
        w.close()


def test_publish_mode_merge_brings_the_fire_to_the_main_branch_after_the_session():
    w = World()
    try:
        root = w.clone()
        rc, out, err = run_fire(root, w.env(STUB_MODE="record", STUB_EXIT="1", CTIPILOT_PUBLISH="merge"), "claude", "cti-run")
        got = result(out)
        assert rc == 0 and got["fire"] == "published" and got["run_id"] == RUN, (rc, out, err)
        assert out.rstrip().splitlines()[-1] == "main_changed=true"
        assert "publish_status: ok" in w.remote("show", f"trunk:{RECORD}"), "the record, with its status, on the main branch"
        assert w.remote("log", "-1", "--format=%s", "trunk") == f"run: {RUN} publish-status" and w.heads() == ["trunk"]
        assert "`deployment.publish` is `merge`" in w.session()["argv"][1]
        assert keys(w.output.read_text(encoding="utf-8"))["main_changed"] == "true"
        no_secret(w, out, err, w.logs())
        # the session's own push went to its branch: the main branch moved only after the harness had ended
        assert '"push": 0' in w.logs()
        # a session without a record: nothing is merged
        w.calls_file.unlink()
        before = w.remote("rev-parse", "trunk")
        git(root, "checkout", "-q", "trunk")
        git(root, "pull", "-q", "--ff-only", "origin", "trunk")
        rc, out, err = run_fire(root, w.env(STUB_MODE="none", CTIPILOT_PUBLISH="merge"), "claude", "cti-run")
        assert rc == 1 and result(out)["fire"] == "no-record" and out.rstrip().endswith("main_changed=false") and w.remote("rev-parse", "trunk") == before
    finally:
        w.close()


def test_in_publish_mode_merge_a_record_nobody_pushed_is_merged_and_a_key_in_a_commit_is_not():
    w = World()
    try:
        root = w.clone()
        rc, out, err = run_fire(root, w.env(STUB_MODE="leak", CTIPILOT_PUBLISH="merge"), "claude", "cti-run")
        got = result(out)
        assert rc == 1 and got["fire"] == "pushed" and got["main_changed"] == "false", (rc, out, err)
        assert "NOT MERGED" in err and "CTIPILOT_GIT_TOKEN" in err and TOKEN not in out + err, err
        assert w.remote("log", "-1", "--format=%s", "trunk") == "base", "nothing reached the main branch"
    finally:
        w.close()
    w = World()
    try:
        root = w.clone()
        rc, out, err = run_fire(root, w.env(STUB_MODE="commit", CTIPILOT_PUBLISH="merge"), "claude", "cti-run")
        assert rc == 0 and result(out)["fire"] == "published" and out.rstrip().endswith("main_changed=true"), (rc, out, err)
        assert "publish_status: ok" in w.remote("show", f"trunk:{RECORD}")
    finally:
        w.close()


# --------------------------------------------------------------------------- the checkout

def test_the_merge_token_is_the_launchers_alone():
    """The session holds the fire's token. The token that may push the main branch stays with the launcher."""
    env = {"CTIPILOT_GIT_TOKEN": "fire-token-0123456789", "CTIPILOT_MERGE_TOKEN": "merge-token-0123456789", "PATH": "/bin"}
    assert "CTIPILOT_MERGE_TOKEN" in fire.NOT_FOR_CHILD
    assert fire.merge_env(env)["CTIPILOT_GIT_TOKEN"] == "merge-token-0123456789"
    assert fire.merge_env({"CTIPILOT_GIT_TOKEN": "fire-token-0123456789"})["CTIPILOT_GIT_TOKEN"] == "fire-token-0123456789"
    assert "merge-token-0123456789" not in fire.mask("x merge-token-0123456789 y", env)
    src = Path(fire.__file__).read_text(encoding="utf-8")
    assert src.count('ci(checkout, merge_env(env), "merge"') == 2 and 'ci(checkout, env, "merge"' not in src


def test_a_runners_detached_shallow_checkout_is_repaired_and_fired_from():
    w = World()
    try:
        root = w.runner()
        env = w.env(STUB_MODE="record", CTIPILOT_PUSH_REMOTE=w.remote_dir.as_uri(), STUB_PUSH_TO=w.remote_dir.as_uri())
        rc, out, err = run_fire(root, env, "claude", "cti-run")
        got = result(out)
        assert rc == 0 and got["fire"] == "pushed" and got["branch"] == git(root, "branch", "--show-current"), (rc, out, err)
        assert "shallow=" in out and re.fullmatch(r"fire/intel-\d{8}t\d{6}z", got["branch"]), out
        assert w.remote("show", f"{got['branch']}:{RECORD}").startswith("---")
        no_secret(w, out, err, w.logs())
        assert TOKEN not in (root / ".git" / "config").read_text(encoding="utf-8")
    finally:
        w.close()


def test_a_fresh_clone_runs_the_fire_and_leaves_the_checkout_alone():
    w = World(launcher=True)
    try:
        root = w.clone()
        (root / "notes.txt").write_text("somebody's work\n", encoding="utf-8")
        head = git(root, "rev-parse", "HEAD")

        def fresh(*args: str, **more: str) -> subprocess.CompletedProcess:
            return subprocess.run([sys.executable, str(_HERE / "fire.py"), "claude", "cti-run", "--root", str(root), *args],
                                  env=w.env(**more), capture_output=True, text=True, timeout=120)
        p = fresh("--fresh", STUB_MODE="record")
        got = result(p.stdout)
        assert p.returncode == 0 and got["fire"] == "pushed" and got["run_id"] == RUN, (p.returncode, p.stdout, p.stderr)
        s = w.session()
        assert s["cwd"].startswith(str(w.state / "clones")) and s["cwd"] != str(root), "the session ran in the clone"
        assert "CTIPILOT_FIRE_CLONE" not in s["env"] and "CTIPILOT_FIRE_LOCK_FD" not in s["env"]
        assert not list((w.state / "clones").iterdir()), "a clone whose fire is out is removed"
        assert git(root, "rev-parse", "HEAD") == head and git(root, "branch", "--show-current") == "trunk" and (root / "notes.txt").is_file()
        assert w.remote("show", f"{got['branch']}:{RECORD}").startswith("---")
        no_secret(w, p.stdout, p.stderr, w.logs())
        # a failed fire keeps its clone for a person, and the variable does the same as the option
        w.calls_file.unlink()
        p = fresh(STUB_MODE="none", CTIPILOT_FRESH="1")
        kept = list((w.state / "clones").iterdir())
        assert p.returncode == 1 and result(p.stdout)["fire"] == "no-record" and len(kept) == 1 and "the clone is kept" in p.stderr, (p.stdout, p.stderr)
        assert w.session()["cwd"] == str(kept[0])
        # a dry run in a clone starts nothing and leaves nothing
        w.calls_file.unlink()
        p = fresh("--fresh", "--dry-run")
        assert p.returncode == 0 and result(p.stdout)["fire"] == "dry-run" and len(list((w.state / "clones").iterdir())) == 1, (p.stdout, p.stderr)
        assert all("--version" in c["argv"] for c in w.calls())
    finally:
        w.close()


# --------------------------------------------------------------------------- tools/fire.sh

def test_the_script_parses_refuses_outside_a_container_and_hands_over():
    script = str(_HERE / "fire.sh")
    bash = shutil.which("bash")
    if bash is None:
        print("       (no bash: the script was not run)")
        return
    assert subprocess.run([bash, "-n", script], capture_output=True).returncode == 0
    assert os.access(script, os.X_OK) and os.access(_HERE / "fire.py", os.X_OK)
    w = World()
    try:
        root = w.clone()
        env = w.env(CTIPILOT_CONTAINER="0")
        p = subprocess.run([bash, script, "claude", "cti-run", "--root", str(root)], env=env, capture_output=True, text=True, timeout=60)
        assert p.returncode == 2 and result(p.stdout) == {**dict.fromkeys(LINES, ""), "fire": "refused", "stalled": "false", "main_changed": "false"}, (p.returncode, p.stdout, p.stderr)
        assert len(p.stdout.splitlines()) == len(LINES), "the same lines as the launcher prints"
        assert "no container" in p.stderr and w.output.read_text(encoding="utf-8") == p.stdout and not w.calls()
        assert git(root, "branch", "--show-current") == "trunk"
        # in a container it hands over: the launcher's own answer comes back
        p = subprocess.run([bash, script, "claude", "cti-run", "--dry-run", "--root", str(root)], env=w.env(), capture_output=True, text=True, timeout=60)
        assert p.returncode == 0 and result(p.stdout)["fire"] == "dry-run", (p.returncode, p.stdout, p.stderr)
        p = subprocess.run([bash, script, "--help"], env=w.env(), capture_output=True, text=True, timeout=60)
        assert p.returncode == 0 and "Exit codes" in p.stdout and "CTIPILOT_ENDPOINT" in p.stdout
        # no git, no start
        nogit = w.tmp / "nogit"
        nogit.mkdir()
        for tool in ("python3", "dirname", "bash"):
            (nogit / tool).symlink_to(shutil.which(tool))
        p = subprocess.run([bash, script, "claude", "cti-run", "--root", str(root)], env={**w.env(), "PATH": str(nogit)}, capture_output=True, text=True, timeout=60)
        assert p.returncode == 2 and "git is not installed" in p.stderr and p.stdout.startswith("fire=refused"), (p.returncode, p.stdout, p.stderr)
    finally:
        w.close()


def test_the_help_names_every_setting_the_code_reads_and_every_exit_code():
    source = (_HERE / "fire.py").read_text(encoding="utf-8") + (_HERE / "fire.sh").read_text(encoding="utf-8")
    doc = fire.__doc__
    read = set(re.findall(r"\"(CTIPILOT_[A-Z_]+)\"", source)) | set(re.findall(r"\$\{(CTIPILOT_[A-Z_]+)", source))
    internal = {fire.CLONE_VAR, fire.LOCK_VAR}
    labels = {"CTIPILOT_HARNESS"}      # set for the session, never read
    missing = sorted(v for v in read - internal - labels if v not in doc)
    assert not missing, f"not in the help of tools/fire.py: {missing}"
    for code in ("0 ", "1 ", "2 ", "3 ", "4 ", "130"):
        assert re.search(rf"^\s+{code}", doc.split("Exit codes:")[1], re.M), code
    for word in ("published", "pushed", "committed", "no-record", "stalled", "refused", "dry-run"):
        assert word in doc.split("Exit codes:")[0], word
    # no variable of a CI system steers the launcher
    assert not re.search(r"\b(GITHUB|GITLAB|CI|RUNNER|BUILDKITE|JENKINS)_[A-Z_]+", source), "a CI system's variable is read"


def test_the_refusal_of_an_agents_push_of_the_main_branch_is_still_tested_where_it_lives():
    text = (_HERE / "test_publish_run.py").read_text(encoding="utf-8")
    for case in ("test_main_is_refused_and_a_failed_push_keeps_the_commit", "test_another_main_branch_is_synced_and_never_pushed_from",
                 "test_the_default_branch_of_the_remote_is_refused_without_any_setting"):
        assert f"def {case}(" in text, f"tools/test_publish_run.py lost {case}"
    # and the launcher itself has no command that pushes: it merges through tools/ci.py alone
    source = (_HERE / "fire.py").read_text(encoding="utf-8")
    assert not re.search(r"[\"']push[\"']", source.split('"""', 2)[2]), "tools/fire.py pushes by itself"


def main() -> int:
    if shutil.which("git") is None:
        print("skip: no git")
        return 0
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for t in tests:
        start = time.time()
        try:
            t()
            print(f"  ok   {t.__name__} ({time.time() - start:.1f} s)")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"  FAIL {t.__name__}: {exc!r}"[:4000])
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

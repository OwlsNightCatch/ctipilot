#!/usr/bin/env python3
"""Offline self-test for `tools/ci.py`, the pipeline steps.

    python3 tools/test_ci.py

Every case builds bare repositories and clones in a temp directory, so no
network, no real remote and no file of this checkout is touched. Three things
are pinned:

- With the default settings, `ci.py merge` and the bash of the merge workflow
  give the same result on the same repositories. The bash is the copy under
  tools/fixtures/, and a case fails when the workflow's own text moves away
  from it while it still holds that bash.
- With two remotes (one to read, one to push), a main branch that is not
  `main` and a prefix that is not `claude/`, a publish reaches the right
  remote, the merge passes its four cases and the watch survives a lost push
  race. The same from a detached, shallow checkout, as a runner hands it over.
- A made-up token is in the environment of those cases and is found in no
  output and in no file under `.git/`.
"""
from __future__ import annotations

import contextlib
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

_HERE = Path(__file__).resolve().parent
ROOT = _HERE.parent
sys.path.insert(0, str(_HERE))
for _name in [k for k in os.environ if k.startswith("CTIPILOT_")]:
    del os.environ[_name]  # a runner's own settings never reach these cases
import ci  # noqa: E402
import gitconf  # noqa: E402
import publish_run as pr  # noqa: E402

ci.time.sleep = lambda s: None  # the wait after a lost push race
pr.time.sleep = lambda s: None
TOKEN = "tok-77c0a9e15b3d4f62881e"  # made up
WHO = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.org", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.org"}
# Who commits in a pipeline that configures it: a runner's checkout knows no name of its own.
IDENT = {"CTIPILOT_COMMIT_NAME": "CTI Runner", "CTIPILOT_COMMIT_EMAIL": "cti-runner@example.org"}
# Fixed times, so two worlds built the same way hold the same commits.
ENV = {**os.environ, **WHO, "GIT_AUTHOR_DATE": "2026-12-01T00:00:00Z", "GIT_COMMITTER_DATE": "2026-12-01T00:00:00Z"}
FIXTURES = _HERE / "fixtures"
SEEN = '{{"last_updated": "2026-12-01", "cves": [{rows}]}}\n'
ROW = '{{"id": "CVE-2099-{n:04d}", "first_seen": "2026-12-01", "last_seen": "2026-12-01", "title": "x"}}'
# The stand-in for tools/vuln.py: `watch` writes one state file, and runs a script of the test before it, once.
WATCH = '''import os, pathlib, subprocess, sys
root = pathlib.Path(__file__).resolve().parents[1]
if sys.argv[1:] == ["watch", "--paths"]:
    print("state/cve_stream.json")
elif sys.argv[1:] == ["watch"]:
    race = os.environ.get("WATCH_STUB_RACE")
    if race and os.path.exists(race):
        subprocess.run([sys.executable, race], check=True)
        os.unlink(race)
    if not os.environ.get("WATCH_STUB_QUIET"):
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True).stdout
        (root / "state" / "cve_stream.json").write_text("read on " + head, encoding="utf-8")
    print("watch: read")
'''


def git(cwd: Path, *args: str, check: bool = True, env: dict | None = None) -> str:
    p = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, env=env or ENV)
    if check and p.returncode != 0:
        raise AssertionError(f"git {' '.join(args)} in {cwd.name}: {p.stderr.strip()}")
    return p.stdout.strip()


def run_ci(root: Path, *args: str, **env: str) -> tuple[int, str, str]:
    """One step in this process, in the environment of one made-up pipeline."""
    saved = dict(os.environ)
    os.environ.update(env)
    out, err = io.StringIO(), io.StringIO()
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                rc = ci.main(["--root", str(root), *args])
            except SystemExit as exc:  # --help, or a usage error of argparse
                rc = int(exc.code or 0)
    finally:
        os.environ.clear()
        os.environ.update(saved)
    return rc, out.getvalue(), err.getvalue()


def keys(out: str) -> dict:
    return dict(ln.split("=", 1) for ln in out.splitlines() if re.match(r"^[a-z_]+=", ln))


class World:
    """One made-up deployment: the repository that is pushed to, a mirror
    that is read from where `split`, and a clone that plays every other
    writer (another fire, a person)."""

    def __init__(self, main: str = "main", prefix: str = "claude/", split: bool = False):
        self.main, self.prefix, self.split = main, prefix, split
        self.tmp = Path(tempfile.mkdtemp(prefix="ci-test-")).resolve()
        self.push = self.tmp / ("push.git" if split else "origin.git")
        self.pull = self.tmp / "pull.git" if split else self.push
        git(self.tmp, "init", "-q", "--bare", "-b", main, str(self.push))
        self.w = self.tmp / "writer"
        self.w.mkdir()
        git(self.w, "init", "-q", "-b", main)
        git(self.w, "remote", "add", "origin", str(self.push))
        for rel, text in (("README", "x\n"), ("state/cves_seen.json", SEEN.format(rows=ROW.format(n=1))),
                          ("tools/merge_state.py", (_HERE / "merge_state.py").read_text(encoding="utf-8")),
                          ("tools/vuln.py", WATCH), ("runs/2026-11-30/2026-11-30T0355Z-intel.md", "---\nrun_id: a\n---\n")):
            self.write(rel, text)
        self.commit("base")
        git(self.w, "push", "-q", "origin", main)
        if split:
            git(self.tmp, "clone", "-q", "--bare", str(self.push), str(self.pull))
        self.n = 0

    def close(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def write(self, rel: str, text: str) -> None:
        (self.w / rel).parent.mkdir(parents=True, exist_ok=True)
        (self.w / rel).write_text(text, encoding="utf-8")

    def commit(self, message: str) -> str:
        git(self.w, "add", "-A")
        git(self.w, "commit", "-q", "-m", message)
        return git(self.w, "rev-parse", "HEAD")

    def mirror(self) -> None:
        """What a mirror does on its own schedule."""
        if self.split:
            git(self.pull, "--git-dir=.", "fetch", "-q", "--prune", str(self.push), "+refs/heads/*:refs/heads/*")

    def on_main(self, rel: str, text: str, message: str = "main moves") -> str:
        git(self.w, "checkout", "-q", self.main)
        git(self.w, "pull", "-q", "--ff-only", "origin", self.main)
        self.write(rel, text)
        sha = self.commit(message)
        git(self.w, "push", "-q", "origin", self.main)
        self.mirror()
        return sha

    def fire(self, name: str, rel: str, text: str, push: bool = True) -> tuple[str, str]:
        """(branch, tip) of a fire branch cut from the main branch as it stands."""
        branch = self.prefix + name
        git(self.w, "checkout", "-q", self.main)
        git(self.w, "checkout", "-q", "-b", branch)
        self.write(rel, text)
        sha = self.commit(f"run: {name}")
        if push:
            git(self.w, "push", "-q", "origin", branch)
        git(self.w, "checkout", "-q", self.main)
        return branch, sha

    def remote(self, *args: str) -> str:
        return git(self.push, "--git-dir=.", *args)

    def heads(self, repo: Path | None = None) -> list[str]:
        return git(repo or self.push, "--git-dir=.", "for-each-ref", "--format=%(refname:short)", "refs/heads").split()

    def state(self) -> dict:
        """What a merge may change, without the one thing that differs between two runs (the time of the merge commit)."""
        return {"heads": self.heads(), "tree": self.remote("rev-parse", f"{self.main}^{{tree}}"),
                "parents": self.remote("log", "-1", "--format=%P", self.main),
                "message": self.remote("log", "-1", "--format=%B", self.main),
                "author": self.remote("log", "-1", "--format=%an <%ae> %cn <%ce>", self.main)}

    def job(self, name: str = "job") -> Path:
        """The clone the merge workflow makes: `git init`, one remote, the main branch."""
        root = self.tmp / name
        root.mkdir()
        git(root, "init", "-q", ".")
        git(root, "remote", "add", "origin", str(self.push))
        git(root, "fetch", "-q", "--no-tags", "origin", self.main)
        git(root, "checkout", "-q", "-B", self.main, f"origin/{self.main}")
        git(root, "config", "user.name", "Claude Code")
        git(root, "config", "user.email", "noreply@anthropic.com")
        return root

    def runner(self, name: str = "runner") -> tuple[Path, dict]:
        """What a CI runner hands over: one branch, one commit deep, no branch
        checked out, its own remote. The pipeline names the rest in variables,
        the push remote as an address."""
        root = self.tmp / name
        git(self.tmp, "clone", "-q", "--depth", "1", "--branch", self.main, self.pull.as_uri(), str(root))
        git(root, "checkout", "-q", "--detach")
        git(root, "branch", "-q", "-D", self.main)
        assert git(root, "rev-parse", "--is-shallow-repository") == "true" and not git(root, "branch", "--show-current")
        return root, {"CTIPILOT_PUSH_REMOTE": self.push.as_uri(), "CTIPILOT_MAIN_BRANCH": self.main,
                      "CTIPILOT_BRANCH_PREFIX": self.prefix, "CTIPILOT_GIT_TOKEN": TOKEN, **IDENT}

    def clone(self, name: str = "clone") -> tuple[Path, dict]:
        """A clone somebody made: two named remotes, the whole history."""
        root = self.tmp / name
        git(self.tmp, "clone", "-q", "--origin", "mirror", str(self.pull), str(root))
        git(root, "remote", "add", "forge", str(self.push))
        return root, {"CTIPILOT_PULL_REMOTE": "mirror", "CTIPILOT_PUSH_REMOTE": "forge", "CTIPILOT_MAIN_BRANCH": self.main,
                      "CTIPILOT_BRANCH_PREFIX": self.prefix, "CTIPILOT_GIT_TOKEN": TOKEN, **IDENT}


def no_token(root: Path, *texts: str) -> None:
    assert not any(TOKEN in t for t in texts), "the token is in an output"
    gitdir = Path(git(root, "rev-parse", "--absolute-git-dir"))
    assert TOKEN not in (gitdir / "config").read_text(encoding="utf-8"), "the token is in .git/config"
    assert not any(TOKEN.encode() in f.read_bytes() for f in gitdir.rglob("*") if f.is_file() and f.stat().st_size < 1_000_000)


# --------------------------------------------------------------------------- the merge cases

def scene(w: World, case: str) -> tuple[str, str]:
    """(branch, the commit of the push that starts the merge job) for one case."""
    if case == "fast-forward":
        return w.fire("ff", "runs/2026-12-02/2026-12-02T0355Z-intel.md", "---\nrun_id: b\n---\n")
    if case == "already-merged":
        branch, sha = w.fire("old", "entries/a.md", "a\n")
        git(w.w, "merge", "-q", "--ff-only", branch)
        git(w.w, "push", "-q", "origin", w.main)
        w.on_main("entries/later.md", "later\n")
        return branch, sha
    if case == "merge-commit":
        branch, sha = w.fire("both", "runs/2026-12-02/2026-12-02T0355Z-intel.md", "---\nrun_id: b\n---\n")
        w.on_main("entries/other.md", "another fire\n")
        return branch, sha
    if case == "state-merge":
        branch, sha = w.fire("state", "state/cves_seen.json", SEEN.format(rows=", ".join(ROW.format(n=n) for n in (1, 2))))
        w.on_main("state/cves_seen.json", SEEN.format(rows=", ".join(ROW.format(n=n) for n in (1, 3))))
        return branch, sha
    if case == "conflict":
        branch, sha = w.fire("clash", "README", "the fire\n")
        w.on_main("README", "somebody else\n")
        return branch, sha
    if case == "gone":
        branch, sha = w.fire("gone", "entries/a.md", "a\n")
        git(w.w, "merge", "-q", "--ff-only", branch)
        git(w.w, "push", "-q", "origin", w.main)
        git(w.w, "push", "-q", "origin", f":refs/heads/{branch}")
        w.mirror()
        return branch, sha
    raise AssertionError(case)


CASES = ("fast-forward", "already-merged", "merge-commit", "state-merge")
EXPECT = {"fast-forward": ("fast-forward", "true", "true"), "already-merged": ("already-merged", "true", "false"),
          "merge-commit": ("merge-commit", "true", "true"), "state-merge": ("state-merge", "true", "true"),
          "gone": ("already-merged", "false", "false")}


def workflow(w: World, step: str, **env: str) -> subprocess.CompletedProcess:
    """One step of the merge workflow as the runner runs it: bash, in the job's clone."""
    script = (FIXTURES / f"auto-merge-claude.{step}-step.sh").read_text(encoding="utf-8")
    job = w.tmp / "job" if (w.tmp / "job").is_dir() else w.job()
    return subprocess.run(["bash", "-c", script], cwd=job, capture_output=True, text=True,
                          env={**os.environ, "GITHUB_OUTPUT": str(w.tmp / "github-output"), **env})


def test_the_copy_of_the_workflow_bash_is_the_workflow():
    """While the workflow holds the bash itself, the copy the cases below run
    is that text. Once the workflow only calls `tools/ci.py merge`, the copy
    is what the command was built to equal, and this case says so and passes."""
    path = ROOT / ".github" / "workflows" / "auto-merge-claude.yml"
    if not path.is_file():
        print("  note: no .github/workflows/auto-merge-claude.yml here, the copy under tools/fixtures/ stands alone")
        return
    text = path.read_text(encoding="utf-8")
    if "tools/ci.py merge" in text:
        print("  note: the workflow calls tools/ci.py merge, the copy under tools/fixtures/ is the bash it replaced")
        return
    for name, step in (("Determine source branch", "branch"), ("Merge feature branch into main", "merge")):
        m = re.search(rf"^      - name: {re.escape(name)}\n.*?^        run: \|\n(.*?)(?=^      - name: |\Z)", text, re.S | re.M)
        assert m, f"the workflow has no step {name!r}"
        body = "\n".join(ln[10:] if ln.startswith(" " * 10) else ln for ln in m.group(1).split("\n")).rstrip("\n") + "\n"
        assert body == (FIXTURES / f"auto-merge-claude.{step}-step.sh").read_text(encoding="utf-8"), (
            f"the step {name!r} of the workflow changed: copy it to tools/fixtures/auto-merge-claude.{step}-step.sh and "
            "make `ci.py merge` do the same")


def test_merge_and_the_workflow_give_the_same_result_on_the_same_repositories():
    if shutil.which("bash") is None:
        print("  skip: no bash")
        return
    for case in (*CASES, "conflict", "gone"):
        a, b = World(), World()
        try:
            (branch, sha), (branch_b, sha_b) = scene(a, case), scene(b, case)
            assert (branch, sha) == (branch_b, sha_b) and a.state() == b.state(), f"{case}: the two worlds differ before the merge"
            before = a.state()
            wf = workflow(a, "merge", BRANCH=branch, EVENT="push", PUSHED_SHA=sha)
            rc, out, err = run_ci(b.job(), "merge", branch, "--sha", sha)
            assert (wf.returncode == 0) == (rc == 0), (case, wf.returncode, wf.stdout[-300:], wf.stderr[-300:], rc, out, err)
            assert a.state() == b.state(), (case, a.state(), b.state())
            if case == "conflict":
                assert rc == 1 and a.state() == before and "could not resolve" in err, (case, rc, err)
                continue
            got = keys(out)
            assert (got["merged"], got["branch_deleted"], got["main_changed"]) == EXPECT[case], (case, got)
            assert out.rstrip().splitlines()[-1] == f"main_changed={EXPECT[case][2]}", out
            assert branch not in b.heads() and got["main_sha"] == b.remote("rev-parse", b.main)
            if case == "state-merge":
                seen = b.remote("show", f"{b.main}:state/cves_seen.json")
                assert all(f"CVE-2099-000{n}" in seen for n in (1, 2, 3)), seen  # both sides' records, none dropped
            if case in ("fast-forward", "merge-commit"):
                assert got["runs"] == "2026-12-02T0355Z-intel", got
        finally:
            a.close()
            b.close()


def test_a_branch_name_the_workflow_refuses_is_refused():
    w = World()
    try:
        job = w.job()
        for name in ("main", "feature/x", "claude/", "claude/a;touch x", "claude/$(id)", "claude/a b", "-claude/x", "claude/../main"):
            rc, out, err = run_ci(job, "merge", "--", name)  # `--`: a name that begins with a dash is no option
            assert rc == 2 and "refused" in err and "main_changed" not in out, (name, rc, err)
            assert run_ci(job, "merge", name)[0] == 2
            if shutil.which("bash") and name not in ("claude/", "claude/../main"):  # two the workflow lets through to a failing fetch
                assert workflow(w, "branch", INPUT_BRANCH=name, REF_BRANCH="").returncode != 0, name
        assert workflow(w, "branch", INPUT_BRANCH="claude/determined-hypatia-PCpxM", REF_BRANCH="").returncode == 0
        assert run_ci(job, "merge", "claude/x", "--sha", "not-a-sha")[0] == 2
        rc, _, err = run_ci(job, "merge", "claude/never-pushed")
        assert rc == 3 and "could not fetch" in err, (rc, err)
    finally:
        w.close()


def test_merge_leaves_the_checked_out_branch_and_a_changed_tree_alone():
    """The launcher's clone after a fire: the fire branch is checked out, and files may be changed."""
    w = World()
    try:
        branch, _ = w.fire("mine", "state/cves_seen.json", SEEN.format(rows=", ".join(ROW.format(n=n) for n in (1, 2))), push=False)
        w.on_main("state/cves_seen.json", SEEN.format(rows=", ".join(ROW.format(n=n) for n in (1, 3))))
        git(w.w, "checkout", "-q", branch)
        (w.w / "README").write_text("not committed\n", encoding="utf-8")
        (w.w / "scratch.txt").write_text("not tracked\n", encoding="utf-8")
        head, status = git(w.w, "rev-parse", "HEAD"), git(w.w, "status", "--porcelain")
        rc, out, err = run_ci(w.w, "merge", branch, "--local", **IDENT)
        got = keys(out)
        assert rc == 0 and got["merged"] == "state-merge" and got["main_changed"] == "true", (rc, out, err)
        assert w.remote("log", "-1", "--format=%an|%ae|%cn|%ce", "main") == "CTI Runner|cti-runner@example.org|CTI Runner|cti-runner@example.org"
        assert got["branch_deleted"] == "false", "the branch was never on the remote"
        assert (git(w.w, "branch", "--show-current"), git(w.w, "rev-parse", "HEAD"), git(w.w, "status", "--porcelain")) == (branch, head, status)
        assert git(w.w, "worktree", "list").count("\n") == 0, "the temporary worktree is gone"
        assert git(w.w, "rev-parse", "origin/main") == w.remote("rev-parse", "main") == got["main_sha"]
        # the same call again: nothing to do, and a pushed branch is deleted then
        git(w.w, "push", "-q", "origin", branch)
        rc, out, _ = run_ci(w.w, "merge", branch, "--local")
        assert rc == 0 and keys(out)["merged"] == "already-merged" and keys(out)["branch_deleted"] == "true" and branch not in w.heads(), out
    finally:
        w.close()


def test_a_merge_that_loses_the_push_race_merges_again_on_the_new_main():
    w = World()
    try:
        branch, _ = w.fire("race", "entries/a.md", "a\n")
        job = w.job()
        real, moved = gitconf.git, []

        def racing(root, *args, **kw):
            if args[0] == "push" and args[-1].endswith(":refs/heads/main") and not moved:
                moved.append(w.on_main("entries/late.md", "a watch commit\n"))
            return real(root, *args, **kw)
        gitconf.git = racing
        try:
            rc, out, err = run_ci(job, "merge", branch)
        finally:
            gitconf.git = real
        got = keys(out)
        assert rc == 0 and "lost a race" in out and got["merged"] == "merge-commit" and got["main_changed"] == "true", (rc, out, err)
        assert moved[0] in w.remote("log", "-1", "--format=%P", "main") and w.remote("show", "main:entries/a.md") == "a"
    finally:
        w.close()


def test_the_gate_stops_a_merge_before_the_push():
    w = World()
    try:
        w.write("tools/check_run.py", "import sys\nprint('summary: 0 pass - 0 warn - 1 fail')\nsys.exit(1 if '--all' in sys.argv else 2)\n")
        w.commit("a red gate")
        git(w.w, "push", "-q", "origin", "main")
        branch, _ = w.fire("gated", "entries/a.md", "a\n")
        before = w.state()
        rc, out, err = run_ci(w.job(), "merge", branch, "--gate")
        assert rc == 1 and "the gate fails" in err and "1 fail" in out and w.state() == before, (rc, out, err)
        rc, out, _ = run_ci(w.tmp / "job", "merge", branch)
        assert rc == 0 and keys(out)["merged"] == "fast-forward"
    finally:
        w.close()


# --------------------------------------------------------------------------- two remotes, other names, a runner's checkout

def test_with_two_remotes_and_other_names_the_merge_passes_its_cases():
    for style in ("clone", "runner"):
        for case in (*CASES, "gone"):
            w = World(main="trunk", prefix="fire/", split=True)
            try:
                branch, sha = scene(w, case)
                assert branch.startswith("fire/")
                root, env = getattr(w, style)()
                pulled = w.heads(w.pull), git(w.pull, "--git-dir=.", "rev-parse", "trunk")
                rc, out, err = run_ci(root, "merge", branch, "--sha", sha, **env)
                got = keys(out)
                assert rc == 0 and (got["merged"], got["branch_deleted"], got["main_changed"]) == EXPECT[case], (style, case, rc, out, err)
                assert out.rstrip().splitlines()[-1].startswith("main_changed=")
                assert branch not in w.heads() and got["main_sha"] == w.remote("rev-parse", "trunk")
                assert (w.heads(w.pull), git(w.pull, "--git-dir=.", "rev-parse", "trunk")) == pulled, "the remote that is read from is never written"
                if case == "state-merge":
                    assert all(f"CVE-2099-000{n}" in w.remote("show", "trunk:state/cves_seen.json") for n in (1, 2, 3))
                if case == "merge-commit":
                    assert w.remote("log", "-1", "--format=%s|%an|%ae|%cn|%ce", "trunk") == (
                        f"Auto-merge {branch} into trunk|CTI Runner|cti-runner@example.org|CTI Runner|cti-runner@example.org")
                if style == "runner":
                    assert git(root, "rev-parse", "--is-shallow-repository") == "false", "what is merged is decided on the whole history"
                    assert not git(root, "branch", "--show-current"), "the runner's checkout stays as it was"
                no_token(root, out, err)
                # the names this deployment does not use are refused
                assert run_ci(root, "merge", "claude/x", **env)[0] == 2 and run_ci(root, "merge", "trunk", **env)[0] == 2
            finally:
                w.close()


def _fire(root: Path, env: dict, run: str = "2026-12-03T0355Z-intel") -> int:
    """A fire's last step in `root`: the run's files, then `publish_run.py push`."""
    for rel, text in ((f"runs/{run[:10]}/{run}.md", "---\nrun_id: x\npublish_status: pending\n---\n"), (f"work/{run}/gate.log", "log\n")):
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
    (root / "msg.txt").write_text(f"run: {run}\n\n- test\n", encoding="utf-8")
    saved = dict(os.environ)
    os.environ.update(env)
    try:
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(out):
            rc = pr.main([run, "push", "--root", str(root), "--skip-checks", "--message-file", str(root / "msg.txt")])
    finally:
        os.environ.clear()
        os.environ.update(saved)
    assert TOKEN not in out.getvalue()
    return rc


def test_a_publish_reaches_the_push_remote_from_a_clone_and_from_a_runners_checkout():
    for style in ("clone", "runner"):
        w = World(main="trunk", prefix="fire/", split=True)
        try:
            root, env = getattr(w, style)()
            # the checkout is made fit, and stands on a fire branch of this deployment
            rc, out, err = run_ci(root, "prepare", "--branch", "night", **env)
            got = keys(out)
            assert rc == 0 and got["branch"] == "fire/night" == git(root, "branch", "--show-current"), (style, rc, out, err)
            assert out.rstrip().splitlines()[-1] == "branch=fire/night" and got["main_ref"] == ("mirror/trunk" if style == "clone" else "origin/trunk")
            assert run_ci(root, "prepare", **env)[1].rstrip().endswith("branch=fire/night"), "a second call changes nothing"
            # what a prompt runs: the name it would choose, unless the launcher has put the checkout on a fire branch
            assert run_ci(root, "prepare", "--keep", "--branch", "intel-2026-12-03t0355z", **env)[1].rstrip().endswith("branch=fire/night")
            # main moves while the fire works: the mirror has it, and the sync brings it in
            late = w.on_main("entries/late.md", "another fire\n")
            rc, out, err = run_ci(root, "sync", **env)
            assert rc == 0 and keys(out)["sync"] == "merged" and (root / "entries" / "late.md").is_file(), (style, rc, out, err)
            assert run_ci(root, "sync", **env)[1].rstrip().endswith("sync=up-to-date")
            later = w.on_main("entries/later.md", "one more\n")
            head = git(root, "rev-parse", "HEAD")
            rc, out, _ = run_ci(root, "sync", "--fetch-only", **env)
            ref = run_ci(root, "config", "--ref", **env)[1].strip()
            assert rc == 0 and keys(out)["sync"] == "fetched" and git(root, "rev-parse", ref) == later and git(root, "rev-parse", "HEAD") == head
            assert git(root, "ls-tree", "-r", "--name-only", ref, "--", "runs/"), "what a prompt reads from the main branch"
            late = later
            assert _fire(root, env) == 0, style
            assert "fire/night" in w.heads() and "fire/night" not in w.heads(w.pull), "pushed to the push remote only"
            assert w.remote("show", "fire/night:runs/2026-12-03/2026-12-03T0355Z-intel.md").startswith("---")
            assert w.remote("rev-parse", "trunk") == late, "a fire never pushes the main branch"
            # the main branch is refused whatever it is called
            git(root, "checkout", "-q", "-B", "trunk")
            assert _fire(root, env) == 2
            git(root, "checkout", "-q", "fire/night")
            # the merge job, a checkout of its own
            job, job_env = w.runner("merge-job") if style == "runner" else w.clone("merge-job")
            rc, out, err = run_ci(job, "merge", "fire/night", "--sha", git(root, "rev-parse", "HEAD"), **job_env)
            got = keys(out)
            assert rc == 0 and got["main_changed"] == "true" and got["runs"] == "2026-12-03T0355Z-intel", (style, rc, out, err)
            assert "fire/night" not in w.heads() and w.remote("show", "trunk:entries/late.md") == "another fire"
            no_token(root, out, err)
            no_token(job, out, err)
        finally:
            w.close()


def test_prepare_names_the_setting_when_it_cannot_repair():
    w = World(main="trunk", prefix="fire/", split=True)
    try:
        root, env = w.runner()
        # a branch of its own when none is named, under the prefix
        rc, out, _ = run_ci(root, "prepare", **env)
        assert rc == 0 and re.fullmatch(r"fire/run-\d{8}t\d{6}z", keys(out)["branch"]), out
        # a remote that does not exist, a main branch that does not exist
        rc, _, err = run_ci(root, "prepare", **{**env, "CTIPILOT_PULL_REMOTE": "nowhere"})
        assert rc == 2 and "CTIPILOT_PULL_REMOTE" in err and "deployment.pull_remote" in err, err
        rc, _, err = run_ci(root, "prepare", **{**env, "CTIPILOT_MAIN_BRANCH": "master"})
        assert rc == 3 and "CTIPILOT_MAIN_BRANCH" in err and TOKEN not in err, err
        rc, _, err = run_ci(root, "prepare", "--branch", "a b", **env)
        assert rc == 2 and "fire branch" in err
        # a checkout that shares nothing with the main branch
        other = w.tmp / "other"
        other.mkdir()
        git(other, "init", "-q", "-b", "x")
        (other / "f").write_text("f\n", encoding="utf-8")
        git(other, "add", "f")
        git(other, "commit", "-q", "-m", "alone")
        git(other, "remote", "add", "origin", str(w.pull))
        rc, _, err = run_ci(other, "prepare", **{k: v for k, v in env.items() if k != "CTIPILOT_PUSH_REMOTE"})
        assert rc == 2 and "share no commit" in err, (rc, err)
        # a setting that cannot be used stops every step with exit 2 and names the variable
        rc, _, err = run_ci(root, "config", **{**env, "CTIPILOT_PUBLISH": "direct"})
        assert rc == 2 and "CTIPILOT_PUBLISH" in err
    finally:
        w.close()


def test_prepare_stands_on_a_fire_branch_also_when_a_later_check_fails():
    """A fire that goes on after a failed `prepare` must not write on the main
    branch: the old Phase 0 lines switched the branch whatever the fetch did."""
    w = World(main="trunk", prefix="fire/", split=True)
    try:
        root, env = w.runner()
        rc, _, err = run_ci(root, "prepare", "--keep", "--branch", "intel-x", **{**env, "CTIPILOT_MAIN_BRANCH": "master"})
        assert rc == 3 and git(root, "branch", "--show-current") == "fire/intel-x", (rc, err, git(root, "branch", "--show-current"))
        # a clone that stands on the main branch and cannot reach its remote
        clone = w.tmp / "onmain"
        git(w.tmp, "clone", "-q", "--branch", "trunk", w.pull.as_uri(), str(clone))
        gone = {k: v for k, v in env.items() if k not in ("CTIPILOT_PULL_REMOTE", "CTIPILOT_PUSH_REMOTE")}
        git(clone, "remote", "set-url", "origin", (w.tmp / "nowhere.git").as_uri())
        rc, _, err = run_ci(clone, "prepare", "--keep", "--branch", "intel-y", **gone)
        assert rc == 3 and git(clone, "branch", "--show-current") == "fire/intel-y", (rc, err, git(clone, "branch", "--show-current"))
    finally:
        w.close()


def test_a_shallow_checkout_of_an_older_commit_is_deepened_to_the_main_branch():
    """A runner's job can start on a commit that the main branch has left behind."""
    w = World(main="trunk", prefix="fire/", split=True)
    try:
        for n in range(3):
            w.on_main(f"entries/{n}.md", "x\n")
        root, env = w.runner()
        for n in range(3, 6):
            w.on_main(f"entries/{n}.md", "x\n")
        rc, out, err = run_ci(root, "prepare", **env)
        assert rc == 0, (rc, out, err)
        assert git(root, "merge-base", "HEAD", "origin/trunk") == git(root, "rev-parse", "HEAD")
        assert run_ci(root, "sync", **env)[0] == 0 and (root / "entries" / "5.md").is_file()
        full, env = w.runner("full")
        assert run_ci(full, "prepare", "--full", **env)[0] == 0 and git(full, "rev-parse", "--is-shallow-repository") == "false"
    finally:
        w.close()


# --------------------------------------------------------------------------- cve-watch

def test_the_watch_survives_a_lost_push_race_and_says_what_changed():
    for style in ("job", "clone", "runner"):
        w = World(main="trunk", prefix="fire/", split=True) if style != "job" else World()
        try:
            root, env = (w.job(), {}) if style == "job" else getattr(w, style)()
            main = w.main
            if style == "clone":
                git(root, "checkout", "-q", "--detach")
            race = w.tmp / "race.py"
            race.write_text(
                "import subprocess\n"
                f"for cmd in (['git', 'commit', '-q', '--allow-empty', '-m', 'a fire merged'], ['git', 'push', '-q', 'origin', {main!r}]):\n"
                f"    subprocess.run(cmd, cwd={str(w.w)!r}, check=True)\n", encoding="utf-8")
            output = w.tmp / "pipeline-output"
            rc, out, err = run_ci(root, "cve-watch", WATCH_STUB_RACE=str(race), CTIPILOT_OUTPUT=str(output), **env)
            got = keys(out)
            assert rc == 0 and got == {**got, "pushed": "true", "attempts": "2", "main_changed": "true"}, (style, rc, out, err)
            assert "push attempt 1 failed" in out and out.rstrip().splitlines()[-1] == "main_changed=true"
            assert output.read_text(encoding="utf-8").splitlines()[-1] == "main_changed=true" and "pushed=true" in output.read_text(encoding="utf-8")
            log = w.remote("log", "-3", "--format=%s", main).splitlines()
            assert re.fullmatch(r"cve-watch: \d{4}-\d{2}-\d{2}T\d{2}:\d{2}Z", log[0]) and log[1] == "a fire merged", log
            assert w.remote("show", "--name-only", "--format=", main) == "state/cve_stream.json", "only the paths the watch names"
            assert w.remote("show", f"{main}:state/cve_stream.json") == "read on " + w.remote("rev-parse", f"{main}~1"), "read again on the new main"
            assert got["main_sha"] == w.remote("rev-parse", main)
            # nothing new: no commit, no push, and the pipeline starts no build
            before = w.remote("rev-parse", main)
            rc, out, _ = run_ci(root, "cve-watch", WATCH_STUB_QUIET="1", **env)
            assert rc == 0 and keys(out)["pushed"] == "false" and out.rstrip().endswith("main_changed=false") and w.remote("rev-parse", main) == before
            no_token(root, out, err)
        finally:
            w.close()


def test_the_watch_refuses_a_fire_branch_and_a_changed_checkout():
    w = World()
    try:
        job = w.job()
        (job / "README").write_text("changed\n", encoding="utf-8")
        rc, out, err = run_ci(job, "cve-watch")
        assert rc == 2 and "changes of its own" in err and "main_changed" not in out, (rc, err)
        git(job, "checkout", "-q", "--", "README")
        git(job, "checkout", "-q", "-b", "claude/x")
        assert run_ci(job, "cve-watch")[0] == 2
        git(job, "checkout", "-q", "main")
        git(job, "commit", "-q", "--allow-empty", "-m", "never pushed")
        rc, _, err = run_ci(job, "cve-watch")
        assert rc == 2 and "holds commits" in err and w.remote("log", "-1", "--format=%s", "main") == "base", (rc, err)
        # a push that is refused each time: three attempts, exit 3, and the checkout is clean again
        git(job, "reset", "-q", "--hard", "origin/main")
        hook = w.push / "hooks" / "pre-receive"
        hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
        hook.chmod(0o755)
        rc, out, err = run_ci(job, "cve-watch")
        assert rc == 3 and "after 3 attempts" in err and out.rstrip().endswith("main_changed=false"), (rc, out, err)
        assert git(job, "rev-parse", "HEAD") == w.remote("rev-parse", "main") and not git(job, "status", "--porcelain", "--untracked-files=no")
        # the watch itself fails: nothing is committed
        hook.unlink()
        (job / "tools" / "vuln.py").write_text("import sys\nprint('no source'); sys.exit(1)\n", encoding="utf-8")
        git(job, "commit", "-q", "-am", "a broken watch")
        git(job, "push", "-q", "origin", "main")
        assert run_ci(job, "cve-watch")[0] == 1
    finally:
        w.close()


# --------------------------------------------------------------------------- fire-watch, site, config

def test_fire_watch_reads_the_age_of_the_newest_intel_fire():
    w = World(main="trunk", prefix="fire/", split=True)
    try:
        root, env = w.runner()
        rc, out, err = run_ci(root, "fire-watch", **env)
        assert rc == 1 and "no intel fire for" in err and keys(out)["fire_ok"] == "false" and keys(out)["newest"] == "2026-11-30T0355Z-intel", (rc, out, err)
        now = datetime.now(timezone.utc)
        young, audit = now - timedelta(hours=40), now - timedelta(hours=1)
        w.on_main(f"runs/{young:%Y-%m-%d}/{young:%Y-%m-%dT%H%MZ}-intel.md", "---\n---\n")
        w.on_main(f"runs/{audit:%Y-%m-%d}/{audit:%Y-%m-%dT%H%MZ}-audit.md", "---\n---\n")  # an audit is no intel fire
        rc, out, err = run_ci(root, "fire-watch", **env)
        assert rc == 1 and keys(out)["age_hours"] == "40" and "threshold 36 h" in err, (rc, out, err)
        assert run_ci(root, "fire-watch", "--max-age-hours", "48", **env)[0] == 0
        rc, out, _ = run_ci(root, "fire-watch", "--no-fetch", CTIPILOT_FIRE_MAX_AGE_HOURS="41", **env)
        assert rc == 0 and keys(out) == {"newest": f"{young:%Y-%m-%dT%H%MZ}-intel", "age_hours": "40", "max_age_hours": "41", "fire_ok": "true"}, out
        for bad in ("0", "36h", "10000", "-1"):
            assert run_ci(root, "fire-watch", "--no-fetch", CTIPILOT_FIRE_MAX_AGE_HOURS=bad, **env)[0] == 2, bad
        assert git(root, "status", "--porcelain") == "" and not git(root, "branch", "--show-current"), "it only reads"
        w.on_main("runs/2026-11-30/2026-11-30T0355Z-intel.md", "")
        git(w.w, "rm", "-q", "-r", "runs")
        w.commit("no records")
        git(w.w, "push", "-q", "origin", "trunk")
        w.mirror()
        rc, _, err = run_ci(root, "fire-watch", **env)
        assert rc == 1 and "no intel run record" in err, (rc, err)
        rc, _, err = run_ci(root, "fire-watch", **{**env, "CTIPILOT_PULL_REMOTE": (w.tmp / "missing.git").as_uri()})
        assert rc == 3 and "could not fetch" in err, (rc, err)
    finally:
        w.close()


def test_site_builds_where_it_is_told_and_refuses_a_directory_with_other_files():
    tmp = Path(tempfile.mkdtemp(prefix="ci-site-test-")).resolve()
    try:
        root = tmp / "repo"
        (root / "site").mkdir(parents=True)
        (root / "site" / "build.py").write_text(
            "import os, pathlib, sys\n"
            "out = pathlib.Path(os.environ.get('CTIPILOT_SITE_OUT') or pathlib.Path(__file__).parent / '_site')\n"
            "if os.environ.get('SITE_STUB_FAILS'): sys.exit(3)\n"
            "(out / 'data').mkdir(parents=True, exist_ok=True)\n"
            "(out / 'data' / 'briefbook.json').write_text('{}')\n", encoding="utf-8")
        git(root, "init", "-q", ".")

        def site(*args: str, **env: str) -> tuple[int, str, str]:
            p = subprocess.run([sys.executable, str(_HERE / "ci.py"), "--root", str(root), "site", *args], capture_output=True,
                               text=True, cwd=tmp, env={**os.environ, **env})
            return p.returncode, p.stdout, p.stderr
        rc, out, _ = site()
        assert rc == 0 and out.rstrip().endswith(f"site_out={root / 'site' / '_site'}") and (root / "site/_site/data/briefbook.json").is_file()
        rc, out, _ = site("--out", str(tmp / "public"))
        assert rc == 0 and keys(out)["site_out"] == str(tmp / "public") and (tmp / "public/data/briefbook.json").is_file(), out
        assert site("--out", str(tmp / "public"))[0] == 0, "an earlier build is built over"
        rc, out, _ = site(CTIPILOT_SITE_OUT="pages")  # a relative path counts from where the command runs
        assert rc == 0 and (tmp / "pages/data/briefbook.json").is_file() and keys(out)["site_out"] == str(tmp / "pages")
        (tmp / "docs").mkdir()
        (tmp / "docs" / "keep.md").write_text("mine\n", encoding="utf-8")
        for bad in (tmp / "docs", root, tmp, tmp / "docs" / "keep.md"):
            rc, _, err = site("--out", str(bad))
            assert rc == 2 and "refused" in err, (bad, rc, err)
        assert (tmp / "docs" / "keep.md").read_text() == "mine\n"
        assert site(SITE_STUB_FAILS="1")[0] == 1
        # the real build reads the same variable in one place
        p = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, 'site'); import build; print(build.OUT)"],
                           capture_output=True, text=True, cwd=ROOT, env={**os.environ, "CTIPILOT_SITE_OUT": str(tmp / "x")})
        assert p.returncode == 0 and p.stdout.strip() == str(tmp / "x"), (p.stdout, p.stderr[-300:])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_config_prints_every_setting_its_source_and_no_secret():
    w = World()
    try:
        job = w.job()
        git(job, "remote", "set-url", "origin", f"https://bot:{TOKEN}@git.example.org/soc/cti.git")  # as some runners leave it
        rc, out, err = run_ci(job, "config", CTIPILOT_GIT_TOKEN=TOKEN, CTIPILOT_MAIN_BRANCH="trunk", CTIPILOT_PUSH_REMOTE="https://push.example.org/cti.git")
        assert rc == 0 and TOKEN not in out + err and "https://***@git.example.org/soc/cti.git" in out, out
        for line in ("pull_remote    origin", "[default, CTIPILOT_PULL_REMOTE]", "[environment, CTIPILOT_PUSH_REMOTE]", "main_branch    trunk",
                     "branch_prefix  claude/", "publish        branch", "token          set"):
            assert line in out, (line, out)
        assert run_ci(job, "config", "--ref")[1] == "origin/main\n"
        assert run_ci(job, "config", "--ref", "--push", CTIPILOT_PUSH_REMOTE="https://push.example.org/cti.git")[1] == "ctipilot-push/main\n"
        assert run_ci(job, "config", "--get", "branch_prefix", CTIPILOT_BRANCH_PREFIX="fire/")[1] == "fire/\n"
        assert run_ci(job, "config", "--get", "nothing")[0] == 2
        # the profile is read where no variable is set
        (job / "config").mkdir()
        (job / "config" / "org-profile.yaml").write_text(
            'deployment:\n  site_url: ""\n  main_branch: "trunk"\n  branch_prefix: "fire/"\n  push_remote: "forge"\n  publish: "merge"\n', encoding="utf-8")
        rc, out, _ = run_ci(job, "config", CTIPILOT_BRANCH_PREFIX="run/")
        for line in ("main_branch    trunk  [profile", "branch_prefix  run/  [environment", "publish        merge  [profile", "push_remote    forge (no such remote"):
            assert line in out, (line, out)
        # a failing fetch repeats the address: without the token and without what stands before the @
        clean = {k: "" for k in ("http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "all_proxy")}
        (job / "config" / "org-profile.yaml").unlink()
        git(job, "remote", "set-url", "origin", f"http://bot:{TOKEN}@127.0.0.1:1/cti.git")
        rc, out, err = run_ci(job, "sync", CTIPILOT_GIT_TOKEN=TOKEN, **clean)
        assert rc == 3 and "could not fetch main from origin" in err and TOKEN not in out + err, (rc, out, err.replace(TOKEN, "<THE TOKEN>"))
    finally:
        w.close()


def test_git_runs_one_command_with_the_token_and_prints_no_secret():
    w = World()
    try:
        job = w.job()
        git(job, "remote", "add", "forge", f"https://bot:{TOKEN}@127.0.0.1:1/cti.git")
        clean = {k: "" for k in ("http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "all_proxy")}
        here = os.getcwd()
        os.chdir(job)
        try:
            rc, out, err = run_ci(job, "git", "--", "rev-parse", "--abbrev-ref", "HEAD")
            assert (rc, out) == (0, "main\n"), (rc, out, err)
            rc, out, err = run_ci(job, "git", "--", "remote", "get-url", "forge", CTIPILOT_GIT_TOKEN=TOKEN)
            assert rc == 0 and out == "https://***@127.0.0.1:1/cti.git\n", out.replace(TOKEN, "<THE TOKEN>")
            rc, out, err = run_ci(job, "git", "--", "fetch", "forge", CTIPILOT_GIT_TOKEN=TOKEN, CTIPILOT_PUSH_REMOTE="forge", **clean)
            assert rc not in (0, 2) and TOKEN not in out + err, (rc, (out + err).replace(TOKEN, "<THE TOKEN>"))
            assert run_ci(job, "git")[0] == 2
        finally:
            os.chdir(here)
        no_token(w.w, out, err)
    finally:
        w.close()


def test_every_step_documents_its_exit_codes():
    for step in ci.STEPS:
        rc, out, _ = run_ci(ROOT, step, "--help")
        assert rc == 0 and "Exit codes" in out, step
    rc, out, _ = run_ci(ROOT, "--help")
    assert rc == 0 and all(word in out for word in ("main_changed=true", "CTIPILOT_OUTPUT", "Exit codes", *ci.STEPS)), out
    assert ci.GATE == ("tools/check_run.py", "--all", "--no-build-tests", "--no-link-check")


# --------------------------------------------------------------------------- publish mode `merge`

def test_in_publish_mode_merge_the_poll_does_not_wait_and_says_who_merges():
    """`run_record.py publish` behind `publish_run.py live`: nobody merges while the session runs."""
    import compose_prompts as cp  # noqa: PLC0415
    import run_record as rr  # noqa: PLC0415
    run = "2026-12-03T0355Z-intel"
    saved = cp.deployment, rr._poll_main, rr._poll_site, rr.set_keys, rr.record_path
    looks, written = [], []
    args = type("A", (), {"run_id": run, "status": None, "note": None, "provisional": True, "deadline_seconds": 540})
    try:
        rr.record_path = lambda rid: rr.ROOT / "runs" / rid[:10] / f"{rid}.md"
        rr.set_keys = lambda rid, pairs, **kw: written.append(pairs)
        rr._poll_site = lambda *a: True
        for publish, landed, want_rc, want_written in (("merge", False, 0, 0), ("merge", True, 0, 1), ("branch", False, 3, 0), ("", True, 0, 1)):
            cp.deployment = lambda *a, p=publish: {"site_url": "", "main_branch": "trunk", "confirm": "main", "publish": p}
            rr._poll_main = lambda rel, deadline, interval, main="main", ok=landed: looks.append(deadline - rr.datetime.now().timestamp()) or ok
            looks.clear()
            written.clear()
            with contextlib.redirect_stdout(io.StringIO()) as out:
                rc = rr.cmd_publish(args)
            assert (rc, len(written)) == (want_rc, want_written), (publish, landed, rc, written, out.getvalue())
            if publish == "merge":
                assert looks[0] <= rr.POLL_STEP + 1, f"one look, no wait: {looks}"
                assert landed or ("the launcher merges this branch after the session" in out.getvalue() and "deployment.publish: merge" in out.getvalue())
                assert not landed or written[0]["publish_status"] == "ok"
            else:
                assert looks[0] > 500, f"the default mode waits as before: {looks}"
    finally:
        cp.deployment, rr._poll_main, rr._poll_site, rr.set_keys, rr.record_path = saved


def test_in_publish_mode_merge_the_launcher_brings_the_fire_to_main_after_the_session():
    """The sequence the launcher runs once the agent's process has ended:
    `ci.py merge <branch> --local`, `publish_run.py <run-id> live`, and the merge again for the status."""
    run = "2026-12-03T0355Z-intel"
    w = World(main="trunk", prefix="fire/", split=True)
    try:
        root, env = w.clone()
        env = {**env, "CTIPILOT_PUBLISH": "merge"}
        assert run_ci(root, "prepare", "--branch", "night", **env)[0] == 0
        # In the session: a second push does not wait for a merge that nobody runs now.
        saved = pr.await_merge
        pr.await_merge = lambda *a, **kw: (_ for _ in ()).throw(AssertionError("waited for a merge"))
        try:
            assert _fire(root, env, run) == 0
            (root / "work" / run / "late.log").write_text("late\n", encoding="utf-8")
            assert _fire(root, env, run) == 0
        finally:
            pr.await_merge = saved
        assert w.remote("rev-parse", "fire/night") == git(root, "rev-parse", "HEAD") and w.remote("log", "-1", "--format=%s", "trunk") == "base"
        # After the session.
        rc, out, err = run_ci(root, "merge", "fire/night", "--local", **env)
        got = keys(out)
        assert rc == 0 and got["main_changed"] == "true" and got["runs"] == run and got["branch_deleted"] == "true", (rc, out, err)
        assert git(root, "branch", "--show-current") == "fire/night"
        # `live` finds the record on the main branch at once and amends it on the fire branch
        (root / "tools" / "run_record.py").write_text(
            "import pathlib, subprocess, sys\n"
            f"rel = 'runs/{run[:10]}/{run}.md'\n"
            "on_main = subprocess.run(['git', 'cat-file', '-e', 'forge/trunk:' + rel]).returncode == 0\n"
            "if not on_main: print('publish: pending'); sys.exit(0)\n"
            "p = pathlib.Path(rel); p.write_text(p.read_text().replace('publish_status: pending', 'publish_status: ok'))\n"
            "print('publish: ok (run record on forge/trunk)')\n", encoding="utf-8")
        saved_env = dict(os.environ)
        os.environ.update(env)
        try:
            with contextlib.redirect_stdout(io.StringIO()) as said:
                assert pr.main([run, "live", "--root", str(root), "--deadline-seconds", "1"]) == 0, said.getvalue()
        finally:
            os.environ.clear()
            os.environ.update(saved_env)
        assert "publish-status amendment pushed" in said.getvalue() and TOKEN not in said.getvalue(), said.getvalue()
        rc, out, err = run_ci(root, "merge", "fire/night", "--local", **env)
        got = keys(out)
        assert rc == 0 and got["merged"] == "fast-forward" and got["branch_deleted"] == "true", (rc, out, err)
        assert "publish_status: ok" in w.remote("show", f"trunk:runs/{run[:10]}/{run}.md") and w.heads() == ["trunk"]
        assert w.remote("log", "-1", "--format=%s", "trunk") == f"run: {run} publish-status"
        no_token(root, out, err)
    finally:
        w.close()


def main() -> int:
    if shutil.which("git") is None:
        print("skip: no git")
        return 0
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"  ok   {t.__name__}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"  FAIL {t.__name__}: {exc!r}"[:3000])
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Offline self-test for `tools/publish_run.py`.

    python3 tools/test_publish_run.py

Each git case builds a throwaway repository with a bare `origin` and stub
tools (the gate, the retro check, merge_state) in a temp directory, so the
real store, network and remote are never touched. The cases pin what the
publishing chain must never get wrong: nothing is committed when the gate or
the retro check fails, the commit holds the fire's paths and anything staged
before, `main` is refused, a failed push keeps the local commit, and the
generated commit message takes every count from disk.
"""
from __future__ import annotations

import contextlib
import importlib.util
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
for _name in [k for k in os.environ if k.startswith("CTIPILOT_")]:
    del os.environ[_name]  # a runner's own git settings (tools/gitconf.py) never reach these made-up repositories
spec = importlib.util.spec_from_file_location("publish_run_under_test", _HERE / "publish_run.py")
pr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pr)
pr.time.sleep = lambda s: None  # the push retry and the merge wait never really sleep here

RUN = "2026-12-03T0355Z-intel"
ENV = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.org",
       "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.org"}


def git(root: Path, *args: str) -> str:
    bare = ["--git-dir=."] if (root / "HEAD").is_file() else []  # the remote, which git may enter only by name
    return subprocess.run(["git", *bare, *args], cwd=root, check=True, capture_output=True, text=True,
                          env=ENV).stdout


def _stub(root: Path, name: str, code: int, out: str = "") -> None:
    (root / "tools" / name).write_text(f"import sys\nprint({out!r})\nsys.exit({code})\n", encoding="utf-8")


GATE_WARN = ("summary: 9 pass · 1 warn · 0 fail\n\nWARNINGS (not blocking, but the zero-warning discipline "
             "applies):\n  - run-facts: pasted line differs from disk\n")


class Repo:
    def __init__(self, gate: int = 0, retro: int = 0, gate_out: str | None = None):
        self.tmp = Path(tempfile.mkdtemp(prefix="publish-run-test-"))
        self.remote = self.tmp / "origin.git"
        self.root = self.tmp / "work-tree"
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(self.remote)], check=True, env=ENV)
        self.root.mkdir()
        git(self.root, "init", "-q", "-b", "main")
        git(self.root, "remote", "add", "origin", str(self.remote))
        (self.root / "tools").mkdir()
        (self.root / "state").mkdir()
        (self.root / "state" / "cves_seen.json").write_text('{"cves": []}\n', encoding="utf-8")
        (self.root / "README").write_text("x\n", encoding="utf-8")
        git(self.root, "add", ".")
        git(self.root, "commit", "-qm", "base")
        git(self.root, "push", "-q", "origin", "main")
        git(self.root, "checkout", "-q", "-b", "claude/test-branch")
        _stub(self.root, "check_run.py", gate,
              gate_out or ("summary: 1 pass · 0 warn · 0 fail" if gate == 0 else "FAIL x"))
        _stub(self.root, "retro.py", retro, "retro: ok" if retro == 0 else "retro: unanswered")
        _stub(self.root, "merge_state.py", 1)
        (self.root / "runs" / "2026-12-03").mkdir(parents=True)
        (self.root / "runs" / "2026-12-03" / f"{RUN}.md").write_text("---\nrun_id: x\n---\n", encoding="utf-8")
        (self.root / "work" / RUN).mkdir(parents=True)
        (self.root / "work" / RUN / "gate.log").write_text("log\n", encoding="utf-8")
        (self.root / "msg.txt").write_text(f"run: {RUN}\n\n- test\n", encoding="utf-8")

    def push(self, *extra: str) -> int:
        return pr.main([RUN, "push", "--root", str(self.root), "--message-file", str(self.root / "msg.txt"),
                        *extra])

    def close(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


def test_another_main_branch_is_synced_and_never_pushed_from():
    r = Repo()
    saved = pr._deployment
    try:
        pr._deployment = lambda root: {"site_url": "", "main_branch": "trunk", "confirm": "none"}
        git(r.root, "push", "-q", "origin", "main:trunk")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 0
        assert "push: sync nothing new on origin/trunk" in buf.getvalue(), buf.getvalue()
        git(r.root, "checkout", "-q", "-b", "trunk")
        with contextlib.redirect_stdout(io.StringIO()):
            assert r.push() == 2, "a push from the main branch"
    finally:
        pr._deployment = saved
        r.close()


def test_the_default_branch_of_the_remote_is_refused_without_any_setting():
    """Known from the checkout or, when that does not record it, from the remote."""
    for recorded in (True, False):
        r = Repo()
        try:
            git(r.root, "push", "-q", "origin", "main:trunk")
            git(r.remote, "symbolic-ref", "HEAD", "refs/heads/trunk")
            git(r.root, "fetch", "-q", "origin")
            subprocess.run(["git", "remote", "set-head", "origin", *(["trunk"] if recorded else ["--delete"])],
                           cwd=r.root, capture_output=True, env=ENV)
            before = git(r.root, "rev-parse", "origin/trunk")
            git(r.root, "checkout", "-q", "-b", "trunk")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                assert r.push() == 2, recorded
                assert pr.main([RUN, "live", "--root", str(r.root)]) == 2, recorded
            assert "feature branch" in buf.getvalue(), buf.getvalue()
            assert git(r.root, "rev-parse", "HEAD") == before == git(r.remote, "rev-parse", "trunk")
            git(r.root, "checkout", "-q", "claude/test-branch")
            with contextlib.redirect_stdout(io.StringIO()):
                assert r.push() == 0, "a feature branch still goes through"
            assert git(r.remote, "rev-parse", "trunk") == before
        finally:
            r.close()


def test_each_confirm_mode_pushes_the_same_and_only_none_skips_the_wait():
    """`site` and `main` push byte for byte what a repository without the
    setting pushes, `none` leaves out only the wait for an earlier merge."""
    saved = pr._deployment, pr.await_merge
    got = {}
    try:
        for mode in ("default", "site", "main", "none"):
            r = Repo()
            waits = []
            pr.await_merge = lambda root, branch, **kw: waits.append(branch) or ""
            pr._deployment = saved[0] if mode == "default" else (
                lambda root, m=mode: {"site_url": "https://x.example/", "main_branch": "main", "confirm": m})
            # another fire's merge, so the sync writes a merge commit
            other = r.tmp / "other"
            subprocess.run(["git", "clone", "-q", str(r.remote), str(other)], check=True, env=ENV)
            (other / "f").write_text("x\n", encoding="utf-8")
            git(other, "add", "f")
            git(other, "commit", "-qm", "other")
            git(other, "push", "-q", "origin", "main")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                assert r.push() == 0, buf.getvalue()
            head = git(r.root, "rev-parse", "--short", "HEAD").strip()
            got[mode] = (buf.getvalue().replace(head, "HEAD"),
                         git(r.root, "log", "--format=%s", "--first-parent"),
                         git(r.remote, "ls-tree", "-r", "claude/test-branch"), waits)
            r.close()
        assert got["site"] == got["default"] and got["main"] == got["default"], got
        assert got["default"][3] == ["claude/test-branch"] and got["none"][3] == [], got
        assert got["none"][:3] == got["default"][:3], got
        assert "sync: merge origin/main into claude/test-branch before publish" in got["default"][1], got
    finally:
        pr._deployment, pr.await_merge = saved


def test_a_key_of_the_container_in_the_diff_stops_the_push():
    r = Repo()
    key, other = "jina_" + "a1b2c3d4" * 5, "tok_" + "z9y8x7w6" * 3
    names = {"JINA_API_KEYS": f"short, {key}", "SOME_SERVICE_TOKEN": other, "SHORT_KEY": "abc",
             "PATH_KEY": str(r.root / "msg.txt"), "PLAIN_VAR": "plain-value-of-some-length"}
    saved = {k: os.environ.get(k) for k in names}
    os.environ.update(names)
    try:
        log = r.root / "work" / RUN / "gate.log"
        log.write_text(f"x\nplain-value-of-some-length abc {r.root}/msg.txt\nurl?key={key}&n=1\n", encoding="utf-8")
        (r.root / "work" / RUN / "raw.bin").write_bytes(b"\x00\xff" + other.encode() + b"\x00")
        before = git(r.root, "rev-parse", "HEAD")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 1
        out = buf.getvalue()
        assert f"JINA_API_KEYS in work/{RUN}/gate.log" in out, out
        assert f"SOME_SERVICE_TOKEN in work/{RUN}/raw.bin" in out, out
        assert key not in out and other not in out and "SHORT_KEY" not in out and "PATH_KEY" not in out, out
        assert git(r.root, "rev-parse", "HEAD") == before, "nothing committed"
        log.write_text("clean\n", encoding="utf-8")
        (r.root / "work" / RUN / "raw.bin").unlink()
        with contextlib.redirect_stdout(io.StringIO()):
            assert r.push() == 0, "taken out, the push goes through"
        # a value in a commit that nobody pushed yet leaves with the push, also when a later one takes it out
        (r.root / "old").write_text(key + "\n", encoding="utf-8")
        git(r.root, "add", "old")
        git(r.root, "commit", "-qm", "leak")
        leak = git(r.root, "rev-parse", "HEAD").strip()
        git(r.root, "rm", "-q", "old")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 1
        out = buf.getvalue()
        assert "never pushed" in out and "JINA_API_KEYS in old" in out and key not in out, out
        assert git(r.root, "rev-parse", "HEAD").strip() == leak, "nothing committed"
        # the way out it prints: one soft reset, and nothing of the fire is lost
        base = re.search(r"git reset --soft ([0-9a-f]{12})", out)[1]
        git(r.root, "reset", "-q", "--soft", base)
        with contextlib.redirect_stdout(io.StringIO()):
            assert r.push() == 0
        assert key not in git(r.root, "log", "-p", "--format=%B", "origin/main..HEAD")
        # a message is published like a file
        git(r.root, "commit", "-q", "--allow-empty", "-m", f"note {key}")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 1
        assert "JINA_API_KEYS in a commit message" in buf.getvalue() and key not in buf.getvalue(), buf.getvalue()
        (r.root / "old").write_text(key + "\n", encoding="utf-8")
        git(r.root, "add", "old")
        git(r.root, "commit", "-qm", "leak again")
        git(r.root, "rm", "-q", "old")
        # a commit that removes a key which is public already is what an operator wants to push
        git(r.root, "push", "-q", "origin", "HEAD:refs/heads/published")
        git(r.root, "fetch", "-q", "origin")
        with contextlib.redirect_stdout(io.StringIO()):
            assert r.push() == 0
    finally:
        for k, v in saved.items():
            os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)
        r.close()


def test_a_key_in_a_file_name_is_never_printed():
    r = Repo()
    key, other = "jina_" + "a1b2c3d4" * 5, "pat_" + "z9y8x7w6" * 3
    names = {"JINA_API_KEYS": f"{key[:30]},{key}", "GH_PAT": f'"{other}"'}
    saved = {k: os.environ.get(k) for k in names}
    os.environ.update(names)
    try:
        (r.root / "work" / RUN / f"page-{key}.html").write_text("x\n", encoding="utf-8")
        (r.root / "work" / RUN / "raw.txt").write_text(f"v={other}\n", encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            assert r.push() == 1
        out = buf.getvalue()
        assert f"JINA_API_KEYS in work/{RUN}/page-***.html" in out, out
        assert f"GH_PAT in work/{RUN}/raw.txt" in out, "a quoted value and a short variable name"
        assert key[:30] not in out and key[30:] not in out and other not in out, out
        assert pr.mask_keys(f"error: open({key})") == "error: open(***)"
    finally:
        for k, v in saved.items():
            os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)
        r.close()


def test_key_variable_names():
    for name in ("JINA_API_KEYS", "GH_PAT", "DB_PASS", "TOKEN", "OPENAI_APIKEY", "SERVICE_CREDENTIALS", "X_PASSWORD"):
        assert pr.KEY_VAR_RE.search(name), name
    for name in ("SSH_ASKPASS", "PATH", "MAX_TOKENS_PER_CALL", "MONKEY", "GIT_COMPAT"):
        assert not pr.KEY_VAR_RE.search(name), name


def test_platform_files_are_named_and_threat_model_records_are_staged():
    r = Repo()
    try:
        for p in ("threat-model/events/EVT-2027-x.md", "state/threat_model.json", "state/cve_stream.json", "state/vuln/advisories.json", "tools/new_tool.py", "docs/x.md"):
            (r.root / p).parent.mkdir(parents=True, exist_ok=True)
            (r.root / p).write_text("x\n", encoding="utf-8")
        # Under intel/, only what this fire wrote from a provider's answer: its front matter names the run. A drop
        # of the operator stays the operator's, whatever its name, and so does the file of another fire.
        front = "---\ntitle: \"A report\"\nprovider: \"Example Intel\"\ndate: 2026-11-30\nref: \"%s\"\n%s---\n\nrun: " + RUN + " in the text\n"
        for p, ref, mark in (("intel/2026-12-01/provider-example-intel-a1.md", "a1", f"run: {RUN}\n"),
                             ("intel/2026-11-30/provider-example-intel-b2.md", "b2", f'run: "{RUN}"\n'),
                             ("intel/2026-12-01/provider-x-flash-c3.md", "c3", ""),
                             ("intel/2026-12-01/provider-example-intel-d4.md", "d4", "run: 2026-11-30T0600Z\n"),
                             ("intel/2026-12-01/a-drop.md", "e5", "")):
            (r.root / p).parent.mkdir(parents=True, exist_ok=True)
            (r.root / p).write_text(front % (ref, mark), encoding="utf-8")
        git(r.root, "add", "tools/new_tool.py", "docs/x.md")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 0
        files = git(r.root, "ls-tree", "-r", "--name-only", "HEAD")
        assert "threat-model/events/EVT-2027-x.md" in files and all(p in files for p in ("state/threat_model.json", "state/cve_stream.json", "state/vuln/advisories.json")), files
        assert "intel/2026-12-01/provider-example-intel-a1.md" in files and "intel/2026-11-30/provider-example-intel-b2.md" in files, files
        assert not any(n in files for n in ("a-drop.md", "provider-x-flash-c3.md", "provider-example-intel-d4.md")), files
        # the stub tools of Repo() are untracked, so only the staged one is in the commit
        assert "platform files in this commit: tools/new_tool.py\n" in buf.getvalue(), buf.getvalue()
        assert "\n- platform files: tools/x.py, site/y.py\n" in pr.commit_message(RUN, {}, {}, ["tools/x.py", "site/y.py"])
        assert "platform" not in pr.commit_message(RUN, {}, {}, [])
        with contextlib.redirect_stdout(io.StringIO()) as b2:
            (r.root / "work" / RUN / "n.txt").write_text("n\n", encoding="utf-8")
            assert r.push() == 0
        assert "platform files" not in b2.getvalue(), b2.getvalue()
    finally:
        r.close()


def test_gate_failure_commits_nothing():
    r = Repo(gate=1)
    try:
        assert r.push() == 1
        assert git(r.root, "log", "--oneline").count("\n") == 1, "a commit was made"
        assert git(r.root, "diff", "--cached", "--name-only") == ""
    finally:
        r.close()
    r = Repo(retro=1)
    try:
        assert r.push() == 1
        assert git(r.root, "log", "--oneline").count("\n") == 1
    finally:
        r.close()


def test_the_site_build_runs_beside_the_gate_and_a_broken_one_needs_accept_warnings():
    r = Repo()
    try:
        site = r.root / "site"
        site.mkdir()
        (site / "build.py").write_text("raise KeyError('slug')\n", encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 4
        assert "site build FAILED: python3 site/build.py exit 1" in buf.getvalue() and "KeyError" in buf.getvalue(), buf.getvalue()
        assert git(r.root, "log", "--oneline").count("\n") == 1, "a commit was made"
        (site / "build.py").write_text(
            "import sys\nprint('SELF-CHECK WARNINGS (non-blocking):', file=sys.stderr)\n"
            "print('  \u00b7 raw markdown in feed.xml', file=sys.stderr)\nsys.stderr.flush()\n"
            "print('built x \u00b7 writes=1')\n", encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 4
        assert "site build: raw markdown in feed.xml" in buf.getvalue() and "writes=1" not in buf.getvalue()
        (site / "build.py").write_text("print('built x')\n", encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 0
        assert "full gate and site build pass" in buf.getvalue(), buf.getvalue()
    finally:
        r.close()
    r = Repo()
    saved = pr.BUILD_MAX
    try:  # a hung build is a failed build, and an accepted failure still commits the run
        (r.root / "site").mkdir()
        (r.root / "site" / "build.py").write_text("import time\ntime.sleep(60)\n", encoding="utf-8")
        pr.BUILD_MAX = 1
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 4
        assert "ran past 1 s and was stopped" in buf.getvalue(), buf.getvalue()
        assert git(r.root, "log", "--oneline").count("\n") == 1, "a commit was made"
        (r.root / "site" / "build.py").write_text("raise KeyError('slug')\n", encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert pr.cmd_push(r.root, RUN, None, accept_warnings=True) == 0
        text = buf.getvalue()
        assert "the site build failed" in text and "the commit goes ahead" in text and "KeyError" in text, text
        assert "full gate and site build pass" not in text
        assert git(r.root, "log", "--oneline").count("\n") == 2, "the run was not committed"
    finally:
        pr.BUILD_MAX = saved
        r.close()
    assert pr.BUILD_MAX <= 450, "the build must report before the 600 s call that waits for it ends"
    r = Repo(gate=1)
    try:  # a failed gate does not wait for the build
        (r.root / "site").mkdir()
        (r.root / "site" / "build.py").write_text("import time\ntime.sleep(60)\n", encoding="utf-8")
        t0 = pr.time.monotonic()
        assert r.push() == 1 and pr.time.monotonic() - t0 < 30
    finally:
        r.close()


def test_warnings_stop_the_commit_until_accepted():
    r = Repo(gate_out=GATE_WARN)
    try:
        assert r.push() == 4
        assert git(r.root, "log", "--oneline").count("\n") == 1, "a commit was made"
        assert pr.gate_warnings(GATE_WARN) == ["run-facts: pasted line differs from disk"]
        assert r.push("--accept-warnings") == 0
        assert f"run: {RUN}" in git(r.root, "log", "-1", "--format=%s")
    finally:
        r.close()


def test_post_sync_gate_drops_its_own_link_skip_and_prints_real_warnings():
    # The re-check after the sync runs --no-link-check, and its "skipped" line
    # is no warning; any other one is printed so the fire can name it.
    import io
    from contextlib import redirect_stdout
    for extra, expect in (("", None), ("  - entry-shape: a merged entry grew past its bound\n", "entry-shape")):
        r = Repo()
        try:
            (r.root / "tools" / "check_run.py").write_text(
                "import sys\n"
                "if '--no-link-check' in sys.argv:\n"
                f"    print('summary: 5 pass · 1 warn · 0 fail\\n\\nWARNINGS (x):\\n"
                f"  - source-urls: skipped (--no-link-check)\\n{extra.replace(chr(10), chr(92) + 'n')}')\n"
                "else:\n    print('summary: 6 pass · 0 warn · 0 fail')\n", encoding="utf-8")
            other = r.tmp / "other"
            subprocess.run(["git", "clone", "-q", str(r.remote), str(other)], check=True, env=ENV)
            (other / "NEWS").write_text("y\n", encoding="utf-8")
            git(other, "add", "NEWS")
            git(other, "commit", "-qm", "another fire")
            git(other, "push", "-q", "origin", "main")
            out = io.StringIO()
            with redirect_stdout(out):
                rc = r.push()
            text = out.getvalue()
            assert rc == 0, text
            assert "post-sync gate exit 0" in text and "source-urls: skipped" not in text, text
            if expect:
                assert "1 warning(s)" in text and expect in text, text
            else:
                assert "0 warning(s)" in text, text
        finally:
            r.close()


def test_a_post_sync_gate_fail_pushes_nothing():
    import io
    from contextlib import redirect_stdout
    r = Repo()
    try:
        (r.root / "tools" / "check_run.py").write_text(
            "import sys\n"
            "if '--no-link-check' in sys.argv:\n"
            "    print('summary: 5 pass · 0 warn · 1 fail'); sys.exit(1)\n"
            "print('summary: 6 pass · 0 warn · 0 fail')\n", encoding="utf-8")
        other = r.tmp / "other"
        subprocess.run(["git", "clone", "-q", str(r.remote), str(other)], check=True, env=ENV)
        (other / "NEWS").write_text("y\n", encoding="utf-8")
        git(other, "add", "NEWS")
        git(other, "commit", "-qm", "another fire")
        git(other, "push", "-q", "origin", "main")
        out = io.StringIO()
        with redirect_stdout(out):
            rc = r.push()
        text = out.getvalue()
        assert rc == 1 and "nothing pushed" in text and "push: pushed" not in text, text
    finally:
        r.close()


def test_an_entry_past_midnight_is_committed_and_another_runs_is_not():
    r = Repo()
    try:
        nxt = r.root / "entries" / "2026-12-04"
        nxt.mkdir(parents=True)
        (nxt / "late.md").write_text(f"---\nid: 2026-12-04/late\nrun_id: {RUN}\n---\nbody\n", encoding="utf-8")
        (nxt / "other.md").write_text("---\nid: 2026-12-04/other\nrun_id: 2026-12-04T0355Z-intel\n---\n",
                                      encoding="utf-8")
        assert r.push() == 0
        files = git(r.root, "show", "--name-only", "--format=", "HEAD")
        assert "entries/2026-12-04/late.md" in files and "other.md" not in files, files
    finally:
        r.close()


def test_push_commits_the_fire_and_what_was_staged_before():
    r = Repo()
    try:
        (r.root / "docs").mkdir()
        (r.root / "docs" / "audit.md").write_text("report\n", encoding="utf-8")
        (r.root / "unrelated.txt").write_text("not staged\n", encoding="utf-8")
        git(r.root, "add", "docs/audit.md")
        assert r.push("--trailer", "Co-Authored-By: Example <x@example.org>") == 0
        assert git(r.root, "log", "-1", "--format=%B").rstrip().endswith("Co-Authored-By: Example <x@example.org>")
        files = git(r.root, "show", "--name-only", "--format=", "HEAD").split()
        assert f"runs/2026-12-03/{RUN}.md" in files and f"work/{RUN}/gate.log" in files, files
        assert "docs/audit.md" in files and "unrelated.txt" not in files, files
        assert git(r.root, "log", "-1", "--format=%s") .strip() == f"run: {RUN}"
        remote = subprocess.run(["git", "--git-dir", str(r.remote), "log", "--oneline", "claude/test-branch"],
                                capture_output=True, text=True).stdout
        assert f"run: {RUN}" in remote, remote
        # a second push with nothing new is a clean no-op push
        assert r.push() == 0
    finally:
        r.close()


def test_a_new_row_file_of_the_stream_is_committed():
    r = Repo()
    try:
        day = r.root / "state" / "cves" / "2026" / "2026-12-28.jsonl"
        day.parent.mkdir(parents=True)
        day.write_text('{"id":"CVE-2026-1"}\n', encoding="utf-8")
        facts = r.root / "state" / "cve_facts" / "2026" / "2026-12-28.jsonl"  # the facts of that row, beside it
        facts.parent.mkdir(parents=True)
        facts.write_text('{"id":"CVE-2026-1","unstated":["cvss","affected"]}\n', encoding="utf-8")
        assert r.push() == 0
        files = git(r.root, "show", "--name-only", "--format=", "HEAD").split()
        assert "state/cves/2026/2026-12-28.jsonl" in files and "state/cve_facts/2026/2026-12-28.jsonl" in files, files
    finally:
        r.close()


def test_the_history_is_written_before_the_commit_and_never_stops_it():
    import contextlib, io
    works = ("import sys\nfrom pathlib import Path\nassert sys.argv[1:] == ['history', '%s']\n"
             "Path(__file__).parents[1].joinpath('state/cve_history.jsonl').write_text('{}\\n')\nprint('History of it: 1 event')\n" % RUN)
    hangs = "import time\ntime.sleep(30)\n"
    for code, line, there in ((works, "push: History of it: 1 event", True), ("import sys\nsys.exit('vuln: damaged')\n", "publish goes on: vuln: damaged", False),
                              (hangs, "publish goes on: TimeoutExpired", False)):
        r, was, said = Repo(), pr.HISTORY_MAX, io.StringIO()
        pr.HISTORY_MAX = 1 if code is hangs else was
        try:
            (r.root / "tools" / "vuln.py").write_text(code, encoding="utf-8")
            with contextlib.redirect_stdout(said):
                assert r.push() == 0
            assert line in said.getvalue(), said.getvalue()
            assert ("state/cve_history.jsonl" in git(r.root, "show", "--name-only", "--format=", "HEAD").split()) is there
        finally:
            pr.HISTORY_MAX = was
            r.close()


def test_a_second_push_waits_for_the_first_merge():
    # v4.154 (2026-12-25): a push while auto-merge still holds the branch
    # raced the merge, so it waits until the remote branch is gone
    r = Repo()
    try:
        assert r.push() == 0
        (r.root / "tools" / "fix.py").write_text("x = 1\n", encoding="utf-8")
        git(r.root, "add", "tools/fix.py")
        git(r.root, "commit", "-qm", "tools: a fix")
        slept = []

        def merge_runs(s):          # the merge run deletes the branch while the push waits
            if s != pr.MERGE_STEP:  # on a busy machine subprocess polls a child with time.sleep too
                return
            slept.append(s)
            subprocess.run(["git", "--git-dir", str(r.remote), "update-ref", "-d", "refs/heads/claude/test-branch"],
                           check=True)
        pr.time.sleep = merge_runs
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 0
        assert slept == [pr.MERGE_STEP] and "held 15 s" in buf.getvalue(), buf.getvalue()
        remote = subprocess.run(["git", "--git-dir", str(r.remote), "log", "--oneline", "claude/test-branch"],
                                capture_output=True, text=True).stdout
        assert "tools: a fix" in remote, remote
        # a branch a failed merge left behind is pushed on past the bound
        git(r.root, "commit", "-q", "--allow-empty", "-m", "another")
        pr.time.sleep = lambda s: None
        assert "pushing on it" in pr.await_merge(r.root, "claude/test-branch", bound=30, step=15)
    finally:
        pr.time.sleep = lambda s: None
        r.close()


def test_a_changed_tool_left_unstaged_is_named():
    r = Repo()
    try:
        (r.root / "tools" / "check_run.py").write_text("import sys\nprint('summary: 1 pass · 0 warn · 0 fail')\n",
                                                       encoding="utf-8")
        git(r.root, "add", "tools")
        git(r.root, "commit", "-qm", "stubs")
        (r.root / "tools" / "check_run.py").write_text("import sys\nprint('summary: 1 pass · 0 warn · 0 fail')\n#\n",
                                                       encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 0
        assert "left out of the commit: tools/check_run.py" in buf.getvalue(), buf.getvalue()
    finally:
        r.close()


def test_main_is_refused_and_a_failed_push_keeps_the_commit():
    r = Repo()
    try:
        git(r.root, "checkout", "-q", "main")
        assert r.push() == 2
        git(r.root, "checkout", "-q", "claude/test-branch")
        git(r.root, "remote", "set-url", "origin", str(r.tmp / "missing.git"))
        pr.time.sleep = lambda s: None
        assert r.push() == 3
        assert f"run: {RUN}" in git(r.root, "log", "-1", "--format=%s")
    finally:
        r.close()


def test_a_push_that_a_rule_of_github_refuses_names_the_file_and_the_way_out():
    r = Repo()
    page = r.root / "work" / RUN / "page.txt"
    page.write_text("a page prints sk_sample_0001\n", encoding="utf-8")
    hook = r.tmp / "origin.git" / "hooks" / "pre-receive"
    hook.write_text("#!/bin/sh\nwhile read old new ref; do\n  if git log -p --format= \"$new\" --not --all | grep -q '^+.*sk_sample'; then\n"
                    "    echo 'error: GH013: Repository rule violations found' >&2\n    echo '- Push cannot contain secrets' >&2\n"
                    f"    echo '  path: work/{RUN}/page.txt:1' >&2\n    exit 1\n  fi\ndone\n", encoding="utf-8")
    hook.chmod(0o755)
    waits, kept = [], (pr.time.sleep, pr.await_merge)
    pr.time.sleep = lambda s: waits.append(s) if s >= 1 else None   # subprocess polls a child with short sleeps
    try:
        for again in (False, True):   # the second time an own earlier push stands on GitHub and is not on main yet
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                assert r.push() == 5
            said = out.getvalue()
            assert f"work/{RUN}/page.txt:1" in said and said.count("attempt") == 1 and "re-run push" not in said and not waits, said
            record = git(r.root, "show", f"HEAD:runs/2026-12-03/{RUN}.md")
            base = re.search(r"git reset --soft ([0-9a-f]{12})", said)[1]
            tip = "origin/claude/test-branch" if again else "origin/main"
            assert git(r.root, "rev-parse", tip).startswith(base), said
            git(r.root, "reset", "-q", "--soft", base)
            page.write_text("a page prints [omitted]\n", encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                assert r.push() == 0, out.getvalue()
            assert git(r.root, "show", f"origin/claude/test-branch:runs/2026-12-03/{RUN}.md") == record, "the record is never lost"
            pr.await_merge = lambda *a, **k: ""
            page.write_text("a page prints sk_sample_0002\n", encoding="utf-8")
    finally:
        pr.time.sleep, pr.await_merge = kept
        r.close()


def test_a_first_live_poll_that_misses_is_provisional():
    r = Repo()
    rec = r.root / "runs" / "2026-12-03" / f"{RUN}.md"
    # the stub publish: provisional calls miss (exit 3, write nothing), the final one amends
    (r.root / "tools" / "run_record.py").write_text(
        "import sys, pathlib\n"
        "if '--provisional' in sys.argv:\n"
        "    print('publish: not yet main-only (x): call again once, the next call is final'); sys.exit(3)\n"
        f"p = pathlib.Path({str(rec)!r}); p.write_text(p.read_text() + 'publish_status: ok\\n')\n"
        "print('publish: ok (y)')\n", encoding="utf-8")
    try:
        git(r.root, "add", "runs")
        git(r.root, "commit", "-qm", "record")
        before = git(r.root, "status", "--porcelain")
        assert pr.main([RUN, "live", "--root", str(r.root), "--deadline-seconds", "1"]) == 3
        assert git(r.root, "status", "--porcelain") == before, git(r.root, "status", "--porcelain")
        assert "publish_status" not in rec.read_text()
        assert pr.main([RUN, "live", "--root", str(r.root), "--deadline-seconds", "1"]) == 0
        assert "publish-status" in git(r.root, "log", "-1", "--format=%s")
        assert git(r.root, "status", "--porcelain") == before, git(r.root, "status", "--porcelain")
    finally:
        r.close()


def test_close_never_replaces_a_fuller_page_trace():
    r = Repo()
    try:
        for name in ("run_record.py", "revision_watch.py", "retro.py"):
            _stub(r.root, name, 0, "- Facts (generated): x" if name == "run_record.py" else "ok")
        _stub(r.root, "fetch_source.py", 0, "url\ttransport")
        trace = r.root / "work" / RUN / "bodies.tsv"
        trace.write_text("url\ttransport\nhttps://a.example/1\tdirect\n", encoding="utf-8")
        assert pr.main([RUN, "close", "--root", str(r.root)]) == 0
        assert "https://a.example/1" in trace.read_text(encoding="utf-8")
        trace.unlink()
        assert pr.main([RUN, "close", "--root", str(r.root)]) == 0
        assert trace.read_text(encoding="utf-8").strip() == "url\ttransport"
    finally:
        r.close()


def test_close_prints_the_retro_template_whole():
    import contextlib
    import io
    r = Repo()
    try:
        for name in ("run_record.py", "revision_watch.py", "retro.py", "fetch_source.py"):
            _stub(r.root, name, 0, "- Facts (generated): x" if name == "run_record.py" else "ok")
        retro = r.root / "retros" / RUN[:10] / f"{RUN}.md"
        retro.parent.mkdir(parents=True, exist_ok=True)
        retro.write_text("---\nretro_of: x\nsuggestions: []\n---\n\n## What went well\n\n_TODO_\n",
                         encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert pr.main([RUN, "close", "--root", str(r.root)]) == 0
        out = buf.getvalue()
        assert "## What went well" in out and "suggestions: []" in out, out
        assert "  - id: R1" in out and "confidence: high" in out, out
        assert "paste the facts line" not in out, out
    finally:
        r.close()


def _other_fire(r: Repo, path: str, text: str) -> None:
    """Another fire's commit on origin/main."""
    other = r.tmp / "other"
    if not other.exists():
        subprocess.run(["git", "clone", "-q", str(r.remote), str(other)], check=True, env=ENV)
    (other / path).parent.mkdir(parents=True, exist_ok=True)
    (other / path).write_text(text, encoding="utf-8")
    git(other, "add", path)
    git(other, "commit", "-qm", f"another fire: {path}")
    git(other, "push", "-q", "origin", "main")


def test_a_merge_git_refused_is_never_reported_as_merged():
    """git refuses to start a merge over a changed, uncommitted file. No path
    conflicts then, which merge_state.py answered with 0."""
    r = Repo()
    try:
        _stub(r.root, "merge_state.py", 0)
        git(r.root, "add", "README")
        _other_fire(r, "README", "theirs\n")
        (r.root / "README").write_text("mine, not committed\n", encoding="utf-8")
        state = pr.sync(r.root, "claude/test-branch")
        assert state.startswith("not merged") and "overwritten" in state, state
        assert (r.root / "README").read_text() == "mine, not committed\n"
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 0, "the run itself is still published"
        assert "push: sync not merged" in buf.getvalue() and "post-sync gate" not in buf.getvalue(), buf.getvalue()
        assert "README" in buf.getvalue(), buf.getvalue()
    finally:
        r.close()


def test_a_resolved_merge_whose_commit_fails_is_aborted():
    r = Repo()
    try:
        # a resolver that claims success and leaves the conflict in place
        _stub(r.root, "merge_state.py", 0)
        _other_fire(r, "README", "theirs\n")
        (r.root / "README").write_text("mine\n", encoding="utf-8")
        git(r.root, "commit", "-qam", "mine")
        state = pr.sync(r.root, "claude/test-branch")
        assert state.startswith("not merged"), state
        assert "MERGE_HEAD" not in os.listdir(r.root / ".git"), "the merge is aborted"
        assert (r.root / "README").read_text() == "mine\n"
    finally:
        r.close()


def test_a_sync_that_brought_nothing_runs_no_second_gate():
    r = Repo()
    try:
        (r.root / "tools" / "check_run.py").write_text(
            "import pathlib\np = pathlib.Path('gate-calls')\n"
            "p.write_text((p.read_text() if p.exists() else '') + 'x')\n"
            "print('summary: 6 pass · 0 warn · 0 fail')\n", encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 0
        assert (r.root / "gate-calls").read_text() == "x" and "nothing new on origin/main" in buf.getvalue(), buf.getvalue()
        _other_fire(r, "NEWS", "y\n")
        with contextlib.redirect_stdout(buf):
            assert r.push() == 0
        assert (r.root / "gate-calls").read_text() == "xxx" and "post-sync gate exit 0" in buf.getvalue()
    finally:
        r.close()


class Clock:
    """A clock that only sleeping, waiting git calls and the poll move."""

    def __init__(self):
        self.now, self.saved = 1000.0, (pr.time.sleep, pr.time.monotonic)
        pr.time.monotonic = lambda: self.now
        pr.time.sleep = self.sleep

    def sleep(self, s):
        if s >= 1:  # subprocess polls a child with short sleeps
            self.now += s

    def close(self):
        pr.time.sleep, pr.time.monotonic = self.saved


def test_the_final_live_call_ends_inside_its_bash_call():
    """The run never reached main, so the remote branch stays. The amendment
    waits for that merge only as long as the 600 s of the call allow, and is
    pushed, because the push starts the merge again."""
    r = Repo()
    saved = pr.tool, pr.net
    clock = Clock()
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            assert r.push() == 0
        start = clock.now
        rec = r.root / "runs" / "2026-12-03" / f"{RUN}.md"

        def poll(root, name, *args, timeout=None):
            assert name == "run_record.py" and timeout, (name, timeout)
            clock.now += float(args[args.index("--deadline-seconds") + 1])
            if "--provisional" in args:
                return subprocess.CompletedProcess(args, 3, "publish: not yet pending", "")
            rec.write_text(rec.read_text() + "publish_status: pending\n", encoding="utf-8")
            return subprocess.CompletedProcess(args, 0, "publish: pending (x)", "")
        pr.tool = poll
        for want in (3, 0):
            t0 = clock.now
            with contextlib.redirect_stdout(io.StringIO()) as out:
                assert pr.main([RUN, "live", "--root", str(r.root)]) == want, out.getvalue()
            assert clock.now - t0 <= 590, clock.now - t0
        assert "amendment pushed" in out.getvalue(), out.getvalue()
        assert "publish-status" in git(r.remote, "log", "-1", "--format=%s", "claude/test-branch")
        # a poll that hangs is no traceback, and the first call still asks for the second
        rec.write_text(rec.read_text() + "again\n", encoding="utf-8")

        def hangs(root, name, *args, timeout=None):
            raise subprocess.TimeoutExpired(name, timeout)
        pr.tool = hangs
        (r.root / ".git" / f"ctipilot-publish-{RUN}").unlink()
        with contextlib.redirect_stdout(io.StringIO()):
            assert pr.main([RUN, "live", "--root", str(r.root)]) == 3
            assert pr.main([RUN, "live", "--root", str(r.root)]) == 1
        assert clock.now >= start
    finally:
        clock.close()
        pr.tool, pr.net = saved
        r.close()


def test_a_stalled_connection_ends_in_an_exit_code_not_in_a_hang():
    r = Repo()
    saved, calls = pr.net, []
    clock = Clock()
    try:
        def stalled(root, *args, limit=60):
            calls.append((args[0], limit))
            clock.now += limit
            return subprocess.CompletedProcess(args, 124, "", f"git {args[0]} did not end within {limit} s and was stopped")
        pr.net = stalled
        t0 = clock.now
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 3, buf.getvalue()
        assert "fetch failed" in buf.getvalue() and "re-run push" in buf.getvalue(), buf.getvalue()
        assert {c for c, _ in calls} >= {"fetch", "ls-remote", "push"}, calls
        assert clock.now - t0 <= 590, clock.now - t0
        assert f"run: {RUN}" in git(r.root, "log", "-1", "--format=%s"), "the commit stays"
    finally:
        clock.close()
        pr.net = saved
        r.close()
    # the real one: git is stopped with everything it started
    r = Repo()
    try:
        git(r.root, "config", "protocol.ext.allow", "always")
        git(r.root, "remote", "set-url", "origin", "ext::sleep 60")
        t0 = pr.time.monotonic()
        p = pr.net(r.root, "fetch", "--quiet", "origin", "main", limit=1)
        assert p.returncode != 0 and "did not end within 1 s" in p.stderr, p
        assert pr.time.monotonic() - t0 < 20
    finally:
        r.close()


def test_a_push_cut_short_says_what_to_do():
    r = Repo()
    saved = pr.PUSH_MAX, pr.tool
    clock = Clock()
    try:
        _other_fire(r, "NEWS", "y\n")

        def slow(root, name, *args, timeout=None):
            if name == "check_run.py" and "--no-link-check" in args:
                raise subprocess.TimeoutExpired(name, timeout)
            return saved[1](root, name, *args)
        pr.tool = slow
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 3
        assert "re-run push" in buf.getvalue() and "push: pushed" not in buf.getvalue(), buf.getvalue()

        def never(root, name, *args, timeout=None):
            if name == "check_run.py":
                raise subprocess.TimeoutExpired(name, timeout)
            return saved[1](root, name, *args)
        pr.tool = never
        head = git(r.root, "rev-parse", "HEAD")
        with contextlib.redirect_stdout(buf):
            assert r.push() == 1
        assert git(r.root, "rev-parse", "HEAD") == head and "nothing committed" in buf.getvalue()
    finally:
        clock.close()
        pr.PUSH_MAX, pr.tool = saved
        r.close()


def test_a_large_file_under_work_is_named():
    r = Repo()
    try:
        (r.root / "work" / RUN / "page.json").write_bytes(b"x" * 1_200_000)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 0
        assert f"over 1 MB under work/: work/{RUN}/page.json (1.2 MB)" in buf.getvalue(), buf.getvalue()
    finally:
        r.close()


def test_commit_message_takes_counts_from_disk():
    facts = {"new_entries": [{"id": "2026-12-03/a", "kind": "threat", "priority": "high"},
                             {"id": "2026-12-03/b", "kind": "vulnerability", "priority": "critical"}],
             "updated_entry_ids": ["2026-11-27/c"],
             "records": {"total": 1, "by_type": {"update": 1}, "internal": 0},
             "entities_added": ["actor:x"],
             "cves_seen": {"added": ["CVE-2026-1", "CVE-2026-2"], "last_seen_bumped": 3},
             "sources": {"added": ["src-a"], "status_changed": ["src-b candidate→active"]}}
    rec = {"deep_dive": None, "verification_residual_count": 0,
           "verification": {"iterations": [{"verdict": "NEEDS_FIXES"}, {"verdict": "CLEAN"},
                                           {"verdict": "CLEAN"}]}}
    msg = pr.commit_message(RUN, facts, rec)
    assert msg.startswith(f"run: {RUN}\n\n- entries: 2 new (threat: 1 · vulnerability: 1)"), msg
    assert "updated: 1 (2026-11-27/c) · deep-dive: none · critical: 1" in msg, msg
    assert "- changelog records: update 1 (0 internal)" in msg, msg
    assert "- entities: actor:x · sources: added src-a · status src-b candidate→active" in msg, msg
    assert "- cves: new 2 · last_seen bumped 3" in msg, msg
    assert "- verification: 3 iteration(s), confirmed CLEAN" in msg, msg
    assert ";" not in msg, msg
    rec2 = {"verification_residual_count": 2, "verification": {"iterations": [{"verdict": "CLEAN"},
                                                                             {"verdict": "NEEDS_FIXES"}]}}
    assert pr.verification_summary(rec2) == "2 iteration(s), residuals: 2"
    rec3 = {"verification": {"confirmation_waived": "cap", "iterations": [{"verdict": "CLEAN"}]}}
    assert pr.verification_summary(rec3) == "1 iteration(s), CLEAN, confirmation waived"


CRIT = ("---\nschema: 1\nkind: vulnerability\ntitle: \"{title}\"\npriority: {prio}\nrun_id: {run}\n"
        "immediate_action:\n  title: \"Install 2.0 now\"\n  action: \"Long text.\"\n{updates}---\n\nText.\n")
UPD = "updates:\n  - at: \"2026-12-03T04:00:00Z\"\n    run_id: {run}\n    type: update\n    fields: [{fields}]\n"


def _critical_repo(notify: str = "push") -> Repo:
    """A fire that files one critical entry, raises one, updates one that was
    critical already and files a high one, with the real run_record.py."""
    r = Repo()
    for folder in ("tools", "site"):
        (r.root / folder).mkdir(exist_ok=True)
        for p in (_HERE.parent / folder).glob("*.py"):
            if not (r.root / folder / p.name).exists():
                shutil.copy(p, r.root / folder / p.name)
    (r.root / "config").mkdir()
    (r.root / "config" / "org-profile.yaml").write_text(
        "deployment:\n  site_url: \"https://intel.example/\"\n  confirm: main\n" + notify_line(notify), encoding="utf-8")
    old = "2026-12-01T0355Z-intel"
    (r.root / "entries" / "2026-12-01").mkdir(parents=True)
    (r.root / "entries" / "2026-12-03").mkdir()

    def entry(eid, title, prio, run, updates=""):
        (r.root / "entries" / f"{eid}.md").write_text(
            CRIT.format(title=title, prio=prio, run=run, updates=updates), encoding="utf-8")
    entry("2026-12-01/raised", "Raised one", "high", old)
    entry("2026-12-01/known", "Known one", "critical", old)
    entry("2026-12-01/elsewhere", "Another fire raised it", "high", old)
    (r.root / ".gitignore").write_text("__pycache__/\n", encoding="utf-8")
    git(r.root, "add", ".")
    git(r.root, "commit", "-qm", "before the fire")
    (r.root / "work" / RUN / "base.sha").write_text(git(r.root, "rev-parse", "HEAD"), encoding="utf-8")
    entry("2026-12-01/raised", "Raised one", "critical", old, UPD.format(run=RUN, fields="priority, body"))
    entry("2026-12-01/known", "Known one", "critical", old, UPD.format(run=RUN, fields="body"))
    entry("2026-12-01/elsewhere", "Another fire raised it", "critical", old, UPD.format(run=RUN, fields="body"))
    entry("2026-12-03/new", "New: a " + "long " * 40 + "title", "critical", RUN)
    entry("2026-12-03/plain", "Plain", "high", RUN)
    git(r.root, "add", ".")
    git(r.root, "commit", "-qm", "the fire")
    return r


def test_critical_news_is_the_new_and_the_newly_raised():
    r = _critical_repo()
    try:
        got = [(e["id"], why) for e, why in pr.critical_news(r.root, RUN)]
        assert got == [("2026-12-01/raised", "raised"), ("2026-12-03/new", "new")], got
        # without the fire's base commit the parent of the run commit stands in,
        # and without that the changelog record alone decides
        (r.root / "work" / RUN / "base.sha").unlink()
        assert [e["id"] for e, _ in pr.critical_news(r.root, RUN)] == ["2026-12-01/raised", "2026-12-03/new"]
        (r.root / "work" / RUN / "base.sha").write_text("0" * 40, encoding="utf-8")
        assert [e["id"] for e, _ in pr.critical_news(r.root, RUN)] == ["2026-12-01/raised", "2026-12-03/new"]
        text = pr.notification_text({"id": "2026-12-03/new", "title": "x " * 90, "immediate_action": {"title": "Install 2.0 now"}},
                                    "https://intel.example")
        assert text.startswith("New critical finding: x x") and "\u2026 Do now: Install 2.0 now. https://intel.example/entries/2026-12-03/new/" in text, text
        assert "\n" not in text and len(text) < 300, text
        bare = pr.notification_text({"id": "2026-12-03/new", "title": "T", "actions": ["Patch it.", "b"]}, "")
        assert bare == "New critical finding: T. Do now: Patch it. entries/2026-12-03/new.md", bare
    finally:
        r.close()


def notify_line(channel: str | None) -> str:
    return "" if channel is None else f"  notify: \"{channel}\"\n"


def _live(r: Repo, status: str) -> tuple[int, str]:
    saved, real = pr.tool, pr.tool

    def poll(root, name, *args, timeout=None):
        if args[0] != "publish":
            return real(root, name, *args, timeout=timeout)
        return real(root, name, "publish", RUN, "--status", status, "--note", "stub")
    pr.tool = poll
    try:
        with contextlib.redirect_stdout(io.StringIO()) as out:
            rc = pr.main([RUN, "live", "--root", str(r.root)])
    finally:
        pr.tool = saved
    return rc, out.getvalue()


def _rows(r: Repo) -> dict:
    rec = pr.load_run(r.root, RUN)
    return {n["about"]: n for n in rec.get("publish_notifications") or []}


def test_live_prints_what_to_send_and_notified_records_it():
    r = _critical_repo()
    try:
        rc, out = _live(r, "main-only")
        assert rc == 0, out
        assert "2 critical finding(s) to notify" in out and "\n  Raised to critical: Raised one. Do now: Install 2.0 now. " \
            "https://intel.example/entries/2026-12-01/raised/\n" in out and "\n  New critical finding: New: a long" in out, out
        # the operator gets the line as it stands, so it carries no mark of the tool
        assert not re.search(r"\[(?:new|raised)\]", out), out
        assert f"publish_run.py {RUN} notified --sent 2026-12-01/raised --sent 2026-12-03/new" in out, out
        # what the fire owes is on record before anybody sends, so a fire that stops here leaves a trace
        assert {k: v["outcome"] for k, v in _rows(r).items()} == {"2026-12-01/raised": "owed", "2026-12-03/new": "owed"}
        assert "publish_notifications" in git(r.root, "show", f"HEAD:runs/2026-12-03/{RUN}.md")
        # `owed` is no outcome: a fire that stopped before it sent hears it again
        owed = _rows(r)
        rc, again = _live(r, "main-only")
        assert rc == 0 and "2 critical finding(s) to notify" in again and "Raised to critical: Raised one." in again, again
        assert _rows(r) == owed, "the first `owed` keeps its time"
        (r.root / "stray").write_text("x\n", encoding="utf-8")
        git(r.root, "add", "stray")
        with contextlib.redirect_stdout(io.StringIO()) as buf:
            rc = pr.main([RUN, "notified", "--root", str(r.root), "--sent", "2026-12-01/raised",
                          "--withheld", "2026-12-03/new", "The operator: \"already knows\"", "--failed", "pipeline", "no tool"])
        assert rc == 0, buf.getvalue()
        rows = _rows(r)
        assert rows["2026-12-01/raised"]["outcome"] == "sent" and "reason" not in rows["2026-12-01/raised"], rows
        assert rows["2026-12-03/new"]["reason"] == 'The operator: "already knows"', rows
        assert rows["pipeline"]["outcome"] == "failed" and rows["pipeline"]["at"].endswith("Z"), rows
        # only the record is committed, and it reaches the remote branch
        assert git(r.root, "show", "--name-only", "--format=%s", "HEAD").split("\n\n") == \
            [f"run: {RUN} notifications", f"runs/2026-12-03/{RUN}.md\n"], git(r.root, "show", "--name-only", "--format=%s", "HEAD")
        assert "outcome: sent" in git(r.remote, "show", f"claude/test-branch:runs/2026-12-03/{RUN}.md")
        # a second `live` owes nothing more and keeps what is recorded
        rc, out = _live(r, "ok")
        assert "nothing left to notify" in out and _rows(r) == rows, out
    finally:
        r.close()


def test_without_a_channel_nothing_is_owed_recorded_or_warned_about():
    # operator decision D8, 2026-12-27: the channel follows later
    import check_run as cr
    for channel in ("", " ", None):
        r = _critical_repo(channel)
        try:
            assert len(pr.critical_news(r.root, RUN)) == 2, "the run has something to say"
            rc, out = _live(r, "main-only")
            lines = [ln for ln in out.splitlines() if "notif" in ln]
            assert rc == 0 and len(lines) == 1 and "channel is not in use" in lines[0], out
            assert "PushNotification" not in out and "Raised to critical" not in out, out
            rec, head = r.root / "runs" / "2026-12-03" / f"{RUN}.md", git(r.root, "rev-parse", "HEAD")
            before = rec.read_text()
            assert "publish_notifications" not in before and "publish_status: main-only" in before, before
            for args in (["--sent", "2026-12-03/new"], ["--failed", "pipeline", "no tool"], ["--withheld", "2026-12-01/raised", "x"]):
                with contextlib.redirect_stdout(io.StringIO()) as buf:
                    assert pr.main([RUN, "notified", "--root", str(r.root), *args]) == 0, args
                assert buf.getvalue().count("\n") == 1 and "nothing recorded" in buf.getvalue(), buf.getvalue()
            assert rec.read_text() == before and git(r.root, "rev-parse", "HEAD") == head
            # the gate, a week later: a critical finding without a row is no defect
            later = datetime.now(timezone.utc) + timedelta(days=7)
            assert cr.notification_problems(pr.load_run(r.root, RUN), later) == ([], [])
        finally:
            r.close()


def test_the_shipped_profile_names_no_channel():
    import suite_profile
    if not suite_profile.only_upstream("test_the_shipped_profile_names_no_channel", "an organization names its own"):
        return
    assert pr.notify_channel(pr.ROOT) == ""
    assert '\n  notify: ""\n' in (pr.ROOT / "config" / "org-profile.yaml").read_text(encoding="utf-8")


def test_a_run_without_a_critical_finding_says_so_and_a_dead_publish_is_named():
    r = _critical_repo()
    try:
        rc, out = _live(r, "pending")
        # the hint is for the agent: it stands above the heading, never among the texts to send
        hint, heading = out.index("not on main yet"), out.index("Send each finding line as it stands")
        assert hint < heading and "Not part of a text to send" in out[hint:heading], out
        block = out[heading:out.index("then record what happened")].splitlines()[1:]
        assert len(block) == 2 and all(re.match(r"  (?:New critical finding|Raised to critical): ", x) for x in block), out
        assert "not on main yet" not in _live(r, "main-only")[1]
        for eid in ("2026-12-01/raised", "2026-12-03/new"):
            p = r.root / "entries" / f"{eid}.md"
            p.write_text(p.read_text().replace("priority: critical", "priority: high"))
        rec = r.root / "runs" / "2026-12-03" / f"{RUN}.md"
        rec.write_text(rec.read_text().split("publish_notifications")[0].rstrip("\n") + "\n---\n")
        git(r.root, "commit", "-qam", "none critical")
        rc, out = _live(r, "ok")
        assert "nothing to notify" in out and "publish_notifications" not in rec.read_text(), out

        def broken(root, run_id):
            raise ValueError("bad entry")
        saved, pr.critical_news = pr.critical_news, broken
        try:
            rc, out = _live(r, "ok")
        finally:
            pr.critical_news = saved
        # no "amendment pushed" here: a second `live` in the same second has nothing to amend
        assert rc == 0 and "could not be computed (ValueError: bad entry)" in out, out
    finally:
        r.close()


def test_a_second_pipeline_message_keeps_the_first_and_a_retried_call_writes_none():
    r = _critical_repo()

    def call(*args, reach=True) -> int:
        saved = pr.push
        pr.push = saved if reach else lambda *a, **k: False
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                return pr.main([RUN, "notified", "--root", str(r.root), *args])
        finally:
            pr.push = saved

    def pipeline() -> list:
        return [(n["outcome"], n.get("reason")) for n in pr.load_run(r.root, RUN)["publish_notifications"] if n["about"] == "pipeline"]
    try:
        assert call("--sent", "pipeline") == 0 and call("--sent", "pipeline") == 0
        assert pipeline() == [("sent", None)] * 2, "two messages are two events"
        # the push failed, so the tool asks for the same call once more
        assert call("--failed", "pipeline", "no tool", reach=False) == 3
        assert call("--failed", "pipeline", "no tool") == 0
        assert pipeline() == [("sent", None)] * 2 + [("failed", "no tool")]
        assert git(r.remote, "show", f"claude/test-branch:runs/2026-12-03/{RUN}.md").count("about: pipeline") == 3
        # after it reached the remote, the same words are a new message
        assert call("--failed", "pipeline", "no tool") == 0 and len(pipeline()) == 4
    finally:
        r.close()


def test_notified_refuses_what_it_cannot_record():
    r = _critical_repo()
    try:
        rec = r.root / "runs" / "2026-12-03" / f"{RUN}.md"
        before, head = rec.read_text(), git(r.root, "rev-parse", "HEAD")
        os.environ["TEST_API_KEY"] = "abcdefghij0123456789"
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()):
            for args in ([], ["--sent", "2026-12-03/nope"], ["--withheld", "2026-12-03/new", "  "],
                         ["--sent", "2026-12-03/new", "--failed", "2026-12-03/new", "x"],
                         ["--failed", "pipeline", "got abcdefghij0123456789"]):
                assert pr.main([RUN, "notified", "--root", str(r.root), *args]) == 2, args
        assert "abcdefghij" not in out.getvalue(), out.getvalue()
        assert rec.read_text() == before and git(r.root, "rev-parse", "HEAD") == head
        profile = (r.root / "config" / "org-profile.yaml").read_text()
        git(r.root, "checkout", "-q", "main")
        (r.root / "config").mkdir(exist_ok=True)   # the test's main branch holds no profile
        (r.root / "config" / "org-profile.yaml").write_text(profile)
        with contextlib.redirect_stdout(io.StringIO()):
            assert pr.main([RUN, "notified", "--root", str(r.root), "--sent", "pipeline"]) == 2
    finally:
        os.environ.pop("TEST_API_KEY", None)
        r.close()


def test_with_two_remotes_the_push_and_the_key_scan_go_to_the_one_that_is_pushed_to():
    """`origin` is read from, an address is pushed to (tools/gitconf.py). The
    key scan of the commits never pushed stays, also before that address was
    ever fetched, and the token for git is one of the keys it knows."""
    r = Repo()
    forge, token = r.tmp / "forge.git", "tok-" + "5e6f7a8b" * 3
    names = {"CTIPILOT_PUSH_REMOTE": str(forge), "CTIPILOT_GIT_TOKEN": token}
    saved = {k: os.environ.get(k) for k in names}
    try:
        subprocess.run(["git", "clone", "-q", "--bare", str(r.remote), str(forge)], check=True, env=ENV)
        os.environ.update(names)
        _other_fire(r, "entries/other.md", "another fire\n")  # origin moves, the forge does not know yet
        (r.root / "old").write_text(f"header: {token}\n", encoding="utf-8")
        git(r.root, "add", "old")
        git(r.root, "commit", "-qm", "leak")
        git(r.root, "rm", "-q", "old")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 1
        assert "never pushed" in buf.getvalue() and "CTIPILOT_GIT_TOKEN in old" in buf.getvalue() and token not in buf.getvalue(), buf.getvalue()
        git(r.root, "reset", "-q", "--soft", re.search(r"git reset --soft ([0-9a-f]{12})", buf.getvalue())[1])
        (r.root / "work" / RUN / "gate.log").write_text(f"Authorization: {token}\n", encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 1
        assert f"CTIPILOT_GIT_TOKEN in work/{RUN}/gate.log" in buf.getvalue() and token not in buf.getvalue(), buf.getvalue()
        (r.root / "work" / RUN / "gate.log").write_text("clean\n", encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert r.push() == 0
        out = buf.getvalue()
        assert "push: sync merged" in out and (r.root / "entries" / "other.md").is_file(), out  # read from origin
        heads = lambda repo: git(repo, "for-each-ref", "--format=%(refname:short)", "refs/heads").split()  # noqa: E731
        assert "claude/test-branch" in heads(forge) and "claude/test-branch" not in heads(r.remote), "pushed to the forge only"
        assert git(r.root, "rev-parse", "refs/remotes/ctipilot-push/claude/test-branch") == git(r.root, "rev-parse", "HEAD")
        config = (r.root / ".git" / "config").read_text(encoding="utf-8")
        assert "forge.git" not in config and token not in config, "an address and a token are never written to .git/config"
        assert token not in git(forge, "log", "-p", "--format=%B", "claude/test-branch")
        # the main branch is refused where it is pushed to, whatever the remote
        git(r.root, "checkout", "-q", "main")
        with contextlib.redirect_stdout(io.StringIO()):
            assert r.push() == 2
    finally:
        for k, v in saved.items():
            os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)
        r.close()


def test_a_setting_that_cannot_be_used_stops_before_anything_is_committed():
    r = Repo()
    try:
        os.environ["CTIPILOT_PUBLISH"] = "direct"
        before = git(r.root, "rev-parse", "HEAD")
        err = io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            assert r.push() == 2
        assert "CTIPILOT_PUBLISH" in err.getvalue() and git(r.root, "rev-parse", "HEAD") == before, err.getvalue()
    finally:
        os.environ.pop("CTIPILOT_PUBLISH", None)
        r.close()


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
            print(f"  FAIL {t.__name__}: {exc!r}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

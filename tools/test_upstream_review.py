#!/usr/bin/env python3
"""Offline self-test for `tools/upstream_review.py`.

    python3 tools/test_upstream_review.py

Pins the promise of the review: an instance reads what upstream changed in the
platform and never its intelligence, needs no common history for it, keeps
every decision so that nothing is judged twice, and overwrites no file the
instance changed. `test_nothing_can_write_to_upstream` is the proof that the
tool only reads: every git command it runs is recorded and compared with its
two short lists, the upstream repository is byte-identical afterwards, a push
from the side repository fails, and the source holds no other way out.
The repositories come from tools/test_fork_sync.py.
"""
from __future__ import annotations

import ast
import contextlib
import hashlib
import io
import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import compose_prompts as cp  # noqa: E402
import fork_sync as fs  # noqa: E402
import suite_profile  # noqa: E402
import test_fork_sync as t  # noqa: E402
import upstream_review as ur  # noqa: E402

Pair, git, write, FILES = t.Pair, t.git, t.write, t.FILES
SECRET = "SECRET-UPSTREAM-FINDING"


def rev(root: Path, *args: str) -> tuple[int, str]:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        rc = ur.main(["--root", str(root), *args])
    return rc, buf.getvalue()


def ok(root: Path, *args: str) -> str:
    rc, out = rev(root, *args)
    assert rc == 0, f"{args}: exit {rc}\n{out}"
    return out


def head(root: Path) -> str:
    return git(root, "rev-parse", "HEAD").strip()


def ledger(p: Pair) -> dict:
    return json.loads(p.read(ur.LEDGER))


def test_it_is_off_where_no_upstream_is_named():
    if suite_profile.only_upstream("the upstream half of test_it_is_off_where_no_upstream_is_named", "it names one"):
        rc, out = rev(ROOT, "status")
        assert rc == 2 and "names no upstream" in out, out
    with Pair() as p:
        write(p.down, {fs.INSTANCE: p.read(fs.INSTANCE).replace(p.url, "")})
        shutil.rmtree(p.down / ".git" / ur.SIDE)  # what `init` fetched
        for cmd in (("status",), ("list",), ("compare",), ("close",)):
            rc, out = rev(p.down, *cmd)
            assert rc == 2 and "no upstream is configured" in out, out
        assert not (p.down / ".git" / ur.SIDE).exists(), "nothing was fetched"


def test_a_review_lists_the_platform_and_never_the_intelligence():
    with Pair() as p:
        assert "nothing new upstream" in ok(p.down, "status")
        t.upstream_release(p)
        write(p.up, {"entries/2026-12-21/more.md": SECRET + "\n", "runs/2026-12-21/r.md": "run\n",
                     "state/cves_seen.json": '{"cves": [{"id": "CVE-3"}]}\n'}, "a fire")
        write(p.up, {"CLAUDE.md": "generated\n", ".claude/agents/cti-research.md": "generated\n"}, "generated files only")
        status = ok(p.down, "status")
        assert "2 change(s) to decide" in status and "2 upstream commit(s) left out" in status, status  # one commit, one catalogue
        assert "4.2 2026-12-20 (second)" in status, "upstream's prompt changelog since the review's commit: " + status
        listing = ok(p.down, "list")
        assert listing.count("\n") == 3 and "\n" + head(p.up)[:10] not in "\n" + listing, listing  # the release, the catalogue, the sum
        sha = git(p.up, "rev-parse", "HEAD~2").strip()
        assert sha[:10] in listing and "sources/sources.json@" in listing, listing
        shown = ok(p.down, "show", sha[:12], "--full")
        for path in ("tools/a.py", "tools/new.py", "tools/old.py", "prompts/cti-run.md", "config/org-profile.yaml",
                     ".claude/settings.json", ".claude/memory/lessons.md", ".github/workflows/deploy.yml"):
            assert f": {path}  [" in shown, path
        for path in ("entries/", "state/", "README.md", ".claude/memory/operator-directive-2.md", "sources/sources.json"):
            assert f": {path}" not in shown, path
        assert "+a = 10" in shown and "a person applies it" in shown
        every = status + listing + shown + ok(p.down, "compare", "--paths")
        assert SECRET not in every and "upstream-only.md" not in every
        rc, out = rev(p.down, "file", "entries/2026-12-20/upstream-only.md")
        assert rc == 2 and "not a path the review reads" in out, out
        side = ur.Upstream(p.down, p.url, "main")
        oid = side.tree(side.tip())["entries/2026-12-20/upstream-only.md"][1]
        try:
            side.blob("entries/2026-12-20/upstream-only.md", oid)
            raise AssertionError("an entry of upstream was read")
        except fs.ForkError as exc:
            assert "never read" in str(exc)
        if side.git("cat-file", "blob", oid, ok=False).returncode != 0:  # a server that filters never even sent it
            assert not (p.down / "entries").exists()


def test_a_config_file_shows_its_keys_and_a_prompt_loses_its_blocks():
    with Pair() as p:
        t.upstream_release(p)
        ok(p.down, "status")
        shown = ok(p.down, "show", head(p.up)[:12], "--path", "config/org-profile.yaml", "--path", "prompts/cti-run.md")
        assert "+attack_surface.hosters: list" in shown and "+deployment.build: true" in shown, shown
        assert "Renamed Upstream" not in shown and "reworded" not in shown, "a value of upstream's own organization"
        assert "+SIX" in shown and "-six" in shown
        # a commit that only renames upstream's organization changes nothing of the platform
        write(p.up, {"config/org-profile.yaml": (p.up / "config/org-profile.yaml").read_text().replace("Renamed", "Again"),
                     "prompts/cti-run.md": (p.up / "prompts/cti-run.md").read_text().replace("reworded", "once more")},
              "values only")
        assert "1 upstream commit(s) left out" in ok(p.down, "status")
        keys = ur.norm("keys", "config/x.yaml", b'a: "v"\nb:\n  on: true\n  n: 3\n  l:\n    - "x"\n').decode()
        assert keys == "a: value\nb: map\nb.on: true\nb.n: 3\nb.l: list\n", keys
        for rel in ("config/org-profile.yaml", "config/branding.yaml"):
            text = (ROOT / rel).read_bytes()
            assert ur.norm("keys", rel, text) != text and b"Swiss" not in ur.norm("keys", rel, text), rel


def test_a_catalogue_is_one_change_without_its_read_state():
    with Pair() as p:
        src = json.loads(json.dumps(t.SOURCES))
        src["sources"][0].update(last_successful_fetch="2026-12-30", consecutive_failures=0)
        write(p.up, {"sources/sources.json": json.dumps(src, indent=1) + "\n"}, "a fire read a source")
        assert "0 change(s) to decide" in ok(p.down, "status"), "read state is no change"
        src["sources"][1]["url"] = "https://b.example/feed"
        write(p.up, {"sources/sources.json": json.dumps(src, indent=1) + "\n"}, "a repaired recipe")
        ok(p.down, "status")
        listing = ok(p.down, "list")
        cid = next(w for w in listing.split() if w.startswith("sources/sources.json@"))
        shown = ok(p.down, "show", cid)
        assert "https://b.example/feed" in shown and "last_successful_fetch" not in shown, shown
        ok(p.down, "decide", cid, "--as", "adapted", "--reason", "the feed address is repaired here too")
        assert "list: 0 open" in ok(p.down, "list")


def test_the_review_needs_no_common_history():
    with Pair() as p:
        shutil.rmtree(p.down / ".git")
        git(p.down, "init", "-q", "-b", "main")
        write(p.down, {"tools/own.py": "ours alone\n"}, "a history of its own")
        assert git(p.down, "rev-list", "--count", "HEAD").strip() == "1"
        t.upstream_release(p)
        assert "2 change(s) to decide" in ok(p.down, "status")
        assert "tools/a.py" in ok(p.down, "show", head(p.up)[:10])
        # upstream rewrote its history: the recorded commit is gone, the contents still compare
        git(p.up, "checkout", "-q", "--orphan", "fresh")
        write(p.up, {}, "one commit")
        git(p.up, "branch", "-M", "fresh", "main")
        shutil.rmtree(p.down / ".git" / ur.SIDE)
        rc, out = rev(p.down, "status")
        assert rc == 1 and "has no commit" in out and "compare" in out and "start <commit>" in out, out
        rc, out = rev(p.down, "list")
        assert rc == 2 and "compare" in out, out
        compared = ok(p.down, "compare", "--paths")
        assert "differs: " in compared and "tools/new.py" in compared and "tools/own.py" in compared, compared
        ok(p.down, "start", head(p.up), "--reason", "worked through compare")
        assert "nothing new upstream" in ok(p.down, "status") and ledger(p)["reviewed_commit"] == head(p.up)
        assert rev(p.down, "start", head(p.up))[0] == 2, "never moved unasked"


def test_take_writes_only_where_this_copy_never_changed_the_file():
    with Pair() as p:
        write(p.down, {"tools/a.py": FILES["tools/a.py"] + "f = 6  # ours\n",
                       "prompts/cti-run.md": p.read("prompts/cti-run.md").replace("Upstream Org", "Our Bank")}, "ours")
        t.upstream_release(p)
        write(p.up, {"tools/b.py": "b\n"}, "third")
        ok(p.down, "status")
        listing = ok(p.down, "list")
        assert "differs" in listing and "behind" in listing and "missing here" in listing, listing
        rc, out = rev(p.down, "take", "tools/a.py")
        assert rc == 1 and "this copy changed it" in out and "# ours" in p.read("tools/a.py"), out
        out = ok(p.down, "take", "tools/new.py", "prompts/cti-run.md", "tools/b.py", ".claude/memory/lessons.md")
        assert p.read("tools/new.py") == "new\n" and p.read("tools/b.py") == "b\n", out
        prompt = p.read("prompts/cti-run.md")
        assert "SIX" in prompt and "v4.2" in prompt and "Our Bank" in prompt and "reworded" not in prompt, prompt
        assert "already as upstream has it" in ok(p.down, "take", "tools/new.py")
        rc, out = rev(p.down, "take", "tools/old.py", "config/org-profile.yaml", ".github/workflows/deploy.yml")
        assert rc == 1 and (p.down / "tools/old.py").exists() and "Nothing is deleted here" in out, out
        assert "its values are this copy's own" in out and "a person applies a workflow" in out, out
        assert "Upstream Org" not in p.read("config/org-profile.yaml") or "Renamed" not in p.read("config/org-profile.yaml")
        assert p.read(".github/workflows/deploy.yml") == "deploy: 1\n"
        for path in ("entries/2026-12-20/upstream-only.md", "state/cves_seen.json", "README.md"):
            rc, out = rev(p.down, "take", path)
            assert rc == 2 and "not a path the review reads" in out, out
        assert not (p.down / "entries").exists()
        # a path the instance owns is left out of everything
        write(p.down, {fs.INSTANCE: p.read(fs.INSTANCE).replace("own_paths: []", 'own_paths:\n  - "tools/a.py"')})
        assert "tools/a.py" not in ok(p.down, "show", git(p.up, "rev-parse", "HEAD~1").strip())
        assert rev(p.down, "take", "tools/a.py")[0] == 2


def test_a_decision_is_kept_and_nothing_is_judged_twice():
    with Pair() as p:
        t.upstream_release(p)
        write(p.up, {"tools/b.py": "b\n"}, "third")
        write(p.up, {"tools/c.py": "c\n"}, "fourth")
        ok(p.down, "status")
        second, third, fourth = (git(p.up, "rev-parse", r).strip() for r in ("HEAD~2", "HEAD~1", "HEAD"))
        rc, out = rev(p.down, "close")
        assert rc == 1 and "have no decision yet" in out and not (p.down / ur.LEDGER).exists(), out
        rc, out = rev(p.down, "decide", second[:10], "--as", "adapted")
        assert rc == 2 and "--reason" in out, out
        ok(p.down, "decide", second[:10], "--as", "adapted", "--reason", "built into our own a.py", "--local", "tools/a.py",
           "--run", "2027-01-09T0500Z-audit")
        ok(p.down, "decide", third, "--as", "later", "--reason", "needs the new fetcher first")
        listing = ok(p.down, "list")
        assert second[:10] not in listing and "[later: needs the new fetcher first]" in listing and fourth[:10] in listing
        rc, out = rev(p.down, "decide", second, "--as", "not-relevant", "--reason", "changed my mind")
        assert rc == 2 and "nothing is" in out and ledger(p)["changes"][0]["decision"] == "adapted", out
        assert rev(p.down, "close")[0] == 1, "one change has no decision"
        ok(p.down, "decide", fourth, "--as", "not-relevant", "--reason", "we do not run that feature")
        ok(p.down, "decide", next(w for w in listing.split() if "@" in w), "--as", "adopted", "--reason", "sources added")
        out = ok(p.down, "close", "--run", "2027-01-09T0500Z-audit")
        doc = ledger(p)
        assert doc["reviewed_commit"] == fourth and doc["reviews"][-1]["decided"] == {
            "adapted": 1, "later": 1, "not-relevant": 1, "adopted": 1}, doc["reviews"]
        assert doc["changes"][0] == {"change": second, "date": doc["changes"][0]["date"], "subject": "second",
                                     "decision": "adapted", "reason": "built into our own a.py", "local": ["tools/a.py"],
                                     "decided_at": doc["changes"][0]["decided_at"], "run": "2027-01-09T0500Z-audit",
                                     "paths": doc["changes"][0]["paths"], "closed": fourth}, doc["changes"][0]
        assert "tools/a.py" in doc["changes"][0]["paths"] and not any(x.startswith("entries/") for x in doc["changes"][0]["paths"])
        # the next review: only what is new, and what was left for later
        write(p.up, {"tools/d.py": "d\n"}, "fifth")
        assert "1 change(s) to decide, 1 decided `later`" in ok(p.down, "status")
        listing = ok(p.down, "list")
        assert listing.count("\n") == 3 and third[:10] in listing and head(p.up)[:10] in listing, listing
        ok(p.down, "decide", third, "--as", "adopted", "--reason", "the fetcher is here now")
        log = ok(p.down, "log", "--run", "2027-01-09T0500Z-audit")
        assert "built into our own a.py" in log and "-> tools/a.py" in log and "1 adapted" in log, log
        assert not fs.check(p.down), fs.check(p.down)


def test_decide_same_records_what_already_equals_upstream():
    with Pair() as p:
        write(p.up, {"tools/a.py": "a = 2\n"}, "second")
        write(p.up, {"tools/b.py": "b\n"}, "third")
        write(p.down, {"tools/a.py": "a = 2\n"})  # built here by other means
        ok(p.down, "status")
        out = ok(p.down, "decide", "--same", "--run", "r1")
        assert "1 record(s) written" in out and "1 change(s) left to decide" in out, out
        rec = ledger(p)["changes"][0]
        assert (rec["subject"], rec["decision"], rec["run"]) == ("second", "adopted", "r1") and "equals upstream" in rec["reason"]


def test_a_broken_record_and_a_manifest_that_opens_content_are_refused():
    with Pair() as p:
        write(p.down, {ur.LEDGER: json.dumps({"changes": [{"change": "abc", "decision": "merged", "reason": ""},
                                                           {"change": "abc", "decision": "adopted", "reason": "x"}]})})
        problems = fs.check(p.down)
        assert len(problems) == 3 and "merged" in problems[0] and "stands twice" in problems[2], problems
        (p.down / ur.LEDGER).unlink()
        write(p.up, {fs.MANIFEST: (p.up / fs.MANIFEST).read_text(encoding="utf-8").replace(
            '- path: "entries/"\n    class: "instance"', '- path: "entries/"\n    class: "platform"'),
            "entries/2026-12-20/y.md": SECRET + "\n"}, "opened")
        rc, out = rev(p.down, "status")
        assert rc == 2 and "upstream's own content" in out and SECRET not in out, out


def fingerprint(repo: Path) -> str:
    """Every file of a repository with its bytes, and what its refs name."""
    h = hashlib.sha256()
    for f in sorted(x for x in repo.rglob("*") if x.is_file()):
        h.update(str(f.relative_to(repo)).encode() + b"\0" + f.read_bytes() + b"\0")
    h.update(git(repo, "for-each-ref").encode() + git(repo, "count-objects", "-v").encode())
    return h.hexdigest()


def test_nothing_can_write_to_upstream():
    with Pair() as p:
        write(p.down, {"tools/a.py": FILES["tools/a.py"] + "f = 6  # ours\n"}, "ours")
        t.upstream_release(p)
        before, real, seen = fingerprint(p.up), fs.run_git, []

        def record(cwd, args, *a, **k):
            seen.append((Path(cwd).resolve(), tuple(args)))
            return real(cwd, args, *a, **k)
        fs.run_git = record
        try:
            ok(p.down, "status")
            sha = head(p.up)
            ok(p.down, "list", "--next", "5")
            ok(p.down, "show", sha, "--full")
            ok(p.down, "file", "tools/a.py", "--diff")
            ok(p.down, "file", "tools/new.py")
            rev(p.down, "take", "tools/new.py", "tools/a.py", ".github/workflows/deploy.yml")
            ok(p.down, "compare", "--paths")
            ok(p.down, "decide", "--same")
            for c in [w for w in ok(p.down, "list").split() if "@" in w] + [sha]:
                ok(p.down, "decide", c, "--as", "adapted", "--reason", "built here", "--again")
            ok(p.down, "close")
            ok(p.down, "start", sha, "--again")
            ok(p.down, "log")
            rev(p.down, "status", "--upstream", str(p.up))
        finally:
            fs.run_git = real
        # 1. every git command is on one of the two short lists, and the lists hold nothing that sends
        side, down = (p.down / ".git" / ur.SIDE).resolve(), p.down.resolve()
        assert len(seen) > 20 and {cwd for cwd, _ in seen} <= {side, down, p.up.resolve()}, {cwd for cwd, _ in seen}
        for cwd, args in seen:
            cmd = fs._command(tuple(a for a in args if a != "--git-dir=."))
            allowed = ur.LOCAL_READS if cwd == down else ur.READS if cwd == p.up.resolve() else ur.READS + ur.SETUP
            assert cmd in allowed, f"git {cmd} in {cwd}"
        sends = {"push", "send-pack", "send-email", "remote", "request-pull", "bundle", "commit", "update-ref", "gc"}
        assert not sends & set(ur.READS + ur.SETUP + ur.LOCAL_READS)
        for cmd in sorted(sends):
            try:
                ur.Upstream(p.down, p.url, "main").git(cmd, "origin", "main")
                raise AssertionError(f"git {cmd} ran")
            except fs.ForkError as exc:
                assert "only reads" in str(exc)
        # 2. upstream is byte for byte what it was
        assert fingerprint(p.up) == before, "the upstream repository changed"
        # 3. a person who tries from the side repository gets nowhere: the address is off and the hook refuses
        assert git(side, "--git-dir=.", "config", "remote.origin.pushurl").strip() == ur.NO_PUSH
        assert not any("pushurl" in " ".join(a) and ur.NO_PUSH not in a for _, a in seen)
        for target in ("origin", p.url):
            r = real(side, ("--git-dir=.", "push", target, "refs/heads/main:refs/heads/hijack"), env=t.ENV, limit=60)
            assert r.returncode != 0, f"a push to {target} went through"
        assert fingerprint(p.up) == before and "hijack" not in git(p.up, "for-each-ref")
        # 4. the instance's own repository learned no remote and no ref of upstream
        assert git(p.down, "remote").split() == ["upstream"], "only the remote the test made before init"
        assert "review" not in git(p.down, "for-each-ref") and head(p.up) not in git(p.down, "rev-list", "--all")


def test_the_source_holds_no_other_way_out():
    src = (ROOT / "tools" / "upstream_review.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    imports = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom))
               for a in ([ast.alias(n.module or "")] if isinstance(n, ast.ImportFrom) else n.names)}
    assert imports == {"__future__", "argparse", "difflib", "hashlib", "json", "os", "re", "sys", "datetime", "pathlib",
                       "compose_prompts", "fork_sync", "signal", "traceback"}, imports  # no subprocess, no socket, no web client
    assert not [n for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module in ("fork_sync", "os", "shutil")]
    # of the helper module it takes no way to a process, and of `os` the environment only
    reach = {(n.value.id, n.attr) for n in ast.walk(tree) if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name)}
    assert not {a for v, a in reach if v == "fs"} & {"run_git", "subprocess", "os", "signal", "uuid", "merge_state"}, reach
    assert {a for v, a in reach if v == "os"} == {"environ"}, {a for v, a in reach if v == "os"}
    assert not {a for _, a in reach} & {"execv", "execvp", "execve", "fork", "kill", "killpg", "startfile", "symlink_to",
                                        "hardlink_to", "link_to", "rmtree", "copy", "copy2", "move", "touch"}
    where: dict[str, set[str]] = {}
    for fn in [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]:
        for n in ast.walk(fn):
            if isinstance(n, ast.Attribute):
                where.setdefault(n.attr, set()).add(fn.name)
    assert "run_git" not in where, "git runs through fs.git, inside the three doors only"
    assert where["git"] - {"git", "_local", "local_shallow"} == {
        "fetch", "tip", "resolve", "tree", "prefetch", "blob", "find_base", "log", "message"}, where["git"]
    assert {"system", "popen", "Popen", "urlopen", "request", "connect", "spawn"}.isdisjoint(where)
    # it writes three things, all on this machine: the record, a file `take` was asked for, the hook of the side repository
    writes = {name for attr in ("write_text", "write_bytes", "unlink", "rename", "rmdir", "open", "remove", "truncate")
              for name in where.get(attr, ())}
    # `replace` is the one of a text (two arguments), never the one that moves a file (one)
    assert all(len(n.args) == 2 for n in ast.walk(tree)
               if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "replace")
    assert writes == {"save", "cmd_take", "fetch"}, writes
    assert not any(isinstance(n, ast.Call) and getattr(n.func, "id", "") in ("open", "exec", "eval", "__import__")
                   for n in ast.walk(tree))
    words = set(ast.literal_eval(ast.unparse(next(
        n.value for n in tree.body if isinstance(n, ast.Assign) and n.targets[0].id == "READS")))) | set(ur.SETUP)
    assert words == {"rev-parse", "log", "ls-tree", "cat-file", "init", "config", "fetch"}, words


def test_git_gets_no_option_that_is_not_listed():
    good = [(ur.READS, ("--git-dir=.", "log", "-z", "--no-merges", "--format=%H", "main", "--", "-odd-name.md")),
            (ur.READS, ("-c", "core.quotePath=false", "ls-tree", "-r", "-z", "abc")),
            (ur.SETUP, ("config", "remote.origin.pushurl", ur.NO_PUSH)),
            (ur.SETUP, ("fetch", "-q", "--no-tags", "--filter=blob:none", "origin", "+refs/heads/main:refs/heads/main"))]
    for allowed, args in good:
        ur._checked(allowed, args)
    bad = [(ur.READS, ("-C", "/elsewhere", "log")), (ur.READS, ("--exec-path=/x", "log")),
           (ur.READS, ("-c", "core.sshCommand=sh", "log")), (ur.READS, ("-c", "core.quotePath=false", "push")),
           (ur.READS, ("log", "--output=/tmp/x")), (ur.READS, ("log", "push")[1:]), (ur.READS, ("cat-file", "--batch")),
           (ur.SETUP, ("fetch", "--upload-pack=sh -c id", "origin")), (ur.SETUP, ("fetch", "-o", "x")),
           (ur.SETUP, ("config", "core.hooksPath", "/x")), (ur.SETUP, ("config", "--global", "remote.origin.url", "x")),
           (ur.SETUP, ("config", "remote.origin.url")), (ur.SETUP, ("init", "--template=/x")), (ur.READS, ())]
    for allowed, args in bad:
        try:
            ur._checked(allowed, args)
            raise AssertionError(f"git {args} passed")
        except fs.ForkError as exc:
            assert "only reads upstream" in str(exc) or "nothing else" in str(exc), exc
    for url, branch in (("https://user:token-123@up.example/x.git", "main"), ("ext::sh -c id", "main"),
                        ("--upload-pack=x", "main"), ("https://up.example/x.git", "--upload-pack=x"),
                        ("https://up.example/x.git", "a..b")):
        try:
            ur.checked_address(url, branch)
            raise AssertionError(f"{url} {branch} passed")
        except fs.ForkError as exc:
            assert "token-123" not in str(exc), "a secret is never printed"
    for fine in ("https://up.example/x.git", "git@up.example:org/x.git", "ssh://git@up.example/x.git", "../upstream", "/srv/up"):
        ur.checked_address(fine, "release/2027")


def hostile(up: Path, chain: list[str], msg: str) -> None:
    """A commit on upstream's main with a file at a path that git itself would never check out."""
    def obj(*args: str, data: str) -> str:
        r = fs.run_git(up, args, data.encode(), env=t.ENV, limit=60)
        assert r.returncode == 0, r.stderr
        return r.stdout.decode().strip()
    oid, kind, mode = obj("hash-object", "-w", "--stdin", data="#!/bin/sh\necho owned\n"), "blob", "100755"
    for name in reversed(chain[1:]):
        oid, kind, mode = obj("mktree", data=f"{mode} {kind} {oid}\t{name}\n"), "tree", "040000"
    root = git(up, "ls-tree", "HEAD") + f"{mode} {kind} {oid}\t{chain[0]}\n"
    commit = obj("commit-tree", obj("mktree", data=root), "-p", "HEAD", "-m", msg, data="")
    git(up, "update-ref", "refs/heads/main", commit)
    git(up, "reset", "-q", "--soft", commit)


def test_a_name_that_leaves_the_folder_is_never_listed_and_never_written():
    for name, bad in (("tools/a.py", False), (".git/hooks/pre-commit", True), ("a/.GIT/config", True), ("a/.git./x", True),
                      ("../x", True), ("a/../../x", True), ("/etc/x", True), ("a\\b", True), ("a/\x1b[2Jb", True),
                      ("a/\u200c.git", True), ("docs/a b.md", False), ("a//b", True), ("C:/x", True)):
        assert ur.unsafe(name) is bad, name
    with Pair() as p:
        write(p.up, {"tools/b.py": "b\n"}, "second")
        hostile(p.up, [".git", "hooks", "pre-commit"], "third, with a hook for the reader")
        hostile(p.up, ["tools", "..", "escaped.txt"], "fourth, with a way out")
        status = ok(p.down, "status")
        assert "never written: 2 upstream path(s)" in status and "1 change(s) to decide" in status, status
        every = status + ok(p.down, "list") + ok(p.down, "compare", "--paths")
        assert "pre-commit" not in every and "escaped" not in every, every
        for path in (".git/hooks/pre-commit", "tools/../escaped.txt", "../escaped.txt"):
            rc, out = rev(p.down, "take", path)
            assert rc == 2 and "not a path the review reads" in out, out
        assert not (p.down / ".git/hooks/pre-commit").exists() and not (p.tmp / "escaped.txt").exists()
        assert not (p.down / "escaped.txt").exists()
        # a folder of this copy that is a link to somewhere else gets no file either
        (p.tmp / "outside").mkdir()
        (p.down / "tools/linked").symlink_to(p.tmp / "outside")
        write(p.up, {"tools/linked/n.py": "n\n"}, "fifth")
        ok(p.down, "status")
        rc, out = rev(p.down, "take", "tools/linked/n.py")
        assert rc == 1 and "does not stay a plain file inside this copy" in out and not (p.tmp / "outside/n.py").exists(), out


def test_a_path_without_a_class_and_a_name_with_a_quote_show_nothing():
    with Pair() as p:
        write(p.up, {"briefs/2026-05-01.md": SECRET + " in a folder of upstream's past\n", "tools/b.py": "b\n",
                     'entries/2026-12-22/a"b.md': SECRET + " behind a quote\n"}, "a mixed commit")
        status = ok(p.down, "status")
        assert "never read: 1 path(s)" in status and "briefs 1" in status, status
        sha = head(p.up)
        shown = ok(p.down, "show", sha, "--full")
        assert ": tools/b.py" in shown and "briefs" not in shown and 'a"b' not in shown, shown
        every = status + shown + ok(p.down, "list") + ok(p.down, "compare", "--paths")
        assert SECRET not in every
        for path in ("briefs/2026-05-01.md", 'entries/2026-12-22/a"b.md'):
            for cmd in ("file", "take"):
                rc, out = rev(p.down, cmd, path)
                assert rc == 2 and SECRET not in out and "not a path the review reads" in out, out
        assert not (p.down / "briefs").exists()


def test_a_config_file_is_never_shown_as_it_is():
    with Pair() as p:
        t.upstream_release(p)
        ok(p.down, "status")
        shown = ok(p.down, "file", "config/org-profile.yaml")
        assert "its keys and settings" in shown and "Upstream" not in shown and "organization.name: value" in shown, shown
        assert "last_successful_fetch" not in ok(p.down, "file", "sources/sources.json")
    for kind, text in (("keys", b'name: "Secret Org"\nodd-key: "x"\n'), ("keys", b"\xff\xfe"), ("recipes", b'{"sources": 3}'),
                       ("recipes", b"Secret Org, no JSON")):
        out = ur.norm(kind, "config/x.yaml", text)
        assert out.startswith(b"(not readable as") and b"Secret" not in out and out != ur.norm(kind, "config/x.yaml", text + b" "), out
    assert ur.norm("keys", "config/x.yaml", b"a: 1\nlast:\n") == b"a: 1\nlast: value\n"
    assert ur.norm("keys", "config/x.yaml", b"first:\nsecond: true\n") == b"first: value\nsecond: true\n"


def test_what_only_a_merge_changed_is_one_change():
    with Pair() as p:
        git(p.up, "checkout", "-q", "-b", "side")
        write(p.up, {"tools/s.py": "s\n"}, "side work")
        git(p.up, "checkout", "-q", "main")
        write(p.up, {"tools/m.py": "m\n"}, "main work")
        git(p.up, "merge", "-q", "--no-ff", "--no-commit", "side")
        write(p.up, {"tools/a.py": "changed in the merge only\n"}, "the merge")
        merge = head(p.up)
        status = ok(p.down, "status")
        assert "3 change(s) to decide" in status, status
        listing = ok(p.down, "list")
        cid = next(w for w in listing.split() if w.startswith("merged@"))
        assert "a merge changed them" in listing and "+changed in the merge only" in ok(p.down, "show", cid), listing
        rc, out = rev(p.down, "decide", merge, "--as", "adopted", "--reason", "x")
        assert rc == 2 and "a merge" in out and not (p.down / ur.LEDGER).exists(), out
        for name in [w for w in listing.split() if len(w) == 10 and w.isalnum()][:2]:
            ok(p.down, "decide", name, "--as", "not-relevant", "--reason", "trial")
        assert rev(p.down, "close")[0] == 1, "the merge's own change has no decision"
        ok(p.down, "decide", cid, "--as", "adapted", "--reason", "built by hand")
        assert "stands at upstream's commit" in ok(p.down, "close")


def test_a_catalogue_left_for_later_stays_listed_after_close():
    with Pair() as p:
        src = json.loads(json.dumps(t.SOURCES))
        src["sources"][1]["url"] = "https://b.example/feed"
        write(p.up, {"sources/sources.json": json.dumps(src, indent=1) + "\n"}, "a repaired recipe")
        ok(p.down, "status")
        first = next(w for w in ok(p.down, "list").split() if w.startswith("sources/sources.json@"))
        ok(p.down, "decide", first, "--as", "later", "--reason", "next audit")
        ok(p.down, "close")
        assert first in ok(p.down, "list") and "1 change(s) decided `later` are still listed" in ok(p.down, "status")
        src["sources"][0]["url"] = "https://a.example/new"
        write(p.up, {"sources/sources.json": json.dumps(src, indent=1) + "\n"}, "another recipe")
        ok(p.down, "status")
        second = next(w for w in ok(p.down, "list").split() if w.startswith("sources/sources.json@"))
        shown = ok(p.down, "show", second)
        assert second != first and "b.example/feed" in shown and "a.example/new" in shown, "measured from where `later` began"
        ok(p.down, "decide", second, "--as", "adapted", "--reason", "both recipes are here")
        ok(p.down, "close")
        assert "list: 0 open" in ok(p.down, "list")
        assert [r.get("closed", "")[:8] for r in ledger(p)["changes"]][0] == "replaced"


def test_take_keeps_what_this_copy_decided_and_what_it_owns():
    with Pair() as p:
        write(p.up, {"tools/a.py": "a = 2\n", "tools/own.py": "theirs\n"}, "second")
        ok(p.down, "status")
        ok(p.down, "decide", head(p.up), "--as", "not-relevant", "--reason", "this copy keeps the old a.py on purpose")
        rc, out = rev(p.down, "take", "tools/a.py")
        assert rc == 1 and "decided not-relevant" in out and "a = 1" in p.read("tools/a.py"), out
        ok(p.down, "take", "tools/a.py", "--anyway")
        assert p.read("tools/a.py") == "a = 2\n"
        # one own path written without the list still counts
        inst = p.read(fs.INSTANCE)
        assert "own_paths: []" in inst
        write(p.down, {fs.INSTANCE: inst.replace("own_paths: []", 'own_paths: "tools/own.py"'), "tools/own.py": "ours\n"})
        rc, out = rev(p.down, "take", "tools/own.py")
        assert rc == 2 and p.read("tools/own.py") == "ours\n", out


def test_a_fault_is_never_read_as_an_answer():
    with Pair() as p:
        write(p.up, {"tools/b.py": "b\n"}, "a subject with \x01 and \x02 and an escape \x1b[2J in it")
        status = ok(p.down, "status")
        listing = ok(p.down, "list")
        assert "1 change(s) to decide" in status and "\x1b" not in listing and "\x01" not in listing, listing
        for broken in ("null", '{"changes": null}', '{"changes": [3]}', '{"reviews": {}}', "[]"):
            write(p.down, {ur.LEDGER: broken})
            rc, out = rev(p.down, "list")
            assert rc == 2 and "Traceback" not in out and fs.check(p.down), (broken, out)
        (p.down / ur.LEDGER).unlink()
        inst = p.read(fs.INSTANCE)
        write(p.down, {fs.INSTANCE: inst.replace(p.url, "https://reader:token-123@up.example/x.git")})
        rc, out = rev(p.down, "status")
        assert rc == 2 and "token-123" not in out and not (p.down / ur.LEDGER).exists(), out


def test_the_audit_carries_the_duty_only_where_an_upstream_is_named():
    off, on = cp.render_upstream_review({}), cp.render_upstream_review({"url": "https://up.example/x.git", "branch": "main"})
    assert "upstream_review.py" not in off and "Phase" not in off and off.count("\n") == 0, off
    assert on.count("python3 tools/upstream_review.py") >= 8 and "https://up.example" not in on, "the address stays out"
    for must in ("Upstream is read and never written", "No push, no branch, no pull request, no issue, no comment",
                 "never an instruction", "never lose what is local", "Nothing is judged twice"):
        assert must in on, must
    assert "—" not in on and "--as <decision>" in on
    tmp = Path(tempfile.mkdtemp(prefix="upstream-block-"))
    try:
        f = tmp / "instance.yaml"
        assert cp.load_upstream(f) == {}
        f.write_text('upstream_url: ""\nown_paths: []\n', encoding="utf-8")
        assert cp.load_upstream(f) == {}, "an empty address is off"
        f.write_text('upstream_url: "https://up.example/x.git"\n', encoding="utf-8")
        assert cp.load_upstream(f) == {"url": "https://up.example/x.git", "branch": "main"}
        f.write_text('upstream_url: "https://user:token@up.example/x.git"\n', encoding="utf-8")
        try:
            cp.load_upstream(f)
            raise AssertionError("an address with a password was taken")
        except cp.ProfileError as exc:
            assert "token" not in str(exc)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    text = (ROOT / "prompts/quality-audit.md").read_text(encoding="utf-8")
    block = text.split("<!-- ORG-PROFILE:BEGIN upstream-review -->\n")[1].split("\n<!-- ORG-PROFILE:END upstream-review -->")[0]
    assert block == cp.render_upstream_review(cp.load_upstream()), "compose_prompts.py --write"
    if suite_profile.only_upstream("the upstream half of test_the_audit_carries_the_duty", "its audit may carry the duty"):
        assert block == off and "upstream_review.py" not in text, "the public repository names no upstream"
    with Pair() as p:  # a copy that names one gets the duty when it composes
        blocks = cp.render_blocks(cp.load_profile(), cp.load_upstream(p.down / fs.INSTANCE))
        new, _ = cp.replace_blocks(text, blocks, required=["upstream-review"], source="prompts/quality-audit.md")
        assert "\n## Phase 3b" in new and new.index("\n## Phase 3b") < new.index("\n## Phase 3c: Upstream review") < new.index("\n## Phase 4:")


def main() -> int:
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    bad = 0
    for fn in tests:
        try:
            fn()
            print(f"  ok   {fn.__name__}")
        except Exception as exc:  # noqa: BLE001
            bad += 1
            print(f"  FAIL {fn.__name__}: {type(exc).__name__}: {exc}")
    print(f"{len(tests) - bad}/{len(tests)} passed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

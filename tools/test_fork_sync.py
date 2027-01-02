#!/usr/bin/env python3
"""Offline self-test for `tools/fork_sync.py`.

    python3 tools/test_fork_sync.py

Pins the promise to a downstream instance: a pull brings the platform and never
the intelligence, never settles a conflict unseen, and keeps every value the
instance set. `test_this_repository_is_classified` runs `check` on the real
tree, so a new top-level path cannot ship without a line in
config/fork-manifest.yaml. `test_an_empty_store_builds_and_passes` empties a
copy of the real platform and runs the store gate over it, then fills the
profile and runs the gate and the site build. It leaves out the link check and
the test suites (they run on their own here, over filled values in
tools/test_filled_profile.py, and inside the instance after a pull).
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import fork_sync as fs  # noqa: E402
import suite_profile  # noqa: E402

ENV = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
       "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null"}
os.environ.update(ENV)

PROMPT = """# Prompt
> **Prompt version:** v4.1

<!-- ORG-PROFILE:BEGIN org-data -->
{org}
<!-- ORG-PROFILE:END org-data -->

one
two
three
four
five
six
seven
"""
PROFILE = """# the profile
organization:
  # the name
  name: "Upstream Org"
  audience: |
    readers
    of this
attack_surface:
  components: []
policy_watch:
  - "swiss topic"
deployment:
  site_url: "https://up.example/"
"""
SOURCES = {"schema_version": 2, "last_updated": "2026-12-01", "sources": [
    {"id": "a", "url": "https://a.example/", "notes": "n", "status": "active", "tier": "standard",
     "last_successful_fetch": "2026-12-01", "consecutive_failures": 3},
    {"id": "b", "url": "https://b.example/", "notes": "", "status": "active", "tier": "standard",
     "last_successful_fetch": "2026-12-01"}]}
FILES = {
    "tools/a.py": "a = 1\nb = 2\nc = 3\nd = 4\ne = 5\n",
    "tools/old.py": "old\n",
    "tools/compose_prompts.py": "import sys\nsys.exit(0)\n",
    "prompts/cti-run.md": PROMPT.format(org="Upstream Org"),
    "prompts/CHANGELOG.md": "# Log\n\n## 4.1 — 2026-12-01 (first)\n",
    "config/org-profile.yaml": PROFILE,
    "config/branding.yaml": 'site:\n  url: "https://up.example/"\n  github_repo: "up/up"\n  demo_note: "This is a demo setup."\n  intro: "For the defenders of upstream."\n'
                            'analytics:\n  provider: "umami"\nstix:\n  id_namespace: ""\n',
    "sources/sources.json": json.dumps(SOURCES, indent=1) + "\n",
    ".claude/settings.json": json.dumps({"effort": "high", "allow": ["Read", "Edit"], "hooks": {"x": 1}}, indent=2) + "\n",
    ".claude/memory/MEMORY.md": "# Memory\n\n- [Orders](operator-directive-1.md): x\n- [Lessons](lessons.md): y\n",
    ".claude/memory/operator-directive-1.md": "do\n",
    ".claude/memory/lessons.md": "- one\n",
    ".github/workflows/deploy.yml": "deploy: 1\n",
    "entries/2026-12-01/x.md": "upstream finding\n",
    "runs/2026-12-01/r.md": "run\n",
    "work/r/note.md": "note\n",
    "threat-model/README.md": "how\n",
    "threat-model/events/.gitkeep": "",
    "threat-model/events/evt.md": "event\n",
    "state/cves_seen.json": '{"schema_version": 1, "last_updated": "2026-12-01", "cves": [{"id": "CVE-1"}]}\n',
    "state/cves/2026/2026-12-01.jsonl": '{"id":"CVE-2026-1","pub":"2026-12-01"}\n',
    "state/cves/older/2024-03.jsonl": '{"id":"CVE-2024-1","pub":"2024-03-01"}\n',
    "state/coverage_backlog.md": "# Backlog\n\n## Open\n\n| Surfaced | Item |\n|---|---|\n| 2026-12-01 | x |\n",
    "entities/registry.yaml": 'schema: 1\nentities:\n  - key: "actor:x"\n',
    "entities/README.md": "keys\n",
    "README.md": "# Upstream\n",
    "CNAME": "up.example\n",
}


def git(root: Path, *args: str) -> str:
    """The tool's own runner: a group of its own, ended as a whole after a minute."""
    p = fs.run_git(root, args, env=ENV, limit=60)
    if p.returncode != 0:
        raise AssertionError(f"git {' '.join(args)}: {p.stderr.decode('utf-8', 'replace')}")
    return p.stdout.decode("utf-8")


def run(root: Path, *args: str) -> tuple[int, str]:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        rc = fs.main(["--root", str(root), *args])
    return rc, buf.getvalue()


def write(root: Path, files: dict[str, str | None], msg: str = "") -> None:
    for rel, text in files.items():
        p = root / rel
        if text is None:
            p.unlink()
            continue
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    if msg:
        git(root, "add", "-A")
        git(root, "commit", "-qm", msg)


class Pair:
    """An upstream repository and an initialized instance of it."""

    def __init__(self, init: bool = True):
        self.tmp = Path(tempfile.mkdtemp(prefix="fork-sync-test-"))
        self.up, self.down = self.tmp / "up", self.tmp / "down"
        self.up.mkdir()
        git(self.up, "init", "-q", "-b", "main")
        git(self.up, "config", "uploadpack.allowFilter", "true")
        git(self.up, "config", "uploadpack.allowAnySHA1InWant", "true")
        manifest = (ROOT / fs.MANIFEST).read_text(encoding="utf-8")
        write(self.up, {**FILES, fs.MANIFEST: manifest}, "first")
        # over a real transport, so that the filter counts
        git(self.tmp, "clone", "-q", self.url, "down")
        git(self.down, "remote", "rename", "origin", "upstream")
        if init:
            rc, out = run(self.down, "init", "--apply", "--upstream", self.url)
            assert rc == 0, out
            git(self.down, "add", "-A")
            git(self.down, "commit", "-qm", "instance")

    @property
    def url(self) -> str:
        return self.up.as_uri()

    def read(self, rel: str) -> str:
        return (self.down / rel).read_text(encoding="utf-8")

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        shutil.rmtree(self.tmp, ignore_errors=True)


def test_this_repository_is_classified():
    problems = fs.check(ROOT)
    assert not problems, "\n".join(problems)


def test_the_longest_line_decides_and_own_paths_come_first():
    text = (ROOT / fs.MANIFEST).read_text(encoding="utf-8")
    man = fs.Manifest(text)
    want = {"tools/x.py": "platform", "docs/pipeline.md": "platform", "docs/audits/a.md": "instance",
            "docs/adr/0001-x.md": "platform", "docs/goals.md": "platform", "docs/decisions/0001-x.md": "instance",
            "threat-model/README.md": "platform", "tools/requirements.txt": "platform",
            ".claude/rules/decision-records.md": "platform", "entities/registry.yaml": "instance",
            "entities/README.md": "platform", "threat-model/events/e.md": "instance", "state/new.json": "instance",
            ".claude/memory/verification-lessons.md": "shared", ".claude/memory/decision-x.md": "instance",
            ".claude/rules/instance-soc.md": "instance", ".github/workflows/deploy-site.yml": "shared",
            ".github/workflows/instance-deploy.yml": "instance", "brand-new/x": None, "toolsx": None}
    assert {p: man.cls(p) for p in want} == want
    own = fs.Manifest(text, ["prompts/verification.md", "brand-new/"])
    assert own.cls("prompts/verification.md") == "instance" == own.cls("brand-new/x")
    bad = fs.Manifest('paths:\n  - path: "a"\n    class: "shared"\n  - path: "a"\n    class: "odd"\n')
    assert len(bad.problems) == 4, bad.problems


def test_init_is_a_dry_run_then_leaves_a_clean_instance():
    with Pair(init=False) as p:
        rc, out = run(p.down, "init", "--upstream", p.url)
        assert rc == 0 and "dry run" in out and not git(p.down, "status", "--porcelain"), out
        git(p.down, "remote", "rename", "upstream", "origin")
        rc, out = run(p.down, "init", "--apply", "--upstream", p.url)
        assert rc == 2 and "origin" in out, "a push would empty upstream"
        git(p.down, "remote", "set-url", "origin", "git@github.com:soc/cti.git")
        rc, out = run(p.down, "init", "--apply", "--upstream", p.url)
        assert rc == 0, out
        for gone in ("entries", "runs", "work", "state/cves", "CNAME", "threat-model/events/evt.md",
                     ".claude/memory/operator-directive-1.md"):
            assert not (p.down / gone).exists(), gone
        for kept in ("tools/a.py", "threat-model/events/.gitkeep", "threat-model/README.md", ".claude/memory/lessons.md"):
            assert (p.down / kept).exists(), kept
        assert json.loads(p.read("state/cves_seen.json")) == {"schema_version": 1, "last_updated": None, "cves": []}
        assert "2026-12-01" not in p.read("state/coverage_backlog.md") and "|---|" in p.read("state/coverage_backlog.md")
        assert p.read("entities/registry.yaml") == "schema: 1\nentities:\n"
        assert "operator-directive" not in p.read(fs.MEMORY_INDEX) and "lessons.md" in p.read(fs.MEMORY_INDEX)
        a = json.loads(p.read("sources/sources.json"))["sources"][0]
        assert (a["last_successful_fetch"], a["consecutive_failures"]) == (None, 0)
        brand = p.read("config/branding.yaml")
        assert 'provider: "none"' in brand and 'github_repo: "soc/cti"' in brand and 'id_namespace: ""' not in brand
        assert 'demo_note: ""' in brand and "demo setup" not in brand, "a new instance calls itself a demo"
        assert 'intro: ""' in brand and "upstream" not in brand, "a new instance opens with upstream's sentence"
        assert 'site_url: ""' in p.read("config/org-profile.yaml") and "# the name" in p.read("config/org-profile.yaml")
        assert "Upstream" not in p.read("README.md").splitlines()[0]
        inst = fs.read_instance(p.down)
        assert inst["synced_commit"] == git(p.up, "rev-parse", "HEAD").strip() and inst["synced_version"] == "4.1"
        assert run(p.down, "check")[0] == 0
        assert run(p.down, "init", "--apply")[0] == 2, "never twice"


def test_a_copy_without_history_finds_its_upstream_commit():
    with Pair(init=False) as p:
        want = git(p.up, "rev-parse", "HEAD").strip()
        write(p.up, {"tools/a.py": "later\n"}, "second")
        shutil.rmtree(p.down / ".git")
        git(p.down, "init", "-q", "-b", "main")
        write(p.down, {}, "from a template")
        rc, out = run(p.down, "init", "--apply", "--upstream", p.url)
        assert rc == 0 and fs.read_instance(p.down)["synced_commit"] == want, out


def upstream_release(p: Pair) -> None:
    src = json.loads(json.dumps(SOURCES))
    src["sources"][0].update(url="https://a.example/feed", notes="n | feed moved", consecutive_failures=9)
    src["sources"].append({"id": "c", "url": "https://c.example/", "notes": "", "status": "active",
                           "last_successful_fetch": "2026-12-20"})
    write(p.up, {
        "tools/a.py": FILES["tools/a.py"].replace("a = 1", "a = 10"),
        "tools/new.py": "new\n",
        "tools/old.py": None,
        "prompts/cti-run.md": PROMPT.format(org="Upstream Org, reworded").replace("v4.1", "v4.2").replace("six", "SIX"),
        "prompts/CHANGELOG.md": "# Log\n\n## 4.2 — 2026-12-20 (second)\n\n## 4.1 — 2026-12-01 (first)\n",
        "config/org-profile.yaml": PROFILE.replace("Upstream Org", "Renamed Upstream").replace(
            'components: []', 'components: []\n  # who hosts us\n  hosters:\n    - "Swiss Host"')
        + '  # how it is confirmed\n  confirm: "site"\n  build: true\n',
        "sources/sources.json": json.dumps(src, indent=1) + "\n",
        ".claude/settings.json": json.dumps({"effort": "xhigh", "allow": ["Read", "Edit", "Glob"], "hooks": {"x": 2}},
                                            indent=2) + "\n",
        ".claude/memory/lessons.md": "- one\n- upstream lesson\n",
        ".claude/memory/MEMORY.md": FILES[".claude/memory/MEMORY.md"] + "- [New orders](operator-directive-2.md): z\n",
        ".claude/memory/operator-directive-2.md": "more\n",
        ".github/workflows/deploy.yml": "deploy: 2\n",
        "entries/2026-12-20/upstream-only.md": "SECRET-UPSTREAM-FINDING\n",
        "state/cves_seen.json": '{"cves": [{"id": "CVE-2"}]}\n',
        "README.md": "# Upstream, new\n",
    }, "second")


def test_a_pull_brings_the_platform_and_never_the_intelligence():
    with Pair() as p:
        profile = p.read("config/org-profile.yaml").replace("Upstream Org", "Our Bank").replace(
            "components: []", 'components:\n    # ours\n    - "Example Box"')
        ours = json.loads(p.read("sources/sources.json"))
        ours["sources"][0].update(last_successful_fetch="2026-12-19", tier="essential")
        del ours["sources"][1]
        settings = {"effort": "high", "allow": ["Read", "Bash(x)"], "hooks": {"x": 1}}
        write(p.down, {
            "entries/2026-12-19/ours.md": "our finding\n",
            "state/cves_seen.json": '{"cves": [{"id": "CVE-9"}]}\n',
            "config/org-profile.yaml": profile,
            "prompts/cti-run.md": PROMPT.format(org="Our Bank").replace("two", "two, and our local rule"),
            "sources/sources.json": json.dumps(ours, indent=1) + "\n",
            ".claude/settings.json": json.dumps(settings, indent=2) + "\n",
            ".claude/memory/lessons.md": "- one\n- our lesson\n",
        }, "ours")
        upstream_release(p)
        rc, out = run(p.down, "status")
        assert rc == 0 and "4.2 2026-12-20 (second)" in out and "4.1 2026" not in out, out
        assert "deploy.yml" in out and "upstream-only" not in out and not git(p.down, "status", "--porcelain")
        rc, out = run(p.down, "pull", "--no-gate")
        assert rc == 0, out
        assert "claude/upstream-" in git(p.down, "rev-parse", "--abbrev-ref", "HEAD")
        # the platform arrived
        assert "a = 10" in p.read("tools/a.py") and p.read("tools/new.py") == "new\n"
        assert not (p.down / "tools/old.py").exists()
        # the local prompt edit is merged, the rendered block is ours
        prompt = p.read("prompts/cti-run.md")
        assert all(x in prompt for x in ("v4.2", "SIX", "our local rule", "Our Bank")) and "reworded" not in prompt
        # values kept, upstream's change of a value stays there, new keys empty
        new = p.read("config/org-profile.yaml")
        assert 'name: "Our Bank"' in new and "Renamed" not in new and "# ours" in new and "Swiss Host" not in new
        doc = fs.compose_prompts.parse_yaml_subset(new)
        assert doc["attack_surface"] == {"components": ["Example Box"], "hosters": []} and doc["policy_watch"] == ["swiss topic"]
        assert doc["deployment"] == {"site_url": "", "confirm": "", "build": "true"}
        assert new.index("# who hosts us") < new.index("hosters:") and "deployment.confirm" in out
        # the catalogue: recipe in, read state, own choice and own removal kept
        src = {s["id"]: s for s in json.loads(p.read("sources/sources.json"))["sources"]}
        assert set(src) == {"a", "c"} and src["a"]["url"] == "https://a.example/feed"
        assert src["a"]["last_successful_fetch"] == "2026-12-19" and src["a"]["tier"] == "essential"
        assert src["a"]["consecutive_failures"] == 0 and src["c"]["last_successful_fetch"] is None
        st = json.loads(p.read(".claude/settings.json"))
        assert st == {"effort": "xhigh", "allow": ["Read", "Bash(x)", "Glob"], "hooks": {"x": 2}}, st
        assert p.read(".claude/memory/lessons.md").splitlines() == ["- one", "- our lesson", "- upstream lesson"]
        assert "New orders" not in p.read(fs.MEMORY_INDEX)
        # by hand, reported
        assert p.read(".github/workflows/deploy.yml") == "deploy: 1\n" and "deploy.yml" in out
        # the intelligence did not
        assert p.read("entries/2026-12-19/ours.md") == "our finding\n"
        assert not (p.down / "entries/2026-12-20").exists() and "CVE-9" in p.read("state/cves_seen.json")
        assert "Upstream, new" not in p.read("README.md")
        blob = git(p.up, "rev-parse", "HEAD:entries/2026-12-20/upstream-only.md").strip()
        env = {**ENV, "GIT_NO_LAZY_FETCH": "1"}
        assert subprocess.run(["git", "cat-file", "-e", blob], cwd=p.down, env=env, capture_output=True).returncode != 0
        listing = Path(out.split("--pathspec-from-file=")[1].splitlines()[0])
        changed = listing.read_text(encoding="utf-8").split()
        assert fs.INSTANCE in changed and not any(c.startswith(("entries/", "state/")) for c in changed)
        git(p.down, "add", f"--pathspec-from-file={listing}")
        git(p.down, "commit", "-qm", "pull")
        assert not git(p.down, "status", "--porcelain"), "the printed command commits all of it"
        assert run(p.down, "check") == (0, run(p.down, "check")[1])
        rc, out = run(p.down, "pull")
        assert rc == 0 and "nothing new" in out, out


def test_a_conflict_is_named_and_stops_the_pull():
    with Pair() as p:
        write(p.down, {"tools/a.py": FILES["tools/a.py"].replace("a = 1", "a = 7"), "tools/old.py": "old, ours\n",
                       "tools/compose_prompts.py": None}, "ours")
        upstream_release(p)
        rc, out = run(p.down, "pull")
        assert rc == 1 and "tools/a.py: both changed the same lines" in out and "tools/old.py: upstream removed" in out
        assert "a = 7" in p.read("tools/a.py") and "a = 10" in p.read("tools/a.py"), "both versions are there"
        assert "git add" not in out and p.read("tools/old.py") == "old, ours\n"
        rc, out = run(p.down, "pull", "--continue", "--no-gate")
        assert rc == 1 and "markers left in tools/a.py" in out, out
        write(p.down, {"tools/a.py": "a = 7\n", "tools/compose_prompts.py": FILES["tools/compose_prompts.py"]})
        rc, out = run(p.down, "pull", "--continue", "--no-gate")
        assert rc == 0 and "git commit" in out, out


def test_a_dirty_tree_is_refused_and_own_paths_are_left_alone():
    with Pair() as p:
        write(p.down, {fs.INSTANCE: p.read(fs.INSTANCE).replace("own_paths: []", 'own_paths:\n  - "tools/a.py"')})
        upstream_release(p)
        assert run(p.down, "pull")[0] == 2
        git(p.down, "commit", "-qam", "own")
        rc, out = run(p.down, "pull", "--no-gate", "--by-hand")
        assert rc == 0 and p.read("tools/a.py") == FILES["tools/a.py"], out
        assert p.read(".github/workflows/deploy.yml") == "deploy: 2\n"


def test_check_finds_a_pull_that_carries_content_and_an_unknown_path():
    with Pair() as p:
        upstream_release(p)
        run(p.down, "pull", "--no-gate")
        write(p.down, {"entries/2026-12-21/x.md": "x\n"})
        rc, out = run(p.down, "check")
        assert rc == 1 and "uncommitted pull" in out, out
        git(p.down, "add", "-A")
        git(p.down, "commit", "-qm", "both in one")
        rc, out = run(p.down, "check")
        assert rc == 1 and "entries/2026-12-21/x.md" in out, out
    with Pair() as p:
        write(p.down, {"extra/x.md": "x\n"})
        rc, out = run(p.down, "check")
        assert rc == 1 and "extra/x.md" in out and "own_paths" in out, out


def test_a_later_own_path_does_not_condemn_an_old_pull():
    with Pair() as p:
        upstream_release(p)
        assert run(p.down, "pull", "--no-gate", "--by-hand")[0] == 0
        # named before the commit as well as after it
        write(p.down, {fs.INSTANCE: p.read(fs.INSTANCE).replace(
            "own_paths: []", 'own_paths:\n  - ".github/workflows/"')})
        rc, out = run(p.down, "check")
        assert rc == 0, out
        write(p.down, {}, "pull")
        assert run(p.down, "check")[0] == 0
        write(p.down, {fs.INSTANCE: p.read(fs.INSTANCE) + '  - "tools/a.py"\n', "tools/a.py": "ours now\n"}, "own")
        rc, out = run(p.down, "check")
        assert rc == 0, out


def test_a_mixed_pull_fails_until_it_is_on_the_main_branch():
    with Pair() as p:
        git(p.tmp, "init", "-q", "--bare", "-b", "main", "own.git")
        git(p.down, "remote", "add", "origin", str(p.tmp / "own.git"))
        git(p.down, "push", "-q", "origin", "HEAD:main")
        upstream_release(p)
        assert run(p.down, "pull", "--no-gate")[0] == 0
        write(p.down, {"entries/2026-12-21/x.md": "x\n"}, "mixed")
        rc, out = run(p.down, "check")
        assert rc == 1 and "entries/2026-12-21/x.md" in out, out
        git(p.down, "revert", "--no-edit", "HEAD")
        out = run(p.down, "check")[1]
        assert out.count("changed 1 path(s)") == 1, "the revert is no pull: " + out
        git(p.down, "push", "-q", "origin", "HEAD:main")
        rc, out = run(p.down, "check")
        assert rc == 0 and "note" in out and "entries/2026-12-21/x.md" in out, "history cannot be fixed: " + out


def test_init_refuses_to_delete_what_upstream_does_not_have():
    mine = {"entries/2026-12-05/ours.md": "our finding\n", "threat-model/events/ours.md": "our event\n",
            "entries/2026-12-01/x.md": "upstream finding, with our update\n"}
    with Pair(init=False) as p:
        write(p.down, mine, "ours")
        for args in ((), ("--apply",), ("--apply", "--base", git(p.up, "rev-parse", "HEAD").strip())):
            rc, out = run(p.down, "init", "--upstream", p.url, *args)
            assert rc == 2 and all(m in out for m in mine) and "--adopt" in out, out
            assert not git(p.down, "status", "--porcelain"), "nothing written"


def test_adopt_keeps_everything_and_the_next_pull_works():
    with Pair(init=False) as p:
        write(p.down, {"entries/2026-12-05/ours.md": "our finding\n", "extra/x.md": "x\n", "NOTES.txt": "n\n",
                       "config/org-profile.yaml": p.read("config/org-profile.yaml").replace("Upstream Org", "Our Bank")},
              "ours")
        assert run(p.down, "init", "--adopt", "--upstream", p.url)[0] == 0
        assert not git(p.down, "status", "--porcelain"), "a dry run"
        rc, out = run(p.down, "init", "--adopt", "--apply", "--upstream", p.url)
        assert rc == 0 and git(p.down, "status", "--porcelain").split() == ["??", fs.INSTANCE], out
        assert "analytics.provider" in out and "site.url" in out, "still upstream's identity: " + out
        assert fs.read_instance(p.down)["own_paths"] == ["NOTES.txt", "extra/"]
        write(p.down, {}, "adopt")
        assert run(p.down, "check")[0] == 0
        upstream_release(p)
        rc, out = run(p.down, "pull", "--no-gate")
        assert rc == 0 and "a = 10" in p.read("tools/a.py") and "Our Bank" in p.read("config/org-profile.yaml"), out
        assert p.read("entries/2026-12-05/ours.md") == "our finding\n"
        assert not (p.down / "entries/2026-12-20").exists()


def test_a_fork_older_than_the_tool_takes_the_tool_and_adopts():
    with Pair(init=False) as p:
        git(p.up, "rm", "-q", fs.MANIFEST)
        write(p.up, {}, "before the tool")
        shutil.rmtree(p.down)
        git(p.tmp, "clone", "-q", p.url, "down")
        git(p.down, "remote", "rename", "origin", "upstream")
        base = git(p.up, "rev-parse", "HEAD").strip()
        write(p.down, {"entries/2026-12-05/ours.md": "our finding\n"}, "ours")
        write(p.up, {fs.MANIFEST: (ROOT / fs.MANIFEST).read_text(encoding="utf-8"),
                     "tools/a.py": "a = 5\n", "entries/2026-12-09/up.md": "theirs\n"}, "the tool")
        # the documented steps
        git(p.down, "fetch", "-q", "upstream")
        git(p.down, "checkout", "upstream/main", "--", fs.MANIFEST)
        git(p.down, "commit", "-qm", "the fork tool")
        rc, out = run(p.down, "init", "--adopt", "--apply", "--upstream", p.url)
        assert rc == 0 and fs.read_instance(p.down)["synced_commit"] == base, out
        write(p.down, {}, "adopt")
        rc, out = run(p.down, "pull", "--no-gate")
        assert rc == 0 and p.read("tools/a.py") == "a = 5\n" and not (p.down / "entries/2026-12-09").exists(), out


def shallow_copy(p: Pair) -> Path:
    write(p.up, {"tools/a.py": "a = 2\n"}, "second")
    write(p.up, {"tools/a.py": "a = 3\n"}, "third")
    git(p.tmp, "clone", "-q", "--depth", "2", p.url, "shallow")
    git(p.tmp / "shallow", "config", "uploadpack.allowFilter", "true")
    assert git(p.tmp / "shallow", "rev-parse", "--is-shallow-repository").strip() == "true"
    return p.tmp / "shallow"


def test_a_shallow_upstream_is_refused_before_any_fetch():
    with Pair(init=False) as p:
        up, real, seen = shallow_copy(p), fs.run_git, []

        def guard(cwd, args, *a, **k):
            seen.append(args)
            assert "fetch" not in args, "a fetch from a shallow upstream"
            return real(cwd, args, *a, **k)
        fs.run_git = guard
        try:
            for url in (str(up), up.as_uri()):
                rc, out = run(p.down, "init", "--upstream", url)
                assert rc == 2 and "shallow clone" in out and "--unshallow" in out, out
        finally:
            fs.run_git = real
        assert ("rev-parse", "--is-shallow-repository") in seen
        git(up, "fetch", "-q", "--unshallow")
        assert run(p.down, "init", "--upstream", str(up))[0] == 0, "complete now"


def test_a_shallow_server_ends_the_fetch_at_once():
    """An address whose folder the tool cannot look into. Runs only where this
    git obeys GIT_NO_LAZY_FETCH, which is what keeps the fetch from looping."""
    with Pair(init=False) as p:
        side = fs.Upstream(p.down, p.url, "main")
        blob = side.tree(side.fetch())["tools/a.py"]
        if side.git("cat-file", "blob", blob[1], ok=False).returncode == 0:
            print("  skip: this git ignores GIT_NO_LAZY_FETCH")
            return
        assert side.blob(blob) == FILES["tools/a.py"].encode(), "contents come by an explicit request"
        up, saved = shallow_copy(p), (fs.local_shallow, fs.FETCH_MAX)
        fs.local_shallow, fs.FETCH_MAX = (lambda *a: False), 10
        try:
            rc, out = run(p.down, "init", "--upstream", up.as_uri())
        finally:
            fs.local_shallow, fs.FETCH_MAX = saved
        assert rc == 2 and "shallow clone" in out, out


def test_a_git_command_that_hangs_dies_with_all_it_started():
    tmp = Path(tempfile.mkdtemp(prefix="fork-hang-"))
    try:
        nap = f"alias.nap=!sleep 60 & echo $! > {tmp}/child; wait"
        try:
            fs.run_git(tmp, ("-c", nap, "nap"), env=ENV, limit=2)
            raise AssertionError("it came back")
        except fs.ForkError as exc:
            assert "within 2 s" in str(exc)
        stat = Path(f"/proc/{(tmp / 'child').read_text().strip()}/stat")
        assert not stat.exists() or stat.read_text().split(") ")[1][0] == "Z", "the grandchild still runs"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_every_address_of_upstream_is_recognized():
    base = "https://github.com/OwlsNightCatch/ctipilot.git"
    for url in ("git@github.com:OwlsNightCatch/ctipilot.git", "ssh://git@github.com/OwlsNightCatch/ctipilot",
                "https://www.github.com/owlsnightcatch/ctipilot/", "http://x@127.0.0.1:81/git/OwlsNightCatch/ctipilot"):
        assert fs.same_repo(url, base), url
    for url in ("https://github.com/soc/ctipilot.git", "git@github.com:OwlsNightCatch/other.git", ""):
        assert not fs.same_repo(url, base), url


def test_the_readmes_of_the_content_folders_flow():
    """Checked on the real manifest: without a line of its own a README falls
    under its folder, which is the instance's, and no pull brings it."""
    man = fs.Manifest((ROOT / fs.MANIFEST).read_text(encoding="utf-8"))
    for folder in ("entries", "runs", "entities", "intel", "threat-model"):
        assert man.cls(f"{folder}/README.md") == "platform", folder
    for path in ("entries/2026-12-20/x.md", "runs/2026-12-20/r.md", "entities/registry.yaml"):
        assert man.cls(path) == "instance", path


def test_no_manifest_opens_the_intelligence():
    text = 'paths:\n' + "".join(f'  - path: "{x}"\n    class: "platform"\n' for x in (
        "entries/", "runs/", "state/", "threat-model/", "entities/", "intel/", "retros/", "docs/audits/"))
    man = fs.Manifest(text)
    for path in ("entries/2026-12-20/x.md", "runs/x/y.md", "state/cves_seen.json", "threat-model/events/e.md",
                 "entities/registry.yaml", "intel/2026-12-20/README.md", "retros/x/y.md", "docs/audits/a.md"):
        assert man.cls(path) == "instance", path
    assert man.cls("entries/README.md") == "platform"
    assert len([x for x in man.problems if "never flows" in x]) == 8, man.problems
    with Pair() as p:
        write(p.up, {fs.MANIFEST: (p.up / fs.MANIFEST).read_text(encoding="utf-8").replace(
            '- path: "entries/"\n    class: "instance"', '- path: "entries/"\n    class: "platform"'),
            "entries/2026-12-20/y.md": "theirs\n"}, "opened")
        rc, out = run(p.down, "pull", "--no-gate")
        assert rc == 2 and "never flows" in out and not (p.down / "entries").exists(), out


def test_half_solved_markers_are_found():
    with Pair() as p:
        for left in ("<<<<<<< this instance\n", ">>>>>>> upstream\n"):
            write(p.down, {"tools/a.py": "a = 1\n" + left})
            rc, out = run(p.down, "pull", "--continue", "--no-gate")
            assert rc == 1 and "markers left in tools/a.py" in out, out


def test_a_second_pull_never_moves_the_branch_of_the_first():
    with Pair() as p:
        upstream_release(p)
        assert run(p.down, "pull", "--no-gate")[0] == 0
        write(p.down, {}, "pull")
        first = git(p.down, "rev-parse", "HEAD")
        git(p.down, "checkout", "-q", "main")
        rc, out = run(p.down, "pull", "--no-gate")
        assert rc == 2 and "claude/upstream-" in out, out
        assert git(p.down, "rev-parse", git(p.down, "for-each-ref", "--format=%(refname)",
                                            "refs/heads/claude/").strip()) == first
        assert git(p.down, "rev-parse", "--abbrev-ref", "HEAD").strip() == "main"


def test_the_printed_way_out_of_a_pull_leaves_nothing_behind():
    with Pair() as p:
        write(p.down, {"tools/a.py": FILES["tools/a.py"].replace("a = 1", "a = 7")}, "ours")
        upstream_release(p)
        rc, out = run(p.down, "pull", "--no-gate")
        assert rc == 1 and "`git stash -u`" in out and (p.down / "tools/new.py").exists(), out
        git(p.down, "stash", "-u")
        assert not (p.down / "tools/new.py").exists() and not git(p.down, "status", "--porcelain")
        assert run(p.down, "pull", "--no-gate")[0] == 1, "the same pull can start again"


def test_a_composed_capabilities_line_never_conflicts_with_upstream():
    """docs/adr/0086: the composer writes the grant of an intel provider into the `capabilities:` line of an agent
    definition. Upstream changes the lines around it and the capabilities on it, and the pull takes both."""
    path = "agents/cti-research.md"
    assert path in fs.compose_prompts.AGENT_ROLES
    base = "---\nname: cti-research\ndescription: one\ncapabilities: read, shell\n---\n\nbody\n"
    ours = base.replace("capabilities: read, shell", "capabilities: read, shell, provider:example-intel")
    theirs = base.replace("description: one", "description: two").replace("read, shell", "read, shell, grep").replace("body", "other")
    res = fs.Result()
    got = fs.merge_one({}, path, base.encode(), ours.encode(), theirs.encode(), res)
    assert not res.conflicts and got.decode() == theirs.replace("read, shell, grep", "read, shell, grep, provider:example-intel"), (res.conflicts, got)
    assert fs.merge_one({}, path, base.encode(), ours.encode(), base.replace("body", "new body").encode(), res).decode() \
        == ours.replace("body", "new body") and not res.conflicts
    # the same three sides conflict where the line is nobody's to compose: this is what the rule saves an instance from
    fs.merge_one({}, "tools/instance/agent.md", base.encode(), ours.encode(), theirs.encode(), res)
    assert len(res.conflicts) == 1 and "tools/instance/agent.md" in res.conflicts[0], res.conflicts
    # a definition without a grant merges as it always did
    assert fs.merge_one({}, path, base.encode(), base.encode(), theirs.encode(), fs.Result()).decode() == theirs


def test_a_generated_file_is_taken_from_upstream_and_never_merged():
    """docs/adr/0090: CLAUDE.md, .claude/agents/, .opencode/agents/, the OpenCode sheet and opencode.jsonc are written
    by tools/harness_files.py. A pull takes upstream's copy, and its compose step writes the file again from the
    instance's own sources, so the instance's blocks and grants in the old copy never make a conflict."""
    block = "<!-- ORG-PROFILE:BEGIN research-org -->\n{}\n<!-- ORG-PROFILE:END research-org -->\n"
    base = "---\nname: cti-research\ndescription: one\ntools: Read, Bash\nmodel: sonnet\n---\n\nbody\n" + block.format("upstream") + "sheet one\n"
    ours = base.replace("tools: Read, Bash", "tools: Read, Bash, mcp__example-intel__*").replace("upstream", "ours")
    theirs = base.replace("Read, Bash", "Read, Bash, Grep").replace("body", "new body").replace("sheet one", "sheet two")
    for path in (".claude/agents/cti-research.md", ".opencode/agents/cti-research.md", "CLAUDE.md", ".opencode/instructions/harness.md"):
        res = fs.Result()
        got = fs.merge_one({}, path, base.encode(), ours.encode(), theirs.encode(), res)
        assert got.decode() == theirs.replace("upstream", "ours") and not res.conflicts and not res.notes, (path, res.conflicts, res.notes)
        # a change made here by hand is said: it belongs in the source, and the pull writes the file again
        mine = ours.replace("body", "my own rule")
        got = fs.merge_one({}, path, base.encode(), mine.encode(), theirs.encode(), res)
        assert got.decode() == theirs.replace("upstream", "ours") and not res.conflicts, (path, res.conflicts)
        assert len(res.notes) == 1 and path in res.notes[0] and "by hand" in res.notes[0] and "AGENTS.md" in res.notes[0], res.notes
        assert fs.merge_one({}, path, base.encode(), ours.encode(), None, fs.Result()) is None, "upstream removed it"
    assert fs.merge_one({}, "opencode.jsonc", b'{"a": 1}\n', b'{"a": 2}\n', b'{"a": 3}\n', fs.Result()) == b'{"a": 3}\n'
    # the same sides conflict in a file nobody generates
    res = fs.Result()
    fs.merge_one({}, "docs/x.md", base.encode(), ours.replace("body", "my own rule").encode(), theirs.encode(), res)
    assert res.conflicts, "a hand-written file is merged, and both sides changed one line"


def test_the_memory_index_merges_by_the_file_a_line_links():
    base = "# M\n\n- [A](a.md): a\n- [Order](operator-directive-1.md): o\n- [B](b.md): b\n- [C](c.md): c\n"
    ours = "# M\n\n- [A](a.md): a\n- [B](b.md): b\n- [C](c.md): c, ours\n- [Own](own.md): x\n"
    theirs = ("# M\n\n- [A](a.md): a, better\n- [New](new.md): n\n- [Order](operator-directive-1.md): o, new\n"
              "- [C](c.md): c, theirs\n")
    assert fs.merge_index(base, ours, theirs) == (
        "# M\n\n- [A](a.md): a, better\n- [New](new.md): n\n- [C](c.md): c, ours\n- [Own](own.md): x\n")
    real = (ROOT / fs.MEMORY_INDEX).read_text(encoding="utf-8")
    assert fs.merge_index(real, real, real) == real


def test_a_folder_becomes_a_file_and_back():
    with Pair() as p:
        write(p.up, {"tools/pack/x.py": "x\n", "tools/one": "1\n"}, "folder")
        assert run(p.down, "pull", "--no-gate")[0] == 0
        write(p.down, {}, "pull")
        write(p.up, {"tools/pack/x.py": None, "tools/one": None})
        (p.up / "tools/pack").rmdir()
        write(p.up, {"tools/pack": "a file\n", "tools/one/y.py": "y\n"}, "swapped")
        rc, out = run(p.down, "pull", "--no-gate")
        assert rc == 0 and p.read("tools/pack") == "a file\n" and p.read("tools/one/y.py") == "y\n", out
        write(p.down, {}, "pull")
        write(p.up, {"tools/one/y.py": None})
        (p.up / "tools/one").rmdir()
        write(p.up, {"tools/one": "1\n"}, "back")
        write(p.down, {"tools/one/ours.py": "ours\n"}, "ours")
        rc, out = run(p.down, "pull", "--no-gate")
        assert rc == 1 and "tools/one: " in out and p.read("tools/one/ours.py") == "ours\n", out


def test_the_filled_profile_of_the_suites_is_valid():
    path = ROOT / "tools/fixtures/filled-profile.yaml"
    prof = fs.compose_prompts.load_profile(path)
    surface = prof["attack_surface"]
    assert all(len(surface[k]) >= 2 for k in ("components", "suppliers", "services")), surface
    assert len(prof["scope_exclusions"]) == 2
    assert prof["deployment"]["main_branch"] == "trunk" and prof["deployment"]["confirm"] == "main"
    assert prof["organization"]["press"]["country"] not in ("", "CH")
    if not suite_profile.only_upstream("the shipped keys in test_the_filled_profile_of_the_suites_is_valid",
                                       "its profile may keep a retired key"):
        return
    shipped = fs.yaml_keys((ROOT / "config/org-profile.yaml").read_text(encoding="utf-8").splitlines())
    missing = set(shipped) - set(fs.yaml_keys(path.read_text(encoding="utf-8").splitlines()))
    assert not missing, f"a new profile key needs a made-up value in the fixture: {missing}"


def test_a_removed_config_key_stays_removed_and_a_retired_one_is_named():
    base = 'a: "1"\nb:\n  c: "2"\n  d: "3"\nz: []\n'
    ours = 'a: "mine"\nb:\n  d: "3"\nz:\n  - "q"\n'
    theirs = 'a: "other"\nb:\n  c: "2"\n  n: |\n    their\n    text\nz: []\ny: 5\n'
    text, notes = fs.merge_config(base, ours, theirs)
    assert text == 'a: "mine"\nb:\n  n: ""\n  d: "3"\nz:\n  - "q"\ny: 5\n', text
    assert [n for n in notes if "retired `b.d`" in n] and len(notes) == 3, notes
    assert [n for n in notes if "`y`" in n and "y: 5" in n] and [n for n in notes if "`b.n`, empty" in n], notes


def test_the_real_configs_survive_a_merge_with_themselves():
    for rel in ("config/org-profile.yaml", "config/branding.yaml"):
        text = (ROOT / rel).read_text(encoding="utf-8")
        assert fs.merge_config(text, text, text) == (text, []), rel
        filled, notes = fs.merge_config("", 'profile_version: 1\n', text)
        assert notes and "Swiss" not in "".join(
            ln for ln in filled.splitlines() if not ln.lstrip().startswith("#")), rel
        fs.compose_prompts.parse_yaml_subset(filled)


def test_both_sides_changing_one_source_field_is_said():
    base = json.dumps(SOURCES)
    ours, theirs = json.loads(base), json.loads(base)
    ours["sources"][0]["tier"], theirs["sources"][0]["tier"] = "essential", "low"
    text, notes = fs.merge_catalogue(base, json.dumps(ours), json.dumps(theirs))
    assert json.loads(text)["sources"][0]["tier"] == "essential"
    assert notes == ['a.tier: both changed it, kept yours "essential", upstream has "low"'], notes


def test_an_empty_store_builds_and_passes():
    tmp = Path(tempfile.mkdtemp(prefix="fork-empty-"))
    try:
        man = fs.load_manifest(ROOT, None)
        root = tmp / "copy"
        for rel in fs.tracked(ROOT):
            rule = man.rule(rel)
            if rule and (rule["class"] != "instance" or rel.endswith("/.gitkeep") or fs.emptied(rel) or rel == "README.md"
                    or rel.startswith("site/branding/")) \
                    and rel != fs.INSTANCE and (ROOT / rel).is_file():
                (root / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / rel, root / rel)
        git(root, "init", "-q", "-b", "main")
        git(root, "config", "uploadpack.allowFilter", "true")
        write(root, {}, "platform")
        rc, out = run(root, "init", "--apply", "--upstream", root.as_uri())
        assert rc == 0, out
        write(root, {}, "instance")
        assert run(root, "check")[0] == 0
        env = {**ENV, "JINA_API_KEYS": ""}
        gate = ["tools/check_run.py", "--all", "--no-build-tests", "--no-link-check"]

        def passes(state: str, *cmd: str) -> None:
            p = subprocess.run([sys.executable, *cmd], cwd=root, env=env, capture_output=True, text=True)
            assert p.returncode == 0, f"{state}: {cmd[0]} exit {p.returncode}\n" + (p.stdout + p.stderr)[-3000:]
            assert "SELF-CHECK WARNINGS" not in p.stderr, p.stderr[-2000:]
        passes("as init leaves it", *gate)
        shutil.copy2(ROOT / "tools/fixtures/filled-profile.yaml", root / "config/org-profile.yaml")
        passes("filled profile", "tools/compose_prompts.py", "--write", "--quiet")
        passes("filled profile", *gate)
        passes("filled profile", "site/build.py")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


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

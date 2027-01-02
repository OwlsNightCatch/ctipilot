#!/usr/bin/env python3
"""Offline self-test for `tools/fork_sync.py`.

    python3 tools/test_fork_sync.py

Pins what a copy becomes when it turns into an instance: `init` removes
upstream's intelligence and nothing of the copy's own, `init --adopt` keeps
every file, and no manifest can open a content folder.
`test_this_repository_is_classified` runs `check` on the real tree, so a new
top-level path cannot ship without a line in config/fork-manifest.yaml.
`test_an_empty_store_builds_and_passes` empties a copy of the real platform and
runs the store gate over it, then fills the profile and runs the gate and the
site build. It leaves out the link check and the test suites (they run on their
own here, over filled values in tools/test_filled_profile.py).
How an instance reads upstream afterwards is tested in
tools/test_upstream_review.py, which uses the repositories made here.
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
import upstream_review as ur  # noqa: E402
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
LESSONS = ("---\nname: lessons\ndescription: When it matters\ntype: feedback\narea: pipeline\n---\n\n"
           "# Lessons\n\n## Rules\n\n")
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
    "memory/MEMORY.md": "# Memory\n\n- [Orders](operator/order-1.md): x\n- [Lessons](lessons.md): y\n",
    "memory/operator/order-1.md": "do\n",
    "memory/lessons.md": LESSONS + "- one\n",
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
            "memory/verification-lessons.md": "shared", "memory/operator/an-order.md": "instance", "memory/MEMORY.md": "shared",
            ".claude/rules/instance-soc.md": "instance", ".github/workflows/deploy-site.yml": "shared",
            ".github/workflows/instance-deploy.yml": "instance", "brand-new/x": None, "toolsx": None}
    assert {p: man.cls(p) for p in want} == want
    own = fs.Manifest(text, ["prompts/verification.md", "brand-new/"])
    assert own.cls("prompts/verification.md") == "instance" == own.cls("brand-new/x")
    bad = fs.Manifest('paths:\n  - path: "a"\n    class: "shared"\n  - path: "a"\n    class: "odd"\n')
    assert len(bad.problems) == 4, bad.problems
    old = fs.Manifest('paths:\n  - path: "a"\n    class: "shared"\n    merge: "config"\n    why: "x"\n')
    assert len(old.problems) == 2 and "nothing merges" in old.problems[0], old.problems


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
                     "memory/operator/order-1.md"):
            assert not (p.down / gone).exists(), gone
        for kept in ("tools/a.py", "threat-model/events/.gitkeep", "threat-model/README.md", "memory/lessons.md"):
            assert (p.down / kept).exists(), kept
        assert json.loads(p.read("state/cves_seen.json")) == {"schema_version": 1, "last_updated": None, "cves": []}
        assert "2026-12-01" not in p.read("state/coverage_backlog.md") and "|---|" in p.read("state/coverage_backlog.md")
        assert p.read("entities/registry.yaml") == "schema: 1\nentities:\n"
        assert "operator/" not in p.read(fs.MEMORY_INDEX) and "- [Lessons](lessons.md): When it matters" in p.read(fs.MEMORY_INDEX)
        a = json.loads(p.read("sources/sources.json"))["sources"][0]
        assert (a["last_successful_fetch"], a["consecutive_failures"]) == (None, 0)
        brand = p.read("config/branding.yaml")
        assert 'provider: "none"' in brand and 'github_repo: "soc/cti"' in brand and 'id_namespace: ""' not in brand
        assert 'demo_note: ""' in brand and "demo setup" not in brand, "a new instance calls itself a demo"
        assert 'intro: ""' in brand and "upstream" not in brand, "a new instance opens with upstream's sentence"
        assert 'site_url: ""' in p.read("config/org-profile.yaml") and "# the name" in p.read("config/org-profile.yaml")
        assert "Upstream" not in p.read("README.md").splitlines()[0]
        inst = fs.read_instance(p.down)
        assert inst["start_commit"] == git(p.up, "rev-parse", "HEAD").strip() and "synced_commit" not in inst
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
        assert rc == 0 and fs.read_instance(p.down)["start_commit"] == want, out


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
        "memory/lessons.md": LESSONS + "- one\n- upstream lesson\n",
        "memory/MEMORY.md": FILES["memory/MEMORY.md"] + "- [New orders](operator/order-2.md): z\n",
        "memory/operator/order-2.md": "more\n",
        ".github/workflows/deploy.yml": "deploy: 2\n",
        "entries/2026-12-20/upstream-only.md": "SECRET-UPSTREAM-FINDING\n",
        "state/cves_seen.json": '{"cves": [{"id": "CVE-2"}]}\n',
        "README.md": "# Upstream, new\n",
    }, "second")


def test_init_refuses_to_delete_what_upstream_does_not_have():
    mine = {"entries/2026-12-05/ours.md": "our finding\n", "threat-model/events/ours.md": "our event\n",
            "entries/2026-12-01/x.md": "upstream finding, with our update\n"}
    with Pair(init=False) as p:
        write(p.down, mine, "ours")
        for args in ((), ("--apply",), ("--apply", "--base", git(p.up, "rev-parse", "HEAD").strip())):
            rc, out = run(p.down, "init", "--upstream", p.url, *args)
            assert rc == 2 and all(m in out for m in mine) and "--adopt" in out, out
            assert not git(p.down, "status", "--porcelain"), "nothing written"


def test_adopt_keeps_everything_and_records_where_the_fork_stands():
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
        assert fs.read_instance(p.down)["start_commit"] == git(p.up, "rev-parse", "HEAD").strip()
        write(p.down, {}, "adopt")
        assert run(p.down, "check")[0] == 0
        assert p.read("entries/2026-12-05/ours.md") == "our finding\n" and "Our Bank" in p.read("config/org-profile.yaml")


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
        assert rc == 0 and fs.read_instance(p.down)["start_commit"] == base, out
        assert p.read("entries/2026-12-05/ours.md") == "our finding\n" and not (p.down / "entries/2026-12-09").exists()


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
        side = ur.Upstream(p.down, p.url, "main")
        blob = side.tree(side.fetch())["tools/a.py"]
        if side.git("cat-file", "blob", blob[1], ok=False).returncode == 0:
            print("  skip: this git ignores GIT_NO_LAZY_FETCH")
            return
        assert side.blob("tools/a.py", blob[1]) == FILES["tools/a.py"].encode(), "contents come by an explicit request"
        up, saved = shallow_copy(p), (ur.local_shallow, fs.FETCH_MAX)
        ur.local_shallow, fs.FETCH_MAX = (lambda *a: False), 10
        try:
            rc, out = run(p.down, "init", "--upstream", up.as_uri())
        finally:
            ur.local_shallow, fs.FETCH_MAX = saved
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


def test_the_readmes_of_the_content_folders_are_platform():
    """Checked on the real manifest: without a line of its own a README falls
    under its folder, which is the instance's, and no review shows it."""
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
    assert len([x for x in man.problems if "upstream's own content" in x]) == 8, man.problems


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


def test_the_keys_of_the_real_configs_are_read_and_one_value_is_set():
    for rel, key in (("config/org-profile.yaml", ("deployment", "site_url")), ("config/branding.yaml", ("site", "url"))):
        text = (ROOT / rel).read_text(encoding="utf-8")
        keys = fs.yaml_keys(text.splitlines())
        assert key in keys and keys[key[:1]][2] == "map", rel
        changed = fs.set_value(text, key, "https://cti.example.org/")
        assert fs.compose_prompts.parse_yaml_subset(changed)[key[0]][key[1]] == "https://cti.example.org/", rel
        assert len(changed.splitlines()) == len(text.splitlines()), "only that one line moves"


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

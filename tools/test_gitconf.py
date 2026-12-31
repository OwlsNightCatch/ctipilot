#!/usr/bin/env python3
"""Offline self-test for `tools/gitconf.py`.

    python3 tools/test_gitconf.py

The settings are resolved from made-up `deployment` blocks and made-up
environments, never from this repository's profile or this machine's
variables. The credential cases ask git itself (`git credential fill`) in a
throwaway repository, so they prove what git does with the options and need no
network. A made-up token stands in for a real one, and every case that prints
or writes looks for it.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE))
for _name in [k for k in os.environ if k.startswith("CTIPILOT_")]:
    del os.environ[_name]  # a runner's own settings never reach these cases
import compose_prompts as cp  # noqa: E402
import gitconf as gc  # noqa: E402

TOKEN = "tok-3f9a1c77d2e84b06a5c1"  # made up
NONE = dict.fromkeys(("main_branch", *cp.GIT_KEYS), "")


def resolve(dep: dict | None = None, **env: str) -> gc.Settings:
    return gc.resolve(Path("/nonexistent"), {**NONE, **(dep or {})}, env)


class Env:
    """The variables of one case, taken back afterwards."""

    def __init__(self, **values: str):
        self.values = values

    def __enter__(self):
        self.saved = dict(os.environ)
        os.environ.update(self.values)

    def __exit__(self, *exc):
        os.environ.clear()
        os.environ.update(self.saved)


def repo(*remotes: tuple[str, str]) -> Path:
    root = Path(tempfile.mkdtemp(prefix="gitconf-test-"))
    subprocess.run(["git", "init", "-q", "-b", "main", str(root)], check=True)
    for name, url in remotes:
        subprocess.run(["git", "remote", "add", name, url], cwd=root, check=True)
    return root


def test_with_nothing_set_everything_is_as_it_always_was():
    s = resolve()
    assert (s.pull_remote, s.push_remote, s.main_branch, s.branch_prefix, s.publish) == ("origin", "origin", "main", "claude/", "branch")
    assert (s.commit_name, s.commit_email, s.split) == ("", "", False)
    assert s.ref() == s.ref(push=True) == "refs/remotes/origin/main" and s.name() == "origin/main"
    assert s.fetch_args() == ["origin", "+refs/heads/main:refs/remotes/origin/main"]
    assert s.ref("claude/x", push=True) == "refs/remotes/origin/claude/x"
    assert set(s.sources.values()) == {"default"}, s.sources
    assert s.is_fire_branch("claude/a-b") and not s.is_fire_branch("claude/") and not s.is_fire_branch("main")


def test_the_environment_wins_over_the_profile_and_the_source_is_named():
    dep = {"pull_remote": "mirror", "push_remote": "forge", "main_branch": "trunk", "branch_prefix": "fire/",
           "commit_name": "CTI Runner", "commit_email": "cti@example.org", "publish": "merge"}
    s = resolve(dep)
    assert (s.pull_remote, s.push_remote, s.main_branch, s.branch_prefix, s.publish) == ("mirror", "forge", "trunk", "fire/", "merge")
    assert s.split and s.name() == "mirror/trunk" and s.name(push=True) == "forge/trunk"
    assert set(s.sources.values()) == {"profile"}, s.sources
    assert s.is_fire_branch("fire/x") and not s.is_fire_branch("claude/x")
    s = resolve(dep, CTIPILOT_PUSH_REMOTE="other", CTIPILOT_MAIN_BRANCH="release", CTIPILOT_PUBLISH="branch",
                CTIPILOT_BRANCH_PREFIX="run/", CTIPILOT_COMMIT_NAME="Job 7")
    assert (s.pull_remote, s.push_remote, s.main_branch, s.branch_prefix, s.publish, s.commit_name, s.commit_email) == (
        "mirror", "other", "release", "run/", "branch", "Job 7", "cti@example.org")
    assert s.sources["push_remote"] == "environment" and s.sources["pull_remote"] == "profile"
    # the push remote follows the pull remote only while nothing names it
    assert resolve({"pull_remote": "mirror"}).push_remote == "mirror"
    assert [row[0] for row in gc.rows(s)] == [k for k, _, _ in gc.KEYS] and all(TOKEN not in str(row) for row in gc.rows(s))


def test_no_variable_of_a_host_is_read():
    """R20: a pipeline maps its variables to ours. One of GitHub or GitLab changes nothing."""
    s = resolve(None, GITHUB_REF_NAME="trunk", GITHUB_BASE_REF="trunk", CI_DEFAULT_BRANCH="trunk", CI_COMMIT_BRANCH="x",
                GITHUB_ACTIONS="true", CI="true", GITHUB_TOKEN=TOKEN, CI_JOB_TOKEN=TOKEN)
    assert s == resolve() and set(s.sources.values()) == {"default"}
    for tool in ("gitconf.py", "ci.py"):
        text = (_HERE / tool).read_text(encoding="utf-8")
        assert "GITHUB_" not in text and "CI_" not in text.replace("CTIPILOT_", ""), tool
    assert all(var.startswith("CTIPILOT_") for var in gc.ENV_VARS)


def test_what_cannot_be_used_is_refused_and_a_secret_is_never_repeated():
    secret = f"https://bot:{TOKEN}@git.example.org/cti.git"
    for dep, env, word in (
            ({"main_branch": "fire/x", "branch_prefix": "fire/"}, {}, "deployment.main_branch"),
            ({}, {"CTIPILOT_MAIN_BRANCH": "claude/x"}, "CTIPILOT_MAIN_BRANCH"),
            ({}, {"CTIPILOT_BRANCH_PREFIX": "fire"}, "CTIPILOT_BRANCH_PREFIX"),
            ({}, {"CTIPILOT_PUBLISH": "main"}, "CTIPILOT_PUBLISH"),
            ({"push_remote": secret}, {}, "CTIPILOT_GIT_TOKEN"),
            ({}, {"CTIPILOT_PULL_REMOTE": secret}, "CTIPILOT_GIT_TOKEN"),
            ({}, {"CTIPILOT_PUSH_REMOTE": f"https://{TOKEN}@git.example.org/cti.git"}, "CTIPILOT_GIT_TOKEN"),
            ({}, {"CTIPILOT_PUSH_REMOTE": "--upload-pack=touch x"}, "CTIPILOT_PUSH_REMOTE"),
            ({}, {"CTIPILOT_COMMIT_EMAIL": "nobody"}, "CTIPILOT_COMMIT_EMAIL")):
        try:
            resolve(dep, **env)
        except gc.GitConfError as exc:
            assert word in str(exc) and TOKEN not in str(exc), (dep, env, str(exc))
        else:
            raise AssertionError(f"accepted: {dep} {sorted(env)}")
    # a user in an ssh address is no secret, and a path is an address too
    s = resolve({"pull_remote": "ssh://git@git.example.org/cti.git", "push_remote": "git@git.example.org:soc/cti.git"})
    assert s.split and gc.is_address(s.pull_remote) and gc.is_address("/srv/git/cti.git") and not gc.is_address("origin")


def test_an_address_gets_remote_tracking_refs_of_its_own():
    s = resolve({"pull_remote": "https://mirror.example.org/cti.git", "push_remote": "https://git.example.org/cti.git"})
    assert s.name() == "ctipilot-pull/main" and s.name(push=True) == "ctipilot-push/main"
    assert s.fetch_args(push=True) == ["https://git.example.org/cti.git", "+refs/heads/main:refs/remotes/ctipilot-push/main"]
    one = resolve({"pull_remote": "https://git.example.org/cti.git"})
    assert not one.split and one.ref() == one.ref(push=True) == "refs/remotes/ctipilot-pull/main"
    mixed = resolve({"push_remote": "https://git.example.org/cti.git"})
    assert mixed.name() == "origin/main" and mixed.name(push=True) == "ctipilot-push/main"


def test_the_token_and_what_stands_before_the_at_never_leave_in_text():
    with Env(CTIPILOT_GIT_TOKEN=TOKEN):
        said = gc.mask(f"fatal: unable to access 'https://bot:{TOKEN}@git.example.org/cti.git/': x {TOKEN} "
                       "https://oauth2:abc@h.example/x https://justatoken@h.example/x ssh://git@h.example/x git@h.example:x")
    assert TOKEN not in said and "abc" not in said and "justatoken" not in said, said
    assert "https://***@git.example.org/cti.git/" in said and "ssh://git@h.example/x" in said and "git@h.example:x" in said, said
    assert gc.mask("ssh://deploy:hunter2secret@h.example/x") == "ssh://***@h.example/x"
    assert gc.mask("nothing to hide") == "nothing to hide"


def test_without_a_token_git_is_called_as_before():
    root = repo(("origin", "https://git.example.org/cti.git"))
    try:
        assert gc.auth_args(root) == [] and gc.auth_env() is None
    finally:
        shutil.rmtree(root, ignore_errors=True)


def test_the_token_reaches_git_by_name_for_the_configured_hosts_only():
    """`git credential fill` is what git runs before an http(s) request."""
    root = repo(("origin", "https://git.example.org:8443/soc/cti.git"), ("keys", "git@git.example.org:soc/cti.git"))
    before = (root / ".git" / "config").read_text(encoding="utf-8")

    def fill(host: str, s: gc.Settings) -> subprocess.CompletedProcess:
        return subprocess.run(["git", *gc.auth_args(root, s), "credential", "fill"], cwd=root, env=gc.auth_env(),
                              input=f"protocol=https\nhost={host}\n\n", capture_output=True, text=True, timeout=30)
    try:
        with Env(CTIPILOT_GIT_TOKEN=TOKEN):
            s = resolve({"push_remote": "https://push.example.org/cti.git"})
            args = gc.auth_args(root, s)
            assert args and TOKEN not in " ".join(args) and "CTIPILOT_GIT_TOKEN" in " ".join(args), args
            assert [a for a in args if a.endswith(".helper=")] == [
                "credential.https://git.example.org:8443.helper=", "credential.https://push.example.org.helper="], args
            for host in ("git.example.org:8443", "push.example.org"):
                got = fill(host, s)
                assert got.returncode == 0 and f"password={TOKEN}" in got.stdout and "username=x-access-token" in got.stdout, (
                    host, got.stdout.replace(TOKEN, "***"), got.stderr)
            other = fill("elsewhere.example.org", s)  # no helper answers, and git may not ask at a terminal
            assert TOKEN not in other.stdout and other.returncode != 0, other.stdout.replace(TOKEN, "***")
            with Env(CTIPILOT_GIT_USER="gitlab-ci-token"):
                assert "username=gitlab-ci-token" in fill("push.example.org", s).stdout
            # a remote reached with a key gets no helper
            assert gc.auth_args(root, resolve({"pull_remote": "keys"})) == []
            # a command through the runner: the answer carries no token, whatever git says
            p = gc.git(root, "config", "--get", "remote.origin.url", s=s)
            assert p.returncode == 0 and TOKEN not in p.stdout + p.stderr
        assert (root / ".git" / "config").read_text(encoding="utf-8") == before, "nothing is written to .git/config"
        assert not any(TOKEN.encode() in f.read_bytes() for f in (root / ".git").rglob("*") if f.is_file())
    finally:
        shutil.rmtree(root, ignore_errors=True)


def test_the_key_scan_of_a_push_knows_the_token():
    """R17: `publish_run.py push` compares what it would publish with the value of this variable too."""
    import publish_run as pr  # noqa: PLC0415
    assert pr.KEY_VAR_RE.search(gc.TOKEN_VAR)
    with Env(CTIPILOT_GIT_TOKEN=TOKEN):
        assert pr._key_values().get(TOKEN) == gc.TOKEN_VAR and pr.mask_keys(f"x {TOKEN}") == "x ***"


def test_the_commit_identity_is_set_only_when_it_is_configured():
    names = [f"GIT_{who}_{what}" for who in ("AUTHOR", "COMMITTER") for what in ("NAME", "EMAIL")]
    with Env(GIT_AUTHOR_NAME="kept", GIT_COMMITTER_NAME="kept"):
        for name in ("GIT_AUTHOR_EMAIL", "GIT_COMMITTER_EMAIL"):
            os.environ.pop(name, None)
        gc.apply_identity(resolve())
        assert [os.environ.get(n) for n in names] == ["kept", None, "kept", None]
        gc.apply_identity(resolve({"commit_name": "CTI Runner"}, CTIPILOT_COMMIT_EMAIL="cti@example.org"))
        assert [os.environ.get(n) for n in names] == ["CTI Runner", "cti@example.org"] * 2


def test_a_command_that_hangs_ends_in_an_exit_code():
    root = repo(("origin", "ext::sleep 30"))
    try:
        p = gc.git(root, "-c", "protocol.ext.allow=always", "fetch", "--quiet", "origin", "main", limit=1)
        assert p.returncode == 124 and "did not end within 1 s" in p.stderr, (p.returncode, p.stderr)
    finally:
        shutil.rmtree(root, ignore_errors=True)


def test_this_repository_resolves():
    """Whatever the profile of this copy says, the tools can read it."""
    s = gc.resolve()
    assert s.pull_remote and s.push_remote and s.main_branch and s.publish in cp.PUBLISH_MODES
    assert not s.main_branch.startswith(s.branch_prefix)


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

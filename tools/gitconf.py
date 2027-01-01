#!/usr/bin/env python3
"""The git settings of this deployment, resolved in one place.

    python3 tools/gitconf.py            # the same table as `python3 tools/ci.py config`

Every tool that reads from a remote, pushes to one, names the main branch or
recognises a fire's branch asks here. Stable values stand in `deployment` of
config/org-profile.yaml. What a runner injects comes from the environment and
wins. Empty means the value this platform always had.

    deployment key   environment              empty means
    pull_remote      CTIPILOT_PULL_REMOTE     origin
    push_remote      CTIPILOT_PUSH_REMOTE     the pull remote
    main_branch      CTIPILOT_MAIN_BRANCH     main
    branch_prefix    CTIPILOT_BRANCH_PREFIX   claude/
    commit_name      CTIPILOT_COMMIT_NAME     what git is configured with
    commit_email     CTIPILOT_COMMIT_EMAIL    what git is configured with
    publish          CTIPILOT_PUBLISH         branch (`merge`: the launcher merges after the session)

A remote is the name of a configured remote or an address (a URL or a path).
A runner often has only an address and a token variable, so an address works
without `git remote add`: its remote-tracking refs stand under
`refs/remotes/ctipilot-pull/` and `refs/remotes/ctipilot-push/`. An http(s)
address with a user or a password in it is refused, because the token has its
own variable:

    CTIPILOT_GIT_TOKEN   the token for http(s) remotes. Environment only.
    CTIPILOT_GIT_USER    the user that goes with it (default `x-access-token`).

The token reaches git through a credential helper given on the command line.
The helper's text names the two variables and never holds their values, it
answers only for the hosts of the two configured remotes, and nothing is
written to `.git/config`. SSH keeps git's own `GIT_SSH_COMMAND`. No other
variable is read: a pipeline maps its own variables to these.

Why remote-tracking refs are always fetched with an explicit refspec: a
runner's clone may track one branch only, and there `git fetch origin main`
moves FETCH_HEAD and leaves `origin/main` where it was.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import compose_prompts  # noqa: E402

# (key of `deployment`, variable, what an empty value means)
KEYS = (("pull_remote", "CTIPILOT_PULL_REMOTE", "origin"),
        ("push_remote", "CTIPILOT_PUSH_REMOTE", ""),   # the pull remote
        ("main_branch", "CTIPILOT_MAIN_BRANCH", "main"),
        ("branch_prefix", "CTIPILOT_BRANCH_PREFIX", compose_prompts.BRANCH_PREFIX),
        ("commit_name", "CTIPILOT_COMMIT_NAME", ""),
        ("commit_email", "CTIPILOT_COMMIT_EMAIL", ""),
        ("publish", "CTIPILOT_PUBLISH", compose_prompts.PUBLISH_MODES[0]))
TOKEN_VAR, USER_VAR = "CTIPILOT_GIT_TOKEN", "CTIPILOT_GIT_USER"
# Every variable that changes what a git command of the tools does. A test
# suite takes them out of its environment, so a runner's values never reach
# the made-up repositories of a test.
ENV_VARS = tuple(var for _, var, _ in KEYS) + (TOKEN_VAR, USER_VAR)
# `get` answers, `store` and `erase` do nothing: the token is never kept.
HELPER = ('!f() { test "$1" = get || exit 0; echo "username=${%s:-x-access-token}"; echo "password=${%s}"; }; f'
          % (USER_VAR, TOKEN_VAR))
GIT_MAX = 120   # seconds for one git command, unless the caller knows better


class GitConfError(Exception):
    """A setting that cannot be used. The message names the key or the variable."""


@dataclass(frozen=True)
class Settings:
    """The effective settings. `sources` says where each came from."""
    pull_remote: str
    push_remote: str
    main_branch: str
    branch_prefix: str
    commit_name: str
    commit_email: str
    publish: str
    sources: dict = field(default_factory=dict, compare=False)

    @property
    def split(self) -> bool:
        """Reading and pushing go to two places."""
        return self.pull_remote != self.push_remote

    def remote(self, push: bool = False) -> str:
        return self.push_remote if push else self.pull_remote

    def tracking(self, push: bool = False) -> str:
        """The name the remote-tracking refs stand under: the remote's own
        name, or a fixed one for an address."""
        remote = self.remote(push)
        if not is_address(remote):
            return remote
        return "ctipilot-push" if push and self.split else "ctipilot-pull"

    def ref(self, branch: str | None = None, push: bool = False) -> str:
        """`refs/remotes/origin/main`: the remote-tracking ref of a branch, the main branch by default."""
        return f"refs/remotes/{self.tracking(push)}/{branch or self.main_branch}"

    def name(self, branch: str | None = None, push: bool = False) -> str:
        """`origin/main`: the same ref as a person and a git command write it."""
        return f"{self.tracking(push)}/{branch or self.main_branch}"

    def fetch_args(self, branch: str | None = None, push: bool = False) -> list[str]:
        """What follows `git fetch [options]` to bring one branch and its remote-tracking ref up to date."""
        branch = branch or self.main_branch
        return [self.remote(push), f"+refs/heads/{branch}:{self.ref(branch, push)}"]

    def is_fire_branch(self, branch: str) -> bool:
        """A branch under the configured prefix: the only kind a merge takes."""
        return branch.startswith(self.branch_prefix) and len(branch) > len(self.branch_prefix)


def is_address(remote: str) -> bool:
    """A URL or a path, where a name would be a configured remote."""
    return not compose_prompts.REMOTE_NAME_RE.match(remote)


def resolve(root: Path = ROOT, deployment: dict | None = None, env: dict | None = None) -> Settings:
    """The settings in force for the repository at `root`. `deployment` is the
    profile's block when the caller has read it already. A profile that cannot
    be read gives the defaults, as for every publishing tool. A value of the
    environment that cannot be used is an error: nobody would notice a runner's
    typo otherwise."""
    env = os.environ if env is None else env
    dep = compose_prompts.deployment(Path(root) / "config" / "org-profile.yaml") if deployment is None else deployment
    raw, src = {}, {}
    for key, var, default in KEYS:
        mine, theirs = str(env.get(var) or "").strip(), str(dep.get(key) or "").strip()
        raw[key] = mine or theirs
        src[key] = "environment" if mine else "profile" if theirs and theirs != default else "default"
    try:
        got = compose_prompts.validate_git(raw)
    except compose_prompts.ProfileError as exc:
        set_here = [var for key, var, _ in KEYS if src[key] == "environment"]
        raise GitConfError(str(exc) + (f" (the environment sets {', '.join(set_here)}, and each wins over "
                                       "config/org-profile.yaml)" if set_here else "")) from None
    for key, _, default in KEYS:
        got[key] = got[key] or default
    got["push_remote"] = got["push_remote"] or got["pull_remote"]
    return Settings(**got, sources=src)


def rows(s: Settings) -> list[tuple[str, str, str, str]]:
    """(key, variable, value, source) for `ci.py config`. No secret is among them."""
    return [(key, var, getattr(s, key), s.sources.get(key, "default")) for key, var, _ in KEYS]


# --------------------------------------------------------------------------- what is printed

_USERINFO_RE = re.compile(r"(?i)\b([a-z][a-z0-9+.-]*://)([^/\s@]+)@")


def mask(text: str) -> str:
    """`text` without the token and without what stands before the `@` of an
    http(s) address or of any address with a password. A runner's own remote
    often carries its token there, and git repeats the address in its errors."""
    token = os.environ.get(TOKEN_VAR) or ""
    if token:
        text = text.replace(token, "***")

    def hide(m: re.Match) -> str:
        secret = m.group(1).lower().startswith("http") or ":" in m.group(2)
        return f"{m.group(1)}***@" if secret else m.group(0)
    return _USERINFO_RE.sub(hide, text)


def remote_address(root: Path, remote: str, push: bool = False) -> str:
    """Where a remote points, as git has it. Empty for a name that is no remote."""
    if is_address(remote):
        return remote
    p = subprocess.run(["git", "remote", "get-url", *(["--push"] if push else []), remote], cwd=root,
                       capture_output=True, text=True)
    return p.stdout.strip() if p.returncode == 0 else ""


# --------------------------------------------------------------------------- credentials and identity

def auth_args(root: Path, s: Settings | None = None) -> list[str]:
    """The options that hand the token to git, for the hosts of the two
    remotes only. Empty without a token: git then behaves as it is configured."""
    if not os.environ.get(TOKEN_VAR):
        return []
    s = s or resolve(root)
    hosts: list[str] = []
    for push in (False, True):
        url = urlsplit(remote_address(root, s.remote(push), push))
        if url.scheme in ("http", "https") and url.hostname:
            host = f"{url.scheme}://{url.hostname}" + (f":{url.port}" if url.port else "")
            hosts += [host] if host not in hosts else []
    # The empty value drops the helpers of the machine, so no keychain is asked or written.
    return [x for host in hosts for x in ("-c", f"credential.{host}.helper=", "-c", f"credential.{host}.helper={HELPER}")]


def auth_env() -> dict | None:
    """The environment of a git command that carries the token: git never
    asks at a terminal, it fails. None without a token (nothing changes)."""
    if not os.environ.get(TOKEN_VAR):
        return None
    return {**os.environ, "GIT_TERMINAL_PROMPT": "0"}


def apply_identity(s: Settings) -> None:
    """Make the configured name and mail address the author and committer of
    every commit this process and its children make. Only what is configured
    is set, so without a setting git decides as before."""
    for value, what in ((s.commit_name, "NAME"), (s.commit_email, "EMAIL")):
        if value:
            os.environ[f"GIT_AUTHOR_{what}"] = os.environ[f"GIT_COMMITTER_{what}"] = value


def git(root: Path, *args: str, s: Settings | None = None, limit: float = GIT_MAX,
        data: str | None = None) -> subprocess.CompletedProcess:
    """One git command with the credential settings, bounded in time. An
    expired limit is exit code 124, never an exception and never a hang. What
    comes back is text, already without the token."""
    from fork_sync import ForkError, run_git  # noqa: PLC0415 (its process group ends with git)
    try:
        p = run_git(root, (*auth_args(root, s), *args), data.encode() if data is not None else None, auth_env(),
                    max(1, int(limit)))
    except ForkError as exc:
        return subprocess.CompletedProcess(args, 124, "", mask(str(exc)))
    return subprocess.CompletedProcess(args, p.returncode, mask(p.stdout.decode("utf-8", "replace")),
                                       mask(p.stderr.decode("utf-8", "replace")))


def main(argv: list[str] | None = None) -> int:
    import ci  # noqa: PLC0415
    return ci.main(["config", *(sys.argv[1:] if argv is None else argv)])


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""One command for each step of a pipeline, the same on every host.

    python3 tools/ci.py config [--ref [--push] | --get KEY]   the git settings in force, and where each came from
    python3 tools/ci.py sync [--fetch-only]                   bring the newest main branch into this checkout
    python3 tools/ci.py prepare [--branch NAME [--keep]] [--full]
                                                              make a runner's checkout fit for a fire
    python3 tools/ci.py merge <branch> [--sha SHA] [--local] [--gate]
                                                              bring one fire branch to the main branch
    python3 tools/ci.py cve-watch                             read the CVE sources, commit and push what changed
    python3 tools/ci.py fire-watch [--max-age-hours N] [--no-fetch]
                                                              fail when the newest intel fire is too old
    python3 tools/ci.py site [--out DIR]                      build the site into a directory
    python3 tools/ci.py git -- <git arguments>                one git command with the token of this deployment

A workflow file of a host only maps that host's variables to ours and calls
one of these. The tool reads `CTIPILOT_*` names and nothing of a host, so
the same call works in a GitHub workflow, a GitLab job, a cron line and the
launcher. The remotes, the main branch, the prefix of fire branches and the
commit identity come from tools/gitconf.py (`deployment` of
config/org-profile.yaml, the environment wins). A token comes from
`CTIPILOT_GIT_TOKEN` only and is never written or printed.

What each step needs (so the jobs can run with different rights):

    config      nothing
    sync        read the pull remote
    prepare     read the pull remote (and the push remote where it is another)
    merge       read the push remote, push the main branch, delete fire branches
    cve-watch   read the push remote, push the main branch, the network of the CVE sources
    fire-watch  read the pull remote
    site        nothing of git
    git         what the git command itself needs

Result for a pipeline. Every step prints plain lines, and errors go to
stderr. A step that can change the main branch (`merge`, `cve-watch`) ends
its stdout with `main_changed=true` or `main_changed=false`, so the pipeline
decides what runs next (the site build, as a rule). Every step ends with its
`key=value` lines, and the same lines are appended to the file that
`CTIPILOT_OUTPUT` names.

    merge       branch= merged=fast-forward|already-merged|merge-commit|state-merge main_sha= runs=
                branch_deleted=true|false main_changed=true|false
    cve-watch   pushed=true|false attempts= main_sha= main_changed=true|false
    sync        sync=merged|state-merge|up-to-date|fetched
    prepare     shallow=true|false main_ref= head= branch=
    fire-watch  newest= age_hours= max_age_hours= fire_ok=true|false
    site        site_out=

Exit codes, the same for every step:

    0  done
    1  the step ran and the answer is no: a conflict that could not be merged, a red gate, a fire that is too
       old or missing, a watch or a build that failed. Nothing was pushed
    2  usage, a setting or the state of the checkout: a refused branch name, a value that cannot be used, a
       checkout that cannot be repaired. The message names the setting to change
    3  the remote: a fetch or a push did not go through, or a push lost its race three times
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = sys.executable
sys.path.insert(0, str(ROOT / "tools"))
import gitconf  # noqa: E402

FETCH_MAX = 900   # seconds for one fetch: the first one of a runner's clone can bring the whole history
PUSH_MAX = 300    # seconds for one push
TRIES = 3         # pushes of the main branch before a lost race is an error
OUTPUT_VAR, AGE_VAR, SITE_VAR = "CTIPILOT_OUTPUT", "CTIPILOT_FIRE_MAX_AGE_HOURS", "CTIPILOT_SITE_OUT"
GATE = ("tools/check_run.py", "--all", "--no-build-tests", "--no-link-check")
_STEP = "ci"


def say(text: str) -> None:
    if text.strip():
        print(gitconf.mask(text.rstrip("\n")), flush=True)


def err(text: str) -> None:
    print(gitconf.mask(f"{_STEP}: {text}"), file=sys.stderr, flush=True)


def done(**pairs) -> None:
    """The step's result, printed last and appended to the pipeline's output
    file. `main_changed` always comes last."""
    lines = [f"{k}={('true' if v else 'false') if isinstance(v, bool) else v}"
             for k, v in sorted(pairs.items(), key=lambda kv: kv[0] == "main_changed")]
    print(gitconf.mask("\n".join(lines)), flush=True)
    path = os.environ.get(OUTPUT_VAR)
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(gitconf.mask("\n".join(lines)) + "\n")


def run(root: Path, *args: str) -> subprocess.CompletedProcess:
    """One git command that stays on this machine."""
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)


def out(root: Path, *args: str) -> str:
    p = run(root, *args)
    return p.stdout.strip() if p.returncode == 0 else ""


def said(p: subprocess.CompletedProcess, lines: int = 4) -> str:
    """What a command said went wrong, on one line."""
    got = [ln.strip() for ln in (p.stderr or p.stdout or "").splitlines() if ln.strip()]
    return " ".join(got[-lines:])[:400] or f"exit {p.returncode}"


def inside(root: Path, a: str, b: str) -> bool:
    """Whether commit `a` is `b` or one of its ancestors."""
    return run(root, "merge-base", "--is-ancestor", a, b).returncode == 0


def shallow(root: Path) -> bool:
    return out(root, "rev-parse", "--is-shallow-repository") == "true"


def where(root: Path, s: gitconf.Settings, push: bool = False) -> str:
    """A remote as a message names it: its name, or its address without what stands before the `@`."""
    return gitconf.mask(s.remote(push))


def fetch(root: Path, s: gitconf.Settings, branch: str | None = None, push: bool = False,
          *options: str) -> subprocess.CompletedProcess:
    return gitconf.git(root, "fetch", "--quiet", "--no-tags", *options, *s.fetch_args(branch, push), s=s, limit=FETCH_MAX)


def complete(root: Path, s: gitconf.Settings, push: bool) -> bool:
    """Bring the whole history of the main branch into a shallow clone.
    Ancestry is only known for sure with all of it."""
    return not shallow(root) or fetch(root, s, None, push, "--unshallow").returncode == 0 and not shallow(root)


DEPTH_HINT = ("give this job a full clone (the clone depth in the settings of your CI: 0 or unlimited)")


# --------------------------------------------------------------------------- config

def cmd_config(root: Path, s: gitconf.Settings, a: argparse.Namespace) -> int:
    """Print the git settings in force and where each came from: `default`,
    `profile` (config/org-profile.yaml) or `environment`. No secret is printed,
    and an address is shown without what stands before its `@`.

    `--ref` prints the remote-tracking ref of the main branch (`origin/main`)
    for the remote this checkout reads from, `--ref --push` for the one it
    pushes to. `--get KEY` prints one value: a key of the table, `main_ref` or
    `push_ref`.

    Exit codes: 0 printed · 2 a setting cannot be used, or no such key.
    """
    values = {key: value for key, _, value, _ in gitconf.rows(s)}
    values.update(main_ref=s.name(), push_ref=s.name(push=True))
    if a.ref:
        print(s.name(push=a.push))
        return 0
    if a.get:
        if a.get not in values:
            err(f"no such key {a.get!r}: one of {', '.join(values)}")
            return 2
        print(gitconf.mask(values[a.get]))
        return 0
    for key, var, value, source in gitconf.rows(s):
        shown = gitconf.mask(value) or "(what git is configured with)"
        if key.endswith("_remote") and not gitconf.is_address(value):
            url = gitconf.mask(gitconf.remote_address(root, value, key == "push_remote"))
            shown += f" -> {url}" if url else " (no such remote in this checkout)"
        print(f"{key:<14} {shown}  [{source}, {var}]")
    print(f"{'main_ref':<14} {s.name()}" + (f"  (pushes are measured against {s.name(push=True)})" if s.split else ""))
    token = "set" if os.environ.get(gitconf.TOKEN_VAR) else "not set"
    print(f"{'token':<14} {token}  [{gitconf.TOKEN_VAR}, user from {gitconf.USER_VAR}, the environment only]")
    return 0


# --------------------------------------------------------------------------- sync

def cmd_sync(root: Path, s: gitconf.Settings, a: argparse.Namespace) -> int:
    """What a session does first: fetch the main branch and merge it into the
    branch that is checked out. A conflict in a shared state file is merged by
    its records with tools/merge_state.py, never by taking one side whole. A
    conflict it cannot merge ends the merge, and the checkout is as before.
    `--fetch-only` brings the remote-tracking ref of the main branch up to date
    and merges nothing (a session that only reads `git show <ref>:<path>`).

    Exit codes: 0 merged, fetched or nothing new · 1 a conflict that could not be
    merged (the merge is undone) · 2 git refused to start the merge (a changed
    file it would overwrite: commit or restore it) · 3 the fetch failed.
    """
    ref = s.name()
    got = fetch(root, s)
    if got.returncode != 0:
        err(f"could not fetch {s.main_branch} from {where(root, s)}: {said(got)}")
        return 3
    if s.split:
        fetch(root, s, push=True)  # what "published" is measured against. A miss costs nothing here
    if a.fetch_only:
        say(f"sync: {ref} is at {out(root, 'rev-parse', '--short=12', ref)}")
        done(sync="fetched")
        return 0
    before = out(root, "rev-parse", "HEAD")
    p = run(root, "merge", "--no-edit", "-m", a.message or f"sync: pull {ref} at session start", ref)
    if p.returncode == 0:
        new = out(root, "rev-parse", "HEAD") != before
        say(f"sync: {'merged ' + ref if new else 'nothing new on ' + ref}")
        done(sync="merged" if new else "up-to-date")
        return 0
    if run(root, "rev-parse", "-q", "--verify", "MERGE_HEAD").returncode != 0:
        err(f"not merged: {said(p)}")
        return 2
    fix = subprocess.run([PY, "tools/merge_state.py", "resolve"], cwd=root, capture_output=True, text=True)
    say(fix.stdout)
    if fix.returncode == 0:
        c = run(root, "commit", "-q", "-m", f"sync: merge {ref} (state files merged structurally by tools/merge_state.py)")
        if c.returncode == 0:
            say(f"sync: merged {ref}, state files merged by their records")
            done(sync="state-merge")
            return 0
        err(f"the merge commit failed: {said(c)}")
    left = out(root, "diff", "--name-only", "--diff-filter=U")
    run(root, "merge", "--abort")
    err(f"conflicts that tools/merge_state.py could not merge, the merge is undone: {' '.join(left.split()) or said(fix)}")
    return 1


# --------------------------------------------------------------------------- prepare

def cmd_prepare(root: Path, s: gitconf.Settings, a: argparse.Namespace) -> int:
    """Make the checkout a runner hands over fit for a fire: a detached HEAD,
    a shallow clone, the runner's own remote address. It fetches the main
    branch into its remote-tracking ref, deepens a shallow clone until the
    checkout and the main branch share a commit (`--full`: the whole history,
    which an audit reads), checks that git knows who commits, and puts the
    checkout on a fire branch: the one it is on, `--branch NAME` under the
    configured prefix, or `<prefix>run-<UTC time>`. `--keep` with `--branch`
    stays on a fire branch the checkout is on already, and takes the name only
    otherwise. The branch comes first, so the checkout stands on a fire branch
    also when a later check fails. On a normal clone that already stands on a
    fire branch it changes nothing. It merges nothing: `sync` does.

    Exit codes: 0 ready · 2 it cannot be repaired here, and the message names
    the setting to change (the clone depth, a remote, the commit identity, a
    branch name) · 3 the remote could not be read.
    """
    if out(root, "rev-parse", "--is-inside-work-tree") != "true":
        err(f"{root} is no git checkout")
        return 2
    # The branch comes first: whatever fails below (a remote that does not answer, a missing identity),
    # nothing is written on the main branch afterwards.
    current, head = out(root, "branch", "--show-current"), out(root, "rev-parse", "HEAD")
    if s.is_fire_branch(current) and (a.keep or not a.branch):
        target = current
    elif a.branch:
        target = a.branch if a.branch.startswith(s.branch_prefix) else s.branch_prefix + a.branch
    else:
        target = f"{s.branch_prefix}run-{datetime.now(timezone.utc):%Y%m%dt%H%M%Sz}"
    if (not s.is_fire_branch(target) or re.search(r"[^A-Za-z0-9._/-]", target)
            or run(root, "check-ref-format", "--branch", target).returncode != 0):
        err(f"{target!r} is no name for a fire branch: letters, digits, `.`, `_`, `-` and `/` after {s.branch_prefix}")
        return 2
    if target != current:
        there = out(root, "rev-parse", "-q", "--verify", f"refs/heads/{target}")
        if there and there != head:
            err(f"the branch {target} exists at another commit: give another --branch, or delete it (`git branch -D {target}`)")
            return 2
        p = run(root, "checkout", "-q", *(() if there else ("-b",)), target)
        if p.returncode != 0:
            err(f"could not switch to {target}: {said(p)}")
            return 2
    for push in (False, True) if s.split else (False,):
        remote, key = s.remote(push), "push_remote" if push else "pull_remote"
        if not gitconf.is_address(remote) and not gitconf.remote_address(root, remote, push):
            err(f"this checkout has no remote {remote!r}: add it, or set CTIPILOT_{key.upper()} (deployment.{key}) to "
                "the name of a remote or to an address")
            return 2
        got = fetch(root, s, push=push)
        if got.returncode != 0:
            err(f"could not fetch {s.main_branch} from {where(root, s, push)}: {said(got)}. Check CTIPILOT_{key.upper()}, "
                f"CTIPILOT_MAIN_BRANCH and, for an http(s) remote, {gitconf.TOKEN_VAR}")
            return 3
    ref = s.name()
    based = lambda: run(root, "merge-base", "HEAD", ref).returncode == 0  # noqa: E731
    if shallow(root) and a.full and not complete(root, s, False):
        err(f"the whole history could not be fetched from {where(root, s)}: {DEPTH_HINT}")
        return 3
    for more in ("--deepen=50", "--deepen=500", "--unshallow"):
        if based() or not shallow(root):
            break
        fetch(root, s, None, False, more)
    if not based():
        err(f"this checkout and {ref} share no commit: " + (DEPTH_HINT if shallow(root) else
            f"it is not a checkout of this repository's {s.main_branch} (check CTIPILOT_MAIN_BRANCH and the remote)"))
        return 2
    if run(root, "var", "GIT_COMMITTER_IDENT").returncode != 0 or run(root, "var", "GIT_AUTHOR_IDENT").returncode != 0:
        err("git knows no name and mail address for a commit here: set CTIPILOT_COMMIT_NAME and CTIPILOT_COMMIT_EMAIL "
            "(deployment.commit_name and deployment.commit_email)")
        return 2
    say(f"prepare: on {target} at {head[:12]}, {ref} at {out(root, 'rev-parse', '--short=12', ref)}"
        + (", the clone is shallow" if shallow(root) else ""))
    done(shallow=shallow(root), main_ref=ref, head=head, branch=target)
    return 0


# --------------------------------------------------------------------------- merge

def cmd_merge(root: Path, s: gitconf.Settings, a: argparse.Namespace) -> int:
    """Bring one fire branch to the main branch of the push remote, the four
    cases of the merge workflow in its order:

      fast-forward    the branch holds everything the main branch holds
      already-merged  the main branch holds the branch already
      merge-commit    both moved, and git merges them cleanly
      state-merge     both moved and changed a shared state file: tools/merge_state.py merges it by
                      its records. A whole side is never taken. What it cannot merge stops the step

    Then the branch is deleted on the remote, only while it still points at the
    commit merged here. A branch that is not under the configured prefix, or
    whose name holds another character than letters, digits and `._/-`, is
    refused. `--sha SHA` (the commit of the push that started the job): when
    the branch is gone and that commit is in the main branch already, an
    earlier job took it and there is nothing to do.

    The merge is made in a temporary worktree, so the branch that is checked
    out and a changed working tree stay as they are: the same call works in a
    pipeline's bare-bones clone and in the launcher's clone after a fire.
    `--local` takes the branch from this clone and not from the remote (the
    launcher, publish mode `merge`: the fire's last push may have failed).
    `--gate` runs `python3 tools/check_run.py --all --no-build-tests
    --no-link-check` on the merged tree and pushes nothing when it fails.
    A push that loses a race (the main branch moved meanwhile) starts again
    from the new main branch, three times at most.

    Exit codes: 0 merged, or nothing to do · 1 a conflict that could not be
    merged, or a red gate: nothing pushed · 2 a refused branch name, or a
    clone that cannot be completed · 3 the branch or the main branch could not
    be fetched, or the push did not go through.
    """
    branch, main, remote = a.branch, s.main_branch, s.push_remote
    if not s.is_fire_branch(branch):
        err(f"refused: branch '{branch}' is not under {s.branch_prefix}")
        return 2
    if re.search(r"[^A-Za-z0-9._/-]", branch) or run(root, "check-ref-format", "--branch", branch).returncode != 0:
        err(f"refused: branch '{branch}' contains disallowed characters")
        return 2
    if a.sha and not re.fullmatch(r"[0-9a-fA-F]{7,64}", a.sha):
        err("refused: --sha is no commit id")
        return 2
    main_ref, tip_ref, tmp = s.ref(push=True), s.ref(branch, push=True), None
    try:
        for attempt in range(1, TRIES + 1):
            got = fetch(root, s, push=True)
            if got.returncode != 0:
                err(f"could not fetch {main} from {where(root, s, True)}: {said(got)}")
                return 3
            if not complete(root, s, True):
                err(f"this clone is shallow and its history could not be completed, so what is merged cannot be decided: {DEPTH_HINT}")
                return 2
            old = out(root, "rev-parse", main_ref)
            if a.local:
                tip = out(root, "rev-parse", "-q", "--verify", f"refs/heads/{branch}^{{commit}}")
                if not tip:
                    err(f"--local: this clone has no branch {branch}")
                    return 2
                ls = gitconf.git(root, "ls-remote", "--heads", remote, f"refs/heads/{branch}", s=s)
                there = ls.stdout.split()[0] if ls.returncode == 0 and ls.stdout.strip() else ""
            else:
                got = fetch(root, s, branch, True)
                if got.returncode != 0:
                    # An earlier job that fetched a newer tip has merged and deleted the branch: fine when this
                    # job's commit is in the main branch. Exit 2 means the ref is absent, not a transport error.
                    ls = gitconf.git(root, "ls-remote", "--exit-code", "--heads", remote, f"refs/heads/{branch}", s=s)
                    if a.sha and ls.returncode == 2 and inside(root, a.sha, main_ref):
                        say(f"{branch} is gone and {a.sha} is already in {main}; nothing to do.")
                        done(branch=branch, merged="already-merged", main_sha=old, runs="", branch_deleted=False, main_changed=False)
                        return 0
                    err(f"could not fetch {branch} and its commit is not known to be in {main}.")
                    return 3
                there = tip = out(root, "rev-parse", tip_ref)

            if tmp:
                _drop_tree(root, tmp)
                tmp = None
            if inside(root, tip, old):
                kind, new = "already-merged", old
                say(f"{branch} is already in {main}; deleting the branch.")
            elif inside(root, old, tip):
                kind, new = "fast-forward", tip
                say(f"{branch} fast-forwards from {main}.")
            else:
                say(f"{main} advanced since {branch} was created; attempting a merge commit.")
                tmp = _tree(root, old)
                m = run(tmp, "merge", "--no-edit", "-m", f"Auto-merge {branch} into {main}", tip)
                kind = "merge-commit"
                if m.returncode != 0:
                    # Conflict: the shared state files are merged by their records. merge_state.py exits 0 when
                    # every conflicted path is resolved, and leaves the rest in the index otherwise.
                    fix = (subprocess.run([PY, "tools/merge_state.py", "resolve"], cwd=tmp, capture_output=True, text=True)
                           if (tmp / "tools" / "merge_state.py").is_file() else None)
                    say(fix.stdout if fix else "")
                    c = fix is not None and fix.returncode == 0 and run(
                        tmp, "commit", "-m", f"Auto-merge {branch} into {main} (state files merged structurally by tools/merge_state.py)")
                    if not c or c.returncode != 0:
                        err("Merge conflict that tools/merge_state.py could not resolve; resolve manually."
                            + (f" ({said(c)})" if c else ""))
                        print(out(tmp, "diff", "--name-only", "--diff-filter=U"), file=sys.stderr)
                        return 1
                    kind = "state-merge"
                new = out(tmp, "rev-parse", "HEAD")
            if kind == "already-merged":
                break
            if a.gate:
                tmp = tmp or _tree(root, new)
                gate = subprocess.run([PY, *GATE], cwd=tmp, capture_output=True, text=True)
                if gate.returncode != 0:
                    say("\n".join((gate.stdout + gate.stderr).splitlines()[-25:]))
                    err(f"the gate fails on the merged tree (exit {gate.returncode}): nothing pushed, {branch} stays")
                    return 1
                say("the gate passes on the merged tree.")
            p = gitconf.git(root, "push", "--quiet", remote, f"{new}:refs/heads/{main}", s=s, limit=PUSH_MAX)
            if p.returncode == 0:
                break
            fetch(root, s, push=True)
            if out(root, "rev-parse", main_ref) == old or attempt == TRIES:
                err(f"could not push {main} to {where(root, s, True)}"
                    + (f" after {TRIES} attempts" if attempt == TRIES else "") + f": {said(p)}")
                return 3
            say(f"push attempt {attempt} lost a race: {main} moved, merging again on the new {main}")
    finally:
        if tmp:
            _drop_tree(root, tmp)
    changed = new != old
    if changed:
        run(root, "update-ref", main_ref, new)  # git does it for a named remote, not for an address
        if out(root, "branch", "--show-current") == main and out(root, "rev-parse", "HEAD") == old:
            run(root, "merge", "-q", "--ff-only", new)  # a job that builds after the merge finds the new tree
    # Delete the branch only while it still points at the commit merged here. A push that landed in between
    # keeps the branch, and its own job merges it (a plain delete would drop that commit).
    deleted = bool(there) and inside(root, there, new) and gitconf.git(
        root, "push", "--quiet", f"--force-with-lease=refs/heads/{branch}:{there}", remote, f":refs/heads/{branch}",
        s=s, limit=PUSH_MAX).returncode == 0
    if deleted:
        run(root, "update-ref", "-d", tip_ref)
    runs = [Path(p).stem for p in out(root, "diff", "--name-only", "--diff-filter=A", old, new, "--", "runs/").split()
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{4}Z-[a-z]+\.md", Path(p).name)] if changed else []
    words = {"fast-forward": "fast-forward", "merge-commit": "merge commit",
             "state-merge": "merge commit + structural state merge", "already-merged": "already merged"}[kind]
    say(f"Merged {branch} into {main} ({words})" + ("; deleted the branch." if deleted else "; the branch stays."))
    done(branch=branch, merged=kind, main_sha=new, runs=",".join(sorted(runs)), branch_deleted=deleted, main_changed=changed)
    return 0


def _tree(root: Path, commit: str) -> Path:
    """A temporary worktree at `commit`, with no branch. It shares the objects
    of this clone, so it costs a checkout and no fetch."""
    tmp = Path(tempfile.mkdtemp(prefix="ctipilot-merge-")) / "tree"
    p = run(root, "worktree", "add", "--quiet", "--detach", str(tmp), commit)
    if p.returncode != 0:
        shutil.rmtree(tmp.parent, ignore_errors=True)
        raise RuntimeError(f"no temporary worktree: {said(p)}")
    return tmp


def _drop_tree(root: Path, tmp: Path) -> None:
    run(root, "worktree", "remove", "--force", str(tmp))
    shutil.rmtree(tmp.parent, ignore_errors=True)
    run(root, "worktree", "prune")


# --------------------------------------------------------------------------- cve-watch

def cmd_cve_watch(root: Path, s: gitconf.Settings, a: argparse.Namespace) -> int:
    """Between two fires: `python3 tools/vuln.py watch` reads the CVE sources
    on from where the last fire stopped. What it wrote (the paths that `watch
    --paths` prints, nothing else) is committed as `cve-watch: <UTC time>` and
    pushed to the main branch. When the push loses a race, the commit is
    dropped, the checkout moves to the new main branch and the sources are
    read again: it never merges. Three attempts. It starts no site build: it
    says `main_changed`, and the pipeline decides.

    It works in the checkout it is called in, which must stand on the main
    branch (or on no branch) without changes of its own, as a pipeline's clone
    does. It refuses a fire branch.

    Exit codes: 0 pushed, or nothing new · 1 the watch itself failed · 2 the
    checkout is on another branch, has changes or commits of its own, or the
    commit failed · 3 the main branch could not be fetched, or the push failed
    three times.
    """
    main, remote, ref = s.main_branch, s.push_remote, s.name(push=True)
    current = out(root, "branch", "--show-current")
    if current and current != main:
        err(f"this checkout is on {current}: the watch commits to {main}, so it runs in a checkout of {main}")
        return 2
    if out(root, "status", "--porcelain", "--untracked-files=no"):
        err("this checkout has changes of its own: the watch would commit or drop them. Run it in a clean checkout")
        return 2
    depth = ("--depth=1",) if shallow(root) else ()
    got = fetch(root, s, None, True, *depth)
    if got.returncode != 0:
        err(f"could not fetch {main} from {where(root, s, True)}: {said(got)}")
        return 3
    if not shallow(root):
        if not inside(root, "HEAD", ref):
            err(f"this checkout holds commits that {ref} lacks: the watch would push them to {main}. Run it in a clean checkout")
            return 2
        run(root, "merge", "-q", "--ff-only", ref)  # a clone that was made a while ago reads on from the newest state
    for attempt in range(1, TRIES + 1):
        for extra in ((), ("--paths",)):
            w = subprocess.run([PY, "tools/vuln.py", "watch", *extra], cwd=root, capture_output=True, text=True)
            if w.returncode != 0:
                say(w.stdout)
                err(f"`python3 tools/vuln.py watch{' --paths' if extra else ''}` failed (exit {w.returncode}): {said(w)}")
                return 1
            if not extra:
                say(w.stdout)
        paths = w.stdout.split()
        if paths:
            run(root, "add", "--", *paths)
        if run(root, "diff", "--cached", "--quiet").returncode == 0:
            say("Nothing new, nothing to commit.")
            done(pushed=False, attempts=attempt, main_sha=out(root, "rev-parse", "HEAD"), main_changed=False)
            return 0
        c = run(root, "commit", "-q", "-m", f"cve-watch: {datetime.now(timezone.utc):%Y-%m-%dT%H:%MZ}")
        if c.returncode != 0:
            err(f"the commit failed: {said(c)}")
            return 2
        p = gitconf.git(root, "push", "--quiet", remote, f"HEAD:refs/heads/{main}", s=s, limit=PUSH_MAX)
        if p.returncode == 0:
            new = out(root, "rev-parse", "HEAD")
            run(root, "update-ref", s.ref(push=True), new)
            say(f"cve-watch: pushed {new[:12]} to {main}")
            done(pushed=True, attempts=attempt, main_sha=new, main_changed=True)
            return 0
        say(f"push attempt {attempt} failed, reading again on the new {main}")
        time.sleep(attempt * 5)
        got = fetch(root, s, None, True, *depth)
        if got.returncode != 0:
            err(f"could not fetch {main} from {where(root, s, True)}: {said(got)}")
            return 3
        run(root, "reset", "-q", "--hard", ref)
    err(f"push failed after {TRIES} attempts")
    done(pushed=False, attempts=TRIES, main_sha=out(root, "rev-parse", "HEAD"), main_changed=False)
    return 3


# --------------------------------------------------------------------------- fire-watch

def cmd_fire_watch(root: Path, s: gitconf.Settings, a: argparse.Namespace) -> int:
    """Fail when no intel fire has run for too long. It reads the names of
    the run records under `runs/` on the main branch and nothing else, so it
    needs read access only. The threshold in hours: `--max-age-hours`, else
    `CTIPILOT_FIRE_MAX_AGE_HOURS`, else 36. `--no-fetch` reads what the
    checkout holds and does not ask the remote.

    Exit codes: 0 the newest fire is young enough · 1 it is too old, or the
    main branch holds no intel run record · 2 the threshold is no whole number
    of hours from 1 to 9999 · 3 the main branch could not be read.
    """
    hours = str(a.max_age_hours or os.environ.get(AGE_VAR) or "36").strip()
    if not re.fullmatch(r"[1-9][0-9]{0,3}", hours):
        err("the threshold must be a whole number of hours from 1 to 9999.")
        return 2
    ref = s.name()
    if not a.no_fetch:
        got = fetch(root, s, None, False, *(("--depth=1",) if shallow(root) else ()))
        if got.returncode != 0:
            err(f"could not fetch {s.main_branch} from {where(root, s)}: {said(got)}")
            return 3
    files = run(root, "ls-tree", "-r", "--name-only", ref, "--", "runs/")
    if files.returncode != 0:
        err(f"this checkout has no {ref}: {said(files)}")
        return 3
    names = sorted(re.findall(r"(\d{4}-\d{2}-\d{2}T\d{4}Z-intel)\.md$", files.stdout, re.M))
    if not names:
        err(f"no intel run record under runs/ on {s.main_branch}.")
        done(newest="", age_hours="", max_age_hours=hours, fire_ok=False)
        return 1
    last = names[-1]
    started = datetime.strptime(last[:16], "%Y-%m-%dT%H%MZ").replace(tzinfo=timezone.utc)
    age = int((datetime.now(timezone.utc) - started).total_seconds())
    say(f"Newest intel fire: {last}, {age // 3600} h ago (threshold {hours} h).")
    fresh = age <= int(hours) * 3600
    if not fresh:
        err(f"no intel fire for {age // 3600} h (threshold {hours} h). Newest: {last}. Check the routine and its last session.")
    done(newest=last, age_hours=age // 3600, max_age_hours=hours, fire_ok=fresh)
    return 0 if fresh else 1


# --------------------------------------------------------------------------- site

def cmd_site(root: Path, s: gitconf.Settings, a: argparse.Namespace) -> int:
    """Build the site: `python3 site/build.py`, into `--out DIR`, else the
    directory `CTIPILOT_SITE_OUT` names, else `site/_site/`. It reads no
    remote and needs no token. The build removes every file of the directory
    that it did not write, so the directory must be new, empty or an earlier
    build of this site: anything else is refused.

    Exit codes: 0 built · 1 the build failed · 2 the directory is refused.
    """
    given = a.out or os.environ.get(SITE_VAR) or ""
    target = Path(given).expanduser().resolve() if given else root / "site" / "_site"
    env = {k: v for k, v in os.environ.items() if k != SITE_VAR}
    if given:
        if target == root or target in root.parents:
            err(f"refused: {target} holds this repository, and the build removes what it did not write")
            return 2
        if target.exists() and (not target.is_dir() or any(target.iterdir()) and not (target / "data" / "briefbook.json").is_file()):
            err(f"refused: {target} holds other files, and the build removes what it did not write. Give a new or "
                "an empty directory, or one that an earlier build of this site filled")
            return 2
        env[SITE_VAR] = str(target)
    p = subprocess.run([PY, "site/build.py"], cwd=root, env=env)
    sys.stdout.flush()
    if p.returncode != 0:
        err(f"python3 site/build.py failed (exit {p.returncode})")
        return 1
    done(site_out=target)
    return 0


# --------------------------------------------------------------------------- git

def cmd_git(root: Path, s: gitconf.Settings, a: argparse.Namespace) -> int:
    """Run one git command in the current directory with the credential
    settings of this deployment: `CTIPILOT_GIT_TOKEN` answers for the hosts of
    the configured remotes, and nothing is written to a config file. For what
    no step covers: the clone a launcher makes itself (`python3 tools/ci.py git
    -- clone <address> <dir>`) and a push by hand when a tool broke. What git
    prints comes out when it has ended, without the token and without what
    stands before the `@` of an address. It refuses nothing: a push of the
    main branch by hand stays forbidden by the rule, not by this command.

    Exit codes: git's own · 124 git did not end in time · 2 no git arguments.
    """
    args = a.args[1:] if a.args[:1] == ["--"] else a.args
    if not args:
        err("no git arguments: python3 tools/ci.py git -- fetch --all")
        return 2
    from fork_sync import ForkError, run_git  # noqa: PLC0415 (its process group ends with git)
    try:
        p = run_git(Path.cwd(), (*gitconf.auth_args(root, s), *args), env=gitconf.auth_env(), limit=FETCH_MAX)
    except ForkError as exc:
        err(str(exc))
        return 124
    say(p.stdout.decode("utf-8", "replace"))
    print(gitconf.mask(p.stderr.decode("utf-8", "replace")), end="", file=sys.stderr, flush=True)
    return p.returncode


# --------------------------------------------------------------------------- main

HELP = {"config": "print the git settings in force and where each came from",
        "sync": "fetch the main branch and merge it into this checkout",
        "prepare": "make a runner's checkout (detached, shallow) fit for a fire",
        "merge": "bring one fire branch to the main branch",
        "cve-watch": "read the CVE sources, commit and push what changed",
        "fire-watch": "fail when the newest intel fire is too old",
        "site": "build the site into a directory",
        "git": "run one git command with the token of this deployment"}
STEPS = {"config": cmd_config, "sync": cmd_sync, "prepare": cmd_prepare, "merge": cmd_merge,
         "cve-watch": cmd_cve_watch, "fire-watch": cmd_fire_watch, "site": cmd_site, "git": cmd_git}


def parser() -> argparse.ArgumentParser:
    raw = argparse.RawDescriptionHelpFormatter
    ap = argparse.ArgumentParser(prog="ci.py", description=__doc__, formatter_class=raw)
    ap.add_argument("--root", default=str(ROOT), help=argparse.SUPPRESS)  # tests only
    sub = ap.add_subparsers(dest="step", required=True, metavar="step")
    doc = lambda f: "\n".join(ln[4:] if ln.startswith("    ") else ln for ln in (f.__doc__ or "").splitlines())  # noqa: E731
    new = lambda name: sub.add_parser(name, description=doc(STEPS[name]), formatter_class=raw, help=HELP[name])  # noqa: E731
    c = new("config")
    c.add_argument("--ref", action="store_true", help="print the remote-tracking ref of the main branch (`origin/main`)")
    c.add_argument("--push", action="store_true", help="with --ref: of the remote that pushes go to")
    c.add_argument("--get", metavar="KEY", help="print one value")
    y = new("sync")
    y.add_argument("--message", help="the message of the merge commit (default `sync: pull <ref> at session start`)")
    y.add_argument("--fetch-only", action="store_true", help="fetch the main branch and merge nothing")
    p = new("prepare")
    p.add_argument("--branch", metavar="NAME", help="the fire branch to stand on, with or without the prefix")
    p.add_argument("--keep", action="store_true", help="with --branch: stay on a fire branch that is checked out already")
    p.add_argument("--full", action="store_true", help="fetch the whole history of a shallow clone")
    m = new("merge")
    m.add_argument("branch", help="the fire branch, e.g. claude/determined-hypatia-PCpxM")
    m.add_argument("--sha", help="the commit of the push that started this job")
    m.add_argument("--local", action="store_true", help="take the branch from this clone, not from the remote")
    m.add_argument("--gate", action="store_true", help="run the gate on the merged tree before the push")
    new("cve-watch")
    f = new("fire-watch")
    f.add_argument("--max-age-hours", metavar="N", help=f"the threshold (else {AGE_VAR}, else 36)")
    f.add_argument("--no-fetch", action="store_true", help="read what the checkout holds")
    t = new("site")
    t.add_argument("--out", metavar="DIR", help=f"where the site is written (else {SITE_VAR}, else site/_site/)")
    g = new("git")
    g.add_argument("args", nargs=argparse.REMAINDER, help="the git command and its arguments, after `--`")
    return ap


def main(argv: list[str] | None = None) -> int:
    global _STEP
    a = parser().parse_args(argv)
    root, _STEP = Path(a.root).resolve(), f"ci {a.step}"
    try:
        s = gitconf.resolve(root)
        gitconf.apply_identity(s)
        return STEPS[a.step](root, s, a)
    except (gitconf.GitConfError, RuntimeError) as exc:
        err(str(exc))
        return 2


if __name__ == "__main__":
    sys.exit(main())

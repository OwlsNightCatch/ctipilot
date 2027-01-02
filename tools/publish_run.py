#!/usr/bin/env python3
"""Close, commit, publish and confirm one fire in three commands, and
record its notifications in a fourth.

    python3 tools/publish_run.py <run-id> close   # Phase 6 step 0: counters, clock, facts, page trace,
                                                 # revision snapshot, measured token use,
                                                 # retrospective template
    python3 tools/publish_run.py <run-id> push    # retro check + full gate, stage the fire's paths,
                                                 # commit (message generated from disk), sync, push
    python3 tools/publish_run.py <run-id> live    # Phase 7: poll main and the site, amend
                                                 # publish_status, commit and push the amendment,
                                                 # print the notification each new critical finding needs
    python3 tools/publish_run.py <run-id> notified --sent <entry-id>
                                                 # what became of them (--withheld or --failed with a
                                                 # reason, `pipeline` for a broken-pipeline message)

Notifications are sent only while `deployment.notify` in config/org-profile.yaml
names a channel. While it is empty, `live` prints one line that says so and
writes no `owed` row, and `notified` accepts the call and writes nothing.

Why one tool: the close-out runs on the fire's largest context. On the
2026-12-02 16:11Z fire every main-agent call after the gate re-read about
440 K tokens, and the record, retro, commit, sync, push and publish steps
took ten of them (docs/measurements/2026-12-02-context-anatomy.md). Each
subcommand is one call and prints a few lines.

`push` stages the paths every fire writes (`git add -u entries/`, the day's
entries, runs and retros folders, the state files, the threat model's
records, `.claude/memory/`, `work/<run-id>/`), plus anything already staged: an audit stages its
report, dispositions and code fixes first. It never stages with `-A`, never
pushes to `main`, never forces, and keeps the local commit when a push
fails. `--message-file F` replaces the generated commit message, and each
`--trailer LINE` is appended after it (the attribution lines a harness asks
for).

The repository is public and `work/` is committed whole, so `push` compares
the lines the staged diff adds, its own commit message, and the lines and
messages of the commits that were never pushed, with the container's own key
variables (exact values) and stops on a hit. It prints the variable and the file, never the
value. It also names the platform files (tools, prompts, site, config, agent
setup) a commit carries.

`push` builds the whole site beside the gate, and a build that
fails commits nothing.

The remotes, the main branch, the prefix of fire branches and the commit
identity come from tools/gitconf.py (`deployment` of config/org-profile.yaml,
the environment wins). With `deployment.publish: merge` nobody merges while the
session runs: `push` does not wait for an earlier push to be merged, and `live`
looks at the main branch once, says that the launcher merges after the session,
writes nothing and exits 0. The launcher then runs `tools/ci.py merge <branch>
--local`, this tool's `live`, and the merge once more. `push` refuses the main
branch in both modes.

Every wait is bounded, so one call always ends inside the 600 seconds a Bash
call allows: `PUSH_MAX` and `LIVE_MAX` are what a whole call may take, and
each git command on the network has its own limit. One that expires counts
as a failed attempt.

The gate's warnings stop `push` too (exit 4, nothing committed): the
zero-warning discipline has a fire fix every warning it caused before it
commits. A warning the fire cannot fix (its own telemetry facts, which the
audit settles) is accepted with `--accept-warnings`, after reading it.

Exit codes: 0 done, 1 the gate, the retro check or the key check failed (nothing committed:
fix and re-run), 2 usage or repository state, 3 committed but not pushed
(re-run `push`, which skips the commit when nothing is staged) or a first
`live` call that missed (call it once more), 4 the gate
passes with warnings (nothing committed: fix them, or re-run with
`--accept-warnings`), 5 committed and refused by a rule of GitHub (do the
steps it prints, a repeat alone is refused again).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = sys.executable
sys.path.insert(0, str(ROOT / "tools"))
FIXED_PATHS = ["entities/registry.yaml", "state/cves_seen.json", "state/source_health.json",
               "state/coverage_backlog.md", "state/threat_model.json", "threat-model", "sources/sources.json",
               "state/watch_snapshots.json", "state/threat_memory.json", "state/audit_results.json", "state/claim_readings.json",
               "state/legacy_review.json",
               "state/cve_stream.json", "state/cve_history.jsonl", "state/cves", "state/cve_facts", "state/vuln",  # the last only where the profile names products
               ".claude/memory"]  # a path that does not exist yet is left out
# What this fire wrote from the answer of an intel provider, for an entry to cite (intel/README.md, docs/adr/0086):
# a file of this form whose front matter names this run. The name alone decides nothing, since a drop of the
# operator may carry it. Never another file under intel/: a drop is the operator's, and the operator's script commits it.
PROVIDER_FILES = "provider-*.md"


def sh(cmd: list[str], root: Path, capture: bool = True, timeout: int | None = None):
    return subprocess.run(cmd, cwd=root, capture_output=capture, text=True, timeout=timeout)


def tool(root: Path, name: str, *args: str, timeout: float | None = None):
    return sh([PY, str(root / "tools" / name), *args], root, timeout=timeout)


NET_MAX = 60      # seconds for one git command that only asks or fetches
UPLOAD_MAX = 120  # seconds for one `git push`
PUSH_MAX = 570    # what a whole `push` may take, below the 600 s of the call that waits for it
LIVE_MAX = 585    # the same for `live`


def net(root: Path, *args: str, limit: float = NET_MAX) -> subprocess.CompletedProcess:
    """One git command that talks to the remote. An expired limit is a failed
    command (exit 124), never an exception and never a hang."""
    import gitconf  # noqa: PLC0415
    from fork_sync import ForkError, run_git  # noqa: PLC0415 (its process group ends with git)
    try:
        p = run_git(root, (*gitconf.auth_args(root), *args), env=gitconf.auth_env(), limit=max(1, int(limit)))
    except ForkError as exc:
        return subprocess.CompletedProcess(args, 124, "", str(exc))
    return subprocess.CompletedProcess(args, p.returncode, p.stdout.decode("utf-8", "replace"),
                                       p.stderr.decode("utf-8", "replace"))


def run_date(run_id: str) -> str:
    m = re.match(r"^(\d{4}-\d{2}-\d{2})T\d{4}Z-[a-z]+$", run_id)
    if not m:
        raise SystemExit(f"publish_run: {run_id!r} is not a run id (YYYY-MM-DDTHHMMZ-kind)")
    return m.group(1)


def _tail(text: str, n: int = 12) -> str:
    lines = [ln for ln in (text or "").splitlines() if ln.strip()]
    return "\n".join(lines[-n:])


# --------------------------------------------------------------------------- close

def cmd_close(root: Path, run_id: str) -> int:
    work = root / "work" / run_id
    if not work.is_dir():
        print(f"publish_run: no work/{run_id}/", file=sys.stderr)
        return 2
    steps = [("fill", ["run_record.py", "fill", run_id]),
             ("restamp", ["run_record.py", "restamp", run_id])]
    for label, args in steps:
        p = tool(root, *args)
        if p.returncode != 0:
            print(f"close: {label} failed\n{_tail(p.stdout + p.stderr)}")
            return 1
    # The candidates that earned promotion flip here, not by hand in
    # Phase 5 (fires read promotion_due and left it: 20min-ch sat at six runs)
    promo = tool(root, "state_edit.py", "promote", "--run-id", run_id, "--record")
    facts = tool(root, "run_record.py", "facts", run_id)
    man = tool(root, "fetch_source.py", "--run", run_id, "manifest")
    trace = work / "bodies.tsv"
    kept = trace.is_file() and len(trace.read_text(encoding="utf-8").splitlines()) > len(man.stdout.splitlines())
    if man.returncode == 0 and not kept:
        # never replace a fuller trace (a re-run in a container without the body cache)
        trace.write_text(man.stdout, encoding="utf-8")
    snap = tool(root, "revision_watch.py", "snapshot", run_id)
    usage = tool(root, "session_usage.py", run_id, "--write")  # Before the retro, whose facts carry it
    retro = tool(root, "retro.py", "template", run_id)
    print(_tail(facts.stdout, 40) if facts.returncode == 0 else f"close: facts failed\n{_tail(facts.stderr)}")
    print(f"close: bodies.tsv {'kept (fuller than this container cache)' if kept else 'written' if man.returncode == 0 else 'NOT written: ' + _tail(man.stderr, 2)}"
          f" · revision snapshot {'ok' if snap.returncode == 0 else 'failed: ' + _tail(snap.stderr, 2)}")
    print(_tail(usage.stdout, 14) if usage.returncode == 0 else f"close: usage not measured: {_tail(usage.stderr, 2)}")
    print(f"close: {_tail(promo.stdout, 1)}" if promo.returncode == 0
          else f"close: promotion not applied: {_tail(promo.stderr, 2)}")
    print(_tail(retro.stdout + retro.stderr, 4))
    if retro.returncode == 0:
        # The template whole, so answering it needs no read-back call
        # (the 20:49Z fire read it in two calls and an earlier retro in a third,
        # each re-reading 413 K tokens of context).
        path = root / "retros" / run_id[:10] / f"{run_id}.md"
        if path.is_file():
            print(f"\n===== {path.relative_to(root)} (answer every section in place) =====")
            print(path.read_text(encoding="utf-8").rstrip())
            print("===== end of template =====")
            print(SUGGESTION_EXAMPLE)
    print("close: the notes' facts line is current (fill keeps it so). Answer the retrospective, then "
          f"`python3 tools/publish_run.py {run_id} push`")
    return 0 if facts.returncode == 0 else 1


SUGGESTION_EXAMPLE = """Replace `suggestions: []` with one record per improvement this fire's evidence supports:
suggestions:
  - id: R1
    area: cost   # research sources triage composition verification gate state publish tooling prompt cost content other
    target: "tools/claim_ledger.py"
    problem: >
      What went wrong or cost too much, in this fire.
    evidence: >
      A file, line or number from this fire (work/<run-id>/..., facts.usage).
    proposal: >
      The change, concrete enough to ship.
    effect: "tokens, time"   # any of: tokens time quality recall reliability
    confidence: high         # high medium low
    from: S2                 # only when a sub-agent raised it"""


# --------------------------------------------------------------------------- push

def _load_record(root: Path, run_id: str) -> dict:
    sys.path.insert(0, str(root / "site"))
    import content_model as cm  # noqa: PLC0415
    path = root / "runs" / run_date(run_id) / f"{run_id}.md"
    fm, _ = cm.split_frontmatter(path.read_text(encoding="utf-8"))
    return cm.parse_yaml_subset(fm)


def verification_summary(rec: dict) -> str:
    ver = rec.get("verification") if isinstance(rec.get("verification"), dict) else {}
    its = [i for i in (ver.get("iterations") or []) if isinstance(i, dict)]
    n = len(its) or int(rec.get("verification_iterations") or 0)
    verdicts = [str(i.get("verdict") or "").upper() for i in its]
    if len(verdicts) >= 2 and verdicts[-1].startswith("CLEAN") and verdicts[-2].startswith("CLEAN"):
        state = "confirmed CLEAN"
    elif verdicts and verdicts[-1].startswith("CLEAN") and its[-1].get("role") == "fix-check":
        state = "early exit, fixes re-read by a CLEAN fix-check"
    elif verdicts and verdicts[-1].startswith("CLEAN") and ver.get("confirmation_waived"):
        state = "CLEAN, confirmation waived"
    else:
        state = f"residuals: {rec.get('verification_residual_count', '?')}"
    return f"{n} iteration(s), {state}"


def commit_message(run_id: str, facts: dict, rec: dict, platform: list[str] | None = None) -> str:
    """The Phase 6 commit message, every count taken from disk."""
    new = facts.get("new_entries") or []
    kinds: dict = {}
    for e in new:
        kinds[e.get("kind") or "?"] = kinds.get(e.get("kind") or "?", 0) + 1
    upd = facts.get("updated_entry_ids") or []
    crit = sum(1 for e in new if e.get("priority") == "critical")
    dd = rec.get("deep_dive") or "none"
    by_kind = " · ".join(f"{k}: {v}" for k, v in sorted(kinds.items()))
    src = facts.get("sources") or {}
    src_bits = []
    if src.get("added"):
        src_bits.append("added " + ", ".join(src["added"]))
    if src.get("status_changed"):
        src_bits.append("status " + ", ".join(src["status_changed"]))
    cves = facts.get("cves_seen") or {}
    rec_types = (facts.get("records") or {}).get("by_type") or {}
    lines = [
        f"run: {run_id}",
        "",
        f"- entries: {len(new)} new" + (f" ({by_kind})" if by_kind else "")
        + f" · updated: {len(upd)} ({', '.join(upd) if upd else 'none'})"
        + f" · deep-dive: {dd} · critical: {crit}",
    ]
    if rec_types:
        lines.append("- changelog records: " + ", ".join(f"{k} {v}" for k, v in sorted(rec_types.items()))
                     + f" ({(facts.get('records') or {}).get('internal', 0)} internal)")
    lines += [
        f"- entities: {', '.join(facts.get('entities_added') or []) or 'none'}"
        f" · sources: {' · '.join(src_bits) if src_bits else 'no record added or re-statused'}",
        f"- cves: new {len(cves.get('added') or [])} · last_seen bumped {cves.get('last_seen_bumped', 0)}",
        f"- verification: {verification_summary(rec)}",
    ]
    if platform:
        lines.append("- platform files: " + ", ".join(platform))
    return "\n".join(lines) + "\n"


def _branch(root: Path) -> str:
    return sh(["git", "rev-parse", "--abbrev-ref", "HEAD"], root).stdout.strip()


def wrote_provider_file(path: Path, run_id: str) -> bool:
    """Whether the front matter of `path` names `run_id` under the key `run`, which only a fire writes."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return False
    if not text.startswith("---\n"):
        return False
    front = text[4:text.find("\n---", 3) + 1]
    return re.search(rf"^run:[ \t]*[\"']?{re.escape(run_id)}[\"']?[ \t]*$", front, re.M) is not None


def _stage(root: Path, run_id: str) -> list[str]:
    date = run_date(run_id)
    paths = [f"entries/{date}", f"runs/{date}", f"retros/{date}", f"work/{run_id}", *FIXED_PATHS]
    present = [p for p in paths if (root / p).exists()]
    present += sorted(f.relative_to(root).as_posix() for f in (root / "intel").glob(f"*/{PROVIDER_FILES}")
                      if wrote_provider_file(f, run_id))
    # A new entry in another day's folder (a fire past midnight files it
    # under its discovered_at date) is staged when its frontmatter names this run.
    for rel in sh(["git", "ls-files", "--others", "--exclude-standard", "entries/"], root).stdout.split():
        if not rel.endswith(".md") or rel.startswith(f"entries/{date}/"):
            continue
        try:
            head = (root / rel).read_text(encoding="utf-8")[:4000]
        except OSError:
            continue
        if re.search(rf"^run_id:\s*[\"']?{re.escape(run_id)}[\"']?\s*$", head, re.M):
            present.append(rel)
    sh(["git", "add", "-u", "entries/"], root)
    p = sh(["git", "add", "--", *present], root)
    if p.returncode != 0:
        raise RuntimeError(f"git add failed: {_tail(p.stderr, 4)}")
    return present


KEY_VAR_RE = re.compile(r"(?:^|_)(?:API_?KEYS?|KEYS?|TOKENS?|SECRETS?|PASSWORDS?|PASSWD|PASS|PAT|CREDENTIALS?)$")
KEY_MIN = 16   # characters: a shorter value is a placeholder or no key


def _key_values() -> dict[str, str]:
    """Value -> variable name, for every key variable of this container."""
    parts = ((part.strip("\"'"), name) for name, value in os.environ.items() if KEY_VAR_RE.search(name)
             for part in re.split(r"[\s,;]+", value))
    return {part: name for part, name in parts if len(part) >= KEY_MIN and not os.path.exists(part)}


def mask_keys(text: str) -> str:
    """`text` with every key value replaced by `***`: a path or a git error
    can carry one, and what is printed ends in the transcript."""
    for value in sorted(_key_values(), key=len, reverse=True):
        text = text.replace(value, "***")
    return text


def leaked_keys(root: Path) -> list[tuple[str, str]]:
    """(variable, masked path) for every value of a key variable that an added
    line of the staged diff, or the path itself, carries. The values never leave
    this function. A removed line is no leak: taking a key out must go through."""
    return _key_hits(root, "diff", "--cached")


def leaked_in_commits(root: Path) -> list[tuple[str, str]]:
    """The same for the commits this push would publish: a value that a later
    commit took out again still leaves with the first one. Without a remote
    main branch to compare with, nothing is read."""
    main, there = _published_main(root)
    if not main:
        return []
    said = sh(["git", "log", "--format=%B", "HEAD", "--not", f"--remotes={there}"], root).stdout
    return (_key_hits(root, "log", "--format=", "-p", "--cc", "HEAD", "--not", f"--remotes={there}")
            + [(name, "a commit message") for value, name in _key_values().items() if value in said])


def _published_main(root: Path) -> tuple[str, str]:
    """(remote-tracking ref of the main branch, the name its remote's refs stand
    under) for the remote a push goes to. Where reading and pushing go to two
    remotes and this clone never fetched the second, the first one stands in:
    what it holds is published too. Empty when neither is known."""
    g = _git(root)
    for push in (True, False) if g.split else (True,):
        if sh(["git", "rev-parse", "-q", "--verify", g.ref(push=push)], root).returncode == 0:
            return g.ref(push=push), g.tracking(push)
    return "", ""


def unpushed_base(root: Path, branch: str) -> str:
    """The newest commit of this branch that GitHub holds: the branch's own last
    push while main lacks it, else where the branch left main. A soft reset to it
    joins what was never pushed into the index and loses no file."""
    g = _git(root)
    main = _published_main(root)[0] or g.ref(push=True)
    tip = g.ref(branch, push=True)
    inside = lambda a, b: sh(["git", "merge-base", "--is-ancestor", a, b], root).returncode == 0  # noqa: E731
    base = ["rev-parse", tip] if inside(tip, "HEAD") and not inside(tip, main) else ["merge-base", "HEAD", main]
    return sh(["git", *base], root).stdout.strip()[:12]


def _key_hits(root: Path, command: str, *args: str) -> list[tuple[str, str]]:
    values = {part.encode(): name for part, name in _key_values().items()}
    if not values:
        return []
    # a removed file adds no line, and the audit's prune of work/ removes hundreds of megabytes
    diff = subprocess.run(["git", "-c", "core.quotepath=off", command, "--diff-filter=d", "--text", "--no-color",
                           "--no-ext-diff", "--no-textconv", "--no-renames", "-U0", *args], cwd=root, capture_output=True)
    if diff.returncode != 0:
        raise RuntimeError(f"git {command} failed: {_tail(diff.stderr.decode('utf-8', 'replace'), 4)}")
    hits, path, header = [], "?", False
    for line in diff.stdout.split(b"\n"):
        head = line.startswith((b"diff --git ", b"diff --cc "))  # the second is a merge resolved by hand
        if head:
            header, path = True, re.split(rb"^diff --cc | b/", line, maxsplit=1)[-1].decode("utf-8", "replace")
        elif line.startswith(b"@@"):
            header = False
        if head or (not header and line.startswith((b"+", b" +"))):
            hits += [(name, path) for v, name in values.items() if v in line]
    return [(name, mask_keys(path)) for name, path in dict.fromkeys(hits)]


PLATFORM_PATHS = ("tools/", "prompts/", "site/", "config/", ".github/", "agents/", "AGENTS.md", ".claude/agents/",
                  ".claude/hooks/", ".claude/rules/", ".claude/settings.json", "CLAUDE.md", ".opencode/", "opencode.jsonc")


def platform_files(staged: list[str]) -> list[str]:
    """The staged files that change how later fires behave. A fire may change
    them, and the branch merges unattended, so the change is always named."""
    return [p for p in staged if p.startswith(PLATFORM_PATHS)]


def _staged(root: Path) -> list[str]:
    return [ln for ln in sh(["git", "diff", "--cached", "--name-only"], root).stdout.splitlines() if ln]


def _deployment(root: Path) -> dict:
    """The profile's `deployment` block: site_url, main_branch, confirm."""
    import compose_prompts  # noqa: PLC0415
    return compose_prompts.deployment(root / "config" / "org-profile.yaml")


def _git(root: Path):
    """The git settings in force (tools/gitconf.py): the remotes, the main
    branch, the prefix of fire branches and who merges. The environment wins
    over the profile's block."""
    import gitconf  # noqa: PLC0415
    return gitconf.resolve(root, _deployment(root))


def on_main_branch(root: Path, branch: str) -> bool:
    """True on `main`, the configured main branch, the remote's default branch,
    or no branch. The last one catches a repository whose main branch has
    another name while the profile does not say so."""
    g = _git(root)
    if branch in ("main", g.main_branch, "HEAD", ""):
        return True
    ref = sh(["git", "symbolic-ref", "--quiet", "--short", g.ref("HEAD", push=True)], root)
    if ref.returncode == 0:
        return branch == ref.stdout.strip().removeprefix(f"{g.tracking(push=True)}/")
    # Not every checkout records it (the cloud container's does not): ask the remote.
    out = net(root, "ls-remote", "--symref", g.push_remote, "HEAD").stdout
    return f"ref: refs/heads/{branch}\tHEAD" in out.splitlines()


def _merging(root: Path) -> bool:
    return sh(["git", "rev-parse", "-q", "--verify", "MERGE_HEAD"], root).returncode == 0


def _first_line(p: subprocess.CompletedProcess) -> str:
    """What git says went wrong, with the files it lists, on one line."""
    lines = [ln.strip() for ln in (p.stderr or p.stdout or "").splitlines() if ln.strip()]
    return mask_keys(" ".join(lines[:4]))[:300] or f"exit {p.returncode}"


def sync(root: Path, branch: str) -> str:
    """Merge the main branch; state-file conflicts go to merge_state.py; anything
    it cannot prove sound aborts the merge (the branch is pushed as-is). The
    answer starts with `merged` only when a merge commit or a fast-forward
    brought new work. A merge git refuses to start (a changed file it would
    overwrite) has no conflict, so merge_state.py would find nothing to do:
    it is reported as not merged."""
    g = _git(root)
    main = g.name()
    got = net(root, "fetch", "--quiet", *g.fetch_args())
    if got.returncode != 0:
        return f"fetch failed: pushed without a sync ({_first_line(got)})"
    if g.split:
        # What the push remote holds is what "published" is measured against. A miss here costs nothing.
        net(root, "fetch", "--quiet", *g.fetch_args(push=True))
    before = sh(["git", "rev-parse", "HEAD"], root).stdout
    msg = f"sync: merge {main} into {branch} before publish"
    p = sh(["git", "merge", "--no-edit", "-m", msg, main], root)
    if p.returncode == 0:
        return "merged" if sh(["git", "rev-parse", "HEAD"], root).stdout != before else f"nothing new on {main}"
    if not _merging(root):
        return f"not merged: {_first_line(p)}"
    if tool(root, "merge_state.py", "resolve").returncode == 0:
        c = sh(["git", "commit", "-q", "-m",
                f"sync: merge {main} (state files merged structurally by tools/merge_state.py)"], root)
        if c.returncode == 0:
            return "merged (state files resolved by merge_state.py)"
        sh(["git", "merge", "--abort"], root)
        return f"not merged: the merge commit failed: {_first_line(c)}"
    sh(["git", "merge", "--abort"], root)
    return "unresolved conflicts: merge aborted, pushing the branch as-is"


MERGE_WAIT = 420
MERGE_STEP = 15


def await_merge(root: Path, branch: str, bound: float = MERGE_WAIT, step: int = MERGE_STEP) -> str:
    """Hold a push while the remote branch still carries an earlier push that
    auto-merge has not deleted. On 2026-12-25 a second push landed a
    minute after the first: the first merge run took both commits and deleted
    the branch, the second failed on the missing ref, and the deploy its
    failure triggered cancelled the one in flight, so the site went 20
    minutes without the run. A push in the window between the merge and the
    delete would lose its commit with the deleted branch. Past the bound (a
    merge that failed and left the branch) it pushes on, which re-runs the
    merge. Returns a note for the console, empty when nothing was held."""
    waited, end = 0, time.monotonic() + bound
    head = sh(["git", "rev-parse", "HEAD"], root).stdout.strip()
    while True:
        ls = net(root, "ls-remote", "--heads", _git(root).push_remote, branch,
                 limit=min(NET_MAX, max(10, end - time.monotonic())))
        if ls.returncode != 0:
            return ""  # the push itself reports the transport failure
        tip = ls.stdout.split()[0] if ls.stdout.strip() else ""
        if not tip or tip == head:
            return f"held {waited} s until the earlier push's merge had run" if waited else ""
        if waited + step > bound or time.monotonic() + step > end:
            return (f"the remote branch still holds an earlier push after {waited} s (a failed merge "
                    "leaves it): pushing on it, which runs the merge again")
        time.sleep(step)
        waited += step


def push(root: Path, branch: str, tries: int = 3, wait: int = 5, end: float | None = None) -> bool | None:
    """Up to `tries` pushes, all of it done by `end` (a time.monotonic value).
    None when a rule of GitHub refused it: the same commits never go through."""
    end = time.monotonic() + PUSH_MAX if end is None else end
    # confirm `none`: nobody promises a merge that deletes the branch, so there is nothing to wait for.
    # publish `merge`: the launcher merges after the session, so the earlier push stays until then.
    import gitconf  # noqa: PLC0415
    g = _git(root)
    named = not gitconf.is_address(g.push_remote)  # `-u` would write an address into .git/config
    note = "" if _deployment(root)["confirm"] == "none" or g.publish == "merge" else await_merge(
        root, branch, bound=min(MERGE_WAIT, max(0, end - time.monotonic() - NET_MAX)))
    if note:
        print(f"push: {note}")
    for attempt in range(1, tries + 1):
        left = end - time.monotonic()
        if attempt > 1 and left < 10:
            break
        p = net(root, "push", "-q", *(["-u"] if named else []), g.push_remote, branch, limit=min(UPLOAD_MAX, max(10, left)))
        if p.returncode == 0:
            if not named:  # git moves the remote-tracking ref of a named remote itself
                sh(["git", "update-ref", g.ref(branch, push=True), f"refs/heads/{branch}"], root)
            return True
        print(f"push: attempt {attempt} failed: {_first_line(p)}")
        if "GH013" in p.stderr or "rule violations" in p.stderr:
            # A rule refuses the same commits each time, and a new commit on top still carries what it refused
            print("push: a rule of GitHub refused these commits. What GitHub says:\n" + mask_keys(_tail(p.stderr, 25))
                  + "\npush: where it names a secret in a file, that is mostly a sample a page printed:\n"
                  f"  1. `git reset --soft {unpushed_base(root, branch)}` (keeps every file and stages it, the old commit "
                  f"stays readable as {sh(['git', 'rev-parse', '--short', 'HEAD'], root).stdout.strip()})\n"
                  "  2. write `[omitted]` in place of the string and `git add` the file. Refused twice for a file under "
                  "work/: delete that file, the run record must go out\n"
                  "  3. run `push`, and say so in the notes\n"
                  "Never open the address that would allow the secret")
            return None
        if attempt < tries and end - time.monotonic() > wait * attempt + 10:
            time.sleep(wait * attempt)
    return False


LINK_SKIP = "source-urls: skipped (--no-link-check)"


def gate_warnings(out: str) -> list[str]:
    """The WARNINGS block of the gate's summary, one line per warning."""
    lines, on = [], False
    for ln in out.splitlines():
        if ln.startswith("WARNINGS"):
            on = True
            continue
        if on:
            if ln.startswith("  - "):
                lines.append(ln[4:])
            elif ln.strip() and not ln.startswith("    "):
                break
    return lines


HISTORY_MAX = 45   # the triage history: one read of public records, then a file of some hundred kilobytes
BUILD_MAX = 420   # seconds before a site build counts as hung, below the 600 s of the call that waits for it
GATE_MAX = 480    # the same for the full gate, which runs beside the build


def start_build(root: Path):
    """The site build over the whole store, started beside the gate.
    The gate runs site/test_build.py, which builds synthetic entries only, so
    an entry that crashes the real build used to show first as a site that
    stopped updating. One build takes about 110 s on one core, so it runs
    side by side with the gate. None without a site/."""
    if not (root / "site" / "build.py").is_file():
        return None
    log = tempfile.TemporaryFile(mode="w+", encoding="utf-8")
    return subprocess.Popen([PY, "site/build.py"], cwd=root, stdout=log, stderr=subprocess.STDOUT,
                            text=True), log, time.monotonic()


def stop_build(build) -> None:
    if build and build[0].poll() is None:
        build[0].kill()
        build[0].wait()


def finish_build(build) -> tuple[int, str, list[str]]:
    """(exit code, output, warning lines) of a started build."""
    proc, log, t0 = build
    try:
        rc = proc.wait(timeout=max(1.0, BUILD_MAX - (time.monotonic() - t0)))
    except subprocess.TimeoutExpired:
        stop_build(build)
        rc = 124
    log.seek(0)
    out = log.read()
    warns, on = [], False
    for ln in out.splitlines():  # site/build.py prints them as `  · ...` under one heading
        if ln.startswith("SELF-CHECK WARNINGS"):
            on = True
        elif on and ln.startswith("  \u00b7 "):
            warns.append(ln[4:].strip())
        else:
            on = False
    return rc, out, warns


def large_work_files(root: Path, staged: list[str]) -> list[str]:
    """The staged files under work/ above 1 MB, mostly raw pages that belong in
    the ignored body cache. Named, never stopped: the repository keeps every
    committed byte for good."""
    sizes = [(p, (root / p).stat().st_size) for p in staged if p.startswith("work/") and (root / p).is_file()]
    return [f"{p} ({n / 1e6:.1f} MB)" for p, n in sizes if n > 1_000_000]


def write_history(root: Path, run_id: str) -> None:
    """The drops of the notes go into state/cve_history.jsonl before the gate, the build and the commit read it.
    Never a reason to stop a fire: what is missing here, the next `vuln.py history <run-id>` adds."""
    if not run_id.endswith("-intel") or not (root / "tools" / "vuln.py").is_file():
        return
    try:
        p = tool(root, "vuln.py", "history", run_id, timeout=HISTORY_MAX)
        said = _tail(p.stdout if p.returncode == 0 else p.stderr or p.stdout, 1)
        print(f"push: {said}" if p.returncode == 0 else f"push: the CVE history was not written, the publish goes on: {said}")
    except (subprocess.TimeoutExpired, OSError) as exc:
        print(f"push: the CVE history was not written, the publish goes on: {type(exc).__name__}")


def cmd_push(root: Path, run_id: str, message_file: str | None, skip_checks: bool = False,
             trailers: list[str] | None = None, accept_warnings: bool = False) -> int:
    end = time.monotonic() + PUSH_MAX
    branch = _branch(root)
    if on_main_branch(root, branch):
        print(f"push: on {branch or 'no branch'}: nothing committed. Work on a feature branch "
              f"(`git checkout -b {_git(root).branch_prefix}<name>`), this tool never pushes from the main branch")
        return 2
    write_history(root, run_id)
    if not skip_checks:
        rc = tool(root, "retro.py", "check", run_id)
        if rc.returncode != 0:
            print(f"push: retrospective check failed, nothing committed\n{_tail(rc.stdout + rc.stderr)}")
            return 1
        build = start_build(root)
        try:
            gate = tool(root, "check_run.py", run_id, timeout=GATE_MAX)
        except subprocess.TimeoutExpired:
            stop_build(build)
            print(f"push: the gate ran past {GATE_MAX} s and was stopped, nothing committed. Run "
                  f"`python3 tools/check_run.py {run_id}` alone to see which check hangs, then re-run push")
            return 1
        except BaseException:
            stop_build(build)
            raise
        if gate.returncode != 0:
            stop_build(build)
            print(f"push: gate exit {gate.returncode}, nothing committed\n{_tail(gate.stdout, 25)}")
            return 1
        warns, broken = gate_warnings(gate.stdout), ""
        if build:
            rc_build, out, build_warns = finish_build(build)
            if rc_build != 0:
                # a warning, not a stop: a site defect the fire did not cause
                # must never cost it its run record
                broken = (f"python3 site/build.py ran past {BUILD_MAX} s and was stopped" if rc_build == 124
                          else f"python3 site/build.py exit {rc_build}")
                print(f"push: {broken}\n{_tail(out, 15)}")
                warns.append(f"site build FAILED: {broken}. The site stops updating until it builds")
            warns += [f"site build: {w[:300]}" for w in build_warns]
        if warns and not accept_warnings:
            print(f"push: the gate passes with {len(warns)} warning(s), nothing committed: fix what this "
                  "fire caused and re-run, or re-run with --accept-warnings for one it cannot fix")
            print("\n".join(f"  - {w}" for w in warns))
            return 4
        if broken:
            print(f"push: the site build failed ({broken}) and the commit goes ahead (--accept-warnings): "
                  "say so in the notes, the site shows this run only once the build is fixed")
        print("push: retrospective" + (", full gate and site build" if build and not broken else " and full gate") + " pass"
              + (f" ({len(warns)} warning(s) accepted: name them in the notes)" if warns else ""))
    try:
        _stage(root, run_id)
        leaks, old = leaked_keys(root), leaked_in_commits(root)
    except RuntimeError as exc:
        print(f"push: {mask_keys(str(exc))}")
        return 2
    if leaks:
        print("push: the staged diff carries the value of a key variable, nothing committed: take it out of the "
              "file (`***` stands for a value in a file name: rename that file), re-run, and say so in the notes "
              "(the key itself was not published)")
        print("\n".join(f"  - {name} in {path}" for name, path in leaks))
        return 1
    if old:
        print("push: a commit of this branch that was never pushed carries the value of a key variable, nothing pushed. "
              f"Taking it out in a new commit is not enough. Run `git reset --soft {unpushed_base(root, branch)}`, which keeps "
              "every file and stages it, take the value out of the file, `git add` it, re-run, and say so in the notes. A value "
              "in a commit message is gone with the reset")
        print("\n".join(f"  - {name} in {path}" for name, path in old))
        return 1
    staged = _staged(root)
    platform = platform_files(staged)
    if platform:
        print("push: platform files in this commit: " + ", ".join(platform))
    large = large_work_files(root, staged)
    if large:
        print("push: over 1 MB under work/: " + ", ".join(large) + ". A raw page belongs in the ignored "
              "`bodies/` folder: the next fire leaves such a file out")
    if staged:
        if message_file:
            msg = Path(message_file).read_text(encoding="utf-8")
        else:
            sys.path.insert(0, str(root / "tools"))
            import run_record  # noqa: PLC0415
            msg = commit_message(run_id, run_record.facts(run_id), _load_record(root, run_id), platform)
        if trailers:
            msg = msg.rstrip("\n") + "\n\n" + "\n".join(trailers) + "\n"
        if mask_keys(msg) != msg:
            print("push: the commit message carries the value of a key variable, nothing committed: take it out and re-run")
            return 1
        c = subprocess.run(["git", "commit", "-q", "-F", "-"], cwd=root, input=msg,
                           capture_output=True, text=True)
        if c.returncode != 0:
            print(f"push: commit failed\n{_tail(c.stdout + c.stderr)}")
            return 2
        print(f"push: committed {len(staged)} path(s): {msg.splitlines()[0]}")
    else:
        print("push: nothing new to commit")
    left = [ln for ln in sh(["git", "diff", "--name-only"], root).stdout.splitlines()
            if ln.startswith(("tools/", "prompts/", "site/", "docs/", "agents/", "AGENTS.md", "CLAUDE.md", ".claude/agents/",
                              ".opencode/", "opencode.jsonc", "config/"))]
    if left:
        # The 2026-12-25 fire committed its fetch_source fix apart and
        # pushed it a minute after the run, which raced the merge
        print("push: changed but left out of the commit: " + ", ".join(left[:6])
              + (f" (+{len(left) - 6} more)" if len(left) > 6 else "")
              + ": a change this fire made goes in with `git add <path>` and `push` once more")
    state = sync(root, branch)
    print(f"push: sync {state}")
    if state.startswith("not merged"):
        print(f"push: the branch goes out without the newest {_git(root).main_branch}, so this gate did not "
              "see a concurrent fire's entries. The merge workflow still merges it. A file git names above is "
              "committed (`git add <path>`) or restored, then `push` once more syncs")
    if state.startswith("merged") and not skip_checks:
        try:
            post = tool(root, "check_run.py", run_id, "--no-link-check", timeout=max(30, end - time.monotonic() - 60))
        except subprocess.TimeoutExpired:
            print("push: no time left for the gate over the merged tree, committed and merged but not pushed: "
                  "re-run push, which gates the merged tree first")
            return 3
        # The re-check skips the link check on purpose (the full gate ran it before the
        # commit), so its own "skipped" line is no warning (the 2026-12-06 fire
        # reported "1 warning, not looked into", and it was that line).
        warns = [w for w in gate_warnings(post.stdout) if not w.startswith(LINK_SKIP)]
        print(f"push: post-sync gate exit {post.returncode}, {len(warns)} warning(s)"
              + ("" if post.returncode == 0 else
                 "\n" + _tail(post.stdout, 15) + "\npush: a concurrent fire changed what this one "
                 "published (guard #9): nothing pushed, the commit and the merge stay local. Fix it "
                 "(a duplicate is folded or referenced, a conflict re-deduped) and re-run push"))
        if post.returncode != 0:
            # A FAIL the merge brought in was printed and then pushed anyway.
            return 1
        if warns and post.returncode == 0:
            print("push: the post-sync gate warns: fix one this fire caused with a commit and a "
                  "second push, and leave one another run's files carry to the audit:")
            print("\n".join(f"  - {w}" for w in warns))
    done = push(root, branch, end=end)
    if done:
        print(f"push: pushed {branch} at {sh(['git', 'rev-parse', '--short', 'HEAD'], root).stdout.strip()}")
        return 0
    if done is None:
        print("push: not pushed, nothing is lost: do the three steps above. The same call alone is refused again")
        return 5
    print(f"push: not pushed, local commit kept at "
          f"{sh(['git', 'rev-parse', '--short', 'HEAD'], root).stdout.strip()}: re-run push")
    return 3


# --------------------------------------------------------------------------- notifications

def load_run(root: Path, run_id: str) -> dict:
    """The run record as the content model reads it, the body included."""
    sys.path.insert(0, str(ROOT / "site"))
    import content_model as cm  # noqa: PLC0415
    return cm.load_run_record(root / "runs" / run_date(run_id) / f"{run_id}.md", root)


def _base(root: Path, run_id: str) -> str:
    """The commit the store stood at before the fire, empty when unknown."""
    try:
        sha = (root / "work" / run_id / "base.sha").read_text(encoding="utf-8").strip()
    except OSError:
        sha = ""
    if not re.fullmatch(r"[0-9a-f]{7,40}", sha):
        rel = f"runs/{run_date(run_id)}/{run_id}.md"
        added = sh(["git", "log", "--diff-filter=A", "--format=%H", "-1", "--", rel], root).stdout.strip()
        sha = f"{added}^" if added else ""
    return sha


def critical_news(root: Path, run_id: str) -> list[tuple[dict, str]]:
    """[(entry, "new" | "raised")] of the critical entries this run published or
    raised to critical. An update on an entry that was critical already is no news
    for the channel."""
    sys.path.insert(0, str(ROOT / "site"))
    import content_model as cm  # noqa: PLC0415
    out, base = [], None
    for path in sorted((root / "entries").glob("*/*.md")):
        text = path.read_text(encoding="utf-8")
        if run_id not in text or not re.search(r"^priority:\s*[\"']?critical\b", text, re.M):
            continue
        entry = cm.load_entry(path, root)
        if entry.get("priority") != "critical":
            continue
        if str(entry.get("run_id") or "") == run_id:
            out.append((entry, "new"))
            continue
        # The record names the priority as moved. An entry another fire raised
        # in the same hours was only touched here, and that fire announces it.
        if not any(isinstance(u, dict) and str(u.get("run_id") or "") == run_id and "priority" in (u.get("fields") or [])
                   for u in entry.get("updates") or []):
            continue
        base = _base(root, run_id) if base is None else base
        old = sh(["git", "show", f"{base}:{path.relative_to(root).as_posix()}"], root) if base else None
        if old is None or old.returncode != 0 or not re.search(r"^priority:\s*[\"']?critical\b", old.stdout, re.M):
            out.append((entry, "raised"))
    return out


TITLE_MAX = 120   # characters of the title: a phone shows little of a long message, and the link comes last
DO_MAX = 140


NEWS_WORDS = {"new": "New critical finding", "raised": "Raised to critical"}


def notification_text(entry: dict, site: str, why: str = "new") -> str:
    """One line: what, what to do, where. Only fields the gate has already held
    to the no-indicator rule go in. The operator reads it as it stands, so it
    says in words what `critical_news` found and carries no mark of the tool."""
    def cut(text, limit: int) -> str:
        s = " ".join(str(text or "").split())
        s = s if len(s) <= limit else s[:limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:") + "\u2026"
        return s if s.endswith((".", "!", "?", "\u2026")) else s + "."
    ia = entry.get("immediate_action") if isinstance(entry.get("immediate_action"), dict) else {}
    do = ia.get("title") or next(iter(entry.get("actions") or []), "")
    where = f"{site.rstrip('/')}/entries/{entry['id']}/" if site else f"entries/{entry['id']}.md"
    return f"{NEWS_WORDS[why]}: {cut(entry.get('title'), TITLE_MAX)} " + (f"Do now: {cut(do, DO_MAX)} " if do else "") + where


NOTIFY_OFF = "the notification channel is not in use (`deployment.notify` in config/org-profile.yaml is empty)"


def notify_channel(root: Path) -> str:
    """The channel `deployment.notify` names, "" while none is in use (operator decision of
    2026-12-27). A profile that cannot be read names none:
    `compose_prompts.py --check` reports it."""
    import compose_prompts  # noqa: PLC0415
    try:
        dep = compose_prompts._parse_config(root / "config" / "org-profile.yaml").get("deployment")
    except (compose_prompts.ProfileError, OSError):
        return ""
    return str((dep if isinstance(dep, dict) else {}).get("notify") or "").strip()


def announce(root: Path, run_id: str) -> str:
    """What this run has to notify, as the text `live` prints. Each finding is
    written into the record as `owed` first, so a fire that stops here still
    leaves a trace. A defect in here never costs the fire its publish status."""
    try:
        if not notify_channel(root):
            return f"live: {NOTIFY_OFF}: nothing to send or to record"
        rec = load_run(root, run_id)
        done = {str(n.get("about")) for n in rec.get("publish_notifications") or []
                if isinstance(n, dict) and n.get("outcome") != "owed"}
        news = critical_news(root, run_id)
        due = [(e, why) for e, why in news if e["id"] not in done]
        if not due:
            return ("live: nothing left to notify: every critical finding of this run has its outcome on record" if news else
                    "live: nothing to notify: this run published no new and no newly raised critical finding")
        p = tool(root, "run_record.py", "notify", run_id, *[x for e, _ in due for x in ("--owed", e["id"])])
        # The hint stands above the heading: below it, it read as one more text to send.
        lines = ["live: this run is not on main yet, so a link below does not open until the merge. "
                 "Not part of a text to send."] if rec.get("publish_status") == "pending" else []
        lines += [f"live: {len(due)} critical finding(s) to notify (AGENTS.md, Operator notification policy). "
                  "Send each finding line as it stands with the PushNotification tool:"]
        site = _deployment(root)["site_url"]
        lines += [f"  {notification_text(e, site, why)}" for e, why in due]
        lines += ["then record what happened in one call (it commits and pushes, give it `timeout: 600000`):",
                  f"  python3 tools/publish_run.py {run_id} notified " + " ".join(f"--sent {e['id']}" for e, _ in due),
                  "  A text not sent: `--withheld <id> \"<reason>\"` or `--failed <id> \"<reason>\"` in place of its --sent."]
        if p.returncode != 0:
            lines.append(f"  (not written as owed: {_tail(p.stderr or p.stdout, 2)})")
        return "\n".join(lines)
    except Exception as exc:  # noqa: BLE001
        return (f"live: the notification text could not be computed ({type(exc).__name__}: {exc}). Look for a new "
                f"critical entry of this run yourself, and record the outcome with `publish_run.py {run_id} notified`")


def _git_marker(root: Path, name: str) -> Path:
    """A file in the git directory: never staged, never a dirty tree."""
    gp = sh(["git", "rev-parse", "--git-path", name], root).stdout.strip()
    return (root / gp) if gp else root / ".git" / name


def cmd_notified(root: Path, run_id: str, a: argparse.Namespace) -> int:
    """Record what became of the notifications, then commit and push the record
    alone. Like the publish status, this is an amendment by the fire itself."""
    if not notify_channel(root):
        print(f"notified: {NOTIFY_OFF}: nothing recorded, nothing to do")
        return 0
    end = time.monotonic() + PUSH_MAX
    branch = _branch(root)
    if on_main_branch(root, branch):
        print(f"notified: on {branch or 'no branch'}: nothing recorded. Go back to the feature branch of the run")
        return 2
    if any(mask_keys(why) != why for _, why in a.withheld + a.failed):
        print("notified: a reason carries the value of a key variable, nothing recorded: say it without the value")
        return 2
    # A call that wrote its rows and did not reach the remote is made again as it
    # was. Its rows stand then, and a message about the pipeline would get a second.
    call, marker = json.dumps([a.sent, a.withheld, a.failed]), _git_marker(root, f"ctipilot-notified-{run_id}")
    if marker.exists() and marker.read_text(encoding="utf-8") == call:
        print("notified: the same call again, its rows are on the record")
    else:
        p = tool(root, "run_record.py", "notify", run_id, *[x for eid in a.sent for x in ("--sent", eid)],
                 *[x for how in ("withheld", "failed") for row in getattr(a, how) for x in (f"--{how}", *row)])
        print(_tail(p.stdout + p.stderr, 6))
        if p.returncode != 0:
            return 2
        marker.write_text(call, encoding="utf-8")
    rel = f"runs/{run_date(run_id)}/{run_id}.md"
    sh(["git", "add", rel], root)
    if sh(["git", "diff", "--cached", "--quiet", "--", rel], root).returncode != 0:
        c = sh(["git", "commit", "-q", "-m", f"run: {run_id} notifications", "--", rel], root)
        if c.returncode != 0:
            print(f"notified: commit failed\n{_tail(c.stdout + c.stderr)}")
            return 2
    if push(root, branch, end=end):
        marker.unlink(missing_ok=True)
        print("notified: recorded and pushed")
        return 0
    print("notified: recorded and committed, not pushed: run the same call once more, after the steps above where a rule refused it")
    return 3


# --------------------------------------------------------------------------- live

def cmd_live(root: Path, run_id: str, deadline: int) -> int:
    """Poll main, then the site. The first call is provisional: when
    the record or the rebuild has not landed by its deadline it writes
    nothing and exits 3, and the second call is final and amends the record.
    On 2026-12-02 the merge alone took 8 minutes and a fire's one 8-minute
    poll recorded `main-only` for a run the site carried a minute later."""
    end = time.monotonic() + max(LIVE_MAX, deadline + LIVE_MAX - 540)
    branch = _branch(root)
    if on_main_branch(root, branch):
        print(f"live: on {branch or 'no branch'}: nothing polled or committed. Go back to the feature branch of the run")
        return 2
    marker = _git_marker(root, f"ctipilot-publish-{run_id}")
    first = not marker.exists()
    # what the calls above took comes off the poll, so the amendment push keeps its share
    poll = max(1, min(deadline, int(end - time.monotonic() - (LIVE_MAX - 540))))
    try:
        p = tool(root, "run_record.py", "publish", run_id, "--deadline-seconds", str(poll),
                 *(["--provisional"] if first else []), timeout=poll + 20)
    except subprocess.TimeoutExpired:
        p = subprocess.CompletedProcess([], 3 if first else 1, "", f"live: the poll did not end within {poll + 20} s "
                                        "and was stopped" + ("" if first else ", the record stays 'pending'"))
    print(_tail(p.stdout + p.stderr, 3))
    if first and p.returncode == 3:
        marker.write_text("first poll missed\n", encoding="utf-8")
        print("live: not landed yet, call `publish_run.py <run-id> live` once more (that call is final)")
        return 3
    rel = f"runs/{run_date(run_id)}/{run_id}.md"
    notice = announce(root, run_id)  # before the commit, so the amendment carries what is owed
    sh(["git", "add", rel], root)
    if _staged(root):
        sh(["git", "commit", "-q", "-m", f"run: {run_id} publish-status"], root)
        ok = push(root, branch, tries=2, end=end)
        print("live: publish-status amendment " + ("pushed" if ok else
              "push failed: the record stays 'pending' on main (operator signal)"))
    # What the § Output block needs, so the fire runs no `git log` after
    added = sh(["git", "log", "--diff-filter=A", "--format=%h", "-1", "--", rel], root).stdout.strip()
    dirty = bool(sh(["git", "status", "--porcelain"], root).stdout.strip())
    print(f"live: run commit {added or 'not found'} · working tree {'dirty' if dirty else 'clean'}")
    print(notice)
    return 0 if p.returncode == 0 else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("run_id")
    ap.add_argument("step", choices=["close", "push", "live", "notified"])
    ap.add_argument("--message-file", help="push: use this commit message instead of the generated one")
    ap.add_argument("--trailer", action="append", default=[],
                    help="push: a line appended after the message (the harness's attribution lines), repeatable")
    ap.add_argument("--accept-warnings", action="store_true",
                    help="push: commit although the gate warns (a warning this fire cannot fix)")
    ap.add_argument("--deadline-seconds", type=int, default=540,
                    help="live: the poll bound of one call (default 540 s, inside one 10-minute Bash call). "
                         "A first call that misses exits 3: call once more, the second call is final")
    import run_record  # noqa: PLC0415
    run_record.notification_options(ap.add_argument_group("notified"))
    ap.add_argument("--root", default=str(ROOT), help=argparse.SUPPRESS)
    ap.add_argument("--skip-checks", action="store_true", help=argparse.SUPPRESS)  # tests only
    a = ap.parse_args(argv)
    root = Path(a.root).resolve()
    run_date(a.run_id)
    import gitconf  # noqa: PLC0415
    try:
        gitconf.apply_identity(_git(root))
    except gitconf.GitConfError as exc:
        print(f"publish_run: {exc}", file=sys.stderr)
        return 2
    if a.step == "close":
        return cmd_close(root, a.run_id)
    if a.step == "push":
        return cmd_push(root, a.run_id, a.message_file, a.skip_checks, a.trailer, a.accept_warnings)
    if a.step == "notified":
        return cmd_notified(root, a.run_id, a)
    return cmd_live(root, a.run_id, a.deadline_seconds)


if __name__ == "__main__":
    sys.exit(main())

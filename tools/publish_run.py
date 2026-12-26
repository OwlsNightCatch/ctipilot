#!/usr/bin/env python3
"""Close, commit, publish and confirm one fire in three commands (v4.44).

    python3 tools/publish_run.py <run-id> close   # Phase 6 step 0: counters, clock, facts, page trace,
                                                 # revision snapshot, measured token use,
                                                 # retrospective template
    python3 tools/publish_run.py <run-id> push    # retro check + full gate, stage the fire's paths,
                                                 # commit (message generated from disk), sync, push
    python3 tools/publish_run.py <run-id> live    # Phase 7: poll main and the site, amend
                                                 # publish_status, commit and push the amendment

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
the lines the staged diff adds with the container's own key variables (exact
values) and stops on a hit. It prints the variable and the file, never the
value. It also names the platform files (tools, prompts, site, config, agent
setup) a commit carries.

`push` builds the whole site beside the gate (v4.157), and a build that
fails commits nothing.

The gate's warnings stop `push` too (exit 4, nothing committed): the
zero-warning discipline has a fire fix every warning it caused before it
commits. A warning the fire cannot fix (its own telemetry facts, which the
audit settles) is accepted with `--accept-warnings`, after reading it.

Exit codes: 0 done, 1 the gate, the retro check or the key check failed (nothing committed:
fix and re-run), 2 usage or repository state, 3 committed but not pushed
(re-run `push`, which skips the commit when nothing is staged), 4 the gate
passes with warnings (nothing committed: fix them, or re-run with
`--accept-warnings`).
"""
from __future__ import annotations

import argparse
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
               "state/cve_stream.json", "state/vuln",  # the second only where the profile names products
               ".claude/memory"]  # a path that does not exist yet is left out


def sh(cmd: list[str], root: Path, capture: bool = True, timeout: int | None = None):
    return subprocess.run(cmd, cwd=root, capture_output=capture, text=True, timeout=timeout)


def tool(root: Path, name: str, *args: str, timeout: int | None = None):
    return sh([PY, str(root / "tools" / name), *args], root, timeout=timeout)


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
    # v4.64: the candidates that earned promotion flip here, not by hand in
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
    usage = tool(root, "session_usage.py", run_id, "--write")  # v4.45: before the retro, whose facts carry it
    retro = tool(root, "retro.py", "template", run_id)
    print(_tail(facts.stdout, 40) if facts.returncode == 0 else f"close: facts failed\n{_tail(facts.stderr)}")
    print(f"close: bodies.tsv {'kept (fuller than this container cache)' if kept else 'written' if man.returncode == 0 else 'NOT written: ' + _tail(man.stderr, 2)}"
          f" · revision snapshot {'ok' if snap.returncode == 0 else 'failed: ' + _tail(snap.stderr, 2)}")
    print(_tail(usage.stdout, 14) if usage.returncode == 0 else f"close: usage not measured: {_tail(usage.stderr, 2)}")
    print(f"close: {_tail(promo.stdout, 1)}" if promo.returncode == 0
          else f"close: promotion not applied: {_tail(promo.stderr, 2)}")
    print(_tail(retro.stdout + retro.stderr, 4))
    if retro.returncode == 0:
        # v4.50: the template whole, so answering it needs no read-back call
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


def _stage(root: Path, run_id: str) -> list[str]:
    date = run_date(run_id)
    paths = [f"entries/{date}", f"runs/{date}", f"retros/{date}", f"work/{run_id}", *FIXED_PATHS]
    present = [p for p in paths if (root / p).exists()]
    # v4.87: a new entry in another day's folder (a fire past midnight files it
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
    values = {part.encode(): name for part, name in _key_values().items()}
    if not values:
        return []
    diff = subprocess.run(["git", "-c", "core.quotepath=off", "diff", "--cached", "--text", "--no-color", "--no-ext-diff",
                           "--no-textconv", "--no-renames", "-U0"], cwd=root, capture_output=True)
    if diff.returncode != 0:
        raise RuntimeError(f"git diff --cached failed: {_tail(diff.stderr.decode('utf-8', 'replace'), 4)}")
    hits, path, header = [], "?", False
    for line in diff.stdout.split(b"\n"):
        if line.startswith(b"diff --git "):
            header, path = True, line.split(b" b/", 1)[-1].decode("utf-8", "replace")
        elif line.startswith(b"@@"):
            header = False
        if (header and line.startswith(b"diff --git ")) or (not header and line.startswith(b"+")):
            hits += [(name, path) for v, name in values.items() if v in line]
    return [(name, mask_keys(path)) for name, path in dict.fromkeys(hits)]


PLATFORM_PATHS = ("tools/", "prompts/", "site/", "config/", ".github/", ".claude/agents/", ".claude/hooks/",
                  ".claude/rules/", ".claude/settings.json", "CLAUDE.md")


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


def on_main_branch(root: Path, branch: str) -> bool:
    """True on `main`, the configured main branch, the remote's default branch,
    or no branch. The last one catches a repository whose main branch has
    another name while the profile does not say so."""
    if branch in ("main", _deployment(root)["main_branch"], "HEAD", ""):
        return True
    ref = sh(["git", "symbolic-ref", "--quiet", "--short", "refs/remotes/origin/HEAD"], root)
    if ref.returncode == 0:
        return branch == ref.stdout.strip().removeprefix("origin/")
    # Not every checkout records it (the cloud container's does not): ask the remote.
    try:
        out = sh(["git", "ls-remote", "--symref", "origin", "HEAD"], root, timeout=60).stdout
    except subprocess.TimeoutExpired:
        return False
    return f"ref: refs/heads/{branch}\tHEAD" in out.splitlines()


def sync(root: Path, branch: str) -> str:
    """Merge the main branch; state-file conflicts go to merge_state.py; anything
    it cannot prove sound aborts the merge (the branch is pushed as-is)."""
    main = _deployment(root)["main_branch"]
    if sh(["git", "fetch", "--quiet", "origin", main], root).returncode != 0:
        return "fetch failed: pushed without a sync"
    msg = f"sync: merge origin/{main} into {branch} before publish"
    if sh(["git", "merge", "--no-edit", "-m", msg, f"origin/{main}"], root).returncode == 0:
        return "merged"
    if tool(root, "merge_state.py", "resolve").returncode == 0:
        sh(["git", "commit", "-q", "-m",
            f"sync: merge origin/{main} (state files merged structurally by tools/merge_state.py)"], root)
        return "merged (state files resolved by merge_state.py)"
    sh(["git", "merge", "--abort"], root)
    return "unresolved conflicts: merge aborted, pushing the branch as-is"


MERGE_WAIT = 420
MERGE_STEP = 15


def await_merge(root: Path, branch: str, bound: int = MERGE_WAIT, step: int = MERGE_STEP) -> str:
    """Hold a push while the remote branch still carries an earlier push that
    auto-merge has not deleted (v4.154). On 2026-12-25 a second push landed a
    minute after the first: the first merge run took both commits and deleted
    the branch, the second failed on the missing ref, and the deploy its
    failure triggered cancelled the one in flight, so the site went 20
    minutes without the run. A push in the window between the merge and the
    delete would lose its commit with the deleted branch. Past the bound (a
    merge that failed and left the branch) it pushes on, which re-runs the
    merge. Returns a note for the console, empty when nothing was held."""
    waited = 0
    head = sh(["git", "rev-parse", "HEAD"], root).stdout.strip()
    while True:
        ls = sh(["git", "ls-remote", "--heads", "origin", branch], root)
        if ls.returncode != 0:
            return ""  # the push itself reports the transport failure
        tip = ls.stdout.split()[0] if ls.stdout.strip() else ""
        if not tip or tip == head:
            return f"held {waited} s until the earlier push's merge had run" if waited else ""
        if waited >= bound:
            return (f"the remote branch still holds an earlier push after {waited} s (a failed merge "
                    "leaves it): pushing on it, which runs the merge again")
        time.sleep(step)
        waited += step


def push(root: Path, branch: str, tries: int = 3, wait: int = 5) -> bool:
    # confirm `none`: nobody promises a merge that deletes the branch, so there is nothing to wait for
    note = "" if _deployment(root)["confirm"] == "none" else await_merge(root, branch)
    if note:
        print(f"push: {note}")
    for attempt in range(1, tries + 1):
        if sh(["git", "push", "-q", "-u", "origin", branch], root).returncode == 0:
            return True
        if attempt < tries:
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


BUILD_MAX = 420   # seconds before a site build counts as hung, below the 600 s of the call that waits for it


def start_build(root: Path):
    """The site build over the whole store, started beside the gate (v4.157).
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


def cmd_push(root: Path, run_id: str, message_file: str | None, skip_checks: bool = False,
             trailers: list[str] | None = None, accept_warnings: bool = False) -> int:
    branch = _branch(root)
    if on_main_branch(root, branch):
        print(f"push: on {branch or 'no branch'}: nothing committed. Work on a feature branch "
              "(`git checkout -b claude/<name>`), this tool never pushes from the main branch")
        return 2
    if not skip_checks:
        rc = tool(root, "retro.py", "check", run_id)
        if rc.returncode != 0:
            print(f"push: retrospective check failed, nothing committed\n{_tail(rc.stdout + rc.stderr)}")
            return 1
        build = start_build(root)
        try:
            gate = tool(root, "check_run.py", run_id)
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
        leaks = leaked_keys(root)
    except RuntimeError as exc:
        print(f"push: {mask_keys(str(exc))}")
        return 2
    if leaks:
        print("push: the staged diff carries the value of a key variable, nothing committed: take it out of the "
              "file (`***` stands for a value in a file name: rename that file), re-run, and say so in the notes "
              "(the key itself was not published)")
        print("\n".join(f"  - {name} in {path}" for name, path in leaks))
        return 1
    staged = _staged(root)
    platform = platform_files(staged)
    if platform:
        print("push: platform files in this commit: " + ", ".join(platform))
    if staged:
        if message_file:
            msg = Path(message_file).read_text(encoding="utf-8")
        else:
            sys.path.insert(0, str(root / "tools"))
            import run_record  # noqa: PLC0415
            msg = commit_message(run_id, run_record.facts(run_id), _load_record(root, run_id), platform)
        if trailers:
            msg = msg.rstrip("\n") + "\n\n" + "\n".join(trailers) + "\n"
        c = subprocess.run(["git", "commit", "-q", "-F", "-"], cwd=root, input=msg,
                           capture_output=True, text=True)
        if c.returncode != 0:
            print(f"push: commit failed\n{_tail(c.stdout + c.stderr)}")
            return 2
        print(f"push: committed {len(staged)} path(s): {msg.splitlines()[0]}")
    else:
        print("push: nothing new to commit")
    left = [ln for ln in sh(["git", "diff", "--name-only"], root).stdout.splitlines()
            if ln.startswith(("tools/", "prompts/", "site/", "docs/", ".claude/agents/", "config/"))]
    if left:
        # v4.154: the 2026-12-25 fire committed its fetch_source fix apart and
        # pushed it a minute after the run, which raced the merge
        print("push: changed but left out of the commit: " + ", ".join(left[:6])
              + (f" (+{len(left) - 6} more)" if len(left) > 6 else "")
              + ": a change this fire made goes in with `git add <path>` and `push` once more")
    state = sync(root, branch)
    print(f"push: sync {state}")
    if state.startswith("merged") and not skip_checks:
        post = tool(root, "check_run.py", run_id, "--no-link-check")
        # The re-check skips the link check on purpose (the full gate ran it before the
        # commit), so its own "skipped" line is no warning (v4.67: the 2026-12-06 fire
        # reported "1 warning, not looked into", and it was that line).
        warns = [w for w in gate_warnings(post.stdout) if not w.startswith(LINK_SKIP)]
        print(f"push: post-sync gate exit {post.returncode}, {len(warns)} warning(s)"
              + ("" if post.returncode == 0 else
                 "\n" + _tail(post.stdout, 15) + "\npush: a concurrent fire changed what this one "
                 "published (guard #9): nothing pushed, the commit and the merge stay local. Fix it "
                 "(a duplicate is folded or referenced, a conflict re-deduped) and re-run push"))
        if post.returncode != 0:
            # v4.87: a FAIL the merge brought in was printed and then pushed anyway.
            return 1
        if warns and post.returncode == 0:
            print("push: the post-sync gate warns: fix one this fire caused with a commit and a "
                  "second push, and leave one another run's files carry to the audit:")
            print("\n".join(f"  - {w}" for w in warns))
    if push(root, branch):
        print(f"push: pushed {branch} at {sh(['git', 'rev-parse', '--short', 'HEAD'], root).stdout.strip()}")
        return 0
    print(f"push: failed after 3 attempts, local commit kept at "
          f"{sh(['git', 'rev-parse', '--short', 'HEAD'], root).stdout.strip()}: re-run push")
    return 3


# --------------------------------------------------------------------------- live

def cmd_live(root: Path, run_id: str, deadline: int) -> int:
    """Poll main, then the site. The first call is provisional (v4.47): when
    the record or the rebuild has not landed by its deadline it writes
    nothing and exits 3, and the second call is final and amends the record.
    On 2026-12-02 the merge alone took 8 minutes and a fire's one 8-minute
    poll recorded `main-only` for a run the site carried a minute later."""
    branch = _branch(root)
    if on_main_branch(root, branch):
        print(f"live: on {branch or 'no branch'}: nothing polled or committed. Go back to the feature branch of the run")
        return 2
    # The marker sits in the git directory: never staged, never a dirty tree.
    gp = sh(["git", "rev-parse", "--git-path", f"ctipilot-publish-{run_id}"], root).stdout.strip()
    marker = (root / gp) if gp else root / ".git" / f"ctipilot-publish-{run_id}"
    first = not marker.exists()
    p = tool(root, "run_record.py", "publish", run_id, "--deadline-seconds", str(deadline),
             *(["--provisional"] if first else []), timeout=deadline + 120)
    print(_tail(p.stdout + p.stderr, 3))
    if first and p.returncode == 3:
        marker.write_text("first poll missed\n", encoding="utf-8")
        print("live: not landed yet, call `publish_run.py <run-id> live` once more (that call is final)")
        return 3
    rel = f"runs/{run_date(run_id)}/{run_id}.md"
    sh(["git", "add", rel], root)
    if _staged(root):
        sh(["git", "commit", "-q", "-m", f"run: {run_id} publish-status"], root)
        ok = push(root, branch, tries=2)
        print("live: publish-status amendment " + ("pushed" if ok else
              "push failed: the record stays 'pending' on main (operator signal)"))
    # v4.50: what the § Output block needs, so the fire runs no `git log` after
    added = sh(["git", "log", "--diff-filter=A", "--format=%h", "-1", "--", rel], root).stdout.strip()
    dirty = bool(sh(["git", "status", "--porcelain"], root).stdout.strip())
    print(f"live: run commit {added or 'not found'} · working tree {'dirty' if dirty else 'clean'}")
    return 0 if p.returncode == 0 else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("run_id")
    ap.add_argument("step", choices=["close", "push", "live"])
    ap.add_argument("--message-file", help="push: use this commit message instead of the generated one")
    ap.add_argument("--trailer", action="append", default=[],
                    help="push: a line appended after the message (the harness's attribution lines), repeatable")
    ap.add_argument("--accept-warnings", action="store_true",
                    help="push: commit although the gate warns (a warning this fire cannot fix)")
    ap.add_argument("--deadline-seconds", type=int, default=540,
                    help="live: the poll bound of one call (default 540 s, inside one 10-minute Bash call). "
                         "A first call that misses exits 3: call once more, the second call is final")
    ap.add_argument("--root", default=str(ROOT), help=argparse.SUPPRESS)
    ap.add_argument("--skip-checks", action="store_true", help=argparse.SUPPRESS)  # tests only
    a = ap.parse_args(argv)
    root = Path(a.root).resolve()
    run_date(a.run_id)
    if a.step == "close":
        return cmd_close(root, a.run_id)
    if a.step == "push":
        return cmd_push(root, a.run_id, a.message_file, a.skip_checks, a.trailer, a.accept_warnings)
    return cmd_live(root, a.run_id, a.deadline_seconds)


if __name__ == "__main__":
    sys.exit(main())

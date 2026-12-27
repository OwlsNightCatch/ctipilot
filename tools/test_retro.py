#!/usr/bin/env python3
"""Offline self-test for tools/retro.py.

    python3 tools/test_retro.py
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import shutil
import sys
import json
import tempfile
from datetime import datetime, timezone
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("retro_under_test", _HERE / "retro.py")
rt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rt)
cm = rt.cm

RUN = "2026-12-03T0355Z-intel"
USAGE = """Claude Code usage report (2026-12-02T12:40:54.062Z)
Session:
- Sonnet 5.5: 278 in / 151.7K out / 38.1M cache read / 444K cache write
- Cost: $25.52 | API 97m | Wall 37m
Plan limits: session-0: 4% weekly_all-1: 21%
67 web searches · Sonnet 96% · Haiku 4% · cache hit 99%
cti-research Subagent 53% · cti-verification Subagent 17%
"""


@contextlib.contextmanager
def store():
    root = Path(tempfile.mkdtemp())
    (root / "runs" / "2026-12-03").mkdir(parents=True)
    work = root / "work" / RUN
    work.mkdir(parents=True)
    fm = {"run_id": RUN, "kind": "intel", "prompt_version": "v4.30", "date": "2026-12-03",
          "duration_seconds": 3420, "window_hours": 24, "gap_hours": 7.7,
          "entries_published": 2, "entries_updated": 3, "verification_iterations": 2,
          "verification_residual_count": 0,
          "sub_agents": {"S1": {"duration_seconds": 1153, "subagent_tokens": 346974, "tool_uses": 120,
                                "items_returned": 5, "telemetry": {"websearch_calls": 11}}},
          "verification": {"iterations": [{"n": 1, "role": "first", "duration_seconds": 550,
                                           "subagent_tokens": 289478, "verdict": "CLEAN",
                                           "claims_in_scope": 87, "shards": 1}]},
          "probe": {"probed": 157, "new": 86, "quiet": ["a", "b"], "failed": ["c"]}}
    (root / "runs" / "2026-12-03" / f"{RUN}.md").write_text(cm.compose_frontmatter_doc(fm, "notes"),
                                                             encoding="utf-8")
    (work / "gate.log").write_text("=== check_run.py x --pre-verify\nPASS\n=== check_run.py x\n",
                                   encoding="utf-8")
    (work / "revisions.json").write_text(json.dumps(
        {"pages": 87, "changed": [{"url": "u"}], "seeded": [], "unreadable": [{"url": "v"}]}),
        encoding="utf-8")
    (work / "findings.S1.yaml").write_text(
        "domain: S1\nitems: []\nretro:\n  friction: the coverage brief is read whole\n"
        "  cost: 31 web searches on one backlog row\n", encoding="utf-8")
    (work / "verification.iter1.md").write_text(
        "# Verification\n\n## Verdict\n\nCLEAN\n\n## Retro\n\nThe scope file took two reads.\n",
        encoding="utf-8")
    saved = rt.ROOT
    rt.ROOT = root
    try:
        yield root
    finally:
        rt.ROOT = saved
        shutil.rmtree(root)


def call(*argv: str) -> tuple[int, str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = rt.main(list(argv))
    return rc, out.getvalue() + err.getvalue()


def fill(root: Path, suggestions: list | None = None) -> Path:
    path = rt.retro_path(RUN)
    fm, body = rt.load(path)
    body = body.replace(rt.PLACEHOLDER, "None.")
    fm["suggestions"] = suggestions if suggestions is not None else [
        {"id": "R1", "area": "research", "target": "tools/plan_sweep.py",
         "problem": "dropped items are re-triaged every fire", "evidence": "findings.S1.yaml bsi-de row",
         "proposal": "mark items earlier fires dropped", "effect": "tokens", "confidence": "medium"},
        {"id": "R2", "area": "verification", "target": "tools/claim_ledger.py",
         "problem": "scope file read twice", "evidence": "verification.iter1.md", "proposal": "compact scope",
         "effect": ["tokens", "time"], "confidence": "high", "from": "verify.iter1"}]
    path.write_text(cm.compose_frontmatter_doc(fm, body), encoding="utf-8")
    return path


def test_template_generates_facts_and_folds_subagent_notes():
    with store():
        rc, out = call("template", RUN)
        assert rc == 0, out
        fm, body = rt.load(rt.retro_path(RUN))
        f = fm["facts"]
        assert f["duration_minutes"] == 57.0 and f["gate_runs"] == 2, f
        assert f["subagent_tokens_total"] == 346974 + 289478, f
        assert f["probe"] == {"probed": 157, "new": 86, "quiet": 2, "failed": 1}, f
        assert f["revision_watch"] == {"pages": 87, "changed": 1, "seeded": 0, "unreadable": 1}, f
        assert {a["name"] for a in f["agents"]} == {"S1", "verify.iter1"}, f
        assert "coverage brief is read whole" in body and "scope file took two reads" in body, body
        rc, out = call("template", RUN)
        assert rc == 2 and "exists" in out, out


def test_unanswered_sections_fail_check():
    with store():
        call("template", RUN)
        errors, _ = rt.check_file(rt.retro_path(RUN))
        assert sum("unanswered" in e for e in errors) == len(rt.SECTIONS), errors


def test_filled_retro_passes_check():
    with store() as root:
        call("template", RUN)
        fill(root)
        errors, drift = rt.check_file(rt.retro_path(RUN))
        assert errors == [] and drift == [], (errors, drift)
        rc, out = call("check", RUN)
        assert rc == 0 and "ok" in out, out


def test_malformed_suggestions_are_named():
    with store() as root:
        call("template", RUN)
        fill(root, [{"id": "R1", "area": "vibes", "target": "x", "problem": "p", "evidence": "",
                     "proposal": "q", "effect": "speed", "confidence": "sure", "extra": 1},
                    {"id": "R1", "area": "gate", "target": "x", "problem": "p", "evidence": "e",
                     "proposal": "q", "effect": "time", "confidence": "low"}])
        errors, _ = rt.check_file(rt.retro_path(RUN))
        text = "\n".join(errors)
        for needle in ("area 'vibes'", "`evidence` empty", "effect speed", "confidence 'sure'",
                       "unknown key(s) extra", "duplicate id"):
            assert needle in text, (needle, errors)


def test_suggestions_left_in_the_body_fail_check():
    # v4.65: the 2026-12-04 03:55Z retro appended its suggestions below the
    # body, so digest and dispose saw none
    with store() as root:
        call("template", RUN)
        path = fill(root, [])
        path.write_text(path.read_text(encoding="utf-8") + "\nsuggestions:\n  - id: R1\n    area: gate\n",
                        encoding="utf-8")
        errors, _ = rt.check_file(path)
        assert any("suggestions written in the body" in e for e in errors), errors


def test_facts_drift_is_reported_and_refresh_clears_it():
    with store() as root:
        call("template", RUN)
        fill(root)
        rec = root / "runs" / "2026-12-03" / f"{RUN}.md"
        rec.write_text(rec.read_text(encoding="utf-8").replace("entries_published: 2", "entries_published: 1"),
                       encoding="utf-8")
        _, drift = rt.check_file(rt.retro_path(RUN))
        assert drift and "entries_published" in drift[0], drift
        call("refresh", RUN)
        errors, drift = rt.check_file(rt.retro_path(RUN))
        assert errors == [] and drift == [], (errors, drift)


def test_a_later_gate_run_is_no_drift():
    with store() as root:
        call("template", RUN)
        fill(root)
        log = root / "work" / RUN / "gate.log"
        log.write_text(log.read_text(encoding="utf-8") + "=== check_run.py x (the final gate)\n",
                       encoding="utf-8")
        errors, drift = rt.check_file(rt.retro_path(RUN))
        assert errors == [] and drift == [], (errors, drift)


def test_measured_usage_is_in_the_facts_and_a_later_measurement_is_no_drift():
    usage = {"totals": {"calls": 310, "cache_read": 81_000_000, "cache_write": 2_000_000, "output": 400_000,
                        "compactions": 0, "cost_usd_est": 18.4},
             "agents": [{"name": "main", "calls": 90, "single_tool_share": 0.9, "peak": 400_000,
                         "cache_read": 30_000_000, "cost_usd_est": 7.1,
                         "heavy": [{"what": "Bash: Read the whole findings file (cat x)", "chars": 9000,
                                    "later_calls": 60, "token_reads_est": 237_885}]}]}
    with store() as root:
        path = root / "work" / RUN / "usage.json"
        path.write_text(json.dumps(usage), encoding="utf-8")
        call("template", RUN)
        fill(root)
        fm, _ = rt.load(rt.retro_path(RUN))
        u = fm["facts"]["usage"]
        assert u["cost_usd_est"] == 18.4 and u["calls"] == 310 and u["by_agent"][0]["name"] == "main", u
        rc, out = call("digest")
        assert rc == 0 and "$18.4 est, 310 calls, 81.0M cache reads, main 90 calls peaking at 400K" in out, out
        assert "main's heaviest read: Bash: Read the whole findings file" in out, out
        usage["totals"]["calls"] = 316  # the fire made calls after close measured it
        path.write_text(json.dumps(usage), encoding="utf-8")
        errors, drift = rt.check_file(rt.retro_path(RUN))
        assert errors == [] and drift == [], (errors, drift)


def test_digest_cost_line_carries_the_verifier_load():
    usage = {"totals": {"calls": 300, "cache_read": 40_000_000, "cache_write": 1_000_000, "output": 300_000,
                        "compactions": 0, "cost_usd_est": 12.5},
             "agents": [{"name": "main", "calls": 50, "single_tool_share": 0.9, "peak": 290_000,
                         "cache_read": 10_000_000, "cost_usd_est": 4.0, "heavy": []}]}
    with store() as root:
        work = root / "work" / RUN
        (work / "usage.json").write_text(json.dumps(usage), encoding="utf-8")
        (work / "verification.iter1.s1.findings.yaml").write_text(
            "- code: F3\n  summary: the page scopes it to exposed hosts\n"
            "- code: F8\n  summary: read the vendor record too\n"
            "- code: F3\n  summary: (low confidence) maybe a wider range\n", encoding="utf-8")
        (work / "verification.iter2.md").write_text("# Verification\n\nCLEAN\n", encoding="utf-8")
        call("template", RUN)
        fill(root)
        rc, out = call("digest")
        assert rc == 0, out
        assert ("verifier 2 iteration(s) after a first pass of 1 truth + 1 editorial finding(s)"
                " (1 advisory)") in out, out
        assert "2 new + 3 updated entries, $2.50 an entry" in out, out
        assert "a first-pass claim" not in out, out  # no scope on disk
        assert "uncompacted" not in out, out
        assert rt.verifier_load("no-such-run", root) is None
        # v4.152: a main agent past the compaction window with no compaction
        usage["agents"][0]["peak"] = 755_620
        for shard, cids in (("s1", ("aaaaaaaaaa", "bbbbbbbbbb")), ("s2", ("cccccccccc", "aaaaaaaaaa"))):
            (work / f"scope.iter1.{shard}.yaml").write_text(
                "claims:\n" + "".join(f'  - claim_id: "{c}"\n    entry: e\n' for c in cids), encoding="utf-8")
        (work / "usage.json").write_text(json.dumps(usage), encoding="utf-8")
        (root / "retros" / RUN[:10] / f"{RUN}.md").unlink()
        call("template", RUN)
        fill(root)
        rc, out = call("digest")
        assert "main past 450K uncompacted" in out, out
        assert "$2.50 an entry, $4.17 a first-pass claim (3)" in out, out


def test_dispose_latest_decision_wins_and_guards():
    with store() as root:
        call("template", RUN)
        fill(root)
        rc, out = call("dispose", RUN, "R1", "--status", "adopted", "--by", "sess-a", "--note", "x")
        assert rc == 2 and "--ref" in out, out
        rc, out = call("dispose", RUN, "R9", "--status", "rejected", "--by", "sess-a", "--note", "x")
        assert rc == 2 and "no suggestion R9" in out, out
        rc, _ = call("dispose", RUN, "R1", "--status", "deferred", "--by", "sess-a", "--note", "after v4.31")
        assert rc == 0
        rc, _ = call("dispose", RUN, "R1", "--status", "adopted", "--by", "2026-12-07T1500Z-audit",
                     "--note", "shipped", "--ref", "v4.31")
        assert rc == 0
        d = rt.dispositions()
        assert d[(RUN, "R1")]["status"] == "adopted" and (RUN, "R2") not in d, d
        assert (root / "retros" / "dispositions" / "sess-a.yaml").is_file()


def test_digest_lists_open_and_prints_a_prompt():
    with store() as root:
        call("template", RUN)
        path = fill(root)
        path.write_text(path.read_text(encoding="utf-8").replace(
            "## What I am unsure about\n\nNone.", "## What I am unsure about\n\nShibboleth at high."),
            encoding="utf-8")
        call("dispose", RUN, "R2", "--status", "rejected", "--by", "sess-a", "--note", "no")
        rc, out = call("digest", "--prompt")
        assert rc == 0 and "ctipilot repo" in out and "#R1]" in out and "#R2]" not in out, out
        assert "Shibboleth at high." in out, out
        rc, out = call("digest", "--status", "all")
        assert "#R2]" in out and "decision: rejected" in out, out


def test_open_since_counts_only_old_undecided():
    rows = [{"date": "2026-11-01", "decision": None}, {"date": "2026-12-01", "decision": None},
            {"date": "2026-10-01", "decision": {"status": "rejected"}}]
    old = rt.open_since(rows, 21, today=datetime(2026, 12, 3, tzinfo=timezone.utc))
    assert old == [rows[0]], old


def test_old_deferrals_are_due_for_a_decision():
    today = datetime(2026, 12, 25, tzinfo=timezone.utc)
    assert rt.deferral({"at": "2026-12-11T09:00:00Z"}, today) == "deferred 14 day(s) ago"
    assert rt.deferral({"at": "2026-12-10"}, today) == "deferred 15 day(s) ago: DECISION DUE"
    assert "DUE" in rt.deferral({}, today)
    with store() as root:
        call("template", RUN)
        fill(root)
        call("dispose", RUN, "R1", "--status", "deferred", "--by", "sess-a", "--note", "after v4.31")
        rc, out = call("digest", "--status", "deferred")
        assert rc == 0 and "deferred 0 day(s) ago" in out and "0 of 1 deferred more than 14" in out, out


def test_usage_report_is_parsed_and_attached():
    u = rt.parse_usage(USAGE)
    assert u["cost_usd"] == 25.52 and u["api_minutes"] == 97 and u["wall_minutes"] == 37, u
    assert u["web_searches"] == 67, u
    assert u["models"]["Sonnet 5.5"] == {"in": 278, "out": 151700, "cache_read": 38100000,
                                         "cache_write": 444000}, u
    assert u["shares_percent"]["cti-research Subagent"] == 53 and "cache hit" not in u["shares_percent"], u
    with store() as root:
        call("template", RUN)
        fill(root)
        f = root / "usage.txt"
        f.write_text(USAGE, encoding="utf-8")
        rc, out = call("usage", RUN, "--file", str(f))
        assert rc == 0, out
        fm, _ = rt.load(rt.retro_path(RUN))
        assert fm["usage"]["operator"]["cost_usd"] == 25.52, fm
        errors, drift = rt.check_file(rt.retro_path(RUN))
        assert errors == [] and drift == [], (errors, drift)


# the app's format since 2026-12: "Estimated cost", a second model row, no plan or share lines
USAGE_ESTIMATED = """2026-12-03T0355Z-intel
- Sonnet 5.6: 10.5K in / 807.7K out / 82.1M cache read / 3M cache write
- Haiku 5.5: 818.1K in / 191.6K out / 0 cache read / 0 cache write
- Estimated cost: $25.46 | API 109m | Wall 103m
"""

MEASURED = {"totals": {"calls": 555, "cache_read": 79_800_000, "cache_write": 2_900_000, "output": 761_550,
                       "compactions": 0, "cost_usd_est": 24.1},
            "agents": [{"name": "main", "calls": 166, "single_tool_share": 0.8, "peak": 300_000,
                        "cache_read": 30_000_000, "cost_usd_est": 8.0, "heavy": []}]}


def test_usage_report_estimated_cost_format():
    u = rt.parse_usage(USAGE_ESTIMATED)
    assert u["cost_usd"] == 25.46 and u["api_minutes"] == 109 and u["wall_minutes"] == 103, u
    assert u["models"]["Haiku 5.5"] == {"in": 818100, "out": 191600, "cache_read": 0, "cache_write": 0}, u
    assert "shares_percent" not in u, u
    assert rt.parse_usage("Estimated cost: $1,209.78 | API 678m")["cost_usd"] == 1209.78


def test_digest_cost_line_carries_the_operator_figure():
    with store() as root:
        report = root / "usage.txt"
        report.write_text(USAGE_ESTIMATED, encoding="utf-8")
        # a fire nobody measured still gets a line once the operator's report is attached
        call("template", RUN)
        fill(root)
        assert "Measured cost per fire" not in call("digest")[1]
        assert call("usage", RUN, "--file", str(report))[0] == 0
        rc, out = call("digest")
        assert rc == 0 and "not measured, operator's report $25.46" in out, out
        # a measured fire shows both, and the per-entry figure stays the estimate's
        (root / "work" / RUN / "usage.json").write_text(json.dumps(MEASURED), encoding="utf-8")
        assert call("refresh", RUN)[0] == 0
        rc, out = call("digest")
        assert rc == 0 and "$24.1 est, operator's report $25.46 (estimate 5% lower), 555 calls" in out, out
        assert "$4.82 an entry" in out, out


def test_attaching_usage_leaves_every_other_line_alone():
    """The fire's own suggestions keep their wording and their line breaks:
    re-emitting the frontmatter reflowed them in all nine files of 2026-12-27."""
    with store() as root:
        call("template", RUN)
        path = fill(root)
        hand = ('suggestions:\n  - id: R1\n    area: sources\n    target: "tools/plan_sweep.py (EUVD print)"\n'
                "    problem: >\n      A folded line that a dumper\n      would wrap in another place.\n"
                '    evidence: "x"\n    proposal: >\n      Short.\n    effect: "tokens"\n    confidence: low\n---\n')
        text = path.read_text(encoding="utf-8")
        path.write_text(text[:text.index("suggestions:")] + hand + text[text.index("\n---\n", 4) + 5:],
                        encoding="utf-8")
        before = path.read_text(encoding="utf-8").splitlines()
        (root / "work" / RUN / "usage.json").write_text(json.dumps(MEASURED), encoding="utf-8")
        report = root / "usage.txt"
        report.write_text(USAGE_ESTIMATED, encoding="utf-8")
        call("template", RUN)
        assert call("usage", RUN, "--file", str(report))[0] == 0
        report.write_text(USAGE_ESTIMATED.replace("25.46", "26.00"), encoding="utf-8")
        assert call("usage", RUN, "--file", str(report))[0] == 0  # a second report replaces the first
        after = path.read_text(encoding="utf-8").splitlines()
        rest = iter(after)
        assert all(line in rest for line in before), "a line that was there is gone or moved"
        fm, _ = rt.load(path)
        assert fm["usage"]["operator"]["cost_usd"] == 26.0 and after.count("usage:") == 1, fm.get("usage")
        assert fm["facts"]["usage"]["cost_usd_est"] == 24.1 and fm["suggestions"][0]["id"] == "R1", fm


def test_usage_measured_after_the_template_reaches_the_facts():
    """2026-12-26: the fire wrote the template by hand nine seconds before
    `close` measured, close's own `template` call found the file and stopped,
    and the costliest fire of the week had no cost line and no warning."""
    with store() as root:
        call("template", RUN)
        fill(root)
        path = rt.retro_path(RUN)
        before_fm, before_body = rt.load(path)
        (root / "work" / RUN / "usage.json").write_text(json.dumps(MEASURED), encoding="utf-8")
        with (root / "work" / RUN / "gate.log").open("a", encoding="utf-8") as fh:
            fh.write("=== check_run.py x\n")
        errors, drift = rt.check_file(path)
        assert errors == [] and len(drift) == 1 and "usage" in drift[0] and "refresh" in drift[0], (errors, drift)
        rc, out = call("template", RUN)  # what close runs after it measured
        assert rc == 2 and "usage" in out, (rc, out)
        fm, body = rt.load(path)
        assert fm["facts"].pop("usage")["cost_usd_est"] == 24.1, fm
        assert fm == before_fm and body == before_body, "only the usage facts are added"
        assert rt.check_file(path) == ([], [])


def main() -> int:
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

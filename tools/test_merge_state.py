#!/usr/bin/env python3
"""Runs the embedded self-tests of `tools/merge_state.py` and
`tools/compose_prompts.py` as an offline suite.

    python3 tools/test_merge_state.py

Both tools carry their checks behind `--selftest`, which nothing ran: the
auto-merge workflow calls `merge_state.py resolve` on every conflicted push
to main, and `compose_prompts.py --selftest` ran only in the profile
workflow. As a `tools/test_*.py` suite the gate's `tool-tests` runs both on
every fire. Both self-tests work on in-memory data and write nothing.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent


def _load(name: str):
    spec = importlib.util.spec_from_file_location(f"{name}_under_test", _HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_merge_state_selftest():
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        rc = _load("merge_state")._selftest()
    assert rc == 0, out.getvalue()[-2000:]


def test_compose_prompts_selftest():
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        rc = _load("compose_prompts").selftest()
    assert rc == 0, "\n".join(l for l in out.getvalue().splitlines() if "FAIL" in l)[-2000:]


def test_resolve_without_a_merge_is_no_success():
    """`git merge` that refused to start leaves no conflicted path. The hand
    recipe and the workflow go on to `git commit` after a 0 (v4.161)."""
    ms = _load("merge_state")
    here = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        try:
            os.chdir(d)
            git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *a],  # noqa: E731
                                            check=True, capture_output=True, text=True).stdout.strip()
            git("init", "-q", "-b", "main")
            git("commit", "-q", "--allow-empty", "-m", "a")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                assert ms.cmd_resolve() != 0
            assert "no merge in progress" in out.getvalue(), out.getvalue()
            # a merge in progress whose paths are all resolved stays a success
            git("checkout", "-q", "-b", "b")
            git("commit", "-q", "--allow-empty", "-m", "b")
            git("checkout", "-q", "main")
            git("merge", "--no-ff", "--no-commit", "b")
            with contextlib.redirect_stdout(out):
                assert ms.cmd_resolve() == 0
        finally:
            os.chdir(here)


ROWS = "state/cves/2026/2026-12-26.jsonl"


def _lines(*rows) -> str:
    return "".join(json.dumps(r, separators=(",", ":"), ensure_ascii=False) + "\n" for r in rows)


def _row(n, **more) -> dict:
    return {"id": f"CVE-2026-{n}", "pub": "2026-12-26", "seen": "2026-12-26", "mod": "2026-12-26", "vendor": "Example", "product": "Gateway",
            "title": "A flaw", "src": ["cve"], **more}


def _both(base, a, b) -> list[dict]:
    """The merged rows, after a proof that no side is favoured and that a second merge changes nothing."""
    ms = _load("merge_state")
    one, two = ms.merge_path(ROWS, base, a, b, []), ms.merge_path(ROWS, base, b, a, [])
    assert one == two, f"the side decides:\n{one}\n{two}"
    assert ms.merge_path(ROWS, a, one, a, []) == one == ms.merge_path(ROWS, one, one, one, []), "a second merge moves bytes"
    return [json.loads(x) for x in one.splitlines()]


def test_the_rows_of_two_fires_become_one_file():
    rows = _both(_lines(_row(9)), _lines(_row(9), _row(100)), _lines({**_row(9), "id": "CVE-2025-70000"}, _row(9), _row(20),
                                                                     {"id": "GHSA-aaaa-bbbb-cccc", "pub": "2026-12-26", "product": "npm:x", "src": ["github"]}))
    assert [r["id"] for r in rows] == ["CVE-2025-70000", "CVE-2026-9", "CVE-2026-20", "CVE-2026-100", "GHSA-aaaa-bbbb-cccc"], rows
    assert len(_both(None, _lines(_row(1)), _lines(_row(2)))) == 2, "both sides made the file"


def test_a_record_that_either_side_could_not_read_is_asked_for_again():
    merge_state = _load("merge_state")
    side = lambda at, unread: {"last_read": at, "sources": {"cve-list": {"read_at": at, "ok": True}}, "cursor": {"cve-list": at, "commit": at, **({"unread": unread} if unread else {})}}  # noqa: E731
    one, two = {"commit": "a", "day": "2026-12-26", "reads": 1}, {"commit": "b", "day": "2026-12-27", "reads": 2}
    older, newer = side("2026-12-26T04:00:00Z", {"CVE-2026-1": one, "CVE-2026-2": one}), side("2026-12-27T04:00:00Z", {"CVE-2026-2": two})
    cursor = merge_state.join_sources(newer, older)[1]
    assert cursor["unread"] == {"CVE-2026-1": one, "CVE-2026-2": two} and cursor["commit"] == "2026-12-27T04:00:00Z", cursor
    assert merge_state.join_sources(side("2026-12-27T04:00:00Z", {}), older)[1]["unread"] == older["cursor"]["unread"], "the newer side read everything it asked for, and never knew of these"
    assert "unread" not in merge_state.join_sources(side("2026-12-27T04:00:00Z", {}), side("2026-12-26T04:00:00Z", {}))[1]


def test_the_marks_of_both_sides_survive_and_the_later_record_gives_the_text():
    old = _row(1, title="Old words", score=[8.1, "3.1", "cna"], way="NLN", seen="2026-12-25", poc=["ref"],
               exploited={"by": ["euvd"], "since": "2026-12-24"}, src=["cve", "euvd"], rule="exploited-anywhere", rule_at="2026-12-26")
    new = _row(1, title="New words", mod="2026-12-27", score=[9.8, "4.0", "cna"], way="NNN", poc=["cisa"], known="network-edge",
               exploited={"by": ["kev"], "since": "2026-12-27"}, src=["cve", "kev"], rule="exploited-in-a-well-known-product", rule_at="2026-12-27", gone="2026-12-27")
    got = _both(_lines(_row(1)), _lines(old), _lines(new))[0]
    assert (got["title"], got["score"], got["way"], got["known"], got["mod"]) == ("New words", [9.8, "4.0", "cna"], "NNN", "network-edge", "2026-12-27")
    assert got["seen"] == "2026-12-25" and got["src"] == ["cve", "kev", "euvd"] and got["poc"] == ["cisa", "ref"], got
    assert got["exploited"] == {"by": ["kev", "euvd"], "since": "2026-12-24"}, got
    assert (got["rule"], got["rule_at"], got["gone"]) == ("exploited-anywhere", "2026-12-26", "2026-12-27"), "the rule it met first"
    # a later record without a score takes the old one away, but never the score that only EUVD gives
    bare = {k: v for k, v in new.items() if k not in ("score", "way")}
    assert "score" not in _both(None, _lines(old), _lines(bare))[0] and "way" not in _both(None, _lines(old), _lines(bare))[0]
    assert _both(None, _lines({**old, "score": [9.1, "3.1", "euvd"]}), _lines(bare))[0]["score"] == [9.1, "3.1", "euvd"]
    # `gone` and `same_as` stay once they are set, also on the side with the older record
    assert _both(None, _lines({**old, "gone": "2026-12-26", "same_as": "CVE-2026-7"}), _lines(_row(1, mod="2026-12-27")))[0]["same_as"] == "CVE-2026-7"


def test_a_title_made_again_meets_the_later_facts_of_the_other_side():
    """`vuln.py titles` on one branch, a read on the other. `_both` tries both orders."""
    base = _row(1, title="Thing = 1.7.1")
    again = {**base, "title": "Thing <= 1.7.1"}
    for mod in ("2026-12-26", "2026-12-28"):
        facts = {**base, "mod": mod, "score": [9.8, "3.1", "cna"], "way": "NNN", "exploited": {"by": ["kev"], "since": "2026-12-28"}}
        assert _both(_lines(base), _lines(again), _lines(facts))[0] == {**facts, "title": "Thing <= 1.7.1"}, mod
    source = {**base, "mod": "2026-12-28", "title": "Thing before 1.7.2 reads a file"}
    assert _both(_lines(base), _lines(again), _lines(source))[0] == source, "the record's own new title wins"
    assert _both(None, _lines(again), _lines({**base, "mod": "2026-12-28"}))[0]["title"] == "Thing = 1.7.1", "without a base the later record gives the text"


def test_a_merged_file_is_one_the_stream_would_write():
    """Else the next read rewrites every file that was merged once, and `vuln.py check` finds an order it does not know."""
    ms, vuln_rows = _load("merge_state"), _load("vuln_rows")
    advisory = {"id": "GHSA-aaaa-bbbb-cccc", "pub": "2026-12-26", "seen": "2026-12-26", "product": "npm:x", "src": ["github"]}
    a = _lines(_row(1009, src=["euvd", "cve"], poc=["ref", "cisa"], exploited={"since": "2026-12-26", "by": ["euvd"]}), _row(1020), advisory)
    b = _lines(_row(1009, src=["kev", "cve"], exploited={"by": ["kev"], "since": "2026-12-25"}, no_action=True), {**_row(1030), "id": "CVE-2025-70000"})
    text = ms.merge_path(ROWS, None, a, b, [])
    with tempfile.TemporaryDirectory() as d:
        root = Path(d) / "state" / "cves"
        name = ROWS.removeprefix("state/cves/")
        (root / name).parent.mkdir(parents=True)
        (root / name).write_text(text, encoding="utf-8")
        rows, said = vuln_rows.load(root)
        assert not said and not vuln_rows.check(root) and len(rows) == 4, (said, vuln_rows.check(root))
        assert all(vuln_rows.path_of(r) == name for r in rows.values())
        assert vuln_rows.write(root, list(rows.values())) == [] and (root / name).read_text(encoding="utf-8") == text


def test_the_word_that_nobody_has_to_act_stays_until_it_is_taken_back():
    plain, said = _row(1), _row(1, no_action=True)
    later = lambda r: {**r, "mod": "2026-12-27"}  # noqa: E731
    for base, a, b, want in ((None, said, plain, True), (None, said, later(plain), True), (plain, said, later(plain), True), (plain, plain, later(said), True),
                             (said, said, later(plain), False), (said, plain, later(said), True), (said, said, plain, False)):
        got = _both(_lines(base) if base else None, _lines(a), _lines(b))[0]
        assert got.get("no_action", False) is want, (base, a, b, got)
    got = _both(_lines(_row(1)), _lines(_row(1, ghsa=["GHSA-bbbb-bbbb-bbbb"])), _lines(later(_row(1, ghsa=["GHSA-aaaa-aaaa-aaaa"]))))[0]
    assert got["ghsa"] == ["GHSA-aaaa-aaaa-aaaa", "GHSA-bbbb-bbbb-bbbb"], got


def test_two_reads_of_one_day_are_told_apart_by_what_moved():
    base = _row(1, score=[8.1, "3.1", "cna"], way="NLN")
    moved = {**base, "score": [9.8, "3.1", "cna"], "way": "NNN"}
    assert _both(_lines(base), _lines({**base, "auto": "yes"}), _lines(moved))[0] == {**moved, "auto": "yes"}
    lost = {k: v for k, v in base.items() if k not in ("score", "way")}
    assert "score" not in _both(_lines(base), _lines(base), _lines(lost))[0], "the author took the score back"
    # both moved, and nothing says which is later: any answer will do, but the score and its vector stay together
    got = _both(_lines(base), _lines(moved), _lines({**base, "score": [7.0, "4.0", "cna"], "way": "LHR"}))[0]
    assert (got["score"][0], got["way"]) in ((9.8, "NNN"), (7.0, "LHR")), got


def test_a_row_file_that_cannot_be_read_is_left_to_a_person():
    ms = _load("merge_state")
    for broken in ("{half", '["CVE-2026-1"]\n', '{"pub":"2026-12-26"}\n', '{"id":"nothing"}\n', '{"id":"CVE-2026-1","src":"cve"}\n',
                   '{"id":"CVE-2026-1","exploited":["kev"]}\n'):
        for pair in ((_lines(_row(1)), broken), (broken, _lines(_row(1)))):
            try:
                ms.merge_path(ROWS, None, *pair, [])
            except ms.MergeError:
                continue
            raise AssertionError(f"merged {broken!r}")


def test_only_the_row_files_and_the_threat_records_have_a_pattern():
    ms = _load("merge_state")
    for path in (ROWS, "state/cves/older/2024-03.jsonl"):
        assert ms.CVE_ROWS_RE.fullmatch(path) and ms.mergeable(path), path
    assert ms.mergeable("threat-model/events/a.md") and ms.mergeable("state/cve_stream.json")
    for path in ("state/cves/2026-12-26.jsonl", "state/cves/2026/2026-12.jsonl", "state/cves/older/2026-12-26.jsonl", "state/cves/2026/x/2026-12-26.jsonl",
                 "state/cves.jsonl", "tools/vuln.py"):
        assert not ms.mergeable(path), path


def test_resolve_merges_a_row_file_both_sides_made():
    ms = _load("merge_state")
    here = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        ms.ROOT = Path(d)
        try:
            os.chdir(d)
            git = lambda *a, ok=True: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *a], check=ok, capture_output=True, text=True)  # noqa: E731
            git("init", "-q", "-b", "main")
            git("commit", "-q", "--allow-empty", "-m", "a")
            git("branch", "b")
            for branch, row in (("main", _row(1)), ("b", _row(2))):
                git("checkout", "-q", branch)
                Path(ROWS).parent.mkdir(parents=True, exist_ok=True)
                Path(ROWS).write_text(_lines(row), encoding="utf-8")
                git("add", "-A")
                git("commit", "-q", "-m", branch)
            assert git("merge", "--no-edit", "main", ok=False).returncode == 1
            with contextlib.redirect_stdout(io.StringIO()):
                assert ms.cmd_resolve() == 0
            assert [json.loads(x)["id"] for x in Path(ROWS).read_text(encoding="utf-8").splitlines()] == ["CVE-2026-1", "CVE-2026-2"]
        finally:
            os.chdir(here)


def _stream(version, read, **more) -> dict:
    return {"version": version, "last_read": read, "status": "ok", "leads": [], "carried_over": {"count": 0, "ids": [], "since": {}},
            "sources": {}, "holes": [], "reads": [], "cursor": {"cve-list": read}, **more}


def _streams(a: dict, b: dict) -> dict:
    ms = _load("merge_state")
    text = lambda x: json.dumps(x, indent=1) + "\n"  # noqa: E731
    one, two = (json.loads(ms.merge_cve_stream(None, text(x), text(y))) for x, y in ((a, b), (b, a)))
    assert one == two, (one, two)
    return one


def test_a_fire_with_the_old_code_loses_nothing_when_the_release_lands():
    """The container of a fire that runs during the release writes version 1, and later than the seed."""
    lead = {"run_id": "2026-12-28T0355Z-intel", "id": "L01", "disposition": None, "cves": [{"id": "CVE-2026-1"}]}
    old = _stream(1, "2026-12-28T04:30:00Z", leads=[lead], carried_over={"count": 1, "ids": ["CVE-2026-1"], "since": {"CVE-2026-1": lead["run_id"]}},
                  reads=[{"at": "2026-12-28T04:30:00Z", "by": lead["run_id"], "read": 90}], unknown_vendors=[{"day": "2026-12-28", "vendor": "X", "count": 1}])
    new = _stream(2, "2026-12-28T04:00:00Z", due=[], cursor={"cve-list": "2026-12-28T04:00:00Z", "euvd": "2026-12-28T04:00:00Z"},
                  reads=[{"at": "2026-12-28T04:00:00Z", "by": "seed", "read": 21974, "rows": 21974, "due": 0}])
    got = _streams(old, new)
    assert got["version"] == 2 and got["cursor"] == new["cursor"] and got["last_read"] == new["last_read"], "what the old code read has no rows yet, so it is read again"
    assert got["leads"] == [lead] and got["carried_over"]["ids"] == ["CVE-2026-1"] and got["due"] == []
    assert [r["by"] for r in got["reads"]] == [lead["run_id"], "seed"] and "unknown_vendors" not in got, got


def test_each_source_keeps_its_own_last_good_read():
    """A cloud fire cannot read GitHub, only the watch can. The fire's later read of the CVE list took the watch's GitHub time with it."""
    def side(at, commit, **sources):
        own = {"cve-list": {"read_at": at, "ok": True}, **sources}
        return _stream(2, at, sources=own, cursor={"from": at, "commit": commit, "commit_date": at, **{k: v["read_at"] for k, v in own.items() if v.get("read_at")}})
    t = lambda h: f"2026-12-28T{h:02}:00:00Z"  # noqa: E731
    good = lambda h: {"read_at": t(h), "ok": True}  # noqa: E731
    away = lambda at: {"read_at": at, "ok": False, "state": "unreachable", "error": "HTTP 403"}  # noqa: E731
    got = _streams(side(t(8), "w", github=good(8)), side(t(9), "f", github=away(t(2))))
    assert got["sources"]["github"] == away(t(8)) and got["cursor"]["github"] == t(8), got
    assert (got["cursor"]["commit"], got["cursor"]["from"], got["cursor"]["cve-list"], got["last_read"]) == ("f", t(9), t(9), t(9)), "the commit goes with the CVE list"
    # the watch came later: its word is the last one, also when the fire had already taken over its time
    assert _streams(side(t(10), "w", github=good(10)), side(t(9), "f", github=away(t(8))))["sources"]["github"] == good(10)
    assert _streams(side(t(8), "w", github=good(8)), side(t(7), "f", github=away(t(8))))["sources"]["github"] == good(8)
    # two good reads
    got = _streams(side(t(8), "w", github=good(8), euvd=good(8)), side(t(9), "f", github=good(9), euvd=good(9)))
    assert got["sources"]["github"] == good(9) and got["cursor"]["euvd"] == t(9), got
    # never read by the fire, and a source that one side does not know
    never = {"read_at": None, "ok": False, "state": "limited", "error": "HTTP 429", "until": "", "unread_since": t(9)}
    got = _streams(side(t(8), "w", github=good(8), msrc=good(8)), side(t(9), "f", github=never))
    assert got["sources"]["github"] == {k: v for k, v in {**never, "read_at": t(8)}.items() if k != "unread_since"}, got
    assert got["sources"]["msrc"] == good(8) and got["cursor"]["msrc"] == t(8), got
    got = _streams(side(t(8), "w", github={**never, "unread_since": t(1)}), side(t(9), "f", github=never))
    assert got["sources"]["github"] == never and "github" not in got["cursor"], got
    # a fire that could not read the CVE list has no later `last_read`, and its attempt still is the later one
    late = {**side(t(8), "f", github=away(t(2))), "reads": [{"at": t(9), "by": "f", "read": 0}]}
    assert _streams(side(t(8), "f", github={**good(8)}), late)["sources"]["github"] == away(t(8))


def _due(run, n, done=None, **more) -> dict:
    return {"run_id": run, "id": f"due-0000000{n}", "cves": [f"CVE-2026-{n}"], "carried": 0, "wait": None, "disposition": done, **more}


def test_due_findings_of_both_sides_stay_and_a_decision_is_final():
    fire, look = "2026-12-28T0355Z-intel", "2026-12-28T0817Z-watch"
    a = _stream(2, "2026-12-28T04:00:00Z", due=[_due(fire, 1, "entry:2026-12-28/a"), _due(fire, 2, "wait"), _due(fire, 3)])
    b = _stream(2, "2026-12-28T08:17:00Z", due=[_due(look, 1), _due(look, 2), _due(look, 4)])
    got = _streams(a, b)["due"]
    assert [(x["run_id"], x["id"][-1], x["disposition"]) for x in got] == [(look, "2", None), (look, "4", None), (fire, "1", "entry:2026-12-28/a"), (fire, "3", None)], got
    # one finding under one run on both sides: the decision beats none
    assert [x["disposition"] for x in _streams(_stream(2, "a", due=[_due(fire, 1)]), _stream(2, "b", due=[_due(fire, 1, "covered")]))["due"]] == ["covered"]
    # a flaw that both sides know as settled and that came back on one of them waits
    done = _due(fire, 1, "entry:2026-12-28/a")
    again = _streams(_stream(2, "a", due=[done]), _stream(2, "b", due=[_due(look, 1), done]))["due"]
    assert [x["disposition"] for x in again] == [None, "entry:2026-12-28/a"], again
    # without a run the first day tells two findings apart
    plain = lambda n, day, done=None: {k: v for k, v in _due("", n, done, first_day=day).items() if k != "run_id"}  # noqa: E731
    got = _streams(_stream(2, "a", due=[plain(1, "2026-12-27", "covered"), plain(2, "2026-12-27")]), _stream(2, "b", due=[plain(1, "2026-12-27"), plain(2, "2026-12-27")]))["due"]
    assert [(x["id"][-1], x["disposition"]) for x in got] == [("1", "covered"), ("2", None)], got


def test_open_findings_that_share_a_flaw_become_one():
    old, new = "2026-12-28T0355Z-intel", "2026-12-28T0817Z-watch"
    one = lambda run, n, *cves, done=None, **k: _due(run, n, done, cves=[f"CVE-2026-{c}" for c in cves], facts={f"CVE-2026-{c}": {"by": run} for c in cves}, refs=[], history=[], rule="r", first_day="2026-12-28", **k)  # noqa: E731
    a, b = _stream(2, "a", due=[one(old, 1, 1, 2, wait="no page yet"), one(old, 2, 9)]), _stream(2, "b", due=[one(new, 3, 2, 3), one(new, 4, 3, 4)])
    got = _streams(a, b)["due"]
    assert [(x["id"][-1], x["cves"], x["disposition"], x["wait"]) for x in got] == [("1", [f"CVE-2026-{n}" for n in (1, 2, 3, 4)], None, "no page yet"), ("2", ["CVE-2026-9"], None, None)], got
    assert got[0]["run_id"] == new and got[0]["facts"]["CVE-2026-2"] == {"by": new}, "the newest read gives the facts"
    assert _streams({**a, "due": got}, a)["due"] == got == _streams(b, {**a, "due": got})["due"], "a second merge changes nothing"
    # what one side settled about a part of the finding does not come back with the other side's copy
    a, b = _stream(2, "a", due=[one(old, 1, 1, 2)]), _stream(2, "b", due=[one(new, 1, 1), one(new, 5, 2, done="rule-no-longer-met")])
    assert [(x["cves"], x["disposition"]) for x in _streams(a, b)["due"]] == [(["CVE-2026-1"], None), (["CVE-2026-2"], "rule-no-longer-met")]


def test_the_history_takes_admitted_findings_and_ids_of_github():
    ms = _load("merge_state")
    ev = lambda run, what, at="2026-12-28T04:00Z": {"at": at, "run": run, "what": what, "why": "score", "note": "", "facts": None}  # noqa: E731
    a = _lines({"id": "CVE-2026-10", "events": [ev("2026-12-28T0817Z-watch", "admitted", "2026-12-28T08:17Z")]}, {"id": "GHSA-aaaa-bbbb-cccc", "events": [ev("f", "lead")]})
    b = _lines({"id": "CVE-2026-9", "events": [ev("f", "admitted")]}, {"id": "CVE-2026-10", "events": [ev("f", "admitted"), ev("f", "dropped", "2026-12-28T09:00Z")]})
    one, two = ms.merge_cve_history(None, a, b), ms.merge_cve_history(None, b, a)
    rows = [json.loads(x) for x in one.splitlines()]
    assert one == two and [r["id"] for r in rows] == ["CVE-2026-9", "CVE-2026-10", "GHSA-aaaa-bbbb-cccc"], one
    assert [(e["run"], e["what"]) for e in rows[1]["events"]] == [("f", "admitted"), ("f", "dropped")], "a watch and a fire that admitted one flaw"
    try:
        ms.merge_cve_history(None, a, _lines({"id": "CVE-2026-1", "events": [ev("f", "another word")]}))
    except ms.MergeError:
        return
    raise AssertionError("an event nobody knows was merged")


def test_what_two_branches_saved_of_old_folders_becomes_one_file():
    """The files of tools/work_state.py: each side folded other runs, in its own order."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import merge_state
    import work_state as ws
    mine = lambda path, base, a, b: json.loads(merge_state.merge_path(path, ws.dump({"schema": 1, **base}), ws.dump({"schema": 1, **a}), ws.dump({"schema": 1, **b}), []))  # noqa: E731

    def both(path, base, a, b):
        one, two = mine(path, base, a, b), mine(path, base, b, a)
        assert one == two, (path, one, two)
        return one
    row = lambda day: {"run_id": f"2026-12-{day}T0355Z-intel", "sha": day}  # noqa: E731
    got = both(ws.WATCH, {"pages": {"u": row("10")}}, {"pages": {"u": row("12"), "v": row("11")}}, {"pages": {"u": row("14")}})
    assert got["pages"] == {"u": row("14"), "v": row("11")}, got
    got = both(ws.RESULTS, {"audits": {}}, {"audits": {"a": {"settled": [9, 1]}}}, {"audits": {"a": {"verdicts": {"clean": 2}}, "b": {"settled": [3, 0]}}})
    assert got["audits"] == {"a": {"settled": [9, 1], "verdicts": {"clean": 2}}, "b": {"settled": [3, 0]}}, got
    got = both(ws.RESULTS, {"unread": {"r": ["a", "b", "c"]}}, {"unread": {"r": ["b", "c", "new"]}},
               {"unread": {"r": ["a", "b"], "s": []}})
    assert got["unread"] == {"r": ["b", "new"], "s": []}, ("what one side saw read leaves, what it added stays", got)
    ok = lambda day: [f"2026-12-{day}T0355Z-intel", "verification.iter1", ["u"]]  # noqa: E731
    bad = ["2026-12-12T0355Z-intel"]
    got = both(ws.READINGS, {"claims": {"gone": [ok("10")], "c": [ok("10")]}, "pages": {}},
               {"claims": {"c": [ok("11"), ok("10")]}, "pages": {"u": {"r1": {"extract": [None, "aa", "9"]}}}},
               {"claims": {"gone": [ok("10")], "c": [ok("13"), bad]}, "pages": {"u": {"r2": {"extract": [None, "bb", "9"]}}}})
    assert got["claims"] == {"c": [ok("13"), bad]}, "one side saw a reading that was not ok: nothing older counts"
    assert set(got["pages"]["u"]) == {"r1", "r2"}, got
    got = both(ws.MEMORY, {}, {"asked": {"PIR-1": "2026-12-20"}, "names": {"x": "2026-12-01"}, "printed": {}},
               {"asked": {}, "names": {"x": "2026-12-09"}, "printed": {"PIR-1": "2026-12-19", "PIR-2": "2026-12-19"}})
    assert (got["asked"], got["names"], got["printed"]) == ({"PIR-1": "2026-12-20"}, {"x": "2026-12-09"}, {"PIR-2": "2026-12-19"}), got
    legacy = lambda run, word: json.dumps({"schema": 1, "entries": {}, "answered": {"e": run}, "verdicts": {"e": f"{run} {word}"}}, indent=1) + "\n"  # noqa: E731
    a, b = legacy("2026-12-13T1406Z-audit", "clean"), legacy("2026-12-20T1406Z-audit", "imprecision")
    for x, y in ((a, b), (b, a)):
        got = json.loads(merge_state.merge_path(ws.LEGACY, json.dumps({"entries": {}}), x, y, []))
        assert got["answered"]["e"].startswith("2026-12-20") and got["verdicts"]["e"].endswith("imprecision"), got
    try:
        merge_state.merge_path(ws.WATCH, None, "[]", ws.dump({"pages": {}}), [])
    except merge_state.MergeError:
        return
    raise AssertionError("a side in another shape is left to a person")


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

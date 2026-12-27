#!/usr/bin/env python3
"""What a later fire knows must not depend on whether an older folder still stands.

    python3 tools/test_work_state.py

Each owner of a file under state/ (tools/work_state.py) is asked the same
question three times: with the folders alone, after the save, and after the
save with the old folders gone.
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "site"))
import run_summary as rs  # noqa: E402
import run_record  # noqa: E402
import state_edit  # noqa: E402
import test_claim_ledger as tcl  # noqa: E402
import test_legacy_review as tlr  # noqa: E402
import test_revision_watch as trw  # noqa: E402
import threat_model as tm  # noqa: E402
import work_state as ws  # noqa: E402

cl, lr, rw = tcl.cl, tlr.lr, trw.rw      # each suite loads its own copy of the module it patches

def _folders(root: Path, *names: str) -> list[Path]:
    return [root / "work" / n for n in names]


def _ask(root: Path, owner, question, *gone: str):
    """The answer of `question` with the folders, saved, and with `gone` removed."""
    first = question()
    folders = ws.run_folders(root)
    old, new = owner.fold_work(folders)
    assert not ws.holds(old, new), "the fold holds something the file lacks"
    assert owner.save_work(folders) is True
    assert owner.save_work(folders) is False, "a second save of the same folders changes nothing"
    assert ws.holds(*owner.fold_work(folders))
    assert question() == first, "saved and folder agree"
    for name in gone:
        shutil.rmtree(root / "work" / name)
    assert question() == first, (first, question())
    assert owner.save_work(ws.run_folders(root)) is False, "a save after the prune loses nothing"
    return first


def test_the_format_is_one_record_a_line_and_an_empty_file_is_the_one_fork_sync_writes():
    import fork_sync
    doc = {"schema": 1, "pages": {"b": {"z": 1, "a": [1, "é"]}, "a": {}}}
    text = ws.dump(doc)
    assert json.loads(text) == doc and '\n  "b": {"a": [1, "é"], "z": 1}\n' in text, text
    empty = fork_sync._empty_json(text)
    assert empty == ws.dump({"schema": 1, "pages": {}}), empty


def test_what_a_file_holds_beyond_the_folders_is_no_gap():
    assert ws.holds({"claims": {"a": [1], "b": [2]}, "schema": 1}, {"claims": {"a": [1]}, "schema": 1})
    assert ws.holds({"schema": 1}, {"answered": {}}), "nothing to save is saved"
    assert not ws.holds({"claims": {"a": [1]}}, {"claims": {"a": [1, 2]}})
    assert not ws.holds({"claims": {}}, {"claims": {"a": [1]}})


def test_a_damaged_file_is_never_taken_for_an_empty_one():
    path = Path(tempfile.mkdtemp()) / "x.json"
    path.write_text("{")
    try:
        ws.load(path, "pages")
    except ValueError:
        return
    raise AssertionError("an empty memory would be written back over it")


def test_the_revision_watch_compares_with_a_page_whose_folder_is_gone():
    root = trw._store()
    trw._check("2026-11-30T0400Z-intel", "\n".join(f"An older line {i} of the page." for i in range(30)), "2026-11-30T04:00:00Z")
    page = "\n".join(["Security advisory SA-1"] + [f"Line {i} says what the product does in detail." for i in range(30)])
    trw._check("2026-12-01T0400Z-intel", page, "2026-12-01T04:00:00Z")
    rows = _ask(root, rw, lambda: rw.prior_snapshots("2026-12-02T0400Z-intel"), "2026-11-30T0400Z-intel", "2026-12-01T0400Z-intel")
    assert rows[trw.ADV]["run_id"] == "2026-12-01T0400Z-intel", rows
    doc = trw._check("2026-12-02T0400Z-intel", page + "\nThe vendor now reports exploitation in the wild.")
    assert [c["since"] for c in doc["changed"]] == ["2026-12-01T0400Z-intel"] and not doc["seeded"], doc
    # the same fire once more compares with the fire before it, not with itself
    again = trw._check("2026-12-02T0400Z-intel", page + "\nThe vendor now reports exploitation in the wild.")
    assert len(again["changed"]) == 1, again
    # the next fire saved that row without being told to
    trw._check("2026-12-03T0400Z-intel", page, "2026-12-03T04:00:00Z")
    assert ws.load(root / ws.WATCH, "pages")["pages"][trw.ADV]["run_id"] == "2026-12-02T0400Z-intel"
    # a replay of an old run takes no later row and removes none
    assert rw.prior_snapshots("2026-12-01T0900Z-intel") == {}, "its folder is gone and the page has a later row"
    rw.save_work([])
    assert ws.load(root / ws.WATCH, "pages")["pages"][trw.ADV]["run_id"] == "2026-12-02T0400Z-intel"


def test_the_audit_queue_knows_what_a_removed_audit_answered():
    root0 = lr.ROOT
    try:
        with tlr.Queue({}) as q:
            root = tlr._unaudited_store(q)
            tlr._run(["--unaudited", "--init"])
            ask = lambda: (tlr._run(["--unaudited", "--stats"]), tlr._run(["--unaudited", "--next", "9"]))  # noqa: E731
            first = _ask(root, lr, ask, "2026-07-12T1308Z-audit", "2026-11-01T1312Z-audit")
            assert "4 open, 2 of them" in first[0] and "2026-07-12 imprecision" in first[1], first
            doc = json.loads(lr.STATE.read_text())
            assert doc["answered"] == {"2026-08-04/ledger-read": "2026-11-01T1312Z-audit"}, doc["answered"]
            assert q.rows_now(), "the queue's own rows stay"
            # a later audit's word replaces the saved one
            new = root / "work" / "2026-12-06T1406Z-audit"
            new.mkdir()
            (new / "truth-TA.yaml").write_text("- entry: entries/2026-07-06/high-judged.md\n  verdict: clean\n")
            assert "2026-12-06 clean" in ask()[1]
            lr.save_work([new])
            assert json.loads(lr.STATE.read_text())["verdicts"]["2026-07-06/high-judged"] == "2026-12-06T1406Z-audit clean"
    finally:
        lr.ROOT = root0


def test_the_error_rate_and_the_settled_sample_outlive_the_audits_folders():
    saved = rs.ROOT, run_record.WORK, rs.cm.collect_runs, cl.ROOT
    root = Path(tempfile.mkdtemp())
    old, new = "2026-11-01T1312Z-audit", "2026-12-20T1406Z-audit"
    try:
        rs.ROOT, run_record.WORK, cl.ROOT = root, root / "work", root
        rs.cm.collect_runs = lambda *a, **k: [
            {"run_id": old, "kind": "audit", "started": "2026-11-01T13:12:00Z"},
            {"run_id": new, "kind": "audit", "started": "2026-12-20T14:06:00Z", "truth_entries_read": 9, "truth_entries_factual_error": 1}]
        for run in (old, new):
            (root / "work" / run).mkdir(parents=True)
            (root / "work" / run / "truth-TA.yaml").write_text("- {entry: a, verdict: clean}\n- {entry: b, verdict: factual-error}\n")
        (root / "work" / new / "truth-TB.ledger.yaml").write_text('claims:\n  - claim_id: "aaaaaaaaaa"\n    why: settled-sample\n')
        (root / "work" / new / "truth-TB.claims.yaml").write_text("claims:\n  - {claim_id: aaaaaaaaaa, verdict: F3}\n")
        rates, sample = _ask(root, rs, lambda: (rs.error_rates("2026-11-01"), cl.settled_rate(root)), old, new)
        assert [(r["read"], r["wrong"], r["from"]) for r in rates] == [(2, 1, "files"), (9, 1, "record")], rates
        assert "settled sample: 1 read, 1 defect(s)" in sample, sample
        audits = ws.load(root / ws.RESULTS, "audits")["audits"]
        assert "verdicts" not in audits[new], "the record of the run is the save where it has the numbers"
    finally:
        rs.ROOT, run_record.WORK, rs.cm.collect_runs, cl.ROOT = saved


def test_a_claim_settled_by_two_removed_folders_stays_settled():
    root = Path(tempfile.mkdtemp())
    root0 = cl.ROOT
    try:
        cl.ROOT = root
        path = root / "entries" / "2026-05-10" / "example-flaw.md"
        path.parent.mkdir(parents=True)
        body = "\n\n".join(f"Release number {i} of the product carries the vendor's correction "
                           f"([Vendor, 2026-05-12]({tcl.PAGE}))." for i in range(6))
        path.write_text(tcl.BASE.split("\nThe vendor fixed")[0] + "\n" + body + "\n", encoding="utf-8")
        e = cl.cm.load_entry(path, root)
        e["_labelled"] = cl._labelled_texts(e)
        claims = [dict(c, fetch="cache") for c in cl.entry_claims(e)]
        mine = [c for c in claims if c["surface"] == "body" and c["urls"]]
        bad = mine[0]
        tcl._write_pass(root, "2026-09-01T0400Z-intel", "verification.iter1", claims)
        tcl._write_pass(root, tcl.AUDIT_1, "truth-TA", claims)
        tcl._write_pass(root, tcl.FIRE_2, "verification.iter1", claims[1:])
        tcl._write_pass(root, "2026-12-01T0400Z-intel", "verification.iter1", [bad], verdict="F3")
        now = {tcl.PAGE: {"extract": {"sha256": "other", "chars": "900"}}}

        def ask():
            seen = cl.readings(before="2026-12-20T1406Z-audit", root=root)
            return [cl.settled_reason(c, e, seen.get(c["claim_id"], []), lambda run: cl._page_rows(run, root), now) for c in mine]
        got = _ask(root, cl, ask, "2026-09-01T0400Z-intel", tcl.AUDIT_1, tcl.FIRE_2, "2026-12-01T0400Z-intel")
        assert got[0] == (False, "not read ok twice") and all(ok for ok, _ in got[1:]) and len(got) > 3, got
        assert tcl.AUDIT_1 in got[1][1] and tcl.FIRE_2 in got[1][1], got[1]
        doc = ws.load(root / ws.READINGS, "claims", "pages")
        assert doc["claims"][bad["claim_id"]] == [["2026-12-01T0400Z-intel"]], "nothing older than a failed reading is kept"
        assert not {c["claim_id"] for c in claims if c["surface"] in ("title", "summary")} & set(doc["claims"]), "always read again"
        # a page that changed since is still noticed
        now[tcl.PAGE] = {"extract": {"sha256": "other", "chars": "901"}}
        assert {why for _, why in ask()[1:]} == {"page changed"}
        # a sentence that left the store leaves the file with the next save
        path.write_text(path.read_text().replace("Release number 5 of", "Version number 5 of"), encoding="utf-8")
        assert cl.save_work([]) and mine[5]["claim_id"] not in ws.load(root / ws.READINGS, "claims")["claims"]
    finally:
        cl.ROOT = root0


def test_the_claims_no_pass_read_outlive_the_fires_folder():
    if not tcl._git_or_skip("test_the_claims_no_pass_read_outlive_the_fires_folder"):
        return
    s = tcl.Store()
    saved = rs.ROOT, cl.ROOT, rs.cm.collect_runs, rs.cm.collect_entries, sys.modules.get("claim_ledger")
    run, eid, later = tcl.RUN, "2026-05-10/example-flaw", "2026-10-22T0400Z-intel"
    try:
        s.fire(earlier_edit=False)
        work = s.dir / "work" / run
        tcl._write_pass(s.dir, run, "verification.iter1", cl.build(run, s.base, root=s.dir))
        (work / "base.sha").write_text(s.base + "\n", encoding="utf-8")
        s.path.write_text(s.path.read_text(encoding="utf-8").replace("gives forty affected", "names forty affected"), encoding="utf-8")
        rs.ROOT = cl.ROOT = s.dir
        sys.modules["claim_ledger"] = cl
        rs.cm.collect_runs = lambda *a, **k: [{"run_id": run, "kind": "intel", "started": f"{run[:13]}:{run[13:15]}:00Z",
                                               "updated_entry_ids": [eid], "verification": {"iterations": [{"verdict": "NEEDS_FIXES"}]}}]
        rs.cm.collect_entries = lambda *a, **k: []
        ask = lambda: [(r["run_id"], [c["claim_id"] for c in r["unread"] or []]) for r in rs.attach_unread(rs.unconfirmed_fires(""), lambda fires: cl.unread_fixes(fires, s.dir))]  # noqa: E731
        first = _ask(s.dir, rs, ask, run)
        assert len(first) == 1 and len(first[0][1]) == 1, first
        # a later fire's pass reads the claim: gone with its folder, and still gone after that folder left too
        claim = [c for c in cl.entry_claims(cl.cm.load_entry(s.path, s.dir)) if c["claim_id"] == first[0][1][0]]
        tcl._write_pass(s.dir, later, "verification.iter1", claim)
        assert ask() == [(run, [])]
        old, new = rs.fold_work(_folders(s.dir, later))
        assert not ws.holds(old, new), "the prune stops while the file still calls the claim unread"
        rs.save_work(ws.run_folders(s.dir))
        shutil.rmtree(s.dir / "work" / later)
        assert ask() == [(run, [])] and ws.load(s.dir / ws.RESULTS, "unread")["unread"] == {run: []}
    finally:
        rs.ROOT, cl.ROOT, rs.cm.collect_runs, rs.cm.collect_entries, module = saved
        if module is None:
            sys.modules.pop("claim_ledger", None)
        else:
            sys.modules["claim_ledger"] = module
        s.close()


def test_a_reading_keeps_its_shape():
    url = "https://e.org/a"
    for cited, urls, want in (([url], (url,), (url,)), ([url], None, None), ([url], (), ()), ([], (), ())):
        row = cl._pack("2026-12-01T0400Z-intel", [{"verdict": "ok", "weak": False, "pass": "truth-TA", "url": url, "urls": urls}], cited)
        back = cl._unpack(json.loads(json.dumps(row)))
        assert back["urls"] == want and back["kind"] == "truth" and back["verdict"] == "ok", (row, back)
        assert urls or back["url"] == url, (row, back)
    assert cl._pack("r", [{"verdict": "ok", "weak": True}], []) is None, "a reading that quotes nothing is none"


def _threat_store():
    root = Path(tempfile.mkdtemp())
    tm.WORK = root / "work"
    return root


def _probe(run: str, **doc) -> Path:
    d = tm.WORK / run
    d.mkdir(parents=True)
    (d / "probe.json").write_text(json.dumps(doc))
    return d


def test_the_threat_model_remembers_a_search_and_a_question_past_the_folders():
    keep = tm.WORK, tm.records, tm.attack_surface
    pir = tm.tr.parse('---\nid: PIR-001\ntype: pir\ntitle: "X"\ncreated_at: "2026-01-01"\nevery_days: 30\nquestion: "Which VPN flaws are exploited?"\n---\n')
    rfi = tm.tr.parse('---\nid: PIR-002\ntype: pir\ntitle: "Y"\ncreated_at: "2026-01-01"\nevery_days: 30\nquestion: "Who attacks councils?"\n---\n')
    now = datetime(2026, 12, 25, 3, 55, tzinfo=timezone.utc)
    try:
        root = _threat_store()
        tm.records, tm.attack_surface = lambda: [pir, rfi], lambda: {}
        day = _probe("2026-12-05T0355Z-intel", threat_watch={"names": ["Qilin"]}, threat_tasks=["PIR-001", "PIR-002"])
        (day / "findings.S1.yaml").write_text('  - { id: a, note: "PIR-001: nothing found" }\n')
        _probe("2026-12-06T0355Z-intel", threat_watch={"names": ["Failed"], "error": "503"}, supplier_watch={"names": ["Acme"]})
        _probe("2026-08-01T0355Z-intel", threat_watch={"names": ["Ancient"]}, threat_tasks=["PIR-002"])
        rows = tm.tr.tasks([pir, rfi], now)
        owner = type("Owner", (), {"fold_work": staticmethod(lambda f: tm.fold_work(f, now)),
                                   "save_work": staticmethod(lambda f: tm.save_work(f, now))})
        names, (asked, printed) = _ask(root, owner, lambda: (tm.searched_names("2026-12-25T0355Z-intel"),
                                                            tm.task_memory("2026-12-25T0355Z-intel", rows, [pir, rfi])),
                                       "2026-12-05T0355Z-intel", "2026-12-06T0355Z-intel", "2026-08-01T0355Z-intel")
        assert names == {"qilin": "2026-12-05T03:55:00Z", "acme": "2026-12-06T03:55:00Z"}, names
        assert (asked, printed) == ({"PIR-001": "2026-12-05T03:55:00Z"}, {"PIR-002": "2026-12-05T03:55:00Z"}), (asked, printed)
        # asked later: the question is no longer only printed
        day = _probe("2026-12-20T0355Z-intel", threat_tasks=["PIR-002"])
        domain = next(r["domain"] for r in rows if r["key"] == "PIR-002")
        (day / f"findings.{domain}.yaml").write_text('  - { id: a, note: "PIR-002: nothing found" }\n')
        assert tm.save_work([day], now)
        doc = json.loads((root / ws.MEMORY).read_text())
        assert doc["asked"]["PIR-002"] == "2026-12-20T03:55:00Z" and doc["printed"] == {}, doc
        # a name leaves when no fire would look back to it, and a search before the run counts alone
        assert tm.searched_names("2026-12-05T0355Z-intel") == {}, "its own search is not an earlier one"
        tm.save_work([], datetime(2027, 1, 10, tzinfo=timezone.utc))
        assert json.loads((root / ws.MEMORY).read_text())["names"] == {}
    finally:
        tm.WORK, tm.records, tm.attack_surface = keep


def test_the_gap_check_names_the_file_and_the_newest_folder_it_lacks():
    root = trw._store()
    trw._check("2026-12-01T0400Z-intel", "\n".join(f"Line {i} of the advisory." for i in range(60)), "2026-12-01T04:00:00Z")
    trw._check("2026-12-02T0400Z-intel", "\n".join(f"Line {i} of the text now." for i in range(60)), "2026-12-02T04:00:00Z")
    owners, module = ws.OWNERS, sys.modules.get("revision_watch")
    try:
        sys.modules["revision_watch"] = rw
        ws.OWNERS = ((ws.WATCH, "revision_watch"),)
        both = _folders(root, "2026-12-01T0400Z-intel", "2026-12-02T0400Z-intel")
        assert ws.gaps(both) == [(ws.WATCH, "2026-12-02T0400Z-intel")], ws.gaps(both)
        assert ws.gaps(both[:1]) == [], "the second fire saved the first one's rows"
        assert ws.save(both) == [(ws.WATCH, True)] and ws.gaps(both) == []
        assert ws.gaps([root / "work" / "platform-review-2026-12-02"]) == [], "a session's folder holds no fact"
    finally:
        ws.OWNERS = owners
        sys.modules.pop("revision_watch")
        if module:
            sys.modules["revision_watch"] = module


def test_state_edit_check_names_a_file_that_was_edited_by_hand():
    import contextlib
    import io
    root0, root = state_edit.ROOT, Path(tempfile.mkdtemp())
    files = state_edit.CVES, state_edit.SOURCES
    try:
        state_edit.ROOT = root
        (root / "state").mkdir()
        state_edit.CVES, state_edit.SOURCES = root / "state" / "cves_seen.json", root / "state" / "sources.json"
        state_edit.CVES.write_text('{\n "cves": []\n}\n'), state_edit.SOURCES.write_text('{\n "sources": []\n}\n')
        (root / ws.WATCH).write_text(ws.dump({"schema": 1, "pages": {}}))
        with contextlib.redirect_stdout(io.StringIO()) as out:
            assert state_edit.main(["check"]) == 0, out.getvalue()
            (root / ws.WATCH).write_text('{"schema": 1, "pages": {}}')
            assert state_edit.main(["check"]) == 1
        assert f"{ws.WATCH}: NOT canonical" in out.getvalue(), out.getvalue()
    finally:
        state_edit.ROOT, (state_edit.CVES, state_edit.SOURCES) = root0, files


def main() -> int:
    tests = [(k, v) for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for name, t in tests:
        try:
            t()
            print(f"  ok   {name}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"  FAIL {name}: {type(exc).__name__}: {str(exc)[:600]}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

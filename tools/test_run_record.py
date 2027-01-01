#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/run_record.py`.

    python3 tools/test_run_record.py

Each case works on a throwaway run record and work directory in a temporary
root, so nothing in the repository is touched and no network is used. The
cases pin what the tool exists to get right: frontmatter edits that the
repo's YAML parser reads back, the body left byte-identical, the verifier's
own header lines taken verbatim, `(low confidence)` findings counted as
advisory, counters that reconcile with findings[], the residual rule, the
clock re-stamp, and the open-backlog parse.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent
# The gate of a local run starts this suite with the launcher's variables set.
for _k in [k for k in os.environ if k.startswith("CTIPILOT_")]:
    del os.environ[_k]


def _load():
    spec = importlib.util.spec_from_file_location("run_record_under_test", _HERE / "run_record.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rr = _load()
cm = rr.cm
RUN = "2026-12-03T0355Z-intel"

RECORD = """---
schema: 1
run_id: 2026-12-03T0355Z-intel
kind: intel
date: '2026-12-03'
started: '2026-12-03T03:55:00Z'
completed: null
duration_seconds: null
entries_published: 0
entries_updated: 0
updated_entry_ids: []
deep_dive: null
sub_agents:
  S1:
    model: Sonnet 5.5
    model_id: claude-sonnet-5-5
    telemetry: {webfetch_calls: 3, websearch_calls: 12}
verification_iterations: 0
verification_residual_count: 0
verification:
  confirmation_waived: null
  iterations: []
publish_status: pending
publish_checked_at: null
publish_note: null
---

## Run notes

Body text: stays byte-identical — even with a colon and a dash.
"""

FINDINGS_1 = """- code: F4
  category: hallucinated-fact
  section: 2026-12-03/example
  item: "Example: version cited as 1.4"
  summary: "The live page is at 1.5."
- code: F3
  category: claim-not-supported
  section: 2026-12-03/example
  item: "(low confidence) 'heap overflow' cited to the wrong page"
  summary: "The page never says heap."
- code: F18
  category: action-bar
  section: 2026-12-03/example
  item: "actions[0] bundles four tasks"
  summary: "Split or trim."
- code: F11
  category: advisory
  section: 2026-12-03/example
  item: "techniques[] could add one id"
  summary: "Optional."
"""

HEADER = ("**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)\n"
          "**Timestamps:** started_at={s} · ended_at={e} · duration_seconds={d}\n\n"
          "## Verification report\n")


class Sandbox:
    def __enter__(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        (root / "runs" / "2026-12-03").mkdir(parents=True)
        (root / "work" / RUN).mkdir(parents=True)
        (root / "state").mkdir()
        self.record = root / "runs" / "2026-12-03" / f"{RUN}.md"
        self.record.write_text(RECORD, encoding="utf-8")
        self.work = root / "work" / RUN
        self.saved = (rr.ROOT, rr.WORK, rr.measured)
        rr.ROOT, rr.WORK = root, root / "work"
        rr.measured = lambda run_id, name: (None, None)  # the session's own transcripts stay out
        self.root = root
        return self

    def __exit__(self, *exc):
        rr.ROOT, rr.WORK, rr.measured = self.saved
        self.tmp.cleanup()

    def load(self) -> dict:
        return cm.load_run_record(self.record)

    def body(self) -> str:
        text = self.record.read_text(encoding="utf-8")
        return text[text.index("\n---", 4) + 4:]


def test_set_keys_round_trip_and_body_untouched():
    with Sandbox() as sb:
        before = sb.body()
        rr.set_keys(RUN, {"entries_published": 3,
                          "updated_entry_ids": ["2026-11-01/a", "2026-11-02/b"],
                          "probe": {"probed": 12, "quiet": ["x", "y"], "new": 4, "failed": []}},
                    after="deep_dive")
        rec = sb.load()
        assert rec["entries_published"] == 3
        assert rec["updated_entry_ids"] == ["2026-11-01/a", "2026-11-02/b"]
        assert rec["probe"]["quiet"] == ["x", "y"]
        assert sb.body() == before, "body changed"
        assert sb.record.read_text(encoding="utf-8").startswith("---\nschema: 1\n")


def test_subagent_merges_existing_block():
    with Sandbox() as sb:
        args = type("A", (), {"run_id": RUN, "name": "S1", "model_line": None,
                              "timestamps_line": "started_at=2026-12-03T03:57:00Z · ended_at=2026-12-03T04:20:00Z",
                              "telemetry": None, "tokens": 400000, "tool_uses": 120, "items": 5})
        rr.cmd_subagent(args)
        s1 = sb.load()["sub_agents"]["S1"]
        assert s1["subagent_tokens"] == 400000
        assert s1["duration_seconds"] == 23 * 60
        assert s1["telemetry"]["websearch_calls"] == 12, "existing telemetry dropped"
        assert s1["model_id"] == "claude-sonnet-5-5", "existing model dropped by an unknown model line"



def test_counted_telemetry_replaces_the_agents_estimate():
    with Sandbox() as sb:
        rr.measured = lambda run_id, name: (250000, {"webfetch_calls": 2, "websearch_calls": 1,
                                                     "bridge_fetches": 31})
        args = type("A", (), {"run_id": RUN, "name": "S3", "model_line": None, "timestamps_line": "",
                              "telemetry": "webfetch_calls=2 websearch_calls=1 bridge_fetches=0",
                              "tokens": None, "tool_uses": 40, "items": 0})
        rr.cmd_subagent(args)
        s3 = sb.load()["sub_agents"]["S3"]
        assert s3["telemetry"]["bridge_fetches"] == 31 and s3["subagent_tokens"] == 250000, s3


def test_low_confidence_is_advisory():
    assert rr.classify({"code": "F3", "item": "(low confidence) x"}) == "advisory"
    assert rr.classify({"code": "F4", "summary": "(Low confidence) y"}) == "advisory"
    assert rr.classify({"code": "F4", "confidence": "low"}) == "advisory"
    assert rr.classify({"code": "F4", "item": "x"}) == "truth"
    assert rr.classify({"code": "F18", "item": "x"}) == "editorial"
    assert rr.classify({"code": "F11", "item": "x"}) == "advisory"
    # a later mention of the phrase inside the text is not a confidence label
    assert rr.classify({"code": "F4", "item": "x" * 60 + " (low confidence) quoted"}) == "truth"


def test_pre_existing_is_advisory_except_f4():
    assert rr.classify({"code": "F3", "summary": "(pre-existing) old sentence"}) == "advisory"
    assert rr.classify({"code": "F7", "item": "(pre-existing) x"}) == "advisory"
    assert rr.classify({"code": "F4", "summary": "(pre-existing) unsupported fact"}) == "truth"


def _write_iteration(sb, n, findings, start, end, dur, shard=None):
    tag = f"iter{n}" + (f".s{shard}" if shard else "")
    (sb.work / f"verification.{tag}.findings.yaml").write_text(findings, encoding="utf-8")
    (sb.work / f"verification.{tag}.md").write_text(HEADER.format(s=start, e=end, d=dur), encoding="utf-8")
    (sb.work / f"verification.{tag}.claims.yaml").write_text(
        "claims:\n- claim_id: aaaaaaaaaa\n  verdict: ok\n- claim_id: bbbbbbbbbb\n  verdict: ok\n",
        encoding="utf-8")


def test_ingest_and_render():
    with Sandbox() as sb:
        (sb.work / "scope.iter1.yaml").write_text(
            "claims:\n- claim_id: aaaaaaaaaa\n- claim_id: bbbbbbbbbb\n", encoding="utf-8")
        _write_iteration(sb, 1, FINDINGS_1, "2026-12-03T05:00:00Z", "2026-12-03T05:15:00Z", 900)
        rem = sb.root / "rem.txt"
        rem.write_text("1 | applied | version | moved to 1.5\n3 | declined | the four tasks are one rollout\n",
                       encoding="utf-8")
        ns = type("A", (), {"run_id": RUN, "iteration": 1, "role": "first", "model_line": None,
                            "tokens": 300000, "telemetry": "webfetch_calls=2 bridge_fetches=40",
                            "remediation": str(rem)})
        assert rr.cmd_ingest(ns) == 0
        rec = json.loads((sb.work / "iter1.record.json").read_text(encoding="utf-8"))
        assert (rec["truth"], rec["editorial"], rec["advisory"]) == (1, 1, 2)
        assert rec["verdict"] == "NEEDS_FIXES"
        assert rec["started_at"] == "2026-12-03T05:00:00Z" and rec["duration_seconds"] == 900
        assert rec["model_id"] == "claude-sonnet-5-5"
        assert rec["claims_in_scope"] == 2 and rec["claims_checked"] == 2
        assert rec["findings"][1]["summary"].startswith("(low confidence)")
        assert rec["findings"][0]["remediation_applied"] == "moved to 1.5"
        assert rec["findings"][2]["remediation_applied"].startswith("Declined:")
        # iteration 2: two shards, both clean apart from advisories
        (sb.work / "scope.iter2.s1.yaml").write_text("claims:\n- claim_id: aaaaaaaaaa\n", encoding="utf-8")
        (sb.work / "scope.iter2.s2.yaml").write_text("claims:\n- claim_id: bbbbbbbbbb\n", encoding="utf-8")
        _write_iteration(sb, 2, "[]\n", "2026-12-03T05:20:00Z", "2026-12-03T05:28:00Z", 480, shard=1)
        _write_iteration(sb, 2, "- code: F11\n  item: advisory only\n", "2026-12-03T05:20:05Z",
                         "2026-12-03T05:30:00Z", 595, shard=2)
        ns.iteration, ns.role, ns.remediation = 2, "confirmation", None
        assert rr.cmd_ingest(ns) == 0
        rec2 = json.loads((sb.work / "iter2.record.json").read_text(encoding="utf-8"))
        assert rec2["shards"] == 2 and rec2["verdict"] == "CLEAN"
        assert rec2["started_at"] == "2026-12-03T05:20:00Z" and rec2["ended_at"] == "2026-12-03T05:30:00Z"
        assert rr.cmd_render(type("R", (), {"run_id": RUN, "waived": None})) == 0
        run = sb.load()
        assert run["verification_iterations"] == 2
        assert run["verification_residual_count"] == 0
        it = run["verification"]["iterations"]
        assert [i["verdict"] for i in it] == ["NEEDS_FIXES", "CLEAN"]
        for i in it:
            assert i["truth"] + i["editorial"] + i["advisory"] == len(i["findings"])
        assert run["verification"]["confirmation_waived"] is None


def test_identical_remediation_notes_are_named():
    same = {i: ("applied", "Fixed as proposed") for i in range(1, 5)}
    msg = rr.repeated_notes({**same, 5: ("applied", "moved to 1.5")})
    assert msg and "4 of 5 remediation notes are identical" in msg, msg
    # three alike, or a third of a long log, is no pattern
    assert rr.repeated_notes({i: same[1] for i in range(1, 4)}) is None
    assert rr.repeated_notes({**same, **{i: ("applied", f"note {i}") for i in range(5, 13)}}) is None
    assert rr.repeated_notes({}) is None


def test_next_step_counts_entry_findings_and_never_lets_a_note_hold_the_loop():
    run = "2026-12-12T0356Z-intel"
    rec = "runs/2026-12-12/2026-12-12T0356Z-intel"
    note_f4 = {"code": "F4", "entry": rec, "summary": "Huntress never says that"}
    entry_f3 = {"code": "F3", "entry": "2026-12-12/a", "summary": "range"}
    entry_f4 = {"code": "F4", "entry": "2026-12-12/a", "summary": "no source"}
    low = {"code": "F4", "entry": "2026-12-12/a", "summary": "(low confidence) maybe"}
    # the 2026-12-12 iteration 3: two F4 findings on the notes, every entry clean
    got = rr.next_step(run, 3, "post-fix", [note_f4, dict(note_f4), low], None)
    assert got.startswith("rule 5: every counted finding is on the run record's notes"), got
    assert "--iteration 4 --role fix-check" in got and "fix the 2 finding(s)" in got, got
    assert rr.next_step(run, 3, "post-fix", [entry_f4, note_f4], None).startswith("rule 3: F4 on an entry")
    assert rr.next_step(run, 3, "post-fix", [entry_f3] * 3, None).startswith("rule 4: 3 counted")
    got = rr.next_step(run, 3, "post-fix", [entry_f3, note_f4, note_f4], None)
    assert got.startswith("rule 5: 1 counted finding(s) on entries"), got
    # a missed story filed on the run record still drives the loop
    f10 = {"code": "F10", "entry": rec, "summary": "NCSC-CH advisory missed"}
    assert rr.next_step(run, 1, "first", [f10] * 3, None).startswith("rule 4: 3 counted")
    assert rr.next_step(run, 2, "post-fix", [low], None).startswith("rule 2: unconfirmed CLEAN")
    assert rr.next_step(run, 3, "confirmation", [], "CLEAN").startswith("rule 1: confirmed CLEAN")
    assert rr.next_step(run, 8, "post-fix", [], None).startswith("rule 2 at the cap")
    assert rr.next_step(run, 8, "post-fix", [entry_f4], None).startswith("rule 6")
    assert rr.next_step(run, 5, "fix-check", [], "NEEDS_FIXES").startswith("rule 5: the early exit")
    assert rr.next_step(run, 5, "fix-check", [entry_f3], "NEEDS_FIXES").startswith("rule 5: resolve")


def test_ingest_flags_unanswered_scope():
    with Sandbox() as sb:
        (sb.work / "scope.iter1.yaml").write_text(
            "claims:\n- claim_id: aaaaaaaaaa\n- claim_id: bbbbbbbbbb\n- claim_id: cccccccccc\n",
            encoding="utf-8")
        _write_iteration(sb, 1, "[]\n", "2026-12-03T05:00:00Z", "2026-12-03T05:15:00Z", 900)
        ns = type("A", (), {"run_id": RUN, "iteration": 1, "role": "first", "model_line": None,
                            "tokens": None, "telemetry": None, "remediation": None})
        assert rr.cmd_ingest(ns) == 1, "an incomplete pass must exit non-zero"


def test_restamp():
    with Sandbox() as sb:
        rr.cmd_restamp(type("A", (), {"run_id": RUN, "now": "2026-12-03T05:55:00Z"}))
        run = sb.load()
        assert run["completed"] == "2026-12-03T05:55:00Z"
        assert run["duration_seconds"] == 2 * 3600


def test_publish_amend_without_poll():
    with Sandbox() as sb:
        rr.cmd_publish(type("A", (), {"run_id": RUN, "status": "ok", "note": "site polling disabled",
                                      "deadline_seconds": 1}))
        run = sb.load()
        assert run["publish_status"] == "ok" and run["publish_note"] == "site polling disabled"
        assert run["publish_checked_at"]


def test_init_writes_the_record_when_the_last_sweep_cannot_be_read():
    def broken(*a, **k):
        raise ValueError("damaged store")
    saved = rr.cadence.last_sweep
    rr.cadence.last_sweep = broken
    try:
        with Sandbox() as sb:
            for run, extra, want in (("2026-12-07T0355Z-intel", [], (26, 24)),
                                     ("2026-12-08T0355Z-intel", ["--window-hours", "50", "--gap-hours", "48"], (50, 48))):
                err = io.StringIO()
                with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                    assert rr.main(["init", run, "--started", f"{run[:10]}T03:55:00Z", "--model", "m",
                                    "--model-id", "mid", *extra]) == 0
                rec = cm.parse_yaml_subset(cm.split_frontmatter(
                    (sb.root / "runs" / run[:10] / f"{run}.md").read_text(encoding="utf-8"))[0])
                assert (rec["window_hours"], rec["gap_hours"]) == want, rec
                assert "damaged store" in err.getvalue(), err.getvalue()
    finally:
        rr.cadence.last_sweep = saved


def test_a_stalled_fetch_never_outlives_the_poll():
    """The fetch behind the poll is bounded by what the poll has left."""
    import publish_run as pr  # noqa: PLC0415
    import time  # noqa: PLC0415
    saved, limits = pr.net, []
    pr.net = lambda root, *args, limit=60: limits.append(limit)
    try:
        assert rr._poll_main("runs/none.md", time.time() + 12, 30) is False
        assert len(limits) == 1 and 5 <= limits[0] <= 12, limits
        assert rr._poll_main("runs/none.md", time.time() - 1, 30) is False and limits[1] == 5, limits
    finally:
        pr.net = saved


def test_publish_confirms_the_way_the_deployment_says():
    import compose_prompts as cp
    saved = cp.deployment, rr._poll_main, rr._poll_site
    polled = []
    rr._poll_main = lambda rel, deadline, interval, main="main": polled.append(main) or landed
    rr._poll_site = lambda site, *a: polled.append(site) or False
    try:
        for confirm, landed, status, want in (
                ("none", False, "ok", []), ("main", True, "ok", ["trunk"]), ("main", False, "pending", ["trunk"]),
                ("site", True, "main-only", ["trunk", "https://x.example/"])):
            cp.deployment = lambda *a, c=confirm: {"site_url": "https://x.example/", "main_branch": "trunk", "confirm": c}
            polled.clear()
            with Sandbox() as sb:
                rr.cmd_publish(type("A", (), {"run_id": RUN, "status": None, "note": None, "provisional": False,
                                              "deadline_seconds": 1}))
                assert (sb.load()["publish_status"], polled) == (status, want), (confirm, landed)
    finally:
        cp.deployment, rr._poll_main, rr._poll_site = saved


def test_backlog_open_rows():
    with Sandbox() as sb:
        (sb.root / "state" / "coverage_backlog.md").write_text(
            "# Coverage backlog\n\n## Open\n\n"
            "| Surfaced | By run | Item | Why | Primary source | Event date |\n"
            "|---|---|---|---|---|---|\n"
            "| 2026-11-28 | 2026-11-28T0355Z-intel | **AIM Consulting SA** listed by a group. Held: expiry 2026-12-12. | x | y | 2026-11-26 |\n"
            "\n## Struck\n\n| a | b |\n|---|---|\n| 1 | 2 |\n", encoding="utf-8")
        rows = rr.backlog_open()
        assert len(rows) == 1, rows
        assert rows[0]["held_until"] == "2026-12-12"
        assert rows[0]["item"].startswith("AIM Consulting SA")


def test_truth_pass_verdicts_and_6a_lead_outcomes_are_counted():
    with Sandbox() as sb:
        (sb.work / "truth-TA.yaml").write_text(
            "entries:\n"
            "  - entry: 2026-12-01/a\n    verdict: clean\n"
            "    leads_6a:\n      - finding: F3 count\n        outcome: held\n"
            "      - finding: F4 date\n        outcome: new-defect\n"
            "  - entry: 2026-12-01/b\n    verdict: factual-error\n"
            "    leads_6a:\n      - finding: F3 scope\n        outcome: held\n", encoding="utf-8")
        (sb.work / "truth-TA.claims.yaml").write_text("entries: [{verdict: clean}]\n", encoding="utf-8")
        tv, leads = rr.truth_pass_counts(RUN)
        assert tv == {"clean": 1, "factual-error": 1}, tv
        assert leads == {"held": 2, "new-defect": 1}, leads
        f = {"new_entries": [], "updated_entry_ids": [], "entities_added": [],
             "records": {"total": 0, "by_type": {}, "internal": 0},
             "cves_seen": {"added": [], "last_seen_bumped": 0}, "truth_pass_verdicts": tv,
             "leads_6a": leads}
        line = rr.facts_line(f)
        assert "fixes after a last verifier pass 3 (held 2, new-defect 1)" in line, line


def test_the_audits_error_count_is_two_fields_of_the_record():
    """The eight audits from 2026-11-01 to 12-20 stated it in prose only."""
    audit = "2026-12-20T1406Z-audit"
    with Sandbox() as sb:
        rec = rr.record_path(audit)
        rec.parent.mkdir(parents=True)
        rec.write_text(RECORD.replace(RUN, audit).replace("kind: intel", "kind: audit"), encoding="utf-8")
        work = rr.WORK / audit
        work.mkdir()
        saved, rr._run_entries = rr._run_entries, lambda run_id: ([], [], [])
        try:
            rr.cmd_fill(type("A", (), {"run_id": audit, "merge_entities": False})())
            assert "truth_entries_read" not in rec.read_text(), "no truth pass, no number"
            (work / "truth-TA.yaml").write_text(
                "entries:\n  - {entry: a, verdict: clean}\n  - {entry: b, verdict: factual-error}\n"
                "  - {entry: c, verdict: factual-error, final_verdict: imprecision}\n", encoding="utf-8")
            rr.cmd_fill(type("A", (), {"run_id": audit, "merge_entities": False})())
            got = cm.load_run_record(rec)
            # what the audit declined after it re-read the passage is no error
            assert (got["truth_entries_read"], got["truth_entries_factual_error"]) == (3, 1), got
            f = rr.facts(audit)
            assert f["truth_entries"] == {"read": 3, "factual_error": 1}, f
            assert "truth passes 3 entries (clean 1, factual-error 1, imprecision 1)" in rr.facts_line(f)
            # an intel fire never gets the keys
            rr.cmd_fill(type("A", (), {"run_id": RUN, "merge_entities": False})())
            assert "truth_entries" not in sb.record.read_text()
        finally:
            rr._run_entries = saved


def test_notification_rows_merge_and_an_owed_row_never_hides_an_outcome():
    with Sandbox() as sb:
        for eid in ("2026-12-03/a", "2026-12-03/b"):
            p = sb.root / "entries" / f"{eid}.md"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("---\n---\n", encoding="utf-8")
        body = sb.body()
        assert rr.main(["notify", RUN, "--owed", "2026-12-03/a", "--owed", "2026-12-03/b"]) == 0
        assert rr.main(["notify", RUN, "--sent", "2026-12-03/a"]) == 0
        assert rr.main(["notify", RUN, "--owed", "2026-12-03/a", "--failed", "2026-12-03/b", "no: \"channel\""]) == 0
        rows = sb.load()["publish_notifications"]
        assert [(n["about"], n["outcome"], n.get("reason")) for n in rows] == \
            [("2026-12-03/a", "sent", None), ("2026-12-03/b", "failed", 'no: "channel"')], rows
        assert sb.body() == body
        # an entry has one row, a pipeline message one each
        assert rr.main(["notify", RUN, "--sent", "2026-12-03/b", "--sent", "pipeline"]) == 0
        assert rr.main(["notify", RUN, "--failed", "pipeline", "no tool"]) == 0
        rows = sb.load()["publish_notifications"]
        assert [(n["about"], n["outcome"]) for n in rows] == \
            [("2026-12-03/a", "sent"), ("2026-12-03/b", "sent"), ("pipeline", "sent"), ("pipeline", "failed")], rows
        assert rr.main(["notify", RUN, "--sent", "2026-12-03/a", "--sent", "2026-12-03/a"]) == 2
        assert rr.main(["notify", RUN, "--sent", "2026-12-03/c"]) == 2
        assert rr.main(["notify", RUN]) == 2
        assert sb.load()["publish_notifications"] == rows


def test_audit_report_counts_come_from_disk():
    """v4.82 (2026-12-06 audit, R1): the page-check WARN total, each spawn's
    tokens, the re-sweep items by novelty and each updated entry's main
    analysis words print from disk, and `subagent` takes budget.tsv's tokens."""
    with Sandbox() as sb:
        (sb.work / "page-checks.txt").write_text(
            "  WARN quote-literal: a\n  WARN citation-cve: b\n  FAIL x\n  PASS y\n", encoding="utf-8")
        (sb.work / "budget.tsv").write_text(
            "spawned_at\tphase\tname\tsubagent_tokens\n"
            "2026-12-03T04:00:00Z\tphase2\tG1\t1234\n2026-12-03T04:00:00Z\tphase2\tG2\t\n",
            encoding="utf-8")
        (sb.work / "findings.G1.yaml").write_text(
            "items:\n  - title: a\n    novelty: new\n  - title: b\n    novelty: update-of:2026-11-01/x\n",
            encoding="utf-8")
        (sb.root / "entries" / "2026-11-01").mkdir(parents=True)
        (sb.root / "entries" / "2026-11-01" / "x.md").write_text(
            "---\nid: 2026-11-01/x\n---\nOne two three [four five](https://e.x/a).\n\n"
            "## Update — 2026-12-03T04:10:00Z\n\nSix seven.\n", encoding="utf-8")
        rc = rr.report_counts(RUN, {"updated_entry_ids": ["2026-11-01/x"]})
        assert rc["page_checks"] == {"WARN": 2, "FAIL": 1}, rc
        assert rc["subagent_tokens"] == {"G1": 1234}, rc
        assert rc["resweep_novelty"] == {"G1": {"new": 1, "update-of": 1}}, rc
        assert rc["main_analysis_words"] == {"2026-11-01/x": [5, 220]}, rc  # word_budget.main_count
        lines = rr.report_count_lines(rc)
        assert lines[-1].endswith("x 5/220 words"), lines  # the form check_run.py reads in a report
        assert lines[0] == "# page-checks.txt: 2 WARN, 1 FAIL", lines
        args = type("A", (), {"run_id": RUN, "name": "G1", "model_line": None, "timestamps_line": "",
                              "telemetry": None, "tokens": None, "tool_uses": None, "items": 2})
        rr.cmd_subagent(args)
        assert sb.load()["sub_agents"]["G1"]["subagent_tokens"] == 1234


def test_fill_refreshes_a_pasted_facts_line():
    with Sandbox() as sb:
        saved = (rr.facts, rr.facts_line)
        try:
            rr.facts = lambda rid: {}
            rr.facts_line = lambda f: "- Facts (generated): 1 new entry · records update 2"
            assert rr.refresh_facts_line(RUN) is False, "no line and no notes heading: nothing added"
            sb.record.write_text(sb.record.read_text(encoding="utf-8")
                                 + "\n- Facts (generated): 1 new entry · records update 1\n", encoding="utf-8")
            assert rr.refresh_facts_line(RUN) is True
            assert "records update 2" in sb.body() and "records update 1" not in sb.body(), sb.body()
            assert "Body text: stays byte-identical" in sb.body()
            assert rr.refresh_facts_line(RUN) is False, "already fresh"
        finally:
            rr.facts, rr.facts_line = saved


def test_fill_refreshes_the_audit_reports_pasted_facts_line():
    with Sandbox() as sb:
        saved = (rr.facts, rr.facts_line)
        audit = "2026-12-03T1406Z-audit"
        try:
            rr.facts = lambda rid: {}
            rr.facts_line = lambda f: "- Facts (generated): 0 new entries · records correction 3"
            rec = sb.root / "runs" / "2026-12-03" / f"{audit}.md"
            rec.write_text(RECORD + "\n- Facts (generated): 0 new entries · records correction 3\n",
                           encoding="utf-8")
            report = sb.root / "docs" / "audits" / "2026-12-03-quality-audit.md"
            report.parent.mkdir(parents=True)
            report.write_text("# Audit\n\n- Facts (generated): 0 new entries · records correction 2\n\nText.\n",
                              encoding="utf-8")
            assert rr.refresh_facts_line(audit) is True, "the record is fresh, the report is not"
            assert "records correction 3" in report.read_text(encoding="utf-8")
            assert report.read_text(encoding="utf-8").endswith("\n\nText.\n")
            assert rr.refresh_facts_line(audit) is False, "both fresh"
            report.write_text("# Audit without the line\n", encoding="utf-8")
            assert rr.refresh_facts_line(audit) is False and "Facts" not in report.read_text(encoding="utf-8")
            assert rr._refresh_report_facts(RUN, "x") is False, "an intel fire has no report"
        finally:
            rr.facts, rr.facts_line = saved


def test_the_facts_line_says_what_the_stream_read_also_at_zero():
    base = {"new_entries": [], "records": {"total": 0, "by_type": {}, "internal": 0}, "updated_entry_ids": [],
            "entities_added": [], "cves_seen": {"added": [], "last_seen_bumped": 0}}
    lead = lambda d: {"id": "L", "disposition": d}  # noqa: E731
    with Sandbox() as sb:
        path = rr.WORK / RUN / "cve-stream.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        assert rr.stream_counts(RUN) is None, "no file"
        for doc, want in (({"reads": [{"read": 812}], "leads": []}, "CVE stream: read 812 records, 0 leads, 0 dropped"),
                          ({"reads": [{"read": 9}], "leads": [lead("dropped:gate"), lead("dropped:carried"), lead("entry:x"), lead(None)]}, "CVE stream: read 9 records, 4 leads, 1 dropped"),
                          ({"reads": [], "leads": [lead("dropped:gate")]}, "CVE stream: not read, 1 lead, 1 dropped"), ({"leads": []}, "")):
            path.write_text(json.dumps(doc), encoding="utf-8")
            got = rr.stream_counts(RUN)
            assert want in rr.facts_line({**base, "cve_stream": got}) and (got is None) is (not want), (doc, got)


def test_the_facts_line_counts_the_due_findings():
    base = {"new_entries": [], "records": {"total": 0, "by_type": {}, "internal": 0}, "updated_entry_ids": [],
            "entities_added": [], "cves_seen": {"added": [], "last_seen_bumped": 0}}
    due = lambda d, wait=None: {"id": "due-00000001", "disposition": d, "wait": wait}  # noqa: E731
    with Sandbox():
        path = rr.WORK / RUN / "cve-stream.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        for rows, want in (([], "0 dropped, 0 due findings"), ([due("entry:2026-12-28/a")], "1 due finding (1 with an entry)"),
                           ([due("entry:2026-12-28/a"), due("update:2026-12-01/b"), due("covered"), due("wait"), due("mismatch"), due("scope"), due(None)],
                            "7 due findings (2 with an entry, 1 covered, 1 mismatch, 1 open, 1 scope, 1 wait)")):
            path.write_text(json.dumps({"reads": [{"read": 9}], "leads": [], "due": rows}), encoding="utf-8")
            line = rr.facts_line({**base, "cve_stream": rr.stream_counts(RUN)})
            assert want in line and "next fire" not in line, (want, line)
        path.write_text(json.dumps({"reads": [{"read": 9}], "leads": [], "due": [due("covered")], "due_carried": [due(None)] * 12}), encoding="utf-8")
        assert "1 due finding (1 covered), 12 more for the next fire" in rr.facts_line({**base, "cve_stream": rr.stream_counts(RUN)})


def test_fill_counts_what_the_stream_read_as_swept():
    """A fire without a lead spawns no S8, and nobody else answers for EUVD and GitHub."""
    with Sandbox() as sb:
        work = rr.WORK / RUN
        work.mkdir(parents=True, exist_ok=True)
        (work / "probe.json").write_text(json.dumps({"probed": 3, "probes": {}, "plan": {"S1": {"quiet": ["x"], "new": []}}}), encoding="utf-8")
        for states, want in (({"euvd": {"ok": True}, "github": {"ok": True}}, ["enisa-euvd", "github-advisory", "x"]),
                             ({"euvd": {"ok": False}, "github": {"ok": True}}, ["github-advisory", "x"]), (None, ["x"])):
            if states is None:
                (work / "cve-stream.json").unlink()
            else:
                (work / "cve-stream.json").write_text(json.dumps({"sources": states, "leads": [], "due": []}), encoding="utf-8")
            assert rr.swept_quietly(RUN, json.loads((work / "probe.json").read_text(encoding="utf-8"))) == want


def test_fill_adds_the_facts_line_under_the_notes_heading():
    with Sandbox() as sb:
        saved = (rr.facts, rr.facts_line)
        try:
            rr.facts = lambda rid: {}
            rr.facts_line = lambda f: "- Facts (generated): 0 new entries"
            sb.record.write_text(sb.record.read_text(encoding="utf-8").replace(
                "## Run notes", rr.NOTES_HEADING), encoding="utf-8")
            assert rr.refresh_facts_line(RUN) is True
            body = sb.body()
            assert f"{rr.NOTES_HEADING}\n\n- Facts (generated): 0 new entries\n\nBody text: stays" in body, body
            assert rr.refresh_facts_line(RUN) is False, "already there and fresh"
            assert body.count("- Facts (generated)") == 1
        finally:
            rr.facts, rr.facts_line = saved


def test_init_writes_a_skeleton_the_other_commands_fill():
    with Sandbox() as sb:
        (sb.root / "prompts").mkdir()
        (sb.root / "prompts" / "cti-run.md").write_text("> **Prompt version:** v9.9: bump\n", encoding="utf-8")
        run = "2026-12-04T0355Z-intel"
        args = ["init", run, "--started", "2026-12-04T03:55:10Z", "--window-hours", "24",
                "--gap-hours", "11.25", "--model", "Sonnet 5.5", "--model-id", "claude-sonnet-5-5"]
        assert rr.main(args) == 0
        rec = cm.load_run_record(sb.root / "runs" / "2026-12-04" / f"{run}.md")
        assert rec["kind"] == "intel" and rec["prompt_version"] == "v9.9", rec
        assert rec["window_hours"] == 24 and rec["gap_hours"] in (11.2, 11.3), rec
        assert rec["sub_agents"] in ({}, None) and rec["updated_entry_ids"] in ([], None), rec
        assert rec["started"] == "2026-12-04T03:55:10Z" and rec["model_id"] == "claude-sonnet-5-5"
        assert rec["publish_status"] == "pending" and rec["publish_note"] is None, rec
        assert (sb.root / "work" / run / "main.started_at").read_text().strip() == "2026-12-04T03:55:10Z"
        assert rr.main(args) == 2, "an existing record is never overwritten"
        rr.set_subagent(run, "S1", {"model": "Sonnet 5.5"})
        rr.set_keys(run, {"entries_published": 2})
        rec = cm.load_run_record(sb.root / "runs" / "2026-12-04" / f"{run}.md")
        assert rec["sub_agents"]["S1"]["model"] == "Sonnet 5.5" and rec["entries_published"] == 2, rec
        text = (sb.root / "runs" / "2026-12-04" / f"{run}.md").read_text()
        assert "## Verification & coverage notes" in text
        assert rr.main(["init", "2026-12-04T0355Z-intel", "--started", "03:55", "--window-hours", "1",
                        "--gap-hours", "1", "--model", "x", "--model-id", "y", "--force"]) == 2


def test_init_takes_an_intel_window_from_the_last_sweep():
    with Sandbox() as sb:
        base = ["--model", "x", "--model-id", "y", "--prompt-version", "v9.9"]
        first = sb.root / "runs" / "2026-12-07" / "2026-12-07T0356Z-intel.md"
        first.parent.mkdir(parents=True, exist_ok=True)
        first.write_text('---\nkind: intel\nstarted: "2026-12-07T03:56:00Z"\n---\n', encoding="utf-8")
        run = "2026-12-10T0355Z-intel"
        assert rr.main(["init", run, "--started", "2026-12-10T03:55:56Z", *base]) == 0
        rec = cm.load_run_record(sb.root / "runs" / "2026-12-10" / f"{run}.md")
        assert (rec["gap_hours"], rec["window_hours"]) == (72, 74), rec
        # the record of this fire is no anchor for its own rebuild
        assert rr.main(["init", run, "--started", "2026-12-10T03:55:56Z", *base, "--force"]) == 0
        assert cm.load_run_record(sb.root / "runs" / "2026-12-10" / f"{run}.md")["gap_hours"] == 72
        assert rr.main(["init", "2026-12-10T1406Z-audit", "--started", "2026-12-10T14:06:00Z", *base]) == 2


def test_keys_writes_the_fires_own_keys_from_the_shape():
    with Sandbox() as sb:
        before = sb.body()
        shape = sb.work / "keys.yaml"
        shape.write_text(rr.KEYS_SHAPE, encoding="utf-8")
        assert rr.main(["keys", RUN, "--file", str(shape)]) == 0
        rec = sb.load()
        assert rec["fetch_failures"][0]["status_code"] == 403, rec["fetch_failures"]
        assert rec["fetch_failures"][0]["attempted_methods"] == ["bridge:url", "bridge:extract", "jina"]
        assert "bridge_uses" not in rr.KEYS_SHAPE, "no fire is asked for it since v4.170"
        assert not rec.get("bridge_uses") and rec["sources_changed"][0]["id"] == "example-source"
        assert rec["deep_dive"] is None and not rec.get("entries_dropped_by_verification"), rec
        assert sb.body() == before, "the notes are untouched"
        bad = sb.work / "bad.yaml"
        bad.write_text("fetch_failures:\n  - id: x\n    url_tried: https://a\nentries_published: 4\n"
                       "deep_dive: 2026-12-03/nope\n", encoding="utf-8")
        assert rr.main(["keys", RUN, "--file", str(bad)]) == 2
        assert sb.load()["fetch_failures"][0]["id"] == "unregistered", "a rejected file writes nothing"
        empty = sb.work / "empty.yaml"
        empty.write_text("fetch_failures: []\nbridge_uses:\n", encoding="utf-8")
        assert rr.main(["keys", RUN, "--file", str(empty)]) == 0
        rec = sb.load()
        assert rec["fetch_failures"] in ([], None) and rec["bridge_uses"] in ([], None), rec
        assert rec["sources_changed"][0]["id"] == "example-source", "a key left out is kept"
        assert rr.main(["keys", "--shape"]) == 0
        # a row missing its "- id:" line repeats a key inside one mapping and is refused
        folded = sb.work / "folded.yaml"
        folded.write_text("sources_changed:\n  - id: censys-advisories\n    change: a\n    change: b\n",
                          encoding="utf-8")
        assert rr.main(["keys", RUN, "--file", str(folded)]) == 2
        assert sb.load()["sources_changed"][0]["id"] == "example-source", "a refused file writes nothing"
        # a recovered read is no fetch failure, and an id must be a record's or the sentinel
        (sb.root / "sources").mkdir()
        (sb.root / "sources" / "sources.json").write_text('{"sources": [{"id": "bsi-de"}]}', encoding="utf-8")
        row = ("fetch_failures:\n  - {id: %s, url_tried: https://a, fetch_method: bridge:extract, status_code: 403, "
               "error_class: transport-403, attempted_methods: [bridge:url], mitigation_applied: x, covered_anyway: %s}\n")
        for rid, covered, rc in (("unregistered", "true", 2), ("aargauerzeitung", "false", 2),
                                 ("bsi-de", "false", 0), ("unregistered", "false", 0)):
            f = sb.work / "ff.yaml"
            f.write_text(row % (rid, covered), encoding="utf-8")
            assert rr.main(["keys", RUN, "--file", str(f)]) == rc, (rid, covered)
        # An unquoted comma in a flow map leaves a junk key behind, refused
        cut = sb.work / "cut.yaml"
        cut.write_text("sources_changed:\n  - {id: bsi-de, change: candidate added, reliability A}\n",
                       encoding="utf-8")
        assert rr.main(["keys", RUN, "--file", str(cut)]) == 2
        ok = sb.work / "ok.yaml"
        ok.write_text("sources_changed:\n  - {id: bsi-de, change: \"candidate added, reliability A\", reason: x}\n",
                      encoding="utf-8")
        assert rr.main(["keys", RUN, "--file", str(ok)]) == 0


def test_the_kev_facts_line_names_unreflected_ransomware_flags():
    # A RANSOMWARE row is a KEV flag no covered entry mentions, a decision
    # the facts line dropped
    with Sandbox() as sb:
        (sb.work / "kev-window.txt").write_text(
            "CISA KEV additions since 2026-12-07: 7 (1 not covered by the store)\n\n"
            "  COVERED       2026-12-07  CVE-2026-1  A B\n"
            "  NOT COVERED   2026-12-08  CVE-2026-2  C D\n"
            "  RANSOMWARE    2026-12-09  CVE-2026-1  A B\n", encoding="utf-8")
        kev = rr.kev_window(RUN)
    assert kev == {"additions": 7, "not_covered": 1, "not_covered_rows": 1, "ransomware": 1}, kev
    base = {"new_entries": [], "updated_entry_ids": [], "records": {"total": 0, "internal": 0, "by_type": {}},
            "entities_added": [], "cves_seen": {"added": [], "last_seen_bumped": 0}}
    line = rr.facts_line(dict(base, kev_window=kev))
    assert ("KEV window 7 addition(s), 1 not covered (1 unmentioned), "
            "1 ransomware flag(s) no covered entry mentions") in line, line
    line = rr.facts_line(dict(base, kev_window=dict(kev, to="2026-12-10T03:55Z")))
    assert line.count("mentions, window ending 2026-12-10T03:55Z") == 1, line
    with Sandbox() as sb:
        (sb.work / "kev-window.txt").write_text(
            "CISA KEV additions since 2026-12-07: 0 (0 not covered by the store)\n", encoding="utf-8")
        assert rr._kev_window_ended(RUN).get("to", "").endswith("Z"), rr._kev_window_ended(RUN)


def test_kev_rows_the_fire_closed_are_not_reported_open():
    # 2026-12-16: both Phase 0 rows were covered by the fire (a new entry and
    # an update record) and the facts line still read "2 not covered"
    with Sandbox() as sb:
        (sb.work / "kev-window.txt").write_text(
            "CISA KEV additions since 2026-12-15: 3 (3 not covered by the store)\n\n"
            "  COVERED-STALE 2026-12-15  CVE-2026-11    Broadcom VMware vCenter Server\n"
            "  NOT COVERED   2026-12-15  CVE-2026-12    ONLYOFFICE Workspace\n"
            "  NOT COVERED   2026-12-15  CVE-2026-13    Acme Widget Server\n", encoding="utf-8")
        rp = rr.record_path(RUN)
        rp.parent.mkdir(parents=True, exist_ok=True)
        rp.write_text("---\n---\n- borderline-drop: Acme Widget Server — no constituency install base.\n",
                      encoding="utf-8")
        store = {"CVE-2026-11": {"stale": []}, "CVE-2026-12": {"stale": []}}
        assert rr.kev_left_open(RUN, store) == []
        assert rr.kev_left_open(RUN, {"CVE-2026-11": {"stale": ["e"]}}) == ["CVE-2026-11", "CVE-2026-12"]
        kev = rr._kev_window_ended(RUN, store)
    base = {"new_entries": [], "updated_entry_ids": [], "records": {"total": 0, "internal": 0, "by_type": {}},
            "entities_added": [], "cves_seen": {"added": [], "last_seen_bumped": 0}}
    line = rr.facts_line(dict(base, kev_window=kev))
    assert "3 not covered at the fire's start (2 unmentioned, 1 stale), 0 left open, window ending" in line, line
    line = rr.facts_line(dict(base, kev_window=dict(kev, left_open=["CVE-2026-12"])))
    assert "1 left open (CVE-2026-12)" in line, line


def test_truth_counts_read_every_file_shape():
    import tempfile as _tf
    old = rr.WORK
    with _tf.TemporaryDirectory() as d:
        rr.WORK = Path(d)
        work = Path(d) / "2026-12-13T1405Z-audit"
        work.mkdir()
        (work / "truth-TA.yaml").write_text("- {entry: 2026-12-10/a, verdict: held}\n", encoding="utf-8")
        (work / "truth-TB.yaml").write_text("entries:\n  - {entry: 2026-12-11/b, verdict: corrected}\n",
                                            encoding="utf-8")
        (work / "truth-TC.yaml").write_text("entries:\n  2026-12-12/c: {verdict: held}\n", encoding="utf-8")
        try:
            tv, _ = rr.truth_pass_counts("2026-12-13T1405Z-audit")
        finally:
            rr.WORK = old
    assert tv == {"held": 2, "corrected": 1}, tv


def test_kev_window_keeps_the_header_total_and_names_the_split():
    """Retro 2026-12-10#R3: the NOT COVERED row count overwrote the header's
    total, so a window with one unmentioned and one mention-only addition
    read "1 not covered"."""
    import tempfile as _tf
    old = rr.WORK
    with _tf.TemporaryDirectory() as d:
        rr.WORK = Path(d)
        work = Path(d) / RUN
        work.mkdir()
        (work / "kev-window.txt").write_text(
            "CISA KEV additions since 2026-12-06: 12 (2 not covered by the store)\n\n"
            "  COVERED       2026-12-07  CVE-2026-1    A\n"
            "  MENTION-ONLY  2026-12-08  CVE-2026-2    B\n"
            "  NOT COVERED   2026-12-09  CVE-2026-3    C\n", encoding="utf-8")
        try:
            kev = rr.kev_window(RUN)
        finally:
            rr.WORK = old
    assert kev["not_covered"] == 2 and kev["not_covered_rows"] == 1 and kev["mention_only"] == 1, kev
    f = {"new_entries": [], "records": {"total": 0, "by_type": {}, "internal": 0}, "updated_entry_ids": [],
         "entities_added": [], "cves_seen": {"added": [], "last_seen_bumped": 0}, "kev_window": kev}
    line = rr.facts_line(f)
    assert "KEV window 12 addition(s), 2 not covered (1 unmentioned, 1 mention-only)" in line, line


def test_intel_providers_read_and_not_read_stand_on_the_facts_line():
    """docs/adr/0086. A fire without a provider in the profile keeps its line."""
    base = {"new_entries": [], "updated_entry_ids": [], "entities_added": [],
            "records": {"total": 0, "by_type": {}, "internal": 0}, "cves_seen": {"added": [], "last_seen_bumped": 0}}
    item = ('  - id: "{0}"\n    name: "Example {0}"\n    server: "{0}"\n    agents:\n      - "research"\n'
            '    reliability: "B"\n    max_calls: "{1}"\n')
    with Sandbox() as sb:
        assert rr.provider_reads(RUN) is None, "no profile in this root"
        (sb.root / "config").mkdir()
        profile = sb.root / "config" / "org-profile.yaml"
        profile.write_text("intel_providers: []\n", encoding="utf-8")
        assert rr.provider_reads(RUN) is None and "intel providers" not in rr.facts_line(base)
        profile.write_text("intel_providers:\n" + item.format("example-intel", 2) + item.format("second-intel", 5)
                           + item.format("third-intel", 5) + item.format("fourth-intel", 5), encoding="utf-8")
        got = rr.provider_reads(RUN)
        assert [p["id"] for p in got] == ["example-intel", "second-intel", "third-intel", "fourth-intel"], got
        assert all(not p["read"] and p["reason"] == "no agent asked it" for p in got), "no calls file: nobody asked"
        (sb.work / "providers").mkdir()
        (sb.work / "providers" / "calls.tsv").write_text(
            "example-intel\tS5\tanswered\tCVE-2099-0001\twork/x/providers/provider-example-intel-a1.md\n"
            "example-intel\tS5\tempty\tExample Actor\t\n"
            "example-intel\tmain\tfailed\tExample Actor\ttimeout\n"
            "second-intel\tS5\tfailed\tthe window\tno tool of its\t server\n"
            "second-intel\tS5\tfailed\tthe window\tthe server returned an error,   twice\n"
            "third-intel\tS5\tskipped\t\t\n"
            "unknown-intel\tS5\tanswered\tx\ty\n"
            "a line that is no row\n", encoding="utf-8")
        got = {p["id"]: p for p in rr.provider_reads(RUN)}
        assert got["example-intel"] == {"id": "example-intel", "read": True, "calls": 3, "max_calls": 2}, got
        assert got["second-intel"]["reason"] == "the server returned an error, twice" and got["second-intel"]["calls"] == 2, got
        assert got["third-intel"] == {"id": "third-intel", "read": False, "calls": 0, "max_calls": 5, "reason": "no reason on file"}, got
        line = rr.facts_line({**base, "intel_providers": list(got.values())})
        assert ("intel providers: example-intel read (3 of 2 calls, over its limit), second-intel not read (the server returned "
                "an error, twice), third-intel not read (no reason on file), fourth-intel not read (no agent asked it)") in line, line
        profile.write_text("intel_providers:\n  - id: \"x\"\n    url: \"y\"\n", encoding="utf-8")
        assert rr.provider_reads(RUN) is None, "a profile that does not load is the composer's finding"


def test_model_and_timestamp_parsers():
    assert rr.parse_model_line("**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)") == ("Sonnet 5.5", "claude-sonnet-5-5")
    m = rr.parse_model_line("**Model:** Opus 5.5 (`claude-opus-5-5` — container default, env fallback)")
    assert m[0] == "Opus 5.5" and "env fallback" in m[1]
    # The harness sentence copied whole parses to the name and the id
    raw = "You are powered by the model named Sonnet 5.5. The exact model ID is claude-sonnet-5-5."
    assert rr.parse_model_line("**Model:** " + raw) == ("Sonnet 5.5", "claude-sonnet-5-5")
    assert rr.model_line(raw) == "**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)"
    assert rr.model_line("Anthropic Claude (specific model not determined)") == \
        "**Model:** Anthropic Claude (specific model not determined)"
    ts = rr.parse_timestamps("**Timestamps:** started_at=2026-12-03T05:00:00Z · ended_at=2026-12-03T05:10:00Z")
    assert ts["duration_seconds"] == 600


@contextlib.contextmanager
def _launched(**env):
    """The variables the launcher of a local run exports."""
    os.environ.update({f"CTIPILOT_{k}": v for k, v in env.items()})
    try:
        yield
    finally:
        for k in env:
            del os.environ[f"CTIPILOT_{k}"]


QWEN = {"HARNESS": "opencode", "MODEL_NAME": "Qwen3 Coder 30B", "MODEL_ID": "qwen3-coder:30b"}


def _init(sb, run, *model):
    (sb.root / "prompts").mkdir(exist_ok=True)
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert rr.main(["init", run, "--started", f"{run[:10]}T03:55:00Z", "--window-hours", "24", "--gap-hours", "24",
                        "--prompt-version", "v9.9", *model]) == 0
    return sb.root / "runs" / run[:10] / f"{run}.md", out.getvalue()


def _agents(sb, run):
    """A research sub-agent and a verifier pass that both call themselves Claude."""
    (sb.root / "work" / run / "verification.iter1.md").write_text(
        HEADER.format(s="2026-12-04T05:00:00Z", e="2026-12-04T05:10:00Z", d=600), encoding="utf-8")
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert rr.main(["subagent", run, "S1", "--model-line", "**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)"]) == 0
        assert rr.main(["verification", "ingest", run, "1", "--role", "first"]) == 0
        assert rr.main(["verification", "render", run]) == 0
    return out.getvalue()


def test_without_a_launcher_the_record_is_what_the_agents_typed():
    run = "2026-12-04T0355Z-intel"
    with Sandbox() as sb:
        path, out = _init(sb, run, "--model", "Sonnet 5.5", "--model-id", "claude-sonnet-5-5")
        out += _agents(sb, run)
        rec = cm.load_run_record(path)
        assert "harness" not in path.read_text(encoding="utf-8") and "launcher" not in out, out
        assert path.read_text(encoding="utf-8").startswith(
            "---\nschema: 1\nrun_id: 2026-12-04T0355Z-intel\nkind: intel\ndate: 2026-12-04\n"
            "started: \"2026-12-04T03:55:00Z\"\nmodel: Sonnet 5.5\nmodel_id: claude-sonnet-5-5\nprompt_version: v9.9\n"), \
            path.read_text(encoding="utf-8")[:300]
        for row in (rec, rec["sub_agents"]["S1"], rec["verification"]["iterations"][0]):
            assert (row["model"], row["model_id"]) == ("Sonnet 5.5", "claude-sonnet-5-5"), row
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            try:
                rr.main(["init", "2026-12-05T0355Z-intel", "--started", "2026-12-05T03:55:00Z"])
                raise AssertionError("a cloud fire names its model")
            except SystemExit as exc:
                assert exc.code == 2 and "--model" in err.getvalue(), err.getvalue()


def test_the_launcher_names_harness_and_models_whatever_an_agent_typed():
    run = "2026-12-04T0355Z-intel"
    with Sandbox() as sb, _launched(**QWEN):
        path, out = _init(sb, run, "--model", "Claude Sonnet 4", "--model-id", "claude-sonnet-4")
        assert "launcher configured it. The agent wrote 'claude-sonnet-4'" in out, out
        out = _agents(sb, run)
        assert out.count("The agent wrote 'claude-sonnet-5-5'") == 2, out
        rec = cm.load_run_record(path)
        assert rec["harness"] == "opencode", rec
        for row in (rec, rec["sub_agents"]["S1"], rec["verification"]["iterations"][0]):
            assert (row["model"], row["model_id"]) == ("Qwen3 Coder 30B", "qwen3-coder:30b"), row
        text = path.read_text(encoding="utf-8")
        assert "claude" not in text.lower(), "the record keeps no trace of the wrong name"
        head = (sb.root / "work" / run / "verification.iter1.md").read_text(encoding="utf-8")
        assert "claude-sonnet-5-5" in head, "the agent's own words stay in its report"


def test_sub_agents_can_run_on_a_model_of_their_own():
    run = "2026-12-04T0355Z-intel"
    with Sandbox() as sb, _launched(**QWEN, SUBAGENT_MODEL_NAME="GLM 4.6", SUBAGENT_MODEL_ID="glm-4.6"):
        path, out = _init(sb, run)  # a local run need not name a model
        assert "launcher" not in out, out
        _agents(sb, run)
        rec = cm.load_run_record(path)
        assert (rec["model"], rec["model_id"]) == ("Qwen3 Coder 30B", "qwen3-coder:30b"), rec
        for row in (rec["sub_agents"]["S1"], rec["verification"]["iterations"][0]):
            assert (row["model"], row["model_id"]) == ("GLM 4.6", "glm-4.6"), row


def test_half_a_pair_is_never_completed_from_what_an_agent_said():
    with _launched(MODEL_ID="qwen3-coder:30b"):
        assert rr.true_model(("Claude", "claude-x")) == ("qwen3-coder:30b", "qwen3-coder:30b")
    with _launched(MODEL_NAME=" Qwen3  Coder ", SUBAGENT_MODEL_NAME="", SUBAGENT_MODEL_ID=""):
        assert rr.true_model(("Claude", "claude-x"), sub_agent=True) == ("Qwen3 Coder", "unknown")
    assert rr.launcher_model() is None and rr.true_model(("a", "b"), sub_agent=True) == ("a", "b")


def test_an_empty_or_unknown_run_id_writes_nothing():
    # 2026-12-18 retro R3: `ingest ""` printed a 0/0 line and wrote work/iter3.record.json
    stray = rr.WORK / "iter3.record.json"
    assert rr.main(["verification", "ingest", "", "3", "--role", "post-fix"]) == 2
    assert rr.main(["verification", "ingest", "  ", "3", "--role", "post-fix"]) == 2
    assert rr.main(["facts", "2099-01-01T0000Z-intel"]) == 2
    assert not stray.exists()
    assert not (rr.WORK / "2099-01-01T0000Z-intel").exists()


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

#!/usr/bin/env python3
"""Stdlib tests for tools/session_usage.py: python3 tools/test_session_usage.py"""
from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import tempfile
from pathlib import Path

# The gate of a local run starts this suite with the launcher's variables set.
for _k in [k for k in os.environ if k.startswith("CTIPILOT_")] + ["CLAUDE_CONFIG_DIR"]:
    os.environ.pop(_k, None)

sys.path.insert(0, str(Path(__file__).resolve().parent))
import session_usage as su  # noqa: E402

SID = "11111111-2222-3333-4444-555555555555"
RUN = "2026-12-02T1823Z-intel"


def _call(mid, ts, model, cr, cw=0, out=10, tools=(), split=False):
    usage = {"input_tokens": 2, "cache_creation_input_tokens": cw,
             "cache_read_input_tokens": cr, "output_tokens": out}
    blocks = [{"type": "text", "text": "x"}] + [{"type": "tool_use", "id": t, "name": "Bash"} for t in tools]
    if split:  # the harness writes one line per content block, each repeating usage
        return [{"type": "assistant", "timestamp": ts,
                 "message": {"id": mid, "model": model, "usage": usage, "content": [b]}} for b in blocks]
    return [{"type": "assistant", "timestamp": ts,
             "message": {"id": mid, "model": model, "usage": usage, "content": blocks}}]


def _write(path: Path, docs):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(d) + "\n" for d in docs), encoding="utf-8")


def _fixture(tmp: Path, started="2026-12-02T18:23:00Z", session_start="2026-12-02T18:22:30Z"):
    projects = tmp / "projects"
    root = tmp / "repo"
    (root / "work" / RUN).mkdir(parents=True)
    (root / "work" / RUN / "main.started_at").write_text(started + "\n")
    main = projects / "-home-user" / f"{SID}.jsonl"
    _write(main, [{"type": "user", "timestamp": session_start, "message": {"content": "Read the prompt"}},
                  *_call("m1", "2026-12-02T18:23:05Z", "claude-sonnet-5-5", 0, cw=80_000,
                         tools=["t1"], split=True),
                  *_call("m2", "2026-12-02T18:24:00Z", "claude-sonnet-5-5", 80_000, cw=5_000,
                         tools=["t2", "t3"], split=True),
                  {"type": "system", "subtype": "compact_boundary", "timestamp": "2026-12-02T19:00:00Z"},
                  *_call("m3", "2026-12-02T19:01:00Z", "claude-sonnet-5-5", 30_000, cw=1_000),
                  *_call("syn", "2026-12-02T19:02:00Z", "<synthetic>", 0)])
    sub = projects / "-home-user" / SID / "subagents"
    _write(sub / "agent-a1.jsonl", [
        {"type": "user", "timestamp": "2026-12-02T18:30:00Z",
         "message": {"content": "S1\n2026-12-02 18:30Z\nYour brief is work/x/spawn.S1.md"}},
        *_call("s1", "2026-12-02T18:30:05Z", "claude-sonnet-5-5", 0, cw=38_000, tools=["a"]),
        *_call("s2", "2026-12-02T18:31:00Z", "claude-sonnet-5-5", 38_000, cw=2_000, tools=["b"])])
    (sub / "agent-a1.meta.json").write_text(json.dumps({"agentType": "cti-research", "description": "S1 research"}))
    _write(sub / "agent-a2.jsonl", [
        {"type": "user", "timestamp": "2026-12-02T18:40:00Z",
         "message": {"content": [{"type": "text", "text": "Please measure the whole thing carefully."}]}},
        *_call("h1", "2026-12-02T18:40:05Z", "claude-haiku-5-5", 0, cw=10_000)])
    (sub / "agent-a2.meta.json").write_text(json.dumps({"agentType": "general-purpose",
                                                        "description": "Measure costs"}))
    return projects, root


def test_calls_are_counted_once_per_message_and_priced():
    with tempfile.TemporaryDirectory() as t:
        projects, root = _fixture(Path(t))
        doc = su.collect(RUN, root, projects, SID)
        main = doc["agents"][0]
        assert main["name"] == "main" and main["calls"] == 3, main  # synthetic line skipped
        assert main["tool_calls"] == 3 and main["single_tool_share"] == 0.5, main
        assert main["cache_read"] == 110_000 and main["cache_write"] == 86_000, main
        assert main["prefix"] == 80_002 and main["peak"] == 85_002, main
        assert main["compactions"] == 1, main
        want = (6 * 2.5 + 86_000 * 2.5 + 110_000 * 0.10 + 30 * 10) / 1e6
        assert main["cost_usd_est"] == round(want, 2), (main["cost_usd_est"], want)



def test_one_hour_writes_and_thinking_are_priced_and_counted():
    # 2026-12-03: the routine's main agent writes at the one-hour TTL, priced 4.00 not 2.50
    usage = {"input_tokens": 2, "cache_creation_input_tokens": 100_000, "cache_read_input_tokens": 1_000_000,
             "output_tokens": 20_000, "output_tokens_details": {"thinking_tokens": 12_000},
             "cache_creation": {"ephemeral_1h_input_tokens": 60_000, "ephemeral_5m_input_tokens": 40_000}}
    with tempfile.TemporaryDirectory() as t:
        path = Path(t) / "a.jsonl"
        _write(path, [{"type": "assistant", "timestamp": "2026-12-03T04:00:00Z",
                       "message": {"id": "m", "model": "claude-sonnet-5-5", "usage": usage,
                                   "content": [{"type": "text", "text": "x"}]}}])
        row = su.measure(path, None)
    assert row["cache_write_1h"] == 60_000 and row["thinking"] == 12_000, row
    want = (2 * 2.5 + 40_000 * 2.5 + 60_000 * 4.0 + 1_000_000 * 0.10 + 20_000 * 10) / 1e6
    assert row["cost_usd_est"] == round(want, 2), (row["cost_usd_est"], want)


def test_the_telemetry_line_is_counted_from_the_tool_calls():
    # WebFetch, WebSearch and every fetch_source.py run in a Bash call
    usage = {"input_tokens": 1, "cache_creation_input_tokens": 10, "cache_read_input_tokens": 0, "output_tokens": 1}
    blocks = [{"type": "tool_use", "id": "w1", "name": "WebFetch", "input": {"url": "https://x"}},
              {"type": "tool_use", "id": "s1", "name": "WebSearch", "input": {"query": "q"}},
              {"type": "tool_use", "id": "b1", "name": "Bash", "input": {
                  "command": "python3 tools/fetch_source.py extract A && python3 tools/fetch_source.py extract B"}},
              {"type": "tool_use", "id": "b2", "name": "Bash", "input": {"command": "ls work"}}]
    docs = [{"type": "assistant", "timestamp": "2026-12-02T18:30:05Z",
             "message": {"id": "m1", "model": "claude-sonnet-5-5", "usage": usage, "content": [b]}} for b in blocks]
    with tempfile.TemporaryDirectory() as t:
        path = Path(t) / "a.jsonl"
        _write(path, docs)
        row = su.measure(path, None)
    assert row["telemetry"] == {"webfetch_calls": 1, "websearch_calls": 1, "bridge_fetches": 2}, row


def test_sub_agents_are_named_from_the_spawn_line_and_unknown_models_stay_unpriced():
    with tempfile.TemporaryDirectory() as t:
        projects, root = _fixture(Path(t))
        doc = su.collect(RUN, root, projects, SID)
        names = [a["name"] for a in doc["agents"]]
        assert names == ["main", "S1", "Measure costs"], names
        s1, gp = doc["agents"][1], doc["agents"][2]
        assert s1["type"] == "cti-research" and s1["calls"] == 2 and s1["single_tool_share"] == 1.0, s1
        assert gp["cost_usd_est"] is None and gp["calls"] == 1, gp
        assert doc["totals"]["calls"] == 6, doc["totals"]
        assert doc["totals"]["cost_usd_est"] == round(doc["agents"][0]["cost_usd_est"] + s1["cost_usd_est"], 2)


def test_a_verifier_is_named_by_the_brief_its_spawn_points_at():
    with tempfile.TemporaryDirectory() as t:
        projects, root = _fixture(Path(t))
        sub = projects / "-home-user" / SID / "subagents"
        _write(sub / "agent-v2.jsonl", [
            {"type": "user", "timestamp": "2026-12-02T18:50:00Z",
             "message": {"content": "Verifier, iteration 2, fix-check.\nBrief: work/x/spawn.verify.iter2.md"}},
            *_call("v1", "2026-12-02T18:50:05Z", "claude-sonnet-5-5", 0, cw=20_000)])
        (sub / "agent-v2.meta.json").write_text(json.dumps({"agentType": "cti-verification",
                                                            "description": "Verifier fix-check iteration 2"}))
        names = [a["name"] for a in su.collect(RUN, root, projects, SID)["agents"]]
        assert names == ["main", "S1", "Measure costs", "verify.iter2"], names


def test_a_session_that_began_long_before_the_fire_counts_from_its_stamp():
    with tempfile.TemporaryDirectory() as t:
        projects, root = _fixture(Path(t), session_start="2026-12-02T10:00:00Z")
        doc = su.collect(RUN, root, projects, SID)
        assert doc["scope_since"] == "2026-12-02T18:23:00Z", doc["scope_since"]
        assert doc["agents"][0]["calls"] == 3, doc["agents"][0]
        late = su.collect(RUN, root, projects, SID, since="2026-12-02T18:50:00Z")
        assert late["agents"][0]["calls"] == 1 and [a["name"] for a in late["agents"]] == ["main"], late


def test_heavy_results_are_weighted_by_later_calls_and_end_at_a_compaction():
    def result(tid, chars, ts):
        return {"type": "user", "timestamp": ts,
                "message": {"content": [{"type": "tool_result", "tool_use_id": tid, "content": "x" * chars}]}}
    def use(mid, ts, tid, what):
        return {"type": "assistant", "timestamp": ts,
                "message": {"id": mid, "model": "claude-sonnet-5-5", "usage": {"input_tokens": 1},
                            "content": [{"type": "tool_use", "id": tid, "name": "Bash",
                                         "input": {"command": "cat big", "description": what}}]}}
    with tempfile.TemporaryDirectory() as t:
        path = Path(t) / "a.jsonl"
        _write(path, [use("m1", "2026-12-02T18:00:00Z", "t1", "Read the whole findings file"),
                      result("t1", 9_000, "2026-12-02T18:00:01Z"),
                      use("m2", "2026-12-02T18:01:00Z", "t2", "Grep one passage"),
                      result("t2", 300, "2026-12-02T18:01:01Z"),
                      use("m3", "2026-12-02T18:02:00Z", "t3", "Read before the compaction"),
                      result("t3", 20_000, "2026-12-02T18:02:01Z"),
                      use("m4", "2026-12-02T18:03:00Z", "t4", "x"),
                      {"type": "system", "subtype": "compact_boundary", "timestamp": "2026-12-02T18:04:00Z"},
                      *[use(f"n{i}", f"2026-12-02T18:1{i}:00Z", f"u{i}", "y") for i in range(6)]])
        row = su.measure(path, None)
    heavy = {h["what"].split(" (")[0]: h for h in row["heavy"]}
    assert heavy["Bash: Read the whole findings file"]["later_calls"] == 3, heavy  # m2..m4, then compacted
    assert heavy["Bash: Read before the compaction"]["later_calls"] == 1, heavy  # m4 only, then compacted
    assert row["heavy"][0]["what"].startswith("Bash: Read the whole findings file"), row["heavy"]
    assert row["heavy"][0]["token_reads_est"] == int(9_000 * 3 / su.CHARS_PER_TOKEN), row["heavy"][0]
    tail = [use(f"p{i}", f"2026-12-02T18:3{i}:00Z", f"v{i}", "z") for i in range(4)]
    with tempfile.TemporaryDirectory() as t:  # without a compaction a result is re-read to the end
        path = Path(t) / "b.jsonl"
        _write(path, [use("m1", "2026-12-02T18:00:00Z", "t1", "Read once"),
                      result("t1", 1_000, "2026-12-02T18:00:01Z"), *tail])
        assert su.measure(path, None)["heavy"][0]["later_calls"] == 4
    assert "costliest context additions" in su.render({"run_id": "r", "scope_since": "s", "prices": "p",
                                                       "totals": {**{k: 0 for k in ("calls", "tool_calls",
                                                       "input", "cache_write", "cache_read", "output",
                                                       "compactions")}, "cost_usd_est": None},
                                                       "agents": [{"name": "main", **row}]})


def test_the_context_mix_names_the_classes_that_fill_the_context():
    def use(mid, ts, tid, name, inp, out=10):
        return {"type": "assistant", "timestamp": ts,
                "message": {"id": mid, "model": "claude-sonnet-5-5",
                            "usage": {"input_tokens": 1, "output_tokens": out},
                            "content": [{"type": "tool_use", "id": tid, "name": name, "input": inp}]}}
    def result(tid, chars, ts):
        return {"type": "user", "timestamp": ts,
                "message": {"content": [{"type": "tool_result", "tool_use_id": tid, "content": "x" * chars}]}}
    with tempfile.TemporaryDirectory() as t:
        path = Path(t) / "a.jsonl"
        _write(path, [
            use("m1", "2026-12-02T18:00:00Z", "t1", "Read", {"file_path": "/r/prompts/cti-run.md"}, out=100),
            result("t1", 4_000, "2026-12-02T18:00:01Z"),
            use("m2", "2026-12-02T18:01:00Z", "t2", "Bash",
                {"command": 'R=x && python3 tools/fetch_source.py --run "$R" --max-chars 0 extract https://a/b'}),
            result("t2", 2_000, "2026-12-02T18:01:01Z"),
            use("m3", "2026-12-02T18:02:00Z", "t3", "Bash",
                {"command": "python3 tools/check_run.py 2026-12-02T1823Z-intel --fast"}),
            result("t3", 500, "2026-12-02T18:02:01Z"),
            use("m4", "2026-12-02T18:03:00Z", "t4", "Bash", {"command": "cd /r && grep -n x tools/plan_sweep.py prompts/a.md"}),
            result("t4", 100, "2026-12-02T18:03:01Z"),
            use("m5", "2026-12-02T18:04:00Z", "t5", "Bash", {"command": "ls work"})])
        row = su.measure(path, None)
    mix = row["context_mix"]["results"]
    assert list(mix) == ["Read prompts", "Bash fetch_source extract", "Bash check_run", "Bash grep"], mix
    assert mix["Read prompts"] == {"n": 1, "chars": 4_000, "token_reads_est": int(4_000 * 4 / su.CHARS_PER_TOKEN)}
    assert row["context_mix"]["own_output_token_reads_est"] == 100 * 4 + 10 * 3 + 10 * 2 + 10 * 1, row["context_mix"]
    assert row["telemetry"]["bridge_fetches"] == 1, row["telemetry"]
    with tempfile.TemporaryDirectory() as t:  # own output, too, is re-read only up to a compaction
        path = Path(t) / "b.jsonl"
        _write(path, [use("m1", "2026-12-02T18:00:00Z", "t1", "Bash", {"command": "ls"}, out=100),
                      use("m2", "2026-12-02T18:01:00Z", "t2", "Bash", {"command": "ls"}),
                      {"type": "system", "subtype": "compact_boundary", "timestamp": "2026-12-02T18:02:00Z"},
                      use("m3", "2026-12-02T18:03:00Z", "t3", "Bash", {"command": "ls"}, out=50),
                      use("m4", "2026-12-02T18:04:00Z", "t4", "Bash", {"command": "ls"})])
        row = su.measure(path, None)
    assert row["context_mix"]["own_output_token_reads_est"] == 100 * 1 + 50 * 1, row["context_mix"]


def test_write_saves_usage_json_and_no_transcript_is_not_an_error():
    with tempfile.TemporaryDirectory() as t:
        projects, root = _fixture(Path(t))
        rc = su.main([RUN, "--write", "--session", SID, "--projects", str(projects), "--root", str(root)])
        assert rc == 0
        saved = json.loads((root / "work" / RUN / "usage.json").read_text())
        view = su.facts_view(saved)
        assert view["calls"] == 6 and view["by_agent"][1]["name"] == "S1", view
        empty = Path(t) / "none"
        empty.mkdir()
        rc = su.main([RUN, "--write", "--session", SID, "--projects", str(empty), "--root", str(root)])
        assert rc == 0
        assert su.main([RUN, "--since", "yesterday", "--projects", str(projects), "--root", str(root)]) == 2


@contextlib.contextmanager
def _env(**env):
    os.environ.update(env)
    try:
        yield
    finally:
        for k in env:
            del os.environ[k]


def _main(*args) -> tuple[int, str]:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        rc = su.main([RUN, *args])
    return rc, out.getvalue()


def _local(tmp: Path, model="qwen3-coder:30b"):
    """A session of Claude Code against a local server: the first call has the
    two plain counters, the second no usage, the third no message id either."""
    projects, root = tmp / "projects", tmp / "repo"
    (root / "work" / RUN).mkdir(parents=True)

    def call(uuid, message):
        return {"type": "assistant", "uuid": uuid, "timestamp": "2026-12-02T18:23:05Z", "message": {"model": model, **message}}
    bash = [{"type": "tool_use", "id": "t1", "name": "Bash", "input": {"command": "ls"}}]
    _write(projects / "-home-user" / f"{SID}.jsonl", [
        {"type": "user", "timestamp": "2026-12-02T18:22:30Z", "message": {"content": "Read the prompt"}},
        call("u1", {"id": "m1", "usage": {"input_tokens": 9_000, "output_tokens": 70}, "content": bash}),
        call("u2", {"id": "m2", "content": None}),
        call("u3", {"usage": {"input_tokens": None, "output_tokens": "n/a", "cache_creation": 0}, "content": []})])
    return projects, root


def test_a_local_model_is_counted_and_never_priced():
    with tempfile.TemporaryDirectory() as t:
        projects, root = _local(Path(t))
        where = ("--session", SID, "--projects", str(projects), "--root", str(root))
        rc, out = _main("--write", *where)
        assert rc == 0 and "not priced: no price for qwen3-coder:30b" in out and "USD" not in out, out
        total = next(ln for ln in out.splitlines() if ln.startswith("TOTAL"))
        assert total.split()[1] == "3" and total.split()[-1] == "-", total
        doc = json.loads((root / "work" / RUN / "usage.json").read_text())
        main = doc["agents"][0]
        assert (main["calls"], main["tool_calls"], main["input"], main["output"]) == (3, 1, 9_000, 70), main
        assert main["cost_usd_est"] is None and doc["totals"]["cost_usd_est"] is None, doc["totals"]
        view = su.facts_view(doc)
        assert view["cost_usd_est"] is None and view["by_agent"][0]["cost_usd_est"] is None, view


def test_a_claude_alias_of_a_local_server_gets_no_price():
    with tempfile.TemporaryDirectory() as t:
        projects, root = _local(Path(t), model="claude-sonnet-5-5")
        with _env(CTIPILOT_HARNESS="claude-code", CTIPILOT_MODEL_ID="qwen3-coder:30b"):
            doc = su.collect(RUN, root, projects, SID)
            assert doc["totals"]["calls"] == 3 and doc["totals"]["cost_usd_est"] is None, doc["totals"]
        # A launcher can start Claude too, and without one nothing changes: a call without usage is no call
        with _env(CTIPILOT_HARNESS="claude-code", CTIPILOT_MODEL_ID="claude-sonnet-5-5"):
            assert su.collect(RUN, root, projects, SID)["totals"]["cost_usd_est"] == 0.02
        doc = su.collect(RUN, root, projects, SID)
        assert doc["totals"]["cost_usd_est"] == 0.02 and doc["totals"]["calls"] == 1, doc["totals"]
    assert su.family("qwen3-opus-distill:8b") is None and su.family("claude-opus-5-5[1m]") == "opus"


def test_opencode_has_nothing_to_measure():
    with tempfile.TemporaryDirectory() as t:
        projects, root = _fixture(Path(t))
        with _env(CTIPILOT_HARNESS="opencode"):
            rc, out = _main("--write", "--projects", str(projects), "--root", str(root))
            assert rc == 0 and out.count("\n") == 1 and "nothing measured" in out, out
            assert su.collect(RUN, root, projects) is None, "another session's transcript is not this fire's"
        assert not (root / "work" / RUN / "usage.json").exists()


def test_the_transcripts_follow_the_configuration_directory():
    home = Path.home() / ".claude" / "projects"
    assert su.projects_dir() == home
    with tempfile.TemporaryDirectory() as t:
        with _env(CLAUDE_CONFIG_DIR=t):
            assert su.projects_dir() == home, "no transcripts there yet"
            (Path(t) / "projects").mkdir()
            assert su.projects_dir() == Path(t) / "projects"


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for fn in tests:
        try:
            fn()
            print(f"ok   {fn.__name__}")
        except AssertionError as exc:
            failed += 1
            print(f"FAIL {fn.__name__}: {exc}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    sys.exit(1 if failed else 0)

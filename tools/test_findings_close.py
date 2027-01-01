#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/findings_close.py`.

    python3 tools/test_findings_close.py

The close decides whether a research agent's findings are ready for the main
agent, so it pins: a gap writes nothing, a passage is matched on the cached
body the way the gate matches it (markup and quote marks never matter, a
changed word does), a page with no cached body goes to the by-hand list, the
ledger covers the slice, and the stamps land in the findings file without
disturbing the rest of it.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE))
spec = importlib.util.spec_from_file_location("findings_close_under_test", _HERE / "findings_close.py")
fc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fc)
import fetch_source  # noqa: E402

RUN = "2026-12-03T0355Z-intel"
PAGE = "https://vendor.example/advisory/sa-1"
WF_PAGE = "https://www.cisa.gov/news-events/alerts/2026/12/03/example"
BODY = ("<!-- %s -->\n<h1>Advisory SA-1</h1>\n\n<p>The vendor is aware of <b>limited, targeted</b> exploitation "
        "of CVE-2026-1111.</p>\n<table><tr><td>Widget Server</td><td>5.4.2</td></tr></table>\n" + "<p>Filler prose. </p>" * 60) % PAGE

FINDINGS = """domain: S2
run_id: 2026-12-03T0355Z-intel
model: Sonnet 5.5
model_id: claude-sonnet-5-5
started_at: 2026-12-03T04:00:00Z
self_telemetry: { webfetch_calls: 1, websearch_calls: 0, bridge_fetches: 3 }
items:
  - title: "Widget Server exploited"
    sources:
      - { url: "%s", publisher: "Vendor", date: "2026-12-03", role: primary }
    claims:
      - { text: "limited exploitation", kind: claim, owner: Vendor, source_url: "%s",
          passage: "The vendor is aware of “limited, targeted” exploitation of CVE-2026-1111." }
      - { text: "fixed in 5.4.2", kind: fact, owner: Vendor, source_url: "%s", passage: "Widget Server 5.4.2" }
      - { text: "CISA alert", kind: fact, owner: CISA, source_url: "%s", passage: "CISA released one alert today" }
    evidence:
      - { quote: "%s", attribution: Vendor, source_url: "%s" }
source_ledger:
  - { id: cert-at, attempted: true, transport: probe, in_horizon_items: 0, returned: 0 }
  - { id: heise, attempted: true, transport: probe, in_horizon_items: 0, returned: 0 }
retro:
  friction: none
  cost: none
  suggestion: none
"""


def _work(evidence: str, slice_ids=("cert-at", "heise"), findings: str | None = None) -> Path:
    root = Path(tempfile.mkdtemp())
    work = root / "work" / RUN
    (work / "quote-bodies").mkdir(parents=True)
    key = fetch_source.body_cache_path(PAGE, "html", RUN).name
    (work / "quote-bodies" / key).write_text(BODY, encoding="utf-8")
    text = findings or FINDINGS % (PAGE, PAGE, PAGE, WF_PAGE, evidence, PAGE)
    (work / "findings.S2.yaml").write_text(text, encoding="utf-8")
    (work / "slice.S2.json").write_text(json.dumps([{"id": i} for i in slice_ids]), encoding="utf-8")
    (work / "S2.started_at").write_text("2026-12-03T04:00:05Z\n", encoding="utf-8")
    fc.ROOT = root
    return work


def _run(*args: str) -> tuple[int, str]:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = fc.main([RUN, "S2", *args])
    return rc, buf.getvalue()


def test_an_advisory_without_a_page_to_cite_closes():
    # the definition tells S6 to return such an item, and the close refused it: no ended_at, and the fire waited
    def close(name: str, title: str, more: str = "    summary: No page can be cited. Tried the vendor index and two searches.\n", known='{"advisories": [{"id": "adv-1a2b3c4d"}]}'):
        work = _work("limited, targeted exploitation of CVE-2026-1111")
        (work / f"findings.{name}.yaml").write_text(f'domain: {name}\nitems:\n  - title: "{title}"\n{more}source_ledger: []\nretro: {{ friction: none, cost: none, suggestion: none }}\n', encoding="utf-8")
        if known is not None:
            (work / "advisories.json").write_text(known, encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = fc.main([RUN, name])
        assert (rc == 0) == (work / f"{name}.ended_at").is_file()
        return rc, buf.getvalue()

    for name in ("S6", "S7"):
        rc, out = close(name, "adv-1a2b3c4d Example Gateway 7.4.12")
        assert rc == 0 and "**No page to cite:** adv-1a2b3c4d" in out and "advisory-wait" in out, out
    assert close("S6", "adv-1a2b3c4d Gateway", '    tried: ["vendor index", "web search"]\n    sources: []\n')[0] == 0
    assert close("S6", "adv-1a2b3c4d Gateway", known=None)[0] == close("S6", "adv-1a2b3c4d Gateway", known="{")[0] == 0
    for case in (("S6", "Example Gateway 7.4.12"), ("S6", "adv-0000dead Gateway"), ("S6", "adv-1a2b3c4d Gateway", ""),
                 ("S6", "adv-1a2b3c4d Gateway", '    summary: No page can be cited.\n    claims:\n      - { text: "fixed", kind: fact, owner: Vendor }\n'),
                 ("S1", "adv-1a2b3c4d Example Gateway")):
        rc, out = close(*case)
        assert rc == 1 and "no sources" in out, (case, out)


def test_a_due_finding_without_a_page_to_cite_closes():
    """S8 and S9 return a due finding of the stream that no page states in the same form as S6."""
    def close(name: str, title: str, known='{"leads": [], "due": [{"id": "due-1a2b3c4d"}]}'):
        work = _work("limited, targeted exploitation of CVE-2026-1111")
        (work / f"findings.{name}.yaml").write_text(
            f'domain: {name}\nitems:\n  - title: "{title}"\n    summary: No page can be cited. Tried the vendor index and two searches.\n'
            'source_ledger: []\nretro: { friction: none, cost: none, suggestion: none }\n', encoding="utf-8")
        if known is not None:
            (work / "cve-stream.json").write_text(known, encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            return fc.main([RUN, name]), buf.getvalue()

    for name in ("S8", "S9"):
        rc, out = close(name, "due-1a2b3c4d Example Gateway 7.4.12")
        assert rc == 0 and "**No page to cite:** due-1a2b3c4d" in out and "vuln.py due" in out and " wait " in out and "advisory-wait" not in out, out
    assert close("S8", "due-1a2b3c4d Gateway", None)[0] == close("S8", "due-1a2b3c4d Gateway", "{")[0] == 0, "the main agent's file holds no agent back"
    for name, title in (("S8", "Example Gateway"), ("S8", "due-0000dead Gateway"), ("S8", "adv-1a2b3c4d Gateway"), ("S6", "due-1a2b3c4d Gateway"), ("S1", "due-1a2b3c4d Gateway")):
        rc, out = close(name, title)
        assert rc == 1 and "no sources" in out, (name, title, out)


def test_the_ledger_of_the_stream_agent_rests_on_the_reads_of_the_stream():
    work = _work("limited, targeted exploitation of CVE-2026-1111")
    (work / "slice.S8.json").write_text(json.dumps([{"id": "enisa-euvd"}, {"id": "github-advisory"}]), encoding="utf-8")
    (work / "probe.json").write_text(json.dumps({"probes": {"a": {"state": "quiet"}}}), encoding="utf-8")
    (work / "cve-stream.json").write_text(json.dumps({"sources": {"euvd": {"ok": True}, "github": {"ok": False}}, "leads": [], "due": []}), encoding="utf-8")

    def problems(*rows):
        (work / "findings.S8.yaml").write_text("domain: S8\nitems: []\nsource_ledger:\n" + "".join(f"  - {json.dumps(r)}\n" for r in rows)
                                               + "retro: { friction: none, cost: none, suggestion: none }\n", encoding="utf-8")
        return fc.check(work, "S8")[0]
    row = lambda sid, **more: {"id": sid, "attempted": True, "returned": 0, "transport": "probe", "note": "", **more}  # noqa: E731
    got = problems(row("enisa-euvd"), row("github-advisory"))
    assert len(got) == 1 and "github-advisory" in got[0] and "enisa-euvd" not in got[0], got
    assert not problems(row("enisa-euvd"), row("github-advisory", attempted=False))
    assert any("no row for slice record github-advisory" in p for p in problems(row("enisa-euvd")))


def test_a_complete_sweep_is_stamped_and_returns_the_block():
    work = _work("limited, targeted exploitation of CVE-2026-1111")
    before = (work / "findings.S2.yaml").read_text(encoding="utf-8")
    rc, out = _run()
    assert rc == 0, out
    lines = out.strip().splitlines()
    assert lines[0] == "**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)", lines
    assert lines[1].startswith("**Timestamps:** started_at=2026-12-03T04:00:05Z · ended_at="), lines
    assert "**Findings:** 1 items written to work/2026-12-03T0355Z-intel/findings.S2.yaml" in lines, lines
    assert "**Source ledger:** 2 of 2 slice records attempted" in lines, lines
    assert lines[-2].startswith("**Quotes:** 3 on cached pages, 1 page(s) with no cached body") and WF_PAGE in lines[-2]
    assert lines[-1].startswith("**Liveness:** 1 cited page(s) with no cached body and no url-liveness.tsv row") \
        and WF_PAGE in lines[-1], lines
    after = (work / "findings.S2.yaml").read_text(encoding="utf-8")
    assert "started_at: 2026-12-03T04:00:05Z" in after and "\nended_at: " in after and "\nduration_seconds: " in after
    assert after.count("started_at:") == 1
    # the agent's own text is untouched apart from the three stamps
    strip = lambda t: [ln for ln in t.splitlines() if not ln.startswith(("started_at:", "ended_at:", "duration_seconds:"))]
    assert strip(after) == strip(before)
    assert (work / "S2.ended_at").is_file() and " close 1 items" in (work / "S2.progress").read_text()


def test_a_source_only_page_needs_a_liveness_row_and_a_url_mode_reader_body_is_read():
    src = "https://news.example/story"
    reader = ("<!-- %s -->\nTitle: Story\nURL Source: %s\nMarkdown Content:\n"
              "The vendor is aware of limited, targeted exploitation of CVE-2026-1111.\n" % (PAGE, PAGE))
    work = _work("limited, targeted exploitation of CVE-2026-1111",
                 findings=(FINDINGS % (PAGE, PAGE, PAGE, WF_PAGE, "limited, targeted exploitation", PAGE)).replace(
                     "role: primary }", "role: primary }\n      - { url: \"%s\", publisher: News, date: \"2026-12-03\", role: corroborating }" % src))
    for f in (work / "quote-bodies").iterdir():
        f.unlink()
    (work / "quote-bodies" / fetch_source.body_cache_path(PAGE, "url", RUN).name).write_text(reader, encoding="utf-8")
    problems, d = fc.check(work, "S2")
    assert d["found"] >= 2, (problems, d)
    assert d["no_row"] == sorted([src, WF_PAGE]), d["no_row"]
    (work / "url-liveness.tsv").write_text(f"{src}\t200\t2026-12-03T05:00:00Z\n{WF_PAGE}\t200\t2026-12-03T05:00:00Z\n")
    assert fc.check(work, "S2")[1]["no_row"] == []


def test_a_changed_word_or_a_missing_ledger_row_writes_nothing():
    work = _work("limited, confirmed exploitation of CVE-2026-1111", slice_ids=("cert-at", "heise", "bacs"))
    rc, out = _run()
    assert rc == 1, out
    assert "evidence 1: not on the cached page https://vendor.example/advisory/sa-1" in out, out
    assert "source_ledger: no row for slice record bacs" in out, out
    assert not (work / "S2.ended_at").exists() and "ended_at" not in (work / "findings.S2.yaml").read_text()


def test_what_a_product_is_rests_on_a_passage_of_its_page():
    row = ('    product_summaries:\n      - { product: "Widget Server", text: "%s", source_url: "%s",\n'
           '          passage: "%s" }\nsource_ledger:')
    said = "The vendor is aware of limited, targeted exploitation of CVE-2026-1111."
    base = FINDINGS % (PAGE, PAGE, PAGE, WF_PAGE, "limited, targeted exploitation of CVE-2026-1111", PAGE)
    _work("", findings=base.replace("source_ledger:", row % ("Server software that serves widgets.", PAGE, said), 1))
    rc, out = _run("--check")
    assert rc == 0, out
    _work("", findings=base.replace("source_ledger:", row % ("Server software that serves widgets.", PAGE,
                                                             "Widget Server is the leading platform for widget delivery."), 1))
    rc, out = _run("--check")
    assert rc == 1 and "product summary 1: not on the cached page" in out, out
    _work("", findings=base.replace("source_ledger:", row % ("word " * 36, "", said), 1))
    rc, out = _run("--check")
    assert rc == 1 and "product summary 1: no source_url" in out and "36 words, at most 35" in out, out


def test_a_version_without_quotes_fails_in_the_workers_file_with_the_gates_words():
    table = ('cve_table:\n  - cve: CVE-2026-1111\n    product: "Widget Server"\n    fixed: "5.10"\n'
             '    affected_ranges: [{ product: "Widget Server", introduced: %s, fixed: %s }]\n'
             '    fixed_versions: [%s]\n    ranges_complete: false\nsource_ledger:')
    base = (FINDINGS % (PAGE, PAGE, PAGE, WF_PAGE, "limited, targeted exploitation of CVE-2026-1111", PAGE)).replace(
        "    sources:", '    cves: ["CVE-2026-1111"]\n    affected_products: ["Widget Server"]\n    sources:', 1)
    _work("", findings=base.replace("source_ledger:", table % ('"0"', '"5.10"', '"5.10", "2026-12-05"'), 1))
    rc, out = _run("--check")
    assert rc == 0, out
    # YAML reads the bare forms as 0, 5.1 and a date: the zero of 5.10 is gone before the entry is written
    _work("", findings=base.replace("source_ledger:", table % ("0", "5.10", "5.10, 2026-12-05"), 1))
    rc, out = _run("--check")
    assert rc == 1 and "cve_table row 1 (CVE-2026-1111): affected_ranges[0].fixed is 5.1, a YAML float: quote every " \
        "version" in out, out
    assert "affected_ranges[0].introduced is 0, a YAML int" in out and "fixed_versions[1] is datetime.date" in out, out
    # the same shape check as the entry's: a branch as a pattern is no start, a name the item does not carry no product
    _work("", findings=base.replace("source_ledger:", table % ('"5.x"', '"5.10"', '"5.10"'), 1))
    rc, out = _run("--check")
    assert rc == 1 and "a pattern for a branch and no version" in out, out
    _work("", findings=base.replace("source_ledger:", (table % ('"0"', '"5.10"', '"5.10"')).replace(
        '{ product: "Widget Server", introduced', '{ product: "Widget Client", introduced'), 1))
    rc, out = _run("--check")
    assert rc == 1 and "affected_ranges[0].product 'Widget Client' is none of" in out, out
    # a row without the keys is the worker's old form and is not judged here
    _work("", findings=base.replace("source_ledger:", 'cve_table:\n  - { cve: CVE-2026-1111, fixed: 5.10 }\nsource_ledger:', 1))
    rc, out = _run("--check")
    assert rc == 0, out


def test_an_audit_resweep_answers_for_the_slices_its_brief_names():
    work = _work("limited, targeted exploitation of CVE-2026-1111")
    for n, ids in (("S2", ["cert-at"]), ("S4", ["heise", "ico-uk"])):
        (work / f"slice.{n}.json").write_text(json.dumps([{"id": i} for i in ids]), encoding="utf-8")
    (work / "findings.G2.yaml").write_text((work / "findings.S2.yaml").read_text().replace("domain: S2", "domain: G2"))
    (work / "spawn.G2.md").write_text("G2 takes `work/x/slice.S2.md` and `work/x/slice.S4.md`.\n", encoding="utf-8")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = fc.main([RUN, "G2", "--check"])
    assert rc == 1 and "no row for slice record ico-uk" in buf.getvalue(), buf.getvalue()


def test_a_continuation_keeps_the_first_spawns_start():
    work = _work("limited, targeted exploitation of CVE-2026-1111")
    assert _run()[0] == 0
    (work / "S2.started_at").write_text("2026-12-03T06:30:00Z\n", encoding="utf-8")  # the continuation's stamp
    rc, out = _run()
    assert rc == 0 and "started_at=2026-12-03T04:00:05Z" in out, out


def test_check_mode_writes_nothing():
    work = _work("limited, targeted exploitation of CVE-2026-1111")
    rc, out = _run("--check")
    assert rc == 0 and "**Quotes:** 3 on cached pages" in out, out
    assert not (work / "S2.ended_at").exists() and "ended_at" not in (work / "findings.S2.yaml").read_text()


def test_a_responder_passage_without_a_row_of_its_kind_is_a_warning_not_a_gap():
    work = _work("Attackers forged tokens on 2 December")
    url = "https://x.example/advisory"
    page = ("Review the web server access logs for requests to the login page. "
            "Until a patch ships, turn the portal off. There are no workarounds. Indicators of compromise follow.")
    path = work / "quote-bodies" / fetch_source.body_cache_path(url, "html", RUN).name
    path.write_text(f"<!-- x -->\n<p>{page}</p>\n" + "<p>Filler prose. </p>" * 60, encoding="utf-8")
    item = {"title": "Portal flaw", "sources": [{"url": url}],
            "claims": [{"kind": "fact", "source_url": url, "passage": "turn the portal off"}]}
    lines = fc.missing_kinds(work, [item])
    assert len(lines) == 1 and "detection:" in lines[0] and "interim-mitigation:" in lines[0], lines
    assert "post-compromise-check" not in lines[0], "an indicator list is no check to run"
    assert fc.missing_kinds(work, [{**item, "borderline": True}]) == []
    row = {"kind": "detection", "source_url": url, "passage": "Review the web server access logs"}
    assert fc.missing_kinds(work, [{**item, "claims": [row]}]) == []


def test_a_ledger_row_that_claims_a_probe_needs_one():
    """Five rows of the 2026-12-10 S1 ledger claimed a probe no planner made,
    and behind one of them sat a warning that shipped two days later."""
    probes = {"probes": {"a": {"state": "quiet"}, "b": {"state": "failed"}, "p": {"state": "partial"}}}

    def row(sid, transport="probe", note="probe quiet, no in-window items", attempted=True):
        return {"id": sid, "transport": transport, "note": note, "attempted": attempted}
    bad = lambda *rows: fc.unread_probes(probes, list(rows))  # noqa: E731
    assert not bad(row("a"), row("p")) and not fc.unread_probes(probes, [row("enisa-euvd")], {"enisa-euvd"})
    assert bad(row("enisa-euvd")), "the planner reads it no more, the CVE stream does"
    assert [p.split()[4] for p in bad(row("b"), row("none"))] == ["b", "none"], bad(row("b"), row("none"))
    assert bad(row("b", "probe (HTTP 473)", "known unavailability, not re-probed"))
    assert bad(row("none", "rss", "Probe quiet"))
    for transport, note in (("extract", "probe failed (403), listing read"), ("probe+extract", ""),
                            ("probe", "probe quiet; structured read cisa-kev --since 2026-12-05: six rows"),
                            ("probe", "feed 403 (probe failed); listing read with WebFetch: 12 posts"),
                            ("probe + bridge:ico-uk enforcement", "HTTP 500")):
        assert not bad(row("b", transport, note)), (transport, note)
    assert not bad(row("b", attempted=False)), "an open row says so"
    assert not fc.unread_probes({}, [row("b")]) and not fc.unread_probes(None, [row("b")]), "no plan, no check"


def test_a_ledger_gap_and_an_unknown_requirement_write_nothing():
    text = FINDINGS % (PAGE, PAGE, PAGE, WF_PAGE, "Widget Server 5.4.2", PAGE)
    work = _work("", findings=text.replace('  - title: "Widget Server exploited"\n',
                                           '  - title: "Widget Server exploited"\n    requirements: [RFI-2026-777]\n'))
    (work / "probe.json").write_text(json.dumps({"probes": {"cert-at": {"state": "quiet"}}}), encoding="utf-8")
    problems, _ = fc.check(work, "S2")
    assert any("source_ledger" in p and "heise" in p for p in problems), problems
    assert any("RFI-2026-777" in p for p in problems), problems
    assert len(problems) == 2, problems


def test_broken_yaml_and_bad_names_are_reported():
    _work("", findings="items: [\n  - title: x\n")
    rc, out = _run()
    assert rc == 1 and "does not parse as YAML" in out, out
    assert fc.main([RUN, "main"]) == 2


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"  ok   {t.__name__}")
        except AssertionError as exc:
            failed += 1
            print(f"  FAIL {t.__name__}: {exc}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    sys.exit(1 if failed else 0)

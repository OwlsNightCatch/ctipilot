#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/claim_ledger.py`.

    python3 tools/test_claim_ledger.py

Each case builds a throwaway store in a temporary git repository, so nothing
in the repository is touched and no network is used. The cases pin what a
verifier pass must answer for on an entry the fire updated against a base
commit: the fire's own section, the sentences it changed in the main analysis,
and the sentences it edited inside an EARLIER dated section (tracker row W7-14:
the ledger used to skip those, so a post-fix pass never saw them), while text
the fire left alone stays out.
"""
from __future__ import annotations

import contextlib
import importlib.util
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent


def _load():
    spec = importlib.util.spec_from_file_location("claim_ledger_under_test", _HERE / "claim_ledger.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cl = _load()

RUN = "2026-10-21T0900Z-audit"
EARLIER = "2026-05-12T04:00:00Z"
OWN = "2026-10-21T09:05:00Z"

BASE = f"""---
schema: 1
kind: vulnerability
title: "Example flaw"
headline: "Example flaw"
summary: >
  An example.
discovered_at: "2026-05-10T04:00:00Z"
run_id: 2026-05-10T0400Z-intel
priority: notable
updated_at: "{EARLIER}"
updates:
  - at: "{EARLIER}"
    run_id: 2026-05-12T0400Z-intel
    type: update
    summary: >
      Now exploited.
    fields: [cves, body]
tags: [vulnerability]
---

The vendor fixed the flaw in release 2.1 of the product line ([Vendor, 2026-05-10](https://example.org/advisory)).

## Update — {EARLIER}

The agency added the flaw to its catalogue of exploited flaws ([Agency, 2026-05-12](https://example.org/kev)). The vendor counted four hundred affected customers in its first statement ([Vendor, 2026-05-12](https://example.org/statement)).
"""

RECORD = f"""  - at: "{OWN}"
    run_id: {RUN}
    type: correction
    summary: >
      The customer count is corrected.
    fields: [body]
"""

OWN_SECTION = f"""
## Correction — {OWN}

The vendor's statement gives forty affected customers, not four hundred ([Vendor, 2026-05-12](https://example.org/statement)).
"""


class Store:
    def __init__(self):
        self.dir = Path(tempfile.mkdtemp(prefix="claim-ledger-test-"))
        self.path = self.dir / "entries" / "2026-05-10" / "example-flaw.md"
        self.path.parent.mkdir(parents=True)
        self.path.write_text(BASE, encoding="utf-8")
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.org",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.org"}
        for cmd in (["git", "init", "-q"], ["git", "add", "."], ["git", "commit", "-qm", "base"]):
            subprocess.run(cmd, cwd=self.dir, check=True, env=env, capture_output=True)
        self.base = subprocess.run(["git", "rev-parse", "HEAD"], cwd=self.dir, check=True,
                                   capture_output=True, text=True).stdout.strip()

    def fire(self, earlier_edit: bool):
        """This fire's record and own section; optionally an in-place fix of
        the earlier section's wrong count."""
        text = self.path.read_text(encoding="utf-8")
        text = text.replace("tags: [vulnerability]\n---", RECORD + "tags: [vulnerability]\n---", 1)
        if earlier_edit:
            text = text.replace("counted four hundred affected customers in its first statement",
                                "counted forty affected customers in its first statement")
        self.path.write_text(text + OWN_SECTION, encoding="utf-8")

    def surfaces(self, base: str | None) -> dict[str, list[str]]:
        out: dict[str, list[str]] = {}
        for c in cl.build(RUN, base, root=self.dir):
            out.setdefault(c["surface"], []).append(c["text"])
        return out

    def close(self):
        shutil.rmtree(self.dir, ignore_errors=True)


def _git_or_skip(name: str) -> bool:
    if shutil.which("git") is None:
        print(f"  skip {name}: no git")
        return False
    return True


def test_a_shell_extract_yields_the_body_to_the_reader_copy():
    # 2026-12-19 retro R2: every Acronis notice's extract was the same 1206-byte
    # app shell, listed ahead of the reader's copy that held the text.
    url = "https://security-advisory.acronis.com/advisories/SEC-12765"
    key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
    with tempfile.TemporaryDirectory() as d:
        base = Path(d) / "work" / "R" / "quote-bodies"
        base.mkdir(parents=True)
        (base / f"{key}.extract.txt").write_text("x" * 1206)
        (base / f"{key}.jina.txt").write_text("y" * 3082)
        got = cl._cache_file(url, "R", Path(d))
        assert got.startswith(f"work/R/quote-bodies/{key}.jina.txt  # also ") and got.endswith(".extract.txt"), got
        (base / f"{key}.extract.txt").write_text("x" * 5000)
        got = cl._cache_file(url, "R", Path(d))
        assert got.startswith(f"work/R/quote-bodies/{key}.extract.txt"), got


def test_a_number_no_cited_page_holds_is_listed():
    # 2026-12-19 retro R4: chained clauses re-pointed to a page stating half of them.
    url = "https://example.org/advisory"
    key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
    claims = [{"claim_id": "c1", "entry": "2026-12-19/x", "surface": "body", "kind": "cited", "urls": [url],
               "text": "Build 1.9.3.1039 fixes it, and 54,000 records and 1.8.13.666 were exposed in 2026."},
              {"claim_id": "c2", "entry": "2026-12-19/x", "surface": "body", "kind": "cited", "urls": [url],
               "text": "The page names 54,000 records."},
              {"claim_id": "c3", "entry": "2026-12-19/x", "surface": "body", "kind": "uncited", "urls": [],
               "text": "Version 9.9.9 is uncited."}]
    with tempfile.TemporaryDirectory() as d:
        base = Path(d) / "work" / "R" / "quote-bodies"
        base.mkdir(parents=True)
        (base / f"{key}.extract.txt").write_text("Fixed build: 1.9.3.1039. Some 54'000 records leaked." + " pad" * 60)
        got = cl.unplaced_numbers(claims, "R", Path(d))
    assert got == ["c1 2026-12-19/x (body): 1.8.13.666 not on example.org"], got


def test_earlier_section_edit_is_listed():
    if not _git_or_skip("test_earlier_section_edit_is_listed"):
        return
    s = Store()
    try:
        s.fire(earlier_edit=True)
        got = s.surfaces(s.base)
        earlier = got.get(f"section {EARLIER}", [])
        assert len(earlier) == 1 and "forty affected customers" in earlier[0], earlier
        assert f"section {OWN}" in got, "the fire's own section is always listed"
        assert "body" not in got, "the untouched main analysis stays out"
    finally:
        s.close()


def test_untouched_earlier_section_stays_out():
    if not _git_or_skip("test_untouched_earlier_section_stays_out"):
        return
    s = Store()
    try:
        s.fire(earlier_edit=False)
        got = s.surfaces(s.base)
        assert f"section {EARLIER}" not in got, got.keys()
        assert f"section {OWN}" in got and f"record {OWN}" in got
    finally:
        s.close()


def test_repointed_citation_counts_as_changed():
    if not _git_or_skip("test_repointed_citation_counts_as_changed"):
        return
    s = Store()
    try:
        s.fire(earlier_edit=False)
        text = s.path.read_text(encoding="utf-8").replace(
            "([Agency, 2026-05-12](https://example.org/kev))",
            "([Agency, 2026-05-12](https://example.org/kev-entry))")
        s.path.write_text(text, encoding="utf-8")
        earlier = s.surfaces(s.base).get(f"section {EARLIER}", [])
        assert len(earlier) == 1 and "catalogue of exploited flaws" in earlier[0], earlier
    finally:
        s.close()


def test_without_base_scope_is_unchanged():
    if not _git_or_skip("test_without_base_scope_is_unchanged"):
        return
    s = Store()
    try:
        s.fire(earlier_edit=True)
        got = s.surfaces(None)
        assert f"section {EARLIER}" not in got, "no base: earlier sections are not diffed"
        assert "body" in got, "no base: a declared body is listed whole"
    finally:
        s.close()


def test_ok_rows_need_their_own_passage():
    # The 2026-12-13 audit's TB and TE truth passes defaulted every claim
    # they did not flag to ok by script, with a page note on up to 40 rows or a
    # placeholder in parentheses.
    surfaces = {f"{i:010x}": "body" for i in range(20)}
    surfaces["000000000r"] = "rating"
    honest = [{"claim_id": f"{i:010x}", "verdict": "ok", "passage": f"sentence {i}"} for i in range(12)]
    honest += [{"claim_id": f"{i:010x}", "verdict": "ok", "passage": "Exploited: Yes."} for i in range(12, 19)]
    honest += [{"claim_id": "000000000r", "verdict": "ok", "passage": "(rating judged against the pages)"},
               {"claim_id": f"{19:010x}", "verdict": "unreadable", "passage": "(page unreachable)"}]
    assert cl.row_hygiene(honest, surfaces) == [], cl.row_hygiene(honest, surfaces)
    note = "Vendor blog of 12/11: counts as of that day"
    scripted = [{"claim_id": f"{i:010x}", "verdict": "ok", "passage": note} for i in range(8)]
    scripted += [{"claim_id": f"{i:010x}", "verdict": "ok", "passage": "(uncited sentence, no single passage)"}
                 for i in range(8, 12)]
    out = cl.row_hygiene(scripted, surfaces)
    assert len(out) == 2 and "one passage on 8 ok rows" in out[0] and "4 ok rows carry a note" in out[1], out
    # a passage that only opens with a parenthesis is still a passage
    mixed = [{"claim_id": f"{i:010x}", "verdict": "ok", "passage": f"(context) sentence {i}"} for i in range(6)]
    assert cl.row_hygiene(mixed, surfaces) == []


def test_a_truth_ledger_holds_every_claim_of_its_entries_and_coverage_checks_the_rows():
    root = Path(tempfile.mkdtemp(prefix="claim-ledger-truth-"))
    try:
        path = root / "entries" / "2026-05-10" / "example-flaw.md"
        path.parent.mkdir(parents=True)
        path.write_text(BASE.replace("tags: [vulnerability]\n---", RECORD + "tags: [vulnerability]\n---", 1)
                        + OWN_SECTION, encoding="utf-8")
        work = root / "work" / RUN
        (work / "quote-bodies").mkdir(parents=True)
        key = hashlib.sha1(b"https://example.org/statement").hexdigest()[:16]
        (work / "quote-bodies" / f"{key}.extract.txt").write_text(
            "Example flaw statement. " + "The vendor counted forty affected customers in its statement. " * 10,
            encoding="utf-8")
        line = cl.truth_ledger(RUN, "TA", ["entries/2026-05-10/example-flaw.md"], work, root=root)
        assert "1 entries" in line and "truth-TA.ledger.yaml" in line and "1/" in line, line
        text = (work / "truth-TA.ledger.yaml").read_text(encoding="utf-8")
        # Each cited page once, with its cached body and read mode, and no
        # per-claim passages (they more than doubled a ledger)
        pages = text[text.index("\npages:"):]
        assert '"https://example.org/statement": {fetch: cache, body: work/' in pages, pages
        assert '"https://example.org/kev": {fetch: fresh, body: null' in pages, pages
        assert "    passages:" not in text and "    fetch: cache" in text, text[:800]
        # an unlinked claim is filed under the page its best passage is on, so a
        # pass walking page by page meets it (before the fix 39% sat under none)
        title_id = re.search(r'^  - claim_id: "(\w+)"\n    surface: "title"$', text, re.M).group(1)
        statement = next(l for l in pages.splitlines() if '"https://example.org/statement"' in l)
        assert f"also: [{title_id}" in statement, statement
        surfaces = set(re.findall(r'^    surface: "(.*)"$', text, re.M))
        # the main analysis, both sections and both record summaries, whatever fire wrote them
        assert {"title", "body", f"section {EARLIER}", f"section {OWN}",
                f"record {EARLIER}", f"record {OWN}"} <= surfaces, surfaces
        assert text.count("  # entry: 2026-05-10/example-flaw (") == 1 and "\n    entry:" not in text, text[:600]
        ids = re.findall(r'^  - claim_id: "(\w+)"$', text, re.M)
        rows = "claims:\n" + "".join(f"  - {{claim_id: {i}, verdict: ok, source_url: null, passage: 'line {i}'}}\n"
                                      for i in ids[:-1])
        (work / "truth-TA.claims.yaml").write_text(rows, encoding="utf-8")
        rc, out = cl.truth_coverage(work, "TA")
        assert rc == 1 and f"missing {ids[-1]}" in out, out
        (work / "truth-TA.claims.yaml").write_text(
            rows + f"  - {{claim_id: {ids[-1]}, verdict: F3, source_url: null, passage: ''}}\n", encoding="utf-8")
        rc, out = cl.truth_coverage(work, "TA")
        assert rc == 0 and f"{len(ids)}/{len(ids)} claims answered" in out, out
    finally:
        shutil.rmtree(root, ignore_errors=True)


def _claim(cid, entry, surface, text, urls=(), kind="cited"):
    return {"claim_id": cid, "entry": entry, "surface": surface, "kind": kind,
            "text": text, "urls": list(urls)}


AUDIT_1, FIRE_2, NOW = "2026-10-01T0900Z-audit", "2026-10-10T0400Z-intel", "2026-10-21T0900Z-audit"
PAGE = "https://example.org/statement"


def _reading(verdict="ok", passage="The vendor counted forty customers.", url=PAGE, urls=(PAGE,), weak=False):
    return {"kind": "loop", "pass": "p", "verdict": verdict, "url": url, "urls": tuple(urls), "weak": weak}


def _settled(claim=None, entry=None, seen=None, then=None, now=None):
    c = {**_claim("a" * 10, "2026-05-10/x", "body", "The vendor counted forty customers.", [PAGE]),
         "fetch": "cache", **(claim or {})}
    e = {"priority": "high", "_labelled": "", **(entry or {})}
    seen = [(FIRE_2, [_reading()]), (AUDIT_1, [_reading()])] if seen is None else seen
    row = {"sha256": "aa", "chars": "900"}
    pages = {FIRE_2: {PAGE: {"extract": then or row}}}
    return cl.settled_reason(c, e, seen, lambda run: pages.get(run, {}), {PAGE: {"extract": now or row}})


def test_a_claim_an_audit_and_a_fire_read_ok_on_the_same_page_is_settled():
    # platform review 2026-12-25 F52
    assert _settled()[0], _settled()
    two_audits = [("2026-10-18T0900Z-audit", [_reading()]), (AUDIT_1, [_reading()])]
    assert _settled(seen=two_audits)[1] == "page changed", "no manifest of either audit holds the page"
    # the head of an extract carries the day it was read: same length, other hash
    assert _settled(now={"sha256": "bb", "chars": "900"})[0]
    # an unlinked claim rests on the page its last reader named
    assert _settled(claim={"urls": [], "kind": "record-summary", "surface": "record 2026-05-10"})[0]


def test_what_a_truth_pass_always_reads_again():
    cases = {
        "critical entry": dict(entry={"priority": "critical"}),
        "always read": dict(claim={"surface": "actions[0]"}),
        "labelled line": dict(entry={"_labelled": "**Exposure:** The vendor counted forty customers. More."}),
        "citation changed": dict(claim={"urls": ["https://example.org/other"]}),
        "page not in cache or living": dict(claim={"fetch": "fresh"}),
        "page changed": dict(now={"sha256": "bb", "chars": "950"}),
        "not read ok twice": dict(seen=[(FIRE_2, [_reading()])]),
    }
    for why, kw in cases.items():
        assert _settled(**kw) == (False, why), (why, _settled(**kw))
    for surface in ("title", "headline", "summary", "immediate_action", "rating", "cves[CVE-2026-1000]"):
        assert _settled(claim={"surface": surface}) == (False, "always read"), surface
    # two fires without an audit, a later finding, a reading that quotes nothing
    for seen in ([(FIRE_2, [_reading()]), ("2026-10-09T0400Z-intel", [_reading()])],
                 [(FIRE_2, [_reading("F3"), _reading()]), ("2026-10-09T0400Z-intel", [_reading()]), (AUDIT_1, [_reading()])],
                 [(FIRE_2, [_reading(weak=True)]), (AUDIT_1, [_reading()])]):
        assert _settled(seen=seen) == (False, "not read ok twice"), seen
    # both manifests carry the normalised hash: it decides alone
    assert _settled(then={"text_sha256": "x", "chars": "9"}, now={"text_sha256": "x", "chars": "8"})[0]
    assert not _settled(then={"text_sha256": "x", "chars": "9"}, now={"text_sha256": "y", "chars": "9"})[0]


def test_verdict_rows_reads_every_row_shape():
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "x.claims.yaml"
        f.write_text('claims:\n  - {"claim_id": "aaaaaaaaaa", "verdict": "ok", "source_url": "https://e.org/a,b", '
                     '"passage": "He said \\"no\\", twice"}\n'
                     "  - {claim_id: bbbbbbbbbb, verdict: F3, source_url: null, passage: 'it''s'}\n"
                     "  - claim_id: cccccccccc\n    verdict: unreadable\n    passage: >\n      folded text\n",
                     encoding="utf-8")
        rows = cl._verdict_rows(f)
    assert [(r["claim_id"], r["verdict"]) for r in rows] == [
        ("aaaaaaaaaa", "ok"), ("bbbbbbbbbb", "F3"), ("cccccccccc", "unreadable")], rows
    assert rows[0]["source_url"] == "https://e.org/a,b" and "twice" in rows[0]["passage"], rows[0]
    assert "folded text" in rows[2]["passage"], rows[2]


def _write_pass(root: Path, run: str, name: str, claims: list[dict], verdict="ok", chars=900):
    work = root / "work" / run
    work.mkdir(parents=True, exist_ok=True)
    ledger = f"{name}.ledger.yaml" if name.startswith("truth") else name.replace("verification.", "scope.") + ".yaml"
    (work / ledger).write_text(cl._dump([dict(c) for c in claims], {"run_id": run}), encoding="utf-8")
    (work / f"{name}.claims.yaml").write_text("claims:\n" + "".join(
        "  - " + json.dumps({"claim_id": c["claim_id"], "verdict": verdict, "source_url": PAGE,
                             "passage": f"line for {c['claim_id']}"}) + "\n" for c in claims), encoding="utf-8")
    (work / "bodies.tsv").write_text("url\tmode\tchars\tsha256\tfetched_at\n"
                                     f"{PAGE}\textract\t{chars}\taa\t2026-10-01T09:00:00Z\n", encoding="utf-8")


def test_a_truth_ledger_leaves_settled_claims_out_and_samples_a_tenth():
    root = Path(tempfile.mkdtemp(prefix="claim-ledger-settled-"))
    try:
        path = root / "entries" / "2026-05-10" / "example-flaw.md"
        path.parent.mkdir(parents=True)
        body = "\n\n".join(f"Release number {i} of the product carries the vendor's correction "
                           f"([Vendor, 2026-05-12]({PAGE}))." for i in range(20))
        path.write_text(BASE.split("\nThe vendor fixed")[0] + "\n" + body + "\n", encoding="utf-8")
        claims = cl.entry_claims(cl.cm.load_entry(path, root))
        _write_pass(root, AUDIT_1, "truth-TA", claims)
        _write_pass(root, FIRE_2, "verification.iter1.s1", claims)
        _write_pass(root, NOW, "unused", [])          # this audit's own page manifest
        work = root / "work" / NOW
        (work / "quote-bodies").mkdir()
        key = hashlib.sha1(PAGE.encode()).hexdigest()[:16]
        (work / "quote-bodies" / f"{key}.extract.txt").write_text("The vendor's page. " * 40, encoding="utf-8")
        line = cl.truth_ledger(NOW, "TA", ["entries/2026-05-10/example-flaw.md"], work, root=root)
        text = (work / "truth-TA.ledger.yaml").read_text(encoding="utf-8")
        kept = {c["claim_id"] for c in claims} & cl._load_ids(work / "truth-TA.ledger.yaml")
        settled = [json.loads(l[4:]) for l in (work / "truth-TA.settled.yaml").read_text().splitlines()
                   if l.startswith("  - ")]
        assert {"title", "summary"} <= set(re.findall(r'surface: "(\w+)"', text)), text[:500]
        body_ids = {c["claim_id"] for c in claims if c["surface"] == "body"}
        assert {r["claim_id"] for r in settled} >= body_ids, line
        sampled = {r["claim_id"] for r in settled if r["sampled"]}
        assert len(sampled) == round(len(settled) * cl.SETTLED_SAMPLE) and sampled <= kept, (line, sampled)
        assert not kept & {r["claim_id"] for r in settled if not r["sampled"]}, "a left-out claim is in no row"
        assert text.count("    why: settled-sample\n") == len(sampled)
        assert f"{len(settled)} read ok" in line and "always read" in line, line
        assert AUDIT_1 in settled[0]["read_by"] and FIRE_2 in settled[0]["read_by"], settled[0]
        # the same pass draws the same sample again
        cl.truth_ledger(NOW, "TA", ["entries/2026-05-10/example-flaw.md"], work, root=root)
        assert cl._why_ids(work / "truth-TA.ledger.yaml", "settled-sample") == sampled
        # the sample's verdicts are the defect rate of what was left out
        bad = sorted(sampled)[0]
        (work / "truth-TA.claims.yaml").write_text("claims:\n" + "".join(
            f"  - {{claim_id: {i}, verdict: {'F3' if i == bad else 'ok'}, source_url: null, passage: 'line {i}'}}\n"
            for i in sorted(kept)), encoding="utf-8")
        rc, out = cl.truth_coverage(work, "TA")
        assert rc == 0 and f"settled sample: {len(sampled)}/{len(sampled)} read, 1 defect(s)" in out, out
        assert f"settled sample: {len(sampled)} read, 1 defect(s)" in cl.settled_rate(root), cl.settled_rate(root)
    finally:
        shutil.rmtree(root, ignore_errors=True)


def test_text_written_after_the_last_pass_is_an_unread_fix():
    # the 2026-12-20 audit's 33 fixes after its third pass, read by nobody
    if not _git_or_skip("test_text_written_after_the_last_pass_is_an_unread_fix"):
        return
    s = Store()
    try:
        s.fire(earlier_edit=False)
        work = s.dir / "work" / RUN
        eid = "2026-05-10/example-flaw"
        read = cl.build(RUN, s.base, root=s.dir)
        _write_pass(s.dir, RUN, "verification.iter1", read)
        (work / "base.sha").write_text(s.base + "\n", encoding="utf-8")
        got = cl.unread_fixes([(RUN, [eid])], s.dir)
        assert got == {RUN: []}, ("the pass read every change", got)
        s.path.write_text(s.path.read_text(encoding="utf-8").replace("gives forty affected", "names forty affected"),
                          encoding="utf-8")
        got = cl.unread_fixes([(RUN, [eid])], s.dir)[RUN]
        assert [c["surface"] for c in got] == [f"section {OWN}"] and "names forty" in got[0]["text"], got
        # the next audit's ledger marks it, also where a fix only re-points the citation
        nxt = "2026-10-25T0900Z-audit"
        cl.truth_ledger(nxt, "TA", [str(s.path)], _mk(s.dir / "work" / nxt), root=s.dir)
        assert cl._why_ids(s.dir / "work" / nxt / "truth-TA.ledger.yaml", "unread-fix") == {got[0]["claim_id"]}
        # a later fire's pass that reads it settles the matter
        _write_pass(s.dir, "2026-10-22T0400Z-intel", "verification.iter1", got)
        assert cl.unread_fixes([(RUN, [eid])], s.dir) == {RUN: []}
        s.path.write_text(s.path.read_text(encoding="utf-8").replace(
            "not four hundred ([Vendor, 2026-05-12](https://example.org/statement))",
            "not four hundred ([Vendor, 2026-05-12](https://example.org/statement-2))"), encoding="utf-8")
        assert len(cl.unread_fixes([(RUN, [eid])], s.dir)[RUN]) == 1, "a re-pointed citation was not read"
        (work / "base.sha").write_text("0" * 40, encoding="utf-8")
        assert cl.unread_fixes([(RUN, [eid])], s.dir) == {RUN: None}, "a base outside the clone is not known"
    finally:
        s.close()


def _mk(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def test_tags_and_passages():
    assert "date" in cl.tags("Cisco revised the advisory on 2026-11-30.")
    assert "version" in cl.tags("Fixed in 2.5.8.13 and later.")
    assert "count" in cl.tags("Seven flaws need a low-privilege login.")
    assert "modality" in cl.tags("An attacker could change files.")
    page = ("Intro text. " * 30 + "Central On-Premises 2.5.8.13 and above fixes CVE-2026-137285. "
            + "Other text. " * 30)
    got = cl.passages("Upgrade to 2.5.8.13 to fix CVE-2026-137285", page)
    assert got and "2.5.8.13" in got[0], got
    assert cl.passages("nothing in common here", "zzz " * 100) == []


def test_revision_note_widens_a_boundary():
    # 2026-12-06: the check table's row said "dated 20 November 2026 or later",
    # a dated note in the same row widened it to 19 November, and the claim
    # kept the old boundary. The note is offered beside the window.
    row = ("| State file | `ls -la /etc/state_info` | The file exists, has size 0 and a date of "
           "20 November 2026 or later on a router that does not use AstroWarp. *Added 27 November "
           "2026:* a file dated 19 November counts too. After a restart nothing shows which it was | | ")
    page = ("Intro. " * 120 + "The state file is empty and dated 2026-11-20 or later on a router. "
            + "filler words here. " * 80 + row + "Other. " * 60
            + "*Updated 30 November 2026:* the forum copy changed its wording. " + "tail. " * 40)
    claim = "an empty state file dated 2026-11-20 or later on a router that does not use AstroWarp"
    got = cl.passages(claim, page)
    notes = cl.revision_notes(claim, page, got)
    assert notes and notes[0].startswith("revision note: Added 27 November 2026"), notes
    assert "19 November counts too" in notes[0] and "| |" not in notes[0], notes
    # a note sharing nothing with the claim is never offered, nor one inside the window
    assert cl.revision_notes("Cisco fixed CVE-2026-1 in 17.9", page, got) == []
    assert cl.revision_notes(claim, page, got + [notes[0][len("revision note: "):]]) == []
    assert cl.revision_notes(claim, "no dated notes on this page at all " * 20) == []


def test_revision_bound_claims_are_flagged_with_more_notes():
    # v4.82 (2026-12-06 audit, R2): a claim about a living page's earlier
    # state is flagged, and the scope offers up to three of its dated notes
    page = ("FAQ intro. " * 50
            + "Update November 12: Added the researcher's new exploit claims against Hotfix 2. "
            + "Update November 18: Added Red Hat, Ubuntu and Debian fixed package status for Hotfix 2. "
            + "Update November 19: Red Hat has released fixed packages and Debian a stable fix. "
            + "Body text. " * 50)
    assert cl.revision_bound("Tenable said as of 2026-11-18 that Red Hat had no fix", [page])
    assert cl.revision_bound("the header read 2026-11-24 when first read", [page])
    assert not cl.revision_bound("Red Hat has released fixed packages", [page])
    assert not cl.revision_bound("as of 2026-11-18 Red Hat had no fix", ["no dated notes here " * 20])
    notes = cl.revision_notes("as of November 18 Red Hat Ubuntu Debian had no fixed package for Hotfix 2",
                              page, [], k=3)
    assert len(notes) >= 2 and all(n.startswith("revision note: Update November") for n in notes), notes


def test_passages_prefer_rare_tokens_and_cover_unlinked_claims():
    # a platform list repeats the product and its versions, the sentence that
    # carries the claim names the CVE once: the pointer goes to the sentence
    page = ("Affected platforms: Arista EOS 4.31, Arista EOS 4.30, Arista EOS 4.29, Arista EOS 4.31.1 "
            "exploited? no. " * 4 + "\n" + "x. " * 200 + "Arista confirms CVE-2026-50054 is exploited "
            "in the wild. " + "y. " * 200)
    top = cl.passages("Arista says CVE-2026-50054 is exploited on EOS 4.31", page)
    assert top and "CVE-2026-50054 is exploited" in top[0], top
    import tempfile as _tf
    with _tf.TemporaryDirectory() as d:
        root = Path(d)
        run = "2026-12-03T0355Z-intel"
        work = root / "work" / run
        (work / "quote-bodies").mkdir(parents=True)
        url = "https://vendor.example/kb/1"
        key = __import__("hashlib").sha1(url.encode()).hexdigest()[:16]
        (work / "quote-bodies" / f"{key}.extract.txt").write_text(
            f"<!-- {url} -->\n" + "intro " * 80 + "Eleven CVEs are fixed in build 13.1.0.7034. " + "end " * 80,
            encoding="utf-8")
        claims = [_claim("a" * 10, "E1", "body", "Fixed in 13.1.0.7034.", [url]),
                  _claim("b" * 10, "E1", "summary", "Eleven CVEs, fixed in build 13.1.0.7034.",
                         kind="frontmatter")]
        scope, info = cl.build_scope([dict(c) for c in claims], run_id=run, iteration=1, role="first",
                                     work=work, root=root)
        summ = next(c for c in scope if c["claim_id"] == "b" * 10)
        assert summ.get("passages") and summ["passages"][0].startswith(url + " :: "), summ
        assert "13.1.0.7034" in summ["passages"][0] and url in info["bodies"], info


def test_post_fix_scope_and_shards():
    import json as _json
    import tempfile as _tf
    with _tf.TemporaryDirectory() as d:
        root = Path(d)
        run = "2026-12-03T0355Z-intel"
        work = root / "work" / run
        (work / "quote-bodies").mkdir(parents=True)
        url = "https://vendor.example/blog/post"
        key = __import__("hashlib").sha1(url.encode()).hexdigest()[:16]
        (work / "quote-bodies" / f"{key}.extract.txt").write_text(
            f"<!-- {url} -->\n" + "filler " * 50 + "the flaw affects 4.2.1 and was fixed in 4.2.2 " + "tail " * 50,
            encoding="utf-8")
        (work / "quote-bodies" / f"{key}.html.txt").write_text(
            f"<!-- {url} -->\n<html>" + "<p>raw</p>" * 40 + "</html>", encoding="utf-8")
        old = [_claim("a" * 10, "E1", "body", "The flaw affects 4.2.1.", [url]),
               _claim("b" * 10, "E1", "summary", "Summary of E1.", kind="frontmatter"),
               _claim("c" * 10, "E2", "body", "E2 was seen on 2026-11-30.", [url]),
               _claim("d" * 10, "E3", "body", "Three hosts were hit.", kind="uncited")]
        old += [_claim(f"{i:010d}", "E4", "body", f"Plain sentence number {i} without tags.")
                for i in range(8)]
        (work / "claims.iter1.yaml").write_text(cl._dump(old, {"run_id": run}), encoding="utf-8")
        (work / "verification.iter1.findings.yaml").write_text("- code: F14\n  item: x\n", encoding="utf-8")
        (work / "remediation.iter1.txt").write_text("1 | applied | date | reworded\n", encoding="utf-8")
        new = [dict(c) for c in old]
        new[0] = _claim("e" * 10, "E1", "body", "The flaw affects 4.2.1 and 4.2.0.", [url])
        scope, info = cl.build_scope([dict(c) for c in new], run_id=run, iteration=2,
                                     role="post-fix", work=work, sample=0.25, root=root)
        why = {c["claim_id"]: c["why"] for c in scope}
        assert why["e" * 10] == "changed"
        assert why["b" * 10] == "remediated-entry"         # restating field of a touched entry
        assert why["c" * 10] == "class-sweep"              # date class from the remediation file
        assert why["d" * 10] == "class-sweep"              # count class from F14
        assert info["defect_classes"] == ["count", "date"]
        assert sum(1 for c in scope if c["why"] == "random-sample") == 2   # 25% of 8
        changed = next(c for c in scope if c["claim_id"] == "e" * 10)
        # A fix changed the entry, not the page: a static page is read from the cache
        assert changed["fetch"] == "cache" and changed.get("passages")
        assert next(c for c in scope if c["claim_id"] == "c" * 10)["fetch"] == "cache"
        again, _ = cl.build_scope([dict(c) for c in new], run_id=run, iteration=2,
                                  role="post-fix", work=work, sample=0.25, root=root)
        assert [c["claim_id"] for c in again] == [c["claim_id"] for c in scope], "seed not stable"
        # A fix-check re-reads the fixes and what restates them, nothing else
        fx, finfo_fx = cl.build_scope([dict(c) for c in new], run_id=run, iteration=2,
                                      role="fix-check", work=work, sample=0.25, root=root)
        assert {c["claim_id"]: c["why"] for c in fx} == {"e" * 10: "changed", "b" * 10: "remediated-entry"}, fx
        none, _ = cl.build_scope([dict(c) for c in old], run_id=run, iteration=2,
                                 role="fix-check", work=work, sample=0.25, root=root)
        assert none == [], none
        assert "fix-check" in cl.ROLE_TEXT
        brief = cl.brief_text(run, 2, "fix-check", "", None, ["E1"], {}, [], ["1 | F14 | E1 | x"])
        assert "## Deltas" in brief and "remediation.iter1.txt" in brief, brief
        # No review file, no whole-run checks, only the entries holding a changed claim
        upd = {"U1": [{"type": "update", "fields": ["body"]}], "U2": [{"type": "improvement", "internal": True}]}
        brief = cl.brief_text(run, 2, "fix-check", "", {"U1"}, [], upd, [], [])
        assert "entries/U1.md" in brief and "entries/U2.md" not in brief, brief
        assert "entry_record.py review" not in brief and "Read no review file" in brief, brief
        assert "No whole-run checks" in brief and "checks 19 and 20)" not in brief, brief
        # Iteration 3 sweeps the classes iteration 2 found, not iteration 1's
        # (iteration 2 read every date and count claim cold and found them clean)
        (work / "claims.iter2.yaml").write_text(cl._dump(new, {"run_id": run}), encoding="utf-8")
        (work / "verification.iter2.findings.yaml").write_text(
            "- code: F3\n  class: version\n  item: y\n", encoding="utf-8")
        third = [dict(c) for c in new]
        third[2] = _claim("f" * 10, "E2", "body", "E2 was seen on 2026-11-29.", [url])
        s3, i3 = cl.build_scope([dict(c) for c in third], run_id=run, iteration=3,
                                role="post-fix", work=work, sample=0.0, root=root)
        w3 = {c["claim_id"]: c["why"] for c in s3}
        assert i3["defect_classes"] == ["version"], i3
        assert "d" * 10 not in w3, w3                    # count class read clean by iteration 2
        assert w3["f" * 10] == "changed" and w3.get("e" * 10) == "class-sweep", w3
        conf, ic = cl.build_scope([dict(c) for c in third], run_id=run, iteration=3,
                                  role="confirmation", work=work, root=root)
        assert ic["defect_classes"] == ["count", "date", "version"], ic   # header: every class
        assert len(conf) == len(third)
        post = cl.brief_text(run, 2, "post-fix", "", None, [], upd, [], [])
        assert "entry_record.py review" in post and "checks 19 and 20" in post and "entries/U2.md" in post
        full, finfo = cl.build_scope([dict(c) for c in new], run_id=run, iteration=2,
                                     role="confirmation", work=work, root=root)
        assert len(full) == len(new)
        # The sample leaves out claims two passes already read ok
        # (block and flow verdict rows alike); a reworded claim has a new id
        plain = [f"{i:010d}" for i in range(8)]
        (work / "verification.iter1.claims.yaml").write_text(
            "claims:\n" + "".join(f"- {{claim_id: {cid}, verdict: ok}}\n" for cid in plain), encoding="utf-8")
        (work / "verification.iter2.s1.claims.yaml").write_text(
            "claims:\n" + "".join(f"  - claim_id: \"{cid}\"\n    source_url: x\n    verdict: ok\n"
                                  for cid in plain[:6])
            + f"  - claim_id: \"{plain[6]}\"\n    verdict: F3\n", encoding="utf-8")
        oks = cl._ok_readings(work, 3)
        assert oks[plain[0]] == 2 and oks[plain[6]] == 1 and oks[plain[7]] == 1, oks
        s3s, i3s = cl.build_scope([dict(c) for c in third], run_id=run, iteration=3,
                                  role="post-fix", work=work, sample=1.0, root=root)
        sampled = {c["claim_id"] for c in s3s if c["why"] == "random-sample"}
        assert sampled == {"b" * 10, "d" * 10, plain[6], plain[7]}, sampled
        assert i3s["sample_pool"] == (4, 6), i3s
        assert s3s and next(c for c in s3s if c["claim_id"] == "e" * 10)["why"] == "class-sweep"
        # The class sweep leaves out a claim two passes read ok as well
        for p in ("verification.iter1.claims.yaml", "verification.iter2.s1.claims.yaml"):
            with (work / p).open("a", encoding="utf-8") as fh:
                fh.write(f"- {{claim_id: {'e' * 10}, verdict: ok}}\n" if "iter1" in p
                         else f"  - claim_id: \"{'e' * 10}\"\n    verdict: ok\n")
        s3k, i3k = cl.build_scope([dict(c) for c in third], run_id=run, iteration=3,
                                  role="post-fix", work=work, sample=0.0, root=root)
        assert {c["claim_id"] for c in s3k} == {"f" * 10}, s3k
        assert i3k["settled"] == 1, i3k
        for p in ("verification.iter1.claims.yaml", "verification.iter2.s1.claims.yaml"):
            (work / p).unlink()
        # A cold pass reads the cached body; fresh only for a living
        # advisory or a page nobody cached
        mode = {c["claim_id"]: c["fetch"] for c in full}
        assert mode["c" * 10] == "cache" and mode["e" * 10] == "cache", mode
        assert finfo["fresh_pages"] == 0 and finfo["cached_pages"] == 1, finfo
        # The scope names each cited page's cached body file
        both = (f"work/{run}/quote-bodies/{key}.extract.txt  # also work/{run}/quote-bodies/{key}.html.txt")
        assert finfo["bodies"] == {url: both}, finfo["bodies"]
        # The scope closes with one row per page and the claims on it
        dumped = cl._dump(full, {"run_id": run}, finfo["bodies"])
        page_ids = sorted(c["claim_id"] for c in full if url in c["urls"])
        tail = dumped.rstrip().splitlines()[-1]
        assert tail.startswith(f'  "{url}": {{fetch: cache, body: work/{run}/quote-bodies/{key}.extract.txt, '
                               f'other: [work/{run}/quote-bodies/{key}.html.txt], claims: ['), tail
        assert sorted(tail.split("claims: [")[1].split("]")[0].split(", ")) == page_ids, tail
        assert "pages:" not in cl._dump([new[1]], {"run_id": run}, finfo["bodies"])
        assert "pages:" not in cl._dump(full, {"run_id": run}), "a claims snapshot carries no pages block"
        unlinked = dict(new[1], passages=[f"{url} :: the flaw affects 4.2.1"])
        assert f"also: [{'b' * 10}]" in cl._dump([unlinked], {"run_id": run}, finfo["bodies"])
        living = [_claim("f" * 10, "E5", "body", "Fixed in 9.1.", ["https://vendor.example/security/advisory/x"]),
                  _claim("g" * 10, "E5", "body", "Seen in the wild.", ["https://news.example/uncached"])]
        first, _ = cl.build_scope(living + [dict(new[2])], run_id=run, iteration=1, role="first",
                                  work=work, root=root)
        assert [c["fetch"] for c in first] == ["fresh", "fresh", "cache"], first
        # Once a pass of this fire re-read the living advisory (its
        # --fresh read overwrote the cached body after the first pass began),
        # later passes read that copy. Before any pass, or with an older body,
        # it is still fetched fresh.
        import hashlib
        import os as _os
        adv = "https://vendor.example/security/advisory/x"
        akey = hashlib.sha1(adv.encode("utf-8")).hexdigest()[:16]
        abody = root / "work" / run / "quote-bodies" / f"{akey}.extract.txt"
        abody.write_text(f"<!-- {adv} -->\n" + "Fixed in 9.1 per the vendor table. " * 10, encoding="utf-8")
        _os.utime(abody, (1_800_000_000, 1_800_000_000))
        stamp = work / "verify.iter1.s1.started_at"
        stamp.write_text("2027-01-15T08:00:00Z\n", encoding="utf-8")   # 1_800_000_000 is 08:00:00Z
        again2, info2 = cl.build_scope([dict(living[0])], run_id=run, iteration=2, role="confirmation",
                                       work=work, root=root)
        assert again2[0]["fetch"] == "cache" and info2["reread"] == [adv], (again2, info2)
        assert "fetch: cache" in cl._dump(again2, {"run_id": run}, info2["bodies"], info2["reread"])
        assert "fetch: fresh" in cl._dump(again2, {"run_id": run}, info2["bodies"])
        _os.utime(abody, (1_799_999_000, 1_799_999_000))   # read before the first pass began
        older, info3 = cl.build_scope([dict(living[0])], run_id=run, iteration=2, role="confirmation",
                                      work=work, root=root)
        assert older[0]["fetch"] == "fresh" and info3["reread"] == [], older
        # A re-read living page behind a claim's first, uncached page
        # is still known as re-read, so the pages block reads it from the cache
        _os.utime(abody, (1_800_000_000, 1_800_000_000))
        both = _claim("h" * 10, "E5", "body", "Fixed in 9.1 and seen in the wild.",
                      ["https://news.example/uncached", adv])
        mixed, info4 = cl.build_scope([both], run_id=run, iteration=2, role="confirmation",
                                      work=work, root=root)
        assert mixed[0]["fetch"] == "fresh" and info4["reread"] == [adv], info4
        row = [ln for ln in cl._dump(mixed, {"run_id": run}, info4["bodies"], info4["reread"]).splitlines()
               if ln.startswith(f'  "{adv}"')]
        assert row and "fetch: cache" in row[0], row
        stamp.unlink()
        parts = cl.shard(full, 2)
        assert sum(len(p) for p in parts) == len(full)
        for p in parts:
            assert len({c["entry"] for c in p} & {c["entry"] for c in parts[0 if p is parts[1] else 1]}) == 0
        rot = cl.shard(full, 2, offset=1)
        assert [c["claim_id"] for c in rot[0]] == [c["claim_id"] for c in parts[1]]
        _ = _json


def test_cache_text_skips_an_empty_app_shell_for_the_reader_copy():
    # An extract that fell back to an empty single-page-app shell is
    # markup, not the page. The verifier's passages come from the reader copy.
    import hashlib
    import tempfile as _tf
    url = "https://security-advisory.acronis.com/advisories/SEC-12645"
    with _tf.TemporaryDirectory() as d:
        root = Path(d)
        base = root / "work" / "2026-12-04T0355Z-intel" / "quote-bodies"
        base.mkdir(parents=True)
        key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
        (base / f"{key}.extract.txt").write_text(
            f"<!-- {url} -->\n<!DOCTYPE html><html><head><title>Acronis Advisory Database - Acronis</title>"
            "<meta name=\"description\" content=\"x\"></head><body><noscript><strong>Please enable "
            "JavaScript to continue.</strong></noscript><div id=\"app\"></div></body></html>", encoding="utf-8")
        (base / f"{key}.jina.txt").write_text(
            f"<!-- {url} -->\nTitle: SEC-12645\n\nMarkdown Content:\n" + "Remote command execution in the plugin. " * 10,
            encoding="utf-8")
        text = cl._cache_text(url, "2026-12-04T0355Z-intel", root)
        assert text and "Remote command execution" in text and "enable JavaScript" not in text, text


def test_finding_class_tag_feeds_sweep():
    import tempfile as _tf
    with _tf.TemporaryDirectory() as d:
        work = Path(d)
        (work / "verification.iter1.s1.findings.yaml").write_text(
            "- code: F3\n  class: version\n  summary: x\n- code: F4\n  class: nonsense\n",
            encoding="utf-8")
        assert cl._previous_defect_classes(work, 2) == ["version"]


def test_advisory_findings_and_declined_fixes_add_no_class():
    import tempfile as _tf
    with _tf.TemporaryDirectory() as d:
        work = Path(d)
        (work / "verification.iter1.findings.yaml").write_text(
            "- code: F3\n  class: version\n  summary: \"the table says 7.4.2\"\n"
            "- code: F3\n  class: date\n  summary: \"(low confidence) the page may say 2026-11-30\"\n"
            "- code: F11\n  class: scope\n  summary: x\n"
            "- code: F13\n  summary: >\n    (pre-existing) an overlap stated as attribution\n"
            "- code: F4\n  class: count\n  summary: \"(pre-existing) no source gives 143\"\n",
            encoding="utf-8")
        (work / "remediation.iter1.txt").write_text(
            "1 | applied | version | fixed\n2 | declined | fix | passage bears the claim out\n"
            "3 | partial | revision | reworded\n", encoding="utf-8")
        assert cl._previous_defect_classes(work, 2) == ["count", "revision", "version"], \
            cl._previous_defect_classes(work, 2)


def test_gate_lines_keep_every_summary_behind_item_warnings():
    import tempfile as _tf
    with _tf.TemporaryDirectory() as d:
        work = Path(d)
        warns = "".join(f"  WARN quote-literal: 2026-12-03/a: quote {i} not on its page\n" for i in range(6))
        (work / "gate.log").write_text(
            "\n=== check_run.py r --pre-verify at 2026-12-03T05:20:00Z ===\n" + warns +
            "  PASS quote-literal: 4 evidence quote(s) found verbatim\n"
            "  PASS quote-literal: 1 quote(s) not machine-checkable (2026-12-03/a: https://x.example/a)\n"
            "summary: 51 pass · 6 warn · 0 fail\n", encoding="utf-8")
        gate = cl.gate_lines(work)
        assert gate[1:3] == ["PASS quote-literal: 4 evidence quote(s) found verbatim",
                             "PASS quote-literal: 1 quote(s) not machine-checkable (2026-12-03/a: https://x.example/a)"], gate
        assert sum(1 for ln in gate if ln.startswith("WARN")) == 4, gate
        assert "and 2 more WARN or FAIL line(s)" in gate[-2] and gate[-1].startswith("summary:"), gate


def test_cache_text_drops_the_metadata_head_but_keeps_stated_dates():
    head = ("---\ntitle: Acme Gateway 9 advisory\nurl: https://acme.example/a\nhostname: acme.example\n"
            "description: Acme Gateway 9 flaw\nfingerprint: ab\ndate_guess: \"2022-05-03\"\n"
            "date_published: \"2026-12-01\"\ndates_in_text:  # printed in the page\n"
            "  - \"2026-12-02: Update › fixed in 9.1\"\nfetched: \"2026-12-06\"\n---\n## Summary\nThe flaw is fixed in 9.1.\n")
    out = cl._strip_meta_head(head)
    assert out.startswith('date_published: "2026-12-01"\ndates_in_text:  # printed in the page\n'
                          '  - "2026-12-02: Update › fixed in 9.1"\n## Summary'), out
    assert "fetched" not in out, out
    assert "hostname" not in out and "date_guess" not in out and "Acme Gateway 9 advisory" not in out, out
    reader = ("Title: Acme\n\nURL Source: https://acme.example/a\n\nPublished Time: 2026-12-01T00:00:00Z\n\n"
              "Markdown Content:\nThe flaw is fixed in 9.1.")
    assert cl._strip_meta_head(reader) == "Published Time: 2026-12-01T00:00:00Z\nThe flaw is fixed in 9.1."
    assert cl._strip_meta_head("Plain body text.") == "Plain body text."
    assert cl._strip_meta_head("---\nno closing fence") == "---\nno closing fence"


def test_an_absence_claim_lists_every_mention_of_its_names():
    # 2026-12-07: "Gambit does not say whether that ARTEX is ..." needed the
    # page's second ARTEX mention, and three passes read the 58K post whole
    import hashlib
    import tempfile as _tf
    assert cl.mention_terms("Gambit does not tie the actor to the Strix, Cairn and Hermes attacks.") == \
        ["Strix", "Cairn", "Hermes", "Gambit"]
    assert cl.mention_terms("The post does not say whether the victims below belong to that retail campaign.") == \
        ["campaign", "victims", "retail"]
    assert cl.mention_terms("Cairn is used in this campaign.") == []
    run = "2026-12-07T0356Z-intel"
    with _tf.TemporaryDirectory() as d:
        root = Path(d)
        work = root / "work" / run
        (work / "quote-bodies").mkdir(parents=True)
        url = "https://lab.example/blog-posts/ai-attacks"
        key = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
        (work / "quote-bodies" / f"{key}.extract.txt").write_text(
            f"<!-- {url} -->\n" + "filler " * 60 + "The actor Ling, its rebranded ARTEX, used other tools. "
            + "more " * 120 + "ARTEX test markers appeared in push notifications. " + "tail " * 60
            + "We uncovered a campaign against retailers with Cairn. " + "end " * 40, encoding="utf-8")
        (work / "quote-bodies" / f"{key}.html.txt").write_text(
            f"<!-- {url} -->\n<html><body>" + "x " * 150 + "ARTEX one. ARTEX two. ARTEX three. Cairn."
            + "</body></html>", encoding="utf-8")
        claims = [_claim("a" * 10, "E1", "section", "Its example is Ling, its rebranded ARTEX; the lab does not "
                         "say whether that ARTEX is a known framework, and does not tie it to the Strix attacks.",
                         [url]),
                  _claim("b" * 10, "E1", "section", "Ling used other tools against the platform.", [url])]
        scope, _ = cl.build_scope([dict(c) for c in claims], run_id=run, iteration=1, role="first",
                                  work=work, root=root)
        absent = next(c for c in scope if c["claim_id"] == "a" * 10)
        lines = absent.get("mentions") or []
        artex = next(x for x in lines if " :: ARTEX ×2" in x)
        assert "test markers" in artex and "the raw page has 3" in artex, artex
        assert any(" :: Strix ×0: not on the cached body" in x for x in lines), lines
        assert "mentions" not in next(c for c in scope if c["claim_id"] == "b" * 10)
        dumped = cl._dump(scope, {"run_id": run})
        assert "    mentions:  # absence claim" in dumped, dumped
    page = "We uncovered a campaign against retailers. A retail chain was hit."
    got = cl.mentions("It does not say the retail victims belong to it.", "u", [page])
    assert any(" :: retail ×2" in x for x in got), got
    # 2026-12-17 retro R2: a term the page repeats shows two windows, and a
    # claim keeps its six rarest lines
    busy = " ".join(f"Fortinet item {i} ships here." for i in range(9))
    line = cl.mentions("The advisory does not name Fortinet as the finder.", "u", [busy])[0]
    assert " :: Fortinet ×9" in line and line.count("«") == 2 and "(+7 more" in line, line
    lines = [f"u{i} :: T ×{n}: «x»" for i, n in enumerate((9, 0, 3, 12, 1, 5, 7, 2))]
    assert [cl._mention_hits(x) for x in sorted(lines, key=cl._mention_hits)[:cl.MENTION_LINES]] == [0, 1, 2, 3, 5, 7]


def test_uncited_claims_fall_back_to_the_entry_sources():
    import hashlib
    import tempfile as _tf
    run = "2026-12-06T1406Z-audit"
    with _tf.TemporaryDirectory() as d:
        root = Path(d)
        src = "https://acme.example/blog/gateway-flaw"
        (root / "entries" / "2026-12-01").mkdir(parents=True)
        (root / "entries" / "2026-12-01" / "acme.md").write_text(
            "---\ntitle: \"Acme\"\nsources:\n  - url: \"" + src + "\"\n    role: primary\n---\n"
            "Body with [another](https://other.example/post).\n", encoding="utf-8")
        assert cl._entry_pages("2026-12-01/acme", root) == [src, "https://other.example/post"]
        assert cl._entry_pages("2026-12-01/missing", root) == []
        work = root / "work" / run
        (work / "quote-bodies").mkdir(parents=True)
        key = hashlib.sha1(src.encode("utf-8")).hexdigest()[:16]
        (work / "quote-bodies" / f"{key}.extract.txt").write_text(
            f"<!-- {src} -->\n" + "Unrelated filler about routers. " * 20 +
            "Acme confirmed exploitation of the Gateway 9 flaw on 2026-11-28 and shipped 9.1. " +
            "More filler text follows here. " * 20, encoding="utf-8")
        rec = _claim("r" * 10, "2026-12-01/acme", "record 2026-12-06T15:00:00Z",
                     "Acme confirmed exploitation on 2026-11-28 and shipped 9.1.", kind="record-summary")
        scope, _ = cl.build_scope([rec], run_id=run, iteration=1, role="first", work=work, root=root)
        assert scope[0].get("passages") and scope[0]["passages"][0].startswith(src + " :: "), scope
        assert "2026-11-28" in scope[0]["passages"][0], scope


def test_a_cves_row_points_at_its_cve_and_its_fixed_version():
    # Word overlap pointed 22 of 26 cves[] rows at a window without
    # their id (the record's keys sit in every table header), and the fixed
    # version mostly lives in a shared resolution table
    import hashlib
    import tempfile as _tf
    run = "2026-12-02T0355Z-intel"
    with _tf.TemporaryDirectory() as d:
        root = Path(d)
        src = "https://psirt.example/advisory/1"
        (root / "entries" / "2026-12-02").mkdir(parents=True)
        (root / "entries" / "2026-12-02" / "cop.md").write_text(
            "---\ntitle: \"COP\"\nsources:\n  - url: \"" + src + "\"\n    role: primary\n---\nBody.\n",
            encoding="utf-8")
        work = root / "work" / run
        (work / "quote-bodies").mkdir(parents=True)
        key = hashlib.sha1(src.encode("utf-8")).hexdigest()[:16]
        (work / "quote-bodies" / f"{key}.extract.txt").write_text(
            f"<!-- {src} -->\n| CVE | CVSS | Affected | Fixed | Status |\n" + "Intro text. " * 30
            + "Hard-coded credentials allow administrative access (CVE-2026-137285). " + "Detail. " * 60
            + "Command injection in the API (CVE-2026-137288). " + "Detail. " * 60
            + "Resolution: upgrade Central On-Premises to 2.5.8.13 and above. " + "End. " * 30,
            encoding="utf-8")
        text = json.dumps({"id": "CVE-2026-137285", "cvss": "9.8", "status": ["patch-available"],
                           "affected": "below 2.5.8.13", "fixed": "2.5.8.13 and above", "auth": "pre-auth",
                           "vector": "network"})
        row = _claim("c" * 10, "2026-12-02/cop", "cves[CVE-2026-137285]", text, kind="frontmatter")
        gone = _claim("d" * 10, "2026-12-02/cop", "cves[CVE-2026-999999]",
                      text.replace("137285", "999999"), kind="frontmatter")
        scope, _ = cl.build_scope([row, gone], run_id=run, iteration=1, role="first", work=work, root=root)
        got = next(c for c in scope if c["claim_id"] == "c" * 10)
        assert len(got["passages"]) == 2 and "CVE-2026-137285" in got["passages"][0], got
        assert "2.5.8.13 and above" in got["passages"][1], got
        assert "cve_uncached" not in got
        miss = next(c for c in scope if c["claim_id"] == "d" * 10)
        assert miss.get("cve_uncached") is True, miss
        assert "    cve_uncached: true" in cl._dump(scope, {"run_id": run})


def test_a_cves_claim_shows_the_cvss_version_beside_the_score():
    def row(**kw):
        e = {"id": "2026-12-27/x", "cves": [{"id": "CVE-2026-1111", "cvss": "9.3", "status": ["no-patch"], **kw}]}
        return next(c for c in cl._field_claims(e, {"cves"}))
    old, new = row(), row(cvss_version="4.0")
    assert json.loads(new["text"])["cvss_version"] == "4.0"
    assert "cvss_version" not in old["text"] and old["claim_id"] == row(cvss_version=None)["claim_id"], "older rows keep their id"
    # the key is no word to look for: the window with the version wins, not the one that says "version"
    page = ("CVE-2026-1111 affects every version and version again. " + "Filler text. " * 80
            + "CVE-2026-1111 has a score of 9.3 under CVSS:4.0. " + "Filler text. " * 80)
    got = cl.cve_passages("CVE-2026-1111", new["text"], {"https://psirt.example/a": page}, k=1)
    assert "CVSS:4.0" in got[0], got


def test_a_cves_row_points_at_its_fixed_build_not_the_product_version():
    # The 2026-12-10 NemesIIS rows took ".NET Framework 4.8" as the
    # fixed version, found it beside the CVE id and got no fixed-build passage
    page = ("Microsoft .NET Framework 4.8 is affected by CVE-2026-142748. " + "Detail. " * 80
            + "| Windows Server 2016 | KB5137295 | 4.8.4813.0 |" + " End." * 40)
    text = json.dumps({"id": "CVE-2026-142748", "fixed": ".NET Framework 4.8 build 4.8.4813.0 (KB5137295)"})
    got = cl.cve_passages("CVE-2026-142748", text, {"https://msrc.example/a": page})
    assert len(got) == 2 and "4.8.4813.0" in got[1], got
    kb = json.dumps({"id": "CVE-2026-142748", "fixed": "kb5137295"})
    got = cl.cve_passages("CVE-2026-142748", kb, {"https://msrc.example/a": page})
    assert len(got) == 2 and "KB5137295" in got[1], got



def test_a_version_only_the_raw_copy_holds_gets_a_raw_passage():
    # v4.125 (2026-12-13 audit, verify.iter1.s3 and iter3.s2): the Atlassian
    # bulletin's extract dropped the merged Fixed Version cells, the raw HTML
    # copy held 10.3.27 and 11.3.13, and no pass got a passage for them
    import tempfile as _tf
    with _tf.TemporaryDirectory() as d:
        root = Path(d)
        run = "2026-12-13T1406Z-audit"
        work = root / "work" / run
        (work / "quote-bodies").mkdir(parents=True)
        url = "https://vendor.example/security/bulletin-2026-12"
        key = __import__("hashlib").sha1(url.encode()).hexdigest()[:16]
        (work / "quote-bodies" / f"{key}.extract.txt").write_text(
            f"<!-- {url} -->\n" + "intro " * 80 + "| Jira Data Center | CVE-2026-1 | Critical |" + " end" * 80,
            encoding="utf-8")
        (work / "quote-bodies" / f"{key}.html.txt").write_text(
            f"<!-- {url} -->\n<html><body>" + "<p>nav</p>" * 60
            + "<table><tr><td rowspan=2>Jira Data Center</td><td>CVE-2026-1</td>"
            "<td>Fixed Version: 10.3.27, 11.3.13</td></tr></table>" + "<p>foot</p>" * 60 + "</body></html>",
            encoding="utf-8")
        claims = [_claim("a" * 10, "E1", "body", "Jira Data Center is fixed in 10.3.27 and 11.3.13.", [url]),
                  _claim("b" * 10, "E1", "body", "Jira Data Center is affected by CVE-2026-1.", [url])]
        scope, _ = cl.build_scope([dict(c) for c in claims], run_id=run, iteration=1, role="first",
                                  work=work, root=root)
        fixed = next(c for c in scope if c["claim_id"] == "a" * 10)
        assert fixed["passages"][0].startswith(url + " :: (raw page) ") and "10.3.27" in fixed["passages"][0], fixed
        plain = next(c for c in scope if c["claim_id"] == "b" * 10)
        assert not any("(raw page)" in p for p in plain.get("passages") or []), plain
    assert cl.raw_passages("Fixed in 2.0.1.", ["fixed in 2.0.1"], {"u": ["x 2.0.1 y"]}) == []

def test_absence_wording_and_name_suffixes():
    # v4.122 (2026-12-10 review): "prints no" is a limit clause, and a page
    # naming SAML2 mentions SAML
    assert cl.ABSENCE_RE.search("The advisory prints no CVSS score for the SAML flaw.")
    assert cl.ABSENCE_RE.search("Palo Alto lists no fixed build for 10.1.")
    got = cl.mentions("The advisory does not say SAML is enabled by default.", "u",
                      ["Only SAML2 single sign-on configurations are affected. SAMLResponse is unrelated."])
    assert any(" :: SAML ×1:" in x for x in got), got


def test_defect_classes_read_flow_mapping_findings():
    # The 2026-12-10 iteration 2 shard s1 wrote JSON-style findings and
    # none of its ten added a class to the next sweep
    import tempfile as _tf
    with _tf.TemporaryDirectory() as d:
        work = Path(d)
        (work / "verification.iter2.s1.findings.yaml").write_text(
            '- {"code": "F3", "class": "modality", "entry": "e", "summary": "Both pages hedge."}\n'
            '- {"code": "F14", "entry": "e", "summary": "count"}\n'
            '- {"code": "F3", "class": "date", "entry": "e", "url_or_quote": "(low confidence) x", '
            '"summary": "(low confidence) dated"}\n'
            '- {"code": "F11", "class": "revision", "entry": "e", "summary": "Advisory: x"}\n', encoding="utf-8")
        (work / "verification.iter2.s2.findings.yaml").write_text(
            "- code: F3\n  class: version\n  summary: wrong build\n"
            "- code: F4\n  class: scope\n  summary: (pre-existing) still counts\n", encoding="utf-8")
        assert cl._previous_defect_classes(work, 3) == ["count", "modality", "scope", "version"], \
            cl._previous_defect_classes(work, 3)


def test_an_audit_claim_budget_bounds_the_loop_not_the_shards():
    # The budget counts claim checks, shards stay automatic
    import tempfile as _tf
    assert cl.budget_claims(300, 1200, 0) == (True, "claim budget 0+300/1200")
    ok, note = cl.budget_claims(290, 1200, 1000)
    assert ok and note.endswith("this pass spends it, the loop ends after it unless it closes"), note
    assert cl.budget_claims(10, 1200, 1200)[0] is False
    # A spent budget still admits one small fix-check, never a larger pass
    ok, note = cl.budget_claims(12, 1200, 1250, role="fix-check")
    assert ok and "the loop ends after it" in note, note
    assert cl.budget_claims(41, 1200, 1250, role="fix-check")[0] is False
    assert cl.budget_claims(12, 1200, 1250, role="post-fix")[0] is False
    with _tf.TemporaryDirectory() as d:
        work = Path(d)
        for name, n in (("scope.iter1.s1.yaml", 300), ("scope.iter1.s2.yaml", 300),
                        ("scope.iter2.yaml", 207), ("scope.iter3.yaml", 99)):
            (work / name).write_text(f"# run_id: r\n# in_scope: {n}\nclaims:\n", encoding="utf-8")
        (work / "verify.iter1.s1.started_at").write_text("t", encoding="utf-8")
        (work / "verification.iter2.claims.yaml").write_text("claims: []\n", encoding="utf-8")
        # iteration 1 counts once (every shard carries the pass's in_scope),
        # iteration 2 by its verdict file, iteration 3 was never spawned
        assert cl.verifier_claims_logged(work, 4) == 507, cl.verifier_claims_logged(work, 4)
        assert cl.verifier_claims_logged(work, 2) == 300


def test_a_fix_check_under_a_spent_budget_reads_its_most_load_bearing_claims():
    # The 2026-12-20 audit's fix-check of 70 claims was refused whole
    def c(i, entry, why):
        return {"claim_id": f"{i:010x}", "entry": entry, "why": why, "surface": "body", "text": "t"}
    scope = ([c(i, "a", "remediated-entry") for i in range(30)]
             + [c(100 + i, "b", "changed") for i in range(30)]
             + [c(200 + i, "a", "changed") for i in range(15)])
    findings = [{"code": "F3", "entry": "a", "summary": "x", "_decision": ("applied", "")},
                {"code": "F3", "entry": "b", "summary": "(low confidence) x", "_decision": ("applied", "")}]
    kept, unread = cl.trim_fix_check(scope, findings)
    assert len(kept) == 40 and len(unread) == 35, (len(kept), len(unread))
    # changed claims of the truth-fixed entry first, then the other changed ones
    assert all(k["why"] == "changed" for k in kept)
    assert sum(1 for k in kept if k["entry"] == "a") == 15
    assert [k["claim_id"] for k in kept] == [x["claim_id"] for x in scope if x in kept], "ledger order kept"
    small = scope[:12]
    assert cl.trim_fix_check(small, findings) == (small, [])
    # a declined truth finding gives its entry no precedence
    declined = [{"code": "F3", "entry": "a", "summary": "x", "_decision": ("declined", "")}]
    kept, _ = cl.trim_fix_check(scope, declined)
    assert sum(1 for k in kept if k["entry"] == "b") == 30


def test_findings_print_the_line_and_section_each_finding_names():
    # One call gives every finding's target line, no grep per finding
    import tempfile as _tf
    with _tf.TemporaryDirectory() as d:
        root = Path(d)
        f = root / "entries" / "2026-12-20" / "x.md"
        f.parent.mkdir(parents=True)
        f.write_text("---\nheadline: \"Vendor fixes the flaw\"\nupdates:\n  - at: \"2026-12-20T10:00:00Z\"\n"
                     "    summary: >\n      The vendor now lists fixed builds for\n      every supported branch.\n---\n\n"
                     "The [vendor](https://example.org/a) says **the attacker** needs no credentials at all.\n\n"
                     "## Update — 2026-12-20T10:00:00Z\n\nFixed builds are 1.2.3 and 2.0.1 for every branch.\n",
                     encoding="utf-8")
        entry = "2026-12-20/x"
        assert cl.locate(entry, "The vendor says the attacker needs no credentials", root) == \
            "entries/2026-12-20/x.md:10 § main analysis"
        assert cl.locate(entry, "Fixed builds are 1.2.3 and 2.0.1", root).endswith(
            ":14 § ## Update — 2026-12-20T10:00:00Z")
        assert cl.locate(entry, "The vendor now lists fixed builds for every supported branch", root).endswith(
            ":6 § updates[] record 2026-12-20T10:00:00Z")
        assert cl.locate(entry, "Vendor fixes the flaw", root).endswith(":2 § frontmatter headline")
        assert cl.locate(entry, "nothing like this appears anywhere", root) == ""
        # A run record named without its suffix is still found
        rr = root / "runs" / "2026-12-21" / "2026-12-21T0355Z-intel.md"
        rr.parent.mkdir(parents=True)
        rr.write_text("---\nrun_id: 2026-12-21T0355Z-intel\n---\n\n## Notes\n\nThe fire updated three entries.\n",
                      encoding="utf-8")
        assert cl.locate("runs/2026-12-21/2026-12-21T0355Z-intel", "The fire updated three entries", root) == \
            "runs/2026-12-21/2026-12-21T0355Z-intel.md:7 § ## Notes"
        # A finding whose text was fixed since, or quotes a YAML value
        # as JSON, still names its labelled line or frontmatter key
        f.write_text(f.read_text(encoding="utf-8").replace(
            "---\n\nThe [vendor]", "classification:\n  reliability: B\n---\n\n**Exposure:** any host.\n\nThe [vendor]"),
            encoding="utf-8")
        assert cl.locate(entry, "", root, anchor="classification: reliability: B, credibility: 2").endswith(
            ":8 § frontmatter classification"), cl.locate(entry, "", root, anchor="classification: reliability: B")
        assert cl.locate(entry, "an old wording", root, anchor="**Exposure:** an iPhone below 27.3.1").endswith(
            ":12 § main analysis")
        assert cl.locate(entry, "] (and tag x)", root, anchor='"headline": "Vendor fixed"').endswith(
            ":2 § frontmatter headline")
        assert cl.locate(entry, "", root, anchor="no anchor here") == ""
        assert cl._quoted('actions[0]: "Patch every appliance to the fixed build now"') == \
            "Patch every appliance to the fixed build now"
        assert cl._quoted("a claim in the body (https://example.org/a)") == "a claim in the body"


def test_brief_is_written_from_disk_and_never_overwritten():
    import tempfile as _tf
    run = "2026-12-03T0355Z-intel"
    with _tf.TemporaryDirectory() as d:
        root = Path(d)
        (root / "entries").mkdir()
        work = root / "work" / run
        work.mkdir(parents=True)
        (work / "gate.log").write_text(
            "\n=== check_run.py 2026-12-03T0355Z-intel --pre-verify at 2026-12-03T05:00:00Z ===\n"
            "  WARN quote-literal: 1 quote not on its page\n  PASS source-date: 2 dates match\n"
            "summary: 50 pass · 1 warn · 0 fail\n"
            "\n=== check_run.py 2026-12-03T0355Z-intel --pre-verify at 2026-12-03T05:20:00Z ===\n"
            "  PASS quote-literal: 4 evidence quote(s) found verbatim\n"
            "  PASS quote-literal: 1 quote(s) not machine-checkable (2026-12-03/a: https://x.example/a)\n"
            "  PASS citation-tokens: 9 tokens\n"
            "  PASS tool-tests: 20 suites\nsummary: 51 pass · 0 warn · 0 fail\n", encoding="utf-8")
        gate = cl.gate_lines(work)
        # Both lines of a check reach the brief, not only the last
        assert gate == ["check_run.py 2026-12-03T0355Z-intel --pre-verify at 2026-12-03T05:20:00Z",
                        "PASS quote-literal: 4 evidence quote(s) found verbatim",
                        "PASS quote-literal: 1 quote(s) not machine-checkable (2026-12-03/a: https://x.example/a)",
                        "PASS citation-tokens: 9 tokens", "summary: 51 pass · 0 warn · 0 fail"], gate
        text = cl.brief_text(run, 2, "post-fix", ".s1", {"2026-12-03/a"}, ["2026-12-03/a", "2026-12-03/b"],
                             {"2026-11-20/c": [{"type": "update", "fields": ["body", "cves"]}]}, gate)
        assert "scope.iter2.s1.yaml" in text and "verification.iter2.s1.claims.yaml" in text, text
        assert "entries/2026-12-03/a.md" in text and "2026-12-03/b" not in text, text
        assert "2026-11-20/c" not in text and "## Deltas" in text and "remediation.iter1.txt" in text, text
        assert "PASS citation-tokens: 9 tokens" in text and "tool-tests" not in text, text
        first = cl.brief_text(run, 1, "first", "", None, ["2026-12-03/a"],
                              {"2026-11-20/c": [{"type": "update", "fields": ["body"]}]}, [])
        assert "entries/2026-11-20/c.md (update, fields body)" in first and "## Deltas" not in first, first
        assert "no logged gate run" in first, first
        # The close tool, one review file per updated entry, and the
        # run record read by one shard only
        assert f"verify_close.py {run} iter2.s1" in text and "notes.yaml" in text, text
        assert "(yours: the truth of its notes" in text, text
        assert "--diff --out work/" in first and "verify.iter1.review.<k>.md" in first, first
        other = cl.brief_text(run, 2, "post-fix", ".s2", {"2026-12-03/b"}, ["2026-12-03/a", "2026-12-03/b"],
                              {}, gate)
        assert "belongs to shard s1" in other and "(yours:" not in other, other
        assert cl.write_briefs(run, 1, "first", work, None, root) == ["spawn.verify.iter1.md written"]
        (work / "spawn.verify.iter1.md").write_text("edited by the main agent\n", encoding="utf-8")
        assert cl.write_briefs(run, 1, "first", work, None, root) == ["spawn.verify.iter1.md kept"]
        assert (work / "spawn.verify.iter1.md").read_text(encoding="utf-8") == "edited by the main agent\n"


def test_auto_shards_split_by_entry_and_skip_small_shards():
    def scope(sizes):
        out = []
        for e, k in sizes.items():
            out += [_claim(f"{e}{i:08d}", e, "body", "x") for i in range(k)]
        return out
    # one entry is never split, however large
    assert cl.auto_shards(scope({"E1": 120})) == 1
    # a small fire stays one verifier
    assert cl.auto_shards(scope({"E1": 20, "E2": 18})) == 1
    # the 2026-12-02 18:23Z post-fix scopes (68-77 claims, four entries) take two
    assert cl.auto_shards(scope({"E1": 30, "E2": 20, "E3": 15, "E4": 7})) == 2
    # one shard per about 40 claims, capped by the entry count and at eight
    assert cl.auto_shards(scope({"E1": 40, "E2": 40, "E3": 40})) == 3
    # The 2026-12-10 to 12-12 scopes (204 to 280 claims) took six or seven
    # shards of about 40, where a cap of four left 50 to 71 claims in each
    assert cl.auto_shards(scope({f"E{i}": 30 for i in range(9)})) == 7
    assert cl.auto_shards(scope({f"E{i}": 30 for i in range(14)})) == 8
    # a split that would leave a shard under ten claims is not worth its agent
    assert cl.auto_shards(scope({"E1": 70, "E2": 6})) == 1
    parts = cl.shard(scope({"E1": 30, "E2": 20, "E3": 15, "E4": 7}), 2)
    owners = [{c["entry"] for c in part} for part in parts]
    assert not owners[0] & owners[1], owners            # every entry read whole by one verifier
    assert all(len(part) >= cl.AUTO_SHARD_MIN for part in parts)


def test_post_fix_shard_briefs_carry_their_own_deltas():
    import tempfile as _tf
    run = "2026-12-03T0355Z-intel"
    with _tf.TemporaryDirectory() as d:
        root = Path(d)
        (root / "entries").mkdir()
        work = root / "work" / run
        work.mkdir(parents=True)
        (work / "verification.iter1.s1.findings.yaml").write_text(
            "- code: F8\n  entry: 2026-12-03/a\n  summary: range wrong on a\n"
            "- code: F3\n  entry: runs/2026-12-03/2026-12-03T0355Z-intel\n  summary: note on the record\n",
            encoding="utf-8")
        (work / "verification.iter1.s2.findings.yaml").write_text(
            "- code: F9\n  entry: 2026-12-03/b\n  summary: score wrong on b\n", encoding="utf-8")
        (work / "remediation.iter1.txt").write_text(
            "1 | applied | version | range restated from the per-CVE page\n"
            "3 | declined | - | the page states 8.1\n", encoding="utf-8")
        found = cl.prior_findings(work, 1)
        assert [f["_n"] for f in found] == [1, 2, 3] and found[2]["_decision"][0] == "declined"
        parts = [[_claim("a" * 10, "2026-12-03/a", "body", "x")],
                 [_claim("b" * 10, "2026-12-03/b", "body", "y")]]
        cl.write_briefs(run, 2, "post-fix", work, parts, root)
        s1 = (work / "spawn.verify.iter2.s1.md").read_text(encoding="utf-8")
        s2 = (work / "spawn.verify.iter2.s2.md").read_text(encoding="utf-8")
        assert "1. F8 2026-12-03/a: range wrong on a | applied: range restated" in s1, s1
        assert "score wrong on b" not in s1 and "range wrong on a" not in s2, s2
        assert "3. F9 2026-12-03/b: score wrong on b | declined: the page states 8.1" in s2, s2
        # a finding on the run record goes to s1, the shard that owns the record
        assert "note on the record | no decision recorded" in s1 and "note on the record" not in s2
        # a single brief beside a sharded pass is flagged, never spawned
        (work / "spawn.verify.iter3.md").write_text("main agent's own brief\n", encoding="utf-8")
        got = cl.write_briefs(run, 3, "confirmation", work, parts, root)
        assert any(g.startswith("WARNING spawn.verify.iter3.md exists") for g in got), got
        got = cl.write_briefs(run, 2, "post-fix", work, None, root)
        assert any("spawn.verify.iter2.s1.md, spawn.verify.iter2.s2.md exist" in g for g in got), got


def test_an_audit_brief_names_the_audit_report():
    run = "2026-12-06T1405Z-audit"
    first = cl.brief_text(run, 1, "first", "", None, [], {}, [])
    assert "- Audit report: docs/audits/2026-12-06-quality-audit.md (yours:" in first
    other = cl.brief_text(run, 1, "first", ".s2", {"2026-12-06/b"}, [], {}, [])
    assert "Audit report: docs/audits/2026-12-06-quality-audit.md belongs to shard s1" in other
    fix = cl.brief_text(run, 3, "fix-check", "", None, [], {}, [], [])
    assert "only where a fix moved a fact it states" in fix
    intel = cl.brief_text("2026-12-06T0355Z-intel", 1, "first", "", None, [], {}, [])
    assert "Audit report" not in intel


def test_notes_file_fills_every_brief_and_findings_print_numbered():
    import tempfile as _tf
    run = "2026-12-03T0355Z-intel"
    with _tf.TemporaryDirectory() as d:
        root = Path(d)
        (root / "entries").mkdir()
        work = root / "work" / run
        work.mkdir(parents=True)
        parts = [[_claim("a" * 10, "2026-12-03/a", "body", "x")],
                 [_claim("b" * 10, "2026-12-03/b", "body", "y")]]
        cl.write_briefs(run, 1, "first", work, parts, root, notes="- Arista prints Date: November 19.\n")
        for k in (1, 2):
            text = (work / f"spawn.verify.iter1.s{k}.md").read_text(encoding="utf-8")
            assert text.rstrip().endswith("## Notes from the main agent\n\n- Arista prints Date: November 19."), text
        got = cl.write_briefs(run, 1, "first", work, parts, root, notes="late")
        assert all("NOT added" in g for g in got), got
        cl.write_briefs(run, 2, "first", work, None, root)
        assert (work / "spawn.verify.iter2.md").read_text(encoding="utf-8").rstrip().endswith("None.")
        (work / "verification.iter1.s1.md").write_text(
            "**Model:** Sonnet (`x`)\n\n### Verdict\n\nNEEDS_FIXES (truth: 1, editorial: 0)\n", encoding="utf-8")
        (work / "verification.iter1.s2.md").write_text(
            "**Model:** Sonnet (`x`)\n**Verdict:** CLEAN\n", encoding="utf-8")
        (work / "verification.iter1.s1.findings.yaml").write_text(
            "- code: F8\n  class: version\n  entry: 2026-12-03/a\n  summary: range wrong on a\n"
            "  url_or_quote: \"1.2 to 1.4\"\n", encoding="utf-8")
        (work / "verification.iter1.s2.findings.yaml").write_text("[]\n", encoding="utf-8")
        out = cl.findings_text(work, 1)
        assert "verification.iter1.s1.md: NEEDS_FIXES (truth: 1, editorial: 0)" in out, out
        assert "verification.iter1.s2.md: CLEAN" in out and "**Model:** Sonnet" in out, out
        assert "1. F8 version 2026-12-03/a" in out and "   summary: range wrong on a" in out, out
        assert "   url_or_quote: 1.2 to 1.4" in out, out


def test_an_update_puts_the_rating_in_scope_and_a_correction_does_not():
    # v4.122 (2026-12-11 retro R4): an update re-judges the priority, so the
    # rating is a claim of the fire even when the record leaves it alone.
    if not _git_or_skip("test_an_update_puts_the_rating_in_scope_and_a_correction_does_not"):
        return
    st = Store()
    try:
        st.fire(earlier_edit=False)
        assert "rating" not in st.surfaces(None), "a correction leaves the rating out"
        st.path.write_text(st.path.read_text(encoding="utf-8").replace(
            "    type: correction\n    summary: >\n      The customer count", "    type: update\n    summary: >\n"
            "      The customer count", 1), encoding="utf-8")
        got = st.surfaces(None)
        assert len(got.get("rating") or []) == 1 and '"priority": "notable"' in got["rating"][0], got.get("rating")
    finally:
        st.close()


def test_an_update_moving_the_fix_state_puts_the_cves_rows_in_scope():
    # 2026-12-15 retro R2: a cves[] row the record did not name stays in scope
    # when the fire's update section moves the exploitation or fix state.
    if not _git_or_skip("test_an_update_moving_the_fix_state_puts_the_cves_rows_in_scope"):
        return
    st = Store()
    try:
        st.path.write_text(st.path.read_text(encoding="utf-8").replace(
            "updates:\n", "cves:\n  - id: CVE-2026-1111\n    status: mitigation-only\nupdates:\n", 1),
            encoding="utf-8")
        st.fire(earlier_edit=False)
        assert "cves[CVE-2026-1111]" not in st.surfaces(None), "a correction leaves the rows out"
        text = st.path.read_text(encoding="utf-8").replace(
            "    type: correction\n    summary: >\n      The customer count", "    type: update\n    summary: >\n"
            "      The customer count", 1).replace(f"## Correction — {OWN}", f"## Update — {OWN}")
        st.path.write_text(text, encoding="utf-8")
        got = st.surfaces(None)
        assert "cves[CVE-2026-1111]" not in got, "a section that moves no fix or exploitation state leaves them out"
        st.path.write_text(text.replace("not four hundred", "not four hundred, and the fix is out"),
                           encoding="utf-8")
        got = st.surfaces(None)
        assert len(got.get("cves[CVE-2026-1111]") or []) == 1 and "mitigation-only" in got["cves[CVE-2026-1111]"][0], got
    finally:
        st.close()


def test_a_new_registry_record_and_relation_note_are_claims_of_the_entry_naming_them():
    # 2026-12-16 retro R1: registry summaries and relation notes are reader-facing
    # (the entity pages) and sat in no ledger.
    if not _git_or_skip("test_a_new_registry_record_and_relation_note_are_claims_of_the_entry_naming_them"):
        return
    st = Store()
    try:
        reg = st.dir / "entities" / "registry.yaml"
        reg.parent.mkdir()
        old = ('schema: 1\nentities:\n  - key: "actor:old"\n    type: actor\n    name: "Old"\n'
               '    summary: "An actor the store already had."\n')
        reg.write_text(old, encoding="utf-8")
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.org",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.org"}
        for cmd in (["git", "add", "."], ["git", "commit", "-qm", "registry"]):
            subprocess.run(cmd, cwd=st.dir, check=True, env=env, capture_output=True)
        base = subprocess.run(["git", "rev-parse", "HEAD"], cwd=st.dir, check=True,
                              capture_output=True, text=True).stdout.strip()
        reg.write_text(old + '  - key: "actor:new"\n    type: actor\n    name: "New"\n'
                       '    summary: "Extortion group that claims data of example organisations."\n'
                       '    relations:\n      - to: "actor:old"\n        type: overlaps-with\n'
                       '        source: "2026-05-10/example-flaw"\n        note: "The vendor sees shared tooling"\n',
                       encoding="utf-8")
        st.fire(earlier_edit=False)
        got = {c["surface"]: c for c in cl.build(RUN, base, root=st.dir) if c["kind"] == "registry"}
        assert list(got) == ["registry actor:new overlaps-with actor:old"], \
            "the relation binds through its source, the summary needs an entry naming the record"
        st.path.write_text(st.path.read_text(encoding="utf-8").replace(
            "tags: [vulnerability]\n", 'entities: ["actor:new"]\ntags: [vulnerability]\n', 1), encoding="utf-8")
        got = {c["surface"]: c for c in cl.build(RUN, base, root=st.dir) if c["kind"] == "registry"}
        assert set(got) == {"registry actor:new", "registry actor:new overlaps-with actor:old"}, got
        assert got["registry actor:new"]["entry"] == "2026-05-10/example-flaw"
        assert not [c for c in cl.build(RUN, None, root=st.dir) if c["kind"] == "registry"], "no base, no registry claims"
    finally:
        st.close()


def test_structured_versions_join_the_claim_of_their_row_only_where_the_row_has_them():
    def row(**kw):
        e = {"id": "2026-12-31/x", "cves": [{"id": "CVE-2026-1111", "cvss": "9.3", "status": ["no-patch"],
                                             "affected": "All before 41.3", "fixed": "41.3", **kw}]}
        got = cl._field_claims(e, {"cves"})
        assert len(got) == 1, "one claim per row, never one per range"
        return got[0]
    old = row()
    assert not any(k in old["text"] for k in cl.cm.RANGE_ROW_KEYS), old["text"]
    assert old["claim_id"] == cl._cid("2026-12-31/x", "cves[CVE-2026-1111]", json.dumps(
        {"id": "CVE-2026-1111", "cvss": "9.3", "status": ["no-patch"], "affected": "All before 41.3", "fixed": "41.3",
         "auth": None, "vector": None}, ensure_ascii=False)), "a row on file keeps its claim id"
    ranges = [{"product": "Example Server", "introduced": "0", "fixed": "41.3"},
              {"product": "Example Server", "introduced": "42.0", "last_affected": "42.1"}]
    new = row(affected_ranges=ranges, fixed_versions=["41.3"], ranges_complete=True)
    said = json.loads(new["text"])
    assert said["affected_ranges"] == ranges and said["fixed_versions"] == ["41.3"] and said["ranges_complete"] is True
    # an empty statement is a statement: "no range stated" and "not complete" are read too
    empty = json.loads(row(affected_ranges=[], fixed_versions=[], ranges_complete=False)["text"])
    assert empty["affected_ranges"] == [] and empty["ranges_complete"] is False, empty
    assert new["claim_id"] != old["claim_id"] != row(affected_ranges=ranges[:1], fixed_versions=["41.3"],
                                                     ranges_complete=False)["claim_id"]
    # the keys are no words to look for: the window with the boundary wins
    page = ("CVE-2026-1111 in the product: introduced, fixed and last affected are explained here. " + "Filler text. " * 80
            + "CVE-2026-1111: Example Server before 41.3, and 42.0 through 42.1. " + "Filler text. " * 80)
    got = cl.cve_passages("CVE-2026-1111", new["text"], {"https://psirt.example/a": page}, k=1)
    assert "42.0 through 42.1" in got[0], got


def test_every_product_summary_a_fire_wrote_is_a_claim_with_its_page():
    if not _git_or_skip("test_every_product_summary_a_fire_wrote_is_a_claim_with_its_page"):
        return
    st = Store()
    try:
        reg = st.dir / "entities" / "registry.yaml"
        reg.parent.mkdir()
        head = 'schema: 1\nentities:\n'
        bare = ('  - key: "product:example-server"\n    type: product\n    name: Example Server\n    aliases: ["Example Server 4"]\n'
                '  - key: "product:old-gateway"\n    type: product\n    name: Old Gateway\n    aliases: []\n'
                '  - key: "product:old-tool"\n    type: product\n    name: Old Tool\n    aliases: []\n'
                '  - key: "product:kept-suite"\n    type: product\n    name: Kept Suite\n    aliases: []\n'
                '    summary: "Suite of Example Corp (Example Corp, 2026-09-01)."\n')
        reg.write_text(head + bare, encoding="utf-8")
        new = st.dir / "entries" / "2026-10-21" / "new-flaw.md"
        new.parent.mkdir(parents=True)
        new.write_text('---\nschema: 1\nkind: vulnerability\ntitle: "New flaw"\nheadline: "New flaw"\nsummary: >\n  New.\n'
                       f'discovered_at: "2026-10-21T09:00:00Z"\nrun_id: {RUN}\npriority: notable\n'
                       'affected_products: ["Example Server 4"]\ntags: [vulnerability]\n---\n\n'
                       "The vendor fixed the flaw ([Vendor, 2026-10-21](https://example.org/advisory)).\n", encoding="utf-8")
        st.path.write_text(st.path.read_text(encoding="utf-8").replace(
            "priority: notable\n", 'priority: notable\naffected_products: ["Old Gateway"]\n', 1), encoding="utf-8")
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.org",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.org"}
        for cmd in (["git", "add", "."], ["git", "commit", "-qm", "registry"]):
            subprocess.run(cmd, cwd=st.dir, check=True, env=env, capture_output=True)
        base = subprocess.run(["git", "rev-parse", "HEAD"], cwd=st.dir, check=True,
                              capture_output=True, text=True).stdout.strip()
        page = "https://vendor.example/products/example-server"
        reg.write_text(head + bare.replace(
            '    name: Example Server\n    aliases: ["Example Server 4"]\n',
            '    name: Example Server\n    aliases: ["Example Server 4"]\n    summary: "Application server of Example Corp that runs '
            f'business applications (Example Corp, 2026-10-21)."\n    summary_source: "{page}"\n').replace(
            "    name: Old Gateway\n    aliases: []\n",
            '    name: Old Gateway\n    aliases: []\n    summary: "Gateway of Example Corp (Example Corp, 2026-10-21)."\n'
            '    summary_source: "https://vendor.example/products/old-gateway"\n').replace(
            "    name: Old Tool\n    aliases: []\n",
            '    name: Old Tool\n    aliases: []\n    summary: "The leading tool (Example Corp, 2026-10-21)."\n'
            '    summary_source: "https://vendor.example/products/old-tool"\n'), encoding="utf-8")
        st.fire(earlier_edit=False)
        got = {c["surface"]: c for c in cl.build(RUN, base, root=st.dir) if c["kind"] == "registry"}
        # The gate refuses the two summaries no new entry of the fire asked for. The one for a product of an entry
        # the fire updated is read by a pass all the same. The one for a product no entry of the fire names has no
        # entry to belong to, and the summary the fire left alone is no claim of it.
        assert sorted(got) == ["registry product:example-server", "registry product:old-gateway"], list(got)
        claim = got["registry product:example-server"]
        assert claim["entry"] == "2026-10-21/new-flaw" and claim["urls"] == [page], claim
        assert "Application server of Example Corp" in claim["text"]
        updated = "2026-05-10/example-flaw"
        assert got["registry product:old-gateway"]["entry"] == updated, "the updated entry that names the product"
        assert got["registry product:old-gateway"]["urls"] == ["https://vendor.example/products/old-gateway"]
        # the product page is the claim's page and no page of the entry
        work = st.dir / "work" / RUN
        work.mkdir(parents=True)
        scope, _ = cl.build_scope(cl.build(RUN, base, root=st.dir), run_id=RUN, iteration=1, role="first",
                                  work=work, root=st.dir)
        mine = next(c for c in scope if c["surface"] == "registry product:example-server")
        assert mine["urls"] == [page], mine
        assert all(page not in str(c.get("passages") or "") for c in scope if c["kind"] != "registry")
    finally:
        st.close()


def test_a_citation_covers_the_uncited_sentences_before_it():
    # One citation after three sentences names the page for all three,
    # and each sentence stays a claim row of its own
    a, b = "https://a.example/1", "https://b.example/2"
    txt = (f"The flaw sits in the login form of the portal. It needs no account at all. The vendor fixed it in 2.0 "
           f"([A, 2026-12-01]({a}); [B, 2026-12-01]({b})). The last sentence stands alone here.\n\n"
           "A paragraph without any citation has no page.\n\n"
           f"**Detection:** Look in two places for this one:\n\n- Web server logs with a POST to the form.\n"
           f"- New administrator accounts after the first login ([A, 2026-12-01]({a})).\n\n"
           "**Triage:** The backup job signs in the same way.")
    rows = {c["text"]: (c["kind"], c["urls"]) for c in cl._prose_claims("e", "body", txt)}
    assert rows["The flaw sits in the login form of the portal."] == ("covered", [a, b]), rows
    assert rows["It needs no account at all."] == ("covered", [a, b])
    assert next(v for k, v in rows.items() if k.startswith("The vendor fixed")) == ("cited", [a, b]), rows
    assert rows["The last sentence stands alone here."] == ("uncited", [])
    assert rows["A paragraph without any citation has no page."] == ("uncited", []), "another paragraph covers nothing"
    assert rows["**Detection:** Look in two places for this one"] == ("derived", [a]), rows
    assert rows["Web server logs with a POST to the form."] == ("derived", [a]), "a list below the label belongs to it"
    assert next(v for k, v in rows.items() if k.startswith("New administrator")) == ("cited", [a])
    assert not any("Web server" in k and "New admin" in k for k in rows), "one row per list item"
    assert rows["**Triage:** The backup job signs in the same way."] == ("derived", [])


def test_short_and_bold_sentences_are_rows():
    # R4 B1: the shortest facts are the never-cut ones
    a = "https://a.example/1"
    txt = (f"There is no workaround. All data was leaked. **Blocking access alone is not enough.** The vendor says "
           f"\"no fix is planned.\" (Four are critical.) The attacks chain several flaws in NG and MF ([A, 2026-12-01]({a})). "
           "No fix.\n\n## Depth\nNo workaround exists. The parser copies the header without a length check.\n\n"
           "**Exposure:** All versions. Only 2.0.")
    rows = [c["text"] for c in cl._prose_claims("e", "body", txt)]
    for want in ("There is no workaround.", "All data was leaked.", "**Blocking access alone is not enough.**",
                 "The vendor says \"no fix is planned.\"", "(Four are critical.)", "No fix.", "No workaround exists.",
                 "The parser copies the header without a length check.", "**Exposure:** All versions.", "Only 2.0."):
        assert want in rows, (want, rows)
    assert not [t for t in rows if "Depth" in t], "a heading is no claim"


def test_a_short_tail_and_a_short_cited_clause_are_rows():
    # R6: the last two places where a never-cut fact had no row
    v = "([V, 2026-12-01](https://v.example/a))"
    rows = {c["text"].rstrip(" ();"): c["kind"] for t in (f"Four are critical {v}; none is patched.", f"No fix {v}.",
            f"No CVE id {v}; no login needed.", f"The flaw is old {v} and {v}.") for c in cl._prose_claims("e", "body", t)}
    assert rows == {"Four are critical": "cited", "none is patched.": "uncited", "No fix": "cited", "No CVE id": "cited",
                    "no login needed.": "uncited", "The flaw is old": "cited"}, rows


def test_every_sentence_the_budget_counts_stands_in_a_row():
    import re
    import word_budget as wb
    tok = lambda t: " " + " ".join(re.findall(r"\w+", t.lower())) + " "  # noqa: E731
    cite = "([V, 2026-12-01](https://v.example/a))"
    texts = [f"It works. No fix. Vendor Inc. ships 2.0 {cite}. It is \"over.\" Four are hit {cite}. Done now.",
             f"**Detection:** Two places.\n- New admins {cite}.\n- Odd logins.\n\n**Triage:** Backups do it too.",
             "## Depth\nFirst one. **Second one.** 26 of 32 are open. *Third.*"]
    for text in texts:
        rows = [tok(c["text"]) for c in cl._prose_claims("e", "body", text)]
        for s in wb.sentences(text):
            assert any(tok(s) in r for r in rows) or len(s.split()) < 2, (s, rows)


def test_a_block_of_detection_code_is_one_row_and_moves_no_other():
    """docs/adr/0083: the verifier answers for a block as one claim, on the page
    its item cites. No line of the code is a sentence, so every other row keeps
    its id, and an entry without code has the rows it had."""
    a, b = "https://a.example/1", "https://b.example/2"
    rule = ("  ```sigma derived\n  title: Shell under the web server\n  logsource:\n    category: process_creation\n"
            "  detection:\n    selection:\n      ParentImage|endswith: '\\w3wp.exe'\n    condition: selection\n  ```\n")
    plain = (f"The flaw runs code ([A, 2026-12-01]({a})).\n\n**Detection:** look back a month:\n\n"
             f"- Process creation: shells under the web server account ([A, 2026-12-01]({a})).\n"
             f"- Web server logs: requests with script tags.\n- File system: new files in the web root ([B, 2026-12-02]({b})).\n\n"
             "**Triage:** Deployments write there too.")
    first = plain.replace(f"([A, 2026-12-01]({a})).\n- Web", f"([A, 2026-12-01]({a})).\n{rule}- Web")
    covered = plain.replace("script tags.\n", "script tags.\n" + rule.replace("sigma derived", "commands source license=MIT"))
    before = cl._prose_claims("e", "body", plain)
    assert not [c for c in before if c["kind"] == "detection-code"]
    # the block's page is the one its own item cites, never a neighbour's (the gate FAILs an item with code and none)
    for text, urls, said in ((first, [a], "sigma derived"), (covered, [], "commands source license=MIT")):
        rows = cl._prose_claims("e", "body", text)
        code = [c for c in rows if c["kind"] == "detection-code"]
        assert [c for c in rows if c["kind"] != "detection-code"] == before, "the prose rows are those of the entry without code"
        assert len(code) == 1 and code[0]["urls"] == urls and code[0]["surface"] == "body", code
        assert code[0]["text"].startswith(f"detection code ({said}) under ") and "condition: selection" in code[0]["text"], code
        assert "ParentImage" not in " ".join(c["text"] for c in rows if c is not code[0])
    assert cl._prose_claims("e", "section 2026-12-02T00:00:00Z", first)[-1]["kind"] != "detection-code", "only the main analysis"
    changed = cl._prose_claims("e", "body", first.replace("w3wp.exe", "httpd.exe"))
    assert {c["claim_id"] for c in changed} ^ {c["claim_id"] for c in cl._prose_claims("e", "body", first)} == {
        changed[-1]["claim_id"], cl._prose_claims("e", "body", first)[-1]["claim_id"]}, "a changed value is a new claim"
    # white space is meaning in code: a `condition` moved out of `detection` is another rule
    moved = cl._prose_claims("e", "body", first.replace("    condition: selection", "  condition: selection"))
    assert moved[-1]["claim_id"] != cl._prose_claims("e", "body", first)[-1]["claim_id"]
    assert [c["claim_id"] for c in moved[:-1]] == [c["claim_id"] for c in before]
    # a later truth ledger never leaves out a block, nor an item of a Detection list
    entry = {"id": "e", "body": first, "priority": "high"}
    entry["_labelled"] = cl._labelled_texts(entry)
    rows = cl._prose_claims("e", "body", first)
    items = [c for c in rows[:-1] if "shells under" in c["text"] or "script tags" in c["text"] or "web root" in c["text"]]
    assert len(items) == 3 and all(c["text"] in entry["_labelled"] for c in items), entry["_labelled"]
    assert "ParentImage" not in entry["_labelled"]
    for c in items + [rows[-1]]:
        assert cl.settled_reason(c, entry, [], lambda run: {}, {}) == (False, "labelled line"), c
    narrative = next(c for c in rows if c["text"].startswith("The flaw runs code"))
    assert cl.settled_reason(narrative, entry, [], lambda run: {}, {})[1] != "labelled line"


def test_the_words_after_a_citation_name_both_neighbouring_pages():
    a, b = "https://a.example/1", "https://b.example/2"
    txt = (f"The vendor fixed it ([A, 2026-12-01]({a})) and set the default to deny on every node. "
           f"Two teams confirmed that ([B, 2026-12-01]({b})).")
    rows = {c["text"]: (c["kind"], c["urls"]) for c in cl._prose_claims("e", "body", txt)}
    assert rows["and set the default to deny on every node."] == ("covered", [a, b]), rows


def test_a_covered_sentence_keeps_the_passage_that_supports_it():
    # the page that covers a sentence may not be the one that supports it: the
    # best window over the entry's pages stays on the row beside it
    import hashlib
    a, b = "https://a.example/1", "https://b.example/2"
    run = "2026-12-26T0355Z-intel"
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        work = root / "work" / run
        (work / "quote-bodies").mkdir(parents=True)
        for url, text in ((a, "The vendor ships release 2.0 for the gateway. "),
                          (b, "Attackers planted a scheduled task named after the backup agent. ")):
            key = hashlib.sha1(url.encode()).hexdigest()[:16]
            (work / "quote-bodies" / f"{key}.extract.txt").write_text(
                f"<!-- {url} -->\n" + "Unrelated filler about routers. " * 60 + text + "More filler follows. " * 60,
                encoding="utf-8")
        txt = (f"Attackers planted a scheduled task on the gateway. The vendor ships release 2.0 ([A, 2026-12-01]({a})).\n\n"
               f"Another paragraph cites the second page ([B, 2026-12-01]({b})).")
        claims = cl._prose_claims("2026-12-26/x", "body", txt)
        scope, _ = cl.build_scope(claims, run_id=run, iteration=1, role="first", work=work, root=root)
        row = next(c for c in scope if c["text"].startswith("Attackers planted"))
        assert row["urls"] == [a] and row["kind"] == "covered", row
        assert any(p.startswith(b) and "scheduled task" in p for p in row["passages"]), row["passages"]


def test_an_older_reading_of_a_covered_sentence_counts_on_its_page_only():
    c = {"urls": ["https://a.example/1"], "covered": True}
    assert cl._same_citation(c, {"urls": (), "url": "https://a.example/1"})
    assert not cl._same_citation(c, {"urls": (), "url": "https://b.example/2"})
    assert cl._same_citation(c, {"urls": ("https://a.example/1",), "url": ""})
    assert not cl._same_citation({"urls": ["https://a.example/1"]}, {"urls": (), "url": "https://a.example/1"})


def test_a_change_line_is_always_a_claim_row():
    rec = {"at": "2026-12-26T05:00:00Z", "summary": "Fixed in 2.0.",
           "change": {"kind": "fix", "line": "Fixed in 2.0."}}
    secs = [{"at": rec["at"], "body": "Fixed in 2.0. More."}]
    got = cl._record_claim("e", rec, secs)
    assert [(c["kind"], c["surface"], c["text"]) for c in got] == \
        [("change-line", "record 2026-12-26T05:00:00Z", "Fixed in 2.0.")], got
    assert "change line: Fixed in 2.0." in cl.sheet_text(got, {}), "the restating sheet shows it"
    assert cl._record_claim("e", {**rec, "change": None}, secs) == []


def test_the_clause_after_a_sentences_last_citation_is_a_row():
    # 2026-12-17 retro R1: "... ([CISA](...)) and set the ACL; Onapsis calls the
    # notes the only complete fix." left its tail in no row until iteration 7.
    txt = ("**Defender takeaway:** Patch now ([CISA, 2026-12-16](https://cisa.example/a)) and set the ACL to 1 "
           "on every Gateway; Onapsis calls the two notes the only complete fix.\n\n"
           "The vendor fixed it ([Vendor, 2026-12-01](https://v.example/b)). An uncited sentence about the line.")
    rows = {(c["kind"], c["text"]) for c in cl._prose_claims("e", "body", txt)}
    assert ("derived", "and set the ACL to 1 on every Gateway; Onapsis calls the two notes the only complete fix.") \
        in rows, rows
    assert ("uncited", "An uncited sentence about the line.") in rows, rows
    assert not [t for k, t in rows if k != "cited" and t.startswith(")")], "a bare citation end is no row"


def test_a_pages_row_carries_the_dates_the_page_states():
    # v4.122 (2026-12-13 retro R4): the revision label and the metadata dates sat
    # only in the cached body's head, so a date clause took a whole-page read.
    with tempfile.TemporaryDirectory() as tmp:
        body = Path(tmp) / "a.extract.txt"
        body.write_text('<!-- https://x.example/a -->\n---\ntitle: A\ndate_published: "2026-12-09"  # JSON-LD '
                        'datePublished\ndate_modified: "2026-12-11"  # JSON-LD dateModified\n---\nUpdated: '
                        'December 11, 2026 with the ransomware paragraph.\n', encoding="utf-8")
        msrc = Path(tmp) / "m.extract.txt"
        msrc.write_text("<!-- https://msrc.example -->\n# CVE-2026-1 T\nReleased 2026-12-08 (2026-Dec), last "
                        "revised 2026-12-09. Assigning CNA: Microsoft.\n", encoding="utf-8")
        assert cl.page_dates(str(body)) == 'published 2026-12-09, modified 2026-12-11, prints "Updated: December 11, 2026"'
        assert cl.page_dates(str(msrc)) == "published 2026-12-08, modified 2026-12-09"
        assert cl.page_dates(str(Path(tmp) / "missing.txt")) == ""
        rows = cl._pages_block([{"claim_id": "c1", "urls": ["https://x.example/a"]}],
                               {"https://x.example/a": str(body)})
        assert 'dates: "published 2026-12-09, modified 2026-12-11, prints \\"Updated: December 11, 2026\\""' in rows[1], rows


def test_a_rating_fix_changes_the_rating_claim():
    e = {"id": "2026-12-06/x", "title": "T", "priority": "high", "verification": "multi-source",
         "classification": {"reliability": "B", "credibility": 2}, "techniques": ["T1190"]}
    before = [c for c in cl._field_claims(e, None) if c["surface"] == "rating"]
    after = [c for c in cl._field_claims({**e, "priority": "medium"}, None) if c["surface"] == "rating"]
    assert len(before) == 1 and len(after) == 1 and before[0]["claim_id"] != after[0]["claim_id"], (before, after)
    # an update record naming no rating field adds no rating claim
    assert not [c for c in cl._field_claims(e, {"summary"}) if c["surface"] == "rating"]
    assert [c for c in cl._field_claims(e, {"classification"}) if c["surface"] == "rating"]


def test_a_run_record_delta_goes_to_the_shard_that_owns_the_record():
    prior = [{"_n": 1, "code": "F4", "entry": "2026-12-06/a", "summary": "wrong date"},
             {"_n": 2, "code": "F9", "item": "run record notes", "summary": "count drift"}]
    uni = {"2026-12-06/a", "2026-12-06/b"}
    s1 = cl.delta_lines(prior, {"2026-12-06/a"}, uni, True)
    s2 = cl.delta_lines(prior, {"2026-12-06/b"}, uni, False)
    assert len(s1) == 2 and s2 == [], (s1, s2)


def test_ledger_strings_stay_valid_yaml_and_binary_bodies_give_no_mentions():
    # 2026-12-13 audit: a ZIP cached under an article URL put DEL and C1 bytes
    # into a mention line and the truth ledger stopped parsing as YAML
    raw = "a\x7fb\x85c\x9fd\ufffee"
    out = cl._yq(raw)
    assert not re.search("[\x7f-\x84\x86-\x9f\ufffe]", out), out
    assert json.loads(out) == raw, out
    zipish = "PK\x03\x04" + "\ufffd\x01\x02" * 400
    assert cl._binary(zipish) and not cl._binary("Plain article text, no exploitation reported.")
    assert cl.mentions("The vendor does not report exploitation by Akira.", "https://x.test/a", [zipish]) == []


def test_a_post_fix_brief_lists_only_the_note_lines_the_fixes_changed():
    import tempfile as _tf
    run = "2026-12-12T0356Z-intel"
    with _tf.TemporaryDirectory() as d:
        root = Path(d)
        (root / "entries").mkdir()
        work = root / "work" / run
        work.mkdir(parents=True)
        rec = root / "runs" / "2026-12-12" / f"{run}.md"
        rec.parent.mkdir(parents=True)
        head = "---\nrun_id: x\n---\n## Verification & coverage notes\n\n- Facts (generated): 9 new entries\n\n"
        rec.write_text(head + "**Backlog rows.** Wastewater stays open.\n\n"
                       "**Contradictions.** Huntress dates the first exploitation it saw 2026-12-08.\n",
                       encoding="utf-8")
        lines = cl.record_note_lines(run, root)
        assert lines == ["**Backlog rows.** Wastewater stays open.",
                         "**Contradictions.** Huntress dates the first exploitation it saw 2026-12-08."], lines
        # no snapshot of the previous pass (a fire begun before v4.122): the whole notes as before
        assert cl.changed_note_lines(work, 3, lines) is None
        cl.save_note_snapshot(work, 2, lines)
        rec.write_text(head + "**Backlog rows.** Wastewater stays open.\n\n"
                       "**Contradictions.** Held in the NemesIIS entry's sourcing note.\n", encoding="utf-8")
        parts = [[_claim("a" * 10, "2026-12-12/a", "body", "x")],
                 [_claim("b" * 10, "2026-12-12/b", "body", "y")]]
        cl.write_briefs(run, 3, "post-fix", work, parts, root)
        s1 = (work / "spawn.verify.iter3.s1.md").read_text(encoding="utf-8")
        s2 = (work / "spawn.verify.iter3.s2.md").read_text(encoding="utf-8")
        assert "note lines changed since iteration 2" in s1 and "No whole-run checks (19, 20)" in s1, s1
        assert "  - **Contradictions.** Held in the NemesIIS entry's sourcing note." in s1, s1
        assert "Wastewater" not in s1 and "belongs to shard s1" in s2, s2
        # a first or confirmation pass still reads the notes whole with the whole-run checks
        cl.write_briefs(run, 4, "confirmation", work, parts, root)
        c1 = (work / "spawn.verify.iter4.s1.md").read_text(encoding="utf-8")
        assert "the truth of its notes and the whole-run checks 19 and 20" in c1, c1
        # nothing changed: the brief says so
        cl.save_note_snapshot(work, 4, cl.record_note_lines(run, root))
        cl.write_briefs(run, 5, "post-fix", work, None, root)
        assert "No note line changed since iteration 4." in (work / "spawn.verify.iter5.md").read_text(encoding="utf-8")


ROCKET = "2026-12-26/cve-2026-155261-rocket-terminal-emulator-web-edition"
ROCKET_URL = "https://community.rocketsoftware.com/rocket-web-security-vulnerability-36712"
ROCKET_TAIL = ("RTE Web, its browser-based terminal emulator, and Web Deployment Manager (WDM) have vulnerabilities "
               "fixed in 10.3.1.5, and that it is aware of reported exploitation of them (")


def test_the_sheet_names_entries_on_the_same_product():
    cl = _load()
    mk = lambda i, run, at, keys, **kw: {"id": i, "run_id": run, "discovered_at": at + "T04:00:00Z", "entities": keys,
                                         "priority": "critical", "summary": "Block\ninternet access.", **kw}
    entries = [mk("2026-12-27/new", "R", "2026-12-27", ["product:papercut-ng", "actor:x"]),
               mk("2026-12-25/old", "Q", "2026-12-25", ["product:papercut-ng"], actions=["Block it now."]),
               mk("2026-11-01/stale", "P", "2026-11-01", ["product:papercut-ng"]),
               mk("2026-12-26/actor", "Q", "2026-12-26", ["actor:x"])]
    out = "\n".join(cl.sibling_lines("R", entries))
    assert "2026-12-25/old (critical, active 2026-12-25)" in out and "summary: Block internet access." in out, out
    assert "action: Block it now." in out and "stale" not in out and "2026-12-26/actor" not in out, out
    assert cl.sibling_lines("S", entries) == [] and cl.sibling_lines("R", entries[:1]) == []


def _fixed(log, before, after, *, entry="2026-12-26/a", quote=None, claim_id=None, decision="applied"):
    """One logged fix, judged over the ledger before it and the ledger after it.
    `before` and `after` are (surface, text) or (surface, text, url) rows."""
    def rows(items):
        return [{"claim_id": cl._cid(entry, r[0], r[1]), "entry": entry, "surface": r[0], "kind": "cited",
                 "text": r[1], "urls": list(r[2:])} for r in items]
    old, new = rows(before), rows(after)
    f = {"_n": 22, "code": "F3", "entry": entry, "summary": "the finding", "_decision": (decision, log),
         "url_or_quote": quote or before[0][1], "claim_id": claim_id or old[0]["claim_id"]}
    return cl.judge_fixes([f], {c["claim_id"]: c for c in old}, new)[0]


def test_the_rocket_fix_prints_the_sentence_that_stood_and_is_flagged():
    # 2026-12-26 iteration 1, finding 22: the log named a date the text never got,
    # and only the next pass's verifier saw it. The rating row held that date all along.
    rating = ("rating", '{"event_date": "2026-12-22", "priority": "notable"}')
    before = [("body", "Rocket Software says " + ROCKET_TAIL, ROCKET_URL), rating]
    after = [("body", "Rocket Software's updated notice says " + ROCKET_TAIL, ROCKET_URL), rating]
    f = _fixed("names the 22 December update", before, after, entry=ROCKET,
               quote="have vulnerabilities fixed in 10.3.1.5, and that it is aware of reported exploitation of "
                     "them ([Rocket Software, 2026-12-16]")
    assert "Rocket Software's updated notice says RTE Web" in f["_now"], f["_now"]
    assert "22 December" in f["_flag"], f["_flag"]
    # the verifier's delta and the main agent's print carry the same sentence and flag
    delta = cl.delta_lines([f], None, {ROCKET})[0]
    said = "\n".join(cl.fix_lines([f]))
    for text in (delta, said):
        assert f["_now"] in text and f["_flag"] in text and "names the 22 December update" in text, text
    # the fix that iteration 2 then made is not flagged, in the page's own date format
    done = [("body", "In its update of 12/22/2026, Rocket Software says " + ROCKET_TAIL, ROCKET_URL), rating]
    f = _fixed("names the 22 December update", after, done, entry=ROCKET)
    assert f["_flag"] == "" and "12/22/2026" in f["_now"], f


def test_an_applied_fix_whose_claim_did_not_change_is_flagged():
    # 2026-12-11 iteration 2, finding 20
    said = ("record 2026-12-11T04:46:19Z", "It adds signed SAML responses, a forged golden ticket and a device-code "
            "phishing page against a government entity in North America.")
    f = _fixed("the victims are separated", [said], [said, ("body", "Another sentence the round changed.")])
    assert "unchanged" in f["_flag"] and "government entity" in f["_now"], f
    # 2026-12-24 iteration 1, finding 41: no claim id, and only a comma moved
    f = _fixed("fixed as the finding proposed",
               [("sourcing_note", "One source. The only use described is a Forgejo contributor against the Forgejo "
                                  "organisation on Codeberg.")],
               [("sourcing_note", "One source. The only use described is a Forgejo contributor, against the Forgejo "
                                  "organisation on Codeberg.")],
               quote="the only use described is a Forgejo contributor against the Forgejo organisation on Codeberg",
               claim_id="none")
    assert "unchanged" in f["_flag"] and "contributor, against" in f["_now"], f


def test_a_fix_that_was_made_is_not_flagged():
    old = ("body", "Every release of the gateway before 7.2 is affected.", "https://v.example/a")
    # reworded: the sentence as it stands, no flag
    f = _fixed("scoped to the 7.x line", [old], [("body", "Every 7.x release of the gateway before 7.2 is affected.",
                                                  "https://v.example/a")])
    assert f["_flag"] == "" and "7.x release" in f["_now"], f
    # same words, citation re-pointed to another page
    f = _fixed("cites the bulletin", [old], [(*old[:2], "https://v.example/b")])
    assert f["_flag"] == "", f
    # a claim row holds no citation label, so a label fix cannot be judged from it
    f = _fixed("citation relabelled 2026-11-19", [old], [old])
    assert f["_flag"] == "" and f["_now"], f
    # cut: nothing left that reads like it, and a date the log says it cut is no missing date
    f = _fixed("sentence of 3 December cut", [old], [("title", "Something else entirely")])
    assert f["_flag"] == "" and "no longer" in f["_now"], f
    # a date that names a section, not the new wording
    f = _fixed("same in the 2026-12-16 section", [old], [("body", "Some releases of the gateway before 7.2 are affected.")])
    assert f["_flag"] == "", f


def test_only_an_applied_fix_is_judged():
    old = ("body", "Every release of the gateway before 7.2 is affected.")
    for decision in ("declined", "partial"):
        f = _fixed("the page says so", [old], [old], decision=decision)
        assert "_flag" not in f and "| now:" not in cl.delta_lines([f], None, {"2026-12-26/a"})[0], f
    assert cl.fix_lines([f]) == []
    # a finding on something the ledger holds no row for says so, and is not flagged
    f = _fixed("quote translated", [old], [old], quote="Erst mit dem Hotfix ist die Luecke geschlossen.", claim_id="none")
    assert f["_flag"] == "" and "no claim row" in f["_now"], f


def test_a_rerun_refreshes_the_deltas_of_a_brief_it_keeps():
    # The main agent makes the flagged fix and runs the ledger again: the brief is kept
    # with what was added to it, and only its delta lines are written anew.
    run = "2026-12-26T0355Z-intel"
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "entries").mkdir()
        work = root / "work" / run
        work.mkdir(parents=True)
        old = _claim("a" * 10, "2026-12-26/a", "body", "Rocket Software says the flaw is fixed in 10.3.")
        (work / "claims.iter1.yaml").write_text(cl._dump([old], {}), encoding="utf-8")
        (work / "verification.iter1.findings.yaml").write_text(
            '- code: F3\n  entry: 2026-12-26/a\n  claim_id: "aaaaaaaaaa"\n  summary: names no revision\n',
            encoding="utf-8")
        (work / "remediation.iter1.txt").write_text("1 | applied | revision | names the 22 December update\n",
                                                    encoding="utf-8")
        assert cl.write_briefs(run, 2, "post-fix", work, None, root, notes="- my note", claims=[old]) == [
            "spawn.verify.iter2.md written"]
        path = work / "spawn.verify.iter2.md"
        assert "unchanged" in path.read_text(encoding="utf-8")
        path.write_text(path.read_text(encoding="utf-8") + "- added by hand\n", encoding="utf-8")
        new = _claim("b" * 10, "2026-12-26/a", "body", "In its 22 December update Rocket says the flaw is fixed in 10.3.")
        got = cl.write_briefs(run, 2, "post-fix", work, None, root, claims=[new])
        text = path.read_text(encoding="utf-8")
        assert got == ["spawn.verify.iter2.md kept, 1 delta line(s) refreshed"], got
        assert "unchanged" not in text and "In its 22 December update" in text, text
        assert "- my note" in text and "- added by hand" in text and text.count("- 1. F3") == 1, text
        # a delta line the main agent edited is not the tool's to write over
        path.write_text(text.replace("fixed in 10.3.\"", "fixed in 10.3.\" Read the change log first."), encoding="utf-8")
        got = cl.write_briefs(run, 2, "post-fix", work, None, root, claims=[old])
        assert got == ["spawn.verify.iter2.md kept, 1 edited by hand left as they are"], got
        assert "Read the change log first." in path.read_text(encoding="utf-8")


def test_a_month_is_a_name_and_a_slash_date_is_one_day():
    days = lambda t: {tuple(sorted(d)) for d in cl._named_days(t)}  # noqa: E731
    for text in ("split into 3 separate sentences", "2 decisions restated", "4 novel flaws", "so 3 may apply",
                 "version 22/13/2026", "December 09:30"):
        assert days(text) == set(), (text, days(text))
    for text in ("22 December", "December 22, 2026", "Dec. 22", "22 Dec 2026", "22nd DECEMBER", "2026-12-22",
                 "12/22/2026", "22/12/2026"):
        assert days(text) == {((12, 22),)}, (text, days(text))
    assert days("3 Sept 2026") == {((9, 3),)}
    assert days("05/06/2026") == {((5, 6), (6, 5))}
    old = ("body", "The vendor says the gateway flaw is fixed in 7.2.")

    def flag(log, now):
        return _fixed(log, [old], [("body", now)])["_flag"]
    assert flag("split into 3 separate sentences", "The gateway flaw is fixed in 7.2, the vendor says.") == ""
    assert flag("dated 22/12/2026", "On 22 December the vendor says the gateway flaw is fixed in 7.2.") == ""
    # either reading of an ambiguous date will do, on either side
    for now in ("On 5 June", "On May 6", "In its update of 06/05/2026"):
        assert flag("dated 05/06/2026", now + " the vendor says the gateway flaw is fixed in 7.2.") == "", now
    # and an absent one is named, never an empty list
    now = "The gateway flaw is fixed in 7.2, the vendor now says."
    assert "names 22 December," in flag("dated 22/12/2026", now)
    assert "names 6 May or 5 June," in flag("dated 05/06/2026", now)


def test_the_main_agent_reads_every_flagged_fix_and_a_bounded_rest():
    def one(i, flag=""):
        return {"_n": i, "code": "F3", "entry": "2026-12-26/a", "summary": "s", "_decision": ("applied", f"log {i}"),
                "_now": '"text"', "_flag": flag}
    many = [one(i, "CHECK: this claim is unchanged since the finding" if i > 30 else "") for i in range(1, 51)]
    lines = cl.fixes_text(many, 3).strip().splitlines()
    assert "(50, 20 marked CHECK: settle each one first" in lines[0] and "remediation.iter2.txt" in lines[0], lines[0]
    assert all("CHECK:" in ln for ln in lines[1:21]) and not any("CHECK:" in ln for ln in lines[21:]), lines
    assert len(lines) == 1 + 20 + cl.FIXES_SHOWN + 1 and "+18 more in deltas.iter3.txt" in lines[-1], lines
    with tempfile.TemporaryDirectory() as d:
        cl.save_deltas(Path(d), 3, many)
        assert len((Path(d) / "deltas.iter3.txt").read_text(encoding="utf-8").splitlines()) == 50
    few = cl.fixes_text([one(1)], 3)
    assert "settle" not in few and "more in" not in few and cl.fixes_text([], 3) == "", few


def test_a_fix_check_without_a_changed_claim_settles_the_flags_first():
    if not _git_or_skip("test_a_fix_check_without_a_changed_claim_settles_the_flags_first"):
        return
    s, keep = Store(), (cl.ROOT, cl.build, cl.build_scope, cl.write_briefs)

    def ledger(*argv):
        said = io.StringIO()
        with contextlib.redirect_stdout(said):
            assert cl.main([RUN, *argv, "--base", s.base, "--shards", "1"]) == 0
        return said.getvalue()
    try:
        cl.ROOT = s.dir
        cl.build = lambda run, base=None, root=s.dir: keep[1](run, base, root)
        cl.build_scope = lambda claims, **kw: keep[2](claims, **{**kw, "root": s.dir})
        cl.write_briefs = lambda *a, **kw: keep[3](*a, **{**kw, "root": s.dir})
        s.fire(earlier_edit=False)
        ledger("--iteration", "1", "--role", "first")
        work = s.dir / "work" / RUN
        claim = next(iter(cl._snapshot_claims(work / "claims.iter1.yaml").values()))
        (work / "verification.iter1.findings.yaml").write_text(
            f'- code: F3\n  entry: {claim["entry"]}\n  claim_id: "{claim["claim_id"]}"\n  summary: wrong scope\n',
            encoding="utf-8")
        log = work / "remediation.iter1.txt"
        log.write_text("1 | applied | scope | scoped to one line\n", encoding="utf-8")
        said = ledger("--iteration", "2", "--role", "fix-check")
        assert "settle the CHECK lines first, then publish on the early exit" in said, said
        assert "before the spawn" not in said and "this claim is unchanged" in said, said
        assert (work / "deltas.iter2.txt").is_file() and not (work / "scope.iter2.yaml").exists()
        # nothing flagged: the early exit as before
        log.write_text("1 | declined | - | the page says so\n", encoding="utf-8")
        said = ledger("--iteration", "2", "--role", "fix-check")
        assert "re-read: publish on the early exit" in said and "CHECK" not in said, said
    finally:
        cl.ROOT, cl.build, cl.build_scope, cl.write_briefs = keep
        s.close()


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


def test_a_summary_taken_from_its_section_is_no_second_claim():
    e = {"id": "2026-12-20/x", "title": "T", "updates": [
            {"at": "2026-12-21T04:00:00Z", "summary": "Vendor X fixed the flaw in 2.1."},
            {"at": "2026-12-22T04:00:00Z", "summary": "Attackers now exploit it."}],
         "body": "Main.\n\n## Update — 2026-12-21T04:00:00Z\n\nVendor X fixed the flaw in **2.1** "
                 "([Vendor X, 2026-12-21](https://x.example/a)). Install it.\n\n"
                 "## Update — 2026-12-22T04:00:00Z\n\nExploitation began on Monday.\n"}
    records = [c["text"] for c in cl.entry_claims(e) if c["kind"] == "record-summary"]
    assert records == ["Attackers now exploit it."], records


def _row(cid, entry, surface, text, passages=()):
    return {"claim_id": cid * 10, "entry": entry, "surface": surface, "kind": "cited", "text": text,
            "urls": [], "passages": list(passages)}


def test_a_scope_file_prints_an_entry_and_a_passage_once():
    p = "https://x.example/a :: the vendor says the flaw could allow code execution"
    rows = [_row("a", "e/1", "title", "t", [p]), _row("b", "e/1", "summary", "s", [p]),
            _row("c", "e/2", "title", "t", [p])]
    dumped = cl._dump(rows, {"run_id": "r"}, bodies={})
    assert dumped.count("entry: e/1") == 1 and dumped.count("entry: e/2") == 1
    assert dumped.count("could allow code") == 1
    assert dumped.count(f"https://x.example/a :: same passage as claim {'a' * 10}") == 2
    snapshot = cl._dump(rows, {"run_id": "r"})
    assert snapshot.count("entry: e/1") == 2 and snapshot.count("could allow code") == 3


def test_the_sheet_puts_the_source_words_under_each_restating_field():
    src = "https://x.example/a"
    rows = [_row("a", "e/1", "headline", "Flaw lets attackers execute arbitrary commands",
                 [f"{src} :: The flaw could allow attackers to execute arbitrary commands."]),
            _row("b", "e/1", "body", "The appliance manages certificates."),
            _row("c", "e/1", "body", "**Exposure:** Every gateway release is affected."),
            _row("d", "e/1", "body", "Portals facing the internet come first."),
            _row("e", "e/2", "body", "No restating field here."),
            _row("f", "e/1", "registry actor:x", "The group takes over gateways.")]
    text = cl.sheet_text(rows, {src: ["Only gateway release 9 with portals enabled is affected."],
                                "https://other.example/": ["Unrelated gateway release."]})
    assert "- headline: Flaw lets attackers" in text and "could allow attackers" in text
    assert "- registry actor:x: The group" in text
    assert text.count("- Exposure:") == 2, "a labelled line's later sentence stays under its label"
    assert "Only gateway release 9" in text, "the research rows of the entry's pages join"
    assert "Unrelated" not in text and "## e/2" not in text and "manages certificates" not in text


# --- threat model records: their text is published, so it is claimed ------

OP_RFI = """---
id: RFI-2026-001
type: rfi
title: "Operator question"
requester: "CTI lead"
question: "Is the flaw exploited in the wild today?"   # asked on Monday
status: open
priority: high
origin: operator
ltiov: 2026-12-31
created_at: 2026-10-01
created_by: operator
review_by: 2026-12-31
answers: []
changes: []
---
Operator background that no fire answers for.
"""
AGENT_EVENT = f"""---
id: EVT-2026-expo
type: event
title: "National expo"
status: upcoming
priority: medium
origin: agent
created_at: 2026-10-21
created_by: {RUN}
review_by: 2026-12-31
starts: 2026-11-20
ends: 2026-11-22
lead_days: 21
why: "The expo opens on 20 November. Attackers used the last one as a lure."
hypotheses:
  - "Fake ticket portals appear before the opening."
watch_terms: ["expo"]
actions:
  - "Brief the service desk on expo lures."
sources:
  - url: "https://example.org/expo"
    publisher: "Expo"
    date: 2026-10-20
evidence: []
changes:
  - at: "2026-10-21T09:06:00Z"
    by: {RUN}
    summary: "Created from the sources it cites."
---
The organizer expects 40,000 visitors on the first day.
"""
ANSWER = """answers:
  - at: "{at}"
    by: {run}
    outcome: {outcome}
    summary: "{text}"
    entries: ["2026-05-10/example-flaw"]{more}
"""


def _threat_store(s, *, answers="", event=AGENT_EVENT):
    base = s.dir / "threat-model"
    for folder in ("requirements", "events", "scenarios"):
        (base / folder).mkdir(parents=True, exist_ok=True)
    (base / "requirements/RFI-2026-001.md").write_text(OP_RFI.replace("answers: []\n", answers or "answers: []\n"))
    if event:
        (base / "events/EVT-2026-expo.md").write_text(event)


def test_threat_model_text_of_a_fire_is_claimed():
    if not _git_or_skip("test_threat_model_text_of_a_fire_is_claimed"):
        return
    s = Store()
    try:
        s.fire(earlier_edit=False)
        without = cl.build(RUN, s.base, root=s.dir)
        first = ANSWER.format(at="2026-10-21T09:07:00Z", run=RUN, outcome="answered",
                              text="No exploitation is known. Every deployment is safe.", more="")
        _threat_store(s, answers=first)
        rows = [c for c in cl.build(RUN, s.base, root=s.dir) if c["entry"].startswith("threat-model/")]
        assert [c for c in cl.build(RUN, s.base, root=s.dir) if c not in rows] == without, "entry claims stay"
        assert all(set(c) == {"claim_id", "entry", "surface", "kind", "text", "urls"} for c in rows), rows
        by = {}
        for c in rows:
            by.setdefault((c["entry"].rsplit("/", 1)[1], c["surface"]), []).append(c)
        said = by[("RFI-2026-001", "answers[0].summary")]
        assert [c["text"] for c in said] == ["No exploitation is known.", "Every deployment is safe."], said
        assert all(c["urls"] == ["entries/2026-05-10/example-flaw.md"] for c in said)
        assert {k[1] for k in by if k[0] == "RFI-2026-001"} == {"answers[0].summary"}, "never the operator's own text"
        # the page shows what was searched and the leads too
        for outcome in ("answered", "nothing-found"):
            text = first.replace("outcome: answered", f"outcome: {outcome}") + (
                '    searched: "The vendor page. It says all is safe."\n    leads:\n      - title: "Case Manager was hacked"\n        url: "https://example.org/lead"\n')
            _threat_store(s, answers=text)
            more = {c["surface"]: c for c in cl.build(RUN, s.base, root=s.dir) if c["entry"].endswith("RFI-2026-001")}
            assert more["answers[0].searched"]["kind"] == "search-log" and "all is safe" in more["answers[0].searched"]["text"], more
            assert more["answers[0].leads[0]"]["urls"] == ["https://example.org/lead"], more
        assert '"watch_terms": ["expo"]' in by[("EVT-2026-expo", "matches")][0]["text"], by[("EVT-2026-expo", "matches")]
        ev = {k[1]: v for k, v in by.items() if k[0] == "EVT-2026-expo"}
        assert {"title", "dates", "why", "hypotheses[0]", "actions[0]", "body"} <= set(ev), sorted(ev)
        assert len(ev["why"]) == 2 and ev["why"][0]["urls"] == ["https://example.org/expo"]
        assert not any("Created from" in c["text"] for c in rows), "the tool's own line is no claim"
        # an earlier fire's record gives no claim, a revised sentence gives that sentence
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.org",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.org"}
        old = AGENT_EVENT.replace(RUN, "2026-10-20T0355Z-intel")
        _threat_store(s, event=old)
        for cmd in (["git", "add", "threat-model"], ["git", "commit", "-qm", "records"]):
            subprocess.run(cmd, cwd=s.dir, check=True, env=env, capture_output=True)
        base = subprocess.run(["git", "rev-parse", "HEAD"], cwd=s.dir, check=True, capture_output=True, text=True).stdout.strip()
        assert not [c for c in cl.build(RUN, base, root=s.dir) if c["entry"].startswith("threat-model/")]
        _threat_store(s, event=old.replace("40,000 visitors", "50,000 visitors").replace(
            'the sources it cites."', f'the sources it cites."\n  - at: "2026-10-21T09:08:00Z"\n    by: {RUN}\n    summary: "The organizer raised its figure, https://example.org/expo."'))
        rows = [c for c in cl.build(RUN, base, root=s.dir) if c["entry"].startswith("threat-model/")]
        assert sorted(c["surface"] for c in rows) == ["body", "changes[1]"], rows
        # a corrected answer: only the one that stands is a claim
        _threat_store(s, event=old, answers=first + ANSWER.format(
            at="2026-10-21T09:09:00Z", run=RUN, outcome="partial", text="Exploitation is reported.",
            more='\n    supersedes: "2026-10-21T09:07:00Z"').replace("answers:\n", ""))
        rows = [c for c in cl.build(RUN, base, root=s.dir) if c["entry"].startswith("threat-model/")]
        assert [(c["surface"], c["text"]) for c in rows] == [("answers[1].summary", "Exploitation is reported.")], rows
    finally:
        s.close()


def test_a_pass_covers_threat_model_claims_without_a_special_case():
    if not _git_or_skip("test_a_pass_covers_threat_model_claims_without_a_special_case"):
        return
    import verify_close  # noqa: PLC0415
    s = Store()
    keep = cl.ROOT
    try:
        cl.ROOT = s.dir
        work = s.dir / "work" / RUN
        args = [RUN, "--iteration", "1", "--role", "first", "--base", s.base, "--shards", "1"]

        def ledger(argv):
            # the module functions default to the ROOT of their definition time
            build, scope, briefs, close_ = cl.build, cl.build_scope, cl.write_briefs, cl._cache_file
            cl.build = lambda run, base=None, root=s.dir: build(run, base, root)
            cl.build_scope = lambda claims, **kw: scope(claims, **{**kw, "root": s.dir})
            cl.write_briefs = lambda *a, **kw: briefs(*a, **{**kw, "root": s.dir})
            try:
                assert cl.main(argv) == 0
            finally:
                cl.build, cl.build_scope, cl.write_briefs, cl._cache_file = build, scope, briefs, close_

        s.fire(earlier_edit=False)
        ledger(args)
        names = ("claims.yaml", "claims.iter1.yaml", "scope.iter1.yaml", "spawn.verify.iter1.md")
        plain = {n: (work / n).read_bytes() for n in names}
        # another fire's records change nothing in this fire's files
        _threat_store(s, event=AGENT_EVENT.replace(RUN, "2026-10-20T0355Z-intel"))
        (work / "spawn.verify.iter1.md").unlink()
        ledger(args)
        assert {n: (work / n).read_bytes() for n in names} == plain, "byte-identical without a touched record"
        # a sweep alone writes nothing to verify, so no brief names the record
        _threat_store(s, event=AGENT_EVENT.replace(RUN, "operator").replace("origin: agent", "origin: operator").replace(
            'the sources it cites."', f'the sources it cites."\n  - at: "2026-10-21T09:08:00Z"\n    by: {RUN}\n    summary: "Now past by its date."'))
        (work / "spawn.verify.iter1.md").unlink()
        ledger(args)
        assert {n: (work / n).read_bytes() for n in names} == plain, "a sweep has no claim"
        _threat_store(s, answers=ANSWER.format(at="2026-10-21T09:07:00Z", run=RUN, outcome="answered",
                                               text="The vendor fixed the flaw in release 2.1.", more=""))
        (work / "spawn.verify.iter1.md").unlink()
        ledger(args)
        scope = (work / "scope.iter1.yaml").read_text()
        assert "entry: threat-model/requirements/RFI-2026-001" in scope and "entries/2026-05-10/example-flaw.md :: " in scope, scope
        page = next(ln for ln in scope.splitlines() if ln.startswith('  "entries/2026-05-10/example-flaw.md"'))
        assert "fetch: cache" in page and "body: entries/2026-05-10/example-flaw.md" in page, page
        brief = (work / "spawn.verify.iter1.md").read_text()
        assert "threat-model/requirements/RFI-2026-001.md" in brief and "threat-model/events/EVT-2026-expo.md" in brief, brief
        # the pass closes like any other, with a finding on the record
        ids = re.findall(r'claim_id: "(\w+)"\n    entry: (\S+)|claim_id: "(\w+)"', scope)
        ids = [a or c for a, _, c in ids]
        bad = next(c for c in cl.build(RUN, s.base, root=s.dir) if c["surface"] == "answers[0].summary")
        (work / "verification.iter1.claims.yaml").write_text("claims:\n" + "".join(
            f'  - claim_id: "{i}"\n    verdict: {"F1" if i == bad["claim_id"] else "ok"}\n    passage: "The page says the thing that claim {i} says, in its own words."\n' for i in ids))
        (work / "verification.iter1.findings.yaml").write_text(
            f'findings:\n  - code: F1\n    entry: {bad["entry"]}\n    claim_id: "{bad["claim_id"]}"\n'
            '    summary: "The entry does not state this."\n    url_or_quote: "The vendor fixed the flaw in release 2.1."\n')
        (work / "verification.iter1.notes.yaml").write_text('model: "Sonnet"\ncoverage: "no missed angle found"\n')
        assert cl.main([RUN, "--coverage", "1"]) == 0
        problems, got = verify_close.check(work, "iter1")
        assert not problems and set(got["scope_ids"]) == set(ids), problems
        assert "threat-model/requirements/RFI-2026-001" in verify_close.render(RUN, "iter1", got, "2026-10-21T09:10:00Z", "2026-10-21T09:20:00Z", "")[0]
        assert "F18" in verify_close._allowed("actions[0]")
        # a fix to the entry sends the answer that rests on it back to a reader
        (work / "verification.iter2.x").write_text("")
        s.path.write_text(s.path.read_text().replace("gives forty affected customers", "gives 40 affected customers"))
        ledger([RUN, "--iteration", "2", "--role", "fix-check", "--base", s.base, "--shards", "1"])
        assert "answers[0].summary" in (work / "scope.iter2.yaml").read_text()
        assert cl.locate(bad["entry"], bad["text"], root=s.dir).startswith("threat-model/requirements/RFI-2026-001.md:"), \
            cl.locate(bad["entry"], bad["text"], root=s.dir)
    finally:
        cl.ROOT = keep
        s.close()


if __name__ == "__main__":
    sys.exit(main())

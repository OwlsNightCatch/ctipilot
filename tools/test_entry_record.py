#!/usr/bin/env python3
"""Stdlib-only offline self-test for `tools/entry_record.py`.

    python3 tools/test_entry_record.py

Each case builds a throwaway store in a temporary directory, so nothing in the
repository is touched and no network is used. The cases pin the changelog
rules the tool exists to get right (docs/pipeline.md § Entry lifecycle): `at`
strictly later than the last stamp, `updated_at` moved only by a non-internal
`update`, a section for every non-internal record and none for an internal
one, one record per fire per entry, and every byte outside the inserted lines
left as it was.
"""
from __future__ import annotations

import importlib.util
import contextlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

_HERE = Path(__file__).resolve().parent


def _load():
    spec = importlib.util.spec_from_file_location("entry_record_under_test", _HERE / "entry_record.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


er = _load()
cm = er.cm

FRESH = """---
schema: 1
kind: vulnerability
title: "Example flaw"
headline: "Example flaw"
summary: >
  An example.
discovered_at: "2026-05-10T04:00:00Z"
run_id: 2026-05-10T0400Z-intel
priority: notable
updated_at: null
updates: []
tags: [vulnerability]
---

The analysis ([Vendor, 2026-05-10](https://example.org/advisory)).
"""

UPDATED = """---
schema: 1
kind: vulnerability
title: "Example flaw"
headline: "Example flaw"
summary: >
  An example.
discovered_at: "2026-05-10T04:00:00Z"
run_id: 2026-05-10T0400Z-intel
priority: notable
updated_at: "2026-05-12T04:00:00Z"
updates:
  - at: "2026-05-12T04:00:00Z"
    run_id: 2026-05-12T0400Z-intel
    type: update
    summary: >
      Now exploited.
    fields:
      - cves
      - body
  - at: "2026-05-13T04:00:00Z"
    run_id: 2026-05-13T0400Z-audit
    type: improvement
    internal: true
    summary: >
      Mapping added.
    fields: [techniques]
tags: [vulnerability]
---

The analysis.

## Update — 2026-05-12T04:00:00Z

Exploited now ([CISA, 2026-05-12](https://example.org/kev)).
"""

RUN = "2026-10-21T0900Z-audit"


class Store:
    def __init__(self, text: str):
        self.dir = Path(tempfile.mkdtemp(prefix="entry-record-test-"))
        self.path = self.dir / "entries" / "2026-05-10" / "example-flaw.md"
        self.path.parent.mkdir(parents=True)
        self.path.write_text(text, encoding="utf-8")
        self.id = "2026-05-10/example-flaw"

    def entry(self) -> dict:
        return cm.load_entry(self.path, root=self.dir)

    def text(self) -> str:
        return self.path.read_text(encoding="utf-8")

    def close(self):
        shutil.rmtree(self.dir, ignore_errors=True)


def _raises(fn, needle: str):
    try:
        fn()
    except er.RecordError as exc:
        assert needle in str(exc), f"expected {needle!r} in {exc!r}"
        return
    raise AssertionError(f"expected RecordError containing {needle!r}")


def test_correction_on_fresh_entry():
    s = Store(FRESH)
    try:
        at = er.add(s.dir, s.id, "correction", RUN, ["summary", "body"], "Fixed the version.",
                    "The fixed release is 2.1 ([Vendor](https://example.org/advisory)).", False)
        e = s.entry()
        assert e["updated_at"] is None, "a correction never moves updated_at"
        assert len(e["updates"]) == 1 and e["updates"][0]["type"] == "correction"
        assert e["updates"][0]["fields"] == ["summary", "body"]
        assert f"## Correction — {at}" in e["body"]
        assert "updates: []" not in s.text()
    finally:
        s.close()


LEGACY = """---
schema: 1
kind: vulnerability
title: "Example flaw"
headline: "Example flaw"
summary: >
  An example.
discovered_at: "2026-05-10T04:00:00Z"
event_date: "2026-05-09"
run_id: 2026-05-10T0400Z-intel
priority: notable
tags: [vulnerability]
confidence: high
update_of: null
references: []
actions:
  - "Patch the appliance."
migrated_from: null
---

The analysis ([Vendor, 2026-05-10](https://example.org/advisory)).
"""


def test_add_migrates_a_pre_changelog_entry():
    s = Store(LEGACY)
    try:
        at = er.add(s.dir, s.id, "update", RUN, ["body"], "Now exploited.",
                    "Exploited now ([CISA, 2026-05-12](https://example.org/kev)).", False)
        e = s.entry()
        text = s.text()
        assert e["updated_at"] == at and len(e["updates"]) == 1, e.get("updates")
        assert "update_of" not in text, text
        keys = [ln.split(":")[0] for ln in text.split("---\n")[1].splitlines() if ln[:1].isalpha()]
        assert keys.index("updated_at") == keys.index("discovered_at") + 1, keys
        assert keys.index("updates") == keys.index("actions") + 1, keys
        assert keys[-1] == "migrated_from", keys
        assert '  - "Patch the appliance."' in text, "the actions block stays whole"
        s2 = Store(LEGACY)
        try:
            er.add(s2.dir, s2.id, "correction", RUN, ["summary"], "Fixed.", None, True)
            e2 = s2.entry()
            assert e2["updated_at"] is None and e2["updates"][0]["internal"] is True
        finally:
            s2.close()
    finally:
        s.close()


def test_update_moves_updated_at_and_preserves_bytes():
    s = Store(UPDATED)
    try:
        before = s.text()
        at = er.add(s.dir, s.id, "update", RUN, ["cves"], "Patched.", "Patch out.", False)
        e = s.entry()
        assert e["updated_at"] == at
        assert [u["run_id"] for u in e["updates"]][-1] == RUN
        assert e["updates"][1]["fields"] == ["techniques"], "earlier records untouched"
        after = s.text()
        # Everything before `updated_at` and the whole prior body survive verbatim.
        assert after.startswith(before.split("updated_at:")[0])
        assert before.split("---\n", 2)[2].rstrip("\n") in after
        assert after.index(f'  - at: "{at}"') < after.index("tags: [vulnerability]")
    finally:
        s.close()


def test_internal_has_no_section_and_keeps_updated_at():
    s = Store(UPDATED)
    try:
        er.add(s.dir, s.id, "improvement", RUN, ["tags"], "Tag added.", None, True)
        e = s.entry()
        assert e["updated_at"] == "2026-05-12T04:00:00Z"
        assert e["updates"][-1].get("internal") is True
        assert "## Improvement" not in e["body"]
    finally:
        s.close()


KEV = UPDATED.replace("tags: [vulnerability]\n", """tags: [vulnerability]
cves:
  - id: CVE-2026-1
    cvss: "9.8"
    status: [exploited, patch-available]
    fixed: "2.1"
  - id: "CVE-2026-2"
    status:
      - exploited
migrated_from: null
""", 1)


def test_kev_tag_writes_one_internal_record():
    # v4.88: a KEV listing on a CVE the entry already calls exploited
    s = Store(KEV)
    try:
        out = er.kev_tag(s.dir, s.id, RUN, ["CVE-2026-1", "cve-2026-2"])
        assert "internal update" in out, out
        e = s.entry()
        st = {c["id"]: c["status"] for c in e["cves"]}
        assert st == {"CVE-2026-1": ["exploited", "patch-available", "cisa-kev"],
                      "CVE-2026-2": ["exploited", "cisa-kev"]}, st
        rec = e["updates"][-1]
        assert rec["run_id"] == RUN and rec.get("internal") is True and rec["type"] == "update", rec
        assert [str(f) for f in rec["fields"]] == ["cves"], rec
        assert e["updated_at"] == "2026-05-12T04:00:00Z" and "## Update — " + rec["at"] not in e["body"]
        assert 'fixed: "2.1"' in s.text()
        n = len(e["updates"])
        assert "already carry" in er.kev_tag(s.dir, s.id, RUN, ["CVE-2026-1"])
        assert len(s.entry()["updates"]) == n
    finally:
        s.close()


KEV_SOURCED = KEV.replace("tags: [vulnerability]\n", """tags: [vulnerability]
sources:
  - url: "https://example.org/kev"
    publisher: "Vendor"
    date: "2026-05-12"
    role: primary
closed_sources: []
evidence: []
""", 1)


def test_kev_tag_cites_the_catalogue_feed():
    # 2026-12-13 audit: 20 of 21 KEV tags rested on no cited page
    s = Store(KEV_SOURCED)
    try:
        listing = {"CVE-2026-1": {"dateAdded": "2026-05-11", "vulnerabilityName": "Acme Widget RCE Vulnerability"},
                   "CVE-2026-2": {"dateAdded": "2026-05-12", "vulnerabilityName": "Acme Widget \"SSRF\" Vulnerability"}}
        out = er.kev_tag(s.dir, s.id, RUN, ["CVE-2026-1", "CVE-2026-2"], listing=listing)
        assert "internal update" in out and "no catalogue row" not in out, out
        e = s.entry()
        feed = [x for x in e["sources"] if x["url"] == er.KEV_FEED]
        assert len(feed) == 1 and str(feed[0]["date"]) == "2026-05-12", feed
        quotes = [x["quote"] for x in e["evidence"] if x["source_url"] == er.KEV_FEED]
        assert quotes == ["Acme Widget RCE Vulnerability", "Acme Widget 'SSRF' Vulnerability"], quotes
        assert [str(f) for f in e["updates"][-1]["fields"]] == ["cves", "evidence", "sources"]
    finally:
        s.close()
    s = Store(KEV_SOURCED)
    try:
        out = er.kev_tag(s.dir, s.id, RUN, ["CVE-2026-1"], listing={})
        assert "no catalogue row to cite" in out, out
        assert not any(x["url"] == er.KEV_FEED for x in s.entry()["sources"])
    finally:
        s.close()


def test_kev_tag_names_text_the_listing_makes_stale():
    # 2026-12-11: two sourcing_notes still said the vendor was the only source
    stale = KEV.replace("tags: [vulnerability]\n", "tags: [vulnerability]\nsourcing_note: >\n"
                        "  Fortinet is the only source for the exploitation. CISA's catalogue does not list it.\n", 1)
    s = Store(stale)
    try:
        out = er.kev_tag(s.dir, s.id, RUN, ["CVE-2026-1"])
        assert "the listing may contradict" in out and "only source" in out and "does not list it" in out, out
        assert "--add-fields" in out, out
    finally:
        s.close()
    s = Store(KEV)
    try:
        assert "may contradict" not in er.kev_tag(s.dir, s.id, RUN, ["CVE-2026-1"])
    finally:
        s.close()


def test_kev_tag_joins_this_fires_record_and_refuses_legacy():
    s = Store(KEV)
    try:
        er.add(s.dir, s.id, "correction", RUN, ["body"], "Fixed.", "Delta.", False)
        out = er.kev_tag(s.dir, s.id, RUN, ["CVE-2026-1"])
        assert "this fire's record" in out, out
        mine = [u for u in s.entry()["updates"] if str(u.get("run_id")) == RUN]
        assert len(mine) == 1 and [str(f) for f in mine[0]["fields"]] == ["body", "cves"], mine
        before = s.text()
        _raises(lambda: er.kev_tag(s.dir, s.id, RUN, ["CVE-2026-9"]), "not in the entry's cves")
        assert s.text() == before
    finally:
        s.close()
    s = Store(KEV.replace("migrated_from: null", "migrated_from: briefs/2026-05-10.md"))
    try:
        _raises(lambda: er.kev_tag(s.dir, s.id, RUN, ["CVE-2026-1"]), "legacy")
    finally:
        s.close()


def test_guards():
    s = Store(UPDATED)
    try:
        _raises(lambda: er.add(s.dir, s.id, "correction", RUN, ["body"], "x", None, False),
                "needs its section")
        _raises(lambda: er.add(s.dir, s.id, "correction", RUN, ["tags"], "x", "y", True),
                "carries no section")
        _raises(lambda: er.add(s.dir, s.id, "correction", RUN, ["body"], "x", "y", False,
                               at="2026-05-13T04:00:00Z"), "not later")
        _raises(lambda: er.add(s.dir, s.id, "correction", "2026-05-10T0400Z-intel", ["body"],
                               "x", "y", False), "created the entry")
        er.add(s.dir, s.id, "correction", RUN, ["body"], "x", "y", False)
        _raises(lambda: er.add(s.dir, s.id, "improvement", RUN, ["tags"], "x", None, True),
                "one record per fire")
        _raises(lambda: er.parse_fields("cves, Bad Field"), "not a field name")
    finally:
        s.close()


def test_amend_own_record_only():
    s = Store(UPDATED)
    try:
        at = er.add(s.dir, s.id, "correction", RUN, ["body"], "First wording.", "Delta.", False)
        er.amend(s.dir, s.id, RUN, "Second, better wording of the same change.", None, ["cves"],
                 check_published=False)
        rec = s.entry()["updates"][-1]
        assert rec["at"] == at
        assert rec["summary"].strip() == "Second, better wording of the same change."
        assert rec["fields"] == ["body", "cves"]
        er.amend(s.dir, s.id, RUN, None, ["summary"], None, check_published=False)
        assert s.entry()["updates"][-1]["fields"] == ["summary"]
        _raises(lambda: er.amend(s.dir, s.id, "2026-01-01T0000Z-intel", "x", None, None,
                                 check_published=False), "carries no record")
        er.amend(s.dir, s.id, RUN, None, None, None, check_published=False)
        assert s.entry()["updates"][-1]["summary"].strip() == "Delta."  # no option: taken from the section
    finally:
        s.close()


def test_a_section_gives_the_record_its_summary():
    sec = ("**CISA** listed `CVE-2026-1` on 2026-05-14, e.g. for the U.S. agencies ([CISA, 2026-05-14]"
           "(https://example.org/k(1)); [Vendor, 2026-05-14](https://example.org/a)). The [bulletin]"
           "(https://example.org/b) has no fix.\n\nMore.")
    want = "CISA listed CVE-2026-1 on 2026-05-14, e.g. for the U.S. agencies."
    assert er.section_summary(sec) == want, er.section_summary(sec)
    assert er.section_summary("Fixes Microsoft .NET 8 .") == "Fixes Microsoft .NET 8."
    assert er.section_summary("### Head\n\n- One [bulletin](https://example.org/b) line") == "One bulletin line"
    _raises(lambda: er.section_summary("| a |"), "no sentence")
    s = Store(UPDATED)
    try:
        # the exact call cti-run.md § Updating an existing entry step 4 names
        f = s.dir / "sec.md"
        f.write_text(sec, encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            assert er.main(["--root", str(s.dir), "add", s.id, "update", "--run-id", RUN, "--fields", "cves,body",
                            "--section-file", str(f)]) == 0
        assert s.entry()["updates"][-1]["summary"].strip() == want
        # apply rewrites the sentence: a derived summary follows it, a given one stays
        out = er.apply_batch(s.dir, RUN, f"=== entry {s.id}\n--- replace\nlisted `CVE-2026-1`\n--- with\nadded `CVE-2026-1`\n",
                             check_published=False)
        assert s.entry()["updates"][-1]["summary"].strip() == want.replace("listed", "added"), out
        assert "summary taken from the section" in out[0], out
        er.amend(s.dir, s.id, RUN, "By hand.", None, None, check_published=False)
        er.apply_batch(s.dir, RUN, f"=== entry {s.id}\n--- replace\nadded `CVE\n--- with\nput `CVE\n", check_published=False)
        assert s.entry()["updates"][-1]["summary"].strip() == "By hand."
        er.apply_batch(s.dir, RUN, f"=== entry {s.id}\n--- section\nWhole new text. More.\n", check_published=False)
        assert s.entry()["updates"][-1]["summary"].strip() == "Whole new text."
    finally:
        s.close()
    s = Store(FRESH)
    try:
        er.apply_batch(s.dir, RUN, f"=== entry {s.id}\ntype: update\n--- section\nIt is exploited. More.\n",
                       check_published=False)
        assert s.entry()["updates"][-1]["summary"].strip() == "It is exploited."
    finally:
        s.close()
    s = Store(UPDATED)
    try:
        _raises(lambda: er.add(s.dir, s.id, "improvement", RUN, ["tags"], None, None, True), "no section to take")
        er.add(s.dir, s.id, "improvement", RUN, ["tags"], "Tag added.", None, True)
        _raises(lambda: er.amend(s.dir, s.id, RUN, None, None, None, check_published=False), "nothing to amend")
    finally:
        s.close()


def test_amend_block_list_fields():
    s = Store(UPDATED)
    try:
        er.amend(s.dir, s.id, "2026-05-12T0400Z-intel", None, None, ["affected_products"],
                 check_published=False)
        e = s.entry()
        assert e["updates"][0]["fields"] == ["cves", "body", "affected_products"]
        assert e["updates"][1]["fields"] == ["techniques"]
    finally:
        s.close()


def test_diff_names_changed_fields():
    if shutil.which("git") is None:
        print("  skip test_diff_names_changed_fields: no git")
        return
    s = Store(UPDATED)
    try:
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.org",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.org"}
        for cmd in (["git", "init", "-q"], ["git", "add", "."], ["git", "commit", "-qm", "base"]):
            subprocess.run(cmd, cwd=s.dir, check=True, env=env, capture_output=True)
        s.path.write_text(s.text().replace("priority: notable", "priority: high")
                          .replace("The analysis.", "The corrected analysis."), encoding="utf-8")
        er.add(s.dir, s.id, "correction", RUN, ["priority", "body"], "x", "Delta.", False)
        assert er.changed_fields(s.dir, s.id, RUN) == ["body", "priority"]
    finally:
        s.close()


def test_entry_slug_cuts_at_a_word_boundary():
    title = "pCloud Pass intrusion: attackers gained access to an encrypted vault copy"
    assert cm.slugify(title)[:60].endswith("-encrypte")
    assert cm.entry_slug(title) == "pcloud-pass-intrusion-attackers-gained-access"
    long = ("Shibboleth SP OpenSAML-C: critical forged-session flaw in the default ECP endpoint, "
            "fixed in OpenSAML-C 3.3.2")
    assert cm.entry_slug(long) == "shibboleth-sp-opensaml-c-critical-forged-session-flaw"
    exact = "CVE-2026-117691: Keycloak SAML HTTP-Redirect signature bypass allows forged logins"
    assert cm.entry_slug(exact) == "cve-2026-117691-keycloak-saml-http-redirect-signature-bypass"
    assert cm.entry_slug("Fix for the") == "fix"
    for t in (title, long, exact, "x" * 90):
        s = cm.entry_slug(t)
        assert len(s) <= 60 and cm.ENTRY_ID_RE.match("2026-12-02/" + s), s


def test_new_entry_path_adds_a_clash_suffix():
    s = Store(FRESH)
    try:
        assert er.new_entry_path(s.dir, "Example flaw", "2026-05-10") == "entries/2026-05-10/example-flaw-2.md"
        assert er.new_entry_path(s.dir, "Example flaw", "2026-05-11") == "entries/2026-05-11/example-flaw.md"
        assert er.new_entry_path(s.dir, "y" * 80, "2026-05-10") == "entries/2026-05-10/" + "y" * 60 + ".md"
        _raises(lambda: er.new_entry_path(s.dir, "x", "2026-5-1"), "YYYY-MM-DD")
        # a retitled entry whose slug did not change keeps its own path
        assert er.new_entry_path(s.dir, "Example flaw!", "2026-05-10",
                                 current="2026-05-10/example-flaw") == "entries/2026-05-10/example-flaw.md"
        assert er.new_entry_path(s.dir, "Example flaw", "2026-05-10",
                                 current="entries/2026-05-10/other.md") == "entries/2026-05-10/example-flaw-2.md"
    finally:
        s.close()


def test_outline_maps_paragraphs_and_headroom():
    s = Store(UPDATED)
    try:
        out = er.outline(s.dir, s.id)
        assert "main analysis 2/550 words (0 in citation anchors), headroom 548" in out \
            and "4w (2 cite)" in out, out
        assert "changelog: 2 record(s), last improvement" in out, out
        assert "## Update — 2026-05-12T04:00:00Z" in out and "Exploited now" in out, out
        line = next(ln for ln in out.splitlines() if "Exploited now" in ln)
        n = int(line.split()[0][1:])
        assert s.text().splitlines()[n - 1].startswith("Exploited now"), (n, line)
        assert "updates" not in out.split("frontmatter: ", 1)[1].splitlines()[0], out
    finally:
        s.close()


def test_review_folds_untouched_history():
    if shutil.which("git") is None:
        print("  skip test_review_folds_untouched_history: no git")
        return
    base = UPDATED.replace("tags: [vulnerability]\n", "evidence:\n  - quote: \"old quote\"\n    publisher: \"V\"\n"
                           "tags: [vulnerability]\n").replace(
        "\n## Update — 2026-05-12T04:00:00Z", "\n## Update — 2026-05-11T04:00:00Z\n\nFirst delta.\n"
        "\n## Update — 2026-05-12T04:00:00Z")
    base = base.replace('updates:\n  - at: "2026-05-12', 'updates:\n  - at: "2026-05-11T04:00:00Z"\n'
                        '    run_id: 2026-05-11T0400Z-intel\n    type: update\n    summary: >\n      First.\n'
                        '    fields: [body]\n  - at: "2026-05-12')
    s = Store(base)
    try:
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.org",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.org"}
        for cmd in (["git", "init", "-q"], ["git", "add", "."], ["git", "commit", "-qm", "base"]):
            subprocess.run(cmd, cwd=s.dir, check=True, env=env, capture_output=True)
        s.path.write_text(s.text().replace('    publisher: "V"\n', '    publisher: "V"\n  - quote: "new quote"\n'
                                           '    publisher: "W"\n'), encoding="utf-8")
        er.add(s.dir, s.id, "update", RUN, ["evidence", "body"], "Patched.", "Fixed in 2.0.", False)
        out = er.review(s.dir, s.id, RUN)
        assert "collapsed: updates 3/4, evidence 1/2, sections 2/3" in out.splitlines()[0], out
        assert "new quote" in out and "old quote" not in out, out
        assert "Patched." in out and "… 2026-05-11T04:00:00Z update: First." in out, out
        assert "… 2026-05-13T04:00:00Z improvement internal: Mapping added." in out, out
        assert "fields: [techniques]" not in out, out
        assert "Fixed in 2.0." in out and "First delta." not in out and "Exploited now" not in out, out
        assert "## Update — 2026-05-11T04:00:00Z   … unchanged since HEAD" in out, out
        assert "The analysis." in out and "title: \"Example flaw\"" in out, out
        line = next(ln for ln in out.splitlines() if "new quote" in ln)
        n = int(line.split()[0])
        assert "new quote" in s.text().splitlines()[n - 1], (n, line)
        assert er.review_base(s.dir, RUN) == "HEAD"
        (s.dir / "work" / RUN).mkdir(parents=True)
        (s.dir / "work" / RUN / "base.sha").write_text("0123abcd\n", encoding="utf-8")
        assert er.review_base(s.dir, RUN) == "0123abcd"
        new = er.review(s.dir, s.id, RUN, base="HEAD~5")
        assert "shown whole" in new.splitlines()[0] and "old quote" in new, new
        # v4.53: the word diff rides in the same file, written for one Read
        diff = er.review_diff(s.dir, s.id, "HEAD")
        assert '{+- quote: "new quote"+}' in diff and "{+Fixed in 2.0.+}" in diff, diff
        assert "diff --git" not in diff and "@@" in diff, diff
        out = s.dir / "work" / RUN / "verify.iter1.review.1.md"
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = er.main(["--root", str(s.dir), "review", s.id, "--run-id", RUN, "--base", "HEAD",
                          "--diff", "--out", str(out)])
        assert rc == 0 and "Read it whole" in buf.getvalue(), buf.getvalue()
        text = out.read_text(encoding="utf-8")
        assert "Patched." in text and "## This fire's changes, word by word" in text, text[-400:]
    finally:
        s.close()


def test_review_diff_trims_context_and_long_additions():
    """v4.105: a one-word fix no longer prints its whole paragraph a second
    time, a long addition is shortened to its ends, removed text stays whole."""
    words = " ".join(f"w{i}" for i in range(60))
    line = er._compact_diff_line(f"{words} [-old wording-]{{+new wording+}} {words}")
    assert line.startswith("… w50 ") and line.endswith(" w9 …"), line
    assert "[-old wording-]{+new wording+}" in line and "w20" not in line, line
    long_add = "{+" + " ".join(f"a{i}" for i in range(80)) + "+}"
    got = er._compact_diff_line("Lead " + long_add)
    assert "(80 words, whole in the current state above)" in got and "a40" not in got and "a79+}" in got, got
    removed = "[-" + " ".join(f"r{i}" for i in range(80)) + "-]"
    assert er._compact_diff_line(removed) == removed
    assert er._compact_diff_line("short [-a-]{+b+} tail") == "short [-a-]{+b+} tail"
    assert er._compact_diff_line('  - url: "https://x.example/"') == '  - url: "https://x.example/"'
    assert "sources" in er.COLLAPSE_KEYS


def _second(s: "Store", text: str, slug: str = "other-flaw") -> str:
    path = s.dir / "entries" / "2026-05-10" / f"{slug}.md"
    path.write_text(text, encoding="utf-8")
    return f"2026-05-10/{slug}"


def test_apply_writes_records_on_several_entries():
    s = Store(FRESH)
    try:
        other = _second(s, UPDATED)
        batch = f"""=== entry {s.id}
type: correction
--- replace
The analysis ([Vendor, 2026-05-10](https://example.org/advisory)).
--- with
The corrected analysis ([Vendor, 2026-05-10](https://example.org/advisory)).
--- summary
The analysis
  was wrong.
--- section
The analysis now says what the advisory says ([Vendor, 2026-05-10](https://example.org/advisory)).

=== entry {other}
type: improvement
internal: true
--- replace
priority: notable
--- with
priority: high
--- summary
Priority raised.
"""
        plan = er.apply_batch(s.dir, RUN, batch, check_only=True, check_published=False)
        assert "add a correction record" in plan[0] and "add an internal improvement record" in plan[1], plan
        assert "corrected" not in s.text(), "--check writes nothing"
        out = er.apply_batch(s.dir, RUN, batch, check_published=False)
        e = s.entry()
        rec = e["updates"][-1]
        assert rec["type"] == "correction" and rec["fields"] == ["body"] and rec["summary"] == "The analysis was wrong.", rec
        assert "The corrected analysis" in e["body"] and f"## Correction — {rec['at']}" in e["body"]
        o = cm.load_entry(s.dir / "entries" / f"{other}.md", root=s.dir)
        orec = o["updates"][-1]
        assert orec.get("internal") is True and orec["fields"] == ["priority"] and o["priority"] == "high", orec
        assert o["updated_at"] == "2026-05-12T04:00:00Z", "an internal record never moves updated_at"
        assert "fields [body]" in out[0] and "fields [priority]" in out[1], out
        assert all("main analysis " in ln and "/550 words, headroom " in ln for ln in plan + out), \
            "every planned and written entry prints its words against the bound"
        assert er.bound_line("---\nkind: threat\n---\n" + "word " * 560).endswith("OVER by 10")
    finally:
        s.close()


def test_apply_is_all_or_nothing():
    s = Store(FRESH)
    try:
        other = _second(s, UPDATED)
        before_a, before_b = s.text(), (s.dir / "entries" / f"{other}.md").read_text(encoding="utf-8")
        good = f"""=== entry {s.id}
type: improvement
internal: true
--- replace
priority: notable
--- with
priority: high
--- summary
Raised.
"""
        missing = good + f"""
=== entry {other}
type: improvement
internal: true
--- replace
no such sentence
--- with
x
--- summary
y
"""
        _raises(lambda: er.apply_batch(s.dir, RUN, missing, check_published=False), "is not in the entry")
        assert s.text() == before_a, "a plan error writes nothing"
        # a failure at write time (a section heading moved off its record) restores the entries already written
        broken = good + f"""
=== entry {other}
type: improvement
internal: true
--- replace
## Update — 2026-05-12T04:00:00Z
--- with
## Update — 2026-05-12T04:00:01Z
--- summary
y
"""
        _raises(lambda: er.apply_batch(s.dir, RUN, broken, check_published=False), "nothing written")
        assert s.text() == before_a and (s.dir / "entries" / f"{other}.md").read_text(encoding="utf-8") == before_b
    finally:
        s.close()


def test_apply_amends_this_fires_record_and_matches_across_line_breaks():
    s = Store(FRESH)
    try:
        er.add(s.dir, s.id, "correction", RUN, ["body"], "First summary.", "Old section text ([V](https://example.org/a)).", False)
        batch = f"""=== entry {s.id}
--- replace
Old section
text
--- with
New section text
--- replace
summary: >
  An example.
--- with
summary: >
  A sharper example.
--- summary
Second summary.
"""
        out = er.apply_batch(s.dir, RUN, batch, check_published=False)
        e = s.entry()
        assert len(e["updates"]) == 1, "amend never adds a second record"
        rec = e["updates"][0]
        assert rec["summary"] == "Second summary." and set(rec["fields"]) == {"body", "summary"}, rec
        assert "New section text" in e["body"] and "matched across line breaks" in out[0], out
        # v4.154: a `--- section` replaces this fire's section whole (2026-12-25 retro R2)
        er.apply_batch(s.dir, RUN, f"=== entry {s.id}\n--- section\nRewritten ([V](https://example.org/b)).\n",
                       check_published=False)
        e = s.entry()
        assert len(e["updates"]) == 1 and "Rewritten" in e["body"] and "New section text" not in e["body"], e["body"]
        assert e["body"].rstrip().endswith("Rewritten ([V](https://example.org/b))."), e["body"][-200:]
        _raises(lambda: er.apply_batch(s.dir, RUN, f"=== entry {s.id}\ntype: update\n--- summary\nx\n",
                                       check_published=False), "keep its type")
    finally:
        s.close()


def test_apply_on_the_fires_own_entry_writes_no_record_and_deletes_cleanly():
    text = FRESH.replace("The analysis (", "First paragraph.\n\nDrop this paragraph.\n\nThe analysis (")
    s = Store(text)
    own = "2026-05-10T0400Z-intel"
    try:
        out = er.apply_batch(s.dir, own, f"=== entry {s.id}\n--- replace\nDrop this paragraph.\n--- with\n\n",
                             check_published=False)
        assert "own entry" in out[0] and "no record" in out[0], out
        assert "First paragraph.\n\nThe analysis (" in s.text(), s.text()
        assert s.entry()["updates"] == []
    finally:
        s.close()


def test_apply_batch_format_errors():
    for text, needle in [
        ("--- replace\nx\n", "before any"),
        ("=== entry a/b\n--- with\nx\n", "without a `--- replace`"),
        ("=== entry a/b\n--- replace\nx\n", "has no `--- with`"),
        ("=== entry a/b\nwhat: x\n", "expected one of"),
        ("=== entry a/b\n--- summary\nx\n=== entry a/b\n--- summary\ny\n", "one block per entry"),
        ("", "no `=== entry"),
    ]:
        _raises(lambda t=text: er.parse_batch(t), needle)
    s = Store(FRESH)
    try:
        _raises(lambda: er.apply_batch(s.dir, RUN, f"=== entry {s.id}\ntype: update\n--- summary\nx\n",
                                       check_published=False), "needs its `--- section`")
        _raises(lambda: er.apply_batch(s.dir, RUN, f"=== entry {s.id}\n--- summary\nx\n",
                                       check_published=False), "needs `type:`")
        _raises(lambda: er.apply_batch(s.dir, RUN, f"=== entry {s.id}\ntype: update\n--- replace\nExample flaw\n--- with\nB\n"
                                       "--- summary\nx\n--- section\ny\n", check_published=False), "occurs")
    finally:
        s.close()


def test_a_changed_requirements_list_is_a_field_the_record_names():
    before = "---\ntitle: A\nupdates: []\n---\nText.\n"
    after = "---\ntitle: A\nrequirements: [RFI-2026-001]\nupdates: []\n---\nText.\n"
    assert er._fields_between(before, after, "R") == ["requirements"]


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

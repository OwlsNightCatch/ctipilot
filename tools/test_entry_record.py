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
from datetime import datetime, timedelta, timezone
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
    # A KEV listing on a CVE the entry already calls exploited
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


def test_cvss_version_passes_through_every_write():
    # An optional key beside the score. The tool edits rows as text, so
    # it must neither lose the key nor take it for a reader's news.
    s = Store(KEV.replace('    cvss: "9.8"\n', '    cvss: "9.8"\n    cvss_version: "3.1"\n', 1))
    try:
        er.kev_tag(s.dir, s.id, RUN, ["CVE-2026-1"])
        row = s.entry()["cves"][0]
        assert (row["cvss"], row["cvss_version"]) == ("9.8", "3.1") and "cisa-kev" in row["status"], row
        assert '    cvss: "9.8"\n    cvss_version: "3.1"\n' in s.text()
    finally:
        s.close()
    s = Store(KEV)  # a batch writes the key on an entry that had none, and declares `cves`
    try:
        er.apply_batch(s.dir, RUN, f'''=== entry {s.id}
type: improvement
internal: true
--- replace
    cvss: "9.8"
--- with
    cvss: "9.8"
    cvss_version: "3.1"
--- summary
The score names its CVSS version.
''', check_published=False)
        e = s.entry()
        assert e["cves"][0]["cvss_version"] == "3.1" and e["updates"][-1]["fields"] == ["cves"], e["updates"][-1]
    finally:
        s.close()
    before = {"priority": "high", "cves": [{"id": "CVE-2026-1", "cvss": "9.8", "status": ["exploited"]}]}
    after = {"priority": "high", "cves": [{"id": "CVE-2026-1", "cvss": "9.8", "cvss_version": "3.1", "status": ["exploited"]}]}
    assert er.change_moves(before, after) == ([], []), "no change line for a version"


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


def test_outline_maps_paragraphs_and_bounds():
    s = Store(UPDATED)
    try:
        out = er.outline(s.dir, s.id)
        assert "summary 2/45 · summary, first sentence 2/30 · main analysis 2/220 · section 2026-05-12T04:00:00Z 2/80" \
            in out and "headroom" not in out and "OVER" not in out and "    2w  Exploited now" in out, out
        assert "changelog: 2 record(s), last improvement" in out, out
        assert "## Update — 2026-05-12T04:00:00Z" in out and "Exploited now" in out, out
        line = next(ln for ln in out.splitlines() if "Exploited now" in ln)
        n = int(line.split()[0][1:])
        assert s.text().splitlines()[n - 1].startswith("Exploited now"), (n, line)
        assert "updates" not in out.split("frontmatter: ", 1)[1].splitlines()[0], out
    finally:
        s.close()


def test_outline_names_the_detection_items_and_counts_no_code():
    code = ("**Detection:** look back a month:\n\n- Process creation: shells under the web server.\n"
            "  ```commands derived\n  # every shell the web server started\n\n  ps -eo ppid,comm | grep -c sh\n  ```\n"
            "- IIS logs: requests with script tags.\n")
    s = Store(UPDATED.replace("The analysis.\n", "The analysis.\n\n" + code))
    try:
        out = er.outline(s.dir, s.id)
        assert "main analysis 20/220" in out and "Detection 17/110" in out, out
        # an older entry is never asked for a class: its list is named only for the code on it, without a mark
        assert "  Detection items: process-creation [commands derived, 3 lines, no word counted] · older item" in out, out
        assert "NO CLASS" not in out
        bare = Store(UPDATED.replace("The analysis.\n", "The analysis.\n\n**Detection:**\n\n- IIS logs: script tags.\n- More: x.\n"))
        try:
            assert "Detection items" not in er.outline(bare.dir, bare.id), "an older list without code gets no line"
        finally:
            bare.close()
        # the entry of a fire on the list form is told which item lacks its class
        rid = er.cm.parse_yaml_subset(er.cm.split_frontmatter(s.text())[0])["run_id"]
        record = s.dir / "runs" / rid[:10] / f"{rid}.md"
        record.parent.mkdir(parents=True)
        for version, mark in (("v4.170", "older item"), ("v4.171", "NO CLASS"), ('"4.180"', "NO CLASS")):
            record.write_text(f"---\nrun_id: {rid}\nprompt_version: {version}\n---\n", encoding="utf-8")
            out = er.outline(s.dir, s.id)
            assert f"no word counted] · {mark}" in out, (version, out)
        assert er.wb.ITEMS_SINCE == (4, 171)
        assert "holds an empty line" in out, "a fence in the wrong shape is named with its fix"
        item = next(ln for ln in out.splitlines() if "- Process creation" in ln)
        assert "  13w  " in item and "# every shell" in item, "the code is part of its item, and no heading"
        assert not [ln for ln in out.splitlines() if ln.strip().startswith("L") and "# every shell" in ln[:16]], out
    finally:
        s.close()
    # a record that only adds code to a Detection item still supports the change kind `check`
    before = {"priority": "high", "body": "Text.\n\n**Detection:**\n\n- Process creation: shells under the web server."}
    after = dict(before, body=before["body"] + "\n  ```commands derived\n  ps -eo ppid,comm,args --sort=ppid\n  pgrep -P 1 -l\n  ```")
    assert "check" in er.change_moves(before, after)[1] and "check" not in er.change_moves(before, before)[1]


RANGES = ("""    fixed: null
    affected_ranges:
      - product: "Vendor One"
        introduced: "0"
        last_affected: "1.9"
    fixed_versions: []
    ranges_complete: false
""")


def test_structured_versions_go_on_an_entry_that_has_them_or_is_new_enough():
    if shutil.which("git") is None:
        print("  skip test_structured_versions_go_on_an_entry_that_has_them_or_is_new_enough: no git")
        return
    assert er.RANGES_SINCE == (4, 172)
    with_keys = VULN.replace("    fixed: null\n", RANGES)
    s = _git_store(VULN)
    try:
        rid = cm.parse_yaml_subset(cm.split_frontmatter(VULN)[0])["run_id"]
        record = s.dir / "runs" / rid[:10] / f"{rid}.md"
        record.parent.mkdir(parents=True)
        assert er.ranges_backfill(s.dir, s.id) == "" and "Structured versions" not in er.outline(s.dir, s.id), \
            "an older entry without the keys is asked for nothing"
        # nothing is backfilled: an entry from before the keys never gets them, with or without a run record
        s.path.write_text(with_keys, encoding="utf-8")
        for version in (None, "v4.171"):
            if version:
                record.write_text(f"---\nrun_id: {rid}\nprompt_version: {version}\n---\n", encoding="utf-8")
            assert "This entry is older" in er.ranges_backfill(s.dir, s.id), version
            _raises(lambda: er.add(s.dir, s.id, "improvement", RUN, ["cves"], "Ranges added.", None, True), "This entry is older")
            assert s.text() == with_keys, "a refused record leaves the file as it was"
        # an entry first published with the keys takes them in a later fire, as an internal record on `cves`
        record.write_text(f"---\nrun_id: {rid}\nprompt_version: v4.172\n---\n", encoding="utf-8")
        assert er.ranges_backfill(s.dir, s.id) == ""
        er.add(s.dir, s.id, "improvement", RUN, ["cves"], "Ranges added from the vendor's table.", None, True)
        rec = s.entry()["updates"][-1]
        assert rec["fields"] == ["cves"] and rec.get("internal") is True and rec.get("change") is None, rec
        out = er.outline(s.dir, s.id)
        assert "Structured versions (keep them in step with `affected` and `fixed`): CVE-2026-1111 1 range(s), 0 fixed, not complete" in out, out
        s.path.write_text(VULN, encoding="utf-8")
        assert "CVE-2026-1111 NO ranges_complete" in er.outline(s.dir, s.id), "a new enough row that says nothing is named"
    finally:
        s.close()
    # an entry that has the keys keeps the right to change them, whatever its run record says
    s = _git_store(with_keys)
    try:
        s.path.write_text(with_keys.replace('last_affected: "1.9"', 'last_affected: "1.10"'), encoding="utf-8")
        assert er.ranges_backfill(s.dir, s.id) == ""
        assert "1 range(s), 0 fixed, not complete" in er.outline(s.dir, s.id)
        plan = ("=== entry " + s.id + "\ntype: improvement\ninternal: true\nfields: cves\n--- summary\nRange corrected.\n")
        s.path.write_text(with_keys, encoding="utf-8")
        blocks = er.parse_batch(plan + '--- replace\n        last_affected: "1.9"\n--- with\n        last_affected: "1.10"\n')
        assert er._plan_block(s.dir, blocks[0], RUN, False)["text"].count('"1.10"') == 1
    finally:
        s.close()
    # the batch path refuses a backfill like `add` does
    s = _git_store(VULN)
    try:
        plan = ("=== entry " + s.id + "\ntype: improvement\ninternal: true\nfields: cves\n--- summary\nRanges added.\n"
                "--- replace\n    fixed: null\n--- with\n" + RANGES)
        _raises(lambda: er._plan_block(s.dir, er.parse_batch(plan)[0], RUN, False), "This entry is older")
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
        # The word diff rides in the same file, written for one Read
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
    """A one-word fix no longer prints its whole paragraph a second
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
        # Words before and after the edit, against the bound of the priority
        assert all("; words main analysis 2 to 3/220" in ln for ln in (plan[0], out[0])), (plan, out)
        assert "words main analysis 2/280, section 2026-05-12T04:00:00Z 2/80" in out[1], out
        assert "headroom" not in "".join(plan + out)
        long = "---\nkind: threat\npriority: notable\nsourcing_note: \"" + "word " * 36 + "\"\n---\n" + "word " * 230
        assert er.bound_line(long) == "words main analysis 230/220 OVER by 10, inside the margin to 275, sourcing_note 36/35 OVER by 1, inside the margin to 43", \
            er.bound_line(long)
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
        # A `--- section` replaces this fire's section whole (2026-12-25 retro R2)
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


VULN = FRESH.replace("priority: notable\n", "priority: high\n").replace("tags: [vulnerability]\n", """tags: [vulnerability]
regions: [europe]
affected_products: ["Vendor One"]
cves:
  - id: CVE-2026-1111
    status: [no-patch]
    affected: "before 2.0"
    fixed: null
actions:
  - "Block the port."
""").replace("\nThe analysis", "\n**Exposure:** servers with the feature on.\n\n**Detection:** web server logs.\n\nThe analysis")


def _moves(old: str, *swaps, home: str = "switzerland"):
    new = old
    for a, b in swaps:
        assert a in new, a
        new = new.replace(a, b)
    return er.change_moves(er._entry_of(old), er._entry_of(new), home)


def test_the_diff_decides_which_change_lines_are_due_and_allowed():
    st = "status: [no-patch]"
    cases = [
        ([(st, "status: [no-patch, exploited]")], ["exploited"], ["exploited"]),
        ([("priority: high", "priority: critical")], ["priority"], ["priority"]),
        ([("priority: high", "priority: notable")], [], []),
        ([(st, "status: [patch-available]"), ("fixed: null", "fixed: \"2.0\"")], ["fix"], ["fix"]),
        ([("  - \"Block the port.\"", "  - \"Block the port.\"\n  - \"Rotate the key.\"")], ["action"], ["action"]),
        ([("Block the port.", "Block the port on every node.")], [], ["action"]),
        ([("before 2.0", "before 2.1")], [], ["affected"]),
        ([("web server logs.", "web server logs, then new accounts created after the first login.")], [], ["check"]),
        ([("web server logs.", "the web server logs.")], [], []),
        ([("The analysis", "The longer analysis")], [], []),
        ([("tags: [vulnerability]", "tags: [vulnerability, actively-exploited]")], ["exploited"], ["exploited"]),
    ]
    for swaps, need, may in cases:
        assert _moves(VULN, *swaps) == (need, may), (swaps, _moves(VULN, *swaps))
    # a KEV listing on a flaw the entry already calls exploited is no news
    known = VULN.replace(st, "status: [no-patch, exploited]")
    assert _moves(known, ("no-patch, exploited", "no-patch, exploited, cisa-kev"),
                  ("tags: [vulnerability]", "tags: [vulnerability, actively-exploited]")) == ([], [])
    # a notable entry returns only on the four moves, or when it touches the home region
    quiet = VULN.replace("priority: high", "priority: notable")
    assert _moves(quiet, ("before 2.0", "before 2.1")) == ([], [])
    assert _moves(quiet, (st, "status: [exploited]"))[0] == ["exploited"], "a dropped no-patch alone is no fix"
    assert _moves(quiet.replace("[europe]", "[switzerland]"), ("before 2.0", "before 2.1")) == ([], ["affected"])
    assert _moves(quiet, ("[europe]", "[europe, switzerland]")) == ([], ["affected"])


def test_a_replaced_action_counts_by_the_words_it_shares():
    # R4 M2: ClickDimensions, Vite and Redis swapped their one action, and the tool refused the line
    old = VULN.replace("Block the port.", "Update the server to 2.0 and restart the service on every node.")
    quiet = old.replace("priority: high", "priority: notable")
    old_action = "Update the server to 2.0 and restart the service on every node."
    new = "Revoke every connector credential, then change the password of its account."
    partly = "Update the server to 2.0 and revoke credentials, tokens, keys of its connectors."
    reworded = "Update the server to 2.0 and restart the service on all nodes."
    for text in (old, quiet):
        assert _moves(text, (old_action, new)) == (["action"], ["action"])
        assert _moves(text, (old_action, partly)) == ([], ["action"])
    assert _moves(old, (old_action, reworded)) == ([], ["action"])
    assert _moves(quiet, (old_action, reworded)) == ([], [])
    # one action split in two says nothing new
    assert _moves(old, (f'  - "{old_action}"', '  - "Update the server to 2.0."\n  - "Restart the service on every node."')) \
        == ([], ["action"])


def test_a_first_fixed_version_is_a_fix_whatever_the_status_says():
    # R4 M3: PingAM and Webmin
    for none in ("null", '"No fixed version named in the CNA text"', '"no fixed release as of 2026-12-21"', '"pending"'):
        for text in (VULN, VULN.replace("priority: high", "priority: notable")):
            text = text.replace("fixed: null", f"fixed: {none}")
            assert _moves(text, (f"fixed: {none}", 'fixed: "8.1.2"')) == (["fix"], ["fix"]), none
    assert _moves(VULN.replace("fixed: null", 'fixed: "2.0"'), ('fixed: "2.0"', 'fixed: "2.1"')) == ([], ["fix", "withdrawn"])
    assert _moves(VULN, ("fixed: null", 'fixed: "no fix as of 2026-12-22"')) == ([], ["fix"])
    assert _moves(VULN.replace("fixed: null", 'fixed: "2.0, no fix for 1.x"'), ("2.0, no fix for 1.x", "2.0")) \
        == ([], ["fix", "withdrawn"]), "a value that names a version first did name one"
    young = _aged(VULN)
    s = _git_store(young)
    try:
        s.path.write_text(young.replace("fixed: null", 'fixed: "2.690"'), encoding="utf-8")
        _raises(lambda: er.add(s.dir, s.id, "update", RUN, ["cves", "body"], None, SEC, False),
                "CVE-2026-1111 still says `no-patch`: correct its status")
    finally:
        s.close()


def test_no_confirmed_fix_is_no_fix():
    # R6: "no" and "fix" stood apart, so 36 values of the store counted as a named release
    for none in ("No confirmed fix (Rapid7 tracker); ZCS 10.1.22 leaves it unchanged",
                 "No complete confirmed fix as of 2026-12-17 (Rapid7); the record lists 10.1.16 through 10.1.21 as affected",
                 "No permanent fix yet, and the December 2026 security updates do not carry it",
                 "No public fix as of 10.1.23 (Rapid7)", "no tagged release; commits 3e5e7bda and 66c654b9",
                 "No vendor patch is offered for the design weakness; IPMI 2.0", "9.x: no fix yet",
                 "not obtainable at publication; same limitation as CVE-2026-77645"):
        assert not er._names_fix(none), none
        assert _moves(VULN.replace("fixed: null", f'fixed: "{none}"'), (none, "Exchange SE CU1 build 15.2.2562.20")) \
            == (["fix"], ["fix"]), none
    for named in ("2024.0.7 and 2025.0.4; no patch for unsupported versions", "3.3.17 (no fixed 4.x release)",
                  "KB5072033", "Hotfix 12.4.3-03670", "ZCS 10.1.24"):
        assert er._names_fix(named), named


def test_no_value_of_the_store_that_opens_with_no_names_a_fix():
    """The "no confirmed fix" part of the pattern moved 36 of the 1,688 values
    of 2026-12-25. The count moves with the store, so the test holds what made
    them right: each opens with "no" or "not", and none that opens so names a fix."""
    import re
    part = r"|\b(?:no|not)\b(?:\W+[\w-]+){0,4}?\W+(?:fix\w*|patch\w*|update|version|release\w*)|\bnot obtainable\b"
    new = er._NO_FIX_RE
    assert part in new.pattern
    # fixed values first: an instance or the filled profile runs this on a small store
    vals = ["No confirmed fix (Rapid7 tracker); ZCS 10.1.22 leaves it unchanged", "No public fix as of 10.1.23 (Rapid7)",
            "no tagged release; commits 3e5e7bda and 66c654b9", "none for 8.1", "8.0.3; no fix for 7.x"]
    vals += [str(c.get("fixed")) for e in cm.collect_entries() for c in e.get("cves") or [] if c.get("fixed")]
    wrong = sorted({v for v in vals if re.match(r"\W*(?:no|not|none)\b", v, re.I) and er._names_fix(v)})
    assert not wrong, wrong
    er._NO_FIX_RE = re.compile(new.pattern.replace(part, ""), re.I)
    try:
        moved = [v for v in vals if er._names_fix(v)]
    finally:
        er._NO_FIX_RE = new
    moved = [v for v in moved if not er._names_fix(v)]
    assert set(vals[:3]) <= set(moved) and all(re.match(r"not?\b", v, re.I) for v in moved), moved


def test_a_moved_target_version_may_return_the_entry():
    # R6 N1: Acronis 1.9.3.1031 to 1.9.3.1036 shared every other word and was refused
    old = VULN.replace("priority: high", "priority: notable").replace("Block the port.", "Install 8.0.3 on every node.")
    assert _moves(old, ("Install 8.0.3", "Install 8.0.4")) == ([], ["action"])
    assert _moves(old, ("Install 8.0.3 on every node.", "Install 8.0.3 on each node.")) == ([], [])
    # a fix withdrawn, or replaced by another build
    fixed = old.replace("fixed: null", 'fixed: "8.0.3"').replace("[no-patch]", "[patch-available]")
    for new in ('"8.0.4"', '"none, 8.0.3 withdrawn"', "null"):
        assert _moves(fixed, ('fixed: "8.0.3"', f"fixed: {new}")) == ([], ["fix", "withdrawn"]), new
    assert _moves(fixed, ('fixed: "8.0.3"', 'fixed: "8.0.3 and 7.4.2"')) == ([], ["withdrawn"])
    assert _moves(fixed, ("[patch-available]", "[no-patch]")) == ([], ["fix", "withdrawn"])
    import contextlib
    import io
    fixed = _aged(fixed)
    s = _git_store(fixed)
    try:
        s.path.write_text(fixed.replace("Install 8.0.3", "Install 8.0.4").replace('fixed: "8.0.3"', 'fixed: "8.0.4"'),
                          encoding="utf-8")
        before, err = s.text(), io.StringIO()
        with contextlib.redirect_stderr(err):
            er.add(s.dir, s.id, "update", RUN, ["actions", "cves", "body"], None, SEC, False)
        assert "NOTE" in err.getvalue() and "a version a task or `fixed` names has moved" in err.getvalue(), err.getvalue()
        s.path.write_text(before, encoding="utf-8")
        # the example line of prompts/cti-run.md step 3a
        line = "Fixed builds of 8.0 were withdrawn on 23 December. Install 8.0.4 instead."
        for kind in ("fix", "action"):
            s.path.write_text(before, encoding="utf-8")
            er.add(s.dir, s.id, "update", RUN, ["actions", "cves", "body"], None, SEC, False,
                   change={"kind": kind, "line": line})
        assert er.record_problems(s.dir, s.id, RUN) == []
    finally:
        s.close()


def test_a_cve_id_for_a_flaw_already_called_exploited_is_no_news():
    # R4 minor 1: PaperCut and SEPPmail carry the tag and no CVE id yet
    known = VULN.replace("tags: [vulnerability]", "tags: [vulnerability, actively-exploited]")
    row = "cves:\n  - id: CVE-2026-1111\n    status: [no-patch]\n    affected: \"before 2.0\"\n    fixed: null\n"
    assert row in known
    first = ("cves: []\n", row.replace("no-patch", "exploited"))
    assert "exploited" not in _moves(known.replace(row, "cves: []\n"), first)[0]
    assert "exploited" in _moves(VULN.replace(row, "cves: []\n"), first)[0]
    # Drupal, Danfoss and PAN-OS in November: a second flaw beside the ids the entry has is news
    second = "  - id: CVE-2026-2222\n    status: [exploited]\nactions:"
    assert _moves(known, ("actions:", second))[0] == ["exploited"]
    assert _moves(known, ("status: [no-patch]", "status: [no-patch, exploited]"))[0] == ["exploited"], \
        "a CVE the entry named and did not call exploited is news"


def test_a_required_line_is_not_skipped_by_the_records_type():
    # R4 M4
    import contextlib
    import io
    s = _git_store(VULN)
    try:
        s.path.write_text(VULN.replace("status: [no-patch]", "status: [no-patch, exploited]"), encoding="utf-8")
        _raises(lambda: er.add(s.dir, s.id, "update", RUN, ["cves"], "S.", None, True), "an internal record moves exploited")
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            er.add(s.dir, s.id, "correction", RUN, ["cves", "body"], None, SEC, False)
        assert "NOTE" in err.getvalue() and "if the world changed and not the entry, this is an update" in err.getvalue(), err.getvalue()
        got = er.record_problems(s.dir, s.id, RUN)
        assert len(got) == 1 and isinstance(got[0], er.Soft), got
    finally:
        s.close()


def _git_store(text: str) -> "Store":
    s = Store(text)
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *a],  # noqa: E731
                                  cwd=s.dir, capture_output=True, text=True, check=True)
    g("init", "-q")
    g("add", "-A")
    g("commit", "-qm", "base")
    return s


SEC = "Fixed in 2.0 ([Vendor, 2026-05-11](https://example.org/advisory))."


def test_add_requires_and_refuses_a_change_line():
    young = _aged(VULN)
    s = _git_store(young)
    try:
        s.path.write_text(young.replace("status: [no-patch]", "status: [patch-available]"), encoding="utf-8")
        before = s.text()

        def add(rtype="update", internal=False, change=None):
            return er.add(s.dir, s.id, rtype, RUN, ["cves", "body"], "S." if internal else None,
                          None if internal else SEC, internal, change=change)

        _raises(add, "moves fix and carries no change line")
        _raises(lambda: add(change={"kind": "check", "line": "Look again."}), "`check` is not in this record's diff")
        _raises(lambda: add("correction", change={"kind": "fix", "line": "Fixed."}), "stands only on a reader-facing `update`")
        _raises(lambda: add(internal=True, change={"kind": "fix", "line": "Fixed."}), "only on a reader-facing")
        _raises(lambda: add(change={"kind": "fix", "line": "w " * 26}), "26 words (bound 25)")
        _raises(lambda: add(change={"kind": "fix", "line": "See [V](https://x.example)."}), "plain text")
        assert s.text() == before, "a refused record leaves the file as it was"
        add("correction")   # a correction never returns an entry, so it needs no line
        s.path.write_text(before, encoding="utf-8")
        line = "2.0 fixes it: install it, \"today\"."
        at = add(change={"kind": "fix", "line": line})
        rec = s.entry()["updates"][-1]
        assert rec["change"] == {"kind": "fix", "line": line} and s.entry()["updated_at"] == at, rec
        # amend: one key alone, a quiet record refused while the diff needs a line
        er.amend(s.dir, s.id, RUN, None, None, None, check_published=False, change={"line": "Install 2.0."})
        assert s.entry()["updates"][-1]["change"] == {"kind": "fix", "line": "Install 2.0."}
        assert s.text().count("    change:") == 1
        _raises(lambda: er.amend(s.dir, s.id, RUN, None, None, None, check_published=False, change={"kind": "none"}),
                "carries no change line")
        # the fix is reverted: the line has nothing to stand on
        s.path.write_text(s.text().replace("status: [patch-available]", "status: [no-patch]"), encoding="utf-8")
        _raises(lambda: er.amend(s.dir, s.id, RUN, "New.", None, None, check_published=False), "not in this record's diff")
        er.amend(s.dir, s.id, RUN, None, None, None, check_published=False, change={"kind": "none"})
        assert "change" not in s.entry()["updates"][-1]
    finally:
        s.close()


def _aged(text: str, days: float = 5) -> str:
    """The entry first published this many days ago (age decides whether a correction returns it)."""
    at = datetime.now(timezone.utc) - timedelta(days=days)
    assert 'discovered_at: "2026-05-10T04:00:00Z"' in text
    return text.replace('discovered_at: "2026-05-10T04:00:00Z"', f'discovered_at: "{at:%Y-%m-%dT%H:%M:%SZ}"')


def test_a_correction_of_a_task_or_priority_returns_a_critical_or_high_entry():
    # Whoever acted on the wrong task or priority must see the correction
    line = {"kind": "action", "line": "The port to block was wrong: block 8443, not 443."}
    task = ("Block the port.", "Block the management port.")
    quiet = VULN.replace("priority: high", "priority: notable")
    # (entry at HEAD, swaps, the kinds that return it)
    cases = [(VULN, [task], ["action"]), (VULN, [("priority: high", "priority: notable")], ["priority"]),
             (VULN, [("priority: high", "priority: critical"), task], ["priority", "action"]),
             (quiet, [("priority: notable", "priority: high")], ["priority"]),
             (quiet, [("priority: notable", "priority: routine")], []), (quiet, [task], []),
             (VULN, [("before 2.0", "before 2.1")], []), (VULN, [("status: [no-patch]", "status: [exploited]")], [])]
    for old, swaps, want in cases:
        new = old
        for a, b in swaps:
            new = new.replace(a, b)
        assert er.correction_moves(er._entry_of(old), er._entry_of(new)) == want, (swaps, want)
        old, new = _aged(old), _aged(new)
        s = _git_store(old)
        try:
            s.path.write_text(new, encoding="utf-8")

            def add(change=None, rtype="correction"):
                return er.add(s.dir, s.id, rtype, RUN, ["body"], None, SEC, False, change=change)
            if not want:
                _raises(lambda: add(line), "stands only on a reader-facing `update`")
                add()
                continue
            _raises(add, "the correction changes " + " and ".join({"priority": "the priority", "action": "a task"}[k] for k in want))
            _raises(lambda: add({"kind": "check", "line": "Look again."}), "`check` is not in this record's diff")
            _raises(lambda: add({"kind": want[0], "line": "w " * 26}), "26 words (bound 25)")
            assert s.text() == new, "a refused record leaves the file as it was"
            stamp = s.entry()["updated_at"]
            add({"kind": want[0], "line": "It was wrong. Do this instead."})
            assert s.entry()["updates"][-1]["change"]["kind"] == want[0] and s.entry()["updated_at"] == stamp, "no new date"
            _raises(lambda: er.amend(s.dir, s.id, RUN, None, None, None, check_published=False, change={"kind": "none"}),
                    "carries no change line")
        finally:
            s.close()


def test_a_correction_line_stays_off_every_other_record():
    s = _git_store(_aged(VULN))
    try:
        s.path.write_text(s.text().replace("Block the port.", "Block the management port."), encoding="utf-8")
        line = {"kind": "action", "line": "Block the management port."}
        _raises(lambda: er.add(s.dir, s.id, "improvement", RUN, ["actions"], None, SEC, False, change=line), "stands only on")
        _raises(lambda: er.add(s.dir, s.id, "correction", RUN, ["actions"], "S.", None, True, change=line), "stands only on")
        er.add(s.dir, s.id, "correction", RUN, ["actions"], None, SEC, False, change=line)
        assert er.record_problems(s.dir, s.id, RUN) == []
        assert "stands only on" in er.record_problems(s.dir, s.id, RUN, corrections=False)[0], "a run before v4.163"
        # the record is part of a commit: its own fields say whether it may carry a line
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", "commit", "-qam", "fire"], cwd=s.dir, check=True)
        rec = s.entry()["updates"][-1]
        assert er.record_problems(s.dir, s.id, RUN, rec=rec) == []
        assert "stands only on" in er.record_problems(s.dir, s.id, RUN, rec={**rec, "fields": ["cves"]})[0]
        assert er.record_problems(s.dir, s.id, RUN, rec={**rec, "change": None}) == [], "its diff is gone, so nothing is asked"
    finally:
        s.close()


def test_a_correction_returns_only_an_entry_of_the_last_thirty_days():
    # C3a: on two review days in October 59 old entries would have come back at once
    line = {"kind": "action", "line": "Wrong port: block the management port."}
    task = ("Block the port.", "Block the management port.")
    lower = ("priority: high", "priority: notable")
    at = "2026-12-27T05:00:00Z"
    # (first published, swap, does it return)
    cases = [("2026-11-28T05:00:00Z", task, True), ("2026-11-26T05:00:00Z", task, False),
             ("2026-11-27T05:00:00Z", task, True), ("2026-11-27T04:59:59Z", task, False),
             ("2026-11-28T05:00:00Z", lower, True), ("2026-08-01T05:00:00Z", lower, False)]
    assert er.CORRECTION_RETURN_DAYS == 30
    for first, swap, returns in cases:
        s = _git_store(VULN.replace("2026-05-10T04:00:00Z", first))
        try:
            new = s.text().replace(*swap)
            s.path.write_text(new, encoding="utf-8")
            change = dict(line, kind="priority") if swap is lower else line

            def add(c=None):
                return er.add(s.dir, s.id, "correction", RUN, ["body"], None, SEC, False, at=at, change=c)
            _raises(add if returns else lambda: add(change), "carries no change line" if returns else "more than 30 days before")
            assert s.text() == new, "a refused record leaves the file as it was"
            add(change if returns else None)
            assert er.record_problems(s.dir, s.id, RUN) == [], (first, swap)

            def amend(c):
                er.amend(s.dir, s.id, RUN, None, None, None, check_published=False, change=c)
            _raises(lambda: amend({"kind": "none"} if returns else change),
                    "carries no change line" if returns else "Leave the change line out")
            # the gate's view of a record someone typed, and of one that is part of a commit
            rec = s.entry()["updates"][-1]
            typed = {**rec, "change": change}
            assert (er.record_problems(s.dir, s.id, RUN, rec=typed) == []) is returns
            subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", "commit", "-qam", "fire"], cwd=s.dir, check=True)
            typed["fields"] = ["actions", "priority"]
            assert (er.record_problems(s.dir, s.id, RUN, rec=typed) == []) is returns
        finally:
            s.close()


def test_the_age_limit_leaves_updates_and_raised_priorities_alone():
    # an old entry: an update still needs its line, a correction that raises the priority is a note as before v4.163
    s = _git_store(_aged(VULN, 200))
    try:
        s.path.write_text(s.text().replace("priority: high", "priority: critical"), encoding="utf-8")
        _raises(lambda: er.add(s.dir, s.id, "update", RUN, ["priority"], None, SEC, False), "moves priority and carries no change line")
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            er.add(s.dir, s.id, "correction", RUN, ["priority"], None, SEC, False)
        assert "this is an update" in err.getvalue(), err.getvalue()
    finally:
        s.close()


# The 51 updates that returned an entry older than 30 days in the 60 days to
# 2026-12-27T09:00Z, as (how many, required, supported) by `change_moves` over git.
RETURNS_60_DAYS = [
    (5, "", ""), (4, "", "action"), (2, "", "action affected"), (2, "", "action affected check"), (2, "", "action check"),
    (1, "", "fix action"), (1, "", "fix affected"), (1, "", "fix withdrawn"), (2, "", "fix withdrawn action"),
    (3, "", "fix withdrawn action affected"), (3, "", "fix withdrawn action affected check"), (1, "", "withdrawn"),
    (2, "action", "action affected check"), (1, "action", "withdrawn action"), (1, "fix", "fix action"),
    (1, "fix", "fix action affected"), (1, "fix", "fix withdrawn"),
    (1, "exploited", "exploited"),                # Elementor Pro, 2026-12-26
    (3, "exploited", "exploited action"),         # Forminator, 2026-12-26, is one
    (1, "exploited", "exploited fix action affected"), (1, "exploited", "exploited fix affected"),
    (1, "exploited action", "exploited action"), (1, "exploited action", "exploited action affected"),
    (1, "exploited action", "exploited action affected check"), (1, "exploited action", "exploited fix action affected check"),
    (1, "exploited fix action", "exploited fix action"), (1, "exploited priority", "exploited priority action"),
    (1, "exploited priority", "exploited priority action affected check"),
    (1, "exploited priority action", "exploited priority action affected"),
    (1, "exploited priority action", "exploited priority action affected check"),
    (2, "exploited priority action", "exploited priority action check"),
    (1, "exploited priority action", "exploited priority fix withdrawn action affected check"),
]
# Of the quiet ones that support `withdrawn`, read by hand, one was a withdrawn
# fix: Cisco Secure Email Gateway, reissued under the same number on 2026-11-04.
WITHDRAWN_60_DAYS = 1


def test_of_51_returns_on_old_entries_19_return_under_the_age_rule():
    assert sum(n for n, _, _ in RETURNS_60_DAYS) == 51 and er.UPDATE_RETURN_DAYS == 30
    required = declarable = 0
    for n, need, may in RETURNS_60_DAYS:
        got_need, got_may = er.returning_moves(need.split(), may.split())
        assert set(got_may) <= {"exploited", "priority", "withdrawn"} and set(got_need) <= set(got_may), (need, may)
        required += n * bool(got_need)
        declarable += n * (got_may == ["withdrawn"])
    assert required == 18 and declarable == 12, (required, declarable)
    assert required + WITHDRAWN_60_DAYS == 19


def test_an_update_returns_an_old_entry_only_when_exploited_raised_or_its_fix_withdrawn():
    at, young, old = "2026-12-27T05:00:00Z", "2026-11-27T05:00:00Z", "2026-11-27T04:59:59Z"   # 30 days, and a second more
    fixed = VULN.replace("fixed: null", 'fixed: "8.0.3"').replace("[no-patch]", "[patch-available]")
    exploited = VULN.replace("[no-patch]", "[no-patch, exploited]")
    st = "status: [no-patch]"
    quiet = "the record is still written, quietly, and shows on the entry and on the changes page"
    # (entry, first published, swap, kind, None = the line is required, "" = accepted and optional, else the refusal)
    cases = [
        (VULN, old, (st, "status: [no-patch, exploited]"), "exploited", None),
        (VULN, old, ("priority: high", "priority: critical"), "priority", None),
        (VULN, old, ("priority: high", "priority: notable"), "priority", "supports none: the update is quiet"),
        (exploited, old, ("no-patch, exploited", "no-patch, exploited, cisa-kev"), "exploited", "supports none"),
        (VULN, old, ("fixed: null", 'fixed: "2.0"'), "fix", quiet),
        (VULN, young, ("fixed: null", 'fixed: "2.0"'), "fix", None),
        (VULN, old, ("Block the port.", "Revoke every connector credential."), "action", quiet),
        (VULN, young, ("Block the port.", "Revoke every connector credential."), "action", None),
        (VULN, old, ("before 2.0", "before 2.1"), "affected", quiet),
        (VULN, young, ("before 2.0", "before 2.1"), "affected", ""),
        # Cisco Secure Email Gateway: the same number, issued again
        (fixed, old, ('fixed: "8.0.3"', 'fixed: "8.0.3 (reissued 2026-12-26)"'), "withdrawn", ""),
        (fixed, young, ('fixed: "8.0.3"', 'fixed: "8.0.3 (reissued 2026-12-26)"'), "withdrawn", ""),
        (fixed, old, ("[patch-available]", "[no-patch]"), "withdrawn", ""),
        (VULN, old, ("fixed: null", 'fixed: "2.0"'), "withdrawn", "supports none: the update is quiet"),
        (fixed, old, ("before 2.0", "before 2.1"), "withdrawn", "supports none: the update is quiet"),
    ]
    for text, first, swap, kind, want in cases:
        s = _git_store(text.replace("2026-05-10T04:00:00Z", first))
        try:
            new = s.text().replace(*swap)
            assert new != s.text(), swap
            s.path.write_text(new, encoding="utf-8")
            line = {"kind": kind, "line": "It moved. Act again."}

            def add(change=None):
                with contextlib.redirect_stderr(io.StringIO()) as err:
                    er.add(s.dir, s.id, "update", RUN, ["cves", "body"], None, SEC, False, at=at, change=change)
                return err.getvalue()
            if want is None:
                _raises(add, "carries no change line")
            elif want:
                _raises(lambda: add(line), want)
            assert s.text() == new, "a refused record leaves the file as it was"
            if not want:
                add(line)
                assert er.record_problems(s.dir, s.id, RUN) == [], (first, swap, kind)
                s.path.write_text(new, encoding="utf-8")
            if want is not None:
                notes = add()
                assert s.entry()["updates"][-1].get("change") is None and s.entry()["updated_at"] == at, "quiet, and dated"
                assert ("was a fix withdrawn or reissued" in notes) == (first == old and kind == "withdrawn" and not want), (swap, notes)
        finally:
            s.close()


def test_the_age_rule_spares_internal_records_older_runs_and_rule_made_advisories():
    base = _aged(VULN, 31)
    task = ("Block the port.", "Revoke every connector credential.")
    s = _git_store(base)
    try:
        # an internal record would hide a first fix or a new task, whatever the age
        for swap in (("fixed: null", 'fixed: "2.0"'), task):
            s.path.write_text(base.replace(*swap), encoding="utf-8")
            _raises(lambda: er.add(s.dir, s.id, "update", RUN, ["cves"], "S.", None, True), "an internal record moves")
        s.path.write_text(base.replace(*task), encoding="utf-8")
        er.add(s.dir, s.id, "update", RUN, ["actions", "body"], None, SEC, False)
        rec = {**s.entry()["updates"][-1], "change": {"kind": "action", "line": "Revoke them."}}
        assert "more than 30 days before" in er.record_problems(s.dir, s.id, RUN, rec=rec)[0]
        assert er.record_problems(s.dir, s.id, RUN, rec=rec, aged_updates=False) == [], "a run before v4.165"
        # an advisory the organization's own rule added keeps its line
        block = 'rule_advisory:\n  ids: ["adv-1a2b3c4d"]\n  component: "Gate"\n  rule: "advisory: exposed"\nactions:'
        s.path.write_text(base.replace(*task).replace("actions:", block), encoding="utf-8")
        er.add(s.dir, s.id, "update", RUN, ["actions", "rule_advisory", "body"], None, SEC, False, change=rec["change"])
        assert er.record_problems(s.dir, s.id, RUN) == []
        # part of a commit: the diff is gone, the kind and the record's fields decide
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", "commit", "-qam", "fire"], cwd=s.dir, check=True)
        rec = s.entry()["updates"][-1]
        assert er.record_problems(s.dir, s.id, RUN, rec=rec) == []
        typed = {**rec, "fields": ["actions"]}
        assert "more than 30 days before" in er.record_problems(s.dir, s.id, RUN, rec=typed)[0]
        assert er.record_problems(s.dir, s.id, RUN, rec=typed, aged_updates=False) == []
        assert er.record_problems(s.dir, s.id, RUN, rec={**typed, "change": {"kind": "withdrawn", "line": "Install it again."}}) == []
    finally:
        s.close()


def test_a_commit_in_the_middle_of_a_run_narrows_no_record():
    """The 2026-12-27 audit committed between two rounds of fixes, and the second
    round cut 44 records down to the fields that had changed since that commit."""
    s = _git_store(_aged(VULN))
    git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *a],  # noqa: E731
                                    cwd=s.dir, capture_output=True, text=True, check=True).stdout.strip()
    try:
        head = git("rev-parse", "HEAD")
        s.path.write_text(s.text().replace("Block the port.", "Block the management port."), encoding="utf-8")
        er.add(s.dir, s.id, "improvement", RUN, ["actions", "body"], None, SEC, False)
        git("commit", "-qam", "fire, first round")
        fix = f"=== entry {s.id}\n--- section\nFixed in 2.0, says the vendor ([Vendor, 2026-05-11](https://example.org/advisory)).\n"
        assert er.fire_ref(s.dir, RUN) == "HEAD", "no base.sha: nothing else to measure against"
        (s.dir / "work" / RUN).mkdir(parents=True)
        (s.dir / "work" / RUN / "base.sha").write_text(head + "\n", encoding="utf-8")
        assert er.fire_ref(s.dir, RUN) == head
        er.apply_batch(s.dir, RUN, fix, check_published=False)
        assert s.entry()["updates"][-1]["fields"] == ["actions", "body"], s.entry()["updates"][-1]
        # a merge that moved the branch past the start measures against origin/main
        git("update-ref", "refs/remotes/origin/main", "HEAD")
        assert er.fire_ref(s.dir, RUN) == git("rev-parse", "HEAD")
    finally:
        s.close()


def test_apply_takes_the_line_of_a_correction():
    s = _git_store(_aged(VULN))
    try:
        batch = f"""=== entry {s.id}
type: correction
{{change}}--- replace
Block the port.
--- with
Block the management port.
--- section
{SEC}
"""
        _raises(lambda: er.apply_batch(s.dir, RUN, batch.replace("{change}", ""), check_published=False), "changes a task of a critical")
        er.apply_batch(s.dir, RUN, batch.replace("{change}", "change-kind: action\nchange-line: Wrong port: block the management port.\n"),
                       check_published=False)
        rec = s.entry()["updates"][-1]
        assert rec["change"]["kind"] == "action" and rec["fields"] == ["actions", "body"] and not s.entry()["updated_at"], rec
    finally:
        s.close()
    s = _git_store(_aged(VULN, 31))
    try:
        lined = batch.replace("{change}", "change-kind: action\nchange-line: Wrong port: block the management port.\n")
        for check in (True, False):
            _raises(lambda: er.apply_batch(s.dir, RUN, lined, check_only=check, check_published=False), "more than 30 days before")
        er.apply_batch(s.dir, RUN, batch.replace("{change}", ""), check_published=False)
        assert "change" not in s.entry()["updates"][-1]
        _raises(lambda: er.apply_batch(s.dir, RUN, f"=== entry {s.id}\nchange-kind: action\nchange-line: Block it.\n",
                                       check_published=False), "more than 30 days before")
    finally:
        s.close()


def test_apply_takes_a_change_line_and_judges_the_plan():
    s = _git_store(VULN)
    try:
        batch = f"""=== entry {s.id}
type: update
{{change}}--- replace
status: [no-patch]
--- with
status: [exploited]
--- section
{SEC}
"""
        _raises(lambda: er.apply_batch(s.dir, RUN, batch.replace("{change}", ""), check_only=True,
                                       check_published=False), "moves exploited and carries no change line")
        good = batch.replace("{change}", "change-kind: exploited\nchange-line: Exploited since 11 May: patch today.\n")
        er.apply_batch(s.dir, RUN, good, check_only=True, check_published=False)
        er.apply_batch(s.dir, RUN, good, check_published=False)
        rec = s.entry()["updates"][-1]
        assert rec["change"] == {"kind": "exploited", "line": "Exploited since 11 May: patch today."}, rec
        assert rec["fields"] == ["cves", "body"], rec
        er.apply_batch(s.dir, RUN, f"=== entry {s.id}\nchange-line: Exploited since 11 May. Patch now.\n",
                       check_published=False)
        assert s.entry()["updates"][-1]["change"]["line"].endswith("Patch now.")
        _raises(lambda: er.apply_batch(s.dir, RUN, f"=== entry {s.id}\nchange-kind: none\n", check_published=False),
                "carries no change line")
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

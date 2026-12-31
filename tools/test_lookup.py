#!/usr/bin/env python3
"""Offline self-test for `tools/lookup.py`.

    python3 tools/test_lookup.py

A triage agent acts on what this tool prints, so the tests pin three things:
a query finds the entries that are about it and no look-alike, the output
holds only what the entry carries, and an empty answer never reads as an
all-clear.
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lookup  # noqa: E402

BODY = """Attackers reach the gateway first ([Acme, 2026-12-01](https://acme.example/as-1)).

**Exposure:** Gateways before 4.2 ([Acme, 2026-12-01](https://acme.example/as-1)).

**Detection:** child processes of the web service.

**Defender takeaway:** patch the gateways that face the internet first.

## Update — 2026-12-10T04:00:00Z

Exploitation is confirmed.

**Defender takeaway:** look back to 2026-12-01.
"""


def entry(eid: str, **kw) -> dict:
    day, slug = eid.split("/")
    base = {"id": eid, "date": day, "slug": slug, "title": slug, "headline": "", "summary": "",
            "priority": "notable", "kind": "vulnerability", "discovered_at": f"{day}T04:00:00Z",
            "updated_at": None, "tags": [], "entities": [], "affected_products": [], "techniques": [],
            "cves": [], "updates": [], "body": "", "classification": {"reliability": "A", "credibility": 2},
            "verification": "single-source"}
    return {**base, **kw}


STORE = [
    entry("2026-12-01/acme-gateway", title="Acme SMA1000 flaw", priority="high", body=BODY,
          updated_at="2026-12-10T04:00:00Z", techniques=["T1190"], affected_products=["Acme SMA 1000"],
          updates=[{"at": "2026-12-10T04:00:00Z", "type": "update", "summary": "x"}],
          cves=[{"id": "CVE-2026-1111", "cvss": "9.8", "status": ["exploited", "cisa-kev"],
                 "affected": "before 4.2", "fixed": "4.2"},
                {"id": "CVE-2026-1112", "cvss": "7.0", "status": ["patch-available"]}]),
    entry("2026-12-05/apt42-lures", title="Lures", kind="threat", entities=["actor:old-kitten"],
          techniques=["T1566.002"], summary="Mail lures, unlike CVE-2026-1111."),
    entry("2026-11-01/apt4-tooling", title="Tooling", kind="threat", entities=["actor:apt4"],
          techniques=["T1059.001"], body="The implant hides in an acme gateway."),
]
REGISTRY = {
    "actor:apt42": {"type": "actor", "name": "APT42", "aliases": ["Charming Kitten"]},
    "actor:old-kitten": {"type": "actor", "name": "Old Kitten", "merged_into": "actor:apt42"},
    "actor:apt4": {"type": "actor", "name": "APT4", "aliases": []},
}
ATTACK = {"T1190": {"name": "Exploit Public-Facing Application"}, "T1059": {"name": "Command and Scripting Interpreter"},
          "T1059.001": {"name": "PowerShell"}, "T1566.002": {"name": "Spearphishing Link"}}


def store():
    return lookup.Store(entries=STORE, registry=REGISTRY, attack=ATTACK, legacy={"2026-11-01/apt4-tooling"})


def ids(query, kind="auto", since=""):
    return [e["id"] for e, _ in lookup.search(store(), query, kind, since)["hits"]]


def run(*argv):
    saved, ready = lookup.Store, store()
    lookup.Store = lambda: ready
    try:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = lookup.main(list(argv))
        return code, out.getvalue()
    finally:
        lookup.Store = saved


def test_cve_prefers_the_entry_that_carries_it():
    res = lookup.search(store(), "cve-2026-1111")
    assert [e["id"] for e, _ in res["hits"]] == ["2026-12-01/acme-gateway"], res
    assert "1 more only name it" in res["also"]


def test_a_longer_cve_id_is_another_cve():
    assert ids("CVE-2026-11112") == []


def test_names_split_letters_from_digits():
    for q in ("SMA1000", "sma 1000", "Acme SMA-1000"):
        assert ids(q) == ["2026-12-01/acme-gateway"], q
    assert ids("APT4") == ["2026-11-01/apt4-tooling"]


def test_alias_and_tombstone_reach_the_entry():
    for q in ("Charming Kitten", "APT42", "actor:apt42", "Old Kitten"):
        assert ids(q) == ["2026-12-05/apt42-lures"], q


def test_technique_takes_subtechniques_and_exact_names():
    assert ids("T1059") == ["2026-11-01/apt4-tooling"]
    assert ids("T1059.003") == []
    assert ids("exploit public-facing application") == ["2026-12-01/acme-gateway"]


def test_free_words_fall_back_to_the_text():
    res = lookup.search(store(), "implant hides")
    assert res["kind"] == "text" and len(res["hits"]) == 1


def test_newest_activity_first_and_since():
    both = ids("T1190 T1566.002 T1059.001")
    assert both == ["2026-12-01/acme-gateway", "2026-12-05/apt42-lures", "2026-11-01/apt4-tooling"], both
    assert ids("T1190 T1566.002 T1059.001", since="2026-12-06") == ["2026-12-01/acme-gateway"]


def test_pieces_of_one_word_stand_side_by_side():
    assert not lookup._part("SMA1000", "sma box, 1000 units")
    assert lookup._part("acme sma1000", "SMA 1000 by Acme")
    assert not lookup._part("...", "anything")


def test_the_text_answer_holds_the_triage_fields():
    code, out = run("CVE-2026-1112")
    assert code == 0
    for want in ("[HIGH] Acme SMA1000 flaw", "entries/2026-12-01/acme-gateway/", "exploited: yes (CISA KEV)",
                 "Exposure: Gateways before 4.2 (Acme, 2026-12-01).", "Detection: Child processes",
                 "Defender takeaway: Patch the gateways", "Update 2026-12-10: Look back", "T1190",
                 "fixed 4.2"):
        assert want in out, (want, out)
    assert "Triage:" not in out, "an absent Triage line is never invented"
    assert "https://" not in out
    assert out.index("CVE-2026-1112 (7.0)") < out.index("CVE-2026-1111 (9.8)"), "the asked CVE comes first"


def test_a_score_names_its_cvss_version_when_the_row_has_one():
    # 9.3 on the 4.0 scale is not 9.3 on the 3.1 scale
    e = entry("2026-12-20/x", cves=[{"id": "CVE-2026-2221", "cvss": "9.3", "cvss_version": "4.0"},
                                    {"id": "CVE-2026-2222", "cvss": "9.8", "fixed": "2"},
                                    {"id": "CVE-2026-2223", "cvss_version": "4.0", "fixed": "3"}])
    rec = lookup.record(store(), e, "")
    assert rec["cves"][0]["cvss_version"] == "4.0" and rec["cves"][1]["cvss_version"] is None, rec["cves"]
    out = lookup.render(rec)
    assert "CVE-2026-2221 (CVSS 4.0: 9.3)" in out and "CVE-2026-2222 (9.8)" in out, out
    assert "CVE-2026-2223 |" in out, "a version without a score says nothing"


def test_a_row_carries_its_structured_versions_and_an_older_row_no_key():
    ranges = [{"product": "Example Server", "introduced": "0", "fixed": "41.3"}]
    e = entry("2026-12-31/x", cves=[{"id": "CVE-2026-2231", "fixed": "41.3", "affected_ranges": ranges,
                                     "fixed_versions": ["41.3"], "ranges_complete": False},
                                    {"id": "CVE-2026-2232", "fixed": "2"}])
    new, old = lookup.record(store(), e, "")["cves"]
    assert new["affected_ranges"] == ranges and new["fixed_versions"] == ["41.3"] and new["ranges_complete"] is False
    assert not set(old) & set(lookup.cm.RANGE_ROW_KEYS), "a row without the keys says nothing, also not null"
    json.dumps(new)


def test_json_carries_the_same_fields():
    _, out = run("SMA1000", "--json")
    doc = json.loads(out)
    rec = doc["entries"][0]
    assert doc["total"] == 1 and rec["cisa_kev"] == ["CVE-2026-1111"] and rec["triage"] is None
    assert len(rec["cves"]) == 2 and rec["latest_update_takeaway"]["at"] == "2026-12-10T04:00:00Z"


def test_legacy_entries_say_so_and_fall_back_to_the_summary():
    _, out = run("APT4")
    assert "not re-verified" in out
    _, out = run("APT42")
    assert "Summary: Mail lures" in out and "exploited:" not in out


def test_limit_and_no_match():
    _, out = run("T1190", "T1566.002", "T1059.001", "--limit", "1")
    assert "3 matching entries" in out and "1 shown" in out and out.count("  entries/") == 1
    code, out = run("nothing like this")
    assert code == 0 and "not proof" in out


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

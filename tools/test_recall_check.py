#!/usr/bin/env python3
"""Offline self-test for `tools/recall_check.py`.

    python3 tools/test_recall_check.py

The check is only worth running when its two failure modes are shut: a page
that could not be read must never look like a gap in the store, and an entry
that shares one bundled component's CVE must not hide a gap. The network is
replaced by fixtures in the shapes NCSC-NL and CERT-EU served on 2026-12-25.
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lookup  # noqa: E402
import recall_check as rc  # noqa: E402
from test_lookup import entry  # noqa: E402


def csaf(title, cves, days=("2026-12-16",), kans="high", schade="high"):
    return {"document": {"title": title, "notes": [{"title": "Kans", "text": kans}, {"title": "Schade", "text": schade}],
                         "tracking": {"revision_history": [{"date": f"{d}T08:00:00Z"} for d in days]}},
            "vulnerabilities": [{"cve": c, "scores": [{"cvss_v3": {"baseScore": s}}]} for c, s in cves.items()]}


def feed_item(num, rating, title, day="16"):
    return {"id": f"NCSC-2026-{num}", "title": f"NCSC-2026-{num} [1.00] [{rating}] Kwetsbaarheid verholpen in {title}",
            "link": "x", "published": f"Wed, {day} Dec 2026 10:00:00 +0000", "summary": ""}


CSAF = {
    "NCSC-2026-0001": csaf("Kwetsbaarheden verholpen in Acme Gateway en Acme VPN", {"CVE-2026-1001": 9.8, "CVE-2026-1002": 5.0}),
    "NCSC-2026-0003": csaf("Kwetsbaarheid verholpen in Widget Server", {"CVE-2026-3001": 9.1}),
    # below the feed's reach, so only its CSAF gives the class
    "NCSC-2026-0004": csaf("Kwetsbaarheid verholpen in Old Box", {"CVE-2026-4001": 9.0}, days=("2026-12-01", "2026-12-12")),
    "NCSC-2026-0005": csaf("Kwetsbaarheid verholpen in Minor Tool", {"CVE-2026-5001": 9.0}, days=("2026-12-12",), kans="medium"),
}
CHANGES = "".join(f'"2026/ncsc-2026-{n}.json","{d}T10:00:00+00:00"\n' for n, d in (
    ("0001", "2026-12-16"), ("0002", "2026-12-16"), ("0003", "2026-12-16"), ("0004", "2026-12-12"),
    ("0005", "2026-12-12"), ("0006", "2026-10-01")))
NL_FEED = [feed_item("0001", "H/H", "Acme Gateway"), feed_item("0002", "M/H", "Other"),
           feed_item("0003", "H/H", "Widget Server")]
EU_FEED = [{"title": "2026-029: Critical Vulnerability in Keycloak", "link": "https://eu.example/2026-029/",
            "published": "Mon, 21 Dec 2026 16:48:57 CET", "summary": "An advisory."},
           {"title": "2026-020: Critical Vulnerabilities in Citrix NetScaler Products", "link": "https://eu.example/2026-020/",
            "published": "Tue, 15 Dec 2026 18:20:53 CET", "summary": "Affects NetScaler."}]
EU_PAGES = {"https://eu.example/2026-029/json": "**CVE-2026-9001**, CVSS 9.6",
            "https://eu.example/2026-020/json": "Twelve flaws, ids not listed."}


def fail(*_a, **_k):
    raise RuntimeError("HTTP 503")


@contextlib.contextmanager
def net(**broken):
    """fetch_source answers from the fixtures, a name in `broken` raises."""
    fakes = {"ncsc_nl_recent": lambda n: {"items": NL_FEED}, "fetch_text": lambda url: CHANGES,
             "ncsc_nl_csaf": lambda aid: CSAF[aid], "cert_eu_recent": lambda n: {"items": EU_FEED},
             "fetch_json": lambda url: {"content_markdown": EU_PAGES[url]}}
    fakes.update({k: fail for k in broken})
    saved = {k: getattr(rc.fs, k) for k in fakes}
    for k, v in fakes.items():
        setattr(rc.fs, k, v)
    try:
        yield
    finally:
        for k, v in saved.items():
            setattr(rc.fs, k, v)


def cve(cid):
    return {"id": cid, "status": ["patch-available"]}


ACME = entry("2026-12-16/acme-gateway", title="Acme Gateway flaw", priority="notable", cves=[cve("CVE-2026-1001")])
CLOAK = entry("2026-12-19/keycloak", title="Keycloak flaw", priority="high", cves=[cve("CVE-2026-9001")])
SCALER = entry("2026-12-12/netscaler", title="Citrix NetScaler flaws", priority="high")


def check(entries, since="2026-12-11", until="2026-12-25", drops=(), **broken):
    store = lookup.Store(entries=list(entries), registry={}, attack={"T1": {}}, legacy=set())
    with net(**broken):
        return rc.check(since, until, store, list(drops))


def rows(doc):
    return {r["id"]: r for r in doc["advisories"]}


def test_the_range_and_the_class_select_the_advisories():
    got = rows(check([]))
    assert set(got) == {"NCSC-2026-0001", "NCSC-2026-0003", "NCSC-2026-0004",
                        "CERT-EU 2026-029", "CERT-EU 2026-020"}, sorted(got)
    assert got["NCSC-2026-0004"]["date"] == "2026-12-12"
    assert "NCSC-2026-0004" not in rows(check([], since="2026-12-13"))
    assert "NCSC-2026-0001" not in rows(check([], until="2026-12-15"))


def test_covered_by_cve_with_its_priority():
    r = rows(check([ACME, CLOAK, SCALER]))
    assert r["CERT-EU 2026-029"]["state"] == "COVERED" and not r["CERT-EU 2026-029"]["why"]
    low = r["NCSC-2026-0001"]
    assert low["state"] == "COVERED" and low["cves_carried"] == 1 and low["why"] == ["rated notable here"], low


def test_no_cve_in_the_advisory_falls_back_to_the_product_name():
    assert rows(check([SCALER]))["CERT-EU 2026-020"]["state"] == "BY NAME"
    old = entry("2026-10-01/netscaler", title="Citrix NetScaler flaws")
    assert rows(check([old]))["CERT-EU 2026-020"]["state"] == "ABSENT"


def test_same_product_with_other_cves_is_absent():
    other = entry("2026-12-14/widget", title="Widget Server flaw", priority="high", cves=[cve("CVE-2026-3999")])
    r = rows(check([other]))["NCSC-2026-0003"]
    assert r["state"] == "ABSENT" and "recent entries on the product: 2026-12-14/widget" in r["why"], r


def test_a_drop_line_explains_an_absence():
    r = rows(check([], drops=[("2026-12-17T0355Z-intel", "Widget Server CVE-2026-3001: lab product")]))
    assert any(w.startswith("dropped by 2026-12-17T0355Z-intel") for w in r["NCSC-2026-0003"]["why"])


def test_a_covered_advisory_names_its_missing_worst_cve():
    part = entry("2026-12-16/acme", title="Acme Gateway flaw", priority="high", cves=[cve("CVE-2026-1002")])
    why = rows(check([part]))["NCSC-2026-0001"]["why"]
    assert why == ["its worst CVE, CVE-2026-1001 (9.8), is in no entry"], why


def test_an_entry_on_the_product_beats_a_shared_component():
    shared = entry("2026-12-17/library", title="Some library", priority="critical", cves=[cve("CVE-2026-1002")])
    assert rows(check([shared, ACME]))["NCSC-2026-0001"]["entry"]["id"] == ACME["id"]


def test_a_page_that_fails_gives_no_verdict():
    doc = check([], ncsc_nl_csaf=True, fetch_json=True)
    r = rows(doc)
    assert r["NCSC-2026-0003"]["state"] == "UNREAD" and r["CERT-EU 2026-029"]["state"] == "UNREAD"
    assert "NCSC-2026-0004" not in r and any("0004 not read" in e for e in doc["sources"]["ncsc-nl"]["errors"])
    assert not doc["look_at"], "an unread advisory is never a gap"
    assert "No verdict, not read: NCSC-2026-0001" in rc.render(doc)


def test_a_source_that_fails_gives_no_verdict():
    doc = check([], ncsc_nl_recent=True, fetch_text=True, cert_eu_recent=True)
    assert not doc["advisories"] and not any(s["listed"] for s in doc["sources"].values())
    text = rc.render(doc)
    assert text.count("NOT READ, no verdict") == 2 and "unknown, no source was read" in text


def test_the_feed_alone_states_how_far_it_reaches():
    doc = check([], fetch_text=True)
    assert set(rows(doc)) >= {"NCSC-2026-0001", "NCSC-2026-0003"}
    assert any("reaches back to 2026-12-16 only" in n for n in doc["sources"]["ncsc-nl"]["notes"])


def test_the_change_list_alone_finds_every_advisory():
    assert "NCSC-2026-0001" in rows(check([], ncsc_nl_recent=True))


def test_product_names_from_titles():
    for title, want in (
            ("Kwetsbaarheden verholpen in Microsoft Internet Information Services (IIS)", ["Microsoft Internet Information Services"]),
            ("Kwetsbaarheden verholpen in NGINX door F5 Networks", ["NGINX", "F5"]),
            ("Kwetsbaarheden verholpen in VMware-producten", ["VMware"]),
            ("Critical Vulnerabilities in Microsoft IIS, .NET Framework and HTTP.sys", ["Microsoft IIS", ".NET Framework", "HTTP.sys"])):
        assert rc.products_of(title) == want, rc.products_of(title)


def test_exit_code_and_json():
    doc = check([ACME], cert_eu_recent=True)
    saved, rc.check = rc.check, lambda since, until: doc
    try:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = rc.main(["--since", "2026-12-11", "--until", "2026-12-25", "--json"])
        assert code == 2 and json.loads(out.getvalue())["sources"]["cert-eu"]["listed"] is False
    finally:
        rc.check = saved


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

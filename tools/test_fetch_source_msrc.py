#!/usr/bin/env python3
"""Offline self-test for the Microsoft Security Update Guide recipes (v4.115):
`msrc triage`, the ranked probe feed and the paged reader.

    python3 tools/test_fetch_source_msrc.py

No network: `_msrc_fetch_strict_json` is replaced by a stub serving canned pages.
"""
from __future__ import annotations

import importlib.util
import sys
import urllib.parse
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fetch_source_under_test", _HERE / "fetch_source.py")
fs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fs)

PRE = "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"
LOCAL = "CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H"


def row(cve, title, score, vec=LOCAL, exploited="No", disclosed="No", assess="Exploitation Less Likely",
        action=True, released="2026-12-08T08:00:00-08:00", revised=None, severity="Important",
        tag="Windows Kernel", impact="Elevation of Privilege", revs=None):
    return {"cveNumber": cve, "cveTitle": title, "baseScore": score, "vectorString": vec, "exploited": exploited,
            "publiclyDisclosed": disclosed, "latestSoftwareRelease": assess, "customerActionRequired": action,
            "releaseDate": released, "latestRevisionDate": revised or released, "severity": severity,
            "tag": tag, "impact": impact,
            "revisions": revs if revs is not None else [{"description": "<p>Information published.</p>"}]}


ROWS = [
    row("CVE-2026-9", "Windows Kernel Elevation of Privilege Vulnerability", "7.8"),
    row("CVE-2026-5", "Windows Print Spooler Elevation of Privilege Vulnerability", "7.8",
        assess="Exploitation More Likely", tag="Windows Print Spooler Components"),
    row("CVE-2026-4", "Windows DNS Remote Code Execution Vulnerability", "9.8", vec=PRE, tag="Windows DNS",
        impact="Remote Code Execution"),
    row("CVE-2026-3", "Azure Event Grid Elevation of Privilege Vulnerability", "10.0", vec=PRE, action=False,
        severity="Critical", tag="Azure Event Grid", released="2026-12-03T08:00:00-08:00"),
    row("CVE-2026-2", "Windows SmartScreen Security Feature Bypass Vulnerability", "5.4", disclosed="Yes",
        tag="Windows SmartScreen", impact="Security Feature Bypass"),
    row("CVE-2026-1", "Windows CLFS Driver Elevation of Privilege Vulnerability", "7.8",
        assess="Exploitation Detected", tag="Windows Common Log File System Driver"),
]


def test_rank_orders_the_bar_first():
    by = {x["cveNumber"]: fs.msrc_rank(x) for x in ROWS}
    assert by == {"CVE-2026-1": 0, "CVE-2026-2": 1, "CVE-2026-4": 2, "CVE-2026-5": 3,
                  "CVE-2026-3": 4, "CVE-2026-9": 4}, by
    # the exploited flag alone is rank 0, and a 9.0+ row needing a login is not at the bar
    assert fs.msrc_rank(row("CVE-2026-7", "x", "7.0", exploited="Yes")) == 0
    assert fs.msrc_rank(row("CVE-2026-8", "x", "9.9", vec=PRE.replace("PR:N", "PR:L"))) == 4


def test_an_adv_advisory_page_is_a_record_page_too():
    # the 2026-12-25 fire opened the recipe for Microsoft's ADV advisories
    for path, rid in (("vulnerability/ADV260004", "ADV260004"), ("en-us/vulnerability/ADV260004/", "ADV260004"),
                      ("vulnerability/CVE-2026-126983", "CVE-2026-126983")):
        m = fs.MSRC_PAGE_RE.match("https://msrc.microsoft.com/update-guide/" + path)
        assert m and m.group(1) == rid and fs._MSRC_CVE_RE.match(rid), path
    for bad in ("vulnerability/ADV26", "vulnerability/ADV2600041", "acknowledgement/ADV260004"):
        assert not fs.MSRC_PAGE_RE.match("https://msrc.microsoft.com/update-guide/" + bad), bad


def test_feed_ranks_flags_and_limits():
    feed = fs.msrc_feed(ROWS, limit=4)
    titles = [i["title"] for i in feed["items"]]
    assert [t.split()[0] for t in titles] == ["CVE-2026-1", "CVE-2026-2", "CVE-2026-4", "CVE-2026-5"], titles
    assert titles[0].endswith("[exploited] (CVSS 7.8)"), titles
    assert "[publicly disclosed]" in titles[1] and "[pre-auth network]" in titles[2], titles
    assert "[exploitation more likely]" in titles[3], titles
    assert len(fs.msrc_feed(ROWS)["items"]) == len(ROWS)
    assert "complete_since" not in feed
    assert fs.msrc_feed(ROWS, complete_since="2026-12-01T04:00:00Z")["complete_since"] == "2026-12-01T04:00:00Z"


def test_feed_publication_on_a_later_utc_day_is_not_a_revision():
    late = row("CVE-2026-6", "Windows Hyper-V Remote Code Execution Vulnerability", "8.1",
               released="2026-12-08T23:00:00-08:00", revised="2026-12-09T07:00:00Z")
    title = fs.msrc_feed([late])["items"][0]["title"]
    assert "revised" not in title, title
    late["revisions"].append({"description": "<p>Added Windows Server 2025.</p>"})
    assert fs.msrc_feed([late])["items"][0]["title"].endswith("(revised: Added Windows Server 2025.)")


def test_triage_prints_counts_bar_likely_and_cloud():
    out = fs.msrc_triage("2026-Dec", rows=ROWS)
    lines = out.splitlines()
    assert lines[0].startswith("# MSRC 2026-Dec: 6 Microsoft CVEs (Important 5, Critical 1), 5 released 2026-12-08,"
                               " 1 on 2026-12-03."), lines[0]
    assert lines[1] == ("# Exploited 1 · publicly disclosed 1 · pre-auth network at CVSS 9.0+ 2 (1 of them cloud"
                        " rows with no customer action) · Exploitation More Likely 1."), lines[1]
    i = lines.index("## At the bar: exploited, publicly disclosed, or pre-auth network at CVSS 9.0+ needing the"
                    " customer's action (3)")
    assert [ln.split(" · ")[0] for ln in lines[i + 1:i + 4]] == ["CVE-2026-1", "CVE-2026-2", "CVE-2026-4"]
    assert lines[i + 1].endswith("· exploited · Exploitation Detected"), lines[i + 1]
    assert "CVSS 9.8 AV:N AC:L PR:N UI:N · pre-auth network" in lines[i + 3], lines[i + 3]
    j = lines.index("## Exploitation More Likely, below the bar (1)")
    assert lines[j + 1] == "CVE-2026-5 · Windows Print Spooler Components · Elevation of Privilege · CVSS 7.8"
    k = lines.index("## Cloud rows Microsoft fixed with no customer action (1)")
    assert lines[k + 1] == "CVE-2026-3 (Azure Event Grid, CVSS 10.0)"
    assert "—" not in out and ";" not in out


def test_triage_since_and_refusals():
    out = fs.msrc_triage("2026-Dec", since="2026-12-05", rows=ROWS)
    assert out.startswith("# MSRC 2026-Dec: 5 Microsoft CVEs released or revised since 2026-12-05"), out
    assert "Cloud rows" not in out
    none = fs.msrc_triage("2026-Dec", since="2026-12-20", rows=ROWS)
    assert none.startswith("# MSRC 2026-Dec: no Microsoft CVE released or revised since 2026-12-20"), none
    for bad in (("2026-12", None), ("2026-Dec", "12/08/2026")):
        try:
            fs.msrc_triage(bad[0], since=bad[1], rows=ROWS)
        except ValueError:
            continue
        raise AssertionError(f"accepted {bad}")


def test_rows_page_until_a_short_page_and_drop_repeats():
    calls = []

    def stub(url):
        q = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)
        skip = int(q["$skip"][0])
        calls.append((skip, q["$filter"][0]))
        n = {0: 500, 500: 500, 1000: 114}[skip]
        ids = list(range(skip, skip + n)) + ([0] if skip == 1000 else [])   # one repeat across pages
        return {"value": [{"cveNumber": f"CVE-2026-{i}"} for i in ids]}

    real = fs._msrc_fetch_strict_json
    fs._msrc_fetch_strict_json = stub
    try:
        rows = fs._msrc_rows("releaseNumber eq '2026-Nov' and " + fs.MSRC_OWN)
    finally:
        fs._msrc_fetch_strict_json = real
    assert [c[0] for c in calls] == [0, 500, 1000], calls
    assert "$orderby" not in str(calls)
    assert len(rows) == 1114 and len({r["cveNumber"] for r in rows}) == 1114


def main() -> int:
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for t in tests:
        try:
            t()
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"FAIL {t.__name__}: {exc!r}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Offline self-test for the Oracle advisory recipe (v4.117): `oracle triage`
over a Critical Patch Update or Critical Security Patch Update page.

    python3 tools/test_fetch_source_oracle.py

No network: the triage runs on a synthetic `extract` read shaped like
oracle.com's risk matrices (a Database matrix without a Product column, a
Fusion Middleware matrix with one, a metadata head that quotes the page).
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fetch_source_under_test", _HERE / "fetch_source.py")
fs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fs)

SUB = ("|  |  |  |  |  | Base Score | Attack Vector | Attack Complex | Privs Req'd | User Interact | Scope |"
       " Confid- entiality | Inte- grity | Avail- ability |  |  |")
RISK = "CVSS VERSION 3.1 RISK (see [Risk Matrix Definitions](https://www.oracle.com/x.html)) |  |  |  |  |  |  |  |  |"

PAGE = f"""---
title: Oracle Critical Security Patch Update Advisory - December 2026
url: https://www.oracle.com/security-alerts/cspudec2026.html
dates_in_text:
  - "2026-12-01: …ease note that Oracle released Security Alerts on December 1, 2026 for"
---
This Critical Security Patch Update contains 5 new security patches across the product families listed below.

**Please note that Oracle released Security Alerts on December 1, 2026 for [CVE-2026-1](https://www.oracle.com/security-alerts/alert-cve-2026-1.html). Customers are strongly advised to apply them.**

| Date | Note |
|---|---|
| 2026-December-20 | Rev 2. Updated CVSS for CVE-2026-4 |
| 2026-December-15 | Rev 1. Initial Release |

This Critical Security Patch Update contains 2 new security patches for Oracle Database Products.  1 of these vulnerabilities may be remotely exploitable without authentication.

| CVE ID | Component | Package and/or Privilege Required | Protocol | Remote Exploit without Auth.? | {RISK} Supported Versions Affected | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
{SUB}
| CVE-2026-2 | Oracle Text | Create Session | Oracle Net | No | 9.9 | Network | Low | Low | None | Changed | High | High | High | 19.3-19.33 |  |
| CVE-2026-3 | RDBMS (OpenSSL) | None | TLS | Yes | 7.5 | Network | Low | None | None | Un- changed | None | None | High | 23.4.0-23.26.4 |  |

This Critical Security Patch Update contains 3 new security patches for Oracle Fusion Middleware.  All of these vulnerabilities may be remotely exploitable without authentication.

| CVE ID | Product | Component | Protocol | Remote Exploit without Auth.? | {RISK} Supported Versions Affected | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
{SUB}
| CVE-2026-4 | Oracle WebLogic Server | Core | T3 | Yes | 9.8 | Network | Low | None | None | Un- changed | High | High | High | 12.2.1.4.0, 14.1.1.0.0 |  |
| CVE-2026-5 | Oracle Access Manager | Authentication Engine | HTTP | Yes | 10.0 | Network | Low | None | None | Changed | High | High | High | 12.2.1.4.0 |  |
| CVE-2026-4 | Oracle Coherence | Core | T3 | Yes | 9.8 | Network | Low | None | None | Un- changed | High | High | High | 14.1.1.0.0 |  |
"""


def test_triage_counts_the_bar_and_the_rest():
    out = fs.oracle_triage(PAGE, "https://www.oracle.com/security-alerts/cspudec2026.html")
    lines = out.splitlines()
    assert lines[0] == ("# Oracle Critical Security Patch Update Advisory - December 2026: 5 patches stated,"
                        " 5 risk-matrix rows (4 CVEs) in 2 matrices, 4 rows remotely exploitable without"
                        " authentication, 3 of them at CVSS 9.0+, 1 rows at 9.0+ that need a login."), lines[0]
    assert lines[1] == "# Latest revision 2026-December-20: Rev 2. Updated CVSS for CVE-2026-4", lines[1]
    assert lines[2].startswith("# Please note that Oracle released Security Alerts on December 1, 2026 for CVE-2026-1."), lines[2]
    i = lines.index("## At the bar: remotely exploitable without authentication at CVSS 9.0+ (2 CVEs, 3 rows)")
    assert lines[i + 1] == ("CVE-2026-5 · CVSS 10 AV:N AC:L PR:N UI:N · HTTP · Oracle Fusion Middleware ·"
                            " Oracle Access Manager (Authentication Engine) · versions 12.2.1.4.0"), lines[i + 1]
    # one line per CVE, every product it hits joined
    assert "Oracle Coherence (Core), Oracle WebLogic Server (Core)" in lines[i + 2], lines[i + 2]
    j = lines.index("## CVSS 9.0+ that needs a login (1 CVEs)")
    assert lines[j + 1] == "CVE-2026-2 · CVSS 9.9 AV:N AC:L PR:L UI:N · Oracle Database Products (Oracle Text)"
    assert lines[-1] == "Oracle Database Products 1", lines[-1]
    assert "—" not in out and ";" not in out


def test_a_page_without_matrices_says_so():
    out = fs.oracle_triage("---\ntitle: Oracle Security Alerts\n---\nNo tables here.\n")
    assert out == "# Oracle Security Alerts: no risk-matrix rows parsed from the page, read it with `extract`\n", out


def test_release_tags_map_to_the_cpu_or_the_cspu():
    assert fs.oracle_advisory_url("2026-Dec") == "https://www.oracle.com/security-alerts/cspudec2026.html"
    assert fs.oracle_advisory_url("2027-Jan") == "https://www.oracle.com/security-alerts/cpujan2027.html"
    url = "https://www.oracle.com/security-alerts/alert-cve-2026-1.html"
    assert fs.oracle_advisory_url(url) == url
    for bad in ("2026-12", "December 2026", "https://example.com/cpujan2027.html"):
        try:
            fs.oracle_advisory_url(bad)
        except ValueError:
            continue
        raise AssertionError(f"accepted {bad!r}")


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

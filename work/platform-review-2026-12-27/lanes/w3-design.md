# Lane w3-design

**Files changed:** `contracts.md` (new) and this file. No code, state, config or prompt.

**Skills used:** `engineering:system-design` (before the design), `engineering:architecture` (§ 9), `engineering:testing-strategy` (§ 11).

**Measured**

- Entry rule, one entry a finding: 2.90 a day (2026-11-27 to 12-27, the list was tuned on it), 3.00 a day (2026-10-28 to 11-26, checked without a change). No entry holds 1.43 and 1.50 of them.
- Lead rule: as worded 71 and 66 leads a day. With a public exploit only at a known product 22 and 22.
- Rows: 679 a day, 327 bytes each, about 87 MB a year. One fire rewrites 2.1 MB on average, 5.2 MB at most.

**Endpoints:** all six sources answered from this sandbox. Not reachable: none. Local `python3` needs `SSL_CERT_FILE=/etc/ssl/cert.pem`, or every `urllib` read fails on the certificate.

**Beyond the brief's one request for each source:** the replay read two windows of 30 days: the public CVE list by git (about 285 MB in all), KEV, about 18 requests to EUVD, 13 to GitHub, 5 to Microsoft. Generic client name, nothing about the operator sent. All of it lay in `$TMPDIR` and is deleted.

**Not done, not known**

- The replay ran on scratch scripts, not on the built code. The commander runs `vuln.py replay` before the rule goes live (§ 10).
- The page's part sizes are estimates from the row size. Nothing was built.
- The cost of an update on a held entry is not measured apart.
- No test suite ran, because no code changed.
- GitHub was read from this Mac, not from the cloud container or the workflow. A comment in `tools/fetch_source.py` says a proxy blocked `api.github.com` in July 2026. The probe of `github-advisory` worked in the December fires.

**Confidence:** high on the volumes and file sizes, medium on the entry count (grouping by agents, store read as it is today), medium on the site's part sizes.

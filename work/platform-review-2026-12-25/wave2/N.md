# Set N: `tools/lookup.py` and `tools/recall_check.py`

Both tools only read. Neither writes a file, neither needs a run id.

## Design

### `tools/lookup.py`

- **One positional query, the tool decides how to read it.** A CVE id, technique ids, a name, else free words. `--as` forces one reading. Rejected: one flag per kind (`--cve`, `--product`, idea 7), because the caller would have to know whether "Akira" is an entity or a word.
- **Names match in the entry's own labels**: registry name, aliases and key (tombstones included), affected products, title. Letters and digits are split, so `SMA1000`, `SMA 1000` and `sma-1000` are one name and `APT4` never matches `APT42`. Each hit says `exact` or `part` and what matched, because a short name can mean several things ("Falcon" is an alias of UNC6671 and a CrowdStrike product).
- **Text mentions are counted, not mixed in.** An entry that only names a CVE or a word in its text shows as "4 more only carry the words in their text (--as text)". It is printed only when nothing better matched.
- **The site's own functions give the guidance lines and the exploited flag** (`build.entry_insights`, `build._entry_exploited`), so shell and site cannot disagree. Rejected: a second parser of the labelled lines.
- **Newest activity first**, the order of the live brief. An absent Triage line stays absent. Links are cut to their labels, and the permalink leads to the sources.
- **An empty answer says that it is no all-clear.**
- One thing comes from outside the entry files: the mark "Legacy entry, not re-verified", read from `state/legacy_review.json`. The site shows the same mark.

### `tools/recall_check.py`

- **Two independent labels.** NCSC-NL `[H/H]` (likelihood and impact both high) and every CERT-EU advisory.
- **NCSC-NL is read through its CSAF change list**, not only the feed. The feed holds 25 items (8 to 9 days). The change list reaches back to 2024, so a late or longer audit window has no blind tail. The class of an advisory older than the feed comes from its CSAF notes (`Kans`, `Schade`). CERT-EU has a feed of 10 items (today back to 11-12), and the tool states that limit when the range starts earlier.
- **Covered means a CVE in `cves[]`.** A recent entry on the same product with other CVEs does not count: the advisory stays ABSENT and the entry is named as a hint. The product name decides only when the advisory gives no CVE.
- **An entry about the product beats an entry that shares one bundled component's CVE.** Otherwise a critical Brotli entry would hide the IBM advisory that also lists that flaw.
- **Covered is not enough.** The closing list also holds covered advisories whose entry is below `high`, and those whose worst CVE (9.0 or more) no entry carries. The second case needs CVSS data, which only NCSC-NL gives.
- **A failed read is never a gap.** A failed source prints NOT READ and gives exit 2. A failed advisory prints UNREAD and stays off the list.
- An absent advisory shows the drop line of an earlier fire when there is one, so a decided drop does not look like a miss.

## What shipped

| File | Content |
|---|---|
| `tools/lookup.py` | `Store` (matching), `search`, `record`, `render`. Flags `--as {auto,cve,technique,name,text}`, `--since`, `--limit N` (default 5, 0 is all), `--json` |
| `tools/test_lookup.py` | 12 offline tests |
| `tools/recall_check.py` | `ncsc_nl`, `cert_eu`, `judge`, `check`, `render`. Flags `--since` (required), `--until`, `--json` |
| `tools/test_recall_check.py` | 13 offline tests on fixtures |

All 25 tests pass. The gate finds both suites by itself (`tools/test_*.py`). `test_prompt_commands.py` passes 6 of 6.

### Lookup, measured (characters divided by 4)

| Query | Entries shown of matching | Text | `--json` |
|---|---|---|---|
| CVE-2026-125351 | 1 of 1 | 300 | 690 |
| CVE-2026-131524 | 1 of 1 | 660 | 1,220 |
| Mustang Panda | 2 of 2 | 940 | 1,220 |
| Akira | 5 of 14 | 2,000 | 2,650 |
| Cisco ASA | 4 of 4 | 2,700 | 3,950 |
| T1190 | 5 of 525 | 2,300 | 4,110 |

- Per entry over the whole store: median 380 tokens, 90th percentile 670. Entries active since 11-25: median 530, 90th percentile 740.
- `data/briefbook.json` is 5.2 MB, about 1.3 million tokens by the same measure, and holds only the last 35 days. A CVE lookup is over 1,900 times smaller and covers the whole store.
- A call takes 1.5 to 2 seconds, nearly all of it for parsing 1,307 entries.

### Recall check, 2026-12-11 to 2026-12-25 (19 s)

9 of 9 advisories covered by CVE: 7 `[H/H]` of NCSC-NL, 2 of CERT-EU. No source error. 4 critical, 4 high and 1 notable here.

| Advisory | Product | CVEs carried | Entry | Priority |
|---|---|---|---|---|
| NCSC-2026-0597 | IBM Verify Identity Access | 5 of 27 | `2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated` | notable |
| NCSC-2026-0594 | Mitel MiCollab | 15 of 15 | `2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities` | high |
| NCSC-2026-0591 | SonicWall SMA 1000 | 1 of 1 | `2026-12-18/cve-2026-152654-sonicwall-sma-1000-management-api` | high |
| NCSC-2026-0585 | Cisco ASA and FTD | 5 of 5 | `2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap` | critical |
| NCSC-2026-0550 | Microsoft .NET and HTTP.sys | 2 of 2 | `2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net` | critical |
| NCSC-2026-0587 | Barracuda Email Security Gateway | 1 of 1 | `2026-12-17/cve-2026-151754-barracuda-email-security-gateway` | critical |
| NCSC-2026-0570 | Oracle Database Server | 1 of 3 | `2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves` | high |
| CERT-EU 2026-029 | Keycloak | 1 of 1 | `2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering` | high |
| CERT-EU 2026-028 | Cisco ASA and FTD | 1 of 1 | `2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap` | critical |

Rated high there, absent or lower here:

1. **IBM Verify Identity Access is `notable` here.** NCSC-NL expects attempts to exploit it because of its central role in authentication, and the flaws need no login. The audit should weigh the priority.
2. **CVE-2026-127506 (Oracle Text, 9.9, needs a low-privileged account) is only in the text of the Oracle entry**, not in its `cves[]`. Readers see it, but a machine lookup by `cves[]` does not. A small improvement record would fix it.

NCSC-2026-0570 is one more than lane I found, because the feed no longer reached it.

A longer run from 11-12 covers 25 of 25 (15 NCSC-NL, 10 CERT-EU, 78 s). It adds one lead that looks like an error on their side: NCSC-2026-0561 on IIS lists CVE-2026-139933, which its own text describes as a Microsoft Teams SDK flaw. The full outputs are in `scratch/N2/`.

**Reading the result.** 25 of 25 says that the store follows these two authorities. It does not measure misses in incidents, actors or research, and the fires read both sources themselves, so this is a check for skipped items more than a blind test.

## Requests

### P

1. `prompts/quality-audit.md`, Phase 3 item 11, beside `kev_window_diff.py`: "Run `python3 tools/recall_check.py --since <window start>`: every row of its closing list gets a disposition in the report (new entry, changed priority, or why it stays), and a source it could not read gives no verdict."
2. `docs/operating.md`, a short section "Looking something up", before "Updating the MITRE ATT&CK pin": "`python3 tools/lookup.py <CVE, product, actor, technique or words>` prints the matching entries' exposure, detection, triage and takeaway lines, newest first (`--limit N`, `--since YYYY-MM-DD`, `--json`). No match is no all-clear."
3. `docs/architecture.md`, the tools map: one line for each tool.

### Integration

`CLAUDE.md` § Key commands: one row for `lookup.py`. The recall check belongs to the audit prompt only.

### K and S

None. `lookup.py` uses `build.entry_insights`, `build._entry_exploited`, `build.entry_url_path` and `build.load_legacy_pending`. If S renames one, `tools/test_lookup.py` fails.

## Open points

- **The two leads above.** I edited no entry. Recommendation: the next audit takes both.
- **Technique queries are broad.** T1190 matches 525 entries. Recommendation: leave it, since `--since` and the newest-first order answer the usual question.
- **Speed.** 1.5 to 2 seconds a call is fine for a person or one alert. A batch over many alerts should import `lookup.Store` once.
- **More yardsticks** (BSI, CERT-FR). Recommendation: wait for four weekly runs, then add one only if this check found something.

**Verdict: ship.** The fix round holds. Nothing found breaks a fire or publishes something wrong. The five new findings are low or nits, none has to go in before the push.

# Findings of `cold.md`

1. **CVE record page: fixed.** One function decides (`tools/fetch_source.py:3842`), the site's helper agrees. Details below.
2. **C2 switch: fixed.** `assert saved is True` in `tools/test_check_run.py` stands before the test sets the switch.
3. **Estate wording: fixed, with a small cost** (new finding 1). Both missed lines are questioned now.
4. **Site count: fixed.** "Sources" row, fold, `source_count`, verification fallback, CVE and entity pages, ticket, STIX and MISP leave the page out or mark it.
5. **Tag on the phone: fixed.** The line opens with "New critical finding: " or "Raised to critical: ".
6. **Retry of `live` with an `owed` row: fixed.** The test asserts that the texts come again and that the row keeps its time.
7. **Second pipeline message: fixed, with a rare gap** (new finding 3).
8. **Internal correction without a message: not fixed**, left on purpose (`ledger.md`, record 0060).
9. **`TEXT_FORMAT_AT`: not changed**, still 2026-12-26T16:30Z. Right only if the merge comes before the 03:55Z fire of 12-27, as the ledger says.
10. **Revision watch: closed.** `watched()` never reads the page, a test holds it. The second half (`affected` and `fixed` as joined text in `cves.json`) was not touched.

# Finding 1, tried to break

71 hand-made addresses (NVD and MITRE ones among them) through `check_blocked_sources`, `check_single_source_flags` and both helpers, plus 86,016 built spellings through both helpers.

- **The two helpers never disagree** (0 of 86,016), and neither raises on a broken address, None, a number or a list.
- **Refused and not counted:** mixed case in the host, trailing slash, `?ID=`, a second `id` in either order, `/#/CVERecord`, `?#/CVERecord`, percent-encoded query, `%3F` in the path, user info, any port, dot segments, trailing or leading whitespace, a newline inside, `CVERecord/CVE-…`.
- **Accepted as a countable source by both helpers** (gate gives no FAIL):
  - `https://www.cve.org\CVERecord?id=…` and `/\CVERecord` (a browser reads the backslash as a slash), `/%20CVERecord`, `/%2543VERecord` (double encoding), `/#!/CVERecord`, `/#CVERecord`, `/index.html#/CVERecord`, full-width letters in the host or path. I did not test whether they open the record.
  - The page behind another host: `example.org/r?u=…`, `google.com/url?q=…`, `web.archive.org/web/…`, `r.jina.ai/…`, `www-cve-org.translate.goog`.
  - The same record as a file: `github.com/CVEProject/cvelistV5/…/CVE-….json` and its `raw.githubusercontent.com` form (new finding 2).
- No entry in the store cites cve.org or cvelistV5. The odd spellings are not worth code.

# The six December lines (cold finding 3)

Replay of 1,073 record lines since 10-01, old check against new: 18 to 22 questioned, none lost. This agrees with F1.

| Line | Judgement |
|---|---|
| 12-02 Movable Type CVE-2026-125615 | right question, published later |
| 12-02 EDocman CVE-2026-133349 | fair: the line has a second reason (one researcher's logs, vendor silent). One re-reading |
| 12-05 OpenEMR | right question |
| 12-10 WhatsApp CVE-2026-23871 | fair but likely the same drop again: the real reason is the small impact (IP address of a device) |
| 12-18 ServiceNow CVE-2026-138442 | right question, published 60 hours late |
| 12-23 Movable Type CVE-2026-144980 | right question, published later |

None is false, and none costs a re-judgement every day: six lines in five of 34 runs, no flaw twice. A repeat over days did happen in November (Plex2Shell in four records from 11-07 to 11-09), from wordings the check knew before the fix.

# Notification text

The tool, its `--help` and `cti-run.md:926-932` agree, the quoted command too (`notified --sent <entry-id>`, `--withheld` or `--failed <entry-id> "<reason>"`). `quality-audit.md:233` points to that phase. Run on a fixture: `owed` rows, texts, outcome, "nothing left to notify" all as described. One line can mislead, see new finding 4.

# New findings

1. **Low: the question offers fewer ways out than record 0054.** `tools/check_run.py:7294` and `prompts/check-run-fixes.md:55` say "name the precondition that stops it, or publish". Record 0054 rule 1 also allows "another reason that holds alone". WhatsApp has no precondition, only a small impact, so a fire that follows the text publishes a marginal item. Fix: add "or another reason that holds alone" in both places. Related: "no Swiss nexus" about a victim is questioned (constructed: "Ministry breach through CVE-… — exploited, no Swiss nexus"), while the test holds that "out of nexus" is not. On record: one lumped line of 10-07. It is a WARN, leave it.
2. **Low: the CVE record as a GitHub file counts as a source.** `BLOCKED_SOURCE_PATTERNS` (`tools/check_run.py:190`) has no row for `CVEProject/cvelistV5`. Older than this release, but C1 rests on it, and an agent may well write this address. Fix: two rows, `github.com` and `raw.githubusercontent.com`, path `(?i)^/CVEProject/cvelistV5/`.
3. **Nit: a pipeline message can lose its row.** `tools/publish_run.py:777-783`: after a failed push the same words count as the repeated call. `notified --sent pipeline` has no text, so a second, new message after a failed push gets no row (reproduced: two messages, one row). A dead publish chain is the likely case. Fix: one sentence in record 0057, no code.
4. **Nit: a hint stands among the texts to send.** `tools/publish_run.py:744-745` prints "  This run is not on main yet, so its link does not open until the merge." with the same indent, below "Send each line as it stands". Only when `publish_status` is `pending`. Older than the fix round. Fix: print it above the heading.
5. **Nit: a false remark for a padded address.** `tools/fetch_source.py:7954` compares `u.strip()` with the raw `u`, so `extract " https://example.org/a "` says that this is "the only form an entry may cite". Harmless, on stderr. Fix: `if cve_page_id(u) and u.strip() != page`.

# Commands (reader keys blank)

- `check_run.py --all --no-link-check`: 37 pass, 0 warn, 0 fail, 30 acknowledged
- `test_prompt_commands.py` 7/7 · `compose_prompts.py --check` in sync · `adr.py check` 64 records, 0 problems · `fork_sync.py check` ok
- `site/test_build.py` all passed · `test_exports_guidance.py` 42/42 · `test_cve_pages.py` 120/120
- check_run 96/96, publish_run 34/34, run_record 32/32, revision_watch 38/38, build_prior_coverage 5/5, coverage_lookup 25/25, claim_ledger 61/61, entry_record 40/40, adr 12/12
- fetch_source: extract 80/80, marks 9/9, msrc 6/6, news 16/16, oracle 3/3, pdf 14/14
- Gate on 12-24 and 12-26, code before and after the fix round: identical output, 0 fail
- `--drops` on 12-23, 12-24, 12-26: 1, 1 and 0 questioned

`prompts/CHANGELOG.md` and the report draft in `docs/audits/` changed under another session while the tests ran. Not checked: a full site build, a browser, a real push.

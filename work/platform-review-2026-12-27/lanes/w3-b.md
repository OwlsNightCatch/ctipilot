# Lane w3-b: set B, the three new sources

Built on v4.165 for v4.166. Live figures are of 2026-12-27, about 11:00 to 12:00 UTC.

## Files

- `tools/vuln_feeds.py` (new): `euvd`, `msrc`, `github`, each `(cursor, now, limit=30) -> {id: marks}`. Each raises `vs.SourceError`. Helper `way(vector)`.
- `tools/vuln_sources.py`: `poc` in `trim()`, `exploit_said()`. The key is left out when nobody names an exploit.
- `tools/fetch_source.py`: `ghsa_rows` gains `vector`, `updated`, `withdrawn` and the parameter `withdrawn=False`. Its callers get the same rows as before.
- `tools/test_vuln_feeds.py` (new), `tools/fixtures/vuln/feed-{euvd,msrc,github}.json` (new, recorded answers cut to a few records and fields).

## Tests

- `python3 tools/test_vuln_feeds.py`: 24/24, and 30/30 after the follow-up below.
- `test_fetch_source_msrc.py` 6/6, `_extract` 81/81, `_news` 16/16, `test_plan_sweep.py` 64/64.
- `test_vuln.py`: 127/127 in a copy of HEAD with the two edited files of this set. In the shared tree two tests failed (125/127), because set C removed `vuln_rules.priority`: `test_a_computed_advisory_says_only_what_the_records_say` and `test_an_advisory_goes_to_an_entry_an_update_or_waits`. `test_vuln.py` belongs to set A.

## Live reads

| Source | Read | Rows | Calls | Seconds |
|---|---|---|---|---|
| EUVD | cursor 6 hours old | 162, 44 exploited | 3 | 2.7 |
| EUVD | 30 days old | 594, 140 exploited (score window then 48 hours) | 7 | 4.4 |
| EUVD | replay of 2026-12-09 23:00, old cursor | 3,994 | 41 | 19.2 |
| Microsoft | 6 hours | 0 | 1 | 2.4 |
| Microsoft | 30 days | 1,409, 4 exploited | 3 | 8.0 |
| GitHub | 6 hours | 2 | 1 | 0.5 |
| GitHub | 30 days | 1,028, 151 under a GHSA id, 55 of them withdrawn | 11 | 14.0 |

## Deviations from the contract

1. **EUVD, exploited search by day of change, not of publication.** `fromDate` filters by publication, so an old flaw that is attacked now is missed. `fromUpdatedDate` works: 140 records in 30 days against 43. It looks back at least 7 days.
2. **EUVD, scores for the last 36 hours at most.** The service answered HTTP 403 in a 30-day read, at page 125 and after about 190 calls in 90 seconds. With an unbounded window a cursor that fell far behind would never recover, and the seed would fail. The exploited search covers the whole gap. By § 1 the fallback score decided no row in 30 days.
3. **Microsoft is read from 2 days before the cursor.** Its revisions carry 08:00 Pacific time (all 500 checked). With `gt <cursor>` a release that appears after a read at 17:00 UTC would be lost for good. GitHub overlaps 1 hour, EUVD 6 hours. Repeated rows are identical.
4. **Two more marks.** `ghsa: [ids]` on a CVE: without it set A cannot set `same_as`. `no_action: true`: Microsoft's `customerActionRequired` is false. § 3 names that field and the marks had no place for it.
5. **GitHub gives a CVE no `score` and no `way`.** § 1 gives GitHub's score a place on `GHSA-…` rows only.
6. **Microsoft's marks have no `since`.** It publishes no day of exploitation, and a revision day can have another reason. Score, vendor, title, `pub` and `ref` come only where Microsoft is the author, with `by: cna`.
7. **The author's `exploits` text counts only when it names a public exploit.** 53 of 60 texts in 22,846 changed records say that the author knows of none. One of the 60 counts now.
8. **A withdrawn advisory that names a CVE gives nothing.** Mostly a duplicate.
9. **An empty first page raises for EUVD only.** For GitHub `[]` and for Microsoft a stated count of 0 are a quiet window.
10. **Markup is removed from titles and names in `vuln_feeds`.** `safe` bounds text and removes control characters, it does not remove markup.
11. **One damaged record in twenty is left out silently.** More than that raises.

## For set A

- "The stream goes on with the old cursor" is proved here only as far as the adapter: it raises. The loop is in `vuln_stream.py` and needs its own test.
- Apply `gone` only to a row that exists. GitHub names 55 withdrawn advisories in 30 days, most of them never seen.
- `since` can be missing beside `exploited`: use the day of the read.
- `way` of a CVSS 2.0 vector is `NN-`. `vuln_feeds.way` can serve the CVE list as well, so that there is one reading.
- The seed: call with the old cursor and the default limit. All three finish.

## For set C and the commander

- `ref` in `poc` is wide. In 22,846 changed records CISA says `poc` on 1,868 and a reference is tagged `exploit` on 2,186. § 4's 71 leads a day is labelled "with CISA's `poc`", and I did not find out whether the 22 a day of the narrow rule counted tagged references. `vuln.py replay` must settle it.
- `no_action` fits D17. CVE-2026-125148 (Purview, 9.8) and CVE-2026-122186 (Dataverse, 9.3) carry it. 15 of 1,409 Microsoft CVEs do. No rule reads it today.
- Cisco and Palo Alto Networks write "became aware of active exploitation" in the same `exploits` field (3 texts). Nothing reads that as `exploited`. Not built, the contract has no such value.

## Skills

`engineering:testing-strategy`. `engineering:debug` was not used: the one failing test of this set was a wrong clock in the test itself.

## Follow-up: GitHub's token and its refusals

- **Token.** `GITHUB_TOKEN`, else `GH_TOKEN`, goes out as `Authorization: Bearer` to `https://api.github.com` only. It is an unredirected header, so no redirect takes it along. A value that is no header value counts as none. Error texts mask it.
- **Three failures**, all of them `vs.SourceError`:
  - `vf.NotReachable`: "GitHub: not reachable from this place, its proxy allows only the session's own repositories". Expected in a cloud fire, no alarm.
  - `vf.RateLimited`: "GitHub: the limit of calls is used up until <time>". `exc.until` holds the time (`2026-12-27T12:40:00Z`), or "" when GitHub does not say.
  - plain `vs.SourceError`: "GitHub: HTTP <code>", a cut file, another shape.
- **Where.** The request is `vuln_feeds._github_get`, because `vuln_sources.fetch` drops the body and headers of a refusal and would carry a token through a redirect. `vuln_sources.py` is unchanged by the follow-up.
- **Checked live.** The limit was hit for real on this machine without a token: `RateLimited`, until 13:03:03Z. No live read of GitHub with a token was made, and none through this new request succeeded yet, because of that limit. The same function read a page of another host.
- **Fixture.** `tools/fixtures/vuln/feed-github-refused.json` is written by hand. The proxy's body follows the comment in `tools/fetch_source.py`, it is not a recording from a container.

**OSV, for later.** `api.osv.dev` answers by advisory id or by package and lists no changes, so it needs a list of changed ids first: OSV's bulk file `modified_id.csv` (185 MB by § 3, on another host whose reach from the container is unchecked), then one request for each GHSA id.
Its records hold CVSS vectors and no scores, so the score would have to be computed. `withdrawn` and `aliases` are there for `gone` and `ghsa`.

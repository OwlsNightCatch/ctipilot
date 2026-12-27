# Set F: the page `/vulnerabilities/`

**Done.** One page replaces `/cves/` and `/stream/`. All tests pass and both builds print no warning. No browser has shown the page yet: none starts in the sandbox, so `site/browser_check.js` is written and not run.

## Files

- Changed: `site/cve_stream.py`, `site/cve_history.py`, `site/build.py`, `site/data_keys.json`, `site/test_cve_pages.py`, `site/test_build.py`, `site/browser_check.js`.
- With the coordinator's extension: new `site/assets/js/vulns.js`, one block at the end of `site/assets/css/styles.css`, the 404 line in `site/assets/js/app.js` (a link "Look for its row").

## Tests, keys blanked

- `python3 site/test_cve_pages.py`: 167 of 167 checks passed. `python3 site/test_build.py`: All tests passed, "skip browser check: no browser starts here". `python3 site/test_exports_guidance.py`: 46/46 passed. `python3 tools/test_vuln.py`: 126/126 passed. `node --check` passes on every script.
- `vulns.js` also ran in Node on the seeded build, with a small stand-in for the DOM (deleted): 13 addresses with filters or a search, "Show more", clearing a search and a failed load gave the expected counts and messages. 101 rows of the script are the same as those of `cve_stream.row_html`. Layout, focus and the redirect script were not tested that way.

## Measured

| | Before | Repository now, no row file | Scratch copy with a 30-day seed |
|---|---|---|---|
| Site size | 394.9 MiB | 393.5 MiB | 400.7 MiB |
| Warnings of the build | | 0 | 0 |
| `data/vulns/` | none | 936 KB | 34 parts, 8.1 MiB, largest 1.0 MB (`day/2026-12-08.json`) |

In the seeded copy the page is 84 KB with 58 rows in the HTML. Totals there: 1,646 entry, 0 lead, 272 dropped, 22,977 tracked. "Any time" with status "All" loads 35 files.

## Two faults that the tests found, fixed

- The cut at 4 MiB counted one byte for each separator. It is two, so a part came out over the limit.
- A damaged product list raised `compose_prompts.ProfileError`, which would have stopped the build.

## Set A's note on sources

- `state: unreachable` is no unread source until its `read_at` (or `unread_since`) is more than 3 days behind the newest read. `limited` and `failed` count at once. The page says of GitHub "Read by the watch between the fires".
- A due finding with `why` whose CVE has an entry shows "Reported as exploited since, an update follows".

## Deviations and readings

- **`data/vulns/on-file.json` is an addition to § 8**: CVEs decided more than 90 days ago, or only named in an entry's text. Without it a search would not find them.
- **CVEs that an entry only names keep their pages** (about 320), because entries, the graph and STIX link them. Their status is `tracked`. "Own page only with an entry, a lead or a decision" is not met for these.
- CVEs from before the rows get a row from the entries and the history.
- `data/cve-stream.json` keeps `unknown_vendors` as a key. It passes old rows through until the state file is version 2. The two record types are gone from `data_keys.json`.
- The fix column and the statistics of the old `/cves/` are gone. The fix stands on the CVE page.
- Old links with `state` or `exploited=1` lead to `days=all`, because the old list had no window.
- The tests were not written first. Code came first for the Python modules, then the tests.

## For others

- **Commander:** run `node site/browser_check.js site/_site` outside the sandbox, best after the seed. Until the seed there are no tracked rows.
- **Set G:** `site/README.md` lists the parts of `data/vulns/` without `on-file.json`. Add: "on-file.json: CVEs decided earlier, or only named in an entry".
- **Next wave, dead code:** the `cves` facets in `app.js`, the `.cve-*` table styles, `.st-out--yes`.

## Skills

`engineering:testing-strategy`, `frontend-design:frontend-design`, `design:ux-copy`. `engineering:debug` was not used: each failing test named its cause.

**Confidence:** high on data, statuses and the static page. Medium on the script and the phone layout until the browser check has run.

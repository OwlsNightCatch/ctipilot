# Set S1b: the site, second pass

Status: items 1 to 8 shipped, item 9 left alone as ordered.
Gates on the working tree: `site/test_build.py` passes (with its browser check), `site/test_cve_pages.py` 120 of 120, `site/test_exports_guidance.py` 39 of 39. `python3 site/build.py`: 0 warnings, `site size: 392.5 MiB in 20156 files`. `node site/browser_check.js site/_site`: 84 passed, 0 failed. `stix2_validator` on `recent.json` and `bundle.json`: exit 0.
Replay: two copies of the working tree, one without and one with this set, both built whole (1,315 entries).

## 1. C3: a correction returns its entry

- The site takes the return from the record. `content_model.returning_correction` is true for a non-internal `correction` with a change line. `updated_at` stays.
- `content_model.entry_activity_ts` is now the latest of `discovered_at`, `updated_at` and the `at` of such a record. Every window follows it: `briefbook.json`, `timeline.json`, `stix/recent.json`, entity dates. **`tools/` use the same function** (coverage index, `lookup.py`, `coverage_lookup.py`, `check_run.py:1670`), so a returned entry is also back in the 14-day coverage index.
- `reader_view.change_of` returns it with a word that says it is a correction: "Tasks corrected", "Priority corrected", "Fix corrected", "Scope corrected", "Exploitation corrected", "Check corrected". The word has the neutral color, never the red of "Now exploited".
- Entry page: the correction leads. An update before it keeps its line, and a smaller correction after it does not take its place.
- `change` (briefbook, timeline) and `latest_change` (alerts, actions) get `type: "correction"` on such a record only. `changes.json` had `type` already.
- RSS: title "Correction: ...", text opens with "Tasks corrected: ...". STIX and MISP dates followed every record already.
- The site does not check the condition (critical or high, task field). That is the gate's and the entry tool's work (T4b).
- Tests: `test_build.py`, 21 checks that start with "C3:".
- End to end: in a scratch copy I gave an entry of 2026-10-15 a correction with a change line and built the site. It stood on the landing page, in `briefbook.json`, `timeline.json`, `alerts.json`, both feeds, `stix/recent.json` and `/changes/`, with "Tasks corrected" where text is shown and `updated_at` still null.
- **Unchanged for existing entries:** the RSS feeds, `briefbook.json`, `timeline.json`, `cves.json` and `cves.csv` are byte-identical. In `actions.json`, `alerts.json` and `changes.json` only `_comment` differs. Of 6,868 HTML pages, 6,866 differ only in the script tag, the CSP and the build number. The other two are `/feeds/` and `/stix/` (item 5).

## 2. C4: the analytics script

- Fetched once with a plain GET from `https://cloud.umami.is/script.js` (9,727 bytes, Last-Modified 2026-12-23). I read it whole. It is the tracker, with two modules that stay off without an attribute (`data-errors`, `data-performance`). It has no eval, loads no other code, sets no cookie, and calls `fetch` for one address only. The file names no version. Every text string in it stands in `src/tracker/` of Umami 3.5.1 except the collector address. I did not rebuild it from source.
- Files: `site/assets/vendor/umami.js` (byte for byte), `umami.LICENSE.txt` (MIT, origin, date), two lines in `HASHES`.
- New config key `analytics.umami.script_file` (`config/branding.yaml`, ships "umami.js" here, default "" in `branding_config.py`). Empty means the script loads from `script_host` without a hash, as before. It must name a `.js` file in `site/assets/vendor/`.
- The script finds its collector through `data-host-url` on its own tag. The build sets it to `beacon_host`, so the default in the file is not used.
- `build.umami_snippet` replaces the constant `UMAMI_SNIPPET`. The `integrity` is the sha384 line of `HASHES`. The build stops when there is no such line, when the file differs from it, or when the copy in the output does.
- CSP: `script-src 'self'` alone. `connect-src` lost `cloud.umami.is` and keeps `gateway.umami.is`.
- Tests: "== umami CSP ==", "script_file ... fails loud", "without a local file the tag loads from script_host", "a script that does not match its pinned hash stops the build".
- Browser: the script runs with its hash, calls `POST <data-host-url>/api/send` and nothing else (aborted, no view sent), and a changed script does not run. Four mutations of the page each made it fail: no collector in the CSP, a wrong hash, no `data-host-url`, an unreadable `integrity`.
- Limit: no test reaches the real collector. After the deploy the dashboard should show views.

## 3 to 7

- 3: the phone-order check is in `browser_check.js`.
- 4: `test_build.py` runs `test_exports_guidance.py`.
- 5: page texts of `/stix/` and `/feeds/`, `llms.txt`, and the README items. The README also has the section "The analytics script".
- 6: "CVSS: 9.3 (CVSS 4.0)" in the vulnerability text, six cases tested. The version is left out where the scorer's note names it ("CVSS 3.1" or "v3.1"). S2's test by plain substring would also have dropped it for the score 3.1.
- 7: the memory file names `TEXT_FORMAT_AT` and the audit date.

## 8. Unaudited entries in the exports: built

- A date exists. `state/legacy_review.json` names the audit (`run_id`) of each re-verified entry, and that run's record has `completed`. `build.load_legacy_reviewed` reads it (the minute in the run id where the record is gone).
- The report of a pending entry has the STIX label `not-re-verified`. When an audit clears it, the label goes, `modified` moves to the end of that audit, and the report is in `recent.json` for 35 days, where a polling platform sees it. The MISP event loses its tag and moves the same way.
- The label is on all 306 pending entries, not only on the 127 with tasks or guidance.
- Dates against S2's state: 179 more reports get the date `TEXT_FORMAT_AT` (the pending ones without tasks or guidance), 1 report and 101 MISP events move to the end of an audit in October. Those events had lost their tag then without a new date. No id changed and no date moved back.
- `bundle.json` 11,130,723 to 11,136,231 bytes.
- The 96 entries with status `unaudited` (high and critical, never read claim by claim) have no label on the site today, so the exports give them none.

## Needed elsewhere

The documentation set already reads the names above. I checked `docs/analytics.md`, `docs/customization.md`, 0060, 0061, 0062 and `docs/pipeline.md` against the code while it worked. Still open:

1. `README.md:172`: "To opt out, block `cloud.umami.is`." becomes "To opt out, block `gateway.umami.is`." The old host is no longer asked, so the old advice no longer works.
2. `README.md:185`: "restricted to `'self'` plus the two Umami origins" becomes "`script-src` is `'self'` alone, `connect-src` adds the analytics collector and the GitHub API".
3. `README.md:187`: "no third-party scripts other than Umami's privacy-by-design tracker" becomes "no script from another host: the site serves Umami's tracker itself, with an integrity hash".
4. `docs/pipeline.md`, `/misp/`: after "like the STIX report's `modified`" add ", and the audit that re-verified a legacy entry when that came later".
5. `docs/pipeline.md`, `/changes/` + `data/changes.json`: add "`type: correction` with `returns: true` says that the earlier task or priority was wrong. The `change` and `latest_change` of the other data files carry `type: \"correction\"` for such a record only."
6. `docs/adr/0062`, consequences: the first build moves 1,294 reports, not 1,115 (179 more get the label alone).
7. `TEXT_FORMAT_AT` now also dates the label. The rule for its value is unchanged.
8. New config key: `analytics.umami.script_file`. New paths lie under `site/`, so the fork manifest needs no line.

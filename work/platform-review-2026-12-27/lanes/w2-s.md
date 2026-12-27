# Lane w2-s: the site side of Wave 2

Built 2026-12-27 on v4.164 for v4.165. Skills used: `engineering:testing-strategy`, `design:ux-copy`. `engineering:debug` was not needed.

## Changes

| Item | File | Change |
|---|---|---|
| 2.1 | `site/taxonomy.yaml` | theme `outage` |
| 2.1 | `site/threat_landscape.py` | `outage` in `SKIP_KINDS`. `tools/threat_model.py` reads the same tuple, so its replay and match counts leave outages out too |
| 2.1 | `site/stix_model.py` | `report_types` is `["outage"]`. The other kinds keep theirs |
| 2.1 | `site/build.py` | an outage never enters the hunt backlog, even with a Detection line. The section title names outages, and so does the text of `hunts.json` |
| 2.3 | `site/reader_view.py` | "Fix withdrawn" and "Withdrawn fix corrected" |
| 2.3 | `site/assets/css/styles.css` | `ck--withdrawn` has the color of `ck--exploited`, on the feed and in the history |
| 2.3 | `site/build.py` | the texts of `changes.json` and `llms.txt` list the kinds from `CHANGE_KINDS`, so they cannot fall behind |
| 2.7 | `site/build.py` | `entry_feedback_url`, the link in the last line of a finding page, the link in the footer |
| all | `site/README.md`, `site/test_build.py`, `site/test_exports_guidance.py` | documentation and tests |

`site/assets/js/brief.js` needs no change. It uses the server's row and `returns`, and knows no change kind.

## Link texts

- Finding page, after "Check operationally critical claims against the linked primary source.": **Report a problem with this finding**.
- Footer: **Give feedback**.
- Both carry the title "Opens a public issue form on GitHub", because the reader leaves the site and what they write is public.

The address holds the template name, the title `[entry] <id>` and the field `entry`. All values are percent-encoded. The security policy of the page is unchanged. With an empty `github_repo` neither link is shown (tested on a page and on the small repository the tests build).

## 2.3: records without a change line

The commander confirmed on 2026-12-27: the derivation for records from before v4.159 stays. From v4.159 on a record without a line never returns its entry. That was already so, and a test now holds it for v4.159 and v4.165.

Measured on the store, as of 2026-12-27 09:00Z, if the old derivation had been removed too:

| | Now (kept) | Without the derivation |
|---|---|---|
| Entry pages with the change under the title | 233 | 7 |
| Returned records on `/changes/`, 35 days (of 297) | 130 | 7 |
| Changed rows in the 7-day feed | 20 | 2 |
| Changed rows in the 24-hour feed | 2 | 2 |

## What each export says of an outage

Method: two builds of a copy of the whole store outside the repository, one with a fixture outage (priority high, product Microsoft 365), and a comparison of all output files. The copies are deleted.

| Output | Says |
|---|---|
| STIX bundle and recent | report type `outage`, label `outage`, no link to ATT&CK |
| MISP | tag `ctipilot:kind="outage"`, no galaxy tag. The threat level comes from the priority, as for a policy entry, so a high outage has level 1 |
| `briefbook.json`, `alerts.json`, `timeline.json` | `kind: outage`, `techniques: []` |
| `search.json` | priority and date, no kind, as for every finding |
| `feed-items.xml`, `feed-signal.xml` | categories `priority:high`, `outage`, region |
| `feed.xml` | in the day's text |
| `cves.csv`, `hunts.json`, `threat-model.json`, `actions.json` | absent |
| ATT&CK pages and layers | unchanged |
| `/trends/` | counts it as a finding and lists its product under the names with findings. That list says "findings", not attacks |
| Filter, tag page | chip "Outage", page `/tags/outage/` |

## Checks

- `python3 site/test_build.py`: all passed, 1529 checks.
- `python3 site/test_exports_guidance.py`: 46/46. `python3 site/test_cve_pages.py`: 120 of 120.
- `python3 site/build.py`: no warning, 52 s, `site size: 394.9 MiB in 20201 files`. 1319 finding pages carry their feedback link (1319 entries), and every page with a footer carries the footer link.
- No browser was started. `node site/browser_check.js site/_site` is for the commander.

## For other files

- `docs/pipeline.md:438`: the section title is now "Active Threats, Trending Actors, Notable Incidents, Outages & Disclosures", and the kinds table needs the row `outage`.
- `docs/pipeline.md`, `changes.json`: the kind list gains `withdrawn`, if the text lists the kinds.
- `docs/customization.md:75`: `github_repo` now also switches the feedback links.
- The links lead to `.github/ISSUE_TEMPLATE/entry-feedback.yml` with the field id `entry`. Until w2-p's files are on `main`, GitHub does not find the form, so both must ship together. Whether issues are switched on for the repository was not checked.

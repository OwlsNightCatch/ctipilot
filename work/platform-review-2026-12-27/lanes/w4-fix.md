# Lane w4-fix: the 51 rows of the second sweep

2026-12-27, main checkout, branch `claude/steady-heron-w4s2`. Nothing is committed.
The state of each row stands in the last column of `../site-sweep2.md`: 51 closed, 0 gone, 0 open.

## What a reader sees

- **Live.** A filter from an address, a reload or "back" narrows the list again (S-001). The first line says that this is a demo setup, what it is and for whom (S-005), from the new key `site.intro` and the first sentence of `demo_note`. The header names the site on every phone.
- **Order by news.** `entry_news_at` (day of the finding or of its last `update`) orders and dates the pages of names, topics, regions, sectors and Hunt. A correction moves nothing (S-003, S-004, S-026).
- **One day, one window.** `day_window` serves the brief of a day and the archive, so both name the same most urgent finding. A changed one says "Changed:" (S-008). The column "Findings" is now "New".
- **ATT&CK counts one way.** A sub-technique counts into its main technique in the cell, the dialog, the field and the comparison. A tactic also says how many techniques were seen earlier only. Actors, campaigns, malware and tools stand under "Used by", all others under "Other names in these findings" (S-007, S-028, S-029, S-047).
- **Operations.** No schedule. 256 research runs and 33 audits in the leading sentence, 1,319 findings published. The weekly runs stay in the list. A clock that ran while a run stood still is told apart: 7 runs over a day, longest real run 22 h 20 min (S-010, S-011, S-040, S-042).
- **Vulnerabilities.** A rule shows the words of its query, a drop its reason in words of the site. The note of the agent stands in a closed block that says whose words it is (S-012, S-013).
- **Print** keeps the AI notice and adds the name and the address (S-006).

## Restored

- Findings of a name in order of news.
- Other names of an actor, in the first text of its facts instead of the record at the end.
- Findings 3 to 5 of a threat model row, in a closed block of the row. The data holds five for each row, so "98 findings" leads to five, and the name of the row leads to all where it has a page.

## Why the audit missed 13 px

`page_audit.js` measured right, but `browser_check.js` never opened a page narrower than 360 px. It now starts at 320. The rule for targets covered buttons and menus only, and now also links of lists, tables and facts (S-046).

## Changed outside `site/`

- `tools/vuln_history.py`, `tools/test_vuln.py`: the name of a dropped CVE came from the words in front of its id in the drop line ("Bangladesh GeoServer"). `namer` takes the product. `state/cve_history.jsonl` is not edited: the page prefers the name of the public record.
- `config/branding.yaml`: key `intro`, and "at regular times" is out of `lede`. `docs/customization.md` names the key.
- `.claude/memory/design-system.md`: rules 11 to 13, targets, `.paper`, `names`, `small_row`, charts.
- `shots.js`: selectors of the menu, the filter and the returning reader, six kinds removed, the WebKit message about a refused stylesheet not reported.

## Not asked for

`tools/test_filled_profile.py` already failed on HEAD (53 of 54, shown on a copy of HEAD): two tests of the page policy in `site/test_build.py` did not know an instance that loads the tracker from its host. The expectation now follows the configuration. For this site it is the same as before.

## For the commander

- **Rules without a description:** all 14 of `config/vulnerability-rules.yaml`. They hold `name`, `when` and `then` only. The page composes its words from `when` (`vuln_rules.in_words`).
- **`publish` in `tools/`:** `compose_prompts.py:117` (`SURFACE_LEGACY_KEYS`), `threat_records.py:41` (`LEGACY`), and the tests `test_threat_model.py:251` to 255 and `test_scope_rules.py:148` to 150. The site has no use of it any more, the fixtures neither.
- **Change needed in `tools/fork_sync.py`,** beside line 1065: `("site", "intro"): "",`. Without it a new instance starts with "public bodies in Switzerland" on its first line. An assertion fits `test_fork_sync.py:212`.

## Checks

The block "the second sweep of the site" in `site/test_build.py` also ran against a copy of HEAD. Every test of it fails there, except two that guard a state that already held: the brief of a day puts the critical finding first, and the cell of a technique counts its sub-techniques. Not run against HEAD: the new browser checks, the tests of the first line and of the printed address, and three component tests (S-051, S-006, S-037), because the file stops there at a new parameter.

| Command | Result |
|---|---|
| `python3 site/build.py` | no warning, 15,073 files, 283.6 MiB (281.9 before) |
| `python3 site/test_build.py` | All tests passed |
| `python3 site/test_components.py` | All component tests passed |
| `python3 site/test_cve_pages.py` | 193 of 193 |
| `python3 site/test_exports_guidance.py` | 46/46 |
| `python3 tools/test_filled_profile.py` | 54/54 |
| `python3 tools/test_fork_sync.py` | 29/29 |
| `python3 tools/test_vuln.py` | 128/128 |
| `node site/test_track.js`, `node --check` on every script | pass |

`browser_check.js` did not run here. In the browser pane I ran the text of `page_audit.js` over 28 pages at 320 px, closed and open: one page was too wide (the run id, fixed after it), and two names of three letters were under 24 px wide, which the rule now allows in a list.

My server on port 8131 (pid 53996) still runs: the sandbox refused to stop it.

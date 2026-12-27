# Lane w3-fix: defects of the CVE stream

Written 2026-12-27. Nothing is committed. Skills used: `engineering:debug`, `engineering:testing-strategy`.

## Files changed

`tools/vuln_stream.py`, `tools/vuln_rows.py`, `tools/vuln.py`, `tools/vuln_known.py`, `tools/check_run.py` (`rule-admissions`, `drop-reasons`), `config/well-known-products.yaml`, `tools/test_vuln_rows.py`, `tools/test_vuln_known.py`, `tools/test_check_run.py`, `work/platform-review-2026-12-27/seed-backlog.md`.

Outside the list of the brief: `tools/vuln_history.py`. The new disposition needs its event there, because the brief asks for it "wherever the dispositions are listed".

## The defects

Tests stand in `tools/test_vuln_rows.py` unless another file is named. Each one failed before its fix and passes now, unless the table says otherwise.

| # | What holds now | Tests |
|---|---|---|
| 1 | Each read asks again whether a waiting finding meets the entry rule. A CVE that does not leaves the finding. When none is left, the finding ends with `rule-no-longer-met` and a note that says why. The flaw becomes a lead when the lead rule holds, so an exploited `no_action` flaw does | `test_a_waiting_finding_that_no_longer_meets_the_rule_ends`, `test_a_finding_that_ends_goes_on_as_a_lead_when_the_lead_rule_holds` |
| 2 | An entry that names the due id settles the finding only when every CVE of it stands in `cves[]` of an entry. `stream-close` and the gate both ask this, and both name the missing CVE and the entry | `test_an_entry_settles_a_finding_only_with_every_cve_of_it`, `test_check_run.py: test_a_due_finding_needs_an_entry_or_a_word` |
| 3 | `due ... covered` is refused while an exploited CVE has no `exploited` in the entry's `cves[].status`. The line says what to write | `test_covered_is_refused_while_no_entry_says_exploited` |
| 4 | A bad byte costs a note and no row. A file that cannot be read as a whole raises `Damaged`, and `write` never replaces it | `test_a_byte_that_is_no_utf8_costs_no_other_row`, `test_a_file_that_cannot_be_read_is_never_replaced` |
| 5 | `cursor.unread` keeps the ids of changed records that could not be read. Each read asks for them again, and after five failed reads a note gives them up | `test_a_changed_record_that_could_not_be_read_is_read_again`, `test_a_record_that_stays_unreadable_is_given_up_after_five_reads`, `test_a_carried_lead_whose_record_cannot_be_read_waits_on` |
| 6 | `stream-close` and `watch` write the rows before the state. `watch` writes the history last | `test_the_rows_are_written_before_the_place_moves`, `test_a_row_file_that_is_refused_moves_nothing` |
| 7 | The seed reads Microsoft, GitHub and ENISA from the first day of the seed. `--resume` leaves the place of a source where it was | `test_the_seed_reads_microsoft_and_github_from_the_first_day` |
| 8 | `vendor_run` has Confluence Cloud, Jira Cloud (and Jira Software Cloud, Jira Service Management Cloud), Webex App, Webex Teams, Webex Services, Defender for Cloud and Experience Manager Cloud Service. Outlook and Word for Android and iOS have the mark `exploited`. SharePoint Server, Exchange Server, Confluence Data Center and Jira Data Center still make an entry at 9.0 | `test_vuln_known.py: test_a_service_the_vendor_runs_itself_does_not_match`, `test_the_products_the_operator_named`, `test_the_shipped_list` (extended, not run between test and fix) |
| 9 | `vuln.py check` ends with one line on the rows and one on the list | `test_status_check_and_the_watched_paths_from_the_command_line` |
| Trial 2 | The gate reads the notes of `stream-drop ... gate`. One WARN lists the lead ids (20 at most, then a count). It asks only about a CVE scored 9.0 or more whose `way` is network without a login. `--drops` counts and questions them too | `test_check_run.py: test_a_generic_note_on_a_severe_open_lead_is_questioned` |

Two details of the tests in `test_check_run.py`: before the fixes 106 of 108 passed, and the two that failed are the two named above.

## Checks

With blanked keys and no GitHub token: vuln 126/126, vuln_rows 46/46, vuln_known 22/22, vuln_feeds 30/30, check_run 108/108, merge_state 15/15, findings_close 13/13, run_record 34/34, prompt_commands 8/8. Also coverage_lookup 26/26, plan_sweep 64/64, publish_run 37/37, fork_sync 29/29 and `site/test_cve_pages.py` 175/175, run once after the last code change.

`tools/test_filled_profile.py` gave 51 of 52. The one that failed is `site/test_build.py` ("the page shows identity wallets"). That file was saved by the site lane at 14:06, about when the suite ran, and the text it looked for is gone from it now. Run it again when the site lane is done. I did not.

**Replay.** `--days 30 --end 2026-12-27`: 78 distinct findings, 2.60 a day. `--days 30 --end 2026-11-27`: 73, 2.43 a day. Both equal the reference. GitHub could not be read in either (its hourly limit without a token was used up), so its advisories are not in these numbers. With exploitation: 34 findings in the first window, 20 in the second.

**December runs.** `check_run.py <run-id> --fast` on all 35 before and after the change of the gate: the output is the same, so no run gets a new FAIL or a new WARN. That proves little for the new check. Only two of these runs have a `cve-stream.json`, both without a lead. The proof is the fixture test.

## The seed's backlog

`seed-backlog.md`: 102 CVEs in 38 findings. Exploited: 9 findings. 9.0 and up in a product marked `entry`: 89 CVEs in 31 findings. To make all of them due would cost 5 fires at 8 a fire. No state was changed, and none of it becomes an entry (operator, 2026-12-27).

## What stays open

- **Another file, needed for item 5.** `tools/merge_state.py`, `join_sources`: when both sides have `cursor.unread`, the newer side's wins whole and the ids of the older side are lost. After the line `sources, cursor = {}, {...}` add: `if unread := {c: x for side in reversed(sides) for c, x in (side["cursor"].get("unread") or {}).items()}: cursor["unread"] = unread`. An id that one side has read meanwhile is then read once more, which does no harm. Not tested.
- A crash between rows and state is healed by the next read for a flaw that meets a rule for the first time. A flaw that was a scored lead and became exploited in exactly that read is healed only by a second `stream-close`.
- The gate does not check item 3. An entry that settles a second finding without the word `exploited` is held back by `stream-close` alone.
- Not on the list and not decided by me: Defender Portal, Commerce as a Cloud Service, Excel for Android and iOS.
- **Before the seed runs again:** delete `state/cves/` first. `--resume` adds only missing rows, and today's 22,983 rows have no word of Microsoft in them (none has the source `msrc`).

## Sentences that are wrong now

| Place | Change |
|---|---|
| `docs/pipeline.md:1283` | `covered`: the command also refuses while an exploited CVE is not marked `exploited` in the entry |
| `docs/pipeline.md:1278` to `1287` | New row `rule-no-longer-met`, set by the tool: a later record took the finding out of the entry rule, and it may go on as a lead |
| `docs/pipeline.md:1289` | `rule-admissions` also WARNs when an entry names the finding and a CVE of it stands in no `cves[]` |
| `docs/pipeline.md:1294` | Add: a single record that cannot be read waits in `cursor.unread` for up to five reads |
| `docs/pipeline.md:1329` | Reasons of `dropped`: add `rule-no-longer-met` |
| `docs/pipeline.md:1875`, `1960` | `rule-admissions` as above, and `--drops` also reads the gate drops of the stream's leads |
| `docs/vulnerability-layer.md:236` | A due finding that no longer meets the rule and is no lead counts as a drop too |
| `prompts/rule-admitted.md:43` | The tool also refuses `covered` while an exploited CVE is not marked so in the entry |
| `prompts/check-run-fixes.md:55` | `drop-reasons` also covers the notes of `stream-drop`. The fix is a new `stream-drop` that names the precondition |
| `prompts/check-run-fixes.md:63` | The warning also comes when the entry lacks a CVE. The fix is to add it to `cves[]` or to another entry |
| `site/cve_stream.py:85` (`DROP_WORDS`) | Add `rule-no-longer-met`, for example "no longer meets the entry rule". Today the raw word shows |
| `site/cve_history.py:83` | Add `rule-no-longer-met` to the reasons in the comment |

## Commander note, after the lane returned

The lane reran `tools/test_filled_profile.py` (52 of 52) and `site/test_build.py` (passed) at 14:11 CET on the tree of that moment. The failure on "identity wallets" did not come back: the watchlist lane was saving `site/test_build.py` during the first run. This replaces the paragraph above that says 51 of 52.

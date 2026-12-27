# Lane w3-review-tools: cold review of the Wave 3 code (tools/, config/, site/content_model.py)

Nothing was changed. Four defects should be fixed before the release. None blocks the wave.

## Defects

### 1. A due finding stays due after it stopped meeting the entry rule (fix before ship)

`tools/vuln_stream.py:614-644` (`findings`), `:631-642`. A finding that waits in the state file gets fresh facts at each read, but nobody asks the entry rule again. It ends only when it is covered, out of scope or withdrawn.

Reproduced in the test world, two cases:

- **`no_action` comes one read later.** The watch reads the CVE list while Microsoft's guide fails. A 9.8 in a listed Microsoft product becomes due. The next fire reads `no_action` from Microsoft, writes it into the row, `entry_rule(row)` is None, and the finding is still in `due[]` as open. The row keeps `rule: entry:score`.
- **The score is corrected.** 9.8 when the watch read it, 6.5 when the fire reads it. The fire prints `due-43bcf63a ... 6.5 ... the entry rule decided that each gets an entry`.

Why it is wrong: D19 and `prompts/rule-admitted.md` line 7 say that a `no_action` record is never due. The agent has no honest word for it (`covered`, `wait`, `mismatch` all do not fit), so it publishes an entry that the rule does not ask for. A carried lead in the same place is dropped as "no longer under a rule" (`:350`). By reading, the same holds when the audit moves a product to `vendor_run` while a finding waits.

Fix: `judge` sees every waiting CVE at each read. Let it collect those whose `rule_of(row)` is no longer `entry`. `findings` takes them off the finding, ends a finding that has none left with a disposition of the tool and a note, and a row that now meets the lead rule (exploited and `no_action`) becomes a lead. Two tests, one for each case above.

### 2. An entry that names the due id and lacks CVEs of the finding settles it (fix before ship)

`tools/vuln_stream.py:966-967` and `:986-989`. One finding with two FortiOS flaws of 9.8, an entry with one of them and the id in its block: `stream-close` ends with 0, the finding is `entry:...`, the missing CVE goes into the history as `dropped (not-in-entry)`, and it never comes back. The only sign is a `CHECK` line. No prompt tells the agent what to do with a `CHECK` line of `stream-close`, and `check_rule_admissions` (`tools/check_run.py:4392`) says `ok`, because it looks for the id only.

A second way into the same hole: an old block settles a finding that grew. The entry of fire 1 carries `due-X`. A watch on another branch joined a new CVE to `due-X`, and the merge keeps both. Any internal record on that entry in a later fire then settles the open finding, with the new CVE in no entry (reproduced, exit 0). The guard at `:966` works only when `why` is set.

Why it is wrong: D1 asks for "a certain way on how to ensure" that such a flaw gets an entry. This is the one path where it does not and everything is green.

Fix: in `close`, a block settles a finding only when every CVE of it stands in `cves[]` of an entry. Else the finding stays open and the existing line names what is missing. The same test in `check_rule_admissions`.

### 3. One byte that is no UTF-8 deletes the rows of a whole day (fix before ship)

`tools/vuln_rows.py:301-310` with `_read` (`:253-261`). `_read` gives `{}` for a file it cannot decode or open. `write` takes that as "one damaged line", and writes the file anew with only the rows of this read. Reproduced: 5 rows on file, one `\xff`, one new row written, 1 row left. The message says "1 damaged lines were left out". The largest day has 2,753 rows, `seed --resume` reaches back 90 days at most, and what other sources said earlier on a row is gone.

Fix: decode with `errors="replace"` so that a bad byte costs its own line, and raise `vh.Damaged` in `write` when the file as a whole cannot be read, as it does for one that is too large.

### 4. A changed record that cannot be read is never read again (fix before ship, small)

`tools/vuln_stream.py:337-346`. Up to 20 records, or half of all changed ones, may be unreadable and the cursor moves on. Reproduced: `CVE-2099-50009` unreadable in one fire, readable in the next: no row, no finding, until its record changes again. The note names five ids at most. The behaviour is older than this wave, but the wave promises that nothing disappears without a row. Fix: keep the unread ids in `cursor` (or beside it) and add them to `extra` at `:322`. `vuln.py update` does this already (`state.cursor["unread"]`).

## Notes

5. **The seed read Microsoft and ENISA for days, not for 30** (`tools/vuln_stream.py:1199`, `cur.get(name)` was empty, so `FIRST` = 2 days). In `state/cves/` 1,407 rows are Microsoft's, none names `msrc` as a source and none has `no_action`, although lane B counted 15 such CVEs in 30 days. No row carries a `GHSA-` id either. No seeded row that meets the entry rule today would lose it by this, as far as product names show. Cure: pass `base_day` as the cursor for `msrc` (3 calls) and `github` (11 calls), then seed again before the commit.
6. **`write` comes after the state file** (`:972-979` in `close`, `:1116-1120` in `watch`). When a row file is refused, the cursor has moved already. `close` says so with exit 2 and can be repeated while `cve-rows.jsonl` exists. If the fire commits anyway, those rows are lost. Write the rows first.
7. **Services the vendor runs that still match as `entry`**, tested by name: Atlassian `Confluence Cloud`, `Jira Cloud`, `Jira Service Management Cloud`. Cisco `Webex App`, `Webex Services`, `Webex Teams`. Microsoft `Defender for Cloud`, `Defender Portal`. Adobe `Experience Manager (AEM) Cloud Service`, `Commerce as a Cloud Service`. Microsoft `Outlook`, `Word` for Android and iOS match as well and update themselves (D19). None of these is in the 30 days of seeded rows. One line each under `vendor_run`, or a mark, is enough.
8. **A finding with `wait` has no end.** It returns in every fire, last in the order, and is named as a coverage gap from day 14. That is the contract. Each return costs S8 one item.
9. **After a pause the lead queue drains slowly.** Cursor set back 13 days: 362 open leads, 30 shown, 332 carried. At about 26 new ones a day and one fire a day that takes months, and old leads that nobody exploits come before fresh ones (`order`, `:527`). The normal day is fine.
10. **What the seed swallows, for the commander to say aloud.** By contract the release admits no backlog. 102 seeded CVEs, about 40 findings, meet the entry rule today and stand in no entry, and the rule will not raise them unless somebody marks them exploited. Among them are SharePoint Server CVE-2026-130196 (9.8, no login, a borderline drop of 2026-12-10) and three Exchange Server flaws of 2026-12-08. Not a defect of the code. The operator named SharePoint, so they should know.

## The six points of the brief

1. **Rules against D17 and D19:** correct on the real rows. SharePoint Server in every spelling tried is `office`, mark `entry`: CVE-2026-130196 (9.8) meets the rule, the 8.8 ones do not. SharePoint Online and Exchange Online match nothing. Browsers, 365 Apps, macOS, iOS and iPadOS have the mark `exploited`. 204 of 22,983 rows meet the entry rule. `no_action` holds in the pure rule and fails only through defect 1. `Microsoft Office SharePoint` (the name of the 2007 versions) does not match, which is harmless.
2. **More than the rules say:** defect 1. Counted twice, carried for ever: not found. A watch, a fire, a second watch and a merge brought each finding and lead once.
3. **Token:** clean. Only `https://api.github.com` gets it. Tried and refused: a longer host, `user@host`, a port, `http`, a path. It is an unredirected header, a value with a line break counts as none, and an error text that held the header came out as `[masked]`. No call writes it.
4. **A source that fails:** by reading and by the tests of set A, the cursor of EUVD, Microsoft, GitHub and KEV stays, and a failed CVE list moves none of them. GitHub refused in both of my live reads (limit used up): a note, status `ok`, exit 0. See defect 4 for single records.
5. **Merge:** clean. 40,000 random pairs of rows gave the same bytes in both directions and merged again to themselves. A fire and a later watch from one base, merged both ways: the same bytes in all six files, `vuln_rows.check` empty, the next fire got each flaw once. Defect 2 has the one weak spot, two findings with one id.
6. **Context:** a window of 32 hours prints 5.7 KB (17 open leads) and gives S8 a slice of 5.6 KB. The worst case, 13 days, prints 20.7 KB and a slice of 33.9 KB, under the bound of 40 KB. In that case 13 settled findings and 18 settled leads are printed too. One line with their number would do.

## Tests and checks

Keys and tokens blanked. `test_vuln` 126/126, `test_vuln_rows` 34/34, `test_vuln_feeds` 30/30, `test_vuln_known` 22/22, `test_check_run` 107/107, `test_coverage_lookup` 26/26, `test_findings_close` 13/13, `test_fork_sync` 29/29, `test_merge_state` 15/15, `test_plan_sweep` 64/64, `test_prompt_commands` 8/8, `test_publish_run` 37/37, `test_run_record` 34/34. None covers defects 1 to 4. `python3 tools/vuln.py check`: no problem named. Seed: 76 files, 22,983 rows, 7.9 MB, every row readable, `known` agrees with the list on every CVE row, twenty random rows read and in shape.

Two live `stream` calls and one `stream-close` ran in a scratch root outside the repository, deleted since. Not run: `replay`, `seed`, `check_run.py --all`, the site build.

**Clean, no finding:** `vuln_known.py`, `vuln_feeds.py`, `vuln_history.py`, `vuln_rules.py`, `vuln_engine.py`, `vuln_sources.py`, `fetch_source.py`, `merge_state.py`, `findings_close.py`, `run_record.py`, `coverage_lookup.py`, `plan_sweep.py`, `publish_run.py`, `entry_record.py`, `vuln.py`, `content_model.py`, `fork-manifest.yaml`, `.gitignore`. `config/well-known-products.yaml`: note 7. `check_run.py`: the second half of defect 2.

Skill used: `engineering:code-review`.

Ship after fixes (1 to 4, and seed again for note 5).

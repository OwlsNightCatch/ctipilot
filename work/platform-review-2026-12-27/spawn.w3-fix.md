# Lane w3-fix: the defects the cold review found in the stream's code

Read `spawn.common.md` first (rules, sandbox, return format). Then `lanes/w3-review-tools.md` (the cold review of the code, whole) and point 6 of `lanes/w3-review-text.md`. The design is `contracts.md` (the commander's amendments at its head first), the operator's decisions are D1, D17 and D19 in `decisions.md`. The builders' reports are `lanes/w3-a.md` (stream core), `lanes/w3-c.md` (rules and list), `lanes/w3-d.md` (gate and merge). The builders are done: these files are yours now.

**Your files:** `tools/vuln_stream.py`, `tools/vuln_rows.py`, `tools/vuln.py`, `tools/vuln_known.py`, `tools/check_run.py` (the check `rule-admissions` only), `config/well-known-products.yaml` (the `vendor_run` list only), and their tests. Nothing under `site/`, `prompts/` or `docs/`: where your change makes a sentence there wrong, name the file and line in your return.

**Skills you must invoke and name in your return:** `engineering:debug` (reproduce each defect with a failing test first), `engineering:testing-strategy`.

## Fix, each with a test that fails before and passes after

1. **A waiting due finding is never asked again whether it meets the entry rule** (`tools/vuln_stream.py` `findings`, review defect 1). A record that later says `no_action`, or a score corrected below 9.0, stays due and forces an entry against D19. `judge` collects waiting CVEs whose rule is no longer `entry`, and `findings` takes them off the finding or ends it with a disposition the tool writes (name it, for example `rule-no-longer-met`, and add it wherever the dispositions are listed). An exploited `no_action` flaw becomes a lead.
2. **An entry that names the due id but lacks CVEs of the finding settles it** (`tools/vuln_stream.py` near 966 and 986, `tools/check_run.py` near 4392, review defect 2). Settle only when every CVE of the finding stands in `cves[]` of an entry, in both places. A CVE that is missing keeps the finding open and prints one plain line that says which CVE and which entry. A finding that grew through a merge is not settled by an old block.
3. **`due ... covered` is accepted while no entry says the flaw is exploited** (text review point 6): for a finding whose flaw is exploited, `covered` needs `exploited` in the entry's `cves[].status` for that CVE. Otherwise the tool refuses with one line that says what to write.
4. **One non-UTF-8 byte makes a day file unreadable, and `write` then replaces it with only the new rows** (`tools/vuln_rows.py` near 253 and 301, review defect 3). Decode with `errors="replace"`, and raise `Damaged` when the file as a whole cannot be read. `write` never replaces a file it could not read.
5. **A changed record that cannot be read is skipped while the cursor moves on** (`tools/vuln_stream.py` near 337, review defect 4). Keep the unread ids in the state and add them to the next read, with a bound (drop an id after it failed in five reads, with a line in the source's note).
6. **Write order:** `stream-close` and `watch` write the rows before the state, so that a crash between the two leaves a cursor that reads the same records again and not one that skips them.
7. **The seed read Microsoft for about 2 days instead of 30** (near line 1199): pass the base day to the Microsoft and GitHub adapters. A test with fixtures. Do NOT run the seed in the repository: the commander does it after your return.
8. **The list** (`config/well-known-products.yaml`, `vendor_run`): these still match as `entry` and are run and patched by the vendor: Confluence Cloud, Jira Cloud, Webex App and Webex Services, Microsoft Defender for Cloud, Adobe Experience Manager Cloud Service (check the spellings the records use against the rows in `state/cves/`). For Outlook and Word for Android and iOS: they update through the app store, so give them the mark `exploited` like the other self-updating products (operator decision D19), not `vendor_run`. Test lines in `tools/test_vuln_known.py`. SharePoint Server, Exchange Server, Confluence Data Center and Jira Data Center must still make an entry at 9.0: a test line for each.
9. `python3 tools/vuln.py check` says one line on success about the rows (how many rows in how many files, the day they start) and one about the list, so that a reader of its output sees that it looked.

## Then list the backlog the seed does not admit

The review counted 102 CVEs (about 40 findings) in the seeded rows that meet the entry rule and have no entry, among them SharePoint Server CVE-2026-130196 and three Exchange flaws. The seed admits none of them, as the contract says. Write `seed-backlog.md` in this folder: one row per finding (group as the stream groups), with family, vendor and product, CVEs, highest score, exploited or not with the day, day of publication, whether the store dropped it before and with which reason (`python3 tools/vuln.py history <CVE>`, `python3 tools/lookup.py "<CVE>"`), and whether it is in a product marked `entry` or `exploited`. Sort: exploited first, then by score. At the end: how many are exploited, how many are 9.0 and up in a product marked `entry`, and what it would cost to make them due (fires at the bound of 8 a fire). Change no state for this.

## Checks

`JINA_API_KEYS= JINA_API_KEY=` and no `GITHUB_TOKEN` or `GH_TOKEN`: `python3 tools/test_vuln.py`, `test_vuln_rows.py`, `test_vuln_known.py`, `test_vuln_feeds.py`, `test_check_run.py`, `test_merge_state.py`, `test_findings_close.py`, `test_run_record.py`, `test_prompt_commands.py`, and `python3 tools/vuln.py replay --days 30` (give both windows' distinct findings a day, they must stay within 5 percent of 2.60 and 2.43 or you say why).

## Return

At most 20 lines: each defect fixed with its test's name, what you did not fix and why, the replay numbers, the backlog's three counts, sentences in prompts, docs or the page that your changes make wrong (file and line). Confidence. Skills used.

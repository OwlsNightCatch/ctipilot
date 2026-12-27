# Lane w4-rows: a row's title keeps its comparison signs and ends on a word

Closes D-152 and D-153 for every row with a record in the CVE list. 30 rows from EUVD and GitHub still end in the middle of a word, see "For other files", 2.

## Cause

- **D-152.** `vuln_rows._clean` replaced every `<`, `>` and backtick with a space. "<= 1.7.1" became "= 1.7.1". Worse, "< 4.0.1" became "4.0.1", so the fixed version read as the affected one. The defect list counted only the first form.
- **D-153.** Two cuts without a mark: 160 characters in `vuln_sources.trim`, then 120 in `vuln_rows.build`. `vuln_feeds._text` has a third one of its own.
- Proof: the old code run over the local copy of the CVE list gave all 23,142 stored titles again, byte for byte.

## What changed

- `tools/vuln_sources.py`: new `headline(text, limit=160)`, used by `trim` for the title.
- `tools/vuln_rows.py`: `build` uses `headline(…, 120)` for the title. Names still go through `_clean`.
- `tools/vuln.py`: new command `titles`.
- `tools/test_vuln_rows.py`: five new tests.
- `state/cves/`: 6,526 titles in 61 files. `state/cve_stream.json` is unchanged.

## What counts as a tag

A `<` directly before a letter, `/`, `!` or `?`, up to the next `>`. That is where a browser opens one.

- Removed whole: a closing tag, a comment, a tag with an attribute (it holds a `=`) or a `/` at its end, and a pair such as `<b>…</b>`.
- Of any other tag only the brackets go, such as `/proc/<pid>/net`, "a nested `<form>`" or `Map<String,Object>`. There it is a word of the sentence. In the first 200 characters of today's titles only two of 35 tags are not of this kind.
- A sign stays before a space, a digit or `=`. "<v2.0" is stored as "< v2.0".
- An unclosed opener loses its `<`. So no stored title has a `<` that a browser would read as a tag. Checked over all 23,256 rows: 0.
- Backticks still go.

A title over 120 characters ends after a whole word with "…", the mark included in the 120. A comparison sign that lost its number goes too. One endless word, or a language without spaces, is cut at the limit with "…".

## Step 3: `python3 tools/vuln.py titles`

It reads the records at the commit of the last read (`cursor.commit`), takes what the seed's copy holds, and fetches only what is missing. A record newer than its row is left to the next read.

> 6526 titles changed in 61 files: 2822 got a sign back, 4130 a clean end. 23142 records read, 114 rows without a record in the list as it was then, 0 records could not be read

- Some titles got both. A comparison of all rows before and after shows that only `title` differs.
- "= " before a number: 1,091 titles before, 0 after.
- A second run changes 0 titles. The run took 9 seconds.
- It was tried on a scratch copy first, and the tree got the same result.
- The 114 rows are 91 of GitHub and 23 of EUVD. They keep their titles.

## Tests

`test_vuln_rows` 63/63 (four of the five new ones failed before the fix, the merge test passed at once), `test_vuln` 127/127, `test_merge_state` 17/17, `test_vuln_feeds` 30/30, `test_vuln_known` 32/32 (run before one last small edit to `trim`), `test_prompt_commands` 8/8, `test_check_run` 110/110. `vuln.py check` and `state_edit.py check` exit 0.

Not run: `site/build.py`, the site's tests and `check_run.py --all`.

## The merge has one gap

- Same `mod` on both sides: the new title and the new facts meet. Tested in `test_vuln_rows`.
- **Later `mod` on `main`: the old title wins.** The record changed after our base and the watch on `main` still ran the old code. `join_row` takes every text from the later side. The facts are right, only the title is old.
- Fix in `tools/merge_state.py`, not in my files. In `join_row`, before `if "score" in unit and not pick.get("score")`:

```python
        if unit == ("title",) and base is not None and pick == z:
            pick = other  # the later record did not touch the words, the other side made them again (`vuln.py titles`)
```

Tried in a scratch copy: the new title and the new facts meet from both sides, a title that the record really changed still wins, `test_merge_state` 17/17.

- Without the fix: run `vuln.py titles` again after the merge. That mends such rows, and also rows that the old code wrote new on `main`. Those need the second run even with the fix. It then fetches the commit of the newer read.

## Other stored texts

- **Names** are cut without a mark: vendor at 60 (9 rows at the limit), product at 80 (113 rows). I left them, because names are compared with the list of products. The page could add the mark.
- **`ref` is cut at 200, and 7 rows are at that limit.** The ones I looked at are visibly cut off (Pentaho, Microchip, Dell), so the link on the page is broken. `trim` lets addresses of over 400 characters through. Not fixed, because step 3 may change nothing but titles. Proposal: in `vuln_rows.build` drop the `[:200]` (the pattern in `trim` bounds the address already) and read these 7 again.

## Does the site escape a title?

Read, not run, while the other lane was editing these files. **I found no place that does not escape.**

- `site/cve_stream.py`: `_quote` and `row_html` use `_e`, `short_row` goes through `components.feed_row`, which uses `esc`.
- `site/cve_history.py`: the subtitle of a CVE page uses `_e`.
- `site/assets/js/vulns.js`: text nodes only, no `innerHTML`.
- The search (`app.js`, `search.js`): `highlight` escapes.
- `data/vulns/*.json`: plain JSON files with raw signs. `vulns.js` is the reader I checked.

## For other files

1. `tools/merge_state.py`: the two lines above.
2. `tools/vuln_feeds.py` `_text`: a title is cut at 120 without a mark, and its pattern takes "<b and c>" for a tag. At the start of `_text`: `if key == "title": text = vs.headline(value, SIZES[key]); return "" if text.lower() in NO_NAME else text`. The 30 rows at the limit heal when their source names them again. Not tried.
3. `docs/vulnerability-layer.md`, "Text from a record is data": "Tags, backticks, control, direction and invisible characters are removed. A title keeps its comparison signs, and a long one ends after a whole word with "…". Names are cut without a mark, because they are compared." Next to the `seed` command: "`python3 tools/vuln.py titles`: after a change of how titles are cleaned, makes those of the rows on file again and changes nothing else."
4. CHANGELOG line: "A CVE row's title keeps `<`, `<=`, `>` and `>=` and ends on a whole word with "…". `vuln.py titles` made 6,526 stored titles again."

## Skills

`engineering:debug`, `engineering:testing-strategy`.

**Confidence:** high on titles, rows and tests. Medium on the site, which I read while it was changing.

## Follow-up: feeds, merge and guide (replaces "The merge has one gap" and points 1 to 3 above)

- `tools/vuln_feeds.py`: titles of EUVD, Microsoft and GitHub go through `headline`. EUVD's text was also cut at 160 in `fetch_source._euvd_row`, so the title is made from the whole description now.
- **The 30 cut rows cannot be made again.** Only the cut text is stored, and the CVE list had no record of them at the last read. `vuln.py titles` changed 0 titles. They heal when their source changes the record.
- `tools/merge_state.py`: a title made again on one side keeps its place when the other side has a later `mod` and did not touch the title. The record's own new title still wins. Both orders tested.
- A row that the old code wrote new on `main`, or whose title really changed there, still needs `vuln.py titles` after the merge.
- `docs/vulnerability-layer.md`: the command, what counts as a tag, the mark of a cut title. `titles` stands in the head of `tools/vuln.py`.
- For the commander, `docs/pipeline.md` line 1215: "As the record writes it, without tags, with its comparison signs, at most 120 characters. A longer one ends after a whole word with "…"".
- For the commander, `CLAUDE.md`, the row of the vulnerability stream: `\| titles` after `watch`. The prompts need nothing, no fire runs it.
- Tests: `test_vuln_feeds` 31/31, `test_merge_state` 18/18, `test_vuln_rows` 63/63, `test_vuln` 127/127, `test_vuln_known` 32/32, `test_check_run` 110/110, `test_prompt_commands` 8/8. Both checks exit 0.

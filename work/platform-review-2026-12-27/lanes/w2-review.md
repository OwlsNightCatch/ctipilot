# Lane w2-review: cold review of Wave 2 (v4.165)

Base `cce7d452a`. Reviewed on 2026-12-27, about 11:45 to 12:00 local time, on a tree that still moved. Skill used: `engineering:code-review`. Nothing outside this file was changed. The diff was read before the lane reports.

**Not reviewed:** `check_word_budget` and its helpers in `tools/check_run.py`, with their test (another builder was on them, last write 11:47). `site/build.py` and `site/test_build.py` changed at 11:49 for D18 (the "bulk access" sentence). I read that change once, after the rest.

## Fix before ship

### 1. The fetch call that item 20 of the audit prints can never satisfy the tool

`tools/fire_changes.py:112`, `prompts/quality-audit.md:180`.

The tool prints `git fetch --shallow-since=<day before> origin`. Git reads a date without a time as that day at the current time of day. The audit starts at 14:05Z, so the call for a window from 12-20 fetches from 12-19 14:05Z on. No commit lies between that moment and 12-20 00:00Z, so the oldest commit in the clone is still later than the start, and the tool says INCOMPLETE and exits 3 again.

- Reproduced in a scratch repository: the printed call was run three times, exit 3 each time.
- On this repository the gap holds 0 non-merge commits before each of the audit Sundays 12-06, 12-13 and 12-20.
- The prompt says "run the call it prints, then repeat", so an unattended audit has no way out that the text names.
- `tools/test_fire_changes.py:139` compares the printed text and never runs it.

Fix: print a full UTC time and a wider margin, for example `(start - 7 days)` as `%Y-%m-%dT%H:%M:%SZ`. With that one-line change in a copy the same case exits 0. Let the test run the printed call. In the prompt, write "repeat once, and if it still exits 3 review what is listed and say so in the report".

### 2. A suspected attack has no honest form

`prompts/cti-run.md:626`, `.claude/agents/cti-verification.md:177`, `prompts/check-run-fixes.md:49`, `tools/check_run.py:4722`, `docs/adr/0065` (Decision).

These say that a source that "states or **suspects**" an attack makes the entry an `incident`. PD-11 (c) (`cti-run.md:91`), `docs/pipeline.md`, the entry template and the contract say "states". The two rules differ, and the wider one leads into a FAIL: an `incident` with an empty `techniques[]` passes only when it is `routine`, in the home region and tagged with the sector `public-sector`. I ran the gate on a telecom outage in Switzerland with a suspected attack: FAIL as `notable` and as `routine`. The fire then has to invent a technique or drop the item, which is what brief item 2.1 rules out.

Fix: use "states" in all five places. While an attack is only suspected, the entry stays an `outage`, and its text says who suspects it and as of when. Record 0065 is not on `main` yet, so its sentence can still be corrected.

### 3. The CHANGELOG and one document miss what was added late

- `prompts/CHANGELOG.md` (4.165) does not name the D18 change to `robots.txt` and `llms.txt`, or the changed `word-budget` rule for entries of an earlier fire. Its opening says "nine points" and "sixteen decisions", and `decisions.md` now holds D17 and D18.
- `site/README.md:394` describes `robots.txt` without the new comment line.

## Notes

4. **The exception for rule-made advisories is missing from step 3a.** `prompts/cti-run.md:577` says that on an older entry an update "in every other case" carries no line. `prompts/computed-advisory.md:11` allows an `action` line at any age. The tool, the gate and the verifier follow the second. Add half a sentence to 3a. No effect while the public profile names no product.
5. **`withdrawn` is refused when only the task moved.** A fix reissued under the same number, with `fixed` left as it was and a new action, gets "change kind `withdrawn` is not in this record's diff, which supports none" (tried with the test fixture). The way through is to note the reissue in `cves[].fixed`, and only a test comment says so. Add it to the `withdrawn` bullet at `cti-run.md:579`.
6. **Record 0068 speaks for the operator.** "Until then it runs unattended, and the operator accepts that" (`docs/adr/0068…md:17`) is the reading in `decisions.md` D7, not the quoted words. Records 0065, 0067, 0069 and 0070 mark such readings as the session's. Do the same here.
7. **A list without a reader.** `tools/window_review.py:249` still prints the analyses over their bound, up to its cap, to every audit. The prompt no longer mentions the section, and D4 removes the queue that supports trimming. Remove it.
8. **Reader issues are cut before the source.** `tools/reader_issues.py` prints 600 characters (the contract's number). The form puts "Which source shows it?" last, so a long description hides the link the audit has to check. No option prints the rest. Raise the limit or move the source field up.
9. **"Security tab" is unproven.** `.github/ISSUE_TEMPLATE/site-feedback.yml:8` sends security reports there. The repository has no `SECURITY.md`, and my query whether private reporting is on failed in the sandbox (TLS). Check the setting, or drop the sentence.
10. **An outage that later proves to be an attack** returns to the feed after 30 days only if its priority rises. This follows from 0067. Record 0065 could say so.

## The three points of extra care

**Prompt bodies.** Apart from 2 and 4 I found no new paragraph that contradicts an older one. The trim, the bound on rewritten parts and the promise of a message are gone from every prompt and agent definition I searched. The commands quoted in the new text exist, and `test_prompt_commands.py` passes. Growth: `cti-run.md` 175,431 to 177,017 bytes, `quality-audit.md` 80,287 to 80,971. The outage rule stands in five places, each read by a different agent or at a different step. I would not cut it.

**Records.** `tools/adr.py check`: 70 records, 0 problems. No older record is touched, and the README gains six rows only. The operator's words in all six match `decisions.md`. The counts I re-ran agree: 25 fire commits since 2026-10-01, 15 fires that touched a tool or a hook. Open: finding 2 (0065) and note 6 (0068).

**CLAUDE.md.** Six places changed, each tied to D4, D6, D7, D8 or a tool of this wave. `site/` and `.claude/hooks/` in § Self-evolution go further than the word "tools" in D7, but brief item 2.4 asks for it. No hard invariant is weakened, and no `ORG-PROFILE` block is touched (`compose_prompts.py --check`: in sync).

## Clean

`tools/entry_record.py` (age rule, 30 days included, older runs spared), `tools/publish_run.py`, `tools/run_summary.py`, `tools/legacy_review.py`, `config/`, `site/content_model.py`, `site/reader_view.py`, `site/stix_model.py`, `site/taxonomy.yaml`, `site/threat_landscape.py`, the feedback links in `site/build.py`, the memory files, and the other documents. No entry, run record or retrospective is in the diff. I saw no key, IOC, dated model id or analytics figure. The new em dashes stand in heading forms the files already use.

## Tests I ran, keys blanked

| Suite | Result |
|---|---|
| `test_check_run.py` | 103/103, with the unfinished `check_word_budget` in the tree |
| `test_entry_record.py` | 43/43 |
| `test_publish_run.py` | 36/36 |
| `test_run_summary.py` | 17/17 |
| `test_fire_changes.py` | 5/5 (does not cover finding 1) |
| `test_reader_issues.py` | 7/7 |
| `test_legacy_review.py`, `test_window_review.py`, `test_word_budget.py` | 3/3, 9/9, 11/11 |
| `test_prompt_commands.py`, `test_adr.py`, `test_fork_sync.py` | 8/8, 12/12, 29/29 |
| `site/test_build.py`, `site/test_exports_guidance.py` | all passed, 46/46 |

Not run: `check_run.py --all`, `site/build.py`, the browser check, a live read of the issues. I did not repeat the 60-day replay behind "19 of 51": the test holds its result as a table, not the replay itself.

**Verdict: ship after fixes (1, 2 and 3), and after someone has read the finished `check_word_budget`.**

## Addendum: `check_word_budget`, `_longer_than_published` and their test

Read cold after the builder finished. `python3 tools/test_check_run.py`: 103/103, keys blanked.

**Can the comparison fail?** I found no case that raises a false warning or stops the gate.

- `_fire_refs` takes `base.sha`, the merge base with `origin/main`, or `HEAD` when git knows neither. In a real depth-1 clone of this repository the merge base resolved. Without one, `HEAD` still holds the published text until the fire commits.
- A new entry of the fire is judged whole and never compared.
- When no published copy can be read, only the record's own section is judged, and the check still prints "within the budget". It fails open. Tried: 600 added words, no message.
- The gate run again after the merge compares the entry with itself, so it only judges the section.

**Does a past run raise anything new?** No. I replayed the two fires since v4.159 that updated entries, each against the parent of its commit: 2026-12-26 (8 updated, 0 in scope) and 2026-12-27 (3 updated, 1 in scope). Both PASS. The check does not run under `--all`.

**Notes, none blocks**

11. **A necessary correction can still end in a WARN.** `tools/check_run.py`, `_longer_than_published`: any growth of a part above 1.25 times its bound warns. Replacing "8.0.3" with "8.0.3 on the 8.0 branch only" in a 365-word analysis warned for 5 words. The wrong statement has to be corrected where it stands and the published text may not be cut, so sometimes nothing is left to shorten. Today no entry in scope is above 1.25 times a bound (12 entries, one part in the margin), so no fire meets it yet. Suggested: a NOTE up to 12 words of growth, the tolerance `changelog-fields` already uses.
12. **An over-long citation label slips through when it replaces another one.** `fresh` compares lengths with `reader_words`, which counts a citation as 0 words, so any label that went away excuses the new one. Tried: added, the 15-word label warns. Put in place of a short label, it does not. Fix: compare labels by `len(label.split())`.

13. **Two texts miss the new rule.** `docs/pipeline.md:1810` (and § The word budget) still says that any part above 1.25 times its bound warns. On an entry of an earlier fire only what the record made longer does. The CHANGELOG entry 4.165 does not name it either (part of finding 3).

**Verdict on this part: ship.** Findings 1 to 3 above were not checked again.

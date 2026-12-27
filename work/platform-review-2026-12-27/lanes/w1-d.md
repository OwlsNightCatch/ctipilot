# Lane w1-d: what the fires cost (item 1.5)

## Result

All three defects are settled. The nine reports are attached. The digest prints a cost line for each of the nine runs since 2026-12-20 with the operator's figure beside the estimate.

| Measure | Before | After |
|---|---|---|
| Runs since 2026-12-20 with a cost line | 8 of 9 | 9 of 9 |
| Runs since 2026-12-20 with the operator's figure | 0 of 9 | 9 of 9 |
| Retrospectives with a `usage.json` on disk but no usage in the facts | 1 of 28 | 0 of 28 |
| `cost_usd` read from the "Estimated cost" format | no | yes |

## The three defects

1. **The report parser.** It looked for "Cost" with a capital C. It now reads "Cost:" and "Estimated cost:", and an amount with a thousands comma.
2. **The missing usage of 2026-12-26.** The retrospective was written at 06:14:52Z and the usage was measured at 06:15:01Z. So the template already existed when `publish_run.py close` ran. `close` called `retro.py template`, which found the file and stopped. `retro.py check` was silent because it exempts `usage` from the drift test. Two changes:
   - `retro.py template` on an existing retrospective adds the measured usage when the facts have none. It touches nothing else and still exits 2. `close` needs no change.
   - `retro.py check` reports a missing usage as drift, which the full gate shows as a warning. A later measurement that differs is still no drift.
3. **Haiku calls. Decision: not priced.** The price table has no Haiku row, and a price would change nothing. The Haiku calls are not in the transcripts that `session_usage.py` reads. The nine runs recorded 810 to 8,040 uncached input tokens each, against 0.38 to 1.4 M Haiku input tokens in the app. What is missing is the token count, and it exists only in the operator's report. The docstring of `tools/session_usage.py` now says so. The part of the bill that Haiku can explain is small: the app's Opus and Sonnet tokens at the table's prices leave 0.30 to 1.79 USD a run. That is 1 to 3 percent, computed from the app's rounded numbers. The rest of the 2 to 5 percent gap is Opus and Sonnet tokens that the app counts and the measurement did not hold, probably the calls after `close`. That cause is not proven.

## One defect found on the way

`retro.py usage` re-emitted the whole frontmatter, which reflowed the agents' own suggestions (17 to 51 lines removed and rewritten per file). The meaning was unchanged, but a retrospective's answers are not to be rewritten. Both writers now insert only their own block. The first attempt had touched all nine files. They were restored with `git checkout -- <path>`, one path each, after a check that they differed from HEAD only by the usage blocks. The final diff of the nine files removes 0 lines.

`retro.py refresh` still re-emits the whole frontmatter. It was not changed.

## Files

- `tools/retro.py`, `tools/test_retro.py` (4 new tests)
- `tools/session_usage.py` (docstring only)
- the nine retrospectives of 2026-12-20 to 2026-12-27: `usage.operator` in each, `facts.usage` in 2026-12-26

## Tests

- `python3 tools/test_retro.py`: 18/18 passed
- `python3 tools/test_session_usage.py`: 9/9 passed
- `python3 tools/test_publish_run.py`: 34/34 passed
- `python3 tools/retro.py check --all`: no warning, no failure
- `python3 tools/test_prompt_commands.py`: 6/7. See below.

## For other files (not edited)

- `docs/operating.md` § Cost and `docs/pipeline.md` (the `usage.operator` sentence) could say that the digest prints the operator's figure beside the estimate.
- `/ops/` (`site/build.py`, the reader of `facts.usage`) shows the estimate only. It does not read `usage.operator`.
- `tools/test_prompt_commands.py` fails one test on this machine, and not because of this lane. Python 3.13.3 prints `(choose from first, post-fix)` without quotes, and `_BAD_VALUE_RE` (line 210) expects a quote. Replace its last group `(?: \(choose from '([^']*)')?` with `(?: \(choose from '?([^',)]*))?`. Tried in memory only: 7/7 passed.

## The cost lines

`JINA_API_KEYS= JINA_API_KEY= python3 tools/retro.py digest --since 2026-12-20`:

```
- 2026-12-20T0355Z-intel (intel, v4.146): $27.81 est, operator's report $28.98 (estimate 4% lower), 664 calls, 90.8M cache reads, main 179 calls peaking at 303K, costliest sub-agent S1 $2.26, 1 new + 3 updated entries, $6.95 an entry, $0.40 a first-pass claim (70), verifier 6 iteration(s) after a first pass of 3 truth + 4 editorial finding(s) (10 advisory), 2 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-20T1406Z-audit (audit, v4.148): $202.29 est, operator's report $209.78 (estimate 4% lower), 4020 calls, 688.5M cache reads, main 1156 calls peaking at 303K, costliest sub-agent truth-TE $11.61, 2 new + 48 updated entries, $4.05 an entry, $0.45 a first-pass claim (448), verifier 3 iteration(s) after a first pass of 40 truth + 19 editorial finding(s) (56 advisory), 30 compaction(s), main's heaviest read: Read: /root/.claude/projects/-home-user-ctipilot/a950938a-3836-54e6-8ce9-d4e33048281e/tool
- 2026-12-21T0355Z-intel (intel, v4.149): $16.83 est, operator's report $17.48 (estimate 4% lower), 405 calls, 50.7M cache reads, main 108 calls peaking at 299K, costliest sub-agent S4 $1.81, 1 new + 3 updated entries, $4.21 an entry, $0.30 a first-pass claim (57), verifier 4 iteration(s) after a first pass of 2 truth + 3 editorial finding(s) (5 advisory), 1 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-22T0355Z-intel (intel, v4.150): $27.91 est, operator's report $29.51 (estimate 5% lower), 668 calls, 98.0M cache reads, main 149 calls peaking at 303K, costliest sub-agent S1 $3.89, 5 new + 4 updated entries, $3.10 an entry, $0.23 a first-pass claim (121), verifier 3 iteration(s) after a first pass of 11 truth + 6 editorial finding(s) (9 advisory), 3 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-23T0355Z-intel (intel, v4.151): $57.87 est, operator's report $59.01 (estimate 2% lower), 1202 calls, 237.0M cache reads, main 218 calls peaking at 755K, costliest sub-agent S1 $5.69, 8 new + 9 updated entries, $3.40 an entry, $0.27 a first-pass claim (213), verifier 6 iteration(s) after a first pass of 29 truth + 22 editorial finding(s) (17 advisory), main past 450K uncompacted: does `.claude/settings.json` modelSettings name the fire's model?, main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-24T0355Z-intel (intel, v4.152): $50.84 est, operator's report $53.10 (estimate 4% lower), 1149 calls, 171.7M cache reads, main 259 calls peaking at 303K, costliest sub-agent S1 $5.66, 9 new + 9 updated entries, $2.82 an entry, $0.20 a first-pass claim (249), verifier 4 iteration(s) after a first pass of 43 truth + 18 editorial finding(s) (23 advisory), 8 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-25T0355Z-intel (intel, v4.153): $36.7 est, operator's report $38.83 (estimate 5% lower), 848 calls, 121.2M cache reads, main 211 calls peaking at 303K, costliest sub-agent S1 $3.58, 10 new + 5 updated entries, $2.45 an entry, $0.21 a first-pass claim (171), verifier 4 iteration(s) after a first pass of 23 truth + 20 editorial finding(s) (18 advisory), 6 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-26T0355Z-intel (intel, v4.160): $60.75 est, operator's report $62.77 (estimate 3% lower), 1427 calls, 188.9M cache reads, main 260 calls peaking at 303K, costliest sub-agent S3 $3.34, 8 new + 8 updated entries, $3.80 an entry, $0.26 a first-pass claim (235), verifier 8 iteration(s) after a first pass of 18 truth + 29 editorial finding(s) (15 advisory), 6 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
- 2026-12-27T0355Z-intel (intel, v4.163): $24.1 est, operator's report $25.46 (estimate 5% lower), 555 calls, 79.8M cache reads, main 166 calls peaking at 300K, costliest sub-agent S4 $3.48, 4 new + 3 updated entries, $3.44 an entry, $0.21 a first-pass claim (115), verifier 4 iteration(s) after a first pass of 5 truth + 12 editorial finding(s) (11 advisory), 3 compaction(s), main's heaviest read: Read: /home/user/ctipilot/prompts/cti-run.md
```

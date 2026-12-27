# Lane w1-c: a fix logged as applied is shown with the text that stands now (item 1.4)

## What changed

- `tools/claim_ledger.py`: `judge_fixes` compares the ledger a finding was written on with the ledger now. It gives each finding logged `applied` the text that stands (`now:`) and, where the fix may not have been made, a `CHECK`. `delta_lines` prints both in the verifier brief. `fix_lines` prints them to the main agent.
- The `--role post-fix` and `--role fix-check` calls print the lines, flagged ones first, then up to 12 others. `work/<run-id>/deltas.iter<N>.txt` holds the full list. A fix-check that finds no changed claim prints them too. That is the case where an unmade fix would be published without another reader.
- A brief that exists is still kept, with everything added by hand. The delta lines the tool wrote are now written anew, and a delta line edited by hand stays, so a second ledger call after a late fix gives the verifier the current text. Before, the stale line stayed.
- `_snapshot_claims` also returns the entry, the surface and the urls of a claim.
- `tools/test_claim_ledger.py`: eight new tests. The 12-26 Rocket case is the first, with its text inline because `work/` is pruned.
- `prompts/cti-run.md` Phase 5.7, rule 9 of the sweep list. Replaced: "The fix is in the file: one `grep -nF` call finds the new wording of every fix you record as `applied`." New: "The fix is in the file: the next pass's ledger call prints the fixes you logged `applied` beside the text that stands now, every doubtful one first and marked `CHECK`, the full list in `deltas.iter<N>.txt`. Make each `CHECK` fix or see that it sits in another sentence, then run the gate and the same ledger call again before the spawn." The brief explains `now:` and `CHECK` itself, so `prompts/verification.md` and the verifier definition need no edit.
- `retros/dispositions/platform-review-2026-12-27.yaml`: `2026-12-24T0355Z-intel` R3 adopted, ref v4.164.

## The two signs behind CHECK

1. The claim reads word for word as before and cites the same pages.
2. The log names a date that no sentence of the entry carries.

**The Rocket sentence did change.** "Rocket Software says" became "Rocket Software's updated notice says". The words the finding quoted still stood, and the date the log named was missing. Sign 1 alone does not catch the case. Sign 2 does.

**The literal rule was measured and not built.** "The quoted old text still stands" holds for 204 of 1,994 applied fixes, because many fixes add words to a sentence and leave the quoted part.

## Replay over December

Read only, on the claim snapshots, findings and decisions of each fire. 33 fires, 113 passes with a later ledger, 1,994 fixes logged applied.

| | Count |
|---|---|
| Sentence printed or its absence stated | 1,994 (before: 0) |
| Flagged `CHECK` | 74 (3.7%, about 2.2 per fire) |
| of these, claim unchanged | 70 |
| of these, named date missing | 4 |
| Printed to the main agent | median 3.4K characters per pass, at most 6.1K |

A search of the later passes' findings for wording such as "recorded as applied" gave four fixes that were not made or only partly made. Three are flagged: 12-11 iteration 2 no. 20, 12-24 iteration 1 no. 41, 12-26 iteration 1 no. 22. The fourth is missed: 12-25 iteration 1 no. 39, where the summary changed but lacked one of the facts the log named.

I read 20 of the 70 unchanged-claim flags. Two are the known cases above. Most of the others were made in another sentence, field or source. So `CHECK` is a question, and its wording says so.

## Limits

- The date sign was shaped on December's logs, and 1 of its 4 hits is a known unmade fix. No other month has the files to test it on.
- A fix to a citation label, a source date or a source record gets its text printed and no flag. A claim row does not hold the label.
- On an updated entry the ledger holds only the claims the fire changed. A finding on other text prints "no claim row held the quoted text: check the file".
- The replay reads decisions from `iterN.record.json`, because earlier fires kept no `remediation.iterN.txt`.

## Tests

- `python3 tools/test_claim_ledger.py`: 69/69 passed. Also passed: `test_claim`, `test_run_record`, `test_fire_review`, `test_verify_close`.
- A real `--iteration 8 --role post-fix` call on the 12-26 fire, in a scratch clone, printed the five fixes of iteration 7 and wrote the deltas into both briefs.
- `python3 tools/test_prompt_commands.py`: 8/8 passed, after another lane's fix to that test.

## Fix round after the cold review

All four points of `w1-review.md` on this file are fixed with a test each: month names, slash dates, the bounded print, and the order of words on an early exit. The figures above are from the replay after the fixes. The first version flagged 75: a clock time ("December 09:30") was read as 9 December.

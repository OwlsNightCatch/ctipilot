# Lane w1-review: cold review of Wave 1 (v4.164)

**Verdict: ship after fixes.** Nothing blocks the wave. Three small defects sit in `tools/claim_ledger.py`. No hard invariant is weakened, and no entry, run record, config, `CLAUDE.md` or workflow file is changed.

I read the whole diff before the lane reports. Skill: `engineering:code-review`.

## Fix before ship

1. **`tools/claim_ledger.py:2412`, `_MONTH_RE` reads ordinary words as months.** The pattern takes three letters and then any letters. "split into 3 separate sentences" gives 3 September, "2 decisions" gives 2 December, "4 novel flaws" gives 4 November. Proven: that first log on a fix that was made returns "CHECK: the log names 3 September, no sentence of the entry does". My December replay hit it zero times, but fires write such logs freely.
   Fix: full names or the three-letter form only, then a word boundary, for example `(Jan|Feb|...)(?:uary|ruary|...)?\b\.?`. Test with "3 separate sentences".
2. **`tools/claim_ledger.py:2433` and `:2516`, a slash date gives a false and empty flag.** `_named_days` adds both readings of `22/12/2026`. The impossible one, month 22, is never in the text, so it counts as missing. The message filter then drops it. Proven: a log "dated 22/12/2026" on a text with "22 December" returns "CHECK: the log names , no sentence of the entry does". `05/06/2026` is flagged the same way on its second reading.
   Fix: drop pairs with a month above 12, and treat the two readings of one slash date as one date that is present when either reading is. Test both.
3. **`tools/claim_ledger.py:3007` to `:3012`, the list for the main agent has no cap.** It comes last in the output. In my replay the median pass prints 4.1K characters, the largest 32.2K (audit 12-20, iteration 1, 109 fixes) and 24.0K (fire 12-24, iteration 1). The verifier briefs carry the same lines again, and rule 9 asks for a second call. A tool result that is too long is saved to a file with a short preview, so the `CHECK` lines at the end can be missed. The harness did that to a 58 KB result of mine. I did not measure its threshold.
   Fix: print every flagged line, then unflagged ones up to a cap, and write the full list to a file. `UNPLACED_SHOWN` in the same function is the pattern. Change rule 9 and the CHANGELOG if "prints every fix" is then no longer true.

## Notes

4. **`tools/claim_ledger.py:3062`, two orders in one message.** A fix-check with no changed claim prints "publish on the early exit (no spawn, no iteration)" and then "make the fix ... before the spawn". This is the case where an unmade fix would be published. Rule 5 (`prompts/cti-run.md:841`) says to publish, rule 9 says to make the fix. Suggest: when a line is flagged, say "settle the CHECK lines first, then publish on the early exit".
5. **`tools/check_run.py:7105`, `auth: "none specified"` or `"none disclosed"` counts as no login.** `_AUTH_SILENT_RE` also misses "not specified", "not disclosed" and "unspecified". December has one "unspecified" and none of the others. Suggest adding `specified|disclosed|described` to both lists and `specified` to the `un` list.
6. **`tools/claim_ledger.py`, `write_briefs`, kept brief.** Any line that starts "- <n>. F<n> " is rewritten, also one the main agent wrote or edited by hand. Rare, and the docstring says that delta lines are written anew.
7. **The single-run gate of `2026-12-27T0355Z-intel` gains a `drop-reasons` WARN** (Apinizer), by lane w1-b's account. The record is immutable. `--all` does not run that check. An audit that gates this run alone will meet it.
8. **The WatchGuard question** (12-02) is arguable, as the lane says. One in three new questions is a small sample.
9. **`docs/pipeline.md:1449`** describes `usage.operator` and not that the digest prints it. Optional.
10. **`lanes/w1-e.md`** still says the Danfoss correction was written. The ledger is right. A reader of the lane file alone is misled.
11. **`wall_minutes: 27` on the 12-20 audit** is what the app's report says, not a parser error.

## Clean

- `tools/revision_watch.py`: 400 pages, 17 older entries joined, checked on the live store. The fragment and quiet-correction cases are tested.
- `tools/retro.py`, `tools/session_usage.py`: nine cost lines with the operator's figure, `retro.py check` prints no warning.
- `retros/`: 441 lines added, 0 removed. I read three of the nine files. The disposition file has the usual shape.
- `entities/registry.yaml`: valid tombstone. The old key had no relations, and no entry names it in `entities[]`.
- `prompts/`: the four banners match the CHANGELOG head, the replaced texts are named, 984 and 283 lines hold.
- `.claude/agents/cti-research.md`, the memory file, `README.md`, `site/README.md` and `docs/`: they match the workflow files (hours, triggers, threshold). No link points at a removed patch section.
- `tools/test_prompt_commands.py`, `tools/test_check_run.py`, `tools/test_retro.py`, `tools/test_revision_watch.py`.
- No key, analytics value, IOC, dated model id in new prose, or semicolon in the documents. The one em dash is the CHANGELOG heading's fixed form.

## Tests run, keys blanked

check_run 98/98, claim_ledger 66/66, prompt_commands 8/8, retro 18/18, revision_watch 41/41, session_usage 9/9, publish_run 34/34, plan_sweep 64/64, adr 12/12. `compose_prompts.py --check` in sync, `adr.py check` 0 problems.

## Not checked

- `check_run.py --all` and the site build (the gate agent runs them).
- The count of 23 to 26 drop questions, and 1,994 fixes with 75 flags. My replay read only passes with a `remediation.iter<N>.txt` and both ledgers: 1,258 fixes, 45 flags, one of them a date flag (Rocket).

ship after fixes

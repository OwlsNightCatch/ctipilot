# Draft the report `docs/audits/2026-12-26-platform-review.md`

You draft a report for the operator of this repository. Work in `/home/user/ctipilot`. Write one file: `docs/audits/2026-12-26-platform-review.md`. Change nothing else, do not commit or push.

**What happened.** The architecture challenge of 2026-12-26 (`docs/audits/2026-12-26-architecture-challenge.md`) listed findings F1 to F12 and things to stop doing. The operator ordered: "Implement everything". A commander session built the surviving findings as release v4.163, with implementers on separate sets of files, a cold review of the whole diff and one fix round. Everything you need is on disk:

- `work/platform-review-2026-12-26/ledger.md`: the decision per finding and the log, including the operator's five answers.
- `work/platform-review-2026-12-26/contracts.md`: the operator's answers as built (C1 to C4, C3a).
- `work/platform-review-2026-12-26/impl/*.md`: one report per implementer (what shipped, the tests, the replay numbers, what was not built).
- `work/platform-review-2026-12-26/cold.md`: the cold review. `impl/F1.md`, `impl/F2.md` and `fixcheck.md`: the fix round and its check.
- `prompts/CHANGELOG.md`, entry v4.163, and `docs/adr/0054` to `0064`.
- `prompts/platform-review.md` § 9 says what such a report holds. Read it and follow it. Look at one earlier report under `docs/audits/` for the form.

**The reader** is the operator: a senior incident responder who runs this pipeline alone and reads the report on a phone, once, to learn what changed on their platform and what they must do. They did not watch the build.

**Contents, in this order:**
1. What shipped, in five to eight lines: the changes that a reader of the site or a fire will notice first.
2. A table per finding F1 to F12 and the stop list: decision (shipped, deferred, rejected, operator action), where it lives (file or record number), and the measured effect in one phrase with its number (replay counts, before and after). Numbers come from the implementers' reports. If two reports disagree, say so and give both.
3. The operator's five answers and what each changed, with the one fact they should know about the 30-day limit: since 2026-10-26 it returns 2 of the 17 corrections the first question named (60 days would return 6), and it is one constant, `CORRECTION_RETURN_DAYS` in `tools/entry_record.py`.
4. Tried and not shipped, with the reason (the second news engine, and anything an implementer marked "not built").
5. What the operator must do, as a numbered list with the place for each: the open items of `docs/operator-patches.md` (the fire-watch patch, the weekly `source-health.yml`, the `main` ruleset), look at the analytics dashboard after the deploy to see that views still arrive, an instance runs `python3 tools/vuln.py update` once after the pull, and the terms of the news feed that `news-search` uses (`impl/T2.md`, "For the operator").
6. What the next audits should watch (for item 16 of `prompts/quality-audit.md`): each new WARN and how often the replay says it will fire (`source-label`, `cvss-version`, the estate rule, the notification rows), the labelled-lines measurement that was deferred (F7), the numbers the challenge listed without a decision, and the first fires on v4.163 (does Phase 2 write the drops with reasons, does `--drops` run, does a critical finding leave a notification row).
7. Known limits: what the cold review did not check, what no test covers (`cold.md`, "Not checked", and the limits the implementers name).
8. A review line: who built, who reviewed, the gates and their result lines. Leave the gate lines as `@@GATES@@` and the commit as `@@COMMIT@@`. The commander fills them in.

**How to write it.** Plain sentences, present or past tense, one idea each. No em dashes, no semicolons. No praise and no adjectives that carry no fact. Every number has its source file in reach (name the report in brackets where it is not obvious). Do not copy a claim you cannot find in the files. Use the names a reader sees (file paths, check names, record numbers), never the internal labels of this build (set names such as "T4b" appear only in the review line). At most 170 lines.

Return at most 10 lines: the path, the line count, and anything in the sources that contradicted itself.

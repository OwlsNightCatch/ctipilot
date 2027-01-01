# Brief: review of stream `facts`

You review a change that another agent wrote, in the repo at
`/Users/galdor/Local/ctipilot`. You did not write it and you do not see its
author's reasoning: do not read `work/matchable-data-2026-12-28/done.facts.md`.
You change no file of the repo and no state. Scratch goes into one folder from
`mktemp -d "$TMPDIR/ctipilot-XXXXXX"`, and you delete nothing outside it. You
write one file, your report.

## What the change was asked to do

Read `work/matchable-data-2026-12-28/spawn.facts.md` (the implementer's brief),
`task.context.md`, `task.parts.md` § Part 1 and `decisions.md` D1 to D9 in the
same folder. Known since the brief was written: the decision record is now
`docs/adr/0084-the-facts-of-a-cve-stand-in-a-store-beside-the-rows.md` (main took
0082), so a text that still says 0082 for it is a known item, not a finding. The
coordinator approved one edit outside the brief: `state/cve_facts` in the staged
paths of `tools/publish_run.py`.

## The diff

Committed as `744102e0e`, then merged with `main`. Read it with:

```
git show 744102e0e --stat
git diff f218f53cb HEAD -- tools/vuln.py tools/vuln_engine.py tools/vuln_feeds.py tools/vuln_history.py \
  tools/vuln_rows.py tools/vuln_sources.py tools/vuln_stream.py tools/vuln_facts.py tools/merge_state.py \
  tools/publish_run.py tools/test_publish_run.py tools/test_vuln.py tools/test_vuln_rows.py \
  tools/test_vuln_feeds.py tools/fixtures/vuln docs/vulnerability-layer.md docs/adr/0084-*.md
```

and the section on vulnerability rows of `docs/pipeline.md` (`git diff f218f53cb
HEAD -- docs/pipeline.md`, the hunks about facts). That diff also holds a few
changes that `main` made in the same files: the weekly audit, not this stream.
Another agent edits `tools/check_run.py`, `tools/word_budget.py`,
`tools/claim_ledger.py`, `prompts/` and `.claude/agents/` in this tree right now:
not yours to review, and do not stash, reset or switch anything.

## What to check

1. **Every point of the brief and every decision D1 to D9:** built, built as
   decided, or missing.
2. **Only from now on.** No row file and no `ROW_KEYS` changed. Prove with a run in
   scratch (copy the state you need, or use the tool's own fixtures and `replay`):
   an old row that changes for its own reasons leaves the facts store untouched; a
   row created by the new code gets a line; a second run with no change writes
   nothing; a row write never depends on the facts file (make the facts file
   unreadable, too large, or a line of it damaged, and see that the rows are
   still written).
3. **Only what a source states.** Take twenty real records of different shapes
   from the local cache of the CVE list (find where `tools/vuln_sources.py` keeps
   it; do not fetch) and compare the facts line with the raw record by hand: every
   score with its vector and who gave it, every CPE string and package name as
   written, every range, `default`, `fixed_versions`, `ranges_complete` by the
   rules of D6. Look for anything built, converted or guessed, and for anything a
   record states that the line drops without saying so. Check `vendor_id` and
   `product_id`: only where the naming code returns exactly one.
4. **Try to break it:** a record with 300 products, one with 300 ranges, one with
   300 CPE names (is the cut marked on the line and on the product, and is a cut
   CPE list visible to a consumer?); a malformed record; `affected` that is not a
   list; a version that is a number, null, a very long string, a string with a
   newline or control characters; a CPE that is not a CPE; a package URL with
   credentials in it; an address that is not http or https; a vector that does
   not match its version; two scores of the same version from two containers; a
   record without any container; a KEV listing whose details change without a new
   listing; a KEV listing that is removed (is there one `weaker` event, dated,
   with its reason, and only one on a second run?).
5. **The merge.** Two branches change the same line, add different lines, one
   side has a damaged line: the result is the same bytes whichever side is ours.
   `python3 tools/merge_state.py resolve` handles a conflict on a facts file.
   Which code runs when a fire that started before this change merges after it,
   and can the new history event or the new folder make that merge fail? Check
   the claim against `.github/workflows/auto-merge-claude.yml` and
   `tools/publish_run.py`.
6. **The history.** A `weaker` event on a CVE that no rule ever raised: what do
   `tools/vuln_history.py`, `python3 tools/vuln.py history <CVE>` and `status`
   print, and what would `site/cve_history.py` make of such a line (read it, do
   not change it)? Does decision record 0050 still describe what the history
   holds, and does 0084 say what changed?
7. **Text from outside.** Every new string has a length bound and a pattern. Find
   one that does not.
8. **Size.** The mean and the largest line over a sample of real records, and the
   largest day. Compare with `docs/measurements/2026-12-28-matchable-data-size.md`
   and the budget in `plan.md` (300 MB for the store at 12 months, 16 MiB a file).
9. **The record and the docs:** 0084 is filled, with numbers that have a source,
   alternatives and a reopen condition. `docs/pipeline.md` and
   `docs/vulnerability-layer.md` say what a line holds, what `unstated` and
   `ranges_complete` mean, and that a row without a line says nothing. Plain short
   sentences, no em dash, no commercial product named as a tool.
10. **What still does not know the store:** search tools, docs, `CLAUDE.md`, the
    workflows and the prune and check tools for lists of state paths that should
    name `state/cve_facts/` and do not.

## Commands

```
python3 tools/test_vuln.py; python3 tools/test_vuln_rows.py; python3 tools/test_vuln_feeds.py; python3 tools/test_vuln_known.py
python3 tools/merge_state.py --selftest; python3 tools/test_publish_run.py; python3 tools/test_fork_sync.py
python3 tools/adr.py check; python3 tools/vuln.py check
git status --short -- state entries runs retros     # must print nothing
```

## What you report

Write `work/matchable-data-2026-12-28/review.facts.md`: findings ordered by
severity, each with file and line, what you did to see it and what would fix it.
Separate "must fix before this lands" from "should fix" and "note". Then the table
of the break attempts with what happened, the twenty records with what you
compared, and the last lines of each command. Return at most 350 words: the
must-fix findings and your verdict.

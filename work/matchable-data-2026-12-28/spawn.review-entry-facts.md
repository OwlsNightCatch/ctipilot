# Brief: review of stream `entry-facts`

You review a change that another agent wrote, in the repo at
`/Users/galdor/Local/ctipilot`. You did not write it and you do not see its
author's reasoning: do not read `work/matchable-data-2026-12-28/done.entry-facts.md`.
You change no file of the repo and no state. Scratch goes into one folder from
`mktemp -d "$TMPDIR/ctipilot-XXXXXX"`, and you delete nothing outside it. You
write one file, your report. Another agent has uncommitted changes under `site/`
(not `site/content_model.py`): not yours to review, and do not stash, reset or
switch anything.

## What the change was asked to do

Read `work/matchable-data-2026-12-28/spawn.entry-facts.md` (the implementer's
brief), `task.context.md`, `task.parts.md` § Part 2 and § Part 3, and
`decisions.md` D10 to D12 in the same folder.

## The diff

One commit, `7319f8aa2`. It also carries three sections of `docs/pipeline.md` that
belong to other streams (the facts store under "Vulnerability rows", the
Detection list in `hunts.json`): not yours.

```
git show 7319f8aa2 --stat
git show 7319f8aa2 -- prompts/ .claude/agents/ site/content_model.py tools/ docs/pipeline.md .claude/memory/
```

## What to check

1. **Every point of the brief and D10 to D12:** built, built as decided, or
   missing.
2. **Only from now on.** No entry on file fails, warns or reads differently, and
   no claim id moves: prove it over the whole store with the tools of the parent
   commit (`git show 7319f8aa2^:<file>` into scratch) against this tree, for the
   gate, the ledger, `entry_record.py outline` and `lookup.py --json`. An update of
   an older entry is never asked for the keys. What decides "new": one constant
   in the gate and one in the tool, held in step by a test?
3. **Real version strings.** The implementer made a version "that is words" FAIL.
   Collect at least sixty version strings as vendors write them from the entries
   on file (`affected` and `fixed` of `cves[]`) and from `state/cves/` rows:
   letters and suffixes, builds, trains, dates, parentheses, a leading `v`, a
   release name with a space, a hotfix or patch level, a wildcard. Run each
   through the shape check. A real version that FAILs is a must-fix, because a
   fire would be blocked or would bend the version to pass. Say what a fire should
   do with a range that a page states only in words.
4. **Silent data loss.** A YAML number as a version (`42.10`, `1.0`, `010`, `1e3`,
   a date-like `2024-06-01`, `true`, `null`) FAILs in the content model, so the
   site build sees it too. Both ends on one range FAIL. `ranges_complete: true`
   with no range FAILs. A product that is not one of `affected_products[]` FAILs.
5. **A claim without a source.** A version in the new keys that stands on no cited
   page: what does the gate say, and at what level? Is the verifier told to check
   the keys against the cited advisory, and that a range may not rest on the CVE
   record (record 0055)? Can a row pass with ranges that contradict its own
   `affected` text?
6. **Product summaries.** The gate on a record with `summary_source`; a summary
   written by this fire without it; the 35 words; an address that is not http or
   https; no record on file fails or warns. `tools/sync_products.py` keeps the new
   key through a sync (run it in scratch on a copy of the registry, never on the
   repo's). The verifier gets the summary as a claim with its page. The worker's
   row and `tools/findings_close.py`. No backfill: only a product of a new entry
   of this fire, only a record without a summary. Try to make a fire rewrite an
   existing summary and see what stops it.
7. **The prompts, read as a fire would.** `python3 tools/prompt_section.py cti-run
   "<heading>"` for each section the commit touched, `prompts/entry-template.md`,
   `prompts/rule-admitted.md`, `prompts/computed-advisory.md`, both agent
   definitions, `prompts/quality-audit.md`. Do the texts say one thing? Is any
   rule stated twice with different words, or added beside a sentence it should
   have replaced? Count the words the run prompt grew by. Banner v4.172 in every
   bannered prompt, a changelog entry that names what it replaces, no release tag
   in prompt text, `compose_prompts.py --check` in sync.
8. **The rules of the task:** tool neutral (no commercial product, vendor schema
   or query language in code, docs, examples, tests: the examples must use
   invented names), no presence check, no TLP, additive (no key renamed or
   removed), nothing under `entries/`, `runs/`, `retros/`, `state/` and no record
   of `entities/registry.yaml` changed.
9. **A decision record.** The implementer wrote none. Read `docs/adr/README.md`
   and say whether one is owed, and for what.

## Commands

```
python3 tools/test_check_run.py; python3 tools/test_claim_ledger.py; python3 tools/test_entry_record.py
python3 tools/test_sync_products.py; python3 tools/test_findings_close.py; python3 tools/test_lookup.py
python3 tools/compose_prompts.py --check; python3 tools/test_prompt_commands.py; python3 tools/adr.py check
git status --short -- state entries runs retros entities    # must print nothing
```

## What you report

Write `work/matchable-data-2026-12-28/review.entry-facts.md`: findings ordered by
severity, each with file and line, what you did to see it and what would fix it.
Separate "must fix before this lands" from "should fix" and "note". Then the table
of version strings with the result of each, and the last lines of each command.
Return at most 300 words: the must-fix findings and your verdict.

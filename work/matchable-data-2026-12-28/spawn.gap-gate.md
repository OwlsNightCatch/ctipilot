# Brief: gap analysis of the gate, the entry schema and the registry (step 1b, read only)

Read `work/matchable-data-2026-12-28/task.context.md` first, then `task.parts.md`
§ Parts 2, 3 and 5. You change nothing in the repo except your report file. You
may run `python3 tools/check_run.py --all` (read only) and tests.
`tools/check_run.py` has 8,411 lines and `docs/pipeline.md` 1,958: read them by
search and by section, never whole.

## Goal

The coordinator plans three changes to entries created from now on: structured
version ranges in `cves[]` (Part 2), a `summary` for every product an entry names
(Part 3), and a Detection part that is a list of items in a fixed form with
optional code (Part 5). Existing entries never change and must keep passing the
gate unchanged. He needs facts with file and line to brief implementers.

## Read

`docs/pipeline.md` (the entry schema, `cves[]`, `affected_products[]`, the entity
registry, the body contract), `tools/check_run.py` (the checks on `cves[]`, on the
labelled lines, on indicators and rule code, on word bounds, on closed sources),
`tools/entry_record.py` (how fields change after publication),
`tools/sync_products.py` and its test, `entities/registry.yaml` (the `product:`
records only: search, the file is large), `config/product-names.yaml`,
`tools/vuln_names.py`, `tools/lookup.py` (how it reads `cves[]`), `site/
content_model.py` (how an entry is parsed), and the decision records 0001, 0008,
0011, 0013, 0016, 0043, 0048, 0066.

## Questions to answer, each with file and line

1. **The schema of `cves[]`.** Every key an entry may carry per CVE today, which
   are required, how the gate validates them, whether unknown keys fail or warn,
   and what `affected` and `fixed` look like in three recent entries (quote them).
   How `schema` on an entry is used and whether a gate check can tell an entry
   created after a given day or version from an older one (`discovered_at`,
   `run_id`, `prompt_version` of the run, `schema`). Propose the cleanest cut for
   "checked only on entries created after the change".
2. **The Detection line.** Every check on `**Detection:**` today: presence, form,
   the telemetry class, word bounds (how words are counted, whether fenced code
   counts), and the checks that would fire on a fenced code block or a Sigma rule
   in the body today (the indicator and rule code patterns, with the regexes).
   Count over `entries/2026-12-*`: entries with a Detection line, with a list
   under it, with every item in the form "Class: sign". List the telemetry classes
   that entries use today with their frequency (normalize case), as the base for a
   short controlled list.
3. **Indicator checks.** How the gate finds hashes, addresses, domains and other
   indicators today, and whether those checks would also read inside a fenced
   block. What is needed so that code in the detection part is checked for
   indicators at least as strictly as prose.
4. **A structural check for detection code.** Which parsers the repo has without a
   new dependency (a YAML parser: which one, pinned where). What a structural
   check of a Sigma rule could verify with it (required keys `title`, `logsource`,
   `detection`, `condition`, that the condition names only defined selections).
   Whether any Sigma or rule tooling exists in the repo or its requirements.
5. **Products.** How a `product:` record is created (`sync_products.py`: from
   what, when, what it preserves), the shape of a record with a `summary` (quote
   the six that have one, with how they cite their source), how the gate checks a
   registry record, how `affected_products[]` of an entry is written and resolved
   to a key, and who may edit a `product:` record during a fire (the prompt
   section or tool). Where a 35 word bound and a required source for a new
   summary could be checked.
6. **Entries without a CVE.** How many entries have no `cves[]`, whether each has
   `affected_products[]`, and whether those resolve to `product:` keys.
7. **Changes after publication.** If a later fire adds structured ranges or
   detection code to an entry it updates, what `tools/entry_record.py` requires
   (`fields`, record types). The rule is no backfill, but an update of a new entry
   must work.
8. **The gate baseline.** The last lines of `python3 tools/check_run.py --all`
   today (warn and fail counts), its run time, and how its own tests are run
   (`tools/test_check_run*.py`?).
9. **`docs/pipeline.md`.** The headings of the sections that the three changes
   would edit, with line numbers.
10. **Anything in the task context that is wrong** against the repo at HEAD.

## What you write and return

Write the full answers to `work/matchable-data-2026-12-28/report.gap-gate.md`, as
long as the facts need. Add at the end the smallest design you would choose for
the schema and gate side of Parts 2, 3 and 5 (key names, where code lives in the
body, the controlled list of telemetry classes, the cut for new entries), the
files it touches and its risks. Return at most 400 words: the findings that change
the plan, and your recommended design in a few lines.

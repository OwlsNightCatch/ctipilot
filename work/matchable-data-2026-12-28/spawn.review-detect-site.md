# Brief: review of stream `detect-site`, and of gate and build in step

You review a change that other agents wrote, in the repo at
`/Users/galdor/Local/ctipilot`. You did not write it and you do not see its
authors' reasoning: do not read `work/matchable-data-2026-12-28/done.detect-site.md`
or `done.detect.md`. You change no file of the repo and no state. Scratch goes
into one folder from `mktemp -d "$TMPDIR/ctipilot-XXXXXX"`, and you delete nothing
outside it. You write one file, your report. Other agents edit `tools/`,
`prompts/` and `site/` in this tree right now: do not stash, reset or switch
anything, and do not build or test in the working tree. Export the commit under
review into scratch with `git archive 4a334f443 | tar -x -C <scratch>/tree` (the
export has no `.git`: where a tool needs one, say so) and run every build and
command there.

## What the change was asked to do

Read `work/matchable-data-2026-12-28/spawn.detect-site.md` (the implementer's
brief), `task.context.md`, `task.parts.md` § Part 5, and `decisions.md` D13 to
D18 and D31 to D33 in the same folder. `prompts/entry-template.md` shows an item
with code, and `docs/adr/0083-...md` is the decision.

## The diff

```
git show 5485d2112 --stat
git show 5485d2112 -- site/ docs/ .claude/memory/design-system.md
git show 9ee68005e -- site/build_stops.py site/build.py site/test_build.py
git show 4a334f443 -- tools/check_run.py tools/test_check_run.py prompts/check-run-fixes.md
```

The last two are the gate's side of D32 (the gate refuses in code and in prose
what the build stops on): in the first, only the move of patterns into
`site/build_stops.py` is yours, and in the second only `_build_stops` and its
tests (the same commits carry other streams' work: the facts of a CVE on the
site, structured versions and product summaries).

## What to check

1. **Every point of the brief and D13 to D18, D31 to D33:** built, built as
   decided, or missing.
2. **Old output unchanged.** Build the site twice in scratch copies, once with the
   site files of `5485d2112^` and once with this tree's, over the whole store, and
   compare every file. Say what differs and why. No feed, STIX, MISP, CSV,
   `alerts.json` or `briefbook.json` byte may move for an entry on file, no id may
   move, and `TEXT_FORMAT_AT` stays.
3. **One reading.** The site and the gate split the Detection part with the same
   code. Find a text they read differently: a fence with an empty line, a fence
   with four backticks or tildes, a fence inside a list item's continuation, a
   fence that is never closed, an item after a fence, a nested list, a fence under
   the label line and not under an item, a tab-indented fence, Windows line ends.
4. **Text from outside reaches a page.** A code block holds text that a fire took
   from a web page. Build a fixture entry in a scratch repo (never under
   `entries/`) whose blocks and signs carry markup, a script tag, an attribute
   break, a closing `</code></pre>`, a `]]>`, an ampersand entity, a very long
   line, a control character, a right-to-left mark. Check the finding page,
   `/hunt/`, the page of a name, the feeds (RSS, Atom, JSON if present), the
   ticket text, STIX and MISP: escaped everywhere, valid XML and JSON, no inline
   script or style (record 0079).
5. **`hunts.json`:** `detection_items[]` exactly as D18 says, `license` only on a
   block taken from a source, `telemetry` a slug of the taxonomy, a record of an
   older entry unchanged. `site/data_keys.json` and the key test: an optional key
   is allowed, a key that is neither promised nor optional still fails.
6. **The words on a block (D16):** fixed, the same on the page and in the feed,
   from one function. No page claims a rule was tested.
7. **The cut:** a long Detection list folds whole items and never splits or counts
   code.
8. **Gate and build in step (D32).** For every pattern the build stops or warns
   on, a block that carries it is refused by the gate first. Try to find a block
   that passes `python3 tools/check_run.py`'s `detection-code` check and stops or
   warns the build. Then the same through an inline code span in prose of a new
   entry. A parity test exists and fails when the two drift.
9. **Determinism:** `python3 site/build.py` twice, and the second run writes
   nothing.
10. **The rules of the task:** tool neutral (no commercial product, vendor schema
    or query language in code, docs, tests or examples), no inline style or
    script, components and tokens of the design system, no em dash in text a
    reader sees, nothing under `entries/`, `runs/`, `retros/`, `state/` changed.

## Commands

```
python3 site/test_build.py; python3 site/test_components.py; python3 site/test_exports_guidance.py
python3 site/test_cve_pages.py; python3 tools/test_check_run.py; python3 tools/test_filled_profile.py
python3 tools/check_run.py --all   # one warning about the duration of the audit run 2026-12-27T1406Z is main's own
git status --short -- state entries runs retros    # must print nothing
```

## What you report

Write `work/matchable-data-2026-12-28/review.detect-site.md`: findings ordered by
severity, each with file and line, what you did to see it and what would fix it.
Separate "must fix before this lands" from "should fix" and "note". Then the table
of the break attempts with what happened, what the two builds differ in, and the
last lines of each command. Return at most 300 words: the must-fix findings and
your verdict.

# Brief: review of stream `site-rows`

You review a change that another agent wrote, in the repo at
`/Users/galdor/Local/ctipilot`. You did not write it and you do not see its
author's reasoning: do not read `work/matchable-data-2026-12-28/done.site-rows.md`.
You change no file of the repo and no state. Scratch goes into one folder from
`mktemp -d "$TMPDIR/ctipilot-XXXXXX"`, and you delete nothing outside it. You
write one file, your report. Another agent edits `tools/`, `prompts/`,
`.claude/agents/`, `site/content_model.py` and `docs/pipeline.md` in this tree
right now: not yours to review, and do not stash, reset or switch anything. You
run no command that writes pipeline state (`vuln.py stream`, `watch`, `update`).

## What the change was asked to do

Read `work/matchable-data-2026-12-28/spawn.site-rows.md` (the implementer's
brief), `task.context.md`, `task.parts.md` § Part 6 (the points "Data" and
"Site"), `decisions.md` D1 to D9, D22 and D26 to D30, and
`docs/adr/0084-the-facts-of-a-cve-stand-in-a-store-beside-the-rows.md`.

## The diff

```
git show 9ee68005e --stat
git show 9ee68005e -- site/cve_stream.py site/assets/js/vulns.js site/test_cve_pages.py site/test_vulns.js site/README.md
git show 9ee68005e -- site/build.py site/test_build.py   # also holds a move of patterns into site/build_stops.py: another stream's
```

## What to check

1. **Every point of the brief and D22:** built, built as decided, or missing.
2. **Row parts keep their bytes.** Build the site in scratch with the site files
   of `9ee68005e^` and with this tree's, over the real store (the facts store is
   empty there), and compare every file under `data/vulns/` and every page. Say
   what differs and why.
3. **A real facts store.** The store is empty on this branch, so the implementer
   proved everything on fixtures. Make one in a scratch copy of the repo: use the
   store's own code (`tools/vuln_facts.py`, find how its tests build lines from
   records) on a few hundred records of the local cache of the CVE list, for
   several days and at least one older month, without any network and without
   touching the repo's `state/`. Build the site on that copy. Check: every line of
   the store is in exactly one facts part, unchanged; each sha256 and byte size of
   the index is right for row parts and facts parts; `facts_since` is the earliest
   `seen` of a row with a line; a part stays under its size bound when a day is
   large (make one day large); the coverage statement says what `plan.md`
   § Coverage says.
4. **Determinism.** A second build writes nothing. A changed line changes its part
   and the index and nothing else. Does a sha256 in the index make the index
   churn in git or on the site when nothing changed?
5. **The page.** Run `site/assets/js/vulns.js` on your build with the test runner
   the implementer added (`site/test_vulns.js`) and by reading the script: a CVE
   with a line, one without, one before the first day, one whose part fails to
   load, one whose part's content does not match (a line of another id). Only the
   one part is fetched. The label "computed, not reviewed" stands.
6. **Text from outside.** Every string of a facts line is a source's text. Put
   markup, a script tag, an attribute break, a `javascript:` address, a data
   address, a very long string, control characters and a right-to-left mark into
   every field of a line (vendor, product, version, CPE, package, link, vector,
   who gave a score) and show what reaches the DOM and the JSON. The script may
   use no `innerHTML` with store text, and a link only with an http or https
   address. No inline script and no inline style on the page (record 0079).
7. **What a matcher can and cannot get.** Which rows' facts are on the site and
   which are only in the repo's store? Is that said in the index and the docs? How
   many files does a year of facts add (the site has a known problem at about
   20,000 files), and what does it cost in bytes by your own count from the
   store's measured line sizes in record 0084?
8. **The history state `weaker`** has words wherever the states are listed.
9. **The rules of the task:** additive (no key of `index.json` renamed or
   removed, no address changed), tool neutral, no em dash in text a reader sees,
   the design system's components and tokens, nothing under `entries/`, `runs/`,
   `retros/`, `state/` changed.

## Commands

```
python3 site/test_cve_pages.py; python3 site/test_build.py; python3 site/test_components.py
node site/test_vulns.js 2>&1 | tail -5     # if node is there; say if not
git status --short -- state entries runs retros    # must print nothing
```

A failure of a gate or tool test in a file the other agent is editing is not this
stream's: name it and go on.

## What you report

Write `work/matchable-data-2026-12-28/review.site-rows.md`: findings ordered by
severity, each with file and line, what you did to see it and what would fix it.
Separate "must fix before this lands" from "should fix" and "note". Then the table
of the break attempts with what happened, the numbers of point 7, and the last
lines of each command. Return at most 300 words: the must-fix findings and your
verdict.

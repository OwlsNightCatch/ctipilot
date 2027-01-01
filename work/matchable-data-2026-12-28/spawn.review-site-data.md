# Brief: review of stream `site-data`, and of the whole change as a matcher would read it

You review a change that another agent wrote, in the repo at
`/Users/galdor/Local/ctipilot`. You did not write it and you do not see its
author's reasoning: do not read `work/matchable-data-2026-12-28/done.site-data.md`.
You change no file of the repo and no state. Scratch goes into one folder from
`mktemp -d "$TMPDIR/ctipilot-XXXXXX"`, and you delete nothing outside it. You
write one file, your report. Do not stash, reset or switch anything, and do not
build or test in the working tree: export the commit under review with
`git archive <commit> | tar -x -C <scratch>/tree` and run every build and command
there. You run no command that writes pipeline state.

## What the change was asked to do

Read `work/matchable-data-2026-12-28/spawn.site-data.md` (the implementer's
brief), `task.context.md` (the goal and the operator's decisions), `task.parts.md`
§ Part 6, and `decisions.md` D10 to D12 and D22 to D41 (D38 is withdrawn).

## The diff

One commit, named in the message that started you. Read it with `git show <commit>
--stat` and `git show <commit> -- <paths>`.

## What to check

1. **Every point of the brief:** built, built as decided, or missing.
2. **Be the matcher.** You are the later project: you hold an inventory row
   (vendor, product, version, perhaps a CPE name or a package name) and you may
   read only what the site publishes and `docs/matching.md`. In scratch, build a
   store with a few entries that carry structured versions and a facts store of
   a few hundred lines from the local cache of the CVE list (the store's own
   code, no network, never the repo's `state/`), build the site, and write a
   matcher of at most sixty lines that follows the page literally. Try: an exact
   CPE, a package name, a product id with a version inside a range, on a bound,
   outside, a range with `last_affected`, an open range, a product with
   `ranges_complete: false`, a branch that has a fixed version and no range, a
   cut list, a CVE whose row is listed and whose facts are not, a CVE older than
   the window, a product named differently by two sources. Where did the page
   leave you guessing, where does a field not hold what the page promises, and
   where would two honest readers of the page write matchers that disagree?
   Every such point is a finding. This is the test of the whole task.
3. **The page against the data.** Every field `docs/matching.md` names exists in
   the built files with that name and meaning, and every field of the built
   files that a matcher needs is on the page. The coverage statement's numbers
   have a source. What the page says about version order is honest (no ordering
   is promised where none is given).
4. **Schemas.** Each schema accepts its built file and refuses one broken record
   per rule (make them). The checker uses the standard library only. A key that
   the schema does not know: allowed or refused, and is that said? The schemas
   are on the site under a stable address.
5. **Additive.** Compare a build of the parent commit with a build of this one,
   over the real store: no key, file or address renamed or removed, a file with
   an array at the top unchanged in shape, every page and data file of an entry
   on file what it was but for the additions the implementer names. List the
   differences.
6. **The finding page.** An entry with structured versions and a CVE with a facts
   line: ranges, fixed versions, scores, KEV and links shown, "computed, not
   reviewed" on what is computed, "incomplete" where it is. Hostile text in every
   new field (markup, a script tag, an attribute break, a `javascript:` address,
   control characters): escaped on the page, in `data/entries.json`, in the
   products file. No inline script and no inline style (record 0079).
7. **Determinism:** two builds, and the second writes nothing.
8. **Size:** each new file, the site before and after, and what `data/entries.json`
   costs in a year at the store's growth.
9. **Tool neutral.** Search the whole change, and the repo outside `entries/`,
   `runs/`, `retros/`, `state/`, `intel/` and `work/`, for a commercial product,
   a vendor schema or a query language used as a tool or an example, in code,
   docs, tests, examples and text a reader sees. Operator decision 5 allows open
   standards only (CVE Record Format 5, CVSS, CPE, PURL, SSVC, OSV style ranges,
   STIX, CSAF, Sigma).
10. **Not built on purpose:** no matcher in `tools/` or `site/`, no alert, no
    connector, no presence check, no TLP field. Say if you find one.

## Commands

In the exported tree:

```
python3 site/test_build.py; python3 site/test_components.py; python3 site/test_cve_pages.py
python3 site/test_exports_guidance.py; python3 tools/test_filled_profile.py; python3 tools/test_fork_sync.py
python3 site/build.py; python3 site/build.py     # the second run writes nothing
```

`tools/check_run.py --all` needs a git repository: say so if you cannot run it in
the export, and do not run it in the working tree.

## What you report

Write `work/matchable-data-2026-12-28/review.site-data.md`: findings ordered by
severity, each with file and line, what you did to see it and what would fix it.
Separate "must fix before this lands" from "should fix" and "note". Then your
matcher and the table of its cases with what happened, the differences of the two
builds, the sizes, and the last lines of each command. Return at most 350 words:
the must-fix findings, the answer to point 2 in three sentences, and your verdict.

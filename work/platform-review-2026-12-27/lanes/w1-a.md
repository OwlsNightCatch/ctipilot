# Lane w1-a: the revision watch names every entry that cites a changed page (item 1.2)

**Result.** A changed page now names every entry in the store that cites it, whatever the entry's age. The set of pages read is unchanged. The Danfoss case is a test. Today's store gains 17 entries, the review's count.

## What changed

`tools/revision_watch.py`
- `watched_pages`: a second pass at the end joins the citations of all entries to the pages the first pass chose. It adds no page and marks none as hot. A new optional argument `joined` collects what the pass added.
- A trailing slash is ignored when URLs are compared. The August Danfoss entry cites `dsa-2025-03-01` without the slash and the October one with it. A fragment is not ignored, because NCSC hub posts differ only in the fragment. Ignoring it would have joined 83 entries to pages they do not cite.
- `check`: a "dated" lead (the page's own date is newer than the entry) is still judged only on the entries that put the page on the watch. Without this, a quiet correction of an old entry could have hidden a lead that shows today.
- `render`: the S1 text says that old entries are named too and that each named entry is checked on its own. It points to the entry file, because `coverage_lookup.py check` prints an entry outside the window as one STORE line. The "dated" sentence is reworded to match.

`tools/test_revision_watch.py`: three new tests.
- The Danfoss case: both entries named, one page read.
- An older entry adds no page, makes none hot, and a fragment is a different page.
- An older entry's quiet correction hides no dated lead.

## Proof

- `python3 tools/test_revision_watch.py`: 41/41 passed (38 before). The new tests failed before the code change.
- `test_plan_sweep.py` 64/64, `test_retro.py` 17/17, `test_publish_run.py` 34/34, `test_fetch_source_marks.py` 9/9.
- `test_prompt_commands.py`: 6/7. The failing test lists commands of `run_record.py`, `vuln.py`, `retro.py`, `entry_record.py` and `fetch_source.py`, none of `revision_watch.py`. Each error reads `invalid choice: '3'`. Cause not investigated.

Replay on today's store (HEAD, 2026-12-27 09:00Z, 14 days): 400 pages before and after. 17 entries joined: 2 critical, 6 high, 9 notable. 2 of the 17 are migrated legacy entries (both nginx, May and June).

Replay of the 27 December fires that have a `revisions.json`, each against the `entries/` tree of the last commit before the fire began:

| Measure | Before | After |
|---|---|---|
| Fires whose page set, victim set or hot set differs | | 0 of 27 |
| Changed pages the fires reported | 459 | 459 |
| Changed pages that name an older entry too | 0 | 14 |
| Extra entry names on those pages | 0 | 16 |

The fire of 2026-12-23 gains exactly one name: the August Danfoss entry on DSA-2026-12-01.

**Limits of the replay.** It runs today's page patterns for every fire, before and after. The page totals equal the recorded ones only for 12-26 and 12-27. Earlier fires recorded fewer pages. The changed pages are the ones each fire recorded, nothing was fetched again. The replay wrote only to `$TMPDIR`.

## Limits of the change

- An old entry is reached only while another entry keeps the page on the watch. The review counts 426 of 486 critical and high entries outside the watch.
- S1 may return more `update-of:` items: 16 more names to check over 27 fires.

## For other files (not edited)

1. `prompts/quality-audit.md` item 15. Replace `its entry was past the 14-day activity bound` with `no entry inside the 14-day activity bound cites the page (a changed page names every entry that cites it, whatever its age)`.
2. `docs/architecture.md` § What the revision watch does, a new bullet after the first: `- A changed page names every entry that cites it, whatever the entry's age. Older entries add no page to the reading.`
3. `.claude/agents/cti-research.md` line 67, optional. Replace ``Triage each on those lines and the entry (`coverage_lookup.py check <run-id> <url>` prints it)`` with ``Triage each on those lines and every entry named under it (`coverage_lookup.py check <run-id> <url>` prints them, an older one as one STORE line: read its file)``. The slice text already says this.
4. `prompts/cti-run.md` needs no change: the slice text carries the instruction.

No decision record under `docs/adr/` covers the watch's scope. The memory file `decision-2026-12-06-revision-watch-scope.md` has no § Reopen when, and its rule (do not widen `LIVING_RE`) is kept.

**Skills.** `engineering:testing-strategy`. `engineering:debug` was not needed.

**Confidence.** High.

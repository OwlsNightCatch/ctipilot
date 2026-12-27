# Lane w1-a: revision watch names every entry that cites a changed page (item 1.2)

Read `work/platform-review-2026-12-27/spawn.common.md` first.

**Goal and why.** `tools/revision_watch.py` reports a changed vendor page only for entries active in the last 14 days. So a page that changed under an August entry (Danfoss: the page now names fixed software 5.5.2) was never reported. Add a second pass at the end of `watched_pages` that names every entry in the store citing a watched page, whatever its age. It reads no extra page: it only joins the pages already fetched against all entries' citations.

**Where to look.** `work/platform-review-2026-12-27/review/pipeline.md` § "T1. Danfoss" (lines 7 to 42). `python3 tools/revision_watch.py --help`. `docs/adr/` record on the revision watch scope and `.claude/memory/decision-2026-12-06-revision-watch-scope.md` (read § Reopen when before you change the scope).

**Scope.** `tools/revision_watch.py` and its test file under `tools/` (find it, likely `tools/test_revision_watch.py`). Nothing else. If a prompt sentence must change to tell a fire about the new output, give the exact sentence in your return.

**Done when.** The Danfoss case is a test. A replay on today's store names 17 more entries (the review's count: check it, and say what you get and why if it differs). A fire's call count does not rise.

**Skills.** `engineering:testing-strategy` before you write tests. `engineering:debug` if a test fails for a reason you do not see at once.

**Output.** `lanes/w1-a.md`, return as the common brief says.

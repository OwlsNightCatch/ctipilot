# Lane w4-fix: what the cold sweep found

A fresh agent that built nothing swept the redesigned site: `work/platform-review-2026-12-27/site-sweep2.md`, 51 rows (13 "ship", 28 "fix", 10 "note"). Read it whole, with its notes on what was wrongly removed. The wave ships when every row is closed.

You work in the main checkout `/Users/galdor/Local/ctipilot` on the branch that is checked out, on top of the security lane's changes to the site (read `lanes/w6-site.md` first, so that you undo none of them). Nobody else edits the site while you work. Do not commit, do not push.

## The rule

Every row gets fixed at its cause, in shared code where the cause is shared, with a test that fails before the fix (a build test, a component test, or a check in `site/browser_check.js` where only a browser can see it). Test a row before you fix it: the sweep read an earlier build, and a row may be gone. Then write its state into `site-sweep2.md` (a column "State": closed with the test, gone with the reason, or open with one sentence on why).

## The commander's rulings

- **S-001** (a filter from the address shows as on but filters nothing): the script reads `aria-pressed`, the one state a chip has. Check every script for a second reader of `.on` or another retired class. A browser check: open `/?k=vulnerability`, reload, go back.
- **S-002**: a link to a search is named as a search ("Search the KEV catalogue"), and says "listed" only where the record says so.
- **S-003, S-004**: an entity page shows the tasks of its own newest finding, and "Newest first" orders by news (the finding's day and its updates), never by a correction. A correction never reads as "Changed".
- **S-005** (D20: "The page should be simple and self explanatory on what it is and how it works."): the first screen of the live page says in one sentence what this is and for whom, and that it is a demo setup, from `config/branding.yaml` (no literal in `build.py`, and an instance with an empty `demo_note` shows none). One sentence, not a block. The site's name shows in the phone header.
- **S-006**: print keeps the AI notice and the site's name and address.
- **S-007, S-029, S-047**: one way to count on ATT&CK (sub-techniques count into their technique, said once), and every number carries its name.
- **S-008**: the archive names the most urgent finding of the day as the brief of that day shows it.
- **S-009**: one time for a run on every page.
- **S-010, S-044**: the site states no schedule. "Next one expected" goes, and so do "at regular times" and words like it. The operator runs the routines at will.
- **S-011**: "Published so far" is the number of findings the site holds, and a second number is named for what it is or left out.
- **S-012**: a rule shows its plain description from `config/vulnerability-rules.yaml`, never its key. If a rule has no such text, tell me which.
- **S-013**: a dropped CVE says in reader words why it was left out (the reason of the decision). The agent's own note stands one level down, in a closed block that says whose words it is. A product name comes from the record: find where "Bangladesh GeoServer" was made. If the cause is in `tools/` (the row's name), fix it there with a test and say so in your return.
- **S-042**: Operations counts research runs and audits. The 21 runs of the retired weekly routine stay in the list of runs with their label, out of the leading sentence.
- **Wrongly removed, restore:** findings of a name in order of news (S-004), the other names of an actor near the top of its page, and findings 3 to 5 of a threat model row one level down (a closed block or a link that opens them, which also closes S-031: "98 findings" must lead to them).
- **S-016, S-017**: no page scrolls sideways at 360 px. `page_audit.js` should have caught 13 px: find why it did not and close that gap in the audit.
- **S-046**: 44 px is the rule, 41 and 43 are not.
- The ten notes: fix each where the cause is plain. S-043, S-045, S-048, S-050: one clearer wording each.

Also: `work/platform-review-2026-12-27/shots.js` uses old selectors for the states `home-filter`, `menu` and `home-returning`, so their pictures do not show the state. Fix the selectors. Remove from its table the six kinds whose pages are gone.

## Rules

- All relevant information stays. No em dash and no semicolon in text the site writes. No site-identity literal in `site/build.py`. Nothing from the analytics.
- No redirect, no code for an old state (D31).
- You cannot start a browser with Playwright. Use the browser pane on a local server of your own on port 8131 if your tools offer it, on `localhost` only, and stop the server yourself at the end with the process id you started (if the sandbox refuses that, say so in your return and nothing more). Keep `node --check` green on every script. The commander runs `browser_check.js`.
- Skills: `frontend-design`, `design:ux-copy`, `design:accessibility-review`, `engineering:testing-strategy`. Say which you used.

## Checks before you return (keys blanked)

`python3 site/build.py` without a warning, `python3 site/test_build.py`, `site/test_components.py`, `site/test_cve_pages.py`, `site/test_exports_guidance.py`, `python3 tools/test_filled_profile.py`, `python3 tools/test_fork_sync.py`, `node site/test_track.js`.

## Return

`lanes/w4-fix.md` and at most 25 lines: rows closed, gone and open with the count, what you restored, what you changed outside `site/`, what the commander must look at in a browser, confidence.

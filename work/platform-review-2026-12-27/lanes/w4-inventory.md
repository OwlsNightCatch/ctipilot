# Lane w4-inventory: report

2026-12-27. Nothing outside `work/platform-review-2026-12-27/` was changed.

## Written

- `inventory.md`: 40 kinds of real pages and 7 kinds of redirect stubs, each with writer, way in, search state, job and proposal. Then the judgement per kind, old addresses, files that are not HTML, the explaining texts (D20), search (D21) and the page writers as technical debt.
- `shots.js`: the screenshot script, 55 rows, 223 pictures.

## Method

- One full build of the working tree at 13:27 into a private folder (`build.OUT` set from outside, no file changed), exit 0, 393.5 MiB, 11,550 HTML files. `site/_site/` was being rebuilt by another lane at that time, so it could not be used.
- A script parsed every page. The rows of the inventory add up to the 11,550 files.
- The build asked for `api.github.com` (star count) and the sandbox refused it. The build does without.

## Tested

- `node --check shots.js`: passes. `--list` on `site/_site`: all 55 addresses exist.
- The whole round of 223 pictures ran against a stand-in for Playwright: exit 0, outside requests counted per page, long pages cut at 16,000 px, `index.json` written. With a planted request past the first lock the script exits 1 and counts it.
- **Not tested: a real browser.** Chromium did not start in the sandbox (it hung, no picture). So the clicks on menu, filter and search, the WebKit views and the size of the pictures are unproven. The launch now gives up after 60 seconds.

## To know

- The private build and my scratch folder vanished between 13:41 and 13:43, with the whole folder `/private/tmp/claude-501/s`, which also held folders of five other sessions. My only delete named three test folders of my own. I do not know what removed it. The measurements were complete, and the later checks ran on `site/_site/`.
- `site/build.py` changed again after the build (13:27 to 13:40). The line numbers of the functions I checked again were the same.
- Google's reasons, the look of the pages and the phone view of Graph and ATT&CK were not determined.

## Skills

`design:design-critique` (§ 2 of the inventory), `engineering:tech-debt` (§ 7).

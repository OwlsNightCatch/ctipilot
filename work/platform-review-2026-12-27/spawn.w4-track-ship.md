# Lane w4-track-ship: the tracker's gate ships ahead of the redesign

Read `spawn.common.md` and `spawn.w4-common.md` from the main checkout (`/Users/galdor/Local/ctipilot/work/platform-review-2026-12-27/`, read-only), then `lanes/w4-track.md` there (what the tracker lane built, file by file).

**You work in a git worktree of your own**, cut from the commit of Wave 3. The main checkout holds the tracker lane's finished work uncommitted, mixed in `site/build.py`, `site/test_build.py`, `site/browser_check.js` and `site/README.md` with the unfinished work of a redesign that another agent is doing right now. The operator wants the tracker part live today. **Your job: bring exactly the tracker lane's change into your worktree, complete and nothing else.** Never write in the main checkout.

**Skills:** `engineering:code-review` (on the diff you end with), `engineering:testing-strategy`.

## How

1. Copy whole, from the main checkout: `site/assets/js/track.js`, `site/test_track.js`. For `config/branding.yaml`, `site/branding_config.py`, `docs/analytics.md`, `docs/customization.md`: compare the main checkout's file with yours (`diff`). If every difference belongs to the tracker (the two switches, the texts on what is counted), take the file whole. If something else is in it, take only the tracker's part.
2. `site/build.py`, `site/test_build.py`, `site/browser_check.js`, `site/README.md`: the redesign is in these files too. Read `diff <your file> <main checkout's file>` hunk by hunk and take only the tracker's hunks: the tracker's tag with `data-domains` and `data-auto-track="false"` and the two switch attributes, the tag for `track.js`, `TRACK_EVENTS` and the build's check on event names and on a script that calls the tracker itself, the footer sentence, the reading of the two config values, the tests of all this, the `--tracker` proof and the tracker checks in `browser_check.js`, the README's part. Leave every hunk of the redesign (new stylesheet, components, shell, anything about a watch list, the star count, icons). When a tracker hunk leans on a redesign hunk, write the tracker's part so that it works on today's templates, and say so.
3. The lane report names three things for other files: one sentence in `README.md`, a short decision record for D12 and D18 (`python3 tools/adr.py new "<title>"`, it gets number 0076, then `adr.py index` and `check`. The operator's words are in `decisions.md` D12 and D18 in the main checkout: quote them. Nothing from any analytics report and no word on who visits the site goes into the record: the reason is the general one of `spawn.w4-common.md`), and lines for the prompt CHANGELOG. No prompt changes here, so write no CHANGELOG entry and bump no banner.
4. State in the docs and the record what ships now and what comes with the redesign: the gate, the page view and the event for a link that leaves the site ship now, and every such link reports the place `body` until the new templates mark the regions. The other six events are wired with the redesign.

## Checks, in your worktree

Keys blanked: `python3 site/build.py` (no warning, give the size line), `python3 site/test_build.py`, `python3 site/test_cve_pages.py`, `python3 site/test_exports_guidance.py`, `node site/test_track.js` if it runs alone, `python3 tools/test_filled_profile.py`, `python3 tools/test_fork_sync.py`, `python3 tools/adr.py check`, `python3 tools/check_run.py --all` (0 warn, 0 fail). No browser starts in your sandbox: the commander runs `node site/browser_check.js site/_site` and `--tracker` in your worktree. Open no page in a browser.

Then check the built pages by reading them: the tracker's tag on `site/_site/index.html` and on one entry page has `data-domains` with the host of `site_url`, `data-auto-track="false"`, its unchanged `integrity`, and `track.js` follows it. With `provider: "none"` set in a scratch copy of the config (never in the real file) no tag and no script reach a page: the tests cover it, say which.

## Return

At most 12 lines, the worktree's path first: every file changed, the hunks of the redesign you left out in one line each, anything of the tracker that leaned on the redesign, the checks, the size line. Commit nothing. Confidence. Skills used.

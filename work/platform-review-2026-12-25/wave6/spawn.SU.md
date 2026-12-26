# Owner SU: fixes from the visual reviews (everything under `site/`)

Read `work/platform-review-2026-12-25/wave6/common.md` first, then the reviews `wave6/RU1.md` (desktop: 4 broken, 10 major, 13 minor), `wave6/RU2.md` (phone and tablet: 3 broken, 9 major, 10 minor) and, when it exists, `wave6/RU3.md` (reference pages, consistency, accessibility: the commander tells you when it lands). Their screenshots are under `wave6/shots/RU1/`, `RU2/`, `RU3/`: look at them. Then `site/README.md`, `.claude/memory/ui-writing-style.md` and the site sections of `docs/customization.md`.

Your files (exclusive): everything under `site/`, with one exception: a second site owner builds new CVE pages later in new files (`site/cve_entities.py` and its test) and will hook them into `site/build.py` only after you report. So keep your report current with which parts of `site/build.py`, the stylesheet and the scripts you changed.

The operator: "It must be a world class threat intel plattform. It must be usable for mobile and desktop. Ensure best quality." and "Very concise and to the point information is absolutely crucial. Humans are very fast overloaded."

Do, test first where a test can hold it (`site/test_build.py`):
1. Every finding classed broken, in both reviews. Among them: "Copy for ticket" pastes a raw Python dict, the exploited flag on the wrong CVE (show the state per CVE, 54 entries mix exploited and other CVEs), search ranks source pages above findings and says "No match" for findings that exist, the phone filter panel is cut, the CVE index between 640 and 1,000 px, the unmarked "Details" fold.
2. Every major. Where two reviews disagree, the reader on a phone decides layout and the tired analyst decides order: product and headline first, then what changed, then the facts.
3. The minors that are cheap and safe. For each one you leave: one line why.
4. Weight: the landing page must not load data its view does not need (`timeline.json` for the 24 h view), and long indexes show a first set of rows and load more on demand, without losing find-in-page for what is shown, the address of any page, or a data key (`site/data_keys.json`, your test for that exists).

Rules: no site-identity literal in `site/build.py` (branding comes from `config/branding.yaml`). No existing address or data field is lost. No new feature that no finding asks for. Text on the site follows `.claude/memory/ui-writing-style.md`: plain, short, no em dashes. Never print "not affected", "safe" or "not exploited" from computed data. Both themes keep working. Check every change at 390 and 1440 pixels in a browser script that blocks every request that is not `127.0.0.1`.

A static server on port 8765 serves `site/_site` for reviewers: after a build of yours it serves the new files. At most one `python3 site/build.py` at a time (`pgrep -f site/build.py`), and build rarely: test with `python3 site/test_build.py` and its small repository first.

Proof at the end: `python3 site/test_build.py`, one full build without a warning, and before and after screenshots of the eight most visible fixes at 390 and 1440 into `wave6/shots/SU/` (PNG, each under 400 KB). Report `wave6/SU.md` as you go: each finding with fixed, not fixed and why. Commit nothing. Return at most 12 lines.

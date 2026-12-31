# Wave 4, the site: what every lane of this wave reads first

Read `spawn.common.md` before this page (the build's rules, the scratch rule, the return format). This page adds what holds for the site wave. The wave is built on branch `claude/steady-heron-w4s2`. The commander assigns the version when it ships: write no banner and no CHANGELOG entry, give him the lines. Commit nothing and push nothing: the commander does both.

## What the operator wants

`brief.md` § 6 is the wave. The operator's words are in `decisions.md`: D10, D15, D16 (the experience and the look "massively improved", "everything can change", every defect closed), D12 (seven reader events with a config switch), D13 ("since your last visit" as one divider), D18 (the tracker counts a page view only after a human signal), D20 (the page explains itself: what this is, how it works, that it is a demo setup any organization can configure), D21 (search engines index the site well), D25 (the reader's own watch list leaves the site), D26 (the GitHub star stays, written by the build), and on the mock of the redesign:

> "The mock redesigns look very good, keep them simple and professional but with all relevant information. Ensure that all features are tested and that every detail looks good."

So the direction is decided: `design-system.md` and the pages under `mock/` are what the site becomes. Simple and professional, nothing a responder needs removed, every feature covered by a test, every detail right. Read `design-system.md` whole before you touch a template, and open the mock page nearest to yours.

**Commander's rulings on the design lane's open points:** links are text colour with an underline. Hunt stands in the main row of the menu. Tasks stand before facts at both widths (`site/browser_check.js` changes with it). The icon comes from the header's mark, as real files. The AI notice cannot be closed and stands once a page. The star count is written by the build (D26), so no reader's browser asks GitHub and `api.github.com` leaves the pages' security policy. The filter of the live page is closed by default.

## What stays fixed

1. Every site name, tagline, colour of the identity and analytics value comes from `config/branding.yaml` through `site/branding_config.py` (`docs/customization.md`). Never a literal in `site/build.py`. A fork must be able to rebrand without touching code.
2. The site is static. No server, no account, no database. What a reader's browser remembers is one value (the time of the last visit) and the display choices, and nothing is sent.
3. The pages' security policy is never loosened: no inline script, no inline style, no new outside host. Text from an entry, a source or a record is escaped where it becomes HTML.
4. No IOC, no pipeline internals and nothing from the site's analytics appears on a page, in a doc, a test, a brief or a report. A reason given for the tracker's rules is the general one (an automated browser that runs scripts would otherwise be counted as a reader).
5. Writing: `.claude/memory/ui-writing-style.md` binds. No em dash and no semicolon anywhere a reader sees it. Short, plain sentences.
6. The data files and their keys (`site/data_keys.json`), the export formats, the STIX and MISP ids, and every published address keep working. A page that goes gets a redirect.
7. Without script every page shows its content and every link works.
8. The size counts: the build prints `site size`. Head, bar and footer are on about 6,900 pages, so a byte there costs 6.9 KB. Say what your change does to the size line.

## Looking at pages

- **Never open a built page in a browser that can reach the internet** until the commander says the tracker's gate is in (lane w4-track). Until then a view from a test would be counted.
- The commander takes pictures for you with every outside request blocked: `shots.js` in this folder (`node shots.js <site-dir> <out-dir> --only <kind,...>`, kinds from `--list`). No browser starts in your sandbox. Ask for pictures in your return or by message, naming the kinds. Pictures of the site before the redesign lie in the folder the spawn message names.
- The mock pages are plain files with no tracker: you may read them and open them in the app's browser pane.
- Once the gate is in: the app's browser pane on `http://localhost:8099/` (the preview server `ctipilot-site` of `.claude/launch.json` serves `site/_site`). Never another host.

## Build and tests

`JINA_API_KEYS= JINA_API_KEY= python3 site/build.py` (about a minute, no warning allowed, it prints the size line). `python3 site/test_build.py`, `python3 site/test_cve_pages.py`, `python3 site/test_exports_guidance.py`. `node site/browser_check.js site/_site` needs a browser: the commander runs it. When your change needs a new check there, write it and say so. `python3 tools/check_run.py --all --fast` must stay at 0 fail.

## Skills

Invoke the ones your lane's brief names, and name them in your return: `frontend-design:frontend-design`, `design:design-system`, `design:design-critique`, `design:accessibility-review`, `design:ux-copy`, `engineering:testing-strategy`, `engineering:code-review`, `engineering:debug`. Repository rules win over a skill's template.

## Return

Your lane report goes to `lanes/<lane>.md`. Return at most 20 lines: what changed, what the build's size line says before and after, the tests, what you could not see and need pictures of, every defect row of `site-defects.md` you closed (by number) and every new defect you found. Confidence. Skills used.

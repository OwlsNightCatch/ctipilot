# Lane w4-inventory: every kind of page the site writes, and the script that photographs them

Read `spawn.common.md` first (rules, sandbox, return format). Then `brief.md` § 6 (the site wave, all of it), `decisions.md` D10, D12, D13, D15, D16, D18, D20 and D21, and `review/site.md` (facts with `path:line`).

**You change nothing in the repository outside this folder.** Wave 3 is still being finished in `site/` and `tools/`. You read, you write `inventory.md` and one script in this folder, and your lane report `lanes/w4-inventory.md`.

**Skills you must invoke and name in your return:** `design:design-critique` for the judgement of each page kind, `engineering:tech-debt` for the list of page writers. Repository rules win over a skill's template.

## 1. The inventory: `inventory.md`

One table, one row per KIND of page (not per page), from two sources that must agree: the page writers of `site/build.py` (every function that writes an `index.html` or another reader-facing file, with `path:line`) and the built site `site/_site/` (the sitemap, and the folders that hold an `index.html`). Build the site first if `site/_site/` is missing: `JINA_API_KEYS= JINA_API_KEY= python3 site/build.py`.

Columns:
1. Kind and address pattern, with the number of pages of that kind.
2. The writer (`path:line`).
3. How a reader reaches it: which menu item, or which page links to it. Count it: find the links in the built HTML. "No menu, no link" is a finding.
4. `index` or `noindex`, in the sitemap or not (D21).
5. The page's job in one line, as a reader would say it. Where you cannot say it in one line, say so.
6. Proposed state, one of three (brief § 6 item 1): KEEP with its place in the navigation or the link from the page it belongs to, MERGE into a named page, REMOVE with a redirect. One clause of reason. The principle is "remove nothing a responder needs, when in doubt move it one level down".

Also list, under the table:
- Old addresses that end on the 404 page or on a redirect stub (retired briefs, weekly pages, `/live/`, `/cves/`, `/stream/`): which exist in the build, which are only linked from old pages or feeds.
- Reader-facing files that are not HTML (feeds, JSON, STIX, `llms.txt`, `robots.txt`, `sitemap.xml`, `security.txt`, per-entry Markdown): each with its writer and who links to it.
- For D21: which kinds are thin (median visible words per page under 150), and what share of the sitemap each kind is. Give numbers, and a proposal which kinds stay in the index. Note that the icon is a `data:` address and `/favicon.ico` is missing, that 189 sitemap addresses lack `lastmod`, and what a search result shows for the home page (title and description length).
- For D20: every place where the site explains itself (the about page, "How it works", the lines under page titles, the footer), with its length in words, so that the redesign can rewrite them in plain words.

## 2. The screenshot script: `shots.js` in this folder

A Node script with Playwright (installed globally, Chromium and WebKit). You write it, the commander runs it in a terminal, because a browser does not start in your sandbox. Check it with `node --check`.

- `node work/platform-review-2026-12-27/shots.js <site-dir> <out-dir> [--only <kind>]`: serves `<site-dir>` on a free `localhost` port itself (a static server in the script, no dependency), and aborts EVERY request whose host is not `localhost` or `127.0.0.1` (`page.route`), counting them. It prints that count per page at the end. No test view may reach the analytics.
- For each kind of page of your inventory one representative address (for entries three: a short one, a long one with a tall side column, one with a changelog), at 390 x 844 and 1440 x 900, dark and light (`colorScheme`), full page, as JPEG quality 60 so that the whole set stays under 5 MB if it can (print the total size). File names `<kind>-<width>-<scheme>.jpg`.
- Phone views also once in WebKit for the five most important kinds (live page, entry, vulnerabilities, threat model, menu open).
- It writes `<out-dir>/index.json`: per shot the address, the viewport, the page's scroll height in screens, the number of aborted outside requests, and console errors.
- The list of addresses lives at the top of the script as one table, so that the sweep after the redesign reuses it.

## Return

At most 25 lines: the number of kinds, how many have no way in, your proposed REMOVE and MERGE rows, the thin kinds with numbers, how to run the script, what you could not determine. Confidence. Skills used.

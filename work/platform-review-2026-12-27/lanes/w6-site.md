# Lane w6-site: security review, part 4, the site

2026-12-27, main checkout, branch `claude/steady-heron-w4s2`. Nothing is committed. The section for `docs/security.md` is `w6-site-section.md`. No workflow change was needed, so there is no patch.

**Result.** No text of the store ran as code on a page, before or after the fixes. The faults were gaps in the second line of defence, places that trusted a data file, and characters that could stop a build.

## How it was proved

- **Hostile build.** The small repository of `site/test_build.py`, with markup in each text field of entries, runs, records, registry, state and sources. Before the fixes: 541 pages, 45 with the text, none with active markup. The real site: 6,370 pages, none.
- **Browser pane, localhost only.** The hostile build with changed data files: graph, matrix, vulnerabilities, search, landing page, not-found page, a finding. With the old scripts the graph page made 2 `img` elements and the policy refused their handlers. With the new ones none.
- **The new policy on the real build.** Ten kinds of pages in the pane, the console had no refusal. A frame and an inline style that I added were refused.
- **Broken on purpose.** 16 protections were broken one at a time in a scratch copy. The tests failed for 14. The two without a test (the self-check's use of the new function, the escape of a data island) have one now, and it fails when they are broken again. The fixes in the page scripts (1 to 3) and the referrer (12) were not part of this.

## Blocks

None.

## Fixed

| # | Class | Where | What was wrong, and how it showed | Fix | Test |
|---|---|---|---|---|---|
| 1 | 2 | `site/assets/js/graph.js:297` | The address of a name from `data/graph.json` went into `href` without escaping. The build writes that file, so no outside text reached it | `esc` around it | `browser_check.js --hostile`, seen in the pane |
| 2 | 2 | `graph.js:168`, `attack.js:33` | `?sel=constructor` made the compare part of the matrix say that its names could not be loaded (seen) | Maps without a prototype | The same |
| 3 | 2 | `app.js:552` | `#%` in an address threw an error, and the scripts after it did not run (read) | Guarded | The same |
| 4 | 3 | `site/build.py:1954` | `default-src 'self'` and `base-uri 'self'` allowed more than any page uses | `default-src 'none'` with a name for each kind, `base-uri 'none'` | The whole policy as one list |
| 5 | 3, 7 | `build.py:11383`, `:11492` | The self-check knew inline scripts only. A handler, a style, a frame or a `javascript:` link would have been deployed | `active_markup` stops the build. About 4 s for 6,370 pages | Unit cases, and a page on disk |
| 6 | 1 | `build.py:1206` | A bare address in a text showed its own HTML as text on 5 pages | Put aside like other links, with `noopener noreferrer` | Unit case |
| 7 | 1, 5 | `build.py:1391` | Tables wrote a `style`, taken out later for entry pages and left in feed content | A class from the start | Unit case, the parser on each feed item |
| 8 | 5 | `build.py:5728` | Cells of `cves.csv` could start a formula. One real cell started with `@` | An apostrophe in front | Five cases |
| 9 | 5, 6 | `site/content_model.py:52` and the loaders in `cve_stream.py`, `cve_history.py`, `build.py` | Half a character (a lone surrogate) in a state file stopped the build. U+FFFE in a title broke four feeds. Direction characters reached pages. `tools/vuln_sources.py` cleans rows on the way in, the site did not | Taken out where the site loads text | Unit cases and the hostile build |
| 10 | 6 | `build.py:12325` | A run record with the id `..` would have been written over the landing page | Skipped with a message | In the hostile build |
| 11 | 6 | `build.py:410` | An id with a line break at its end passed the check | `fullmatch` | Unit case |
| 12 | 4 | `app.js:357`, `vulns.js:86` | The request for a data file carried the words of a search to the host as referrer | `referrerPolicy: 'strict-origin'` | A test reads both calls |

The tracker needed no fix: it leaves out the query of the address and of the referrer. `test_track.js` now has both cases with the real tracker. `browser_check.js` has the address case.

## The style message in WebKit

It is not a fault of the site. Playwright adds `<style>body {}</style>` before a screenshot, and only for WebKit (its `coreBundle.js`, `shouldToggleStyleSheetToSyncAnimations`). The policy refuses it. The five kinds that logged it are the five rows with `webkit: true` in `shots.js`. No page of the build holds an inline style. This was read in the code of Playwright, not run.

## Operator's steps

None for the site.

## Notes

- **For the commander, content.** A free-mail address stands in the run record `2026-10-21T1148Z-audit`, quoted from a source, and is on the site. I changed no content.
- `security.txt` expires on 2027-05-08, a fixed day in `build.py`. After it the file is not valid.
- The tracker sends the part of an address after `#` and the path of a page that does not exist.
- The host sees `?q=` when a page is opened or reloaded with it.
- `index.md` beside a finding is the source file and is not cleaned. The section says so.
- A symbolic link in a content folder could publish a file of the build machine. It needs write access.
- No header can be set on this host, so framing stays possible. A script against it is not worth its cost.

## Not looked at

- **`browser_check.js` was not run.** No browser starts here. Its new parts passed `node --check` only: the `--hostile` run, the policy message check on each page that `open` loads, and one tracker case.
- Firefox and WebKit.
- The live site, its real headers and its certificate.
- Readers of the STIX, MISP and feed files.
- `claude-security:claude-security` was not used: its scan needs a tool I do not have.

## Confidence

High for the build and the policy in Chromium. Medium for the scripts until the `--hostile` run has passed.

# Lane w4-defects: report

2026-12-27. Written: `site-defects.md` (245 rows) and this file. Nothing under `site/` was changed and no page was opened in a browser.

## Method

- All 55 kinds of `before/index.json` were looked at on contact sheets, at 390 and 1440 px. Every kind in dark at 390, all but five in light at 390 (the prompts list, a prompt, the prompt changelog and the two 404 pages were seen in dark only), every kind at least once at 1440, and the five WebKit pictures.
- A script read all 11,552 HTML files of the build of 16:12: attributes, nesting, ids, labels, headings, links and anchors, redirects, titles, descriptions, sitemap, words.
- A second script compared the classes of the stylesheet with the pages and the scripts, and a third computed the contrast of the colour tokens, also where a rule lowers the opacity.
- Each known finding of `review/site.md`, `inventory.md`, `lanes/w4-system.md` and `brief.md` § 6 was checked against this build. Where I only took it over, the row says "not counted again" or "not checked again", or its picture column names the review.

## To know

- **Two defects start outside `site/`.** `tools/vuln_rows.py:48` removes "<" from titles, so 1,079 stored titles have the pattern "= 1.7.1", which stands for "<= 1.7.1". Line 115 cuts titles at 120 characters. The rows in `state/cves/` keep the wrong text until they are read again.
- **Texts of entries, registry, decision records and source notes** cause some rows. The renderer can hide or map them. Changing an entry needs its changelog.
- `.st-out--yes` was named as dead and is still written by `site/cve_stream.py:597`.
- The 136 findings with a broken sentence are an upper bound: I counted the pattern in the source and read a few, not all.
- `site/build.py` was edited by another lane during the day. Lines are those of 16:17.

## Second pass: full-height pictures

The eight kinds cut after two screens (`threat-model`, `ops`, `trends`, `hunt`, `changes`, `about`, `entity-actor`, `entity-product`) were judged from `before-full/`. This gave 32 rows, D-246 to D-277. B7 (D-007) is confirmed.

## Not judged

Opened states and the page of a CVE that is only named have no picture. The list stands at the end of `site-defects.md`. The pictures stop at 16,000 px, so the last part of `threat-model` and `about` on the phone and of `hunt` on the desktop was not seen there.

Not checked: keyboard use, a screen reader, 200 % zoom, print, widths between 390 and 1440 px.

## Skills

`design:design-critique`, `design:accessibility-review`, `design:ux-copy`.

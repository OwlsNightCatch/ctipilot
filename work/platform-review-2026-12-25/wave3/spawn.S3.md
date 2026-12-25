# Owner S3: the reworked site (v4.159)

Repo root `/home/user/ctipilot`. Read, in this order: `work/platform-review-2026-12-25/wave3/common.md` (rules and the operator's words: ignore its "read-only" line, you are an implementer), `wave3/rulings.md` (decisions that override the reports), `wave3/U1.md` (the design, its requests and what of the prototype under `scratch/U1/` can be reused), the site requests S1 to S6 in `wave3/U2.md`. Look at the eight screenshots under `wave3/shots/`. Then `work/platform-review-2026-12-25/common-impl.md` for the working rules (file sets are exclusive, tests first, no commit).

Your exclusive files: everything under `site/` (`build.py`, `assets/**`, `test_build.py`, `README.md`, the helper modules). Other agents are editing `tools/` and `prompts/` at the same time. Report to `wave3/S3.md`.

## What to build

1. **The landing page** as designed: priority groups, the compact row, the change line for a returned entry, the quiet list of other changes, the Findings and Tasks tabs with tasks one click from the top, the 24 hour and 7 day windows next to the existing ones, filters, and the phone layout. The design's numbers are the target: about a third of today's visible words and screens.
2. **The entry page** as designed: header with last change and the facts, "Do now", what happened, the labelled lines, then folded full analysis, older updates as one list, sources as small numbers. It must work for all 1,300 existing entries from the structure they have: render-time only, no entry file changes. Write the fallbacks for entries that lack a part (no actions, no labelled lines, legacy entries) and test each.
3. **The update state** per ruling 1 and 2: read `updates[].change` when present, derive it for older records, and build `/changes/`. A site data file under `data/` carries it for consumers, and the existing `briefbook.json` keeps its shape (add fields, remove none).
4. **The long pages.** The sample CVE page is 50 phone screens. Apply the same row, fact header and folding to the CVE, product and entity pages so each leads with what matters and folds the rest. Do not redesign the graph, the ATT&CK views or the threat model page beyond making them consistent with the new components.
5. **Budget display** (U2's site requests): what the page shows first is what the budget protects. Nothing in the layout depends on an entry already meeting the new bounds.

## How

- Do not cut the old pages with regular expressions as the prototype did. Write the page functions properly and delete what they replace.
- Keep every URL, every `data/` file, search, filters, exports and the keyboard shortcuts. List them before you start and tick each off at the end with a test or a manual check.
- Site identity only from `config/branding.yaml`. No framework, no dependency, no external request. Accessible: headings in order, focus visible, the folds are real `details` elements or buttons with state, colour is never the only signal, contrast holds in the theme the site ships.
- Text in the interface is short and plain: no em dash, no semicolon, sentence case.
- Tests first for every new function. `python3 site/test_build.py` and one full `python3 site/build.py` with zero warnings. Then look at your result in Chromium at 1440 and 390 pixels on: the landing page at 24 hours and 7 days, a critical entry with updates, a routine entry, a legacy entry, a CVE page, an entity page, the changes page, the threat model page. Fix what looks wrong. Keep six final screenshots under `work/platform-review-2026-12-25/wave3/shots/final/` (PNG, device scale factor 2, each under 600 KB) and delete every other screenshot.
- Measure and report: visible words and screens above and in total for the landing page and three entry pages, before and after, desktop and phone. Build time and `briefbook.json` size before and after.

Return at most 25 lines: what shipped, the measurements, the kept-functions checklist result, tests, and anything you need from the tools or prompts owners.

## Added by the commander

- v4.158 is committed, the tree is clean. A fourth owner builds new files `tools/vuln*.py` and edits `config/org-profile.yaml` and `tools/compose_prompts.py`: not yours.
- Run every command that starts git under `timeout 120`, and never more than one full `site/build.py` or `check_run.py --all` at a time (the container has 16 GB for all agents).

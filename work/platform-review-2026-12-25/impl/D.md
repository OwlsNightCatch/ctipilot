# Fix set D: the site (first wave)

Files changed: `site/build.py`, `site/assets/js/brief.js`, `site/test_build.py`. Nothing else.

## L6 F3: critical first on the live page

**Feed.** `_live_timeline_html` sorts the rows inside one fire by priority, then latest activity. Fires still run newest first. The time label of a fire without a run record still comes from its latest activity, not from its first row. `brief.js` mirrors this with `byPriority`.

**Action items.** New `action_sort_key`: priority, then home-region lens, then latest activity. `render_action_items` uses it, `brief.js` mirrors it as `actionSortKey`. `entry_sort_key` is unchanged and still orders the day-page sections, the alarm and the page metadata.

**Side effect.** Day pages share `render_action_items`, so their § Action Items also leads with priority now.

**Tests.** New block "live page order": feed order across two fires, time label without a run record, task order, day-page section order unchanged. One check runs the real `brief.js` comparators under `node` and compares them with the server order. It prints `skip` where `node` is missing. The three order checks failed against the committed `build.py` and `brief.js` and pass now.

**Measured.** `scratch/D/replay.py` replays the old and new order over the 35-day window, each entry at its latest activity.

| | Before | After |
|---|---|---|
| Fires with rows out of priority order (39 with two or more rows) | 26 | 0 |
| Fires whose critical entry is not the first row (15 with one) | 9 | 0 |
| Fires with tasks out of priority order (26 with two or more entries carrying tasks) | 7 | 0 |
| 2026-12-25 feed rows (C critical, H high, n notable, r routine) | n r r r n n H n H n n H C C | C C H H H n n n n n n r r r |
| 2026-12-25 tasks | C C C H n C C H H n n n n | C C C C C H H H n n n n n |

Headless Chromium on the built page: the client-rendered feed and task list equal the server-rendered ones, the 48 h window keeps priority order inside each fire, no page error.

## L6 F2: labelled lines as JSON fields

Every `briefbook.json` entry carries `guidance: {exposure, detection, triage, takeaway, latest_update_takeaway: {at, md} | null}`, built by the same `_alert_guidance` as `alerts.json`. `briefbook_timeline` strips it. `llms.txt` and the `/feeds/` endpoint list name it. Three tests cover the field at notable priority, its absence from `timeline.json` and the `llms.txt` line.

Of 218 entries: takeaway 218, exposure 197, detection 182, triage 55, latest update takeaway 2.

| File | Before | After |
|---|---|---|
| `briefbook.json` | 4,803,309 bytes (907,518 gzipped) | 5,198,591 bytes (934,074 gzipped) |
| `timeline.json` | 1,205,885 bytes | byte-identical |

## Verification

- `python3 site/test_build.py`: exit 0, 993 checks pass.
- `python3 site/build.py`: 0 warnings. 1 min 46 s with a warm output tree. 2 min 10 s when the changed script hash rewrote 6,513 files. The baseline before the change was 1 min 47 s warm.
- Not run: `check_run.py --all`, per the common brief.

## For the prompts

No prompt text needs a change. No command line or flag changed.

## Changes needed in other files (not made)

`site/README.md` was not named in my brief, so I left it.

- `docs/pipeline.md` § Live brief (line 518): add "Inside one fire's block the highest priority leads, then the latest activity."
- `docs/pipeline.md` line 1231 on the timeline payload, `docs/architecture.md` lines 885 and 936: "without the card HTML" becomes "without the card HTML and the `guidance` lines".
- `docs/pipeline.md` line 1236: "lists the window's do-now tasks" becomes "lists the window's do-now tasks, highest priority first, then home region, then latest activity".
- `site/README.md` line 175: `timeline.json` also drops `guidance`. Line 177: add `guidance` to the `briefbook.json` fields.

## What the second wave needs to know about the build

Line numbers are as of this report.

**Pattern to copy: `/hunt/`.** A page plus its JSON twin from one payload.
1. Build the payload once in `main` beside `hunts = build_hunts(...)` (line 14403). `ref` is the build's reference time. `entries`, `registry` and `entries_by_id` are in scope there.
2. Render with `base_template(active_page=..., seo={"breadcrumb": ...})`, as `render_hunt_page` does (line 6806).
3. Emit with `emit_html("threat-map/", ..., lastmod=...)` beside the hunt call (line 14643). It writes the page. `index=False` keeps a page out of `sitemap.xml`.
4. Write the JSON with `atomic_write_text(OUT / "data" / "threat-map.json", ...)` in the `data/` block (line 14756 on). Unchanged content is skipped.

**Navigation has three lists.** `_subnav_html` (desktop), `_more_menu_links` (mobile drawer), and the landing's `pivots` tiles, whose counts come from `counts`. The tests check the first two for Hunt, so mirror those.

**Endpoint lists have three places.** `write_llms_txt`, `data_rows` in `render_feeds_page`, and the landing's `machine-line`. A test fixes the order of the main endpoints in `llms.txt`.

**Tables.** `<div class="data-wrap"><table class="data">` is the shared style and scrolls on a phone.

**CSP.** Scripts come only from the site itself. An inline script is blocked. A client-side filter goes into `app.js` and stays hidden until the script wires it, as `data-hunt-filter` does. Inline styles are allowed.

**Cache key.** `cachebust_value` hashes the script and style files. Touching one rewrites every page once and adds about 25 s to that build.

**From reading set B's model as it stands now.** `site/threat_map_model.py` sits beside `build.py`, so it imports like `content_model`.
- Pass the surface through `published_surface()`. It returns nothing unless the organization set `publish: true`.
- Pass `as_of` explicitly or accept the model's default, the latest dated fact in the store. Both are free of the wall clock.
- `export()` cuts the document to its published size and sets the `rows`, `ranked` and `new_names` keys. Use one export for both the page and the JSON so they cannot disagree.
- Pass the build's own `registry` and `ATTACK_TECHNIQUES` rather than letting the model load the ATT&CK file a second time. I did not check that `ATTACK_TECHNIQUES` has the shape the model expects.
- `cachebust_value` need not cover `product_classes.yaml`, because the page content itself changes with it.

# Wave 2: the threat map page

Files changed: `site/build.py`, `site/assets/css/styles.css`, `site/test_build.py`, `site/README.md`. No change to set B's files.

## What shipped

**Page and JSON.** `build_threat_map` makes one payload from `threat_map_model.export()`. `render_threat_map_page` and `data/threat-map.json` both read it. The page shows, in this order:
1. Four cards with the top five access vectors, actors and tools, techniques and product classes, each with its home-region count.
2. What is moving: rising, falling, and new names with one entry.
3. The audit's active pins with their reasons, only when there are any.
4. What the map does not know.
5. One table per ranking: weight, entries, here (and in sector), 28-day trend, access vectors with "n of m state none" for actors and product classes, last fact, five evidence links. Ten rows open, the rest folded.
6. How it is made: it ranks and never filters, the surface comes only from the organization's configuration, nothing is scanned.

**Off-map share.** The model has no such number, so the site calls `period()` of `tools/threat_map.py`: entries of the last 28 days against the top lists as they stood before them. On 2026-12-25: actors 17 of 24 (71 %), access vectors 6 of 96 (6 %), product classes 31 of 96 (32 %).

**Lists updated.** Desktop and mobile navigation, landing tiles, landing endpoint line, `/feeds/`, `llms.txt` (page and endpoint), sitemap.

**Privacy.** Unless `publish` is true:
- The map is built without the surface. On the real store the rows equal those of an empty profile. So the weights shown are the constituency's own, not raised ones, because raised ranks would tell what the organization runs.
- The JSON says only `surface: {configured: true, published: false}`. The page says a surface is configured and kept private.
- The comparison with an audit snapshot is left out, because the snapshot is ranked with the surface.
- A pin whose reason names a component, vendor, supplier, service or note keeps its line and loses its reason.

**`/about/`.** `render_static_doc` cuts the private block, so prompts, docs and the README are all covered. The build renders no agent definition. The markers count only when they stand alone on their line, so a document that names them keeps its text. A missing end marker drops the rest of that page. No prompt carries the markers today, and a text without the block passes through unchanged.

**`state/threat_map.json`.** Absent: no snapshot, no pins, no warning. Present: a "Since audit <date>" column and `rank_snapshot` per row, plus the pins. Broken JSON: one build warning, and the page builds without them.

**`site/README.md`.** Feed and action order, `guidance`, the new page and endpoint.

## Verification

- `python3 site/test_build.py`: exit 0, 1,039 checks. New ones cover the page, the off-map share, the three surface states with unique values searched in page and JSON, the snapshot, the pins and the `/about/` cut.
- `python3 site/build.py`: 0 warnings, 1 min 12 s to 1 min 18 s warm. The earlier 1 min 46 s was measured while other sets ran, so the two do not compare. The map itself takes 0.7 s.
- Page 156,497 bytes (31,917 gzipped). JSON 70,919 bytes.
- Every relative link and technique anchor on the page resolves. Headless Chromium at 1280 and 390 pixels: no sideways page scroll, no script error.
- Snapshot, pins and a published surface were tested with fixtures only, since neither exists yet.

## Changes needed in other files (not made)

- `docs/pipeline.md` and `docs/architecture.md`: list `/threat-map/` and `data/threat-map.json` beside the `/hunt/` entries (lines 1343 and 963), with the privacy rule above. The wave 1 lines are still open.
- `.github/workflows/deploy-site.yml`: the `push` paths name neither `config/**` nor `tools/**`. The build now reads both for this page. Publishing through the auto-merge workflow rebuilds anyway, so this matters only for a direct push to `main`.
- `tools/threat_map.py`: the site build now imports `attack_surface`, `load_state` and `period`. A rename breaks the build, so a one-line comment there would help.

## Limits

- An organization that empties its surface later still has snapshots ranked with it. The page would then compare with them. Removing those snapshots when the block is emptied avoids that.
- "At least 7 came through a supplier" follows the `supply-chain` tag. Lane L10 counted 9 by hand.

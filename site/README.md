# The site

A static, dependency-free GitHub Pages site that renders the pipeline's
content store server-side: per-finding **entries** (`entries/`), per-run
records (`runs/`), and the global **entity registry**
(`entities/registry.yaml`), cross-linked with the source list. The
main page is the live brief at `/`. It is a *query*: the reader picks a time window (default last 24 h, up to
7 days) and the page shows what is new or changed in it, grouped by priority.
An earlier finding returns only when an update changes what a team does, or a
correction says that a task or the priority was wrong (see "How an update
reaches the reader"). It then leads with that change. Smaller
updates wait in a closed list under the feed. The do-now tasks of the window
stand on their own tab, one click from the top. Under Filter the reader finds
the chips, the order (priority or by run, where a run that published nothing
still has its line) and a Summaries / Headlines switch. Every row opens its
finding from anywhere on it. The browser remembers the brief it last
showed (localStorage only): when newer content has arrived since, one line
"Your last visit" stands between the new findings and the ones it already had.
That time is all the site keeps about a reader's visit, beside the done marks on tasks and
the display settings, and none of it is sent. The page only reads.
What matters to the organization stands in its configuration. `/daily/` archives each **completed**
UTC day. `/changes/` is the store-wide changelog, newest day first. A finding
has ONE entry for its whole life: developments, corrections and
improvements are appended to it as a dated changelog (`updates[]`). Read-only: the agentic
workflow (`prompts/`, `entries/`, `runs/`, `entities/`, `state/`,
`sources/`) is the source of truth. This folder only **publishes** what
the pipeline produces.

The deployed site lives at <https://ctipilot.ch/>.

## How it is built: a static generator and one page that reloads its rows

Every URL is a real HTML page rendered at build time. The bar is one row and one list of
links for both sizes: Live, Daily, Changes, then Vulnerabilities, Hunt, Entities, ATT&CK and
Threat model, then "More" (Trends, Graph, Sources, Operations, Feeds, About, the repository). On the phone
the same links stand in the menu. Both open without a script (`popover`). The bar also holds
the star with the count of the repository, which the build reads once and writes into the
page, so no reader's browser asks GitHub. A line under the bar says that the text is written
by an AI. It cannot be closed. JavaScript is progressive enhancement only
(search and display dialogs, finding chip filters, long lists in
portions with a "Show more" button,
theme / accessibility toggles, copy-link, an entry page's
"Copy for ticket" (a case-ready Markdown summary the build writes into a
hidden textarea: priority, title, permalink, rating, CVEs, products, ATT&CK
ids, actions, the four guidance lines, sources), and the landing page's
window selector + load-older, the j / k / o keys (move between findings,
open one), the Findings and Tasks tabs, the line of the last visit, the done
marks on tasks and "Copy as checklist", a Markdown checklist of the tasks shown
with each one's finding link, for shift handover). With JS disabled the site is
fully readable: the landing page serves its default 24 h feed with the tasks
under it. Only other windows, the order and the chip filters need JS.
Every filter stands in the address, so a reload, "back" and a shared link
show the same list: `q` is the text, a chip row goes by its own name
(`/vulnerabilities/?status=dropped&q=plex`), a brief uses `p`, `k`, `t`, `r` and `w`
(`/?w=72&p=high`).

### A page is built from components

Every page:

- is written by the functions of `components.py` (each has a docstring) and wrapped by
  `base_template`. `assets/css/site.css` is the one stylesheet, and the security policy
  allows no inline style.
- has the frame `bar`, `notice`, `main`, `footer`, then `page_head(title, one line)` or
  `finding_head`, then `section(name, body)` for each part. What explains the page stands in a
  `closed_block`, not above the content.
- uses the tokens of `:root` in `site.css`: five sizes of type, two weights, seven steps of space.
  A new look is a new component there with one class, not a rule for one page.
- opens a list with the first rows and the rest behind one line or a button, a filter with `filter_panel`, a table with
  `table` (one block per row on the phone).

`test_components.py` checks the components
and the stylesheet (tokens, two levels, contrast), and `browser_check.js` measures the result in
a browser with `page_audit.js`. No workflow runs the browser check: it needs a browser, which the
deploy job does not install. Whoever changes a template, the stylesheet or a script runs
`node site/browser_check.js site/_site` on a fresh build before the push, and it has to end with
0 failed. `python3 site/test_build.py` also drives a browser where one is installed (a small
repository, and one whose every text field holds markup). The gate and the profile test set
`SITE_TEST_NO_BROWSER=1` to skip those parts, so their verdict is the same on every machine. The reasons and the rules in full: `.claude/memory/design-system.md`.

Two rules for the words: the site says "finding" ("entry" names the file, the record and the
data field), and a region, a sector and a theme take their name from one table (`_facet_name`).

### An address that is gone

The site has no redirect. A link names the page itself, and the build checks every one: a page,
a feed, a data file or the sitemap that links a file or a part of a page the build did not write
is a warning of the self-check (`dead_links`), and a page that sends the reader on is an error
(`redirects`). A CVE that is only tracked or named is linked as `/vulnerabilities/?q=<id>`, a
name without a finding as its line on `/entities/`, a merged name and a folded finding as the
one that took it in (`_entity_url`, `_remap_repo_link`). Who comes by an old address gets
`404.html`. It says that the address is gone and offers the live brief, the search of the
vulnerabilities, all names and the archive. A CVE id in the address is offered as its search.

Search (`assets/js/search.js` over `data/search.json`) ranks a finding before a CVE, a
product, a name, a technique, a day and a source. Without a full match it shows the
closest rows and says so. An empty result says that it is no all-clear.

### How an update reaches the reader

`site/reader_view.py` decides it once, for every page and data file:

| The record | On the live brief |
|---|---|
| `type: update` with `change: {kind, line}` | the finding returns, `line` leads its row |
| `type: update` without `change` | one line in the closed list |
| `type: correction` with `change: {kind, line}` (from v4.163: a task or the priority of a critical or high entry was wrong) | the finding returns at the record's `at`, `line` leads its row. The word in front says that it is a correction ("Tasks corrected", "Priority corrected") |
| `correction` without `change` that moved `actions` or `priority` | one line in the closed list |
| other `correction`, `improvement` | not on the brief, on `/changes/` and in the entry's history |
| an `update` of a run before v4.159 | derived: it returns when its `fields` moved `priority`, `actions` or `immediate_action`, or moved `cves` and its summary reports exploitation, a released fix or a public proof of concept (a clause that negates it does not count). The line is the first sentence of its summary, or the one that gives that reason, without an opening such as "X revised its advisory on D:", cut at the end of a clause at 25 words at most (`reader_view.clip`) |

`updated_at` does not move for a correction, so `content_model.entry_activity_ts`
reads the returning record itself. The landing page, the day pages, the JSON
files and `stix/recent.json` follow it. In the JSON, the `change` or
`latest_change` of such a record has `type: "correction"`, which no update has.

The same module splits an entry's text for its page: a short analysis shows
whole, a longer one shows the summary with the full text behind a fold. Each
labelled line shows up to its word budget (`tools/word_budget.py`), the rest
folds. Nothing in an entry file changes, and an entry without tasks, labelled
lines or updates gets the same page with fewer parts.

A Detection part in the list form (an entry of a fire from v4.171 on, or an
older one that gained code) is read by the parser the gate uses:
`reader_view.detection_items` calls `detection_items` of
`tools/word_budget.py`, and `labelled_runs` knows a fence by the same rule.
The finding page, `/hunt/` and the page of a name show each item with its
class, and a code block under its item through `components.code_block`, with
the line that names its format, its origin and how far it was checked. The
fold moves whole items and counts no code (`reader_view.open_items`). An
older Detection text, a list too, goes the way it always went.

The line stands wherever a block is shown. The Markdown renderer takes
`code_lines=True` for the text of an entry (the card, a changelog block, the
prose of a finding page): a fence whose first line says what the block is
then renders through `components.code_block` too, and the rule of that line is
read from the gate's parser (`reader_view.fence_line`). So the card, which is
the item of the daily feed, the first half of an item of the item feeds and
`html` of `data/briefbook.json`, shows each block once with its line, and the
labelled lines after it in an item feed name the signs without the code. The
docs and the run records render their example blocks plain.

The site reads an entry as the gate does in three more cases. What stands
inside a fence is code, so a line of it that looks like a label cuts nothing.
Only a deep dive has a Depth part (`word_budget.split_depth`), and a labelled
line below `## Depth` goes to its part. An entry in the list form with two
Detection lines shows each with its own words and its own items
(`reader_view.detection_runs`), and its text in every file is both lines.

```
site/
├── build.py               # Stdlib-only Python SSG. Single entrypoint.
├── content_model.py       # THE shared parser/loader/validator for entries,
│                          # registry and run records (also imported by
│                          # tools/check_run.py and the other store tools).
│                          # Schema-invalid content aborts the build.
├── reader_view.py         # What a reader sees first: does an update return the
│                          # finding, the parts of an analysis, what folds, the
│                          # citation numbers. Pure functions, no HTML page.
├── cve_stream.py          # The page vulnerabilities/ and data/vulns/: the rows of
│                          # state/cves/ with their status, the rules, the product
│                          # groups, an instance's computed advisories. The facts of the
│                          # listed rows from state/cve_facts/ go out in parts of their own
│                          # (data/vulns/facts/). One setting, FACTS_ON_SITE beside KEEP_DAYS,
│                          # switches to every line of the store. Also the CPE and
│                          # package URL line of a product page and the line on an entry
│                          # that a rule admitted.
├── cve_history.py         # The triage history of a CVE: one state (entry, lead,
│                          # dropped, named, weaker), its events from state/cve_history.jsonl
│                          # and from the entries. Makes the timeline of a CVE page, the
│                          # small page of a CVE without an entry, the status on
│                          # vulnerabilities/ and the leads block of the landing page. tools/vuln.py
│                          # prints the same history through this module.
├── branding_config.py     # Loader for config/branding.yaml: site identity,
│                          # theme overrides, logos, feeds, analytics. It stops
│                          # on an unknown key. The shipped config builds a
│                          # byte-identical site. See
│                          # docs/customization.md.
├── branding/              # Downstream-owned brand assets (logos, favicon,
│                          # fonts, custom.css). Upstream ships only a README.
├── taxonomy.yaml          # Controlled vocabulary (themes, regions, sectors,
│                          # CVE record fields, render-section keys). The
│                          # build refuses any entry using a value not in here.
├── product_classes.yaml   # What kind of technology a product is, for the threat model
├── threat_landscape.py    # The rankings of the threat model page
├── stix_model.py          # The STIX 2.1 export
├── misp_model.py          # The MISP feed
├── build_stops.py         # What the build's self check looks for in a text: the patterns and one
│                          # table of the checks (name, stops or warns, the text it reads). The self
│                          # check runs each through its row. Importable without the build
├── text_guard.py          # What a load strips from a text and the scan for key-shaped strings.
│                          # The build imports both from here, and so does the gate
├── data_keys.json         # The keys every record of a data/*.json file promises. A key may be
│                          # added to the files, none removed: the tests compare. A key named with
│                          # `?` is optional: a record may have it and no record must, and a type
│                          # that names one names all its keys, so an unnamed key fails there
├── schemas/               # One JSON Schema (draft 2020-12) for each file a tool reads to match an
│                          # inventory: entries, cves, vulns-index, vulns-rows, vulns-facts. The build
│                          # publishes them under data/schemas/ with their address as $id. A small
│                          # checker in test_build.py (standard library only) holds every built file
│                          # against its schema and breaks one record for each rule. A schema allows a
│                          # key it does not name. The contract in words: docs/matching.md
├── test_build.py          # Stdlib-only smoke tests (Markdown render, content-
│                          # model round-trip, section assembly, briefbook/
│                          # alerts shape, feeds, branding contract).
├── test_track.js          # Tests of track.js with the real tracker and no browser: the gate, the
│                          # switches, the events. `node site/test_track.js`. test_build.py runs it too.
├── test_exports_guidance.py  # Tests of what the STIX and MISP exports tell a platform that
│                          # reads only core fields. test_build.py runs it too.
├── components.py          # Every part a page is made of, one function each
├── icons.py               # The mark of the header as favicon.ico, icon.svg and the PNG sizes
├── test_components.py     # Tests of the components and the rules of site.css. test_build.py runs it too
├── page_audit.js          # What browser_check.js measures in an open page: width, type, targets,
│                          # text on text, broken words
├── browser_check.js       # Layout, filters and the analytics script of a built site in
│                          # Chromium, no network and no page view sent: `node site/browser_check.js site/_site`.
│                          # test_build.py runs it on its small repository and
│                          # says "skip" where Playwright is not installed.
├── test_cve_pages.py      # Tests of the two CVE modules on the fixtures of
│                          # tools/fixtures/vuln/. test_build.py runs it too.
├── test_vulns.js          # Runs vulns.js without a browser on the files of a build and prints
│                          # what a search shows: `node site/test_vulns.js <folder> '<searches>'`
│                          # (without arguments: how to call it, exit code 2).
│                          # test_cve_pages.py runs it for the facts of a CVE.
├── README.md              # this file
└── assets/
    ├── css/site.css       # The one stylesheet: tokens in :root, one class per component, light and
    │                      # dark, letters for dyslexia, more space, print
    ├── js/
    │   ├── theme.js       # data-theme (system/light/dark) + data-font (dyslexic)
    │   │                  # + data-density (comfortable), applied before paint
    │   ├── search.js      # Token-prefix scoring across data/search.json
    │   ├── app.js         # Search and display dialogs, folded blocks,
    │   │                  # copy-link, copy-for-ticket, finding chip filters
    │   ├── track.js       # Decides when the tracker sends, and sends the reader events
    │   │                  # (docs/analytics.md). Not on a page with analytics off
    │   ├── vulns.js       # vulnerabilities/: filters the rows and loads more parts of
    │   │                  # data/vulns/ from this site. For one CVE id it loads the part
    │   │                  # with the facts of that CVE and shows them under the row.
    │   │                  # Stores nothing in the browser. The page stays readable without it
    │   ├── attack.js      # attack/: time span, counts, compare up to eight names
    │   ├── graph.js       # graph/: draws the picked names and their connections
    │   ├── pick.js        # The name search that attack/ and graph/ share
    │   └── brief.js       # landing page: picks the rows of any window from
    │                      # data/timeline.json, tabs, order, done marks, keys,
    │                      # whole-row click, Summaries / Headlines switch
    └── vendor/
        ├── HASHES         # SHA-256 and SHA-384 of the good files. The build stops on a mismatch
        └── umami.js       # The analytics tracker, third-party (MIT, umami.LICENSE.txt).
                           # See "The analytics script"
```

## What the build produces

`python3 site/build.py` writes a self-contained bundle to `site/_site/`:

```
_site/
├── index.html                            # THE landing page IS the dynamic brief (default: last 24 h,
│                                         #   grouped by priority, tasks on their own tab) +
│                                         #   the machine-endpoint links
├── changes/index.html                    # store-wide changelog, grouped by UTC day: the updates that
│                                         #   returned a finding open, the smaller changes folded,
│                                         #   each row deep-linked to its record
├── llms.txt                              # AI-agent site map: what this is + the machine endpoints
├── daily/
│   ├── index.html                        # day archive, grouped by month
│   └── YYYY-MM-DD/index.html             # static day page in the layout of the live brief: findings by
│                                         #   priority, tasks, corrections and improvements folded, run notes
├── entries/YYYY-MM-DD/<slug>/index.html  # per-entry permalink in one column: title, last change, Do now, Facts,
│                                         #   What happened, Affected or the table of CVEs, Detect, Triage, Decide, then
│                                         #   the reference part (sources, quotes, techniques, related, rating, record, history
│                                         #   with one block per record, #update-<at>), one closed line on the phone
├── entries/YYYY-MM-DD/<slug>/index.md    # the entry's raw Markdown source (frontmatter + body),
│                                         #   advertised via <link rel="alternate" type="text/markdown">,
│                                         #   the record, and markdown_url in briefbook.json
├── entries/YYYY-MM-DD/<slug>/attack-layer.json  # the entry's ATT&CK Navigator layer (score 1 per
│                                         #   mapped technique), linked from the techniques
├── entities/{index.html,<key>/…}         # unified entity pages (registry + CVEs): facts, the tasks and
│                                         #   guidance of the finding that changed last, every finding as
│                                         #   a feed row (mentions folded), pivots, ATT&CK (collapsed),
│                                         #   attack-layer.json (Navigator layer, score = entry count). A CVE that
│                                         #   several findings fix in their own way lists each finding's product, fix
│                                         #   and affected versions (`cve_statements`), never the newest one alone
├── attack/{index.html,layer-*.json}     # ATT&CK coverage matrix + entity overlap picker, and the
│                                         #   brief's coverage as Navigator layers (7d, 30d, all)
├── hunt/index.html                       # hunt backlog: Detection + Triage lines of the last 30 days, by priority,
│                                         #   notable and routine folded
│                                         #   (app.js filters them by text)
├── threat-model/index.html               # the threat model: events, the ranked landscape
│                                         #   (site/threat_landscape.py), scenarios, requirements (threat-model/**,
│                                         #   read with tools/threat_records.py), the organization. Empty parts
│                                         #   share one list at the end. See "Everything is shown" below
├── vulnerabilities/index.html            # every CVE of the stream with its status (site/cve_stream.py). Opens on what
│                                         #   was decided in the last 7 days, as HTML. The rest loads from data/vulns/.
│                                         #   Filters stand in the address: status, exploited, score, days, family, q.
│                                         #   A CVE id in the search shows the facts of that CVE under its row, or
│                                         #   says that none are on file and since which day there are any.
│                                         #   The rules and the product groups in a closed block. Computed, not
│                                         #   reviewed. An instance's computed advisories stand here too
├── graph/index.html                      # interactive threat graph (canvas, assets/js/graph.js): searches
│                                         #   data/graph-names.json, loads data/graph.json with the first pick
├── entities/<CVE>/                       # a CVE has a page only with an entry, a lead or a decision. Without an
│                                         #   entry it is a small page: noindex, not in the sitemap, the graph or
│                                         #   the entity lists
├── sources/{index.html,<id>/…}           # source list + detail (entry-based citations)
├── tags/index.html                       # every theme, region and sector with its findings
├── tags/<tag>/ · regions/<region>/ · sectors/<sector>/  # per-tag / region / sector entry lists, latest activity first
├── trends/index.html                     # findings per full week and theme, week by week,
│                                         #   most active and new names, techniques
├── ops/index.html                        # operations dashboard, built from runs/** frontmatter
│                                         #   (+ § Cost: measured usage per fire from retros/** facts.usage)
├── feeds/index.html                      # feed discovery
├── feed.xml                              # one item per completed day page (last 14)
├── feed-items.xml                        # one item per ENTRY (pubDate = discovered_at) + one item per
│                                         #   changelog record (guid <url>#update-<at>, pubDate = at) (last 50);
│                                         #   an entry item's content adds its Exposure/Detection/Triage/takeaway lines.
│                                         #   The first category of an item is its finding's priority
│                                         #   (priority:critical, :high, :notable, :routine): filter on it, not on the title
├── feed-<sector>.xml                     # sector slices of the per-entry feed, one for each entry of
│                                         #   feeds.sector_slices in config/branding.yaml (here: public-sector)
├── feed-signal.xml                       # act-now slice: critical, high or exploited entries and their updates
├── misp/                                 # MISP feed (site/misp_model.py): manifest.json, one
│                                         #   <uuid>.json event per entry, hashes.csv
├── stix/                                 # STIX 2.1 bundle endpoints (site/stix_model.py):
│   ├── index.html                        #   human discovery page (mapping, id guarantees, ingestion)
│   ├── bundle.json                       #   full corpus (reports, entity SDOs, vulnerabilities,
│   │                                     #   attack-patterns, SROs, correction notes)
│   ├── recent.json                       #   briefbook-window activity, reference-closed: the poll target
│   ├── entities.json                     #   core entity graph (no reports)
│   ├── sector-<slug>.json                #   one per sector feed slice (same predicate as the RSS slices), ref-closed
│   └── extension-schema.json             #   JSON Schema behind the property extension
├── runs/<run-id>/index.html              # one run: what it published, left out and checked
├── about/…                               # what the site is, docs/ (with adr/ and measurements/), prompts/ with the changelog
└── data/
    ├── actions.json                      # do-now tasks (actions[] / immediate_action) of every entry whose
    │                                     #   last_changed_at is in the last 14 days, priority-ranked, with
    │                                     #   CVEs (fixed versions), products, exploited/kev: the agent poll surface
    ├── cves.json                         # every analysed CVE: cvss, cvss_version, status_union, exploited, kev,
    │                                     #   affected, fixed, products, max_priority, entry_ids. by_entry[] holds each
    │                                     #   entry's products, affected and fixed where the entries differ. affected and
    │                                     #   fixed then read "<product>: <text> | <product>: <text>"
    │                                     #   + mentions: CVEs entries only name in their text → entry ids
    │                                     #   + triage: state, since, came_back
    ├── entries.json                      # every entry for a tool that matches an inventory, in the order of the
    │                                     #   ids: id, headline, kind, priority, legacy_unverified (true: no audit
    │                                     #   re-verified it), the dates, permalink, affected_products[] with
    │                                     #   the product and vendor ids they resolve to, cves[] with affected and
    │                                     #   fixed as text and, where the entry has them, affected_ranges[],
    │                                     #   fixed_versions[], ranges_complete. A row without the three keys has none
    │                                     #   of them, never an empty list. products{}: every product record by id,
    │                                     #   with summary and summary_source where it has them. schema: 1.
    │                                     #   How to read it: docs/matching.md
    ├── schemas/<name>.schema.json        # the JSON Schemas of the files a matcher reads (site/schemas/): entries,
    │                                     #   cves, vulns-index, vulns-rows, vulns-facts, each with its address as $id
    ├── cves.csv                          # the same records as one CSV row per CVE (lists joined with "|"),
    │                                     #   for a lookup table of a log platform (loaded as a file). A text
    │                                     #   that starts with =, +, - or @ has an apostrophe in front, so that a
    │                                     #   spreadsheet does not run it
    ├── cve-history.json                  # every CVE: its triage state (entry, lead, dropped, named, or weaker:
    │                                     #   no entry and no decision, a source took back what it said) and
    │                                     #   events[] (raised, dropped and why, returned, published, updated,
    │                                     #   weaker). status is incomplete when a part of
    │                                     #   state/cve_history.jsonl could not be read
    ├── changes.json                      # every visible updates[] record of the last ~35 days, newest first:
    │                                     #   at, permalink, type, returns, kind, line, derived, summary, fields
    ├── timeline.json                     # briefbook.json without the card HTML and `guidance`, plus `feed`:
    │                                     #   each entry's rows and tasks as HTML, which the landing shows.
    │                                     #   The feed runs by priority, new before changed, then latest,
    │                                     #   new ones of the home region first. The tasks follow the feed
    ├── briefbook.json                    # last ~35 days of entries BY ACTIVITY (or last change) + runs with
    │                                     #   pre-rendered HTML cards, the labelled lines as `guidance` (same
    │                                     #   fields as alerts.json), actions_html, absolute permalink /
    │                                     #   markdown_permalink, last_changed_at and the changelog (updates,
    │                                     #   updated_at, activity_at, activity_run_id, activity_is_update);
    │                                     #   updates[].change is what returned the finding, or null.
    │                                     #   runs[].url is the run page (the landing reads timeline.json)
    ├── alerts.json                       # critical/high entries whose last_changed_at (max of discovered_at
    │                                     #   and every non-internal updates[].at) is in the last 7 days, with
    │                                     #   immediate_action, actions, CVEs, products and guidance (exposure,
    │                                     #   detection, triage, takeaway lines) and `latest_change`
    │                                     #   (also in actions.json): the notification-hook surface
    ├── vulns/                            # the rows of state/cves/ in parts, each under 4 MiB. index.json: sources, holes,
    │                                     #   rules, families, counts, list of parts. decided.json: every row of 90 days
    │                                     #   with an entry, a lead or a drop, and older exploited ones.
    │                                     #   day/<date>.json: all rows of one day of publication, 90 days.
    │                                     #   older.json: rows of older CVEs that changed in 90 days
    │                                     #   on-file.json: CVEs decided earlier, or only named in an entry
    │                                     #   index.json gives each part its bytes and sha256, and carries
    │                                     #   `coverage`: what is read, from which day, and that a missing row
    │                                     #   or a missing facts line says nothing. Computed, not reviewed.
    │                                     #   facts/day/<date>.json, facts/older/<YYYY-MM>.json: the facts line
    │                                     #   of every row listed here (state/cve_facts/: every score with its
    │                                     #   vector, the KEV listing, links behind a claim, products with CPE
    │                                     #   names and version ranges), one line per CVE, by day of publication,
    │                                     #   for a CVE from before the rows by month. So the facts follow the
    │                                     #   window of the rows: every CVE published on or after
    │                                     #   `coverage.facts_complete_from` has its line here, an earlier one
    │                                     #   while its row is listed. `coverage.facts_store` names the folder of
    │                                     #   the repository that holds every line (state/cve_facts/, the same
    │                                     #   files by day): a consumer who needs an older line reads it there.
    │                                     #   With FACTS_ON_SITE = "all" in site/cve_stream.py every line of the
    │                                     #   store goes out (`coverage.facts_on_site`: listed or all,
    │                                     #   `rows_listed` of a part: the lines whose row is listed). That is
    │                                     #   about 261 MiB after 12 months, against about 70 MiB with listed.
    │                                     #   Listed in index.json `facts_parts[]` with bytes and sha256. The
    │                                     #   first day of the store stands in `facts_since`.
    │                                     #   A line is the store's, without the characters nobody can see: marks
    │                                     #   of direction, characters without a width and separators of lines
    │                                     #   are removed, so the site's copy of a text may differ from the
    │                                     #   store's by these. A line that cannot be read, or that holds a number
    │                                     #   which is no JSON number, is left out: its id stands in `unread[]`
    │                                     #   of the part, the part counts it in `unread` or is `damaged` when no
    │                                     #   id can be read, and `facts_unread` counts all. The page then says
    │                                     #   that the facts could not be read, never that there are none.
    │                                     #   No row part holds a fact, and the page loads facts only for one
    │                                     #   CVE id. A day that was cut at 4 MiB loads all its parts.
    │                                     #   No folder while no row has a line
    ├── threat-model.json                 # the /threat-model/ payload: organization, requirements (with the
    │                                     #   entries that answer them), events, scenarios, and landscape (rows
    │                                     #   per ranking with confidence and evidence entry ids, patterns,
    │                                     #   off_map shares, hit_rate, new names, the audit's pins)
    ├── hunts.json                        # the /hunt/ backlog: every entry with a Detection line changed in the
    │                                     #   last 30 days, by priority (detection, triage, techniques, layer_url)
    │                                     #   without outages, which have no attacker. A record whose Detection
    │                                     #   part is a list of items has `detection_items[]` beside the text:
    │                                     #   {telemetry, text, code: {format, origin, license, text}}, `code` only
    │                                     #   on an item with a block. The one file with the items as data
    ├── graph.json                        # the threat graph: entity/CVE/technique nodes +
    │                                     #   curated typed edges (with source entries) +
    │                                     #   derived co-occurrence/CVE/technique edges
    ├── graph-names.json                  # [id, label, type, connections] of every node, for the graph's search
    ├── search.json · site.json
```

Plus the icons (`favicon.ico`, `icon.svg`, three PNG sizes, `site.webmanifest`), `assets/`, `.nojekyll`, `404.html`, `sitemap.xml`, `robots.txt`, `llms.txt`,
`.well-known/security.txt`, and `CNAME`. The reading routes are `/`
(rolling), `/daily/` (completed days) and `/changes/`
(the store-wide changelog).

## STIX 2.1 export (`stix_model.py` → `/stix/`)

The whole content store compiles into STIX 2.1 on every build. It is a pure
derived layer (the markdown store stays the source of truth), and consumers
pull it like the RSS feeds. Mapping: entry → `report`, registry
actor → `intrusion-set`, campaign/malware/tool/incident → their SDOs,
trend → `grouping`, policy + registry report → `report`; CVE → one shared
`vulnerability`; `techniques[]` → MITRE's canonical `attack-pattern`
objects (upstream `stix_id` from the ATT&CK pin, deterministic fallback
before the pin is regenerated); curated `relations[]` → SROs (types
common platforms reject between a pair collapse to `related-to` with the original
type preserved). Admiralty credibility drives `confidence` (STIX 2.1
Appendix A); reliability/verification/kind/priority/permanent ids and the
entry's exposure, detection, triage and takeaway lines travel in one
property extension and, with the tasks, in the report's `description`
(no `x_` custom properties). Everything is
TLP:WHITE.

The label `not-re-verified` marks a report whose entry no audit has
re-verified (`status: pending` in `state/legacy_review.json`). When an audit
clears it, the label goes and `modified` moves to the end of that audit, which
also brings the report into `recent.json`. A MISP event does the same with its
tag.

Every id is uuid5 over the permanent store key under a namespace derived
from the canonical branding URL (`stix.id_namespace` overrides), never
`SITE_URL`, so previews mint production ids and re-ingestion is
idempotent. There is deliberately **no TAXII surface**: GitHub Pages
cannot serve the TAXII 2.1 media type, `X-TAXII-*` headers, or query
filtering (all spec MUSTs), so consumers poll the bundle URLs instead.
Every entry permalink also carries `stix.json`, that entry's report and its
reference closure (median about ten objects), linked from the entry's
Record group for a one-finding import.
Optional dev-only validation (never in CI, because the build stays stdlib):
`pip install stix2-validator && stix2_validator site/_site/stix/bundle.json`.

## MISP feed (`misp_model.py` → `/misp/`)

The same entries as a static MISP feed: `manifest.json` (event uuid to its
header), one `<uuid>.json` per entry and `hashes.csv` (md5 of each
attribute value and its event uuid). A MISP instance adds
`<site>/misp/` as a feed with source format "MISP Feed". The event uuid is
the uuid of the entry's STIX report id, so one finding has one id in both
exports. Attributes are `vulnerability` (each CVE), `link` (permalink and
cited sources) and `text` (summary, tasks, Exposure, Detection, Triage and
takeaway lines), all `to_ids: false`. Tags are `type:OSINT`, the
`admiralty-scale` taxonomy, the `mitre-attack-pattern` galaxy in its
`"<name> - <id>"` value format, and plain `ctipilot:` tags. The event
timestamp moves with every changelog record, so a pull refreshes a
corrected entry. Events carry distribution 3 (all communities), because
the content is public and an event without one imports as
organisation-only on a feed that inherits distribution. The fields follow
the reference feed generator of the MISP project. Optional dev-only check: load an event with that
project's Python library (`MISPEvent().load_file(path)`).

## Discoverability (SEO + machine-readability)

Every page ships from `base_template()` with a full search/social/AI head:
`<title>`, meta description, `<link rel=canonical>`, per-page-type
OpenGraph + Twitter cards, and schema.org **JSON-LD** data islands
(`<script type="application/ld+json">`, which no browser runs, so the check of
the page policy allows them. Every string is
unicode-escaped so entry text can't break out of the element). The
structured-data builders are the `_ld_*` helpers just above
`base_template`. Each render function passes a small `seo=` dict
(`og_type`, `breadcrumb`, `article`, `json_ld`):

| Page | `og:type` | JSON-LD |
|---|---|---|
| Landing page (the live brief at `/`) | `website` | `WebSite` + `Organization` + `CollectionPage`/`ItemList` of the current window |
| Entry permalink | `article` | `Article` / `TechArticle` (`datePublished` = `discovered_at`, `dateModified` = `updated_at`, `keywords` from tags+regions, `about` → CVEs/entities) + `BreadcrumbList` |
| Day brief | `article` | `CollectionPage` + `ItemList` of the brief's entries + `BreadcrumbList` |
| Index / entity / source / tag / region | `website` | `CollectionPage` (+ `ItemList` where cheap) + `BreadcrumbList` |

Identity fields (`WebSite`/`Organization` name, publisher, `sameAs`)
resolve from the branding constants, never a literal, so a fork
rebrands from `config/branding.yaml`. Breadcrumb trails are explicit
(not URL-derived) so every crumb points at a page that exists.
`sitemap.xml` lists only pages a search result should show. `for_search`
decides it for the sitemap and for the `robots` line of the page: the page of
a run, a source, a decision record, a measurement and an instruction stay out,
and so does the page of a name that says no more than its one finding
(`says_little`). The pages of CVEs that no entry holds are left out too
(`emit_html(..., index=False)`).
`robots.txt` is fully permissive (`Allow: /` for every crawler, including
AI agents) and points at the sitemap. Its first line is a comment, no rule:
who wants everything clones the repository instead of crawling the site.
`/llms.txt` carries the same sentence. The address comes from `github_repo`
in `config/branding.yaml`, and without one neither file has it. No `og:image` ships by default (the
site has no images on purpose). The `seo["image"]` hook lets a fork add
one. `/llms.txt` gives AI agents a one-fetch
site map: what the site is, the reading surfaces, and the machine endpoints
(actions.json first, then cves.json, alerts.json, briefbook.json,
per-entry raw Markdown, search/graph/attack.json, feeds, STIX, Navigator
layers) to use instead of the HTML.

## Cross-references

All joins are computed at build time, from the frontmatter unless the row
names another file:

| Join | Source |
|---|---|
| Entry → sections of the daily feed | `kind` (+ `deep_dive` → Deep Dive) via `content_model.KIND_DAILY_SECTION`. § Updates comes from the `updates[]` records of the day |
| Entity → entries | explicit `entities:` registry keys, plus word-boundary name/alias phrase matching against titles/bodies (short all-caps acronyms match case-sensitively, and a record's `ambiguous_labels` never phrase-match) |
| Entity ↔ entity | curated typed `relations[]` (registry, each edge cites the entry that shows it) + entries that name both, on entity pages and `/graph/` |
| CVE → entries | `cves[].id` frontmatter records (+ `state/cves_seen.json` for historical context) |
| Source → entries | longest-prefix URL match between `sources.json#url` and `sources[]` records, the CVE record page left out |
| Source count | `content_model.counted_sources`: every `sources[]` row but a CVE record page (`is_cve_record`), which every list still links as "CVE record, fix data" |
| Tag / Region | `tags:` / `regions:` frontmatter (taxonomy-validated) |
| Changelog | `updates[]` records paired with `## <Type> — <at>` body sections (`content_model.split_update_sections`), as blocks on cards, as the History of an entry page, as rows on `/changes/`, on day pages and (when it returns the finding) on the live brief, as extra feed items |
| Run → entries | `run_id` frontmatter (published) + `updates[].run_id` (updated). The page of a run lists both |

## Data for a tool that matches an inventory

`data/entries.json` holds every entry with the ids of its products and its CVE
rows, and every product record by id. Each record says in `legacy_unverified`,
the key of `briefbook.json`, `alerts.json` and `actions.json`, whether it is a
migrated entry that no audit re-verified. A `cves[]` row of an entry that carries
`affected_ranges`, `fixed_versions` and `ranges_complete` has them there as
data, each range with the id of its product. A row without them gets none of
the three keys. Every data file with an object at the top says `schema` (`1`):
`search.json` is a list and `cves.csv` a table, so they cannot.
`docs/matching.md` is the contract: which file to read for what, what a field
promises, how to match and what an absent value means. One test in
`test_build.py` matches an invented inventory against a built site by that
page alone. The site ships no matcher.

A finding page shows the same data to a reader. Under its facts: the ranges and
fixed versions of each CVE row that has them, with "Incomplete" in plain words
where `ranges_complete` is false, and what the facts line of each of its CVEs
states (every score with its version and who gave it, the KEV listing with its
days, the addresses behind a claim), under the label of `/vulnerabilities/`:
computed, not reviewed. Where the page says what is affected, each product
whose record has a `summary` is described, with `summary_source` as a link. An
entry without the keys, a CVE without a line on the site and a product without
a summary add nothing, and the page is then what it was. Text of a public
record or of the registry is escaped, and an address is a link only when it is
an http or https address in one piece.

## Size

The build ends with `site size: <MiB> MiB in <n> files`. GitHub Pages takes a
site of at most 1 GB, so above `SITE_SIZE_WARN_MIB` (700, in `build.py`) the
self-check prints a warning. It never blocks the build.

## Phone layout

The order of a page is the same at every width: on a finding the tasks ("Do now")
stand above the facts. Up to 720 px a page has one column, a table shows one block per
row, and the reference part of a finding stands behind one closed line.

## Determinism

Two consecutive runs with no input changes produce a byte-identical site
(`writes=0` on the second run, which `site/test_build.py` proves on its small
repository): the build's "now" is the newest content
moment (`discovered_at` / `updated_at` / run `completed`) and not the clock.
The sha256 of a part in `data/vulns/index.json` follows from the bytes of that
part alone, so the index changes only when a part does.
`pubDate` comes from `discovered_at` (true discovery latency), and the
cache-bust hash from asset bytes. Writes are atomic, and files that the build
no longer makes are removed at the end. A failed build leaves the previous live site
untouched: an invalid entry stops the build instead of publishing
a part.

## Local development

```bash
python3 site/build.py          # generate the bundle
python3 site/test_build.py     # run the unit tests (with test_cve_pages.py)
python3 -m http.server 8765 --directory site/_site
```

Open <http://localhost:8765/>. No watcher: run `build.py` again after editing.

## Deployment

Via [`.github/workflows/deploy-site.yml`](../.github/workflows/deploy-site.yml):
runs after every auto-merge, after a CVE watch that committed, on a direct push
to `main` touching `entries/`, `runs/`, `entities/`, `state/`, `sources/`,
`docs/`, `prompts/`, `README.md`, `site/`, `config/`, `attack/`, `tools/`,
`threat-model/` or the workflow itself, and by hand. It runs `build.py` and
force-pushes the result to `gh-pages`.

One-time enable: GitHub repo → Settings → Pages → Build and deployment →
Source: **Deploy from a branch** → **gh-pages** / **/ (root)**.

## Why this design

- **Zero build dependencies.** Only Python's standard library. The one vendored script
  is checked against its hash on every build.
- **HTML is the contract.** All content is in the served HTML. Readers with
  JS disabled, scrapers, archive.org snapshots and feed readers all see the
  same thing. The dynamic brief degrades to its server-rendered default window.
- **Frontmatter is canonical.** The entry files in `entries/` remain the
  authoritative copy. The site is a view. `briefbook.json`
  and `alerts.json` expose the same structured metadata to automation
  (notification hooks key off `priority` + `immediate_action`).
- **Everything is shown.** The threat model page and its JSON carry the whole
  attack surface, the scope exclusions with their reasons and every valid
  record. No key hides anything. The control is what goes into the repository and who may read the site, so host
  a filled site where its readers are allowed to see it. The public example
  ships empty. `site/test_build.py` builds a small filled repository and
  checks that all of it arrives.
- **No GitHub repository needed.** With `site.github_repo: ""` in the branding
  file the site has no GitHub link, no star badge and no call to GitHub, and
  its CSP allows none. A link to a repository file without a page of its own
  then goes to `/about/`.
- **Reader feedback goes to GitHub issues.** The footer links the issue
  chooser, and each finding page links the form `entry-feedback.yml` with the
  entry id filled in. The id is the only value in the address. With an empty
  `site.github_repo` neither link is shown.
- **Privacy-by-design analytics only.** Umami Cloud (no cookies, no
  fingerprinting). The script is a file of this site with an integrity hash,
  so no other host runs code on a page. Documented at `/about/docs/analytics/`.
- **Defence in depth at the sink.** Strict CSP (JSON data islands only,
  no executable inline scripts, no inline style, nothing that the policy does
  not name). Build-time Markdown rendering allowlists
  tags and URI schemes: no `<script>`, no `<iframe>`, no `javascript:` /
  `data:` URIs survive. The self-check stops the build on such markup in a
  finished page, and `site/test_build.py` builds a repository whose every text
  field holds markup. `node site/browser_check.js <site> --hostile` runs the
  scripts on that build.

## The analytics script

`analytics.umami.script_file` in `config/branding.yaml` names a file in
`site/assets/vendor/`. Every page loads it from this site with the sha384 line
of `HASHES` there as its `integrity`. The build stops when the file, its copy in
the output and that line do not agree. The Content-Security-Policy then allows
scripts from this site alone, and calls to `beacon_host`. The script takes its
collector from `data-host-url` on its tag, which the build sets to
`beacon_host`. With an empty `script_file` the pages load
`<script_host>/script.js` without a hash, as they did before.

The tag carries `data-auto-track="false"`, so the script sends nothing until
`assets/js/track.js`, loaded right after it, asks it to. That script reads its
rules from the same tag: `data-domains` (the host of `site.url`, which the
tracker checks too), and `data-human-signal="off"` or `data-events="off"` where
the config switches one off. The tracker's file and its hash stay as they are,
and no inline script is needed. The rules, the events and how to send one:
`docs/analytics.md`.

To refresh the file:

1. `curl -sS -o /tmp/umami.js https://cloud.umami.is/script.js` (a plain GET of
   the public file).
2. Read the difference to `site/assets/vendor/umami.js`, both passed through
   `fold -w 200`. It has to stay the tracker: no other host than the collector,
   no code loaded from elsewhere, and `host-url`, `domains` and `auto-track`
   still read from the tag.
3. Copy it over the old file. Put `sha384sum` and `sha256sum` of it into
   `HASHES`, and the date and release into `HASHES` and `umami.LICENSE.txt`.
4. Run `python3 site/test_build.py`, then a build and
   `node site/browser_check.js site/_site`. It proves that the script passes its
   hash, that a changed one does not run, and that it calls the collector and
   nothing else. It aborts that call, so a test is never counted as a view.
   With `--tracker` at the end it checks the tracker alone and prints what each
   kind of visit tried to send: an automated browser, before and after a person
   shows, a click on an outside link, another host, and each switch off.

The file does not follow upstream by itself. When Umami changes the address or
the format its collector takes, page views stop being counted and nothing else
happens: the pages stay whole and no check here fails, because none reaches the
collector. So look at the script again when the dashboard goes quiet.

## Adding a new view

1. Add a renderer in `site/build.py` (Python f-string template).
2. Wire it into `main()`: `emit_html(rel_url, html)` publishes a page.
3. If new data joins are needed, extend the entry/entity annotators + the
   search index.
4. `python3 site/build.py && python3 -m http.server 8765 --directory site/_site`.

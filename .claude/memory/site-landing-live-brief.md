---
name: site-landing-live-brief
description: "Landing-page structure: / IS the live brief; one-line head, critical group first, open leads below the findings, what was removed and why (§ Do now, pulse panel, critical alarm), positioning at the foot, /changes/, raw-md twins"
metadata:
  type: project
---

**From v4.159 on the feed is grouped by priority, returned findings lead with their change line, and the tasks have their own tab.** What stands below on the run timeline, `UPD` rows, the critical alarm, the pivot band and § Action items under the feed is history ([[operator-directive-2026-12-25-feed-and-vulnerabilities]], `site/README.md`). The alarm is gone from the code since 2026-12-26: the critical group stands first, on day pages too. Below the findings stands "Leads, not reviewed", at most five open leads of the CVE stream.

Operator directive 2026-08-29: minimize clicks-to-content, maximize landing-page
content, first-class AI-agent readability, mobile-friendly.

- **`/` IS the live rolling brief** (`render_live_brief_page`, prefix `""`,
  canonical = site root). The old card home (`render_home_page`) is deleted;
  its pivot band + counts moved BELOW the timeline (`.explore` band reusing
  `.pivotband`). Root JSON-LD: `WebSite` + `Organization` +
  `CollectionPage`/ItemList of the current window.
- **Findings lead, positioning follows (2026-08-29, second directive: "less
  prominent info blocks, focus on content not marketing").** Top of `/` is now
  `.briefhead` only: h1 = branding `live_title` (default "Live threat brief",
  19px), then a one-line `.briefstat` (LIVE dot, updated stamp, window
  `<select>`). The marketing hero (`hero_eyebrow` / `hero_title` /
  `hero_subtitle`) renders at the FOOT as `.sitenote`, below `.explore`. The
  old `.hero--live`, `.live-lede` and `.rangebar` blocks are retired in
  build.py AND in the CSS — do not reintroduce them. The head is
  `header.livehead` (NOT `.briefhead`, which is the day page's date-nav row).
  The window is named by the `<select>` alone; "load older" past the preset
  choices appends a matching option so the control never lies.
- **2026-09-29 operator directive: nothing between the head and the findings
  but a very short critical alarm.** § Do now (`render_donow`), the big
  ACT NOW card (`render_actnow`) and the window pulse panel (`.pulsepanel`,
  category chips, window-bounds line) are DELETED in build.py, brief.js
  and the CSS; do not reintroduce them. `actions[]` renders on day pages
  (§ Action Items), entry permalinks (Defender actions) and, since
  2026-09-30, in a landing § Action items panel BELOW the timeline
  (`render_action_items`, `.action-panel`; follows the window and the chip
  filters). Agents get the same list as `data/actions.json` (14 days).
- **The alarm follows the reading window (2026-09-30).** A site sub-agent
  widened it to every critical changed in the last 7 days (6 rows that
  week); reverted the same day because the directive asks for a very short
  alarm. The 7-day span lives only in `data/alerts.json` (`open_criticals`).
  No notification hook exists: `publish_run.py live` builds the operator's
  notification text, and consumers poll the feeds and data files.
- **Critical alarm (`render_alarm`, `.alarm` / `.alarm-row`)**: one compact
  row per `priority: critical` entry in the window: CRITICAL tag,
  `immediate_action.title` (short imperative; headline fallback via
  `_alarm_text`), a mono meta line, the whole row a link. Hidden empty
  container when there is none. It follows the WINDOW, never the chip
  filters. Day pages use the same renderer. brief.js `alarmHtml` mirrors it.
- **`/live/` is a noindex meta-refresh stub → `/`** (`index=False`, out of the
  sitemap). Never reintroduce a full page there — one canonical URL for the brief.
- **`/changes/`** (`render_changes_page`): every visible `updates[]` record
  store-wide, newest first, grouped by UTC day, deep-linked to
  `<entry>#update-<at>`; third nav segment (Live · Daily · Changes,
  `nav_changes` branding key; mobile `.mseg` flexes all three).
- **Raw Markdown twins:** every entry permalink also serves its exact source at
  `<permalink>index.md` — advertised via `<link rel="alternate"
  type="text/markdown">`, a `raw .md` link on the entry meta line, JSON-LD
  `encoding` MediaObject, and `markdown_url` in `data/briefbook.json`.
  Folded-entry redirect stubs correctly have NO index.md — don't mistake one
  for a regression when spot-checking.
- **`/llms.txt` exists now** (write_llms_txt) — this REVERSED the earlier
  "no llms.txt" decision recorded in site/README.md; AI agents are first-class
  readers per this directive.

**Why (2026-09-29):** the operator wants the landing to be skimmed and
triaged in seconds on a laptop or a phone: an alarm that fits in one row,
then the day's entries, with an obvious way into the detail.

**Why (2026-08-29):** the old home was an interstitial costing every reader a click and
giving the most-linked URL the thinnest content; agents/search now get the full
brief + identity + machine endpoints in one fetch of `/`.

**How to apply:** internal links to the brief use the page prefix alone
(`prefix or "./"`), never `live/`. briefbook.json URLs stay `../`-prefixed
(correct relative to the file; brief.js strips and re-applies `cti-site-prefix`).
See [[design-system]], [[customization-framework]] (nav labels/hero/live_title
stay branding-driven, no identity literals in build.py), [[ui-writing-style]].

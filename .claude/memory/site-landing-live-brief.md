---
name: site-landing-live-brief
description: "Landing-page structure: / IS the live brief, what stands on it in which order, what was removed and must not come back, /changes/, raw-md twins, llms.txt"
metadata:
  type: project
---

**The page (rebuilt 2026-12-27 from components, [[design-system]]).** The head is the title, the last run and the window. Then the tabs Findings and Tasks with the closed filter, the priority groups (critical first, on day pages too), at most five "Leads, not reviewed", and "What this is" at the foot (`what_this_is()`: `site.lede`, how it works, `site.demo_note`, a fork's own `hero_*` text). A returned finding leads with its change line ([[operator-directive-2026-12-25-feed-and-vulnerabilities]]). The star links the repository, its count is written by the build.

**What holds, by operator directive:**

- **`/` is the live rolling brief** (`render_live_brief_page`, prefix `""`, canonical = site root), with no page in front of it (2026-08-29: least clicks to the content, readable for AI agents, good on a phone). It has no second address: `/live/` is gone with every redirect (D31).
- **Findings lead, positioning follows.** No marketing block above the findings. Nothing stands between the head and the findings (2026-09-29).
- **Removed, do not bring back:** § Do now, the ACT NOW card, the window pulse panel, the run timeline, the critical alarm, the pivot band, the hero at the top. Tasks have their own tab. Agents get them as `data/actions.json` (14 days), and changed critical findings of 7 days as `data/alerts.json`.
- **`/changes/`** (`render_changes_page`): every visible `updates[]` record store-wide, newest first, by UTC day, linked to `<entry>#update-<at>`.
- **Raw Markdown twins:** every entry permalink serves its exact source at `<permalink>index.md`, named by `<link rel="alternate" type="text/markdown">`, the JSON-LD `encoding` and `markdown_url` in `data/briefbook.json`.
- **`/llms.txt`** exists (`write_llms_txt`). It reversed an earlier decision against it: AI agents are first-class readers.

**Why:** the operator wants the landing to be skimmed and triaged in seconds on a laptop or a phone. The old home cost every reader a click and gave the most-linked address the thinnest content.

**How to apply:** internal links to the brief use the page prefix alone (`prefix or "./"`). The addresses in briefbook.json stay `../`-prefixed (right relative to the file, brief.js strips and re-applies `cti-site-prefix`). See [[customization-framework]] (nav labels, hero and live_title come from branding), [[ui-writing-style]].

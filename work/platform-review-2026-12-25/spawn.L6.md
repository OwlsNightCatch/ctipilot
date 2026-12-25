# Lane L6: actionability and reader value

Read `work/platform-review-2026-12-25/common.md` first. It carries the rules, working style and output contract that bind this lane. Your report file is `lanes/L6.md`.

**Goal.** Judge whether the published entries and the live site serve their two readers: a Tier 3 threat hunter and an automated SOC triage agent matching alerts against the store. The commander decides composer-rule and site fixes from your report.

**Where to look.** Sample about 15 entries from `entries/2026-12-11/` to `entries/2026-12-25/` across kinds and priorities (include every `priority: critical` one). The composition rules: `prompts/cti-run.md` Phase 4 § The actionability contract and § `actions[]`, `prompts/entry-template.md`. The live site: `https://ctipilot.ch/` and `https://ctipilot.ch/data/briefbook.json` (fetch with `python3 tools/fetch_source.py url <URL> --max-chars 6000` or WebFetch, and build locally with `python3 site/build.py` to inspect the output if the fetch is walled).

**Questions.** Per entry: does it say what to do, what to look for in which telemetry class, and how to tell a benign lookalike? Are `actions[]` do-now tasks or generic advice? Is the entry short, or does it carry sentences no reader needs? Which sampled entries were marginal and should have been dropped or held to two sentences? Patterns across the sample count more than single defects. For the site: can an analyst find today's critical items in seconds, and can an agent read the labelled lines field by field from the JSON?

**Ruled out.** Do not edit entries. Past content is not reworked. Findings are about the rules and the site.

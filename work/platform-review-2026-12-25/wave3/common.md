# Wave 3 common brief (design lanes)

Repo root `/home/user/ctipilot`. You are a read-only design lane of a platform review. You edit nothing in the repository except your report under `work/platform-review-2026-12-25/wave3/` and scratch files under `work/platform-review-2026-12-25/scratch/<lane>/` (delete screenshots and large files before you finish, keep small scripts). Other agents are finishing an unrelated change in the same tree: build and experiment only in a copy (`cp -r` the parts you need to `/tmp/<lane>/`), never in place. Blank the reader keys for every command: `export JINA_API_KEYS= JINA_API_KEY=`. Never write under a past fire's `work/<run-id>/` directory.

The platform: an autonomous threat intelligence pipeline. Scheduled agents publish findings as entry files (`entries/YYYY-MM-DD/<slug>.md`, YAML frontmatter plus a markdown body). A static site (`site/build.py`, `site/assets/`) renders them. The landing page is the live brief: the entries of a reader-chosen window, with an aggregated list of action items. Readers are Tier 2/3 incident responders, threat hunters and detection engineers on shift, and automated triage agents. The data model is `docs/pipeline.md`, the composition rules are in `prompts/cti-run.md` Phase 4 and `prompts/entry-template.md`, the goals are in `docs/goals.md`, the decisions in `docs/adr/`.

The operator's feedback that you answer, verbatim:

"When an entry is update, this has similar attention on the live feed as new entries, try to show the most relevant information on the top. Also like not all updates are relevant on the live feed. Also improve the UI and the overall experience. It should be intuitive to analyse and consume the information. You can rework and improve the UI. Further entries are often a lot of text. Try to cut these down to the absolute essentials. Do no overload readers with AI slop. It must be highly relevant, keep all functionalities and important information but be simple and not overloaded. It must be highest quality and actionable with all relevant information. Do not have large walls of text. It must contain the core essential information and be relevant and actionable. Avoid large walls of text or AI slop. Very concise and to the point information is absolutely crucial. Humans are very fast overloaded."

Rules that bind every proposal:
- Hard invariants stay: no IOCs, every published claim verified, one entry per finding with a dated changelog, relevance discipline, English, the mechanical gate. A proposal may make them cheaper or sharper, never weaker.
- Nothing a responder needs is lost: who is affected and how to tell, what to do now, how to detect, what changed. Shorter means the same decisions with fewer words, not fewer facts.
- Past entries are not rewritten by this review. A change to an existing entry is made later by a fire or the weekly audit through that entry's changelog. Rendering may present old entries differently.
- Every existing URL, data file under `data/` and site function keeps working (search, filters, entity and product pages, the graph, the ATT&CK views, the threat model page, exports).
- Site identity (name, colours, tagline) comes from `config/branding.yaml`. No framework, no build dependency, no external request: the site is static HTML, CSS and plain JavaScript.
- Measure before you propose. Every recommendation carries a number from the store or a screenshot observation.

Writing: English, short active sentences, no em dashes, no semicolons.

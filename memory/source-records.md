---
name: source-records
description: Open before adding or changing a record in sources/sources.json, its health_cmd or content_scope, or when a source goes on answering but brings nothing
type: feedback
area: sources
---

# Settings of source records and their probes

## Rules

- **Treat a `coverage_gaps` row about a recipe gap as a repair order, not as a status, and once the recipe is fixed publish first coverage from the backlog at the top of the feed, with a sourcing note.** Why: a source can answer 200 for weeks and contribute nothing when its listing has no extractable dates (infoguard-labs hid a 22-CVE DACH disclosure for weeks).
- **Use the HTML listing fallback (`fetch_source.py sitemap <listing page> --prefix <post path>`) only for a feedless blog whose sitemap omits its posts or that has none.** Why: a dated sitemap or feed is always better. On 2026-12-06 the cases were ncc-research, cert-eu-blog, venarix and sans-newsbites.
- **Mark a tabloid or wire feed `content_scope: general-news` when you add it, and leave an IT press feed unmarked.** Why: in the general press a bare attack word means violence or war, while it-connect and next-ink headlines such as "Shadow à l'arrêt après des attaques" are real incidents.
- **Keep the CrowdStrike probe on the dated all-blog feed, not on the counter-adversary category page.** Why: the link parse of the category page picks up site navigation (2026-12-06).
- **When a national CERT moves to a new domain, add the domain to `NATIONAL_CERT_HOSTS` in `tools/check_run.py`.** Why: otherwise the single-source carve-out reports as unearned.

## Recorded elsewhere

- [tools/source_health.py](../tools/source_health.py): the content verdicts.
- [tools/plan_sweep.py](../tools/plan_sweep.py): what the probe reads and when a general-news feed counts as quiet.
- [prompts/cti-run.md](../prompts/cti-run.md): the standing repair order for `UNSOLVED` sources.

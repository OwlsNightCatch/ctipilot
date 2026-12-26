# Lane B: collection and discovery

Read `work/architecture-challenge-2026-12-26/spawn.common.md` first. Your report file is `work/architecture-challenge-2026-12-26/lanes/B.md`.

## Standard

The plain test of recall and latency against reference sets the fires did not write, and the collection-management practice in FIRST's CTI SIG curriculum (collection planning, source evaluation). Read the source text for the latter.

## Questions

1. Build a reference set for two past windows from sources the fires did not write: the CISA KEV additions, the advisories of the national CERTs the profile names, and the vendor PSIRT pages of the products the store covers. For each reference item: found or missed, and the hours from the first public signal to the entry.
2. Which source classes carry the finds, and which cost reads without a find? Which kind of event has no source at all?
3. Is a daily fire the right shape, or should a signal start work? What does the watch between fires change, and what would an event-driven design cost?
4. Where does discovery rest on one source, one recipe or one search engine, and what happens on the day it fails?

## Where to look

- Windows: use 2026-12-07 to 2026-12-13 and 2026-12-14 to 2026-12-20 (old enough that late entries have landed). Yesterday's review replayed the 12-25 window and studied latency of 39 critical or high entries (`work/platform-review-2026-12-25/lanes/`, find the discovery and latency lanes). Use its numbers. Your reference sets must come from outside the store.
- KEV: the public KEV JSON (the `cisa-kev` recipe in `tools/fetch_source.py`, `tools/kev_window_diff.py`). National CERTs: the ones named in `config/org-profile.yaml` and `sources/sources.json`. Vendor PSIRT: pick the ten vendors with the most entries in the store (`python3 tools/lookup.py`, or count `affected_products` in entry frontmatter).
- An item in the reference set counts only if it passes the relevance bar of the profile at critical or high. Say how you decided, and list the borderline ones apart.
- Found or missed: `python3 tools/lookup.py "<CVE or name>"`. Latency: the reference item's first public timestamp against the entry's `discovered_at`.
- Source yield: `sources/sources.json`, `state/source_health.json`, the discovery traces in `work/<run-id>/` findings files (which source first surfaced each published item), `python3 tools/window_review.py --since 2026-12-01`.
- The watch between fires: decision records 0035, 0046, 0051, 0052, `docs/routines.md`, `tools/revision_watch.py`, `tools/vuln.py watch`, `.github/workflows/`.
- Event-driven cost: take the cost of a fire from `python3 tools/fire_review.py --since 2026-12-01` and `docs/measurements/`. Estimate what a signal-started fire of one candidate would cost, from the per-candidate shares.
- Single points: the search engine behind `news-search`, the reader pool (out of credit since 12-24 per yesterday's review), each recipe. `python3 tools/source_health.py --help`.

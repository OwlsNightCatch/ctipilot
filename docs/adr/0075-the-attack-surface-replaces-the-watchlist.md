# 0075. The attack surface replaces the watchlist

- **Status:** accepted, amended by 0078
- **Date:** 2026-12-27
- **Deciders:** operator (decision D24 of 2026-12-27), platform review session of 2026-12-27 (design)

## Context

`config/org-profile.yaml` had two sections for one fact, what the organization runs and depends on. `watchlist` held products, suppliers and free-text interests. `attack_surface` held components, suppliers and services, and fed the same two sweeps since v4.157. [0030](0030-attack-surface-from-configuration-only.md) kept the old form valid and allowed only one of the two to be filled. The word stood on 278 lines outside the store and the work folders. No published entry was ever in because of the watchlist: 1,319 entries carry `watchlist_hit`, and all say `false`.

## Decision

The operator, on 2026-12-27: "Replace the watchlist with the attack surface and remove anything to the watchlists." The section `watchlist` is gone from the profile, and the attack surface does what it did. S1 sweeps its named components, S4 its suppliers, with the same bounds. An entry that is in because of a match carries `surface_hit: true` and the tag `attack-surface`. Standing interests have no key any more: they are standing questions of the threat model ([0034](0034-threat-model-directs-collection.md)). An instance whose profile still has a `watchlist` keeps working: its products and suppliers are read as components and suppliers, and one warning names the new home of each value.

This amends 0030, which stays in force otherwise: only the organization fills the block, and nothing scans.

## Consequences

An organization states a product once. The prompts, the tools, the site and the documents use one word. Interests of an old profile reach no fire until somebody writes them as `PIR-` records, and the warning says so. `watchlist_hit` stays on published entries and is read as the old name of `surface_hit`. In `briefbook.json` and `timeline.json` the key is now `surface_hit`. The reader's own watch list on the site is kept in the browser and is no configuration. The operator decided on it separately the same day (D25): it leaves with the redesign of the site.

## Alternatives rejected

- Keep both and refuse a profile that fills both: that was the state before, and it made each reader handle two forms.
- Move `interests` into `attack_surface`: a topic is nothing the organization runs, and the threat model already asks standing questions, tracks the answers and shows them.
- Fail on an old section: a pull would stop the fires of an instance over a renamed key.
- Rewrite `watchlist_hit` in the published entries: 1,319 changes for a value that is `false` everywhere.

## Reopen when

An organization needs a product watched that it does not run, or the last instance has moved its values (then the reading of the old section goes).

## Links

Amends [0030](0030-attack-surface-from-configuration-only.md) · CHANGELOG 4.166 · `tools/compose_prompts.py` (`fold_old_watchlist`) · `config/org-profile.yaml` · `docs/customization.md` · `work/platform-review-2026-12-27/decisions.md` D24

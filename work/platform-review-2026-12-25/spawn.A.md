# Fix set A: organization profile, scope exclusions and attack surface

Read `work/platform-review-2026-12-25/common-impl.md` first. It carries the rules, working style and output contract that bind you. Your report file is `impl/A.md`.

**Goal.** Two new blocks in the organization profile, both shipped empty, both provided only by the organization itself. `scope_exclusions` says "we do not run this" and lets a fire drop or shorten items on technologies the organization has declared absent. `attack_surface` says "we run this" and feeds the watchlist sweeps and the threat map (set B builds the map). The designs are in `lanes/L9.md` (read its schema, safeguards, validation and file-table sections, the findings F4, F6, F8 and F10 there) and `lanes/L10.md` (its config section on `attack_surface`).

**Your files.** `config/org-profile.yaml`, `tools/compose_prompts.py` (its `--selftest` included), new `tools/scope_rules.py` and `tools/test_scope_rules.py`, `tools/coverage_lookup.py` and `tools/test_coverage_lookup.py`, `docs/customization.md`. Running `python3 tools/compose_prompts.py --write` to re-render the managed blocks is yours too (with empty blocks the rendered prompts must stay byte-identical, verify with `git diff --stat`).

**Decisions already taken.**
1. `scope_exclusions: []` at top level. Rule fields: `id, name, match[], effect (drop|brief), reason, added, review_by` (at most 12 months after `added`). One dimension only: technologies not in use. No theme, region or sector rules.
2. A rule matches an item only when every affected product of the item is excluded. The tool marks, the agent decides.
3. Safeguards the rendered text and the tool both carry: never applied to an item confirmed or suspected exploited in the wild at high or critical severity, never to a supply-chain compromise that reaches a component the organization runs, never to a campaign by an actor that also targets the constituency. Every drop for scope is logged as `borderline-drop: <title> — scope:<rule-id>, …`.
4. An expired rule (past `review_by`) goes inactive with a warning, never a validation failure, because `check_run.py` loads the profile and a date must not stop publication. An unknown top-level profile key gets a warning (today a typo silently disables a feature).
5. `attack_surface`: `reviewed` (date), `publish` (default false: the site never shows the block's values unless true), `components[]` (name, vendor, class, exposure, criticality, notes), `suppliers[]`, `services[]`. Shipped empty. Named components and suppliers feed the existing watchlist renderers. The old `watchlist.products` and `watchlist.suppliers` stay accepted. Filling both forms is a validation error. `watchlist.interests` stays.
6. The same term in `scope_exclusions` and `attack_surface` is a validation error whose message says "here wins". A product missing from `attack_surface` is unknown, never excluded.
7. Rendered prompt text appears only when rules or components exist. With the empty default the rendered blocks do not change by a byte.
8. A component's `class` is validated against `site/product_classes.yaml` when that file exists (set B creates it: a mapping whose top-level `classes:` keys are the class ids). Do not create that file. Test with a temporary fixture.

**API other sets import (keep these names).** In `tools/scope_rules.py`: `load_rules(profile=None) -> list[dict]` (active rules only), `match(rules, products, exploited=False, severity=None) -> dict | None` (the matching rule or None, None whenever a safeguard applies), `load_attack_surface(profile=None) -> dict`. CLI: `python3 tools/scope_rules.py check` (validate and list active, expired and conflicting rules), `match "<product>"…`, `replay --since YYYY-MM-DD [--rules-file F]` (read-only replay over past fires' findings: items, entries and claims a rule set would have removed and any high or critical exploited item it would have touched). `coverage_lookup.py check` marks a candidate that an active rule matches with one line naming the rule.

**Measure.** Run `scope_rules.py replay --since 2026-12-11 --rules-file <L9's six sample rules>` (the sample is in `scratch/L9/`, keep it out of the config) and report the numbers next to L9's (24 of 435 items, 8 of 76 entries, 590 of 11,168 claims).

**Docs.** `docs/customization.md`: both blocks with worked examples for forks (generic examples such as "mainframe platform", never a real organization), the safeguards, the review-date rule, and the statement that no tool scans or probes an organization.

**Live replay in progress.** Four research agents are sweeping with the current tools until the files `work/2026-12-25T1220Z-replay/S1.ended_at` to `S4.ended_at` all exist. Until then do not edit `tools/coverage_lookup.py`. Do everything else first and that file last. Never write under `work/2026-12-25T1220Z-replay/`.

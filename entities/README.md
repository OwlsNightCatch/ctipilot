# entities/

`registry.yaml` is the global entity registry: the single controlled list of
named things the pipeline tracks — threat actors, campaigns, malware
families, offensive tools, named incidents, and recurring threat reports.

Its purpose is **canonical linkage**: every entry in `entries/` references
entities by registry key (e.g. `actor:shinyhunters`), agents look a name up
with `python3 tools/coverage_lookup.py entity "<name>"` before they use it
(never by reading the file, which is large), and the dedup gate matches candidate items against keys *and aliases* — so "UNC6240" and
"ShinyHunters" can never become two separately-tracked things.

Contract (normative version in [`docs/pipeline.md`](../docs/pipeline.md)):

- `key` = `<type>:<kebab-slug>`, `type ∈ {actor, campaign, malware, tool,
  incident, report, trend, policy, product}` (`product` records are
  maintained by `tools/sync_products.py` from entries' `affected_products[]`). Keys are permanent — entries
  reference them.
- `name` is the concise canonical entity name only — never the reporting
  vendor, never a headline sentence. Every other public name goes in
  `aliases`; collisions with any other entity's key, name, or aliases FAIL
  `tools/check_run.py`.
- `ambiguous_labels` (optional) lists the record's own name/aliases that are
  also ordinary vocabulary or another thing's name ("fingerprint", "Troy",
  the alias "Falcon"). They stay display and dedup labels but never attach
  an entry by prose matching. Only an explicit `entities[]` key does. Set it
  when registering such a name, not after the entity page has filled up
  with unrelated coverage.
- `summary` is a 1–3 sentence sourced definition. Attribution claims stay
  claim-attributed ("GTIG attributes…"), same as everywhere else.
- `relations` (optional) carries the entity's curated threat-graph edges:
  typed, directed, evidence-bound records `{to, type, source, note}` —
  `type` from the controlled vocabulary (`attributed-to`, `uses`,
  `exploits`, `affects`, `part-of`, `variant-of`, `successor-of`,
  `collaborates-with`, `overlaps-with`, `documented-in`, `related-to`;
  direction + endpoint constraints in `docs/pipeline.md` § Relationships),
  `to` an existing canonical key, `source` the entry id whose cited
  reporting establishes the connection. Symmetric types are stored once,
  on either endpoint. The untyped `related` list is retired —
  `check_run.py` FAILs it. Derived edges (entry co-occurrence,
  entity↔CVE, entity↔technique) are computed at render time and never
  stored. Rendered on entity pages and explorable at `/graph/`.
- `merged_into` (optional) marks a duplicate record as a tombstone pointing
  at its canonical entity. Tombstoned keys stay resolvable (published
  entries reference them) but new entries must use the canonical key.
  A record that no entry names (an orphan) may be deleted: a duplicate's
  names are folded into the canonical record's `aliases` first, and no
  relation, tombstone or threat model record may still point at it
  (docs/pipeline.md § Entity registry, "Deleting an orphan").
- CVEs are **not** registry entities (`state/cves_seen.json` + per-entry
  `cves[]` carry the CVE model). Regions / sectors / theme tags live in
  `site/taxonomy.yaml`.
- The main agent adds new entities in the same commit as the entries that
  first reference them. Never rename a key; add aliases instead — or, for
  a true duplicate, tombstone it with `merged_into`.

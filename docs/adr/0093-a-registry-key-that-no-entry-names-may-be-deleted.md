# 0093. A registry key that no entry names may be deleted

- **Status:** accepted
- **Date:** 2027-01-02
- **Deciders:** operator

## Context

Record 0011 made every registry key permanent and turned a duplicate into a tombstone. The reason was that entries and outside consumers refer to keys. That reason does not reach a record that no entry names. On 2027-01-02 the registry held 1,124 records that are not products, and 188 of them were named by no entry's `entities[]`: 72 incidents, 48 campaigns, 27 of the kind `policy`, 15 reports, 14 of the kind `trend`, 6 tools, 5 actors and 1 malware family. Seven of them were tombstones. Three were the target of another record's relation and 14 carried relations of their own (counted over `entities/registry.yaml` and the frontmatter of every entry file).

The texts disagreed. `docs/pipeline.md` and `entities/README.md` let an orphan duplicate be deleted. `AGENTS.md` and the intel prompt said that keys are permanent and never deleted. The operator was asked and answered on 2027-01-02: "Allow deleting orphans and cleaning up legacy and old stuff."

## Decision

A key that an entry names stays permanent and is never renamed or deleted. A record that no entry names in `entities[]` may be deleted, whether it is a duplicate, a tombstone or a record left behind by entries that are gone. Before it goes, a duplicate's names are folded into the canonical record's `aliases`, its relations and every edge that points at it are moved or removed, and no tombstone and no threat model record may still name it. Deleting is allowed and never owed. A `product:` record is not deleted by hand: `tools/sync_products.py` owns those records. No key is renamed.

## Consequences

The registry can lose what nothing uses, and the four texts say the same. The state merge already keeps a deletion when the other side left the record unchanged, and the gate already fails an edge or a tombstone that points at a missing key.

A deleted record takes its aliases and summary with it. A name that returns later is registered anew, perhaps under the same key. The record also leaves the entity index of the site and the STIX export, so a consumer that stored the object keeps a copy the export no longer carries. The rule deletes nothing by itself. The operator then had the orphans removed the same day: 174 records went (71 incidents, 48 campaigns, 27 of the kind `policy`, 14 of the kind `trend`, 14 reports), and 14 stayed. Twelve are actors, tools and a malware family, whose aliases resolve names that are likely to return. Two are the target of a sourced relation on a record that entries name, and deleting them would have removed that relation.

## Alternatives rejected

- Keep every key for good, as `AGENTS.md` said: the reason for permanence is that something refers to the key, and nothing refers to an orphan.
- Delete only orphan duplicates, as the two documents said: the operator's order covers legacy and old records as well.
- Have the gate delete orphans by itself: whether a record's aliases are still worth having is a judgement, and a deletion should appear in a commit a person or an audit made on purpose.

## Reopen when

A deleted key turns out to be named by something no check reads (a consumer's stored reference, a document), or deleted records keep being registered again under new keys, which would show in duplicate keys found by an audit.

## Links

CHANGELOG 4.178 · `docs/pipeline.md` "Entity registry", "Deleting an orphan" · `entities/README.md` · `AGENTS.md` (the rule on entity keys) · `prompts/cti-run.md` Phase 6 · `site/content_model.py` `validate_registry` · `tools/merge_state.py` `merge_registry` · amends [0011](0011-one-entity-registry-with-typed-relations.md)

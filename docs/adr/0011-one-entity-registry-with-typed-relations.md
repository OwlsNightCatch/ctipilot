# 0011. One entity registry with permanent keys and typed, sourced relations

- **Status:** accepted, amended by 0092
- **Date:** 2026-07-11
- **Deciders:** operator

## Context

A review of 376 registry records found vendor names used as campaign names, cut-off headlines as names, and the same actor registered twice under different keys. Links between entities were a flat `related` list. It said that two things were connected, never how or on what evidence.

## Decision

Every actor, campaign, malware, tool, incident, report and product has one permanent key in `entities/registry.yaml`. Alternate names are aliases. A duplicate becomes a tombstone that points to the surviving key. A relation is typed, directed and names the entry whose source states it. An overlap claim stays an overlap and is never upgraded to attribution. Co-occurrence is computed when the site is built and never stored. Products are attached only through `affected_products[]`, never by matching prose.

## Consequences

Dedup, entity pages, the graph and the STIX export share one namespace, and every edge can be checked. Merging products is an alias edit. Somebody must check aliases before each registration, and a common word as a name still causes false matches in prose (42 found on 2026-09-29).

## Alternatives rejected

- Rename keys when a better name appears: entries and external consumers refer to them.
- Keep the untyped list beside the typed one: a link without type or evidence was the defect, so the gate fails it.
- Match products in prose: products took 2,348 of 2,603 edges and drowned the actor graph.

## Reopen when

Proposed at backfill: when the file gets too large for one session to merge or for the build to load.

## Links

CHANGELOG 3.16, 3.20, 4.6, 4.15 · `docs/pipeline.md` "Entity registry" and "Relationships" · `.claude/memory/entity-registry-graph.md` · `.claude/memory/product-entities.md`

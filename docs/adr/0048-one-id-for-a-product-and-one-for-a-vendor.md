# 0048. One id for a product and one for a vendor

- **Status:** accepted
- **Date:** 2026-12-26
- **Deciders:** operator (request for a deterministic stream, rules and uniform names), session_01L6RbRT2QeEauGKTr7kDpoJ (platform review, design)

## Context

Rules, advisories, leads, entries and the site all speak about products and vendors. Records write them in many ways, for example "n/a", "Apache Software Foundation" or a firm's legal name, and entries carry free text in `affected_products[]`. The registry had an id for products and none for vendors. A rule for a vendor needs one.

## Decision

The id of a product is its key in the entity registry, `product:<slug>`. The id of a vendor is `vendor:<slug>` from the `vendors` list in `config/product-names.yaml`. The key of the naming table is the edition below the product, and only the profile uses it. Every other spelling is an alias for matching and is never shown as an id. A name that fits two products is ambiguous and gets no id, and so does an unknown one. Nothing invents an id, and no entry is edited for it.

## Consequences

One rule reaches a product however its record is written. 1,149 of the 1,151 product names in the entries lead to one id. In a replay of 30 days 269 of 289 leads carry a vendor id. The vendor list needs care: a vendor missing there has no id, and its leads show the record's own words. An instance has a registry of its own, so a product of the naming table may be missing in it without being an error.

## Alternatives rejected

- Vendors as a new kind of the entity registry: every entry, relation and page would have to treat it, for a use that is only matching.
- CPE names as the id: NVD had given one to 47 of 893 CVEs outside Microsoft and Chrome, after a median of 14 days.
- The names of OpenCVE as the id: they belong to another project and change with it. They stay as aliases for links.
- Rewriting `affected_products[]` in old entries: hundreds of changes to published entries without anything new for a reader.

## Reopen when

More than one lead in five over four weeks carries no vendor id, or two products get the same id by mistake.

## Links

`config/product-names.yaml` · `tools/vuln_names.py` · `python3 tools/vuln.py name` · `docs/vulnerability-layer.md` § One name for a product and one for a vendor · `work/platform-review-2026-12-25/wave5/V5.md` part D, `V6.md` · [0011](0011-one-entity-registry-with-typed-relations.md) · [0044](0044-a-computed-vulnerability-layer-beside-the-entries.md)

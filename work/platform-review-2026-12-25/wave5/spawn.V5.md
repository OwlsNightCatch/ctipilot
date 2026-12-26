# Lane V5: measure the sources and propose the design of step two

Read first: `work/platform-review-2026-12-25/wave5/common.md` (the order and the constraints), `wave4/rulings.md`, `docs/vulnerability-layer.md`, `docs/adr/0044` and `0045`, `config/product-names.yaml`, and skim `tools/vuln.py`, `tools/vuln_sources.py`. Earlier measurements: `wave4/V0.md` to `V3.md` (do not repeat them, build on them).

You edit no tracked file. You write `work/platform-review-2026-12-25/wave5/V5.md` and scratch under `/tmp/V5/` (deleted at the end). You have about 40 minutes of work: measure what decides the design, estimate the rest and say which is which.

## Part A: what each source adds, and how early

For the 24 products of `config/product-names.yaml` and the last 90 days:

1. **The OpenCVE knowledge base** (`github.com/opencve/opencve-kb`). How can it be read in bulk without naming a product: size and time of a shallow clone, of a sparse checkout of one year, of the GitHub tarball. How fast does it follow the CVE list (commit times against record times for 30 CVEs). What does it hold that the CVE record of the same CVE lacks for our products: NVD's CPE rows, merged `vendors`, `weaknesses`, Red Hat data, its `changes` list. Count: CVEs of the 90 days that concern one of the 24 products by the KB's `vendors` or CPE rows but are NOT found by the names in our table (and the reverse). Read 15 of each side and say who is right.
2. **NVD directly.** The bulk feeds (the yearly and the "modified" and "recent" files of the 2.0 JSON feeds) against the API (the API needs a product in the request, which the constraints forbid, so only bulk counts). Size, update rhythm, delay behind the CVE list, share of the 90 days' CVEs for our products that have CPE rows at all, and whether the KB already carries all of it.
3. **Vendor advisory feeds.** For each vendor of the 24 products: is there a machine-readable feed (CSAF with a provider-metadata file, CVRF, RSS, a JSON API), its address, format, whether it can be read whole without a key, and whether it states fixed versions and a statement like "not affected" (VEX). Use the BSI and CISA lists of CSAF providers as a start. Then measure lead time on real cases: for 20 critical or high vulnerability entries of the store from the last 60 days that concern these vendors (`python3 tools/lookup.py`), the first time each of these showed the flaw: the vendor's feed, the CVE record, the KB, NVD's CPE rows, CISA KEV, and the entry's `discovered_at`. A table, with the median lead of each source over the entry and over news.
4. **What is found before the news.** From the same 90 days: CVEs that a rule "product of the table, and (exploited, or CVSS at least 9.0, or automatable with total impact)" would have raised, and for each whether the store has an entry and when. How many would have been raised earlier than the entry, how many have no entry at all (read 10 of those: a real miss, or rightly dropped by the inclusion gate).

## Part B: a uniform name for vendors and products

The order: "it is essential that we have a uniform way on how products and vendor's are named". Today the table has its own `key` per product and the strings of the CVE records. Entries name products in `affected_products[]` as free official names. The site has product pages built from those.

1. Compare the candidates for one canonical id: the CPE pair `vendor:product` (what NVD and the KB use), the purl type and name, the CVE record's vendor and product strings, the CSAF product tree names. For the 24 products give each. Which one exists for every product, which is stable, which is ambiguous (one CPE product for several editions, several CPE products for one product).
2. Propose the scheme: the id form, where it stands (table, profile, rules, computed advisories, site), and how the free names of `affected_products[]` in 1,307 entries map to it at render time without editing an entry (measure: how many distinct product names does the store hold, how many map to one of the 24 by a normalising rule, how many are ambiguous). The registry must grow: say how a product that is not in the table gets an id (from the KB's vendor list, proposed by a fire, confirmed by a person).

## Part C: the rules

Propose the rule language for `vulnerability_layer.rules[]` in the profile and the default rules the platform ships (an empty list means the defaults):

- Fields a rule may test, all computed without a model: answer (`affected`, `fixed-installed`, `not-affected`, `cannot-tell`), exposure of the component (from the profile), CVSS base score and vector parts (with which source wins when they differ, and what happens when none exists), exploited (KEV, the record, the vendor), EPSS, CISA's automatable and technical impact, age, vendor and product id, criticality of the component.
- Three outcomes: `advisory` (a computed advisory, no agent), `analyse` (a candidate handed to the fire's agents for relevance, exploitation and details), `ignore`. The operator's example must be expressible in one line: CVSS above 9 and a product on the external attack surface.
- For the made-up profile and the 90 days: how many rows each default rule raises a week (an operator must be able to read the advisories, and a fire must be able to research the candidates: say what number is workable and tune the defaults to it).
- What a computed advisory contains, field by field, each with its source, and which sentence templates are safe without a model. What it must never say.

## Part D: risks and holes

Name what this design cannot see or gets wrong (CVSS missing or different by source, a vendor feed that changes format, a product named differently in each source, a CVE record published late, a flaw with no CVE id), and for each what the output shows instead of silence.

## Report

`wave5/V5.md`: a summary of at most 25 lines first (what to build, in order of value, what not to build and why), then the parts with their tables. Mark every number as measured or estimated. Return at most 15 lines.

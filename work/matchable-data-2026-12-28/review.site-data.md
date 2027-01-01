# Review: stream `site-data`, commit 2787ebeb0

Reviewer: independent, read `spawn.site-data.md`, `task.context.md`, `task.parts.md` § Part 6, `decisions.md` D10 to D12 and D22 to D41. Not read: `done.site-data.md`.
All builds and tests ran in scratch (`git archive` of the commit and of its parent). No file of the repo changed but this report.

Verdict: **lands after three small fixes.** The build side is sound: additive, deterministic, escaped, schemas hold on 411 real facts lines. The three must-fix points are all places where the contract page tells a matcher something the data does not hold.

## Must fix before this lands

### M1. The page calls every entry verified. 306 of 1,358 are labelled "not re-verified" by the site itself, and `data/entries.json` does not carry the mark

- Where: `docs/matching.md` l.11 ("Researched and verified by agents"), l.18 ("The entries are the verified statements"), l.20 ("The entry is the verified one"), l.113 ("1,358, each verified"). `site/build.py` l.5991 (`ENTRIES_COMMENT`), l.6029 `entry_index_record` (no such key). `site/schemas/entries.schema.json` description.
- Seen: `state/legacy_review.json` has 306 entries with the status `pending`. The build sets `legacy_unverified` on them (`site/build.py` l.12276), 306 built finding pages carry the section "Not re-verified", and `briefbook.json`, `alerts.json`, `actions.json` and the STIX extension carry `legacy_unverified: true` (`docs/pipeline.md` l.1934 to 1939). `grep -c legacy_unverified data/entries.json` is 0.
- Effect: step 2 of the page tells a matcher that on a disagreement "the entry is the verified one". For every fourth or fifth entry that is false, and the matcher cannot know which.
- Fix: `legacy_unverified: true` on the entry record where the build has it (the existing key name, optional in `site/data_keys.json` and the schema), one sentence on the page, and the true count in the coverage section.

### M2. Rule 3 of step 1 gives no id for 15 real products, because a folded key and the key it was folded into carry the same name

- Where: `docs/matching.md` l.56 ("two records that fit give no id. Follow `merged_into`."). The proof test reads it the same way: `site/test_build.py` l.5558 to 5559.
- Seen: over the built `products{}` (1,139 records) 15 names fit two records after lower case and one space. All 15 pairs are a record with `merged_into` and its target (`macos` → `product:apple-macos` and `product:macos`, `litellm`, `azure api management`, the Check Point management server, and eleven more). No name fits two different products. My matcher, which counts records as the page says, answers "2 records fit" for the inventory row `LiteLLM` and gives no id, so it finds none of its entries.
- Two honest readers disagree here: one follows `merged_into` first and counts keys, one counts records.
- Fix: one sentence ("follow `merged_into` first, then count the keys that remain"), and one case in the proof test with a name that stands on both records.

### M3. `versions[]` is promised as "single affected versions". 3% of its items are a range written as one text, on products with `ranges_complete: true`, and step 4 then answers "miss"

- Where: `docs/matching.md` l.38 and step 4, points 1 and 3. `site/schemas/vulns-facts.schema.json` l.195 ("Single affected versions").
- Seen: in the scratch store (411 lines made by `vuln_sources.trim` and `vuln_facts.build` from the cached records) 7 of 338 items are of the kind `"3.1.9-3.6.3"`, `"1.0-6.4.4"`, `"4.5.0-4.5.36"`, each on a product with `ranges_complete: true` and no range (CVE-2026-154643, -154647, -154682, -154704, -154967). Over the records of one week (3,652 lines, 5,167 products): 70 of 2,300 items, on 69 products. Step 4 on the product of CVE-2026-154643 with the installed version `3.5.0` gives **miss**. The record says it is affected.
- Latent today: none of those 69 products has a CPE name, a package with its collection or a `product_id`, so no inventory row reaches them as data. One alias in the naming table changes that (the registry already has `product:phoca-download-for-joomla`, the line says "Phoca Download extension for Joomla").
- Fix here: say on the page that an item of `versions[]` is the record's text and can be a range in words, and that a product with single versions only gives a miss only where every item is one version, else a follow-up. Fix for the facts stream (not this stream's file): `ranges_complete: false` where an item is two versions joined by a hyphen or a word.

## Should fix

- **S1. Several products of one line, one CVE, different results.** The page says what to do when a line and an entry disagree (report both), not when two items of one line do. CVE-2026-130409 lists `plug` twice with the same CPE name: once with a `semver` range that is complete, once with a `git` range that is not. Version 1.21.0 gets `miss` from the first and `follow-up` from the second. Red Hat lines repeat one CPE name over many packages, half with `default: unaffected`. Say how to fold results for one CVE (for example: a hit wins, then a follow-up, a miss only when every matched item is a miss). `docs/matching.md` § How to match.
- **S2. `default` is promised and no rule uses it.** `default: unaffected`, `ranges_complete: true`, no range and no version (Prisma Access and Cloud NGFW in CVE-2026-0343) is a follow-up by step 4.4, although the record says no version is affected. `default: affected` without a range is a follow-up too. Both are safe. A reader who takes l.38 at its word will write a hit for the second and a miss for the first. One sentence: `default` never decides, or it decides exactly these two cases.
- **S3. A follow-up means two different things.** 772 of 1,358 entries have no CVE row (292 threats, 254 incidents, 160 research, 21 annual reports). `product:microsoft-windows` matches 41 entries, 22 without a CVE row: 22 follow-ups that are "this finding names your product", not "the version could not be decided". `kind` is in the record and the page does not use it. Name the case (a fifth result, or "follow-up, reason: named").
- **S4. An entry record has no title.** A matcher that reports a hit or a follow-up on an entry has `id` and `permalink` only. `cves.json` has titles only in `by_entry[]`, the rows only for CVEs, `briefbook.json` for 35 days. `headline` in the record costs about 110 KB today and saves a second file.
- **S5. `site/data_keys.json` has no line for a facts part.** The brief asked for the keys of the index and of a facts part. The index got `coverage` and `facts_parts[]`. A part (`schema part lines unread`) and a line are promised by the schema only. Add `vulns/facts/…:` or say in the file that the schema is the promise.
- **S6. Three rules the schemas describe and do not hold.** Tried with the suite's checker and with a JSON Schema library, same answers: (a) a `cves[]` row with `affected_ranges` and without the other two keys is accepted by `entries.schema.json`, whose description says "together or not at all" (l.142). (b) `default: "maybe"` is accepted, the description names three words. (c) `links.kev[]` and `links.ref[]` accept `javascript:alert(1)`, while `summary_source` has `^https?://`. Each is one keyword the checker already knows (`enum`, `pattern`), (a) needs a `not` or a sentence that says the builder holds it.
- **S7. Tool neutral, same folder, not changed.** `site/stix_model.py` l.16, 33, 45, 100 still name OpenCTI in comments, while this commit replaced the same name in `site/build.py`, the feeds page, `site/README.md` and `docs/pipeline.md`. See the list under "Tool neutral" for the rest.
- **S8. Two "start here" for one reader.** `llms.txt` says "START HERE to match an inventory" at `entries.json`. `docs/matching.md` l.18 says "Read `index.json` first, then every file of `facts_parts[]`, then `entries.json`".
- **S9. The measured numbers have no way to repeat them.** `docs/matching.md` l.117: 2,995 lines, 4,397 products, 49% `vendor_id`, 18% package, 64% complete. My count over the rows published 2026-12-20 to 2026-12-26, same code, same cache: 3,652 lines, 5,167 products, 5.9% `product_id`, 43.7% `vendor_id`, 22.5% CPE (25% of the names in the older form), 19.7% package, 21.9% package URL, 67.6% complete. Same picture, other numbers. Say how the set was taken, or round ("about half", "about two thirds"). The other numbers of the section are exact: 1,358 entries, 1,139 products, 15 folded, 22 CPE, 3 package URL, 6 summaries, 1,869 of 1,872 names, 25,655 rows, `facts_since: null`.

## Notes

- **N1. Six finding pages on file changed, by design of point 3 of the brief.** The five entries of 2026-12-28 whose products have a summary get it under "Affected", and `2026-09-26/kiteworks-precautionary-shutdown-imminent-zero-day-warning` gets a whole new section "Affected", because it had no Exposure line. Its summary is a legacy text of 500 characters that tells the incident ("Emailed customers worldwide on 2026-09-25 …"), now shown as what the product is and published as `summary` in `entries.json`. D35 lets no fire change it: a point for the audit.
- **N2. Entry ranges almost never have a `scheme`** (only where the cited page names one). By l.100 no order is promised then, so a matcher without "an order of its own for that product" gets a follow-up from every entry range. My matcher did (case 4), and decided only with a flag on the inventory row (case 4b). This is the brief's decision and the page says it. It is still the place where two tools will differ most.
- **N3. A line and an entry meet only in the id, and 94% of line products have none.** 7 of 618 line products in the scratch store carry a text that equals a registry name or alias and have no `product_id` ("Forminator", "Ninja Forms", "dify", "PraisonAI", "ruflo", "Movable Type Advanced"). The inventory row `Forminator` gets `product:forminator` by rule 3, finds its entry, and does not find the line of CVE-2026-138453. The page says so (l.64). The naming table is the fix, not this stream.
- **N4. `collection` is compared as text.** `https://repo.maven.apache.org/maven2` matches, the same with a slash at the end does not (case 2c). 2 packages in the sample have no collection at all and can never match by package (case 2d). The page says "equal as text", so this is honest and narrow.
- **N5. `vendor_id` is published on lines and products and no file maps it to a name.** No rule uses it but `cpe_cut`, which uses the CPE vendor instead.
- **N6. `facts_parts[].damaged` is not on the page**, only `unread[]`.
- **N7. The build refuses an entry whose version holds markup** ("CONTENT VALIDATION FAILED … one version as the cited page prints it"). Stronger than escaping. A hostile `kev.added` that is no day is escaped and still lands in a `time` element's `datetime`. The store's writer never writes one.
- **N8. The commit carries a hunk of `docs/pipeline.md` about the gate** ("on the text as written and as the build loads it …") that belongs to the subject of ab72ef7dd, and the edited line 209 of that diff keeps an em dash that a reader of the docs page sees.
- **N9. The longest line of the scratch store has 17,633 bytes** (CVE-2026-5680, 50 products kept of 140). D5 says 16 KB. For the facts stream.
- **N10. The promise "keys are added, none renamed or removed while `schema` stays 1" is a new public contract.** Whether it wants a decision record is the coordinator's call.

## Point by point

| Brief point | Result |
|---|---|
| 1 `data/entries.json` | Built as decided. 1,358 records in id order, `schema: 1`, no structured key on a row that has none (0 of the 1,769 rows on file have one). 1,317,264 bytes |
| 2 `schema` | On 12 files (actions, alerts, attack, briefbook, changes, cve-history, cves, graph, graph-names, hunts, site, timeline), each +13 or +15 bytes. `threat-model.json` and `data/vulns/*` had it. `search.json` is a list and unchanged. STIX, MISP and ATT&CK layer files follow their own formats |
| 3 Products | `summary` and `summary_source` in `products{}` of `entries.json`. No products file of its own exists. The finding page shows the description and "Source" as a link |
| 4 Finding page | Built. "Versions as data" and "Public records" under Facts, closed blocks, existing components |
| 5 Schemas | 5 files, published under `data/schemas/` with `$id`, checked by a checker of the standard library. `data_keys.json` extended, but for S5 |
| 6 Contract | One page, every asked topic is there. M1 to M3, S1 to S3 |
| 7 Proof test | In `site/test_build.py`, five cases, reads built files only. Does not cover M2 |
| 8 Neutral words | Done in the four named places and four more (a second comment in `site/build.py`, two lines of `site/README.md`, one of `docs/pipeline.md`). S7 |
| 9 Docs | pipeline, vulnerability-layer, architecture, README, site/README, feeds page, llms.txt. No config key and no top-level path, so customization and the manifest are untouched, rightly |
| 10 Determinism | Holds |

## Be the matcher

Scratch store: the export, plus 411 facts lines made by the store's own code from `.cache/vuln/days/cvelist.git` (400 of the days 2026-12-21 to 23, 11 picked for cut lists, KEV and older rows), plus four entries with structured versions. Built, then matched with the file below (58 lines of code), which reads `data/entries.json`, `data/vulns/index.json` and the facts parts and nothing else.

```python
import json, re, sys
from pathlib import Path
D = Path(sys.argv[1]) / "data"
norm = lambda s: " ".join(str(s).lower().split())
def order(v, scheme, own):            # this tool's order: dotted numbers, for semver and where the inventory row says so
    if scheme not in ("semver", None) or (scheme is None and not own) or not re.fullmatch(r"\d+(\.\d+)*", v): return None
    return tuple(int(x) for x in v.split("."))
def cpe3(name):                        # step 2.1: type, vendor, product
    f = name.lower().split(":")
    return tuple(f[2:5]) if f[1] == "2.3" else (f[1].lstrip("/"), *f[2:4])
def holds(v, r, own):                  # step 4.2: True, False, or None when the versions cannot be ordered
    s, x = r.get("scheme"), order(v, r.get("scheme"), own)
    lo = () if r["introduced"] == "0" else order(r["introduced"], s, own)
    hi = order(r["fixed"], s, own) if "fixed" in r else order(r["last_affected"], s, own) if "last_affected" in r else ()
    if x is None or lo is None or hi is None: return None
    return lo <= x and (x < hi if "fixed" in r else x <= hi if "last_affected" in r else True)
def decide(v, ranges, versions, fixed, complete, line, own):   # step 4
    if v.strip() in [x.strip() for x in versions]: return "hit"
    got = [(r, holds(v, r, own)) for r in ranges]
    for r, h in got:
        if h:
            inside = any(holds(f, r, own) and f != r["introduced"] for f in fixed)
            return "follow-up" if line and not complete and inside else "hit"
    if any(h is None for _, h in got): return "follow-up"       # "you cannot order the versions"
    return "miss" if complete and (ranges or versions) else "follow-up"
def product_id(inv, products):         # step 1
    cut = lambda p: re.split(r"@", p)[0]
    by_cpe = [k for k, p in products.items() if inv.get("cpe") and ":".join(inv["cpe"].lower().split(":")[:5]) in p.get("cpe", [])]
    by_purl = [k for k, p in products.items() if inv.get("purl") and cut(inv["purl"]) in p.get("purl", [])]
    names = {norm(inv["product"]), norm(inv.get("vendor", "") + " " + inv["product"])}
    by_name = [k for k, p in products.items() if names & {norm(p["name"]), *map(norm, p.get("aliases", []))}]
    for how, found in (("cpe", by_cpe), ("purl", by_purl), ("name (a proposal)", by_name)):
        if len(found) == 1: return products[found[0]].get("merged_into", found[0]), how
        if found: return None, f"{len(found)} records fit by {how}"
    return None, "no record"
def match(inv):
    ej = json.loads((D / "entries.json").read_text()); idx = json.loads((D / "vulns/index.json").read_text())
    pid, how = product_id(inv, ej["products"]); out, own = [("product id", pid, how)], inv.get("own_order", False)
    for part in idx["facts_parts"]:    # step 2
        for line in json.loads((D / "vulns" / part["file"]).read_text())["lines"]:
            if line.get("cut"): out.append((line["id"], "line", "cut", f'{line["cut"]} products not kept'))
            for n, p in enumerate(line.get("affected", [])):
                by = ("cpe" if inv.get("cpe") and any(cpe3(c) == cpe3(inv["cpe"]) for c in p.get("cpe", [])) else
                      "package" if (inv.get("purl") and p.get("purl") and p["purl"].split("@")[0] == inv["purl"].split("@")[0]) or
                                   (inv.get("package") and p.get("package") == inv["package"] and p.get("collection") and p.get("collection") == inv.get("collection")) else
                      "id" if pid and p.get("product_id") == pid else None)
                if by: out.append((line["id"], f"line product {n}", by, decide(inv["version"], p.get("ranges", []), p.get("versions", []), p.get("fixed_versions", []), p["ranges_complete"], True, own)))
                elif p.get("cpe_cut") and inv.get("cpe") and any(cpe3(c)[:2] == cpe3(inv["cpe"])[:2] for c in p.get("cpe", [])):
                    out.append((line["id"], f"line product {n}", "cpe_cut", "follow-up"))
    for e in ej["entries"]:            # step 3
        if pid and any(a["product_id"] == pid for a in e["affected_products"]):
            for c in e["cves"] or [{"id": None}]:
                mine = [r for r in c.get("affected_ranges", []) if r["product_id"] == pid]
                out.append((c["id"], e["id"], "id", decide(inv["version"], mine, [], [], c["ranges_complete"], False, own) if mine else "follow-up"))
    return out
```

| # | Case | Inventory row | What happened | Page clear? |
|---|---|---|---|---|
| 1 | Exact CPE | `cpe:2.3:a:apache:roller:6.0.0` | Line CVE-2026-129488 hit by CPE, CVE-2026-134176 miss (range 6.1.6 to 6.1.7), a third line without a CPE name hit by id, scratch entry hit | Yes |
| 1b | CPE in the older form | `cpe:/a:apache:roller:6.0.0` | Same as 1 | Yes |
| 2 | Package URL | `pkg:maven/org.apache.syncope.core/syncope-core-spring@4.0.5` | Matched by package. Version a follow-up: my order does not read the bound `4.0.0-M0` | Yes (my order) |
| 2b | Package and collection | same package, `https://repo.maven.apache.org/maven2` | Matched | Yes |
| 2c | Collection with a slash at the end | | Nothing | N4 |
| 2d | Package without a collection in the record | `github.com/google/agentmesh` | Nothing, can never match | Said on the page |
| 3 | Product id, inside | Apache Roller 6.0.0 | Hit on lines and entry | Yes |
| 3b | On `last_affected` | 6.1.7 | Hit (bound is inside) | Yes |
| 3c | On `fixed` | 6.1.8 | Miss on the entry (bound is outside), miss on the lines | Yes |
| 3d | On `introduced` | 5.0.1 | Hit | Yes |
| 3e | Outside | 4.9 | Miss, lines and entry both complete | Yes |
| 3f | Vendor and product with one space | Apache + Roller | Id found by rule 3 | Yes |
| 4 | `last_affected` on an entry, no scheme | Pexip Infinity 38.1 | Follow-up: no order promised | N2 |
| 4b | Same with an order of my own | | Hit | N2 |
| 5 | Open range of an entry | 41.0 | Hit on the open row, miss on the other | Yes |
| 5b | Open range of a line, scheme `git` | plug 1.16.0 by CPE | Product 0 hit, product 1 follow-up | S1 |
| 5c | Same, after the fix | plug 1.21.0 | Product 0 miss, product 1 follow-up | S1 |
| 6 | `ranges_complete: false`, inside the one range | imperia CMS 9.2 | Hit | Yes |
| 6b | Same, the branch without a range | 10.1.0 | Follow-up, never a miss | Yes |
| 7 | Branch with a fixed version and no range | HaloPSA 2.214.3 | Follow-up. `fixed_versions` not compared, as the page says | Yes |
| 8 | Cut list | a model that may be among 29 left out | Nothing, and the line reported once as cut | Yes |
| 8b | `cpe_cut` | Nexus 3.70.0 by CPE | Matched on type, vendor and product, the cut does not matter then | Yes |
| 9 | Row listed, no facts line | Pexip CVEs of 2026-12-28 | Entry follow-ups only. 27,140 of 27,551 listed rows have no line in the scratch site, counted by reading every row part | Yes |
| 10 | Older than the window | flaskBlog (2024), CVE without a row | Line is on the site while its row is listed, product has no id and no CPE: nothing. No row: nothing | Yes |
| 11 | Named differently by two sources | Forminator | Id from the registry, entry found, line not | N3 |
| 11b | A folded key and its target | LiteLLM | No id: "2 records fit" | **M2** |
| 12 | A range written as one version | Astroid 3.5.0 (step 4 called on the product) | **Miss** | **M3** |
| 13 | `default: unaffected`, complete, nothing listed | Prisma Access | Follow-up | S2 |
| 14 | KEV line by id | Drupal core 11.4.2 | Hit on the line, 7 entry rows as follow-up (no structured keys on file) | Yes |

## The page against the data

Every field the page names exists in the built files under that name: checked on the scratch site for a line (`affected[]` with `vendor`, `product`, `vendor_id`, `product_id`, `cpe`, `package`, `purl`, `collection`, `default`, `ranges`, `versions`, `fixed_versions`, `ranges_complete`, `cpe_cut`, `versions_cut`, `cut`, `unstated`, `kev`, `links`), for the index (`parts[]`, `facts_parts[]` with `bytes` and `sha256`, `coverage` with its six named keys, `facts_since`), for a row (`status`, `entry`, `ref`) and for `entries.json`. `ranges_cut` did not occur in 411 lines. No entry points at a folded key, no `merged_into` points at a missing key, no CPE name or package URL stands on two product records. What the page says about order is honest: 347 of 725 ranges have the scheme `git`, 136 `custom`, and the page names both problems.

## Schemas

- Each of the five accepts its built file, on the real store and on the scratch store (38 row parts, 11 facts parts with 411 real lines): 0 defects with the suite's checker and 0 with a JSON Schema library (2020-12).
- 29 broken records by hand, one rule each: 25 refused by both, 1 accepted on purpose (an unknown key), 3 accepted that should not be (S6).
- The checker imports nothing new. A schema word it does not know raises, so no rule passes unchecked.
- An unknown key is allowed, and the page, `docs/pipeline.md` and each schema's description say so.
- Published under `data/schemas/<name>.schema.json` with that address as `$id`.

## Additive: parent build against this build, real store

Files only in the parent build: none. New: `data/entries.json`, `data/schemas/` (5), `about/docs/matching/index.html`. Changed: 25.

- 12 data files: the one key `schema: 1` added at the top, every other key and value equal (compared recursively). `search.json` byte identical.
- `llms.txt`: three lines added, none changed. `sitemap.xml`: one address added. `about/index.html`: one row added.
- `feeds/index.html`: one row added, two sentences without the product name.
- `about/docs/architecture/`, `pipeline/`, `vulnerability-layer/`: the doc edits.
- 6 finding pages: N1. No `stix.json`, `attack-layer.json`, `index.md`, feed, MISP or STIX file of any entry changed.

## Finding page and hostile text

Scratch entry with a facts line: ranges in words with versions as code, "Fixed in", "Every range that the cited pages state is listed" or "Incomplete: …" in both forms, each score with version, severity, who gave it and the vector, "CISA KEV: Listed on", "Behind the listing" as a link, the products as a link to `/vulnerabilities/?q=`, under "Computed from public records, not reviewed. They are not the sources of this finding."

Hostile store (an entry, two product records and one facts line with markup, a script tag, an attribute break, `javascript:`, `data:`, an address in pieces, a control byte, a direction override, a zero width character, an em dash): the page parses to no tag, no handler and no address that runs. The only links are the two real https addresses and the site's own. `summary_source` is absent from `entries.json` for both hostile values and "Described by" is absent from both product pages. `entries.json` holds the text as JSON data, with no control character. No inline style, and the only inline scripts are the two `application/ld+json` blocks every page had.

## Determinism

Commit build twice: `writes=0 skips=15741`. Scratch store with facts and hostile text, hashed and timed before and after a rebuild: 15,791 files, 0 changed in content, 0 in time, 0 added, 0 removed.

## Size

| | Bytes |
|---|---|
| `data/entries.json` | 1,317,264 (218,801 gzipped). Entries 1,205,847 (888 a record), products 109,379 (96 a record), comment 1,949 |
| `data/schemas/` | 26,226 in 5 files |
| `about/docs/matching/index.html` | 27,986 |
| 12 data files | +166 together |
| Site before | 308,985,424 (294.67 MiB) in 15,734 files |
| Site after | 310,365,643 (295.99 MiB) in 15,741 files |

In a year: 5.7 entries a day (1,358 in 238 days) are about 2,080 records, +1.85 MB. Records with structured versions are no larger than the mean (667 to 941 bytes in scratch). 4.8 products a day, now each with a summary and its source (about 300 bytes), +0.5 MB. So about 3.7 MB, 0.6 MB gzipped, written whole with every build.

## Tool neutral

The change itself names none. Elsewhere, outside the six content folders, used as a tool or an example:

- `site/stix_model.py` l.16, 33, 45, 100: OpenCTI (S7). Also `.claude/memory/stix-export-layer.md`, `prompts/architecture-challenge.md` l.130, 133, 160, `docs/adr/0062` (a record, history).
- `.claude/agents/cti-research.md` l.409: `Sysmon EID 1` and Windows event numbers as the example of a platform anchor.
- `docs/analytics.md`, `docs/customization.md`, `config/branding.yaml`, `site/README.md`: Umami Cloud, the analytics service this deployment configured.
- `docs/security.md` l.145: Dependabot, as a setting of the repository.
- Product names in `site/product_classes.yaml`, `config/well-known-products.yaml`, `sources/sources.json` and the registry are subject matter, not tools.

## Not built on purpose

No matcher in `tools/` or `site/` (the only one is the proof in the test file), no alert, no connector, no call to another system in the added code, no presence check, no TLP field.

## Commands, last lines

```
site/test_build.py            All tests passed.            (1,863 ok lines, exit 0)
site/test_components.py       All component tests passed.  (exit 0)
site/test_cve_pages.py        288 of 288 checks passed     (exit 0)
site/test_exports_guidance.py 53/53 passed                 (exit 0)
tools/test_filled_profile.py  54/54 passed in 44 s         (exit 0, in a throwaway git repository of the export)
tools/test_fork_sync.py       30/30 passed                 (exit 0, same. In the plain export 28/30: two tests need git)
site/build.py                 built … entries=1358 … writes=15741 skips=0 · site size: 296.0 MiB in 15741 files
site/build.py (second)        built … writes=0 skips=15741
tools/check_run.py --all      summary: 40 pass · 1 warn · 0 fail · 16 acknowledged (the warning is the duration of 2026-12-27T1406Z-audit; run in the throwaway repository, never in the working tree)
```

Each build tries `api.github.com` once and the sandbox refuses it. That is older than this change and nothing depends on it.

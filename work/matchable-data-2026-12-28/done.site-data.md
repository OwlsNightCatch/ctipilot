# Done: stream `site-data` (Part 6, the rest)

Implementer report. Branch `claude/steady-heron-r7m2`, nothing committed, pushed, stashed or reset. Base of the comparison: commit `94d5a101e`. The working tree was at `ab72ef7dd` when the last commands ran. No file under `entries/`, `runs/`, `retros/`, `state/`, `tools/`, `prompts/` or `.claude/` is changed. Scratch: `/tmp/claude-501/ctipilot-whdVao` (from `mktemp -d "$TMPDIR/ctipilot-XXXXXX"`).

## Files changed

| File | What |
|---|---|
| `site/build.py` | `DATA_SCHEMA`, `with_schema`, `ENTRIES_COMMENT`, `load_product_vendors`, `entry_index_record`, `build_entries_index`, `_http_address`, `write_schemas`, `facts_of`, `_FACTS`; the finding page parts `range_words`, `render_versions_data`, `render_record_facts`, `render_product_notes`; "Described by" on a product page; the feeds page row, `llms.txt`, `DOC_PAGES`; `schema` on 12 data files at write time; neutral words |
| `site/schemas/` (new) | `entries`, `cves`, `vulns-index`, `vulns-rows`, `vulns-facts`, each `<name>.schema.json` |
| `site/data_keys.json` | `schema` on every top path, the `entries:` paths, and the keys of `vulns/index` that the rows stream had left out (`coverage`, `facts_parts`, `facts_since`, `facts_unread`, `parts[].sha256`) |
| `site/test_build.py` | +607 lines, see Tests |
| `docs/matching.md` (new) | the contract page, published as `/about/docs/matching/` |
| `docs/pipeline.md` | two bullets in the list of data files (`data/entries.json`, `schema` and the schemas), one platform name made neutral |
| `docs/vulnerability-layer.md` | two bullets under "On the site" |
| `docs/architecture.md`, `docs/README.md` | one row each |
| `site/README.md` | the tree (`schemas/`, `entries.json`, `data/schemas/`), a part "Data for a tool that matches an inventory", neutral words |

Not touched, and why: `docs/customization.md` (no config key is new), `config/fork-manifest.yaml` (`site/` and `docs/` are listed, no new top-level path), `site/cve_stream.py`, `site/components.py`, `site/test_cve_pages.py`, `site/test_components.py` (no component and no CVE page changed, so every new test stands in `site/test_build.py`).

## What was built, point by point

1. **`data/entries.json`** (new, `schema: 1`): `{_comment, schema, generated_at, entries[], products{}}`. One record per entry, sorted by id. Structured keys only where the entry has them (`content_model.has_range_keys`), never an invented empty list. Each range gets the `product_id` of its product beside the entry's own keys.
2. **`schema: 1`** added at write time to: `actions`, `alerts`, `attack`, `briefbook`, `changes`, `cve-history`, `cves`, `graph`, `graph-names`, `hunts`, `site`, `timeline`. Already had it: `threat-model`, every file under `data/vulns/`. Could not get it: `data/search.json` (a list at the top) and `data/cves.csv` (a table). Not touched: STIX, MISP and Navigator files, which follow their own standards.
3. **Products.** There was no products file. By D23 the product records are the map `products{}` inside `data/entries.json`: `name`, `vendor_id`, and where the record has them `aliases[]`, `cpe[]`, `purl[]`, `summary`, `summary_source`. A folded key is `{name, merged_into}`. The finding page lists each product whose record has a summary in its "Affected" part: name (linked), what it is, "Source" as a link when `summary_source` is an http or https address in one piece. The product page gets one pair "Described by".
4. **Finding page, under Facts.** `Versions as data` (a closed block): per CVE row with the keys, each range in the words of `/vulnerabilities/` (`cve_stream.FACT_WORDS`), `Fixed in`, and one sentence: complete, "Incomplete: the cited pages say more…", or "Incomplete: no cited page states a range with its start…". `Public records` (a closed block), for each CVE with a facts line on the site: every score with version, severity, who gave it and the vector, the KEV listing with both days and the catalogue's word on ransomware, the addresses behind the listing and those tagged as an exploit (5 of a kind, then a link), and a link to the products and versions on `/vulnerabilities/?q=<id>`. First line of the block: "Computed from public records, not reviewed. They are not the sources of this finding." All three parts return "" without their data.
5. **Schemas** (JSON Schema draft 2020-12, plain files, no `$id` in the repository, the build adds the site's address as `$id`): published under `data/schemas/<name>.schema.json`. They allow a key they do not name, so a file may grow while `schema` stays 1. `site/data_keys.json` stays the guard against a lost key.
6. **`docs/matching.md`**: which file for what, what each field promises, four results (hit, miss, follow-up, nothing), four steps, the table of absent values, versions and order, where a person follows up, coverage with numbers, schemas.
7. **The proof**: below, in full.
8. **Neutral words**: `site/build.py` (the `cves_csv` docstring, two sentences of the feeds page, one comment), `site/README.md` (three places), `docs/pipeline.md` (one).
9. **Determinism**: a second build writes 0 files, in the test repository and on the real store.

## One record of each new or extended file

`data/entries.json`, an entry on file (no entry on file has structured keys yet):

```json
{"affected_products": [{"name": "Pexip Infinity", "product_id": "product:pexip-infinity", "vendor_id": null}],
 "cves": [{"affected": "All before 41.3, plus 42.0 and 42.1", "fixed": "42.2 and 41.3", "id": "CVE-2026-156884"}],
 "discovered_at": "2026-12-28T04:40:43Z", "id": "2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws",
 "kind": "vulnerability", "last_changed_at": "2026-12-28T04:40:43Z",
 "markdown_url": "https://ctipilot.ch/entries/2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws/index.md",
 "permalink": "https://ctipilot.ch/entries/2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws/",
 "priority": "high", "updated_at": null}
```

A `cves[]` row with the keys (the fixture entry of the test build):

```json
{"id": "CVE-2099-88004", "affected": "2.0.0 before 2.4.1, and the 3 branch before 3.1.2", "fixed": "2.4.1 and 3.1.2",
 "affected_ranges": [{"product": "Example Rowgate", "product_id": "product:rowgate", "introduced": "2.0.0", "fixed": "2.4.1"}],
 "fixed_versions": ["2.4.1", "3.1.2"], "ranges_complete": false}
```

`products{}`:

```json
{"product:pexip-infinity": {"name": "Pexip Infinity", "summary": "Video conferencing platform of Pexip that connects different communication systems (BSI CERT-Bund, 2026-12-22).", "vendor_id": null},
 "product:apache-tomcat": {"cpe": ["cpe:2.3:a:apache:tomcat"], "name": "Apache Tomcat", "purl": ["pkg:maven/org.apache.tomcat/tomcat"], "vendor_id": "vendor:apache"},
 "product:arista-velocloud-orchestrator-vco-on-prem": {"merged_into": "product:arista-velocloud-orchestrator-on-prem", "name": "Arista VeloCloud Orchestrator (VCO) On-Prem"},
 "product:rowgate": {"name": "Example Rowgate", "vendor_id": null, "aliases": ["Rowgate"], "summary": "A gateway for rows.", "summary_source": "https://vendor.example/rowgate"}}
```

(the last one is the fixture: no record on file has `summary_source` yet). An extended file, `data/site.json`: `{"cachebust": …, "counts": {…}, "github": {…}, "latest_entry": …, "schema": 1, "site_url": …}`. `data/schemas/entries.schema.json` opens with `{"$id": "https://ctipilot.ch/data/schemas/entries.schema.json", "$schema": "https://json-schema.org/draft/2020-12/schema", "title": "data/entries.json", …}`.

## Schemas, and what checks them

| Schema | File it is for | Rules |
|---|---|---|
| `entries.schema.json` | `data/entries.json` | 94 |
| `cves.schema.json` | `data/cves.json` | 81 |
| `vulns-index.schema.json` | `data/vulns/index.json` | 148 |
| `vulns-rows.schema.json` | `decided.json`, `on-file.json`, `older.json`, `day/<day>.json` | 61 |
| `vulns-facts.schema.json` | `facts/day/<day>.json`, `facts/older/<month>.json` | 80 |

`schema_defects` in `site/test_build.py` (standard library only) knows the words the schemas use (`$ref` into `$defs`, `type`, `enum`, `const`, `pattern`, `minimum`, `minItems`, `maxItems`, `required`, `properties`, `additionalProperties`, `propertyNames`, `items`, `not`) and raises on any other word, so no rule goes unchecked. `broken_records` walks a schema, breaks one whole valid record once for each rule (each `required` key counts as one) and asserts that the checker refuses each and that no rule is out of reach of the record. The whole-build test checks every built file against its schema (entries, CVEs, index, each row part, each facts part), the hostile build checks `entries.json` again, and the store test checks the entries file made from the real store.

Outside the suite I also ran the checker over the real build: 41 files (28,144 rows), no defect. The store has no facts line yet, so I made 2,995 lines in memory with `tools/vuln_facts.build` from the records of the CVEs of 2026-12-20 to 2026-12-26 in the local clone `.cache/vuln/days/cvelist.git` (no network, nothing written): every line passes `vulns-facts.schema.json`, and `render_record_facts` renders each one.

## The matching test, in full

It stands in the whole-build test of `site/test_build.py` and reads `_files`, the published files of the built fixture repository.

```python
    # The proof (docs/matching.md): an invented inventory against the built site, with the rules of that page and nothing else.
    # It reads published files only. The order of two versions is this inventory's own: numbers between dots. The site promises none.
    def _m_order(v: str) -> tuple:
        return tuple(int(x) for x in v.split("."))

    def _m_cpe(name: str) -> tuple:
        f = name.lower().split(":")
        return tuple(f[2:5]) if f[1] == "2.3" else (f[1].lstrip("/"), *f[2:4])

    def _m_in(v: str, r: dict) -> bool:
        return ((r["introduced"] == "0" or _m_order(r["introduced"]) <= _m_order(v)) and ("fixed" not in r or _m_order(v) < _m_order(r["fixed"]))
                and ("last_affected" not in r or _m_order(v) <= _m_order(r["last_affected"])))

    def _m_version(v: str, ranges: list, versions: list, fixed: list, complete: bool, line: bool) -> str:
        """Step 4 of the page."""
        if v in versions:
            return "hit"
        for r in ranges:
            if _m_in(v, r):
                inside = any(_m_in(f, r) and f != r["introduced"] for f in fixed)
                return "follow-up" if line and not complete and inside else "hit"
        return "miss" if complete and (ranges or versions) else "follow-up"

    def _m_match(inv: dict, files: dict) -> list:
        products = json.loads(files["data/entries.json"])["products"]
        named = [k for k, p in products.items() if inv["product"].lower() in [x.lower() for x in (p["name"], *p.get("aliases", []))]]  # step 1, rule 3
        pid = products[named[0]].get("merged_into", named[0]) if len(named) == 1 else None
        out = []
        for part in json.loads(files["data/vulns/index.json"])["facts_parts"]:          # step 2: the products of the facts lines
            for line in json.loads(files["data/vulns/" + part["file"]])["lines"]:
                for p in line.get("affected", []):
                    by = ("cpe" if inv.get("cpe") and any(_m_cpe(c) == _m_cpe(inv["cpe"]) for c in p.get("cpe", [])) else
                          "package" if inv.get("purl") and p.get("purl", "").split("@")[0] == inv["purl"].split("@")[0] else
                          "id" if pid and p.get("product_id") == pid else None)
                    if by:
                        out.append((line["id"], "line", by, _m_version(inv["version"], p.get("ranges", []), p.get("versions", []), p.get("fixed_versions", []), p["ranges_complete"], True)))
        for e in json.loads(files["data/entries.json"])["entries"]:                     # step 3: the findings
            if pid and any(a["product_id"] == pid for a in e["affected_products"]):
                for c in e["cves"] or [{"id": None}]:
                    mine = [r for r in c.get("affected_ranges", []) if r["product_id"] == pid]
                    out.append((c["id"], e["id"], "id", _m_version(inv["version"], mine, [], [], c["ranges_complete"], False) if mine else "follow-up"))
        return sorted(out, key=str)

    _M_CPE = "cpe:2.3:a:example:rowgate:{}:*:*:*:*:*:*:*"
    _M_ENTRY = "2026-06-30/full-ranges"
    for _what, _inv, _want in (
            ("a hit: the CPE name fits a line whose range holds the version, and the product id fits the line and the finding of another CVE, whose range holds it too, but that line has a fix inside its range",
             {"product": "Rowgate", "version": "2.3.0", "cpe": _M_CPE.format("2.3.0")},
             [("CVE-2099-88001", "line", "cpe", "hit"), ("CVE-2099-88004", _M_ENTRY, "id", "hit"), ("CVE-2099-88004", "line", "id", "follow-up")]),
            ("a miss: the line is complete and its range ends before the version, and nothing else decides it",
             {"product": "Rowgate", "version": "2.4.1", "cpe": _M_CPE.format("2.4.1")},
             [("CVE-2099-88001", "line", "cpe", "miss"), ("CVE-2099-88004", _M_ENTRY, "id", "follow-up"), ("CVE-2099-88004", "line", "id", "follow-up")]),
            ("an incomplete range: a version below the one range of the finding is a follow-up and never a miss",
             {"product": "Example Rowgate", "version": "1.9.0"}, [("CVE-2099-88004", _M_ENTRY, "id", "follow-up"), ("CVE-2099-88004", "line", "id", "follow-up")]),
            ("a branch without a range: the finding has the fix of the 3 branch and no range for it, so the version is a follow-up",
             {"product": "Old Rowgate", "version": "3.0.5"}, [("CVE-2099-88004", _M_ENTRY, "id", "follow-up"), ("CVE-2099-88004", "line", "id", "follow-up")]),
            ("nothing: a product that no record, line or finding names", {"product": "Rowlamp", "version": "2.3.0", "cpe": "cpe:2.3:a:example:rowlamp:2.3.0:*:*:*:*:*:*:*"}, [])):
        assert_eq(f"matching by docs/matching.md, {_what}", _m_match(_inv, _files), _want)
    assert_true("and the branch without a range has its fixed version in the data, for the reader who follows up",
                "3.1.2" in _ee[_M_ENTRY]["cves"][0]["fixed_versions"] and not any(r["introduced"].startswith("3") for r in _ee[_M_ENTRY]["cves"][0]["affected_ranges"]))
```

The fixture: facts line `CVE-2099-88001` (CPE name of Rowgate, range `2.0.0` to `2.4.1`, complete), facts line `CVE-2099-88004` (`product_id`, range `2.0.0` to `3.0.0` with the fix `2.4.1` inside, not complete), entry `2026-06-30/full-ranges` (range `2.0.0` to `2.4.1`, `fixed_versions` `2.4.1` and `3.1.2`, not complete).

## Tests added (all in `site/test_build.py`, 1,863 checks pass)

- **Schemas**: the checker itself, five schemas each with one broken record per rule, an unknown word refused, an unnamed key allowed.
- **`data/entries.json`** from fixture entries and a fixture registry: order, ids, tombstone, unknown name, a row with the keys and one without, the products map, vendor ids from a naming table file, a missing file.
- **Finding page**: with the keys (ranges in words, incomplete, complete, no range), with a facts line (scores, KEV, links, label, five addresses then a link), `unstated`, a line of another shape than the store writes. Without the keys the page is byte for byte the page with the three parts switched off.
- **Hostile text** in every new field: ranges, product names, schemes, summary, `summary_source`, every field of a facts line, a `javascript:` address, a control byte, a long dash, a placeholder of the renderer. Read by a parser the site does not use. The same in the whole hostile build.
- **The matching test** (above), **the second build** (writes=0 with `entries.json` and the schemas, as the existing assertion counts every file), **the store test** ("no entry on file reads differently").

## Proof for the entries on file

- Store test: 1,358 entries, 0 with versions as data, 6 with a described product. For every entry the three parts are empty unless the entry has their data, and its record in `entries.json` holds its own products, texts and last change, with the three keys only where the entry has them.
- Two builds of the real store in scratch, commit `94d5a101e` against the same tree with my files: no file gone. 7 new: `data/entries.json`, five schemas, `about/docs/matching/index.html`. 25 changed, each named:
  - 12 data files: the parsed content is equal but for `schema: 1` (compared key by key).
  - 6 of 1,358 entry pages: Kiteworks (2026-09-26), Blackboard LMS, imperia CMS, HaloPSA, MSPbots, Pexip Infinity (all 2026-12-28). One insertion each: the product with its summary. Kiteworks and Blackboard had no "Affected" part and get one that holds only this note. The other 1,352 entry pages are byte for byte the same.
  - `about/docs/pipeline/`, `vulnerability-layer/`, `architecture/`, `about/index.html`: my document edits. `feeds/index.html`, `llms.txt`, `sitemap.xml`: the new rows and the new page.
  - No entity page, daily page, feed file, STIX or MISP file, `data/search.json`, `data/cves.csv` or file under `data/vulns/` changed.

## Sizes

| | Before | After |
|---|---|---|
| Site | 308,984,908 bytes (294.7 MiB), 15,734 files | 310,364,854 bytes (296.0 MiB), 15,741 files |
| `data/entries.json` | none | 1,317,264 bytes (218,788 compressed with gzip) |
| `data/schemas/` | none | 26,226 bytes in 5 files |
| `about/docs/matching/index.html` | none | 27,986 bytes |
| 12 data files | | +13 to +15 bytes each |

`entries.json` is 888 bytes an entry and 96 bytes a product. At the store's growth (1,358 entries and 1,139 products in 230 days) that is about 2.1 MB more in a year, about 3.4 MB in all, and about 4 MB when every new CVE row carries ranges.

## Last lines of each command

```
python3 site/test_build.py             All tests passed.
python3 site/test_components.py        All component tests passed.
python3 site/test_cve_pages.py         288 of 288 checks passed
python3 site/test_exports_guidance.py  53/53 passed
python3 tools/test_filled_profile.py   54/54 passed in 43 s
python3 tools/test_fork_sync.py        30/30 passed
python3 tools/test_prompt_commands.py  8/8 passed
python3 site/build.py                  … writes=4 skips=15737 / site size: 296.0 MiB in 15741 files   (4: the last edit of docs/matching.md)
python3 site/build.py                  … writes=0 skips=15741 / site size: 296.0 MiB in 15741 files
python3 tools/check_run.py --all       summary: 40 pass · 1 warn · 0 fail · 16 acknowledged   (exit 0)
```

Neither build prints a warning. The one warning of the gate is main's own: `run-record: 2026-12-27T1406Z-audit: duration_seconds=325656`. Once during the work the gate failed on `test_the_scan_sees_what_the_build_sees`, a test of another implementer's uncommitted `tools/check_run.py`. With the committed gate and my site files it passed (133/133 in scratch), and after commit `ab72ef7dd` it passes in the tree.

`node site/browser_check.js`: node is here, no browser starts in the sandbox ("skip browser check: no browser starts here"). By hand: a finding page with "Versions as data" and "Public records" at 390 px and 1440 px (a long vector and a long address must wrap, not widen the page), the product note in "Affected", both blocks open and closed, `/about/docs/matching/` with its wide tables on a phone, and the new row of the feeds page.

## Commercial names found elsewhere (not changed)

Product names as the subject of intelligence (registry, sources, naming table, product lists, fixtures, audits) are not listed. Named as a tool, an example or a benchmark:

- `site/stix_model.py:16,33,45,100`: OpenCTI, as the reason for mapping choices. `site/misp_model.py:34`: PyMISP's feed generator.
- OpenCVE: `docs/vulnerability-layer.md` (nine lines, one heading), `docs/private-deployment.md:272`, `config/org-profile.yaml` (`opencve_url`, and a comment at 259 that names RHEL and Jira), `config/product-names.yaml` (key `opencve`), `tools/compose_prompts.py`, `tools/vuln.py:83,973,1064`.
- `prompts/architecture-challenge.md:130,133,160`: OpenCTI, MISP and OpenCVE as what to measure against.
- Decision records 0044, 0046, 0048, 0062 (accepted, never rewritten). `.claude/memory/stix-export-layer.md` and the operator's orders of 2026-12-25 (verbatim).
- `site/README.md`: "Twitter cards" (the name of a meta tag format) and Umami (the analytics script the site ships). Left as they are.

## Not done, not proven, and open questions

1. **No separate products file.** The brief speaks of "the products file". D23 decides one new file with one map of products, so the map is `products{}` in `data/entries.json` and its schema is a part of `entries.schema.json`. A file of its own is one function if the operator wants it.
2. **Nothing on file exercises the new parts yet.** No entry has structured versions and the store has no facts line. The page parts are proven on fixtures, the facts schema and the rendering also on 2,995 real lines made in memory.
3. **The finding page does not repeat the products and versions of a facts line.** The brief asks for scores, KEV and links. The products stand one link away on `/vulnerabilities/`.
4. **A hostile `summary_source` is dropped, not escaped**: an address that is not http or https in one piece is no link on a page and no key in `entries.json`.
5. **`vendor_id` of a product** is computed in the build with `tools/vuln_names.py` from `config/product-names.yaml` (571 of 1,124 live records have one). A file that does not parse gives a warning and no vendor id.
6. **Two rules of the contract page are my reading, not a decision on file**: a version inside a range of a facts line with `ranges_complete: false` and a fix inside is a follow-up, and a product with `cpe_cut` whose kept names share type and vendor with the inventory is a follow-up. Both keep a matcher from a wrong hit or a silent gap.
7. **The coverage numbers of `docs/matching.md` carry the date 2026-12-31** and age. `coverage` in `index.json` has the live values. The shares (6% with a product id, 23% with a CPE name, 64% complete) are my measurement on the 2,995 lines, and they replace the "one in six" of the gap report, which this sample does not confirm.
8. **The index schema is loose inside `words`, `families` and `rules.list`**: a matcher does not read them.
9. **Step 1, rule 3 (a name equals a name) is a proposal for a person**, by design. Only 22 product records have a CPE name and 3 a package URL, so most inventory products get their id this way.

## Fix round

After `review.site-data.md` and decisions D44 to D46. Nothing committed. Files changed: `site/build.py`, `site/test_build.py`, `site/data_keys.json`, `site/schemas/entries.schema.json`, `site/schemas/vulns-facts.schema.json`, `site/schemas/vulns-index.schema.json`, `site/stix_model.py` (comments only), `site/README.md`, `docs/matching.md`, `docs/pipeline.md` (two sentences about `data/entries.json`).

### What was asked, and what was done

| Point | Done |
|---|---|
| Must fix 1 (D45) | A record of `data/entries.json` has `legacy_unverified`, always there and a truth value, as `briefbook.json`, `alerts.json` and `actions.json` have it (`bool(entry.get("legacy_unverified"))`, set by `main()` from `state/legacy_review.json`). 306 of 1,358 records say `true`. The schema requires it, `site/data_keys.json` promises it. The file's `_comment`, the schema's description, `llms.txt`, `docs/matching.md` (the table, the reading order, the field list, the table of absent values, the follow-up list, coverage), `docs/pipeline.md` and `site/README.md` no longer call every entry verified: they say what the key means and that a matcher reports what such an entry states as not re-verified |
| Must fix 2 (D46) | Step 1 of the page: follow `merged_into` first, then count the keys that remain. One key is the id, two or more give none. The proof matcher does the same. The small repository has a second folded record whose name is an alias of its target, and the inventory row `Rowgate` of the first two cases fits both records: one test shows that counting records would give no id. On the real build 15 names fit two records and none fits two keys after `merged_into` |
| Must fix 3 (D44) | One sentence in the field list of a facts line: an item of `versions[]` is the record's text and can be a range in words, such a product is never complete, and a matcher compares an item as text only. The schema's description of `versions` says the same |
| Several products or ranges of one CVE | New paragraph "Several answers for one CVE" under step 4: decide each, the stronger result stands, hit before follow-up before miss. The proof matcher gives one result for a line. A fixture line has two products with one CPE name in the older form (a complete range, and `default: affected` without a version): a miss and a follow-up give a follow-up, a hit and a follow-up give a hit |
| `default` | New paragraph "`default` decides nothing": `affected` with nothing that holds the installed version is a follow-up and never a hit, with the reason, and `unaffected` and `unknown` change no result. Also a row in the table of absent values. The schema now holds the three words (`enum`) |
| An entry without a CVE row | Step 3 names it as a follow-up of another kind ("the finding names your product"), reported apart with `headline`, `kind` and `permalink`. A row in the table, a line in the follow-up list, and the count in coverage: 772 of 1,358 entries today (the store test prints it). The fixture incident names the product, has no CVE row and is the entry that no audit re-verified: the proof matcher reports it as `follow-up`, `not re-verified` |
| The two rules that were my reading | Stand on the page as they were. Point 6 of the list of open questions above is closed by the coordinator's decision |

### Should fix

| Item | Done |
|---|---|
| S4 title | `headline` in every record, with the meaning it has in the other data files (the entry's `headline`, not its `title`). No entry on file has an empty one. `data/entries.json` grows from 1,317,264 to 1,530,836 bytes |
| S5 key list | `site/data_keys.json` has `vulns/facts:` (`lines part schema unread`), `vulns/facts:lines[]` (`id`) and `vulns/facts:lines[].affected[]` (`ranges_complete`). The key test now reads every facts part as that one type. Only what is always there is promised: the other keys of a line stand only where the record gives them, and the schema names them |
| S6 (a) | `dependentRequired` on a `cves[]` row of `entries.schema.json`: each of the three structured keys needs the other two. The checker of the suite learned the word, and `broken_records` breaks each of the six pairs |
| S6 (b) | `default` is an `enum` of the three words. The store's writer writes no other (`tools/vuln_sources.py` l.271) |
| S6 (c) | `links.kev[]` and `links.ref[]` have `^https?://`. The store's writer lets no other address pass (`address()` in `tools/vuln_sources.py`) |
| S7 | See below |
| S8 | `llms.txt` says "START HERE to match an inventory" at the page How to match and no longer at `entries.json`, whose line points to the page for the reading order |
| S9 | The coverage section keeps its date. It gives 68.6% of the CVE records of thirty days (20,911 records) with every product complete, says that the number counts records and not products, and links record 0084. The shares of the products are rounded, and the page says why: two counts over the same week took the set differently (2,995 and 3,652 lines) |
| N6 | `damaged` on an item of `facts_parts[]` has a row in the table of absent values, and the schema describes it as `site/cve_stream.py` sets it |

Not built: N8 (the em dash on a line of `docs/pipeline.md` that is older than this change, and the hunk of another stream in the first commit) and N10 (whether the promise about `schema` wants a decision record: the coordinator's call). N1 to N5, N7 and N9 name no change for this stream.

### `site/stix_model.py`

Four comments changed, no code: "consumers (e.g. …)" is now "consumers of STIX bundles" (l.16), "ATT&CK / … convention" is "the ATT&CK convention" (l.32), "… rejects unknown types" is "consumers refuse unknown types" (l.45), "(… supports both)" is "(consumers of STIX bundles accept both)" (l.100). Proof that no output byte changes: the syntax tree of the file without its module docstring equals that of the committed file, the docstring is read nowhere, and the two scratch builds below differ in no STIX file.

### Proof

Scratch trees from `git archive HEAD` (e074f1b88), one of them with this stream's files and only this stream's two hunks of `docs/pipeline.md`. Both built:

- 15,741 files in both, none gone, none new. 7 differ: `data/entries.json`, the three schemas under `data/schemas/`, `about/docs/matching/index.html`, `about/docs/pipeline/index.html`, `llms.txt`. No page of an entry, no feed, no STIX or MISP file.
- `data/entries.json`: `products{}` and `generated_at` equal. Between the records only `headline` and `legacy_unverified` differ, and the `_comment`. 306 records marked, 772 without a CVE row, no empty headline. Against the built `briefbook.json` (275 records), `alerts.json` (83) and `actions.json` (147): the mark and the headline of every shared entry are equal.
- The store test in `site/test_build.py` prints: "1358 entries on file: 0 with versions as data, 6 with a described product, 306 marked as not re-verified, 772 without a CVE row, and every other page as before".

### Commands, last lines

```
site/test_build.py            All tests passed.            (1,964 ok lines, exit 0, in the working tree and in the scratch tree)
site/test_components.py       All component tests passed.  (exit 0)
site/test_cve_pages.py        288 of 288 checks passed     (exit 0)
site/test_exports_guidance.py 53/53 passed                 (exit 0)
tools/test_filled_profile.py  54/54 passed in 62 s         (exit 0)
tools/test_fork_sync.py       30/30 passed                 (exit 0)
tools/test_prompt_commands.py 8/8 passed                   (exit 0)
site/build.py                 writes=11 skips=15730 · site size: 296.2 MiB in 15741 files, no warning
site/build.py (second)        writes=0 skips=15741, no warning
tools/check_run.py --all      summary: 40 pass · 1 warn · 0 fail · 16 acknowledged (exit 0, the warning is the duration of 2026-12-27T1406Z-audit)
```

A first run of `site/test_build.py` in the working tree failed in the small repository's build on "markdown placeholder leak in about/prompts/check-run-fixes/index.html". That was the other implementer's `prompts/check-run-fixes.md` while it was half done. It passed in the scratch tree without that file, and in the working tree once their file was finished. `node site/browser_check.js`: no browser starts in the sandbox.

### Open

1. `legacy_unverified: false` covers two cases the data does not tell apart: an entry that a fire's verifier passed, and a migrated entry that an audit re-verified. The other data files have the same limit.
2. The 65 entries with the status `unaudited` in `state/legacy_review.json` (high and critical entries no audit has read claim by claim) are `false`, as in every other data file.
3. The rounded shares of products in the coverage section are still my measurement and the reviewer's, not a number a command of the repository prints.
4. `docs/pipeline.md` in the working tree holds four uncommitted hunks. Two are this stream's (at l.1880 and l.1946, about `data/entries.json`). The two about the gate (at l.2168 and l.2184) belong to the stream of commit 46560fc18.
5. **N10, after the coordinator's call:** records 0084 and 0085 are completed, no number taken and no standing decision changed. 0084 gained the site side of the facts (the lines of the listed rows in parts of their own with `sha256` in the index, `state/cve_facts/` as the complete set, `FACTS_ON_SITE` as the switch, two rejected alternatives with the reasons of D22 and D39, one reopen line).
6. 0085 gained the machine side (`data/entries.json` by D23, the schemas and their checker by D24, `schema` and its promise, `docs/matching.md` as the contract and no matcher, two rejected alternatives, one reopen line: a key that changes its meaning raises `schema` and gets a record).
7. `python3 tools/adr.py index`: already matches. `check`: 86 records, 0 problems. `site/test_build.py`: All tests passed (1,964 ok). `site/build.py`: `writes=2` (the two record pages), then `writes=0 skips=15770`, no warning.

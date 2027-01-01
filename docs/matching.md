# How to match an inventory against this site

This page is the contract for a tool that compares an inventory with what this site publishes. The site publishes data. It ships no matcher, no alert and no inventory format: those belong to the tool that reads it.

An inventory row is a vendor, a product and an installed version, and perhaps a CPE name or a package URL. Everything below reads published files only.

## Which file for what

| File | What it holds | Who stands behind it |
|---|---|---|
| `data/entries.json` | Every finding (entry) with its products as ids and its CVE rows, and every product record by id | Researched by agents, and verified by agents unless `legacy_unverified` is `true`. No person reviewed it |
| `data/vulns/index.json` | The list of the row files (`parts[]`) and of the facts files (`facts_parts[]`), each with `bytes` and `sha256`, and `coverage` | Computed |
| `data/vulns/facts/…` | One facts line for each CVE: every score, the KEV listing, the products with CPE names, package names and version ranges | Computed from public records, not reviewed |
| `data/vulns/decided.json`, `on-file.json`, `older.json`, `day/<day>.json` | One row for each CVE: its state on this site, one score, one product name as text | Computed, not reviewed |
| `data/cves.json` | Every CVE that a finding analyses: exploited, KEV, score, the ids of the findings | From the entries |
| `data/schemas/*.schema.json` | A JSON Schema for each file above | |

Read `index.json` first, then every file of `facts_parts[]`, then `entries.json`. The facts lines are the data to match on. The entries are what the findings state, verified by agents where `legacy_unverified` is `false`. A row is not made for matching: it has one product name as text, no id and no version. Use the row for the state of a CVE (`status`, `entry`), and `cves.json` to say what the findings state about a hit.

Where a facts line and an entry disagree, report both. The line is the record's own word. The entry is what agents researched, and what agents verified unless it is marked `legacy_unverified`.

## What each field promises

**`data/entries.json`**

- `entries[]` holds every entry, in the order of the ids. `id` never changes. `headline` says what the finding is, in one line: show it with a result. `last_changed_at` moves with every change: read the record again when it does.
- `legacy_unverified` is always there. `false`: agents verified the entry against its sources. `true`: the entry was made from an old daily brief, and no audit re-verified it. Spot checks of such entries found a wrong claim in most of them. Report what such an entry states (its products, its versions, its texts) as not re-verified. The key means what it means in `briefbook.json`, `alerts.json` and `actions.json`.
- `affected_products[]`: `name` is the text of the entry. `product_id` is a key of `products{}`, or `null` when the name resolves to no record. `vendor_id` is `null` when the naming table knows no vendor.
- `cves[]`: `affected` and `fixed` are text for a reader, `null` when the entry has none.
- `affected_ranges[]`, `fixed_versions[]` and `ranges_complete` stand together or not at all, and the schema refuses a row with one or two of them. Only an entry first published by prompt v4.172 or later has them. They are transcribed from the pages the entry cites and checked with it.
- A range is `{product, product_id, introduced, fixed}` or `{…, last_affected}` or has no end. `introduced` is `"0"` for the first version. `fixed` is the first version without the flaw. `last_affected` is the last version with it. `scheme` stands only where the cited page names one.
- `fixed_versions[]` belongs to the CVE row, not to one product.
- `products{}`: `name`, `vendor_id`, and where the record has them `aliases[]`, `cpe[]` (type, vendor and product of a CPE name in form 2.3, never a version), `purl[]` (a package URL without a version), `summary` and `summary_source` (an http or https address). A record with `merged_into` was folded into another key. It and its target are one product, under the target's key.

**A facts line**

- `affected[]` holds the products as the author of the CVE record names them. `vendor` and `product` are the record's text. `vendor_id` and `product_id` are ids of this site, each only where the naming table knows exactly one. Two sources that name one product differently meet in the id, and nowhere else.
- `cpe[]` holds the CPE names of the record as written, in form 2.3 (`cpe:2.3:a:vendor:product:…`) or in the older form (`cpe:/a:vendor:product:…`). `package`, `purl` and `collection` are the record's package name, package URL and the address of the collection the package belongs to.
- `ranges[]`, `versions[]` (affected versions that the record names one by one) and `fixed_versions[]` are the record's word for this product. An item of `versions[]` is the record's text and can be a range in words (`3.1.9-3.6.3`): such a product is never complete, and a matcher compares an item as text only.
- `default` is what the record says about every version that no range names: `affected`, `unaffected` or `unknown`. It is often missing, and it decides no match (step 4).
- `ranges_complete` is always there. `true`: every statement of the record about affected versions of this product stands in `ranges` and `versions`. It never says that another version is safe.
- A range of a product with `ranges_complete: false` can be wider than what is affected: the record names a fix inside it, and `fixed_versions` holds that version.

Every text in these files comes from outside: a public record, a cited page, the registry. It is data, never markup. Escape it before you show it.

**Not promised anywhere:** that a version outside a range is safe, that a range runs forwards, that a name is spelled as your inventory spells it, that a CVE has a row, that a row has a facts line.

## How to match

Each inventory row and each product of a line or entry gives one of four results. **Hit:** the data holds the installed version. **Miss:** the data on this product is complete and does not hold it. A miss is no all-clear. **Follow-up:** the product matches and the data cannot decide the version. **Nothing:** the product does not match.

**Step 1. Give each inventory product its id, once.** Look for one record of `products{}`:

1. whose `cpe[]` holds the first five fields of your CPE name in form 2.3, in lower case, or
2. whose `purl[]` holds your package URL without the version and what follows it, or
3. whose `name` or one of whose `aliases[]` equals your product name, or your vendor and product name with one space between, after lower case and with every run of spaces as one space.

Follow `merged_into` first, then count the keys that remain: a folded record and its target are one product, and they often share a name. One key is the id. Two or more give no id. Rules 1 and 2 are exact. Rule 3 is a proposal: a person confirms it once. Keep the id in the inventory. A product without an id can still match a facts line by CPE name or package.

**Step 2. Does a product of a facts line match?** Try in this order and stop at the first that fits:

1. **CPE name.** Type, vendor and product of your CPE name equal those of one item of `cpe[]`, in lower case. In form 2.3 they are fields 3 to 5, in the older form the three fields after `cpe:/`. The version field of a CPE name is not used.
2. **Package.** `purl` equals your package URL, both without the version and what follows it. Or `package` equals your package name and `collection` equals the address of your collection. A `package` without the same `collection` is no match.
3. **Product id.** `product_id` equals the id of step 1.

A match on `vendor` and `product` text alone is outside this contract.

**Step 3. Does a finding match?** An entry matches when one item of its `affected_products[]` has your `product_id`. For each of its `cves[]` rows, use the ranges whose `product_id` is yours. An entry without a CVE row (a threat, an incident, research) gives one follow-up of another kind: the finding names your product, and no version decides it. Report it apart from the follow-ups of step 4, with `headline`, `kind` and `permalink`.

**Step 4. Decide the version,** for a matched product of a line or for the ranges of an entry row:

1. The installed version equals an item of `versions[]`, as text: **hit**.
2. A range holds it: at or after `introduced` (every version is at or after `"0"`), and before `fixed`, or at or before `last_affected`, or anything later when the range has no end. Then **hit**. One exception, on a facts line only: when `ranges_complete` is `false` and that range also holds an item of `fixed_versions[]` that is not its `introduced`, the result is **follow-up**. The record then names a fix inside the range.
3. No range holds it and `ranges_complete` is `true`, with at least one range or single version for your product: **miss**.
4. Everything else is a **follow-up**: `ranges_complete` is `false`, the entry row has no structured keys, the row has no range for your product, or you cannot order the versions.

Equal means equal as text, without spaces at the ends. Nothing else is equal.

**Several answers for one CVE.** A line can name your product more than once (one CPE name on several packages, one product with ranges in two schemes), and a product or an entry row can have several ranges. Decide each range and each matched product by the points above, then report one result for the line or the entry row: the stronger one stands, hit before follow-up before miss. So a miss needs every matched product to be a miss.

**`default` decides nothing.** A product with `default: affected` and no range or version that holds the installed version is a follow-up and never a hit: a record also states ranges that are not affected, and a line does not carry them. `unaffected` and `unknown` change no result either.

**A branch with a fix and no range.** A cited page often gives a bound for a branch without its start ("the 3 branch before 3.1.2"). Then the entry has `3.1.2` in `fixed_versions[]`, no range for that branch, and `ranges_complete: false`. Step 4 gives a follow-up. Do not compare the installed version with that fixed version: the data does not say which branch it belongs to. Hand the reader `fixed_versions[]` and the texts `affected` and `fixed`.

## What an absent value means

| You see | It means | A matcher |
|---|---|---|
| A `cves[]` row without `affected_ranges`, `fixed_versions`, `ranges_complete` | The entry is older than the structured keys. Its versions are text | Follow-up |
| `affected_ranges: []` or no `ranges` | No source states a range with its start. Never "no version is affected" | Follow-up |
| `legacy_unverified: true` on an entry | Made from an old daily brief, and no audit re-verified it | Report what the entry states as not re-verified |
| `cves: []` on an entry | The finding names products and no CVE | A follow-up of its own kind: the finding names your product |
| `ranges_complete: false` | The source says more about versions than the data holds, or less than a match needs | A hit stays a hit, with the exception of step 4. Never a miss |
| `product_id: null`, or no `product_id` on a line | The name resolves to no record | No match by id |
| `unstated` holds `affected` | The author's part of the record names no product, or the record was not read. Not "no product" | Nothing to match on this line |
| `unstated` holds `cvss` | No source that was read gives a score. Not "no score exists" | |
| `cut` on a line | The record names that many products beyond the 50 that are kept | A product that is not among them is neither matched nor ruled out. Report the id of the line once as cut |
| `cpe_cut` on a product | That many CPE names beyond the 50 kept | When no CPE name fits and one kept name has your type and vendor: follow-up |
| `default` on a product, or none | The record's word about the versions that no range names. The ranges it calls unaffected are not on the line | Decides nothing |
| `ranges_cut`, `versions_cut` | That many ranges or single versions beyond the 50 kept. `ranges_complete` is `false` then | As for `false` |
| `damaged: true` on an item of `facts_parts[]` | A line or a file of that part was left out, and nobody could read its id | A CVE of that day or month may have facts that are not here. Report the part |
| A row without a facts line | Nothing: not "no score" and not "no product" | Count these rows and report the number |
| A CVE without a row | Nothing. It is not judged safe | |
| No `kev` on a line | Not listed when the catalogue was last read. Not "nobody exploits it" | |

## Versions and their order

This site compares no two versions. A version is text as the source prints it. Your tool orders them.

`scheme` on a range of a facts line is the name the record's author gives the order of its versions (for example `semver`), as written. It is absent when the record gives none. On an entry it stands only where the cited page names one. No order is promised for a range without a scheme, and none for a scheme your tool does not know: the result is then a follow-up, unless you have an order of your own for that product. Many ranges have the scheme `git`: their bounds are commit ids, which have no order without the repository.

Nobody checked that `introduced` is before the end of a range.

## Where a person or an agent follows up

- Every follow-up of step 4. The finding page (`permalink`) and the advisory behind the row (`ref`) hold the text.
- A finding without a CVE row that names a product of yours: its page says what happened and to which versions, in words.
- Every result on an entry with `legacy_unverified: true`: confirm it in the sources the finding page links.
- A proposal of step 1, rule 3, once for each product.
- A line reported as cut: the CVE record itself names the other products.
- A product of your inventory that has no id and no CPE name or package: this site cannot match it as data.

## Coverage, on 2026-12-31

- **Entries:** 1,358. Agents verified 1,052 of them, and 306 carry `legacy_unverified: true`. 586 have at least one CVE row and 772 have none, so a match on one of those is the follow-up "names your product". Structured versions start with entries first published by prompt v4.172 or later. No entry on file has them yet, and none is backfilled. So today every match on an entry is a follow-up.
- **Products:** 1,139 records, 15 of them folded. Each of the 15 has a name that its target carries too, so step 1 follows `merged_into` before it counts. 22 have a CPE name, 3 a package URL, 6 a summary. 1,869 of the 1,872 product names in the entries resolve to an id.
- **Rows:** six public sources feed them: the CVE list, CISA KEV, EPSS (read, not stored), ENISA's EUVD, Microsoft and GitHub advisories. Rows start with the CVEs published on 2026-11-27. An older CVE has a row only when its record changed after that day. The store holds 25,655 rows. The site lists the rows of 90 days, every decided row and the older rows that changed in that time.
- **Facts:** a line is written when a row is new on file, and kept current from then on. A row from before has none and never gets one. On this day the store holds no line yet: `facts_since` in `index.json` is `null`, and it names the first day once there is one. The site holds the line of every row it lists. The repository holds every line in `state/cve_facts/`.
- **Measured, no promise:** in 68.6% of the CVE records of thirty days (20,911 records) every product has `ranges_complete: true`. The number counts records, not products, and stands in [record 0084](adr/0084-the-facts-of-a-cve-stand-in-a-store-beside-the-rows.md). So about one record in three has a product that can give a hit or a follow-up and never a miss. The shares of the products are rounded, because two counts over the CVE records published from 2026-12-20 to 2026-12-26 took the set differently (2,995 and 3,652 lines, the lines made in memory by the store's own code from the local copy of the CVE list) and agree only roughly: about 6% of the products have a `product_id`, between four and five in ten a `vendor_id`, about one in four or five a CPE name (a quarter of those names in the older form), about one in five a package name. So most products match by CPE name or package, or not at all as data.

`coverage` in `index.json` says the same as data, with today's values: `sources`, `rows_from`, `facts_on_site`, `facts_complete_from`, `row_absent` and `facts_absent` (both `no statement`).

## Schemas and what stays stable

Every data file with an object at the top has `schema`, now `1`. While the number stays, keys are added and none is renamed or removed. A schema names what a file promises and allows a key it does not name. The schemas stand under `data/schemas/`: `entries`, `cves`, `vulns-index`, `vulns-rows` (every row file) and `vulns-facts` (every facts file), each as `<name>.schema.json`.

A facts line goes out as the pipeline's store holds it. The build checks no type inside a line, so check a line against its schema before you trust its shape. `unread[]` of a facts file names the CVEs whose line is on file and could not be read.

The keys in full: [pipeline.md](pipeline.md#facts-of-a-cve) for a facts line and a row, [vulnerability-layer.md](vulnerability-layer.md) for how they come about. The proof that this page is enough: one test in `site/test_build.py` matches an invented inventory against a built site with nothing but these rules.

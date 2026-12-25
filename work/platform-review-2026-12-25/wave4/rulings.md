# Wave 4 rulings of the commander

Source: `wave4/V3.md` (design and proof), on `V0.md`, `V1.md`, `V2.md`. Where this file and the reports differ, this file decides.

1. **Two layers, never mixed.** Entries stay researched, verified and gated. Beside them a computed vulnerability layer with no model in the loop. Its output is marked as computed and not reviewed, every value with its source and time. A computed row never becomes an entry by itself and never enters the feed.
2. **The base is the upstream sources read directly**: the CVE list (with CISA's SSVC and KEV data inside the record), the KEV catalogue, EPSS, and the vendors' own machine-readable feeds. The OpenCVE KB is read per CVE only to propose product names for the naming table. It never changes an answer. An organization's own OpenCVE instance is optional: the profile can hold its address and the naming table can hold OpenCVE vendor and product names, so both tools watch the same things and ctipilot links to it.
3. **Three answers with a reason**: affected, not affected, cannot tell. "Not affected" needs a rule tested for that product (version scheme, branch handling) or a vendor statement. Without one the answer is cannot tell. A wrong "not affected" is the failure that matters most.
4. **Inputs come only from configuration**: vendor, product, version, version date, exposure, and answers to configuration questions. Nothing is scanned. Every new key ships empty in the public example.
5. **The unit of work is the update**, not the CVE: rows group by product and target version. What reaches a person at once: exploited, or exposed with automatable full control. Everything else is a planned update or a grouped question.
6. **Step one (this session, tools only):** the profile keys (empty), `config/product-names.yaml`, the engine with its test set, `tools/vuln.py` (`update`, `show`, `explain`, `check`), decision records. No prompt change, no site change, no fire reads it yet, nothing published. Step two (fires and verifier use it, the site shows it, the scheduled run) follows after the operator's decisions.
7. **Terms.** Nothing of a source whose terms are not settled is republished on the public site. Step one publishes nothing.
8. **Never claimed:** "no vulnerability missed". The layer shows each hole it knows: products without a name mapping, products without a version, CVEs without a machine-readable range, vendors without a tested rule.

## Ruling 9 (after cold review B, 2026-12-25): "not affected" fails closed

Review B found three classes of false "not affected" (PAN-OS hotfix branches, Windows records with .NET rows, Veeam bounds without a build number), two of them on exploited CVEs. The owner had found a fourth itself (vCenter). "Not affected" is the one answer that can hurt, so:

1. Any doubt in the comparison is "cannot tell": a bound that is a prefix of the configured version, part rows or similar names beside a name row of the same record, a `changes[]` list that names a later release in the own branch.
2. A product's rule is `tested` only when cases from its vendor's own advisories pass, at least one of them at a hotfix or build boundary. PAN-OS, Veeam and Windows start with no tested rule again.
3. An exploited CVE that the comparison clears is never silent: it stands in a short list "cleared by the record, exploited: confirm once against the vendor" until a vendor statement or a `corrected` line settles it.
4. `show` lists, per product, the rows of the product's own assigner that no name rule matches (a hole, not silence).
5. If the fix-check finds one more class of false "not affected", step one ships with every `tested` list empty (only a vendor statement gives "not affected") and the rules come back one product at a time.

## Ruling 10 (after fix-check C, 2026-12-25): a version comparison never says "not affected"

The fix-check found a fifth class: the configured version is at or above the fix, but the vendor says the update alone does not close the flaw (PaperCut CVE-2026-94182, TYPO3 CVE-2026-125165, Windows CVE-2024-21302 and CVE-2026-0386, Tomcat CVE-2024-56337). No comparison of versions can see that. Ruling 9.5 applies, in this form:

1. The answers are four. `affected`. `fixed-installed`: the configured version is at or above the fix the record names, shown as "fixed version installed, by the record", with the standing sentence that the record does not say whether the vendor asks for more than the update. `not-affected`: only from a vendor statement (a VEX or Red Hat style statement for this product, or a person's answer). `cannot-tell`.
2. `fixed-installed` needs the product's tested rule, as "not affected" did. The word "not affected" never stands on a row that a comparison produced: not in `show`, `explain`, `check`, the JSON, the guide or the records.
3. A table field per product (`more_than_update`, a list of CVE ids with one line each) turns a row into `cannot-tell` with the reason "the vendor asks for more than the update". It starts with the five cases above. The guide says plainly that this list is as complete as someone made it.
4. The list "exploited, fixed version installed: confirm once" shows in full only rows whose fix is younger than 365 days or whose record does not come from the product's vendor. Older rows are one line per product with a count, and `--all` lists them.
5. Step two (operator decision) links a row to a ctipilot entry on the same CVE, which is where "this update is not enough" stands as a never-cut fact.

# Wave 5 rulings of the commander

Source: `wave5/V5.md` (measured design), the operator's two messages in `wave5/common.md`, `wave4/rulings.md` 1 to 10 (still binding). Where this file and a report differ, this file decides.

## What ships as v4.160

1. **A global CVE stream that feeds the fires** (the operator's "another stream"). It works with an empty profile. Default rule, measured at about 7 to 8 leads a day: a CVE is a lead when it is exploited (KEV or CISA's enrichment says active), or when it has CVSS 9.0 or more with network vector, no privileges and no user action AND CISA says automatable with total impact, at a vendor the store or the KEV catalogue already names, browsers and phones left out. A lead is one vendor, product and day (its CVEs grouped). At most 15 leads a fire, exploited first, the rest carried over and shown with their number. Proof of concept alone is no rule. A lead is not an entry: it goes to research and passes PD-11 like any candidate. Record 0028 (no admission by score alone) stands.
2. **Rules with three outcomes for the configured estate** (`vulnerability_layer.rules[]`, one line each, as V5 part C writes them): `advisory` (a computed advisory, no agent), `analyse` (a lead for the fire's agents), `ignore`. The strongest outcome wins. An `ignore` never hides an exploited flaw. A rule without an answer word means `affected`, and a `cannot-tell` row that meets an advisory rule goes to `analyse` instead. The operator's example is one line: `advisory: exposed + cvss > 9`. An empty list means the defaults of V5 part C. The key `urgent` of step one stays readable and maps to rules.
3. **Computed advisories** with exactly the fields and sentence templates of V5 part C, one per component and update. Never the words "not affected" from a comparison, never "not exploited", "safe", an attack path, a workaround in own words, or a deadline as an order. They are not entries and stay out of the feed.
4. **One id for a product and one for a vendor.** The product id is the entity registry key `product:<slug>`. The naming table's `key` stays as the edition below it. New: a vendor id `vendor:<slug>` with its aliases, kept in the naming table (not a new registry kind). Rules, advisories, stream leads and the site use these ids. Other spellings are aliases for matching and are never shown as the id. Free names in `affected_products[]` map at render time, the record's own vendor and product strings first, the registry second, an ambiguous name to the product without an edition. No entry is edited.
5. **Holes are shown, not hidden:** per product "only flaws whose record names it" where the product bundles other software (RHEL, Jira, PAN-OS at least), "this layer cannot see a flaw without a CVE id", "no score yet", "CISA has not assessed it", "N leads carried over", and a daily count of critical flaws at vendors unknown to both lists.
6. **The fire uses the stream, fail-soft.** Phase 0 runs it. A source that cannot be read gives `status: source-unread` and exit 0: a fire never stops or fails on the stream. Every lead ends with a disposition before the gate. The audit reviews leads without an entry.
7. **The site shows the stream** on one page, marked "computed from public records, not reviewed", each lead with its link to the reviewed entry or the words "no reviewed entry". In an instance the same page shows the computed advisories.

## What does not ship now (named in the guide and the audit report as step three)

- Red Hat's own list for RHEL (the largest hole: about 3,200 CVEs in 90 days concern RHEL 9 and never name it), the Atlassian, Palo Alto and Microsoft files, other vendor feeds as an alarm bell.
- A computed run between fires (needs a workflow file, which is an operator patch).
- The OpenCVE knowledge base and NVD are not read for discovery or decisions: measured, the KB's extra hits were mostly wrong and NVD's CPE rows cover 47 of 893 CVEs after a median of 14 days. The KB stays a place a person may look up names by CVE id.
- What OpenCVE does and this layer will not: browse and search all CVEs, subscriptions, notices, a status and assignee per CVE, change history per CVE, dashboards, a mirror.

## The contract between the owners (binding, deviations only through the commander)

**Commands** (all in `tools/vuln.py`, exit 0 unless stated):

- `python3 tools/vuln.py stream <run-id>`: reads the sources, applies the stream rules and, when the profile names products, the estate's `analyse` rules. Writes `work/<run-id>/cve-stream.json` and prints one line per lead. Never a non-zero exit for a source failure.
- `python3 tools/vuln.py stream-drop <run-id> <lead-id> <reason> "<one line>"`: sets a drop. Reasons: `gate` (does not pass PD-11), `scope` (a scope exclusion of the profile), `no-detail` (no source beyond the record), `duplicate` (same finding as another lead or candidate), `carried` (not researched in this fire, stays for the next).
- `python3 tools/vuln.py stream-close <run-id>`: fills `entry:<id>` and `update:<id>` from this run's entries and changelog records and `covered:<id>` from the store, writes `state/cve_stream.json`, prints leads without a disposition and exits 1 when one is left.
- `python3 tools/vuln.py stream --review --since YYYY-MM-DD`: for the audit, leads against entries (how many became entries, were covered, were dropped by reason, were carried more than once).

**`work/<run-id>/cve-stream.json`:**

```json
{
  "computed_at": "2026-12-26T03:57:10Z",
  "window": {"from": "…", "to": "…"},
  "status": "ok",
  "sources": {"cve-list": {"read_at": "…", "ok": true}, "kev": {"read_at": "…", "ok": true}, "epss": {"read_at": "…", "ok": true}},
  "rules": ["exploited", "cvss >= 9.0 + network + no-privileges + no-user + automatable + total + known-vendor"],
  "cap": 15,
  "leads": [
    {
      "id": "L01",
      "origin": "stream",
      "rule": "exploited",
      "vendor": "Example Vendor", "vendor_id": "vendor:example", "product": "Example Gateway", "product_id": "product:example-gateway",
      "cves": [{"id": "CVE-2099-10001", "title": "…", "published": "…", "cvss": {"score": 9.8, "vector": "…", "by": "cna"}, "exploited": {"by": ["kev"], "since": "2026-12-25"}, "automatable": true, "impact": "total"}],
      "store": {"entry": null, "seen_in": ["2026-12-24T0355Z"]},
      "also_kev_window": true,
      "carried_from": null,
      "disposition": null
    }
  ],
  "carried_over": {"count": 0, "ids": []},
  "holes": ["…"]
}
```

`vendor_id` and `product_id` are null when the tables do not know the name. `origin` is `stream` or `estate`. `disposition` is null or one of `entry:<entry-id>`, `update:<entry-id>`, `covered:<entry-id>`, `dropped:<reason>` with a `note`.

**`state/cve_stream.json`** (committed by the fire, read by the site): `{"version": 1, "last_read": "…", "status": "ok", "leads": [the leads of the last 14 days in the shape above, each with "run_id"], "carried_over": {…}, "holes": […], "unknown_vendors": [{"day": "…", "vendor": "…", "count": 2}]}`. It holds nothing from the profile: estate leads (`origin: estate`) and computed advisories go to `state/vuln/` (instance only), never into this file.

**`state/vuln/advisories.json`** (instance only, written by `update`): a list of computed advisories with the fields of V5 part C, each with `component`, `product_id`, `update` (target version or null), `cves`, `rule`, `sentences` (the template sentences, already filled), `entry` (id or null), `computed_at`.

**Gate:** one new check `stream-leads` in `tools/check_run.py`: a run whose `work/<run-id>/cve-stream.json` holds a lead without a disposition gets a WARN that names the lead. A run without the file gets nothing (every run before v4.160). `tools/publish_run.py` stages `state/cve_stream.json`.

**Site:** the page reads `state/cve_stream.json` and, if present, `state/vuln/advisories.json`. It writes `data/cve-stream.json` for outside readers. With no state file it says that no fire has read the stream yet.

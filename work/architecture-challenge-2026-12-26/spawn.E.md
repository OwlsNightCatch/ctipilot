# Lane E: the vulnerability layer

Read `work/architecture-challenge-2026-12-26/spawn.common.md` first. Your report file is `work/architecture-challenge-2026-12-26/lanes/E.md`.

## Standard

The CVE record format (the CVE JSON 5.x schema of the CVE Program), CPE 2.3 (NISTIR 7695 naming), package URL (the purl specification), CSAF 2.0 and its VEX profile (OASIS), the CISA minimum requirements for VEX, and the OSV schema. Read the source texts.

## Questions

1. Follow five CVEs of different kinds from the record to the reader. Where does a computed fact become an agent's claim, and is the line between the two visible on the page?
2. Are the names of products and vendors good enough to match a real estate? Test with the filled fixture profile, and say what share of matches is right, wrong and missed.
3. Could the layer state "not affected" under clear conditions, as VEX does with a justification, without ever being wrong? What would the organization have to configure for that?
4. Could an advisory leave the platform as CSAF or VEX, so that a scanner or a ticket system reads it?
5. What does an analyst at the organization still do by hand for a new CVE after reading the page, and which of these steps could the platform take?

## Where to look

- `docs/vulnerability-layer.md`, decision records 0044 to 0052, `prompts/computed-advisory.md`.
- Tools: `tools/vuln.py` and its modules (`vuln_engine.py`, `vuln_names.py`, `vuln_rules.py`, `vuln_sources.py`, `vuln_stream.py`, `vuln_vendor.py`, `vuln_history.py`, `vuln_readback.py`), `tools/sync_products.py`, and their tests.
- Site: `site/cve_stream.py`, `site/cve_history.py`, `site/test_cve_pages.py`, `site/product_classes.yaml`.
- State: `state/cve_stream.json`, `state/cve_history.jsonl`, `state/cves_seen.json`.
- Fixtures: `tools/fixtures/filled-profile.yaml`, `tools/fixtures/vuln/`.

## Method hints

- Question 1: pick five kinds, for example a KEV-listed edge flaw with an entry, a stream lead that was dropped, a CVE that was dropped and came back, a CVE on a vendor's own list where the CVE record is silent, and a library flaw with a package ecosystem. For each, list every fact shown to a reader and mark it computed from a public record, or written by an agent. Then look at the built page or data file and say whether a reader can tell.
- Question 2: run the computed parts with `VULN_ROOT` in `/tmp/ac-E/` and the filled fixture profile. Take a set of at least 40 real CVE records for the fixture's products (and near-miss names: same vendor other product, same product name other vendor, renamed products, bundles). Count right, wrong and missed. Name the mechanism behind each wrong or missed match (free-text name, missing CPE, version range syntax, purl).
- Question 3: read decision record 0045 and the VEX status justifications. Say exactly which configured facts would make a "not affected" statement safe, and which never could.
- Question 4: map one advisory's fields to the mandatory fields of a CSAF 2.0 document of the VEX profile. Name each mandatory field that the platform cannot fill today.
- Question 5: list the analyst's steps in order (is it in my estate, which version, is it reachable, is it exploited, what is the fix, who owns it, a ticket). Mark each as done by the page, possible from configuration, or not possible without looking into the organization (which is ruled out).

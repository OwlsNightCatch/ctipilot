# Brief: verification iteration 2 (role: post-fix)

- Run id: 2026-12-02T1325Z-intel
- Iteration: 2, role `post-fix`: the claims the fix changed, the other claims on the same surface of both remediated entries, the defect classes iteration 1 found (class sweep: actions, attribution, date, modality, scope) and a seeded share of the rest. Page reads from the fetcher cache, fresh only for changed claims and living pages.
- Today: 2026-12-02, about 14:10 UTC.
- Scope file: work/2026-12-02T1325Z-intel/scope.iter2.yaml (36 claims, one pass, no shards). Write your outputs to work/2026-12-02T1325Z-intel/verification.iter2.md, verification.iter2.findings.yaml and verification.iter2.claims.yaml (one verdict row per claim in scope).
- New entry: entries/2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial.md
- Updated entry (read whole, check the `## Update` section and every field in the record's `fields`, and that the record's summary states what the section states): entries/2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev.md (update record 2026-12-02T13:48:01Z, amended)
- Run record: runs/2026-12-02/2026-12-02T1325Z-intel.md
- Gate result: `python3 tools/check_run.py 2026-12-02T1325Z-intel --pre-verify` exits 0 with 0 FAIL after the fixes, quote-literal, citation-cve and citation-tokens pass.
- Remediation applied to iteration 1 (decisions in work/2026-12-02T1325Z-intel/remediation.iter1.txt), verify each:
  - SAP, date: every Onapsis citation label and sources[3].date moved from 2026-12-01 to 2026-11-25 (page JSON-LD datePublished and timeline row). Verify no 2026-12-01 label is left.
  - SAP, modality: title, headline, summary, body and update section now say the flaw can reach code execution and carry Onapsis's condition (achievable impact depends on gadget chains and deserialization filtering). Verify no sentence states unconditional code execution or successful exploitation beyond attempts.
  - SAP, sourcing_note: "independent" removed. actions[1] rewritten to the page's calendar-week-45 wording and no longer restates Detection. Detection adds new files in web-accessible directories. Record summary amended to state only what the section states.
  - Accenture, date: page prints only "December 2026"; citations and event_date moved to 2026-12-01 with a sourcing note. Verify the note's claim and that nothing else dates the page.
  - Accenture, scope: summary now says the report favors sequence and velocity detections over static indicators; Exposure and sourcing_note say no vulnerable product or CVE is named; affected_products lists Microsoft Azure API Management and Microsoft Azure Blob Storage; Detection adds converter probing and download-volume classes; Triage line removed; techniques: T1556.006 replaced by T1098.005, T1565.001 added; references adds the BACS entry.
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-02T1325Z-intel <CVE|name|URL>` as in Phase 1.

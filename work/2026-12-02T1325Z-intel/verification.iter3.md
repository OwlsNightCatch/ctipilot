**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T14:10:03Z · ended_at=2026-12-02T14:15:08Z · duration_seconds=305

## Verification report: 2026-12-02T1325Z-intel (iter3, role confirmation)

Scope: 36 of 36 claims answered, every cited page read fresh in this pass (Onapsis blog incl. raw-HTML datePublished 2026-11-25 / dateModified 2026-12-01, Accenture APEX report incl. raw HTML "December 2026" and the GitHub commit 2026-12-01T21:15:32Z, CISA alert, SAP 2025 bulletin, ENISA EUVD record). All eight `evidence[]` quotes on the two entries are verbatim substrings of their pages. The SAP update record (`2026-12-02T13:48:01Z`) matches `updated_at`, its `## Update` section and the word diff; every changed line is covered by a declared field. Run-record claims about files and counts (registry keys, sources.json notes, KEV window zero additions, Onapsis publish/modify dates, priority move) hold on disk.

### F3 — Citation does not support the claim (advisory, low confidence)

#1 `2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev`, `[ENISA EUVD, 2026-11-20](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2025-60994)`. (low confidence) The record prints `datePublished "Nov 11, 2025, 12:14:02 AM"`, `dateUpdated "Nov 21, 2026, 4:55:22 AM"`, `exploitedSince "Nov 20, 2026"`. The label date is only the exploitedSince value. The quoted wording ("access to an unintended JNDI provider") is carried. Unchanged by this run.

#2 `2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial`, Defender takeaway: "replace long-lived API Management keys with short-lived, read-only user delegation SAS tokens". (low confidence) The page: "Replace long-lived keys and tokens. Rotate API Management keys ... and issue only user delegation SAS tokens limited to one blob, read-only, with minutes-long validity." The page rotates APIM keys and restricts SAS issuance; it does not swap one for the other. Fix: "rotate API Management keys and issue only short-lived, single-blob, read-only user delegation SAS tokens".

### F11 — Editorial / less-is-more flags

#3 `2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev`, sourcing_note: "...the entry carries SAP's." The clause narrates a field choice; drop it.

### Verdict

CLEAN

(truth: 0, editorial: 0, advisory: 3; the two F3 items are `(low confidence)`, the F11 is advisory.) Coverage: no missed angle found (KEV newest dateAdded 2026-11-30 re-read, so no in-window addition; two web searches for 2026-12-02 exploited flaws and Swiss public-sector incidents surfaced nothing new; Mitel MiCollab already carries NCSC-NL's 2026-12-01 revision).

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev
  claim_id: bc7639a3e4
  url_or_quote: "[ENISA EUVD, 2026-11-20](https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2025-60994)"
  summary: "(low confidence) the cited EUVD record prints datePublished \"Nov 11, 2025, 12:14:02 AM\" and dateUpdated \"Nov 21, 2026, 4:55:22 AM\"; 2026-11-20 is only its exploitedSince value, so the citation label (and sources[].date) matches neither the publication nor the update date. Description wording itself is carried by the record. Unchanged by this run; advisory."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial
  claim_id: d54073bd88
  url_or_quote: "replace long-lived API Management keys with short-lived, read-only user delegation SAS tokens"
  summary: "(low confidence) the page says \"Replace long-lived keys and tokens. Rotate API Management keys and never expose them client-side, add JSON web token (JWT) validation, IP filtering, and per-key rate limits, and issue only user delegation SAS tokens limited to one blob, read-only, with minutes-long validity.\" It rotates the APIM keys and restricts SAS issuance; it does not replace APIM keys with SAS tokens. Suggested wording: rotate API Management keys and issue only short-lived, single-blob, read-only user delegation SAS tokens."
- code: F11
  category: editorial-advisory
  entry: 2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev
  claim_id: 6167560fb4
  url_or_quote: "SAP's score is 6.5 and Onapsis's score for the full chain is 10.0; the entry carries SAP's."
  summary: "the closing clause of the reader-facing sourcing_note narrates a composition choice about the cves[].cvss field (\"the entry carries SAP's\"); the provenance is already complete without it, drop the clause."
```

## Retro

- The scope pointers for several Onapsis claims landed on unrelated passages (References, Exposure pointed at the advisory link), so each claim needed a manual page search; a section-aware passage matcher would cut that.
- The ENISA and GitHub-commit date checks needed ad hoc fetches; the ledger could carry the page-printed datePublished next to each cited URL.
- Change that would help: none beyond the above.

**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-04T04:58:39Z · ended_at=2026-12-04T05:05:53Z · duration_seconds=434

## Verification report: 2026-12-04T0355Z-intel (iter3.s1, role post-fix)

### Deltas

- 1 F13 summary (CVE record names 10.1.21, release notes list an unnumbered OnlyOffice fix): confirmed fixed; the 93643 page says 'The published CVE record identifies 10.1.21 as fixed' and the 10.1.21 release notes carry no CVE id.
- 2 F13 cves[].fixed: confirmed fixed, same wording, both halves supported.
- 3 F3 'normally' and the two operators: confirmed fixed; matches 'This normally makes ... non-writable' and 'Both public-document-to-root operators also succeeded on a vendor-upgraded 10.1.22 installation where the converter directory remained writable' (the unexplained 'operators' term is a new low-confidence F11).
- 4 F14 'Two 9.8-rated flaws': confirmed fixed; the tracker root lists exactly two 9.8 rows (CVE-2026-93643, CVE-2026-93646), CVE-2026-93644 is 5.3.
- 5 F8 takeaway: confirmed fixed; 'The editor tokens used by both routes have no expiry claim' and 'If Document Editing is disabled, also verify that previously issued editor tokens can no longer reach the document-service handlers' are on the 93646 page and correctly attributed.
- 7 F11 T1574.006 (declined): still advisory, restated as low-confidence F11.
- 8 F3 'does not confirm as complete': confirmed fixed; page says 'a complete fixed release is not established'.
- 9 F7 Vaud update-versus-new (declined): not re-raised; the section hedges the link, the one wording issue is the low-confidence F13 on 'separate'.

### F11 Editorial / less-is-more flags

#2 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · claim 7a562be005 · "Rapid7's two public-document-to-root operators also succeeded on a vendor-upgraded 10.1.22 installation whose converter directory remained writable"
  (low confidence) The CVE-2026-93643 page's own words are 'Both public-document-to-root operators also succeeded on a vendor-upgraded 10.1.22 installation where the converter directory remained writable', but the entry never explains 'operators' and says everywhere else that both flaws stop at the zimbra account, not root, so a reader cannot tell whether root was reached on 10.1.22. Reword (for example, name the two public-document routes) or explain the term.

#3 · 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve · "techniques: [T1190]"
  (low confidence) The CVE-2026-93646 page describes planting 'a previously absent libpthread.so.0 beside OnlyOffice's x2t converter' and says SaveFile 'starts that converter with its executable directory at the front of the library search path, loading the planted library': a clearly described loader search-path hijack with no id beyond T1190. T1574.006 (Dynamic Linker Hijacking) would fit; advisory, already declined in iteration 2 (no source names the id).

### F13 Analytical link as fact

#1 · 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie · claim f506d59149 · "Huntress reports from a separate November campaign, with no Swiss victim named, that operators then register their own Entra devices"
  (low confidence) 'separate' asserts the Huntress activity is a different campaign from the Vaud one, and the record summary repeats it ('a separate November 2026 device-code phishing campaign'); neither cited page says so: Huntress says only 'we have not tied any of these operations to a named threat actor' and names no Swiss victim, and the Vaud notice names no actor. Wording the pages carry: 'a November campaign Huntress tracked, with no Swiss victim named and no link to the Vaud campaign established'.
  class: attribution

### Verdict

CLEAN

Coverage: no missed angle found. Observation, below the bar and not a finding: the Rapid7 tracker root also lists some 40 further ZCS CVEs with 'No confirmed fix' (for example CVE-2026-137848, 8.8, chosen-password global administrator with Archiving and Discovery enabled; CVE-2026-137834 to -137837, 9.3 Classic stored XSS) that no entry and no run-record borderline-drop line covers; they are authenticated or user-interaction, no exploitation, consistent with the store's notable calibration of the nine-flaw entry. Run record checked: KEV window (1 addition, covered), entry and record counts, backlog row (expiry 2026-12-12), check_run.py shell fix and its test all hold.
Claims: 35 in scope, 35 with a verdict row (ok 35)

### Findings summary (machine-readable)

```yaml
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie
  claim_id: f506d59149
  url_or_quote: "Huntress reports from a separate November campaign, with no Swiss victim named, that operators then register their own Entra devices"
  summary: "(low confidence) 'separate' asserts the Huntress activity is a different campaign from the Vaud one, and the record summary repeats it ('a separate November 2026 device-code phishing campaign'); neither cited page says so: Huntress says only 'we have not tied any of these operations to a named threat actor' and names no Swiss victim, and the Vaud notice names no actor. Wording the pages carry: 'a November campaign Huntress tracked, with no Swiss victim named and no link to the Vaud campaign established'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  claim_id: 7a562be005
  url_or_quote: "Rapid7's two public-document-to-root operators also succeeded on a vendor-upgraded 10.1.22 installation whose converter directory remained writable"
  summary: "(low confidence) The CVE-2026-93643 page's own words are 'Both public-document-to-root operators also succeeded on a vendor-upgraded 10.1.22 installation where the converter directory remained writable', but the entry never explains 'operators' and says everywhere else that both flaws stop at the zimbra account, not root, so a reader cannot tell whether root was reached on 10.1.22. Reword (for example, name the two public-document routes) or explain the term."
- code: F11
  category: editorial-advisory
  entry: 2026-12-04/zimbra-onlyoffice-document-service-cve-2026-93643-and-cve
  url_or_quote: "techniques: [T1190]"
  summary: "(low confidence) The CVE-2026-93646 page describes planting 'a previously absent libpthread.so.0 beside OnlyOffice's x2t converter' and says SaveFile 'starts that converter with its executable directory at the front of the library search path, loading the planted library': a clearly described loader search-path hijack with no id beyond T1190. T1574.006 (Dynamic Linker Hijacking) would fit; advisory, already declined in iteration 2 (no source names the id)."
```

## Retro

The scope listed only Rapid7 tracker pages for the Zimbra entry, so the page-by-page walk was cheap (two pages read whole); the largest cost was proving 'only two 9.8' and 'published 2026-12-02', which needed the tracker root table and per-file commit history.
A scope row for the tracker root's CVSS table (the rows a count claim rests on) would save one grep; otherwise none.

**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:25:33Z · ended_at=2026-12-12T05:31:10Z · duration_seconds=337

## Verification report: 2026-12-12T0356Z-intel (iter4.s2, role post-fix)

### Deltas

- iter3 #4 (Czech Detection and takeaway name CVE-2026-142748): applied and the facts are right (Novinky: fixed 2026-12-08, NÚKIB says exploited), but the new Detection sentence carries no citation (F5) and still points at 'that flaw's entry' (F11 advisory).
- iter3 #9 (Magnolia priority): declined; re-read, the constituency evidence (undated vendor case study) and the single EUVD exploitation field leave notable defensible, no new finding.
- Other iteration-3 fixes (Secret Blizzard, Vite, God Mode, run-record notes, NetScaler title) fall outside this shard's entries.

### F5 Claims missing inline citation

#1 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim 8c00d83f5f · "NemesIIS, the ASP.NET flaw CVE-2026-142748, which Microsoft fixed on 2026-12-08 and which is exploited; hosts exposed since 2026-12-08 are checked as described under that flaw's entry."
  The Detection line added in the iteration-3 fix states the flaw's CVE id, its fix date and its exploited status with no inline citation, and the narrative above cites Novinky and Deník N only for the unconfirmed ministry link, so the line does not restate a cited fact. The cached Novinky page (already cited in the entry) carries both: 'Microsoft chybu oznámil v úterý 8. prosince a ve stejný den vydal opravu.' and 'Ve čtvrtek pak vyšlo veřejné upozornění NÚKIB, podle něhož se NemesIIS už zneužívala při skutečných útocích.' Add that citation to the sentence.
  class: uncited

#3 · 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template · "and the CVE is not in CISA's KEV catalogue as of 2026-12-12."
  The KEV membership statement closes the first paragraph after the EUVD citation and carries no citation of its own. `fetch_source.py cisa-kev CVE-2026-141170` prints 'CVE-2026-141170 · not in KEV' (catalogue 2026.12.11, released 2026-12-11), so the statement is true, but a KEV claim needs an inline citation: cite the CISA KEV feed (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json, the release read) or drop the clause.
  class: uncited

### F11 Editorial / less-is-more flags

#2 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim 8c00d83f5f · "hosts exposed since 2026-12-08 are checked as described under that flaw's entry"
  Reader-facing prose still points at another entry ('that flaw's entry'), the cross-reference shape iteration 3 asked to remove. State the check in a clause (for example 'check hosts that were unpatched and reachable since 2026-12-08 and rotate machine keys where exposure cannot be excluded') and leave the link to references[]. Advisory.

### Verdict

NEEDS_FIXES (truth: 0, editorial: 2, advisory: 1)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 34 in scope, 34 with a verdict row (F5 1, ok 33)

### Findings summary (machine-readable)

```yaml
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: 8c00d83f5f
  url_or_quote: NemesIIS, the ASP.NET flaw CVE-2026-142748, which Microsoft fixed on 2026-12-08 and which is exploited; hosts exposed since 2026-12-08 are checked as described under that flaw's entry.
  summary: 'The Detection line added in the iteration-3 fix states the flaw''s CVE id, its fix date and its exploited status with no inline citation, and the narrative above cites Novinky and Deník N only for the unconfirmed ministry link, so the line does not restate a cited fact. The cached Novinky page (already cited in the entry) carries both: ''Microsoft chybu oznámil v úterý 8. prosince a ve stejný den vydal opravu.'' and ''Ve čtvrtek pak vyšlo veřejné upozornění NÚKIB, podle něhož se NemesIIS už zneužívala při skutečných útocích.'' Add that citation to the sentence.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: 8c00d83f5f
  url_or_quote: hosts exposed since 2026-12-08 are checked as described under that flaw's entry
  summary: Reader-facing prose still points at another entry ('that flaw's entry'), the cross-reference shape iteration 3 asked to remove. State the check in a clause (for example 'check hosts that were unpatched and reachable since 2026-12-08 and rotate machine keys where exposure cannot be excluded') and leave the link to references[]. Advisory.
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-12/cve-2026-141170-magnolia-cms-unauthenticated-template
  url_or_quote: and the CVE is not in CISA's KEV catalogue as of 2026-12-12.
  summary: 'The KEV membership statement closes the first paragraph after the EUVD citation and carries no citation of its own. `fetch_source.py cisa-kev CVE-2026-141170` prints ''CVE-2026-141170 · not in KEV'' (catalogue 2026.12.11, released 2026-12-11), so the statement is true, but a KEV claim needs an inline citation: cite the CISA KEV feed (https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json, the release read) or drop the clause.'
```

## Retro

The ledger's pages block let every claim of a page be settled in one grep; the only cost was cached pages whose grep output is cut by head, so a second call was needed for a few tokens.
Change: have claim_ledger list uncited clauses that close a cited sentence (such as a KEV negation after a citation) as their own rows, so check 4 does not depend on reading the entry whole.

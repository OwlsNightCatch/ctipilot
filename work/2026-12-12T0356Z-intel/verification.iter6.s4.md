**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:48:23Z · ended_at=2026-12-12T05:53:17Z · duration_seconds=294

## Verification report: 2026-12-12T0356Z-intel (iter6.s4, role post-fix)

### Deltas

- 8 (Czech Detection 'the IIS flaw CVE-2026-142748'): confirmed fixed. Deník N (cited in the body) says 'webového serveru ... IIS' and carries CVE-2026-142748; Novinky carries the CVE, NemesIIS, same-day fix and NÚKIB exploitation. No cited page claims ASP.NET any more.
- 9 (Czech summary 'the exploited IIS flaw NemesIIS'): confirmed fixed. Same wording basis as 8; the ministry-not-confirmed clause matches Novinky 'Využití chyby NemesIIS proti systémům vnitra zatím nepotvrdil'.

### F5 Claims missing inline citation

#1 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim 35410da328 · "The NemesIIS link is unconfirmed, so it is a reason to prioritise patching and key rotation for that flaw, not a finding."
  (low confidence) None of the five cited pages (DIA, BleepingComputer, POŽÁRY.cz, Deník N, Novinky) mentions machine keys, key theft or rotation (a case-insensitive grep for klíč|rotac|rotat|machine key|keys? matches no line on any of them); the premise that NemesIIS exploitation calls for key rotation rests only on the separate NemesIIS entry listed in references[] (Huntress/Elastic post-exploitation reporting). Either cite a source page for the machine-key behaviour in this sentence or drop 'and key rotation' and keep 'prioritise patching'. Advisory: the recommendation is derived and the referenced entry does carry the basis.
  class: uncited

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 37 in scope, 37 with a verdict row (F5 1, ok 36)

### Findings summary (machine-readable)

```yaml
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: 35410da328
  url_or_quote: "The NemesIIS link is unconfirmed, so it is a reason to prioritise patching and key rotation for that flaw, not a finding."
  summary: "(low confidence) None of the five cited pages (DIA, BleepingComputer, POŽÁRY.cz, Deník N, Novinky) mentions machine keys, key theft or rotation (a case-insensitive grep for klíč|rotac|rotat|machine key|keys? matches no line on any of them); the premise that NemesIIS exploitation calls for key rotation rests only on the separate NemesIIS entry listed in references[] (Huntress/Elastic post-exploitation reporting). Either cite a source page for the machine-key behaviour in this sentence or drop 'and key rotation' and keep 'prioritise patching'. Advisory: the recommendation is derived and the referenced entry does carry the basis."
```

## Retro

Scope rows for the Fortinet recovery section were quick to settle from one grep of the advisory, but the cached extract truncates the credential list in the passage; the full list sits at the end of the body file.
fetch_source --grep takes the pattern as a regex, so case-insensitivity needs (?i) in the pattern; the -i flag silently prints only the header block.

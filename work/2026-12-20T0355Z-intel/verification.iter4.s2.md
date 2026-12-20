**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T05:10:31Z · ended_at=2026-12-20T05:16:26Z · duration_seconds=355

## Verification report: 2026-12-20T0355Z-intel (iter4.s2, role post-fix)

### Deltas

- 5. F11 SIG residual length: applied as recorded. The main analysis no longer carries the containment fragment (now 'Neither SIG nor the relays name a vector or an actor', supported by the SIG notice, bluewin and 20 Minutes of 2026-12-17); priority stays routine. The entry is still about 283 words (176 main, 107 update), advisory only, no new defect.
- Samba notes in the brief (CVE-2026-142147 bound, Debian tracker date, three added DC flaws) concern an entry outside shard s2; not read here.

### F3 Citation does not support the claim

#1 · 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting · claim c9845d5e7d · "BTEE says other clients of the same developer sit on the affected infrastructure, and BTEE has not named the developer."
  (low confidence) The only page read, FrenchBreaches 2026-12-15 (https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo), is a relay of BTEE's press release and writes only 'le développeur externe de l'application' and 'd'autres clients de son développeur' without a name; it does not say whether BTEE's release names the developer, and bteesa.com could not be read (TLS hostname mismatch). The relay's silence supports 'FrenchBreaches' report of BTEE's statement names no developer', not 'BTEE has not named it'. Reword to the relay, or cite BTEE's release.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found (shard s2: three entries read whole; whole-run checks 19 and 20 belong to shard s1)
Claims: 25 in scope, 25 with a verdict row (F3 1, ok 24)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-16/btee-sa-confirms-an-intrusion-at-its-developer-s-hosting
  claim_id: "c9845d5e7d"
  url_or_quote: "BTEE says other clients of the same developer sit on the affected infrastructure, and BTEE has not named the developer."
  summary: "(low confidence) The only page read, FrenchBreaches 2026-12-15 (https://frenchbreaches.com/alertes/btee-sa-cyberattaque-fuite-donnees-mxp0d4hyaosgpmvc7xo), is a relay of BTEE's press release and writes only 'le développeur externe de l'application' and 'd'autres clients de son développeur' without a name; it does not say whether BTEE's release names the developer, and bteesa.com could not be read (TLS hostname mismatch). The relay's silence supports 'FrenchBreaches' report of BTEE's statement names no developer', not 'BTEE has not named it'. Reword to the relay, or cite BTEE's release."
```

## Retro

The FMEP page was cached under its canonical slug (fmep-valais-...) while the entry cites the f-d-ration slug; the scope showed it under the cited URL, so a note on slug redirects in the pages block would save a fresh fetch.
The CSAF cache body is 512 KB of JSON that grep cannot summarise; a printed fixed/known_not_affected count and errata list in the pages block would cut a parsing call.

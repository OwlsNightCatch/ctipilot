**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-19T05:32:48Z · ended_at=2026-12-19T05:37:55Z · duration_seconds=307

## Verification report: 2026-12-19T0355Z-intel (iter3.s2, role post-fix)

### Deltas

- 7 (Oracle takeaway, Datadog condition): confirmed fixed. The takeaway now reads 'if nothing uses XDB, removing its entry from `DISPATCHERS`', matching Datadog's conclusion ('Until patching is complete, allow only trusted clients ... If nothing uses XDB, remove its entry from the `DISPATCHERS` parameter'); actions[0] keeps the condition as 'the unused XDB entry'.
- 8 (Acronis 2026-12-17 section vs its record summary): confirmed fixed. The section is back at Help Net Security's 2026-12-16 read (1.9.3.1036, one high, five medium) and points to the 2026-12-19 update for 1.9.3.1039; it agrees with the append-only 2026-12-17 record summary. Residual advisory only: the pointer 'as the 2026-12-19 update records' and the undated 'has since been revised' (finding on f801c39127, low confidence).
- 9 (HF5 notice revision wording): confirmed fixed in the 2026-12-19 section ('the notice, as read on 2026-12-19, gives 1.9.3.1039 (HF5), with five high and one medium fix'); a fresh read of UPD-2612-a721-d5bc shows 'Fixed build: 1.9.3.1039 (HF5)' and '5 high and 1 medium'.

### F3 Citation does not support the claim

#1 · 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve · claim f801c39127 · "the notice has since been revised to build 1.9.3.1039, as the 2026-12-19 update records."
  (low confidence) The 2026-12-17 section asserts a revision of the HF5 notice with no date and no citation. The cited notice (https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc) prints no revision label and only gives 1.9.3.1039; Help Net Security's 2026-12-16 article gives 1.9.3.1036, so a Help Net typo is also possible. Only Acronis's Atom feed (https://security-advisory.acronis.com/feed), which the entry does not cite, lists the notice 'updated 2026-12-17T12:00:00Z' against the 'published December 15, 2026' on SEC-12765. Narrow it to 'the notice, as read on 2026-12-19, gives build 1.9.3.1039' (as the 2026-12-19 section already does), or cite the feed. The pointer 'as the 2026-12-19 update records' is also a changelog cross-reference in reader-facing text.
  class: revision

#2 · 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve · claim 81dac42adb · "on every cPanel & WHM and Plesk server that has it, then check protection plans and pre/post commands in Backup Options for changes nobody made and, where compromise is suspected, replace the hosting-panel API client credentials."
  (low confidence) The credential-replacement step is stated only in the cPanel & WHM plugin's HF5 notice (https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc: 'If you suspect that the system may have been compromised, replace the API client credentials as follows', with cPanel-only paths). The Plesk notice UPD-2612-2b75-effa and SEC-12645's Plesk section give no such step, yet the sentence ties it to 'every cPanel & WHM and Plesk server'. Scope the credential step to the cPanel & WHM plugin.
  class: scope

### F11 Editorial / less-is-more flags

#3 · 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve · claim b457d94e70 · "and Acronis now asks for build 1.8.13.666."
  (low confidence) 'now' is a relative status in a summary; the Plesk notice UPD-2612-2b75-effa is dated 2026-12-17, so 'and Acronis asks for build 1.8.13.666 in its 2026-12-17 notice' is absolute.
  class: date

### Verdict

CLEAN

Coverage: no missed angle found (shard s2 does not own checks 19 and 20)
Claims: 32 in scope, 32 with a verdict row (F3 2, ok 30)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve
  claim_id: "f801c39127"
  url_or_quote: "the notice has since been revised to build 1.9.3.1039, as the 2026-12-19 update records."
  summary: "(low confidence) The 2026-12-17 section asserts a revision of the HF5 notice with no date and no citation. The cited notice (https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc) prints no revision label and only gives 1.9.3.1039; Help Net Security's 2026-12-16 article gives 1.9.3.1036, so a Help Net typo is also possible. Only Acronis's Atom feed (https://security-advisory.acronis.com/feed), which the entry does not cite, lists the notice 'updated 2026-12-17T12:00:00Z' against the 'published December 15, 2026' on SEC-12765. Narrow it to 'the notice, as read on 2026-12-19, gives build 1.9.3.1039' (as the 2026-12-19 section already does), or cite the feed. The pointer 'as the 2026-12-19 update records' is also a changelog cross-reference in reader-facing text."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve
  claim_id: "81dac42adb"
  url_or_quote: "on every cPanel & WHM and Plesk server that has it, then check protection plans and pre/post commands in Backup Options for changes nobody made and, where compromise is suspected, replace the hosting-panel API client credentials."
  summary: "(low confidence) The credential-replacement step is stated only in the cPanel & WHM plugin's HF5 notice (https://security-advisory.acronis.com/updates/UPD-2612-a721-d5bc: 'If you suspect that the system may have been compromised, replace the API client credentials as follows', with cPanel-only paths). The Plesk notice UPD-2612-2b75-effa and SEC-12645's Plesk section give no such step, yet the sentence ties it to 'every cPanel & WHM and Plesk server'. Scope the credential step to the cPanel & WHM plugin."
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve
  claim_id: "b457d94e70"
  url_or_quote: "and Acronis now asks for build 1.8.13.666."
  summary: "(low confidence) 'now' is a relative status in a summary; the Plesk notice UPD-2612-2b75-effa is dated 2026-12-17, so 'and Acronis asks for build 1.8.13.666 in its 2026-12-17 notice' is absolute."
```

## Retro

Acronis advisory pages are JS shells: extract gave nothing, the jina copies and the Atom feed in quote-bodies carried every fact, which cost a few extra lookups to find the right file.
The Oracle 31-row/27-CVE tally had to be recomputed by hand from the cached markdown tables; a ledger hint naming the risk-matrix file would save a step.
none

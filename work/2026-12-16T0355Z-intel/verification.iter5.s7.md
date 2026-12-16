**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:59:08Z · ended_at=2026-12-16T06:03:11Z · duration_seconds=243

## Verification report: 2026-12-16T0355Z-intel (iter5.s7, role post-fix)

### Deltas

- 8 (TeamViewer summary fix wording): confirmed fixed. Summary now reads 'The bulletin lists fixed builds per client and platform, including 15.84.7 on desktop'; the bulletin's Fixed versions table is per client and platform, DEX, Frontline and Engage sit under 5. Products not affected, and the page states no affected range.
- 13 (DrayTek PoC reference target): confirmed fixed. Summary and body say the proof of concept uses the Vigor2962 4.4.6.3 firmware as its reference target, matching the README line 'The PoC in this repository uses the DrayTek Vigor2962 firmware version 4.4.6.3 as the reference target'; 'working' is gone from both. No new defect introduced.
- Main-agent verify note: neither of this shard's sourcing_note fields carries a process statement ('not read'); the Trellix SSVC anchors sit in another shard's entry.

### F11 Editorial / less-is-more flags

#1 · 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution · claim e2fe1f3850 · "TeamViewer's bulletin TV-2026-1017, last updated 2026-12-15, now publishes the attack requirements: an attacker must know the target's TeamViewer ID ... The fixed-versions table now lists 15.84.2 for the iOS builds of Quick Support and Assist AR."
  The 2026-12-16 section also states a Conditional Access mitigation ('Customers using Conditional Access get an additional layer, because exploitation is then limited to connections the defined rules permit', cited to the bulletin, whose Attack requirements row carries it) and the newly published technical background, neither of which the record summary names; the summary should state what the section states (check 10d), so add the Conditional Access layer in a short clause.
  class: revision

#2 · 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912 · claim 58bf8f4710 · "No source reports exploitation, and CISA does not list it."
  A status that can change reads 'as of <date>' (check 8); the body line carries it ('as of 2026-12-16', and the KEV lookup of this pass reads catalogue 2026.12.15, CVE-2026-151937 not in KEV), the summary sentence does not; anchor it 'as of 2026-12-16'.
  class: date

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 35 in scope, 35 with a verdict row (ok 35)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-12-10/cve-2026-125690-teamviewer-clients-network-code-execution
  claim_id: "e2fe1f3850"
  url_or_quote: "TeamViewer's bulletin TV-2026-1017, last updated 2026-12-15, now publishes the attack requirements: an attacker must know the target's TeamViewer ID ... The fixed-versions table now lists 15.84.2 for the iOS builds of Quick Support and Assist AR."
  summary: "The 2026-12-16 section also states a Conditional Access mitigation ('Customers using Conditional Access get an additional layer, because exploitation is then limited to connections the defined rules permit', cited to the bulletin, whose Attack requirements row carries it) and the newly published technical background, neither of which the record summary names; the summary should state what the section states (check 10d), so add the Conditional Access layer in a short clause."
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-16/cve-2026-151937-draytek-vigor2962-vigor3910-and-vigor3912
  claim_id: "58bf8f4710"
  url_or_quote: "No source reports exploitation, and CISA does not list it."
  summary: "A status that can change reads 'as of <date>' (check 8); the body line carries it ('as of 2026-12-16', and the KEV lookup of this pass reads catalogue 2026.12.15, CVE-2026-151937 not in KEV), the summary sentence does not; anchor it 'as of 2026-12-16'."
```

## Retro

The scope file carried every passage needed; the DrayTek 2026-11-30 date label needed the cached commit-list JSON, which the scope did not point at.
none

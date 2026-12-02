**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T21:36:31Z · ended_at=2026-12-02T21:40:30Z · duration_seconds=239

## Verification report: 2026-12-02T2049Z-intel (iter3.s2, role post-fix)

### Deltas

- #9 (Java4Shell, Arista paragraph): confirmed fixed. The doubled full stop is gone and the sentence reads "As of 2026-12-02 Arista says it is not aware of any malicious exploitation". The page prints "Arista is not currently aware of any malicious exploitation of this vulnerability" under revision 1.1 of December 2, 2026.
- #10 (Java4Shell record summary): confirmed fixed. The record now says "with no fixed release yet, a vendor script procedure as mitigation for the appliances and no mitigation for CV-CUE". Arista's Resolution sections all read "This section will be updated once fixed releases are available" and the script sits under Mitigation.
- #11 (Unit 42 entry, Arctic Wolf detections): confirmed fixed. "regardless of the model behind them" matches "These behaviors were surfaced in an LLM-agnostic manner."
- #12 (Unit 42 entry, frameworks): confirmed fixed. The section names ARTEX, PentAGI, CyberStrikeAI, CAIRN and Redamon, as the page does ("among those Arctic Wolf observed in connection with malicious activity"). The ARTEX, PentAGI and Cairn keys now point at named text.
- #13 (Unit 42 entry, cadence): confirmed fixed. The added sentence ("its 27-second median is far slower than Unit 42's 1.4-second figure, so command cadence is a lead rather than a fixed threshold") is recomputed correctly from the two cited figures (page: "median interval of 27 seconds", "frequently measured in seconds"). No new defect.
- The remediation of the earlier Cisco workaround statements is also confirmed. Cisco 1.6 prints "Workarounds exist for a number of products to disable Java features that lead to the vulnerable condition", and the three clauses that said Cisco offers no workaround were cut from the 2026-11-19, 2026-11-26 and 2026-12-02T04:52:10Z sections. A grep finds no remaining "no workaround" for Cisco. The Palo Alto "offers no workaround" at line 294 is correct: PAN's page says "No known workarounds exist for this issue."

### Scope walk

All 22 claims of the shard have a verdict row in `verification.iter3.s2.claims.yaml`, all `ok`. Cisco, Arista and Arctic Wolf were read fresh. The summary claim was also spot-checked on fresh Elastic (Logstash fixed in 8.19.26, 9.4.10, 9.5.7), Calif (CVSS 4.0 9.2), the cached Tenable body (GreyNoise attempts, VulnCheck, Immersive claim), Atlassian ("Remove your instance from the internet until you can patch or apply mitigations, if possible") and both Siemens advisories (SSA-810379 V1.1 no fix, SSA-272816 V1.2 fixes V1.15.21, V2.3.3, V3.0.3). The Cisco count "about 26 other products" at version 1.4 recomputes: 28 listed at 1.6 less the two added in 1.6.

Changelog contract (check 10), both entries:
- Java4Shell: `updated_at` 2026-12-02T21:11:41Z equals the last record's `at` and the closing `## Update — 2026-12-02T21:11:41Z` heading. The git diff shows only changes the record's `fields` names, plus `updated_at` and the Cisco source date correction 2026-11-30 to 2026-11-18 (Cisco's 1.0 initial release, 2026-NOV-18). The delta is genuine (Cisco 1.6, Arista 0228 rev 1.1), and the record summary states what the section states.
- Unit 42 web-shell entry: `updated_at` 2026-12-02T21:13:22Z equals the record `at` and the section heading. Every changed line is covered by the record's `fields`. The five added technique ids (T1059.003, T1059.004, T1078.004, T1552.001, T1555.006) resolve and the Arctic Wolf page supports each (cmd.exe, PHP-FPM shells, AWS credentials, "harvested application credentials from configuration files", Secrets Manager retrieval). The `multi-source` verification and the sourcing_note match the three cited sources. The ReliaQuest and Unit 42 statements in the sourcing_note were re-read on their cached pages and hold. The update is the same finding as the entry (agentic web-shell footholds), and the other in-window ARTEX and CyberStrikeAI entries are distinct reports.
- No em dash, workflow language or IOC in reader-facing text of either entry. Both entries' evidence quotes were re-read on the pages and match.

Run record notes: the claims about files, counts and dispositions for these two entries hold (three cut Cisco "no workaround" clauses, three Arista registry keys, the Arctic Wolf verification move and ARTEX, PentAGI and Cairn keys, `entries_updated: 3`, the 2.4 hour gap from 18:23Z). The line "Verification: VERIFICATION_PLACEHOLDER" is still a placeholder for the main agent to fill before publish.

### F11 — Editorial / less-is-more flags

#1 `2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce`: "Cisco's advisory reached version 1.6 (status Final, 2026-DEC-02)". Every other date in the entry is ISO (2026-12-02, 2026-11-30). Cisco prints the date as 2026-DEC-02 and the date is correct, so this is style only: write 2026-12-02.

### Verdict

CLEAN (truth: 0, editorial: 0, advisory: 1)

Coverage: no missed angle found. Fresh reads of HPE (revision 1, ClearPass HF3 still "ETA: December 01, 2026"), Mitel (revision 2.0, 2026-11-24), Fortinet (last change 2026-11-30), Splunk (last updated 2026-11-30) and Palo Alto (no workarounds) show no revision the Java4Shell entry lacks.

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
  claim_id: 1a390ddc5a
  url_or_quote: "Cisco's advisory reached version 1.6 (status Final, 2026-DEC-02)"
  summary: "The newest section copies the page's own date format '2026-DEC-02' while every other date in the entry is ISO (2026-12-02, 2026-11-30). Cisco's revision table prints '2026-DEC-02' and the date is correct, so this is style only: write 2026-12-02."
```

## Retro

- The scope file listed three bodies only; Unit 42, ReliaQuest and the summary's other cited pages had to be located with `fetch_source.py cached`. A `bodies:` row for every page a frontmatter claim relies on would save a step.
- Frontmatter summary claims have no `urls` or `passages`, so their verification means re-deriving the cited page per fact; a per-sentence URL pointer would make that cheaper.

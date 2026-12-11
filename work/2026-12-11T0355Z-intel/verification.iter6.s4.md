**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T06:19:56Z · ended_at=2026-12-11T06:25:24Z · duration_seconds=328

## Verification report: 2026-12-11T0355Z-intel (iter6.s4, role post-fix)

### Deltas

- 9. IIS actions[0]: confirmed fixed. It now reads 'restart every IIS server that needs it (Tenable notes some hotpatch packages do not)', which Tenable's text ('marks the Windows Server 2025 and Windows 11 hotpatch packages as not requiring a restart, and marks KB5143584 for Windows Server 2022 as requiring one') supports. The same blanket 'restart every IIS server' remains in the immediate_action title (finding F3, low confidence).

### F3 Citation does not support the claim

#1 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 5b7f6e6861 · "immediate_action.title: "Patch and restart every IIS server with the 2026-12-10 out-of-band Windows update""
  (low confidence) The title still tells the reader to restart every IIS server, while Tenable (https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched) says 'Its update table marks the Windows Server 2025 and Windows 11 hotpatch packages as not requiring a restart'. The iteration 5 fix put the hedge into actions[0] and the action text ('some hotpatch packages need none, per Tenable') but the title carries the blanket form. Write 'Patch IIS servers with the 2026-12-10 out-of-band Windows update and complete any restart the package requires'.
  class: modality

### F8 Needs more research

#2 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · "cves[CVE-2026-105519].fixed: "Windows Server 2025 10.0.26100.34034 (KB5143580) ... Windows 11 24H2 10.0.26100.10251, 25H2 10.0.26200.10251, 26H1 10.0.28000.3782 and 26H2 10.0.26300.10251"; Exposure line: "(it also lists an earlier build, ending 10187, for 24H2, 25H2 and 26H2)"; immediate_action: "Server 2025 10.0.26100.34034""
  The fixed field and immediate_action carry only the restart-requiring builds. Microsoft's per-product table behind the cited update-guide page (api.msrc.microsoft.com/sug/v2.0/en-US/affectedProduct filtered on CVE-2026-105519, read in this iteration) lists the hotpatch packages as fixed at lower builds with no reboot: Windows Server 2025 KB5143588 Security Hotpatch Update fixedBuildNumber 10.0.26100.33922 (rebootRequired No), Windows 11 24H2/25H2/26H2 KB5143587 at 10.0.26100.10187, 10.0.26200.10187 and 10.0.26300.10187 (rebootRequired No). A hotpatched Server 2025 host at 33922 therefore reads as below the stated fixed build 34034, and the 10187 builds in the Exposure line are not explained as the hotpatch builds. Add the hotpatch builds (Server 2025 33922, Windows 11 ending 10187) with their KB numbers to the fixed field and say in the Exposure line that the 10187 rows are the hotpatch package.
  class: version

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 1)

Coverage: no missed angle found
Claims: 47 in scope, 47 with a verdict row (F3 1, ok 46)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 5b7f6e6861
  url_or_quote: "immediate_action.title: \"Patch and restart every IIS server with the 2026-12-10 out-of-band Windows update\""
  summary: "(low confidence) The title still tells the reader to restart every IIS server, while Tenable (https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched) says 'Its update table marks the Windows Server 2025 and Windows 11 hotpatch packages as not requiring a restart'. The iteration 5 fix put the hedge into actions[0] and the action text ('some hotpatch packages need none, per Tenable') but the title carries the blanket form. Write 'Patch IIS servers with the 2026-12-10 out-of-band Windows update and complete any restart the package requires'."
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  url_or_quote: "cves[CVE-2026-105519].fixed: \"Windows Server 2025 10.0.26100.34034 (KB5143580) ... Windows 11 24H2 10.0.26100.10251, 25H2 10.0.26200.10251, 26H1 10.0.28000.3782 and 26H2 10.0.26300.10251\"; Exposure line: \"(it also lists an earlier build, ending 10187, for 24H2, 25H2 and 26H2)\"; immediate_action: \"Server 2025 10.0.26100.34034\""
  summary: "The fixed field and immediate_action carry only the restart-requiring builds. Microsoft's per-product table behind the cited update-guide page (api.msrc.microsoft.com/sug/v2.0/en-US/affectedProduct filtered on CVE-2026-105519, read in this iteration) lists the hotpatch packages as fixed at lower builds with no reboot: Windows Server 2025 KB5143588 Security Hotpatch Update fixedBuildNumber 10.0.26100.33922 (rebootRequired No), Windows 11 24H2/25H2/26H2 KB5143587 at 10.0.26100.10187, 10.0.26200.10187 and 10.0.26300.10187 (rebootRequired No). A hotpatched Server 2025 host at 33922 therefore reads as below the stated fixed build 34034, and the 10187 builds in the Exposure line are not explained as the hotpatch builds. Add the hotpatch builds (Server 2025 33922, Windows 11 ending 10187) with their KB numbers to the fixed field and say in the Exposure line that the 10187 rows are the hotpatch package."
```

## Retro

The cached NCSC-CH body is the dashboard listing, not post 13337 (quote not machine-checkable); `fetch_source.py ncsc-csh post 13337` read the full text in one call. A scope note for SPA hash-route sources naming that recipe would save a step.
The cached MSRC IIS page has no update table (JS shell); the MSRC affectedProduct API through `fetch_source.py --max-chars 400000 url` gave the per-product fixed builds and reboot flags, which the cache cannot show.

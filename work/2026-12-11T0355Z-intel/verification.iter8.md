**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T06:45:29Z · ended_at=2026-12-11T06:49:22Z · duration_seconds=233

## Verification report: 2026-12-11T0355Z-intel (iter8, role fix-check)

### Deltas

- 1. IIS actions[0] (F18 c): confirmed fixed. The Exposure-line pointer is gone and the action is self-contained (install the 2026-12-10 update for the server's Windows release, restart where the package needs one, NemesIIS-patched servers included); cves[].fixed and immediate_action carry the builds.
- 2. IIS immediate_action: the four Windows 11 builds (24H2 10.0.26100.10251, 25H2 10.0.26200.10251, 26H1 10.0.28000.3782, 26H2 10.0.26300.10251) match the Cyber Centre table and Censys; the hotpatch builds (26100.33922, 10187) match the KB5143588 and KB5143587 pages. Still wrong: 'the hotpatch packages need none, per Tenable' is broader than Tenable, which names only the Server 2025 and Windows 11 hotpatch packages and says Server 2022 including Hotpatch (KB5143584) needs a restart (new F3, scope, 1755ec3ea6).
- 3. Danfoss sourcing_note (BACS approach): confirmed. BACS report section 2.3 reads 'Bei den meisten Fällen wurde die Vorgehensweise der Angreifer als wenig anspruchsvoll bezeichnet'; the other clauses (French attribution to 11-12 October only, Midnight Blue page prints only 'November, 2026', BSI relay on 11.11.2026) hold.
- 5. Vapor Panda sourcing_note: confirmed. The entry cites only the two CrowdStrike reports, the first says the controller 'intermittently exposed ... ARTEX agent transcripts', the second 'nine days of transcripts from one ARTEX host', and attribution rests on the controller 'linked to VAPOR PANDA infrastructure'.
- 6. FortiWeb: 'As of 2026-12-11' and 'treated as' confirmed. The raw Fortinet page shows Known Exploited No with a Timeline of only 2026-12-09 Initial publication, read 2026-12-11; NCSC-CH post 13337 (API read) says 'Exploited according to Fortinet, not yet in KEV catalog.'
- 7. DGFiP priority notable: confirmed. Single-victim event of 2026-08-14, the CNIL notice adds control-failure findings and no new technique or 7-day decision; the update record's fields now lists priority; the run record states no DGFiP priority, so no run-record fact moved.

### F3 Citation does not support the claim

#1 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim 1755ec3ea6 · "complete the restart today (the hotpatch packages need none, per Tenable; Server 2025 hotpatch build 26100.33922, Windows 11 hotpatch builds ending 10187)"
  Tenable (https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched) says 'Its update table marks the Windows Server 2025 and Windows 11 hotpatch packages as not requiring a restart, and marks KB5143584 for Windows Server 2022 as requiring one. Microsoft's guidance says KB5143584 also covers Windows Server 2022 Hotpatch.' 'The hotpatch packages need none, per Tenable' is broader than the page (a Server 2022 hotpatch machine does need the restart), and the entry's own summary and actions[0] carry the page's 'some hotpatch packages'. Narrow to 'the Server 2025 and Windows 11 hotpatch packages need none, per Tenable (a Server 2022 hotpatch server takes KB5143584, which needs one)'.
  class: scope

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 0)

Coverage: no missed angle found (fix-check: whole-run checks not in scope)
Claims: 20 in scope, 20 with a verdict row (F3 1, ok 19)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: 1755ec3ea6
  url_or_quote: "complete the restart today (the hotpatch packages need none, per Tenable; Server 2025 hotpatch build 26100.33922, Windows 11 hotpatch builds ending 10187)"
  summary: "Tenable (https://www.tenable.com/blog/cve-2026-105519-frequently-asked-questions-about-microsoft-iis-zero-day-vulnerability-patched) says 'Its update table marks the Windows Server 2025 and Windows 11 hotpatch packages as not requiring a restart, and marks KB5143584 for Windows Server 2022 as requiring one. Microsoft's guidance says KB5143584 also covers Windows Server 2022 Hotpatch.' 'The hotpatch packages need none, per Tenable' is broader than the page (a Server 2022 hotpatch machine does need the restart), and the entry's own summary and actions[0] carry the page's 'some hotpatch packages'. Narrow to 'the Server 2025 and Windows 11 hotpatch packages need none, per Tenable (a Server 2022 hotpatch server takes KB5143584, which needs one)'."
```

## Retro

The ncsc-csh recipe read NCSC-CH post 13337 cleanly where the cached SPA listing page could not carry the quote; the scope row for that claim had no passages, so the claim cost an extra read.
The cached BSI PDF was absent from the cache and the extract dropped its dateline; a one-call lookup of the Danfoss cited pages by claim would have saved three calls.

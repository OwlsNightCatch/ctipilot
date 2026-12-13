**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-13T04:49:23Z · ended_at=2026-12-13T04:54:42Z · duration_seconds=319

## Verification report: 2026-12-13T0356Z-intel (iter3.s2, role post-fix)

### Deltas

- 3 (T1190 on the Treasury entry, declined): rebuttal accepted on this read. The communiqué says an actor 'a exploité une récente faille critique liée à un applicatif Microsoft pour accéder au système d'information', the entry never calls the application internet-facing, and no closer active id exists; no new finding.
- 5 (IIS Exposure citation): confirmed fixed. The condition now cites the MSRC page (current FAQ, revision 2.1: 'Forms authentication or URL based authorization') and Tenable is kept only for 'not every deployment uses these settings', named as relaying the earlier wording. Residual: the clause carries no date for Microsoft's changed wording (low-confidence F3, class revision).
- 6 (IIS revision clause versus guidance list): confirmed fixed. The 2.1 clause ends on the MSRC CVE page (revision log '2.1 2026-12-12: Updated FAQ information'), and the priority list ('IIS servers that rely on URL-based authorization, such as deny rules that protect sensitive paths') is its own clause cited to the MSRC customer-guidance blog.
- 7 (guidance statement dated): confirmed fixed. The guidance change log reads 'December 12, 2026: Clarified that the December 10 Windows update doesn't include the December 8 .NET Framework security update' and the section dates the clarification 2026-12-12.
- 8 (Czech agency name): confirmed fixed. The body and sourcing note now say 'an announcement it links on dia.gov.cz'; BleepingComputer quotes and links that announcement ('the announcement said'), and no agency name remains in the entry. The dia.gov.cz URL still returns HTTP 404 on a fresh fetch, and it is no longer cited.

### F3 Citation does not support the claim

#1 · 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw · claim eb21298976 · "**Exposure:** an IIS server that hosts an application using ASP.NET Forms authentication or URL-based authorization ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)); Tenable, relaying Microsoft's earlier wording of the condition, notes that not every deployment uses these settings"
  (low confidence) The MSRC page states this condition only since revision 2.1 (2.1 2026-12-12: Updated FAQ information); on 2026-12-10, the label date, Tenable and Censys both carry Microsoft's narrower wording (Forms authentication and configuration-based access restrictions on a protected endpoint). The clause names Microsoft's 'earlier wording' with no date and never names the revision for the current wording, which a clause about a page's current state should (the dated revision 2.1 sentence sits only in the later section). Name it in the clause, for example 'Microsoft's advisory, as revised on 2026-12-12 (revision 2.1), says ...'. The paragraph-2 sentence ca3d12bd10 and the summary state the same current wording without a date, so the one edit can cover them.
  class: revision

### F14 Quantifier without source

#2 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim 2bf5a4acd9 · "The ministry says its network was never segmented in a way that would have significantly reduced the impact of such a shutdown"
  (low confidence) The cited Lupa.cz article (2026-12-11) quotes the ministry as 'V minulosti nedošlo k segmentaci sítě, která by dopady takového odstavení výrazně snížila' (in the past, no network segmentation took place that would have significantly reduced the impact of such a shutdown). The page has no word for 'never'; 'in the past' or 'had not been' keeps the source's bound.
  class: scope

#3 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim f51f01218d · "It also says its network was never segmented to limit a shutdown's impact"
  (low confidence) Same wording as the section sentence: the Lupa.cz article says 'V minulosti nedošlo k segmentaci sítě, která by dopady takového odstavení výrazně snížila' (in the past, no segmentation took place that would have significantly reduced the impact). 'Never' is not on the page; change it together with the section sentence.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found (shard s2; whole-run checks 19 and 20 belong to shard s1)
Claims: 26 in scope, 26 with a verdict row (F14 2, F3 1, ok 23)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-11/cve-2026-105519-microsoft-iis-path-equivalence-flaw
  claim_id: eb21298976
  url_or_quote: "**Exposure:** an IIS server that hosts an application using ASP.NET Forms authentication or URL-based authorization ([Microsoft MSRC, 2026-12-10](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519)); Tenable, relaying Microsoft's earlier wording of the condition, notes that not every deployment uses these settings"
  summary: "(low confidence) The MSRC page states this condition only since revision 2.1 (2.1 2026-12-12: Updated FAQ information); on 2026-12-10, the label date, Tenable and Censys both carry Microsoft's narrower wording (Forms authentication and configuration-based access restrictions on a protected endpoint). The clause names Microsoft's 'earlier wording' with no date and never names the revision for the current wording, which a clause about a page's current state should (the dated revision 2.1 sentence sits only in the later section). Name it in the clause, for example 'Microsoft's advisory, as revised on 2026-12-12 (revision 2.1), says ...'. The paragraph-2 sentence ca3d12bd10 and the summary state the same current wording without a date, so the one edit can cover them."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: 2bf5a4acd9
  url_or_quote: "The ministry says its network was never segmented in a way that would have significantly reduced the impact of such a shutdown"
  summary: "(low confidence) The cited Lupa.cz article (2026-12-11) quotes the ministry as 'V minulosti nedošlo k segmentaci sítě, která by dopady takového odstavení výrazně snížila' (in the past, no network segmentation took place that would have significantly reduced the impact of such a shutdown). The page has no word for 'never'; 'in the past' or 'had not been' keeps the source's bound."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: f51f01218d
  url_or_quote: "It also says its network was never segmented to limit a shutdown's impact"
  summary: "(low confidence) Same wording as the section sentence: the Lupa.cz article says 'V minulosti nedošlo k segmentaci sítě, která by dopady takového odstavení výrazně snížila' (in the past, no segmentation took place that would have significantly reduced the impact). 'Never' is not on the page; change it together with the section sentence."
```

## Retro

The MSRC Security Update Guide page has no Security Updates table in the cache or in the msrc recipe output (FAQ, revisions only), so 'Microsoft's advisory lists X but not the .NET Framework update' can only be settled from Tenable's dated note plus the revision log; a recipe that returned the product table would settle it directly.
Piping fetch_source --grep through head prints a BrokenPipe error line on stderr; a --max-lines option would avoid it.
The Czech entry's primary is now a trade-press relay of the ministry's press conference (the dia.gov.cz notice is a 404 and no ministry-owned page surfaced by search), which I did not raise as F6 because I could name no reachable replacement.

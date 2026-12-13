**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-13T04:56:22Z · ended_at=2026-12-13T05:00:38Z · duration_seconds=256

## Verification report: 2026-12-13T0356Z-intel (iter4.s2, role confirmation)

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 231261ce27 · "Its earlier post on a different operator now counts 150 webshells on 92 hosts at 78 organisations ([SOCRadar, 2026-12-11](https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/))"
  The cited SOCRadar page prints a visible revision label ('Updated Dec 12, 2026'; article date_modified 2026-12-12) and says 'The first version of this post counted 83 hosts with webshells at 65 organizations; the updated count is 92 hosts at 78 organizations'. The clause reports the revised counts ('now counts') without naming the revision date, which the canonical phrasing for a publisher revision requires. Fix: name the update, for example 'SOCRadar's post of 2026-12-11, updated 2026-12-12, now counts 150 webshells on 92 hosts at 78 organisations'.
  class: revision

### F11 Editorial / less-is-more flags

#2 · 2026-12-13/french-treasury-directorate-breached-through-a-recent · "**Exposure:** a peer national administration's intrusion through a recent critical Microsoft flaw puts any administration that runs Microsoft applications in scope; the communiqué names neither product nor CVE, so exposure cannot be narrowed to a product from it."
  The Exposure line restates the headline ('breached via a recent critical Microsoft flaw; product and CVE not named') and adds only the broad inference that any administration running Microsoft applications is in scope, which no cited page states; the sources give no exposure discriminator. Consider dropping the label or leaving the defender decision to the takeaway line.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 1)

Coverage: no missed angle found
Claims: 32 in scope, 32 with a verdict row (F3 1, ok 31)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: 231261ce27
  url_or_quote: "Its earlier post on a different operator now counts 150 webshells on 92 hosts at 78 organisations ([SOCRadar, 2026-12-11](https://socradar.io/blog/us-government-exploitation-nemesiis-cve-2026-142748/))"
  summary: "The cited SOCRadar page prints a visible revision label ('Updated Dec 12, 2026'; article date_modified 2026-12-12) and says 'The first version of this post counted 83 hosts with webshells at 65 organizations; the updated count is 92 hosts at 78 organizations'. The clause reports the revised counts ('now counts') without naming the revision date, which the canonical phrasing for a publisher revision requires. Fix: name the update, for example 'SOCRadar's post of 2026-12-11, updated 2026-12-12, now counts 150 webshells on 92 hosts at 78 organisations'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-13/french-treasury-directorate-breached-through-a-recent
  url_or_quote: "**Exposure:** a peer national administration's intrusion through a recent critical Microsoft flaw puts any administration that runs Microsoft applications in scope; the communiqué names neither product nor CVE, so exposure cannot be narrowed to a product from it."
  summary: "The Exposure line restates the headline ('breached via a recent critical Microsoft flaw; product and CVE not named') and adds only the broad inference that any administration running Microsoft applications is in scope, which no cited page states; the sources give no exposure discriminator. Consider dropping the label or leaving the defender decision to the takeaway line."
```

## Retro

The ledger's passages for the Sophos telemetry clauses pointed at the Weaxor paragraph; the 181-hosts, ARTEX and key-rotation claims needed one extra grep each, so a per-clause best passage would save a call.
none further: one grep per page covered every claim; the SOCRadar page's visible 'Updated' label sits only in the raw page, so listing a page's printed revision labels in the scope row would make revision checks cheaper.

**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-13T04:41:06Z · ended_at=2026-12-13T04:45:41Z · duration_seconds=275

## Verification report: 2026-12-13T0356Z-intel (iter2.s1, role post-fix)

### Deltas

- 1 (Sophos date): confirmed fixed. Inline label and sources[] carry 2026-12-09 (JSON-LD datePublished), the prose dates the Weaxor paragraph to the 2026-12-11 update, page shows 'December 11 21:06 UTC'.
- 2 (second vendor / same workspace): wording changed, new defect. 'which Hudson Rock reports from the same workspace, and no victim has confirmed them' is cited to the SOCRadar page only, which carries neither (F3 on 4bf8132e2c); the same-workspace link is the entry's inference, stated in the Hudson Rock paragraph as fact (low-confidence F13 on a5e9a9eb61).
- 3 (per-country figures): confirmed fixed, labelled loader endpoints, matches 'The United States had the most loader endpoints (155), followed by Iran (73), China (59), the United Kingdom (33) and the Netherlands (29)'.
- 13 (Treasury Exposure 'servers'): confirmed fixed, now 'runs Microsoft applications'; nothing new beyond the pages.
- 14 (Treasury takeaway 'application servers you expose'): confirmed fixed, now 'the Microsoft applications you run'.
- 15 (Treasury composition sentence): confirmed deleted; no workflow language remains.
- 16 (Treasury references): entry fixed (references: []), but the run record's Published paragraph still says the entry references the NemesIIS and IIS entries (F4 run-record finding); T1190 left with no page stating internet exposure (low-confidence F4).

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim 4bf8132e2c · "the counts come from the operator's own files, which Hudson Rock reports from the same workspace, and no victim has confirmed them ([SOCRadar, 2026-12-12](https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/))"
  the SOCRadar page carries only 'Every figure in this post is what the operator recorded in its own files' and 'No attacker or victim system was accessed for this analysis'; it names no Hudson Rock and says nothing on whether a victim has confirmed anything. 'Hudson Rock reports from the same workspace' and 'no victim has confirmed them' are on no page cited at this clause (the Hudson Rock page says only 'These are internally corroborated technical findings, not victim-side confirmation'). Narrow the SOCRadar clause to the operator's-own-files bound and move the Hudson Rock link and the not-victim-confirmed wording to the Hudson Rock citation, worded as that page words it.
  class: scope

### F4 Unsupported / hallucinated facts

#3 · 2026-12-13/french-treasury-directorate-breached-through-a-recent · claim 97650c4229 · "techniques: [T1190]"
  (low confidence) T1190 is Exploit Public-Facing Application, but neither the communiqué ('une récente faille critique liée à un applicatif Microsoft') nor the Challenges/AFP report says the application is internet-facing; iteration 1 removed the same unsupported 'server' and 'exposed' wording from the prose. Keep T1190 only if you accept it as the closest id for an exploited flaw with no stated exposure.

#4 · runs/2026-12-13/2026-12-13T0356Z-intel · "One new entry: the French Treasury directorate (DG Trésor) intrusion, ... which references the NemesIIS and IIS entries because the ministry names a recent critical Microsoft flaw but neither product nor CVE."
  stale after the iteration 1 remediation: entries/2026-12-13/french-treasury-directorate-breached-through-a-recent.md now has 'references: []' (the fix for finding 16 emptied it, 'no cited page links the intrusion to the two IIS flaws'). Drop the 'which references ... CVE' clause from the Published paragraph of the run record.

### F13 Analytical link as fact

#2 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim a5e9a9eb61 · "Hudson Rock reports the same exposed operator workspace SOCRadar describes, with 588 retained execution identities across 527 hosts"
  (low confidence) the InfoStealers page never names SOCRadar and calls its workspace 'a second exposed NemesIIS workspace' (second to Hudson Rock's own earlier government-focused one, which the 2026-12-12 section describes with 91 hostnames); the identity with SOCRadar's second operator is the entry's inference from matching figures (25,405 target entries, 594 endpoints on 532 hosts, 576 alive at the 19:45 UTC Dec 10 check on both pages). The match looks right, so state it as such ('whose figures match SOCRadar's second operator') and say it is Hudson Rock's second workspace, distinct from the 91-hostname one above.
  class: attribution

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 2)

Coverage: no missed angle found
Claims: 31 in scope, 31 with a verdict row (F13 1, F3 1, F4 1, ok 28)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: 4bf8132e2c
  url_or_quote: "the counts come from the operator's own files, which Hudson Rock reports from the same workspace, and no victim has confirmed them ([SOCRadar, 2026-12-12](https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/))"
  summary: "the SOCRadar page carries only 'Every figure in this post is what the operator recorded in its own files' and 'No attacker or victim system was accessed for this analysis'; it names no Hudson Rock and says nothing on whether a victim has confirmed anything. 'Hudson Rock reports from the same workspace' and 'no victim has confirmed them' are on no page cited at this clause (the Hudson Rock page says only 'These are internally corroborated technical findings, not victim-side confirmation'). Narrow the SOCRadar clause to the operator's-own-files bound and move the Hudson Rock link and the not-victim-confirmed wording to the Hudson Rock citation, worded as that page words it."
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: a5e9a9eb61
  url_or_quote: "Hudson Rock reports the same exposed operator workspace SOCRadar describes, with 588 retained execution identities across 527 hosts"
  summary: "(low confidence) the InfoStealers page never names SOCRadar and calls its workspace 'a second exposed NemesIIS workspace' (second to Hudson Rock's own earlier government-focused one, which the 2026-12-12 section describes with 91 hostnames); the identity with SOCRadar's second operator is the entry's inference from matching figures (25,405 target entries, 594 endpoints on 532 hosts, 576 alive at the 19:45 UTC Dec 10 check on both pages). The match looks right, so state it as such ('whose figures match SOCRadar's second operator') and say it is Hudson Rock's second workspace, distinct from the 91-hostname one above."
- code: F4
  category: hallucinated-fact
  entry: 2026-12-13/french-treasury-directorate-breached-through-a-recent
  claim_id: 97650c4229
  url_or_quote: "techniques: [T1190]"
  summary: "(low confidence) T1190 is Exploit Public-Facing Application, but neither the communiqué ('une récente faille critique liée à un applicatif Microsoft') nor the Challenges/AFP report says the application is internet-facing; iteration 1 removed the same unsupported 'server' and 'exposed' wording from the prose. Keep T1190 only if you accept it as the closest id for an exploited flaw with no stated exposure."
- code: F4
  category: hallucinated-fact
  entry: runs/2026-12-13/2026-12-13T0356Z-intel
  url_or_quote: "One new entry: the French Treasury directorate (DG Trésor) intrusion, ... which references the NemesIIS and IIS entries because the ministry names a recent critical Microsoft flaw but neither product nor CVE."
  summary: "stale after the iteration 1 remediation: entries/2026-12-13/french-treasury-directorate-breached-through-a-recent.md now has 'references: []' (the fix for finding 16 emptied it, 'no cited page links the intrusion to the two IIS flaws'). Drop the 'which references ... CVE' clause from the Published paragraph of the run record."
```

## Retro

Scope header pre-located passages were reliable; the single costly part was proving 'same workspace' and 'no victim confirmed' absences, which needed whole-page greps of two vendor pages.
Run-record notes are not in the claim ledger, so stale statements after a remediation (the Treasury references clause) are only found by reading the record against the entry; a ledger row per run-record sentence about an entry's frontmatter would catch them.

**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-07T04:31:20Z · ended_at=2026-12-07T04:37:52Z · duration_seconds=392

## Verification report: 2026-12-07T0356Z-intel (iter2.s1, role post-fix)

### Deltas

- Delta 1 (F16 Exchange priority, declined): rebuttal read against the cited facts and accepted as within the calibration band. The Exchange Team post says the mitigation 'is already published and is enabled automatically' for EM Service on a June 2026 or newer build and that 'Servers that still have CVE-2026-42897 mitigation in place are already mitigated', so the day-critical population is the EM-off or older-build servers; the entry keeps its confirm-today takeaway and one action. No new finding.
- Delta 2 (F14 'only protection', applied): confirmed fixed. Exposure line now reads 'the mitigation is what Microsoft offers until the security update ships', which the post's 'Using EM Service is the best way ... right away' and 'will release and announce a security update ... in the future' carry. Nothing new introduced.

### F3 Citation does not support the claim

#2 · 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693 · claim 1361580a25 · "an unhealthy OWACalendar.Proxy health set, a broken OWA Print Calendar, missing inline images and error 500 on published calendars after the mitigation are effects Microsoft documents for it, not signs of an attack"
  (low confidence) The Exchange Team post hedges three of the four: 'Inline images might not display correctly in the recipients OWA reading pane', 'OWACalendar.Proxy healthset might start showing unhealthy once the mitigation is in effect', 'Published calendars might not work with error 500'; only Print Calendar is stated flat ('does not work'). The line states them as certain effects ('missing inline images' is also stronger than 'might not display correctly'). Fix: carry the hedge ('can show', 'may fail') so a responder does not read an absent symptom as a failed mitigation.
  class: modality

### F14 Quantifier without source

#1 · runs/2026-12-07/2026-12-07T0356Z-intel · "Wordfence's account of attacker JavaScript delivered through two vendor feeds into eight WordPress plugins, with hidden administrators created"
  Run-record Published paragraph (ExtendThemes sentence) still carries the pre-fix scope. Wordfence (https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/) says: 'Our investigation found attacker-controlled notifications on two vendor-operated feeds. In the attack we examined, Kubio was the only plugin for which we observed the malicious notice execute', 'The SiteLeads and iConvert feeds were clean when we checked them', and the legacy-feed notice 'was cached but failed the plugins' date check'. The two poisoned feeds (kubiobuilder.com, extendthemes.com) are polled by five plugins (Kubio and the four legacy ones); eight is the count of plugins that print a notice unescaped, and JavaScript ran only through Kubio. The corrected entry says so, the record does not. Fix: 'attacker notices on two vendor feeds polled by five plugins, JavaScript observed to run only in Kubio, all eight ExtendThemes plugins printing notices unescaped, hidden administrators created on a Kubio site'.
  class: scope

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 1)

Coverage: no missed angle found (42 probe 'new' items read against the findings dispositions: Greece tax portal, Transnet, LG, Principal, Woolworths, ArtexPot, Jira, Tanzu all dispositioned; five in-window web searches surfaced no further exploited edge CVE or Swiss public-sector incident)
Claims: 21 in scope, 21 with a verdict row (F3 1, ok 20)

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: scope
  entry: runs/2026-12-07/2026-12-07T0356Z-intel
  url_or_quote: "Wordfence's account of attacker JavaScript delivered through two vendor feeds into eight WordPress plugins, with hidden administrators created"
  summary: "Run-record Published paragraph (ExtendThemes sentence) still carries the pre-fix scope. Wordfence (https://www.wordfence.com/blog/2026/12/extendthemes-supply-chain-compromise/) says: 'Our investigation found attacker-controlled notifications on two vendor-operated feeds. In the attack we examined, Kubio was the only plugin for which we observed the malicious notice execute', 'The SiteLeads and iConvert feeds were clean when we checked them', and the legacy-feed notice 'was cached but failed the plugins' date check'. The two poisoned feeds (kubiobuilder.com, extendthemes.com) are polled by five plugins (Kubio and the four legacy ones); eight is the count of plugins that print a notice unescaped, and JavaScript ran only through Kubio. The corrected entry says so, the record does not. Fix: 'attacker notices on two vendor feeds polled by five plugins, JavaScript observed to run only in Kubio, all eight ExtendThemes plugins printing notices unescaped, hidden administrators created on a Kubio site'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693
  claim_id: 1361580a25
  url_or_quote: "an unhealthy OWACalendar.Proxy health set, a broken OWA Print Calendar, missing inline images and error 500 on published calendars after the mitigation are effects Microsoft documents for it, not signs of an attack"
  summary: "(low confidence) The Exchange Team post hedges three of the four: 'Inline images might not display correctly in the recipients OWA reading pane', 'OWACalendar.Proxy healthset might start showing unhealthy once the mitigation is in effect', 'Published calendars might not work with error 500'; only Print Calendar is stated flat ('does not work'). The line states them as certain effects ('missing inline images' is also stronger than 'might not display correctly'). Fix: carry the hedge ('can show', 'may fail') so a responder does not read an absent symptom as a failed mitigation."
```

## Retro

The ledger put the Exchange entry's rating row outside this shard's list and the run record's Published paragraph is outside the claim ledger, so the one defect found (ExtendThemes scope in the record) came from reading the record against the Wordfence page by hand; a ledger row for the record's per-entry sentences would settle it in the scope.
Run-record drop claims ('Fifth fire to drop this thread') still need several greps over prior records; a generated per-thread drop counter would make them one call.

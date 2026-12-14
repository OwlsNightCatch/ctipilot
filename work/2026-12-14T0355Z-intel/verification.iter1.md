**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-14T04:26:10Z · ended_at=2026-12-14T04:31:08Z · duration_seconds=298

## Verification report: 2026-12-14T0355Z-intel (iter1, role first)

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim eee94dd922 · "Unit 42 reports that between 12 and 13 December 2026 it observed four further clusters exploiting CVE-2026-142748 on its own unpatched honeypot Exchange server. In one automated intrusion that took about 75 seconds ... ([Palo Alto Networks Unit 42, 2026-12-11](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/))"
  The honeypot observations (four clusters, the 75-second intrusion, the 4.5-hour and 45-minute intervals, the miner, the /24 scan) exist on the Unit 42 page only through its revision note 'Updated Dec. 13, 2026 at 2:20 PT to add additional details on attacks observed against our unpatched honeypot Exchange Server' (page date_published 2026-12-11, date_modified 2026-12-13). The section's first Unit 42 sentence (and the uncited lead 746ef81439) does not name that revision, so a reader takes the 2026-12-11 label as the date of the report. The entry's own 2026-12-12 section names its revision ('Unit 42 added to its brief on 2026-12-12 that ...'). Fix: open the section with 'Unit 42 added to its brief on 2026-12-13 that ...' and keep the 2026-12-11 publication date as the citation label.
  class: revision

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 0)

Coverage: no missed angle found at the critical/high bar. Leads read and not flagged: Ivanti EPM CVE-2026-121653 is called actively exploited by one Action1 digest of 2026-12-08 only (not in KEV, no Ivanti or second source, outside the window); Ven0m (13 Swiss leak-site claims, deadline 2026-12-19) is a documented claims-only borderline drop; Cisco SEG CVE-2026-131530 is covered 2026-12-10.
Claims: 18 in scope, 18 with a verdict row (F3 1, ok 17)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "eee94dd922"
  url_or_quote: "Unit 42 reports that between 12 and 13 December 2026 it observed four further clusters exploiting CVE-2026-142748 on its own unpatched honeypot Exchange server. In one automated intrusion that took about 75 seconds ... ([Palo Alto Networks Unit 42, 2026-12-11](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/))"
  summary: "The honeypot observations (four clusters, the 75-second intrusion, the 4.5-hour and 45-minute intervals, the miner, the /24 scan) exist on the Unit 42 page only through its revision note 'Updated Dec. 13, 2026 at 2:20 PT to add additional details on attacks observed against our unpatched honeypot Exchange Server' (page date_published 2026-12-11, date_modified 2026-12-13). The section's first Unit 42 sentence (and the uncited lead 746ef81439) does not name that revision, so a reader takes the 2026-12-11 label as the date of the report. The entry's own 2026-12-12 section names its revision ('Unit 42 added to its brief on 2026-12-12 that ...'). Fix: open the section with 'Unit 42 added to its brief on 2026-12-13 that ...' and keep the 2026-12-11 publication date as the citation label."
```

## Retro

The scope held only one entry and 18 claims, so cost sat in the whole-run checks: the run record's borderline-drop lines cite facts held only in findings.S*.yaml, and finding them took four greps.
fetch_source.py --grep rejects a pattern beginning with a dash, and a cached page with no match still prints its front matter; a one-line 'N matches' summary mode would save a filter pipe.
A scope row for the revision-note lines of a page (the 'Updated ...' footers) would let a clause that rests on a revised page be checked for naming the revision without a separate grep.

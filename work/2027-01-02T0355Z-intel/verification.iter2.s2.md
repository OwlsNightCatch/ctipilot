**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T05:35:19Z · ended_at=2027-01-02T05:39:34Z · duration_seconds=255

## Verification report: 2027-01-02T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- #8 F8 (GHSA-275v paragraph): applied and supported by the advisory (ranges, fixed releases, 10 December); it introduced the version-list confusion reported as F8 below.
- #11 F4 (action date): confirmed fixed, "1 January 2027" and the advisory id are gone from actions[0].
- #12 F13 (0xRuby name): confirmed fixed, section and record summary say "a hacker claims"; Le Figaro carries 13.3 million and the ministry not having responded.
- #13 F3 (hedges): confirmed fixed in headline, summary, actions[0] and body.
- #14 F8 (below 8.5): confirmed fixed in actions[0], summary and Exposure.
- #15 F11 (takeaway, verb): confirmed fixed, takeaway cut and its point carried by actions[1].
- #16 F11 (DDP markers): confirmed fixed, /users/updateAsync named and requestLoginTokenForUser marked as the CVE-2026-162164 method, matching Ostorlab.
- #17 F11 (record summary): confirmed fixed, it now states ANSSI, the Bourges defacement and the Housing Ministry claim as the section does.

### F8 Needs more research

#1 · 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated · "body: "fixed from 8.5.6, 8.6.5, 8.7.3, 8.8.3, 8.9.2, 9.0.1 and 9.1.0, all below the releases here"; Exposure: "(8.5.8 to 9.1.3; older ones move to 8.5.8 or later)""
  Decision: which build to deploy and who is still exposed. The only per-branch version list in the body is the fix list of the OTHER flaw (the GHSA-275v paragraph the iteration-1 fix added), and most of those builds are still open to the exploited CVE-2026-162163 (GHSA-c4hh: ">= 8.7.0, < 8.7.5" is affected, yet 8.7.3 reads as "fixed"). The exploited flaw's own fixed releases appear nowhere in the body or actions[]. The advisory says "Upgrade to 9.1.3, 9.0.3, 8.9.4, 8.8.5, 8.7.5, 8.6.7, 8.5.8 or later". "8.5.8 to 9.1.3" also reads as an affected range, and "the releases here" points at releases the text has not named. Fix: in Exposure write "below 8.5.8, 8.6.7, 8.7.5, 8.8.5, 8.9.4, 9.0.3 or 9.1.3 (older than 8.5: move to 8.5.8 or later)"; replace the GHSA-275v version list and "all below the releases here" with "the upgrade for CVE-2026-162163 closes it too"; optionally name the same seven releases in actions[0], which is otherwise not executable on its own.
  class: fix

### F11 Editorial / less-is-more flags

#2 · 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated · ""Application logs: administrator accounts and recent password changes that the account owners did not make""
  The relative clause cannot apply to administrator accounts (an account owner does not make them), so the item gives no sign for those. The advisory says only "Review administrator accounts and recent password changes". Fix: "password changes the account owner did not make, and administrator accounts your administrators cannot account for".

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 1)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 33 in scope, 33 with a verdict row (ok 33)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: fix
  entry: 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated
  url_or_quote: 'body: "fixed from 8.5.6, 8.6.5, 8.7.3, 8.8.3, 8.9.2, 9.0.1 and 9.1.0, all below the releases here"; Exposure: "(8.5.8 to 9.1.3; older ones move to 8.5.8 or later)"'
  summary: 'Decision: which build to deploy and who is still exposed. The only per-branch version list in the body is the fix list of the OTHER flaw (the GHSA-275v paragraph the iteration-1 fix added), and most of those builds are still open to the exploited CVE-2026-162163 (GHSA-c4hh: ">= 8.7.0, < 8.7.5" is affected, yet 8.7.3 reads as "fixed"). The exploited flaw''s own fixed releases appear nowhere in the body or actions[]. The advisory says "Upgrade to 9.1.3, 9.0.3, 8.9.4, 8.8.5, 8.7.5, 8.6.7, 8.5.8 or later". "8.5.8 to 9.1.3" also reads as an affected range, and "the releases here" points at releases the text has not named. Fix: in Exposure write "below 8.5.8, 8.6.7, 8.7.5, 8.8.5, 8.9.4, 9.0.3 or 9.1.3 (older than 8.5: move to 8.5.8 or later)"; replace the GHSA-275v version list and "all below the releases here" with "the upgrade for CVE-2026-162163 closes it too"; optionally name the same seven releases in actions[0], which is otherwise not executable on its own.'
- code: F11
  category: editorial-advisory
  entry: 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated
  url_or_quote: '"Application logs: administrator accounts and recent password changes that the account owners did not make"'
  summary: 'The relative clause cannot apply to administrator accounts (an account owner does not make them), so the item gives no sign for those. The advisory says only "Review administrator accounts and recent password changes". Fix: "password changes the account owner did not make, and administrator accounts your administrators cannot account for".'
```

## Retro

The two entries and their pages were small enough to read whole; the passage pointers added little beyond the page list.
One change: have the gate compare version lists in body paragraphs against cves[].fixed, which would surface a second advisory's list standing in for the entry's own.

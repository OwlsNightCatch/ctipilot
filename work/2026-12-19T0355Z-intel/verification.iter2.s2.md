**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-19T05:21:01Z · ended_at=2026-12-19T05:27:38Z · duration_seconds=397

## Verification report: 2026-12-19T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- #9 Oracle action and Defender takeaway carry Datadog's any-port and DISPATCHERS advice: confirmed against the Datadog page; the takeaway drops Datadog's 'If nothing uses XDB' condition (new F3, claim 8347e6c196).
- #21 Mitel duplicate KEV evidence: confirmed fixed, six evidence quotes carry six distinct CISA vulnerabilityName values, all eight CVEs are in the KEV feed dated 2026-12-18.
- #32 Acronis earlier-build figures cite Help Net Security: confirmed fixed (1.9.3.1036, one high and five medium on that page).
- #33 Acronis one-high versus five-high: fixed in wording, but the 2026-12-17 section was rewritten to 1.9.3.1039 while its record summary still says 1.9.3.1036 (new F9).
- #35 Plesk build 1.8.13.666: confirmed against UPD-2612-2b75-effa (published December 17, 2026, four high fixes, no signs of exploitation).
- #36 as of 2026-12-15 on the 1.9.4 statements: confirmed fixed; the notice, published December 15 per the SEC-12778 page, still says a fixed build is being prepared.
- #37 record summary states the current fact: confirmed fixed.
- #38 'notice's description' scope: confirmed fixed, the description paragraph names only SEC-12765 and SEC-12778.

### F3 Citation does not support the claim

#1 · 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves · claim 8347e6c196 · "Datadog advises allowing only trusted clients to reach the database host on any port, since the listener can hand connections to XDB on other ports, and removing the XDB entry from `DISPATCHERS`"
  Datadog's conclusion reads 'Until patching is complete, allow only trusted clients to reach the database host on any port, because the listener can hand connections to XDB on other ports. If nothing uses XDB, remove its entry from the `DISPATCHERS` parameter.' The Defender takeaway drops the condition 'If nothing uses XDB' and so advises removing the XDB entry unconditionally (actions[0] keeps 'the unused XDB entry'). Restore it: 'and, where nothing uses XDB, removing its entry from `DISPATCHERS`'.
  class: modality

#3 · 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve · claim 72f1d88e56 · "the notice now gives 1.9.3.1039 (HF5), with five high and one medium fix"
  (low confidence) The HF5 notice was published 2026-12-15 (SEC-12778 page: 'UPD-2612-a721-d5bc published December 15, 2026') and revised in place; Acronis's Atom feed lists it 'updated 2026-12-17T12:00:00Z' while the page prints no revision date. 'now gives' names neither the revision nor the day read. Say 'the notice, as read on 2026-12-19, gives ...' (or name the 2026-12-17 revision per the feed).
  class: revision

### F9 Surface contradiction

#2 · 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve · "Acronis asks 1.9.3 users to update to 1.9.3.1039 as soon as possible (section 2026-12-17T04:44:39Z) versus the 2026-12-17T04:44:39Z record summary: 'asks 1.9.3 users to update to hotfix build 1.9.3.1036, which covers six vulnerabilities; Help Net Security notes it leaves open whether either exploited bug is the high-severity one'"
  This fire rewrote the 2026-12-17 section to the page's current figures (1.9.3.1039, five high and one medium) but left that update's own record summary, which cannot be edited, at 1.9.3.1036. The record and its section now disagree about what the 2026-12-17 update said. Acronis's Atom feed (https://security-advisory.acronis.com/feed) lists the HF5 notice updated 2026-12-17T12:00:00Z, after the 04:44:39Z section time, and Help Net Security's 2026-12-16 article gives 1.9.3.1036, one high and five medium. Keep the 2026-12-17 section at the state it published (1.9.3.1036, one high, five medium, attributed to Help Net Security and the notice as then read) and let the 2026-12-19 section carry the move to 1.9.3.1039, five high and one medium.
  class: version

### Verdict

NEEDS_FIXES (truth: 1, editorial: 1, advisory: 1)

Coverage: no missed angle found
Claims: 42 in scope, 42 with a verdict row (F3 2, ok 40)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-16/oracle-december-2026-critical-security-patch-update-27-cves
  claim_id: "8347e6c196"
  url_or_quote: "Datadog advises allowing only trusted clients to reach the database host on any port, since the listener can hand connections to XDB on other ports, and removing the XDB entry from `DISPATCHERS`"
  summary: "Datadog's conclusion reads 'Until patching is complete, allow only trusted clients to reach the database host on any port, because the listener can hand connections to XDB on other ports. If nothing uses XDB, remove its entry from the `DISPATCHERS` parameter.' The Defender takeaway drops the condition 'If nothing uses XDB' and so advises removing the XDB entry unconditionally (actions[0] keeps 'the unused XDB entry'). Restore it: 'and, where nothing uses XDB, removing its entry from `DISPATCHERS`'."
- code: F9
  category: surface-contradiction
  class: version
  entry: 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve
  url_or_quote: "Acronis asks 1.9.3 users to update to 1.9.3.1039 as soon as possible (section 2026-12-17T04:44:39Z) versus the 2026-12-17T04:44:39Z record summary: 'asks 1.9.3 users to update to hotfix build 1.9.3.1036, which covers six vulnerabilities; Help Net Security notes it leaves open whether either exploited bug is the high-severity one'"
  summary: "This fire rewrote the 2026-12-17 section to the page's current figures (1.9.3.1039, five high and one medium) but left that update's own record summary, which cannot be edited, at 1.9.3.1036. The record and its section now disagree about what the 2026-12-17 update said. Acronis's Atom feed (https://security-advisory.acronis.com/feed) lists the HF5 notice updated 2026-12-17T12:00:00Z, after the 04:44:39Z section time, and Help Net Security's 2026-12-16 article gives 1.9.3.1036, one high and five medium. Keep the 2026-12-17 section at the state it published (1.9.3.1036, one high, five medium, attributed to Help Net Security and the notice as then read) and let the 2026-12-19 section carry the move to 1.9.3.1039, five high and one medium."
- code: F3
  category: claim-not-supported
  class: revision
  claim_id: "72f1d88e56"
  entry: 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve
  url_or_quote: "the notice now gives 1.9.3.1039 (HF5), with five high and one medium fix"
  summary: "(low confidence) The HF5 notice was published 2026-12-15 (SEC-12778 page: 'UPD-2612-a721-d5bc published December 15, 2026') and revised in place; Acronis's Atom feed lists it 'updated 2026-12-17T12:00:00Z' while the page prints no revision date. 'now gives' names neither the revision nor the day read. Say 'the notice, as read on 2026-12-19, gives ...' (or name the 2026-12-17 revision per the feed)."
```

## Retro

Acronis advisory pages are client-rendered, so the scope's cached extract was a script shell and the readable text sat in jina snapshots; the pages: block could name the jina copy as body for these pages.
The Acronis Atom feed gave publication and revision days for every notice in one fetch; a pages: entry for it would have saved separate date hunts.

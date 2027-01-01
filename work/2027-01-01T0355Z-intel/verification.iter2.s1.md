**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-01T05:03:56Z · ended_at=2027-01-01T05:09:03Z · duration_seconds=307

## Verification report: 2027-01-01T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- #1 (F4 title) confirmed fixed: 'within a day of the public exploit' matches 21:03 to 11:17.
- #2 (F4 Triage) confirmed fixed: line removed, no unsupported text left.
- #3 (F3 modality) confirmed fixed: 'Versions of the code have tried to take ...'.
- #4 (F3 attribution) confirmed fixed: website Detection item cites iVerify and Report URI.
- #5 (F14 sourcing_note) confirmed fixed: negative clause cut.
- #7 (F8 detection) confirmed fixed: hashes and rule named, none copied into the entry.
- #9 (F9 versions) confirmed fixed: Exposure explains 27.3.1 floor against the 27.3 fix.
- #10 (F18 order) confirmed fixed: scan comes first; a narrower gap for already updated devices is raised as F8.
- #11 (F18 duplicate, declined) accepted: the ordering with the scan gives the action its own content.
- #14 and #15 (F11 run record) confirmed fixed: Single-source line lists d0wnp0ur and Cinc, Glomas borderline-drop line matches the findings.
- #22 (F3 revision date, declined) not accepted: re-raised, the dated wording with the year passes the gate.
- #23 (F8 removal, partial) confirmed: record summary states the removal; no change line is acceptable.
- #25 (F11 status date) confirmed fixed: 'As of 1 January no fix is out' in summary and analysis.

### F3 Citation does not support the claim

#1 · 2026-12-29/cve-2026-160357-hitachi-content-platform · claim 468f4d5299 · "its revised advisory no longer lists the additional gateway mitigation (record summary and section 2027-01-01T04:36:21Z)"
  The revision is undated, although the page prints '29-DEC-2026 - Removed MQE Indexer steps ... Removed Additional Mitigation steps', and the [2026-12-28] label predates it. The decline reason does not hold: 'revised on 29 December 2026' passes the gate's token match on this page (tested; only the year-less form fails). Fix, in both places: 'its advisory, revised on 29 December 2026, no longer lists ...'.
  class: revision

### F8 Needs more research

#2 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · "actions[0]: 'Run a forensic scan on any iPhone or iPad on iOS 27.0 to 27.2.1 that may have opened an affected page ... then end its active sessions.'"
  A device that was exposed from 28 December and has since updated falls outside both actions, so it gets no scan and no session reset. Report URI: 'an update prevents exploitation of this patched vulnerability but cannot establish whether a device was compromised before it was updated.' Fix: scope the action to devices that ran 27.0 to 27.2.1 when they may have opened a page, updated since or not, cited to that sentence.
  class: actions

#3 · 2026-12-29/cve-2026-160357-hitachi-content-platform · "actions[0]: 'before any cleanup, record paths, hashes, ownership and timestamps of unexpected JSP files ...'"
  The advisory's preservation step also says to keep the logs: 'record full file paths, hashes, ownership and timestamps, and keep copies of the relevant logs.' A responder following the action alone cleans up without securing the gateway logs. Fix: add 'and keep copies of the gateway logs'.
  class: actions

### F11 Editorial / less-is-more flags

#4 · 2026-12-29/cve-2026-160357-hitachi-content-platform · "the metadata query indexer steps are gone too"
  Edit narration about steps the current entry no longer describes; it changes nothing a responder does. Fix: cut the clause.
  class: revision

#5 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · "a test file was uploaded in 3 of 21 attempts on a virtual iOS 27.0.1 device"
  iVerify says 'the kit read one harmless system file and sent it to the attackers' server in 3 of 21 attempts'. 'Test file' reads as a planted file and hides that a system file left the sandbox. Fix: 'a harmless system file was uploaded'.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 2, advisory: 2)

Coverage: no missed angle found (whole-run checks are not run on a post-fix pass)
Claims: 36 in scope, 36 with a verdict row (F3 1, ok 35)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-29/cve-2026-160357-hitachi-content-platform
  claim_id: "468f4d5299"
  url_or_quote: "its revised advisory no longer lists the additional gateway mitigation (record summary and section 2027-01-01T04:36:21Z)"
  summary: "The revision is undated, although the page prints '29-DEC-2026 - Removed MQE Indexer steps ... Removed Additional Mitigation steps', and the [2026-12-28] label predates it. The decline reason does not hold: 'revised on 29 December 2026' passes the gate's token match on this page (tested; only the year-less form fails). Fix, in both places: 'its advisory, revised on 29 December 2026, no longer lists ...'."
- code: F8
  category: needs-more-research
  class: actions
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  url_or_quote: "actions[0]: 'Run a forensic scan on any iPhone or iPad on iOS 27.0 to 27.2.1 that may have opened an affected page ... then end its active sessions.'"
  summary: "A device that was exposed from 28 December and has since updated falls outside both actions, so it gets no scan and no session reset. Report URI: 'an update prevents exploitation of this patched vulnerability but cannot establish whether a device was compromised before it was updated.' Fix: scope the action to devices that ran 27.0 to 27.2.1 when they may have opened a page, updated since or not, cited to that sentence."
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-29/cve-2026-160357-hitachi-content-platform
  url_or_quote: "actions[0]: 'before any cleanup, record paths, hashes, ownership and timestamps of unexpected JSP files ...'"
  summary: "The advisory's preservation step also says to keep the logs: 'record full file paths, hashes, ownership and timestamps, and keep copies of the relevant logs.' A responder following the action alone cleans up without securing the gateway logs. Fix: add 'and keep copies of the gateway logs'."
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-12-29/cve-2026-160357-hitachi-content-platform
  url_or_quote: "the metadata query indexer steps are gone too"
  summary: "Edit narration about steps the current entry no longer describes; it changes nothing a responder does. Fix: cut the clause."
- code: F11
  category: editorial-advisory
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  url_or_quote: "a test file was uploaded in 3 of 21 attempts on a virtual iOS 27.0.1 device"
  summary: "iVerify says 'the kit read one harmless system file and sent it to the attackers' server in 3 of 21 attempts'. 'Test file' reads as a planted file and hides that a system file left the sandbox. Fix: 'a harmless system file was uploaded'."
```

## Retro

The scope passages and page list were enough; three short source pages read whole cost less than per-claim greps.
none

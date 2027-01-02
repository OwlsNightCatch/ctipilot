**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T05:54:20Z · ended_at=2027-01-02T05:57:51Z · duration_seconds=211

## Verification report: 2027-01-02T0355Z-intel (iter4.s2, role post-fix)

### Deltas

- #3 F3 Foxit summary: fixed, now 'delete every Foxit directory-sync client secret', matching 'delete all client secrets used for Foxit directory sync'.
- #4 F3 Foxit change line: fixed, 'possibly exposed' restores the hedge of 'If a credential may have been exposed, revoke it'.
- #5 F3 ProjectDiscovery Triage: fixed, the log condition is now limited to the Actions, as in the post-mortem's table and FAQ.
- #6 F3 ProjectDiscovery Detection: fixed, the bullet cites StepSecurity and the post-mortem, which gives 04:14 to 06:54.
- #7 F8 d0wnp0ur summary: applied, '(iPadOS 26: 26.7.4), older hardware to its latest release' follows iVerify; one low-confidence note on the condition Report URI adds (finding 1).

### F8 Needs more research

#1 · 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors · claim 34798355ba · "actions[1]: "iPads staying on iPadOS 26 to 26.7.4 or later"; summary: "(iPadOS 26: 26.7.4)""
  (low confidence) Dropped condition, decision = which iPads may stay on iPadOS 26. Report URI limits 26.7.4 to 'older iPads that cannot upgrade to version 27', and Apple's iPadOS 26.7.4 page (support.apple.com/en-us/150142) lists only iPad Pro 12.9 3rd gen, Pro 11 1st gen, Air 3rd gen, iPad 8th gen and mini 5th gen, so a 27-capable iPad held on 26 has no 26.7.4 to install and needs 27.3.1. The wording follows iVerify ('iPads that stay on iPadOS 26 need at least 26.7.4'). Fix if agreed: 'older iPads that cannot run 27 to 26.7.4 or later' (summary: '(older iPads: 26.7.4)').
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found in this shard's pages (whole-run checks 19 and 20 belong to shard s1)
Claims: 22 in scope, 22 with a verdict row (ok 22)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: scope
  entry: 2027-01-01/d0wnp0ur-exploit-kit-attacks-ios-27-safari-visitors
  claim_id: "34798355ba"
  url_or_quote: 'actions[1]: "iPads staying on iPadOS 26 to 26.7.4 or later"; summary: "(iPadOS 26: 26.7.4)"'
  summary: "(low confidence) Dropped condition, decision = which iPads may stay on iPadOS 26. Report URI limits 26.7.4 to 'older iPads that cannot upgrade to version 27', and Apple's iPadOS 26.7.4 page (support.apple.com/en-us/150142) lists only iPad Pro 12.9 3rd gen, Pro 11 1st gen, Air 3rd gen, iPad 8th gen and mini 5th gen, so a 27-capable iPad held on 26 has no 26.7.4 to install and needs 27.3.1. The wording follows iVerify ('iPads that stay on iPadOS 26 need at least 26.7.4'). Fix if agreed: 'older iPads that cannot run 27 to 26.7.4 or later' (summary: '(older iPads: 26.7.4)')."
```

## Retro

The Foxit 2 January extract stops at 4 KB of a longer press release; the counts and API-key guidance sit only in the 900 KB raw HTML.
One cheaper change: have the fetch cache keep the full article text past the 'Story Continues' break on Yahoo pages.

**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:48:46Z · ended_at=2026-12-29T05:52:58Z · duration_seconds=252

## Verification report: 2026-12-29T0355Z-intel (iter3.s3, role post-fix)

### Deltas

- #7 (Hitachi, JSP and generated files): confirmed fixed. actions[0] now puts the JSP files in the web root and names the Java and class files as generated from them, as the advisory does.
- #8 (Hitachi, first mitigation): confirmed fixed. The analysis now states disabling the metadata query API before the second mitigation.
- #15 (Unit 42, AnyDesk uninstall command): confirmed fixed. Body and Detection bullet match the page ('--remove', service kept running).
- #16 (Digger registry summaries): confirmed fixed. actor:cl-cri-1313 and malware:digger both name credential theft.
- #17 (Unit 42, T1059.001 and T1543.003): confirmed fixed. Both ids are in techniques[] and the page supports them.
- #18 (Unit 42, 'ran uploaded scripts as SYSTEM'): confirmed fixed.
- #30 (Cacti title condition): confirmed fixed. The title now carries 'and no file check'.
- #31 (Cacti takeaway reason to rotate): confirmed fixed. The SNMP community read without an account is on the cited advisory and the rotation on Field Effect.
- #34 (XWiki 16.10 wording and count): confirmed fixed. 'four flaws published in 2026' and '16.10.18 covers 12' match WZ-IT.
- #35 (XWiki as-of date): confirmed fixed. 'as of 17 December' matches the page's 'As of 17 December 2026'.

### F8 Needs more research

#1 · 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code · "Releases 17.10.11, 18.4.3 or 18.10.0 and later fix all 13 advisories of 15 to 17 December"
  (low confidence) 'and later' can be read to cover 18.5 and 18.6, which lack some of these fixes. The cited WZ-IT page (https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/) says: 'On the intermediate versions 18.5 to 18.9 all fixes are included from 18.7.0'. A team on 18.5 or 18.6 could skip the upgrade. Fix: add 'on 18.5 to 18.9, from 18.7.0'. The page's own summary sentence has the same wording, so this is a clarity gap, not a false copy.
  class: version

### F11 Editorial / less-is-more flags

#2 · 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting · "launches its payload, the Digger RAT, which manages miners and steals credentials"
  The body and page state cryptomining but techniques[] has no id for it. Unit 42 (https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/): 'a previously unknown mining-focused RAT we named Digger' and 'GPU mining for financial gain'. Fix: add T1496.001 (Compute Hijacking) to techniques.

### Verdict

CLEAN

Coverage: not assessed by this shard (whole-run checks belong to s1); no missed angle noted on these entries
Claims: 38 in scope, 38 with a verdict row (ok 38)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-29/cve-2026-160819-and-cve-2026-160938-xwiki-guest-code
  url_or_quote: "Releases 17.10.11, 18.4.3 or 18.10.0 and later fix all 13 advisories of 15 to 17 December"
  summary: "(low confidence) 'and later' can be read to cover 18.5 and 18.6, which lack some of these fixes. The cited WZ-IT page (https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/) says: 'On the intermediate versions 18.5 to 18.9 all fixes are included from 18.7.0'. A team on 18.5 or 18.6 could skip the upgrade. Fix: add 'on 18.5 to 18.9, from 18.7.0'. The page's own summary sentence has the same wording, so this is a clarity gap, not a false copy."
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/unit-42-rogue-screenconnect-and-anydesk-hunting
  url_or_quote: "launches its payload, the Digger RAT, which manages miners and steals credentials"
  summary: "The body and page state cryptomining but techniques[] has no id for it. Unit 42 (https://unit42.paloaltonetworks.com/rmm-abuse-threat-hunting/): 'a previously unknown mining-focused RAT we named Digger' and 'GPU mining for financial gain'. Fix: add T1496.001 (Compute Hijacking) to techniques."
```

## Retro

The Unit 42 and WZ-IT cached bodies exceed the console limit and had to be read from saved output.
fetch_source --grep on the XWiki advisories printed only extract matches, so the 9.3 score (raw page only) needed a separate visible-text pass.

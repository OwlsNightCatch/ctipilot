**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-24T05:10:46Z · ended_at=2026-12-24T05:14:19Z · duration_seconds=213

## Verification report: 2026-12-24T0355Z-intel (iter2.s7, role post-fix)

### Deltas

- 56: confirmed fixed (headline ends the plugin claim at ClickFix lures; skimmers "elsewhere appear linked").
- 57: confirmed fixed (summary says skimmers on separate shops "appear linked").
- 58: confirmed fixed (campaign:syncpress registry summary carries "appear linked").
- 59: confirmed fixed (title says "apparently with admin credentials").
- 60: confirmed fixed (body says new versions reached sites in scripted runs on 14 and 21 December).
- 67: applied, but the added "dating from late 2025" sits in a sentence cited only to Dark Reading, which does not carry it (new F3).
- 78: confirmed fixed (Huntress "several incidents"; ReversingLabs' two cases used different builds and servers).
- 79: confirmed fixed (4.8.10011.0 on Windows 11 26H2 in immediate_action and cves[].fixed; matches the MSRC table).
- 83: confirmed fixed ("need no further update step for this correction").
- 84: confirmed fixed ("as of 2026-12-11").

### F3 Citation does not support the claim

#1 · 2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials · claim ea2b2d9f84 · "In a phishing campaign dating from late 2025, site administrators are separately mailed ... the advisory cites a CVE that [Dark Reading says does not exist](https://www.darkreading.com/application-security/syncpress-campaign-wordpress-attackapalooza)."
  The sentence ends on a Dark Reading citation only, and Dark Reading gives no date for the admin phishing (no "late 2025" or "about a year" anywhere on the raw page; it opens "SyncPress first targets a WordPress admin by sending them a fake advisory"). The date is Netskope's: "The site admin phishing campaign dates from late 2025, about a year before the plugin campaign." The iteration 1 fix added the date into this sentence. Fix: put ([Netskope, 2026-12-22](https://threatlabs.netskope.com/blog/2026/12/syncpress-multi-crime-ops)) after "MetaStealer-like", before the semicolon.
  class: date

### F11 Editorial / less-is-more flags

#2 · 2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials · claim 393718682d · "on infrastructure it says seems to connect them"
  "connect them" has no second end: Netskope says shared infrastructure "seems connected to skimmers on separate e-commerce sites", that is to the WordPress compromise network. Suggest "on infrastructure it says appears to link them to the WordPress operation".

#3 · 2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials · claim 8ecd1c12c2 · "All observations come from Netskope Threat Labs, which saw the plugins on the sites it sampled; the news report relays it."
  The body attributes one observation to Dark Reading itself (the CVE does not exist: "No such CVE exists.", not stated by Netskope), so "relays it" and "All observations" are slightly off. Netskope also reports the plugins on about 1,000 sites, not only on sampled ones. Suggest "Netskope Threat Labs observed the campaign; the news report relays it and adds that the cited CVE does not exist."

#4 · 2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials · claim 8261462619 · "techniques: [T1078, T1204.004, T1218.007, T1053.005, T1564, T1566.001, T1204.002, T1056.003]"
  The body clearly describes a hidden VBS launcher and a Node.js implant, and lures served from compromised sites to visitors, but lists no T1059.005 (Visual Basic), T1059.007 (JavaScript) or T1189 (Drive-by Compromise). Netskope: "A hidden VBS launcher starts it". Add the ids.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 3)

Coverage: no missed angle found (whole-run coverage checks belong to shard s1)
Claims: 34 in scope, 34 with a verdict row (F3 1, ok 33)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials
  claim_id: "ea2b2d9f84"
  url_or_quote: 'In a phishing campaign dating from late 2025, site administrators are separately mailed ... the advisory cites a CVE that [Dark Reading says does not exist](https://www.darkreading.com/application-security/syncpress-campaign-wordpress-attackapalooza).'
  summary: 'The sentence ends on a Dark Reading citation only, and Dark Reading gives no date for the admin phishing (no "late 2025" or "about a year" anywhere on the raw page; it opens "SyncPress first targets a WordPress admin by sending them a fake advisory"). The date is Netskope''s: "The site admin phishing campaign dates from late 2025, about a year before the plugin campaign." The iteration 1 fix added the date into this sentence. Fix: put ([Netskope, 2026-12-22](https://threatlabs.netskope.com/blog/2026/12/syncpress-multi-crime-ops)) after "MetaStealer-like", before the semicolon.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials
  claim_id: "393718682d"
  url_or_quote: 'on infrastructure it says seems to connect them'
  summary: '"connect them" has no second end: Netskope says shared infrastructure "seems connected to skimmers on separate e-commerce sites", that is to the WordPress compromise network. Suggest "on infrastructure it says appears to link them to the WordPress operation".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials
  claim_id: "8ecd1c12c2"
  url_or_quote: 'All observations come from Netskope Threat Labs, which saw the plugins on the sites it sampled; the news report relays it.'
  summary: 'The body attributes one observation to Dark Reading itself (the CVE does not exist: "No such CVE exists.", not stated by Netskope), so "relays it" and "All observations" are slightly off. Netskope also reports the plugins on about 1,000 sites, not only on sampled ones. Suggest "Netskope Threat Labs observed the campaign; the news report relays it and adds that the cited CVE does not exist."'
- code: F11
  category: editorial-advisory
  entry: 2026-12-24/syncpress-wordpress-sites-compromised-with-admin-credentials
  claim_id: "8261462619"
  url_or_quote: 'techniques: [T1078, T1204.004, T1218.007, T1053.005, T1564, T1566.001, T1204.002, T1056.003]'
  summary: 'The body clearly describes a hidden VBS launcher and a Node.js implant, and lures served from compromised sites to visitors, but lists no T1059.005 (Visual Basic), T1059.007 (JavaScript) or T1189 (Drive-by Compromise). Netskope: "A hidden VBS launcher starts it". Add the ids.'
```

## Retro

Little cost: cached pages covered every claim. Raw-HTML greps of Dark Reading print whole script lines; counting phrases with grep -o was the cheap way to prove an absence.

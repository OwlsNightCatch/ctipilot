**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T05:48:00Z · ended_at=2026-12-26T05:52:08Z · duration_seconds=248

## Verification report: 2026-12-26T0355Z-intel (iter6.s7, role confirmation)

### F11 Editorial / less-is-more flags

#1 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · "Upgrade Ninja Forms File Uploads to 3.3.37 or later, the Contact Form 7 uploader to 1.4.2 or later and Podlove to 4.5.2 or later"
  The Ninja Forms and Contact Form 7 floors are raised past the campaign fix to later security releases, Podlove's is not: the cited WordPress.org changelog (https://wordpress.org/plugins/podlove-podcasting-plugin-for-wordpress/) lists later security fixes up to 4.5.11, including 4.5.3 'sign image cache URLs' (the attacked component) and 4.5.4 'PHP object injection (CVE-2026-16099)'. Say 'the current Podlove release (4.5.2 closes this flaw)' or raise the floor to the newest security release.

#2 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · "Outbound fetches by the web server (Podlove, Locate and Filter)"
  For Podlove this sign is the plugin's normal behaviour (its changelog speaks of 'image downloads and resizing'), and no baseline is given; the attack's distinguishing result, a .php file under cache/podlove, is already bullet 1. Drop 'Podlove, ' from this bullet; Locate and Filter and the spawned commands stay.

#3 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · "affected_products: ["Ninja Forms", "Drag and Drop Multiple File Upload for Contact Form 7", "Podlove Podcast Publisher", "LocateAndFilter"]"
  The flaws are in the File Uploads add-on, not Ninja Forms itself (SecurityWeek: 'A critical-severity vulnerability in the File Uploads addon for the Ninja Forms WordPress plugin'), and the product page resolved from 'Ninja Forms' would show core Ninja Forms as affected. Name 'Ninja Forms File Uploads' if the registry allows it, else leave as is.

#4 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · "techniques: [T1595.002, T1190, T1505.003, T1105]"
  The primary describes defence evasion with no id: 'Each run inserts a random comment after the opening PHP tag. The operator labels it a "marker comment to evade hash AV".' Add T1027 (active, Obfuscated Files or Information).

### Verdict

CLEAN

Coverage: no missed angle found (shard s1 owns the whole-run checks)
Claims: 39 in scope, 39 with a verdict row (ok 39)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins
  url_or_quote: "Upgrade Ninja Forms File Uploads to 3.3.37 or later, the Contact Form 7 uploader to 1.4.2 or later and Podlove to 4.5.2 or later"
  summary: "The Ninja Forms and Contact Form 7 floors are raised past the campaign fix to later security releases, Podlove's is not: the cited WordPress.org changelog (https://wordpress.org/plugins/podlove-podcasting-plugin-for-wordpress/) lists later security fixes up to 4.5.11, including 4.5.3 'sign image cache URLs' (the attacked component) and 4.5.4 'PHP object injection (CVE-2026-16099)'. Say 'the current Podlove release (4.5.2 closes this flaw)' or raise the floor to the newest security release."
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins
  url_or_quote: "Outbound fetches by the web server (Podlove, Locate and Filter)"
  summary: "For Podlove this sign is the plugin's normal behaviour (its changelog speaks of 'image downloads and resizing'), and no baseline is given; the attack's distinguishing result, a .php file under cache/podlove, is already bullet 1. Drop 'Podlove, ' from this bullet; Locate and Filter and the spawned commands stay."
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins
  url_or_quote: "affected_products: [\"Ninja Forms\", \"Drag and Drop Multiple File Upload for Contact Form 7\", \"Podlove Podcast Publisher\", \"LocateAndFilter\"]"
  summary: "The flaws are in the File Uploads add-on, not Ninja Forms itself (SecurityWeek: 'A critical-severity vulnerability in the File Uploads addon for the Ninja Forms WordPress plugin'), and the product page resolved from 'Ninja Forms' would show core Ninja Forms as affected. Name 'Ninja Forms File Uploads' if the registry allows it, else leave as is."
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins
  url_or_quote: "techniques: [T1595.002, T1190, T1505.003, T1105]"
  summary: "The primary describes defence evasion with no id: 'Each run inserts a random comment after the opening PHP tag. The operator labels it a \"marker comment to evade hash AV\".' Add T1027 (active, Obfuscated Files or Information)."
```

## Retro

The Censys post (28 KB) carries an IOC appendix and a repeated dropped-rows block, about a third of the page that no claim needed.
Grepping the raw WordPress.org pages returns inline SVG lines of thousands of characters; a raw-page cache with SVG stripped would make the next pass cheaper.
The two shard entries were small and the scope passages were usable as pointers; no other friction.

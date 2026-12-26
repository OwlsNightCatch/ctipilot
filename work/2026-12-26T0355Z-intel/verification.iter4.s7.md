**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T05:24:49Z · ended_at=2026-12-26T05:28:52Z · duration_seconds=243

## Verification report: 2026-12-26T0355Z-intel (iter4.s7, role confirmation)

### F8 Needs more research

#1 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · "PHP files (`.php`, or `.PHTML`, `.php7` or `.php.` where a site rejects `.php`) anywhere under `/wp-content/`"
  Detection omits `.phar`, which the cited Censys page shows ran attacker code: the Ninja Forms scan row for site 7 is 'EXEC | [site 7] | ... /wp-content/uploads/ninja-forms/tmp/<name>.phar', and the .htaccess override turns execution on for 'php|phtml|phar|php\\d*'. A sweep on the listed extensions misses it. Add `.phar` to the Detection bullet. Source: https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/
  class: scope

#2 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · "The Contact Form 7 uploader up to 1.3.9.7"
  Dropped condition on CVE-2026-5718: the cited EUVD record says the flaw 'occurs when custom blacklist types are configured' (CVSS AC:H). The Exposure line says every version up to 1.3.9.7 is exposed. Name the condition, for example 'up to 1.3.9.7 with custom blacklist types configured' (the 1.3.9.9 clause already covers other sites). Source: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-23459
  class: scope

### Verdict

NEEDS_FIXES (truth: 0, editorial: 2, advisory: 0)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 39 in scope, 39 with a verdict row (ok 39)

### Findings summary (machine-readable)

```yaml
- code: "F8"
  category: "needs-more-research"
  class: "scope"
  entry: "2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins"
  url_or_quote: "PHP files (`.php`, or `.PHTML`, `.php7` or `.php.` where a site rejects `.php`) anywhere under `/wp-content/`"
  summary: "Detection omits `.phar`, which the cited Censys page shows ran attacker code: the Ninja Forms scan row for site 7 is 'EXEC | [site 7] | ... /wp-content/uploads/ninja-forms/tmp/<name>.phar', and the .htaccess override turns execution on for 'php|phtml|phar|php\\d*'. A sweep on the listed extensions misses it. Add `.phar` to the Detection bullet. Source: https://censys.com/blog/operator-mass-exploits-wordpress-file-upload-plugins-university-firewall/"
- code: "F8"
  category: "needs-more-research"
  class: "scope"
  entry: "2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins"
  url_or_quote: "The Contact Form 7 uploader up to 1.3.9.7"
  summary: "Dropped condition on CVE-2026-5718: the cited EUVD record says the flaw 'occurs when custom blacklist types are configured' (CVSS AC:H). The Exposure line says every version up to 1.3.9.7 is exposed. Name the condition, for example 'up to 1.3.9.7 with custom blacklist types configured' (the 1.3.9.9 clause already covers other sites). Source: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-23459"
```

## Retro

The Censys page is long and its decisive detail (a .phar row) sits in a flattened table; reading the whole extract cost the most.
A scope row could point to table rows naming file extensions or conditions when a claim lists extensions or an affected range.

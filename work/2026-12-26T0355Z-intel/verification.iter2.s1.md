**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T05:09:22Z · ended_at=2026-12-26T05:13:18Z · duration_seconds=236

## Verification report: 2026-12-26T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- #1 confirmed fixed: action targets Contact Form 7 uploader 1.4.2+ and Podlove 4.5.2+; the changelog shows 1.3.9.9 RCE fix and 1.4.2 upload-check hardening
- #2 confirmed fixed: 3.3.37+ and both Patchstack pages cited; 3.3.35 and 3.3.37 and their dates match
- #3 partly fixed: /wp-content/ scope, operator date and Podlove fetch are in, but the first Detection bullet now limits the search to .PHTML/.php7/.php. names (new F3)
- #4 confirmed fixed: summary says LocateAndFilter has no fix, matching Patchstack
- #5 confirmed fixed: title and headline say WordPress plugins
- #6 confirmed fixed: run note label reads RCE Security advisory, matching the page's author credit (Julien Ahrens, RCE Security GmbH)
- #7 confirmed fixed: the text-field sentence is gone from the Forminator update section
- #8 partly fixed: 'targeted' is in, but the Elementor Pro and Forminator CVE ids are not in the body although the remediation log says added, and the new 'alone' wording is false (new F14)
- #31-#34 confirmed moot: the amendes.gouv.fr entry is not in entries/2026-12-26/ and the run note records the drop

### F3 Citation does not support the claim

#1 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · claim e6bfa0c87f · "Detection bullet 1: "PHP files anywhere under `/wp-content/`, including `/wp-content/cache/podlove/`, with `.PHTML`, `.php7` and `.php.` names.""
  The fix changed "including" to "with", so the hunt is now limited to the three fallback extensions. Censys: "The scripts retry uploads as .PHTML, .php7, and .php. when a site rejects .php." Its webshell records for sites 1, 3 and 4 are plain .php files (site 2 used .PHTML), so this search misses most of them. Write e.g. "PHP files (.php, and .PHTML, .php7 or .php. where .php is rejected) anywhere under /wp-content/, including /wp-content/cache/podlove/".
  class: scope

### F8 Needs more research

#3 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · "Detection bullet 4: "outbound fetches by the web server (Podlove)""
  The outbound sign is given to Podlove only, and the Locate and Filter process sign is missing. Censys: "The Locate and Filter scripts run id; uname -a and pwd; id -u on the site. They then download the webshell with wget or curl." A hunter needs this to catch that path (the only one with no fix). Replace the parenthesis with "(Podlove, Locate and Filter) and the web server spawning id, uname, wget or curl (Locate and Filter)".
  class: exploitation

### F14 Quantifier without source

#2 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · claim 0890a4ac72 · ""For Locate and Filter alone, Censys lists no CVE""
  The rewording made in this remediation is false. The Censys page also lists no CVE for File Manager ("**File Manager, no CVE.**"), and its table gives "None" for File Manager, WP Event Aggregator, Bricksforge and Product Input Fields for WooCommerce. Write "Censys lists no CVE for the Locate and Filter flaw" (the preceding sentence does not even list that plugin).
  class: scope

### Verdict

NEEDS_FIXES (truth: 2, editorial: 1, advisory: 0)

Coverage: not run in a post-fix pass
Claims: 40 in scope, 40 with a verdict row (F14 1, F3 1, ok 38)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins
  claim_id: "e6bfa0c87f"
  url_or_quote: 'Detection bullet 1: "PHP files anywhere under `/wp-content/`, including `/wp-content/cache/podlove/`, with `.PHTML`, `.php7` and `.php.` names."'
  summary: 'The fix changed "including" to "with", so the hunt is now limited to the three fallback extensions. Censys: "The scripts retry uploads as .PHTML, .php7, and .php. when a site rejects .php." Its webshell records for sites 1, 3 and 4 are plain .php files (site 2 used .PHTML), so this search misses most of them. Write e.g. "PHP files (.php, and .PHTML, .php7 or .php. where .php is rejected) anywhere under /wp-content/, including /wp-content/cache/podlove/".'
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins
  claim_id: "0890a4ac72"
  url_or_quote: '"For Locate and Filter alone, Censys lists no CVE"'
  summary: 'The rewording made in this remediation is false. The Censys page also lists no CVE for File Manager ("**File Manager, no CVE.**"), and its table gives "None" for File Manager, WP Event Aggregator, Bricksforge and Product Input Fields for WooCommerce. Write "Censys lists no CVE for the Locate and Filter flaw" (the preceding sentence does not even list that plugin).'
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins
  url_or_quote: 'Detection bullet 4: "outbound fetches by the web server (Podlove)"'
  summary: 'The outbound sign is given to Podlove only, and the Locate and Filter process sign is missing. Censys: "The Locate and Filter scripts run id; uname -a and pwd; id -u on the site. They then download the webshell with wget or curl." A hunter needs this to catch that path (the only one with no fix). Replace the parenthesis with "(Podlove, Locate and Filter) and the web server spawning id, uname, wget or curl (Locate and Filter)".'
```

## Retro

The Censys grep alternation matched its whole IOC appendix and overflowed the console; reading the body by line range was cheaper.
none further

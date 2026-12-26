**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T04:49:35Z · ended_at=2026-12-26T04:57:33Z · duration_seconds=478

## Verification report: 2026-12-26T0355Z-intel (iter1.s1, role first)

### F4 Unsupported / hallucinated facts

#5 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · claim 60d82d878a · "headline: 'Scripted attacks on WordPress upload plugins, one unpatched'"
  The unpatched one is LocateAndFilter, a map plugin, not an upload plugin: WordPress.org says 'Create Maps exactly the way you want', Censys says the attack 'stores PHP code in a map preview setting', and EUVD describes a cache-file include. A reader auditing upload plugins would not look at it. Write 'WordPress plugins' in the headline.
  class: scope

#6 · runs/2026-12-26/2026-12-26T0355Z-intel.md · "'([RedTeam advisory](https://www.rcesecurity.com/advisories/cve-2026-110355/))'"
  The linked advisory is by Julien Ahrens of RCE Security GmbH ('discovered and researched by Julien Ahrens from RCE Security GmbH'), not RedTeam: the page names no RedTeam anywhere (RedTeam Pentesting is the discoverer of the Docusnap item). Label it 'RCE Security advisory'.
  class: attribution

### F8 Needs more research

#1 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · "actions[0]: 'Upgrade ... the Contact Form 7 uploader to 1.3.9.8 or later and Podlove to 4.5.2'"
  The fix target leaves an unauthenticated RCE open. The entry's own cited changelog (https://wordpress.org/plugins/drag-and-drop-multiple-file-upload-contact-form-7/) lists under 1.3.9.9 'Security – Fixed unauthenticated remote code execution via filename' (CVE record lookup: CVE-2026-18781, before 1.3.9.9), and 1.4.1 and 1.4.2 add further upload-check security fixes. Change the action (and the Exposure line's 'fixed in 1.3.9.8') so the target is 1.4.2 or later, keeping 1.3.9.8 only as the fix for CVE-2026-5718; say 'Podlove 4.5.2 or later' (its changelog is at 4.5.11).
  class: actions

#2 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · "actions[0]: 'Upgrade Ninja Forms File Uploads to 3.3.27'"
  3.3.27 fixes CVE-2026-0740 only. Patchstack pages read this pass (not cited by the entry) list later unauthenticated flaws: arbitrary file upload <= 3.3.34, CVE-2026-92820, fixed 3.3.35 (https://patchstack.com/database/wordpress/plugin/ninja-forms-uploads/vulnerability/wordpress-ninja-forms-file-uploads-plugin-3-3-34-unauthenticated-arbitrary-file-upload-vulnerability), and arbitrary file deletion <= 3.3.36, CVE-2026-126537, fixed 3.3.37 (https://patchstack.com/database/wordpress/plugin/ninja-forms-uploads/vulnerability/wordpress-ninja-forms-file-uploads-plugin-3-3-36-unauthenticated-arbitrary-file-deletion-vulnerability; read via WebFetch). Make the action target 3.3.37 or later and cite that page.
  class: version

#3 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · "headline 'check upload folders for webshells'; Detection 'search from 12 December' ... 'PHP files in upload folders' ... 'Web logs for unauthenticated upload requests'"
  A hunter following this misses the Podlove webshell. Censys's file table puts it outside upload folders, under /wp-content/cache/podlove/<2 hex>/<30 hex>/, and Ninja Forms drops also land directly in /wp-content/. The Podlove attack is not an upload request: 'One request makes the site download an image from the operator's server', so the sign there is an outbound fetch by the web server. Also '12 December' is only this operator's window: the cited SecurityWeek page reported thousands of Ninja Forms exploitation attempts in April. Replace 'upload folders' with 'anywhere under /wp-content/, including /wp-content/cache/podlove/' (headline, summary, first bullet) and scope the date to this operator.

#4 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · "summary: 'Patch the plugins and check upload folders.'"
  Dropped condition: LocateAndFilter has no patch (the body cites Patchstack 'No official patch available'), so patching is not enough for one of the plugins. Say 'patch, and remove LocateAndFilter, which has no fix'.
  class: fix

### F9 Surface contradiction

#7 · 2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce · "update section: 'forged field settings that turn a text field into an upload field accepting PHP'"
  This contradicts the entry's main analysis, silently. Wordfence (https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864) says the forged record is carried by a Select field on a form that also has a File Upload field, and NCSC-CH states that precondition; only Censys says 'text field'. A reader may think any form with a text field is exposed, against the form-level triage above. Cut the sentence (the mechanism is already described) or state that Censys's wording differs from Wordfence's.

### F11 Editorial / less-is-more flags

#8 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · "'The plugins used include ... Elementor Pro, Forminator and Locate and Filter, for which Censys lists no CVE'"
  'for which Censys lists no CVE' can be read as covering Elementor Pro and Forminator too, while Censys lists CVE-2026-32475 and CVE-2026-15748 for them. Give those two ids in parentheses, and write 'targeted' for 'used'.

### Verdict

NEEDS_FIXES (truth: 2, editorial: 5, advisory: 1)

Coverage: no missed angle found
Claims: 38 in scope, 38 with a verdict row (F4 1, ok 37)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins
  url_or_quote: 'actions[0]: ''Upgrade ... the Contact Form 7 uploader to 1.3.9.8 or later and Podlove to 4.5.2'''
  summary: 'The fix target leaves an unauthenticated RCE open. The entry''s own cited changelog (https://wordpress.org/plugins/drag-and-drop-multiple-file-upload-contact-form-7/) lists under 1.3.9.9 ''Security – Fixed unauthenticated remote code execution via filename'' (CVE record lookup: CVE-2026-18781, before 1.3.9.9), and 1.4.1 and 1.4.2 add further upload-check security fixes. Change the action (and the Exposure line''s ''fixed in 1.3.9.8'') so the target is 1.4.2 or later, keeping 1.3.9.8 only as the fix for CVE-2026-5718; say ''Podlove 4.5.2 or later'' (its changelog is at 4.5.11).'
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins
  url_or_quote: 'actions[0]: ''Upgrade Ninja Forms File Uploads to 3.3.27'''
  summary: '3.3.27 fixes CVE-2026-0740 only. Patchstack pages read this pass (not cited by the entry) list later unauthenticated flaws: arbitrary file upload <= 3.3.34, CVE-2026-92820, fixed 3.3.35 (https://patchstack.com/database/wordpress/plugin/ninja-forms-uploads/vulnerability/wordpress-ninja-forms-file-uploads-plugin-3-3-34-unauthenticated-arbitrary-file-upload-vulnerability), and arbitrary file deletion <= 3.3.36, CVE-2026-126537, fixed 3.3.37 (https://patchstack.com/database/wordpress/plugin/ninja-forms-uploads/vulnerability/wordpress-ninja-forms-file-uploads-plugin-3-3-36-unauthenticated-arbitrary-file-deletion-vulnerability; read via WebFetch). Make the action target 3.3.37 or later and cite that page.'
- code: F8
  category: needs-more-research
  entry: 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins
  url_or_quote: headline 'check upload folders for webshells'; Detection 'search from 12 December' ... 'PHP files in upload folders' ... 'Web logs for unauthenticated upload requests'
  summary: 'A hunter following this misses the Podlove webshell. Censys''s file table puts it outside upload folders, under /wp-content/cache/podlove/<2 hex>/<30 hex>/, and Ninja Forms drops also land directly in /wp-content/. The Podlove attack is not an upload request: ''One request makes the site download an image from the operator''s server'', so the sign there is an outbound fetch by the web server. Also ''12 December'' is only this operator''s window: the cited SecurityWeek page reported thousands of Ninja Forms exploitation attempts in April. Replace ''upload folders'' with ''anywhere under /wp-content/, including /wp-content/cache/podlove/'' (headline, summary, first bullet) and scope the date to this operator.'
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins
  url_or_quote: 'summary: ''Patch the plugins and check upload folders.'''
  summary: 'Dropped condition: LocateAndFilter has no patch (the body cites Patchstack ''No official patch available''), so patching is not enough for one of the plugins. Say ''patch, and remove LocateAndFilter, which has no fix''.'
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins
  claim_id: 60d82d878a
  url_or_quote: 'headline: ''Scripted attacks on WordPress upload plugins, one unpatched'''
  summary: 'The unpatched one is LocateAndFilter, a map plugin, not an upload plugin: WordPress.org says ''Create Maps exactly the way you want'', Censys says the attack ''stores PHP code in a map preview setting'', and EUVD describes a cache-file include. A reader auditing upload plugins would not look at it. Write ''WordPress plugins'' in the headline.'
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: runs/2026-12-26/2026-12-26T0355Z-intel.md
  url_or_quote: '''([RedTeam advisory](https://www.rcesecurity.com/advisories/cve-2026-110355/))'''
  summary: 'The linked advisory is by Julien Ahrens of RCE Security GmbH (''discovered and researched by Julien Ahrens from RCE Security GmbH''), not RedTeam: the page names no RedTeam anywhere (RedTeam Pentesting is the discoverer of the Docusnap item). Label it ''RCE Security advisory''.'
- code: F9
  category: surface-contradiction
  entry: 2026-08-19/cve-2026-15748-forminator-forms-unauth-file-upload-rce
  url_or_quote: 'update section: ''forged field settings that turn a text field into an upload field accepting PHP'''
  summary: This contradicts the entry's main analysis, silently. Wordfence (https://malware.news/t/600-000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-forminator-forms-wordpress-plugin/124864) says the forged record is carried by a Select field on a form that also has a File Upload field, and NCSC-CH states that precondition; only Censys says 'text field'. A reader may think any form with a text field is exposed, against the form-level triage above. Cut the sentence (the mechanism is already described) or state that Censys's wording differs from Wordfence's.
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins
  url_or_quote: '''The plugins used include ... Elementor Pro, Forminator and Locate and Filter, for which Censys lists no CVE'''
  summary: '''for which Censys lists no CVE'' can be read as covering Elementor Pro and Forminator too, while Censys lists CVE-2026-32475 and CVE-2026-15748 for them. Give those two ids in parentheses, and write ''targeted'' for ''used''.'
```

## Retro

The scope's passages for the plugin changelogs showed only the cited fix version; the later security releases on the same page (CF7 1.3.9.9 to 1.4.2) were visible only by listing the changelog headings.
A scope row could print the newest changelog version of a cited plugin page beside the claimed fix version.

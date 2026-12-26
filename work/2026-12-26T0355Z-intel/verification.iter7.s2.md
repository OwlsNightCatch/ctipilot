**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T06:05:50Z · ended_at=2026-12-26T06:09:12Z · duration_seconds=202

## Verification report: 2026-12-26T0355Z-intel (iter7.s2, role post-fix)

### Deltas

- 3 (SEPPmail record summary): confirmed fixed, it now says 15.1.2.2 closes the flaw unlike 15.1.2.1, and the second (certificate) fix sits in the 15.1.2.2 section of the release notes.
- 5 (SEPPmail actions[2]): confirmed fixed, 're-enable GINA after the hotfix' matches the status page.
- 6 (SEPPmail takeaway): confirmed cut, no Defender takeaway remains and no fact a responder needs went with it.
- 11 (Adminer Detection): confirmed fixed, 'PHP or web-server process'.
- 13 (MongoDB reset-token fix): confirmed, release notes carry the line under 8.0.27 only, not under 8.0.25 or 7.0.23; Exposure, cves[] and actions[0] agree.
- 15 (Docusnap duplicate task): confirmed fixed, the Exposure line states the setting and the action carries the check.
- 16 (Podlove floor): confirmed, 4.5.11 is the newest release and has a Security section.
- 17 (Podlove outbound fetch): confirmed dropped.
- 18 (affected product): confirmed, Ninja Forms File Uploads, registry record present.
- 19 (T1027): confirmed added, the Censys marker-comment passage supports it.

### F11 Editorial / less-is-more flags

#1 · 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins · "Outbound fetches by the web server (Locate and Filter), and the web server spawning `id`, `uname`, `wget` or `curl` (Locate and Filter)."
  Under PHP-FPM these commands are children of php-fpm, not of the web server, so a parent-process rule on nginx or Apache misses them. Censys names no parent ('The Locate and Filter scripts run id; uname -a and pwd; id -u on the site. They then download the webshell with wget or curl.'), and the Adminer entry of this fire already says 'PHP or web-server process'. The first half also gives no baseline for a WordPress server's normal outbound requests. Suggested wording: '`id`, `uname`, `wget` or `curl` started by the PHP or web-server process (Locate and Filter).'

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 30 in scope, 30 with a verdict row (ok 30)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/one-operator-mass-exploits-wordpress-file-upload-plugins
  url_or_quote: "Outbound fetches by the web server (Locate and Filter), and the web server spawning `id`, `uname`, `wget` or `curl` (Locate and Filter)."
  summary: "Under PHP-FPM these commands are children of php-fpm, not of the web server, so a parent-process rule on nginx or Apache misses them. Censys names no parent ('The Locate and Filter scripts run id; uname -a and pwd; id -u on the site. They then download the webshell with wget or curl.'), and the Adminer entry of this fire already says 'PHP or web-server process'. The first half also gives no baseline for a WordPress server's normal outbound requests. Suggested wording: '`id`, `uname`, `wget` or `curl` started by the PHP or web-server process (Locate and Filter).'"
```

## Retro

The release-notes claim's pre-located passage pointed at the 8.0.25 improvements, not the 8.0.27 line that decides it; a grep of the raw page also overflowed the console (1.2 MB).
For 'listed under version X' claims, printing each hit with its nearest version heading in the scope passage would settle them in one read.

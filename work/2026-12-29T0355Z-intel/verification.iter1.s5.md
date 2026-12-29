**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:09:05Z · ended_at=2026-12-29T05:14:25Z · duration_seconds=320

## Verification report: 2026-12-29T0355Z-intel (iter1.s5, role first)

### F3 Citation does not support the claim

#1 · 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · claim 8439ddb3d8 · "its 29 December bulletin lists seven CVEs for that attacked chain, not including this one"
  The bulletin does not tie the seven CVEs to the attacks. https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/ says the release addresses issues "identified through analysis of a small number of public facing PaperCut server attacks, vulnerabilities found through Anthropic Threats team's assistance and Attack Delta's analysis. Attacks chained up to 4 vulnerabilities", and the 24 December notice announces "additional CVEs that have been identified during the internal security uplift". This fire's sibling entry 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing says PaperCut "has not established that every listed flaw was used". Fix: "its 29 December bulletin lists seven CVEs, none of them this one, and says the attacks chained up to four vulnerabilities". Keep the section and record summary ("for the attacked chain, publishing seven CVEs") from reading the same way.
  class: count

#2 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · claim 551a3c9c59 · "request URIs with backslashes, encoded null bytes, encoded dot-dot segments or an encoded leading slash, which the interim nginx rules reject"
  The rules on https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b reject more than this. The third, "^/*[^/?]*(%2f|%252f)", matches an encoded slash anywhere in the first path segment (/SOGo%2fso matches), not only a leading one. The second also matches a plain "/../", not only encoded dot-dot (both checked with a regex test). A hunter built on this line misses those requests. Fix: "before any ?, a backslash (raw or encoded) or encoded null byte; a dot-dot segment, plain or encoded; or an encoded slash in the first path segment".
  class: scope

### F8 Needs more research

#5 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · claim 4f34364520 · "Dovecot logs: master-user logins from anything other than SOGo."
  The detection baseline omits a legitimate source the cited page names: "The same update accepts the generated master credential only from localhost and the SOGo container" (The Hacker News), and a hand-set password "keeps its old, wider reach". As written, localhost and administrators' own master logins read as hits. actions[2] ("not made by SOGo") has the same gap. Fix: "master-user logins from anywhere other than the SOGo container or localhost, excluding your own use of a hand-set master password".
  class: scope

#6 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · claim 9d98d6feeb · "**Exposure:** mailcow before 2026-12b with SOGo enabled, including 2026-12 and 2026-12a."
  Who is exposed leaves out SOGo outside mailcow, which a team running standalone SOGo would read as "not us". The entry's own cited page says the SOPE patches are in no SOGo release and "That leaves SOGo servers outside mailcow with no fixed release from the maintainer" (The Hacker News). Fix: add "and SOGo outside mailcow, for which the maintainer has no fixed release" to the Exposure line, replacing the same clause in the first paragraph so it is not said twice.
  class: scope

#7 · 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through · claim 88fba68975 · "Upgrade every SOGo server to 5.12.14 (5.12.13 at minimum)"
  The entry sends SOGo operators to 5.12.14 without saying that this release does not fix the separate file-read flaw mailcow reports exploited the same day. The mailcow release says "there is still no SOGo release with it"; The Hacker News says the release list "still ends at 5.12.14" (sogo.nu/news.html, read fresh, agrees). A standalone SOGo team would think it is done. Fix: replace "The later release 5.12.14 fixes further flaws, some critical" with a cited clause that 5.12.14 does not carry the fix for that file read, and link the two entries in references[].
  class: fix

#8 · 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through · claim a43d1e4d29 · "SOGo database logs for unexpected statements on session records, and sessions without a matching login, are the places to look."
  "Unexpected statements" gives no sign a hunter can run. The cited advisory supplies one: the SQL arrives through the unescaped session key from the cookie ("inject SQL through an unescaped session key"). Fix: "database query logs, where enabled, for session-record lookups whose session-key value contains quotes or SQL syntax".
  class: scope

#9 · 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · claim c07e64ad89 · "keep internet access blocked until then, and run PaperCut's compromise checks even after upgrading"
  A reconnection condition is lost: "until then" reopens internet access once the update is installed. The cited bulletin says "Before you reconnect a server to the internet, make sure you've upgraded, confirmed the version and checked for indicators of compromise." Fix: "keep internet access blocked until the server is upgraded, its version confirmed and PaperCut's compromise checks done".
  class: modality

### F11 Editorial / less-is-more flags

#10 · 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · claim 13f316669d · "Upgrade, apply PaperCut's two Release Station settings, and move to 26.0.8 or 25.0.15, released 29 December, against separately reported attacks."
  "Upgrade ... and move to 26.0.8 or 25.0.15" states the same instruction twice and reads as two upgrades. Fix: "Move to 26.0.8 or 25.0.15, released 29 December against separately reported attacks, and apply PaperCut's two Release Station settings."

#11 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · claim 8a1f5d4081 · "**Defender takeaway:** updating does not change a password you set yourself. Where DOVECOT_MASTER_PASS was set by hand, change it after the update"
  The takeaway repeats the last clause of actions[0]. Cut it, or keep it and move the password step (with its docker compose up -d) out of the action so it is said once.

### F18 Action-item discipline

#3 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · claim b6cd472629 · "set SKIP_SOGO=y (turns off webmail, CalDAV, CardDAV and ActiveSync) or add the project's nginx rules, then restart."
  The action drops the command that applies SKIP_SOGO. The release says "Set SKIP_SOGO=y in mailcow.conf and run docker compose up -d", and The Hacker News keeps up -d for this option and docker compose restart for the nginx rules. Docker documents that a changed environment variable is not picked up by docker compose restart (https://docs.docker.com/reference/cli/docker/compose/restart/), so "then restart" can leave SOGo running and the server exposed. Fix: "set SKIP_SOGO=y and run docker compose up -d, or add the project's nginx rules and run docker compose restart". The immediate_action "set SKIP_SOGO=y until you can" points to the same step.
  class: actions

#4 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · claim fcb2b7f89e · "and change DOVECOT_MASTER_PASS if you set it by hand."
  The apply step is missing, here and in the Defender takeaway. https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html: "change it after updating and apply the change with docker compose up -d". A reader who only edits mailcow.conf has not yet replaced a master password that may already be stolen and that opens every mailbox. Fix: "change DOVECOT_MASTER_PASS if you set it by hand, then run docker compose up -d".
  class: actions

### Verdict

NEEDS_FIXES (truth: 2, editorial: 7, advisory: 2)

Coverage: no missed angle found (the whole-run checks 19 and 20 belong to shard s1)
Claims: 42 in scope, 42 with a verdict row (F18 2, F3 2, ok 38)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: count
  entry: 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication
  claim_id: "8439ddb3d8"
  url_or_quote: "its 29 December bulletin lists seven CVEs for that attacked chain, not including this one"
  summary: 'The bulletin does not tie the seven CVEs to the attacks. https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/ says the release addresses issues "identified through analysis of a small number of public facing PaperCut server attacks, vulnerabilities found through Anthropic Threats team''s assistance and Attack Delta''s analysis. Attacks chained up to 4 vulnerabilities", and the 24 December notice announces "additional CVEs that have been identified during the internal security uplift". This fire''s sibling entry 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing says PaperCut "has not established that every listed flaw was used". Fix: "its 29 December bulletin lists seven CVEs, none of them this one, and says the attacks chained up to four vulnerabilities". Keep the section and record summary ("for the attacked chain, publishing seven CVEs") from reading the same way.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  claim_id: "551a3c9c59"
  url_or_quote: "request URIs with backslashes, encoded null bytes, encoded dot-dot segments or an encoded leading slash, which the interim nginx rules reject"
  summary: 'The rules on https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b reject more than this. The third, "^/*[^/?]*(%2f|%252f)", matches an encoded slash anywhere in the first path segment (/SOGo%2fso matches), not only a leading one. The second also matches a plain "/../", not only encoded dot-dot (both checked with a regex test). A hunter built on this line misses those requests. Fix: "before any ?, a backslash (raw or encoded) or encoded null byte; a dot-dot segment, plain or encoded; or an encoded slash in the first path segment".'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  claim_id: "b6cd472629"
  url_or_quote: "set SKIP_SOGO=y (turns off webmail, CalDAV, CardDAV and ActiveSync) or add the project's nginx rules, then restart."
  summary: 'The action drops the command that applies SKIP_SOGO. The release says "Set SKIP_SOGO=y in mailcow.conf and run docker compose up -d", and The Hacker News keeps up -d for this option and docker compose restart for the nginx rules. Docker documents that a changed environment variable is not picked up by docker compose restart (https://docs.docker.com/reference/cli/docker/compose/restart/), so "then restart" can leave SOGo running and the server exposed. Fix: "set SKIP_SOGO=y and run docker compose up -d, or add the project''s nginx rules and run docker compose restart". The immediate_action "set SKIP_SOGO=y until you can" points to the same step.'
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  claim_id: "fcb2b7f89e"
  url_or_quote: "and change DOVECOT_MASTER_PASS if you set it by hand."
  summary: 'The apply step is missing, here and in the Defender takeaway. https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html: "change it after updating and apply the change with docker compose up -d". A reader who only edits mailcow.conf has not yet replaced a master password that may already be stolen and that opens every mailbox. Fix: "change DOVECOT_MASTER_PASS if you set it by hand, then run docker compose up -d".'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  claim_id: "4f34364520"
  url_or_quote: "Dovecot logs: master-user logins from anything other than SOGo."
  summary: 'The detection baseline omits a legitimate source the cited page names: "The same update accepts the generated master credential only from localhost and the SOGo container" (The Hacker News), and a hand-set password "keeps its old, wider reach". As written, localhost and administrators'' own master logins read as hits. actions[2] ("not made by SOGo") has the same gap. Fix: "master-user logins from anywhere other than the SOGo container or localhost, excluding your own use of a hand-set master password".'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  claim_id: "9d98d6feeb"
  url_or_quote: "**Exposure:** mailcow before 2026-12b with SOGo enabled, including 2026-12 and 2026-12a."
  summary: 'Who is exposed leaves out SOGo outside mailcow, which a team running standalone SOGo would read as "not us". The entry''s own cited page says the SOPE patches are in no SOGo release and "That leaves SOGo servers outside mailcow with no fixed release from the maintainer" (The Hacker News). Fix: add "and SOGo outside mailcow, for which the maintainer has no fixed release" to the Exposure line, replacing the same clause in the first paragraph so it is not said twice.'
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through
  claim_id: "88fba68975"
  url_or_quote: "Upgrade every SOGo server to 5.12.14 (5.12.13 at minimum)"
  summary: 'The entry sends SOGo operators to 5.12.14 without saying that this release does not fix the separate file-read flaw mailcow reports exploited the same day. The mailcow release says "there is still no SOGo release with it"; The Hacker News says the release list "still ends at 5.12.14" (sogo.nu/news.html, read fresh, agrees). A standalone SOGo team would think it is done. Fix: replace "The later release 5.12.14 fixes further flaws, some critical" with a cited clause that 5.12.14 does not carry the fix for that file read, and link the two entries in references[].'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-29/cve-2026-160954-sogo-unauthenticated-sql-injection-through
  claim_id: "a43d1e4d29"
  url_or_quote: "SOGo database logs for unexpected statements on session records, and sessions without a matching login, are the places to look."
  summary: '"Unexpected statements" gives no sign a hunter can run. The cited advisory supplies one: the SQL arrives through the unescaped session key from the cookie ("inject SQL through an unescaped session key"). Fix: "database query logs, where enabled, for session-record lookups whose session-key value contains quotes or SQL syntax".'
- code: F8
  category: needs-more-research
  class: modality
  entry: 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication
  claim_id: "c07e64ad89"
  url_or_quote: "keep internet access blocked until then, and run PaperCut's compromise checks even after upgrading"
  summary: 'A reconnection condition is lost: "until then" reopens internet access once the update is installed. The cited bulletin says "Before you reconnect a server to the internet, make sure you''ve upgraded, confirmed the version and checked for indicators of compromise." Fix: "keep internet access blocked until the server is upgraded, its version confirmed and PaperCut''s compromise checks done".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication
  claim_id: "13f316669d"
  url_or_quote: "Upgrade, apply PaperCut's two Release Station settings, and move to 26.0.8 or 25.0.15, released 29 December, against separately reported attacks."
  summary: '"Upgrade ... and move to 26.0.8 or 25.0.15" states the same instruction twice and reads as two upgrades. Fix: "Move to 26.0.8 or 25.0.15, released 29 December against separately reported attacks, and apply PaperCut''s two Release Station settings."'
- code: F11
  category: editorial-advisory
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  claim_id: "8a1f5d4081"
  url_or_quote: "**Defender takeaway:** updating does not change a password you set yourself. Where DOVECOT_MASTER_PASS was set by hand, change it after the update"
  summary: 'The takeaway repeats the last clause of actions[0]. Cut it, or keep it and move the password step (with its docker compose up -d) out of the action so it is said once.'
```

## Retro

Fresh PaperCut extracts cut off before the update logs and compromise sections, so each needed a second read from the cached body; scope passages on those living pages could quote the update log row.

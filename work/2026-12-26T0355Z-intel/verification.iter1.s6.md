**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T04:49:35Z · ended_at=2026-12-26T04:54:20Z · duration_seconds=285

## Verification report: 2026-12-26T0355Z-intel (iter1.s6, role first)

### F3 Citation does not support the claim

#1 · 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be · claim 5fb556abbd · "event_date: "2026-12-25""
  25 December is when the notice was posted. The primary dates the event itself: 'On December 21, 2026, we detected unauthorized access' and 'unauthorized access between December 18 and December 22, 2026'. Set event_date to the incident date (2026-12-21, or 2026-12-18 for the start of the window).
  class: date

### F8 Needs more research

#4 · 2026-12-26/adminer-unauthenticated-remote-code-execution-through · "The attack needs the pdo_pgsql driver (headline: 'on PDO PostgreSQL installs'; summary: 'Adminer through 6.3.3 with PDO PostgreSQL')"
  Who is exposed is unclear: a team using Adminer only for MySQL will read these as not applying. The Hacker News says 'An organization that uses Adminer only for MySQL can still have the PostgreSQL driver installed. Whether the driver is present depends on the PHP runtime, not on which database the team uses' and 'Both official 6.x Docker builds install that driver'. Say in the Exposure line (cited to The Hacker News) that the driver being installed is enough, whichever database Adminer is used for.
  class: scope

#5 · 2026-12-26/adminer-unauthenticated-remote-code-execution-through · "search back before patching, and check the host for processes started by the web server."
  The compromise check misses the persistence the sources name. Advisory: 'In the Docker image that user owns the web root, so the attacker can change Adminer itself and collect the database logins of everyone who uses it'. The Hacker News: 'Patching does not undo earlier tampering, so compare the deployed files with known-good copies and change database logins' (the latter for possibly tampered installations). A tampered adminer.php keeps harvesting logins and starts no process. Replace the process clause, or add to it: compare the Adminer files with known-good copies and, if changed, rotate the database logins entered through it.

#6 · 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync · "A successful attack writes a PHP file to `/wp-content/uploads/elementor/forms/`; also check logs for requests to `/wp-admin/admin-ajax.php` and look for backdoors where either shows compromise"
  The log check cannot be run: every WordPress site logs requests to admin-ajax.php and the sentence gives no sign to look for. It also never says to check the folder, so 'also' and 'either' have nothing to refer to. SecurityWeek says 'check the directory for the presence of any PHP file, which is a strong indicator of compromise'. Rewrite as: any PHP file in that folder is a sign of compromise; if one is there, look for backdoors. Cut the admin-ajax.php clause or give it the delivery shape the Triage line already states.

### F9 Surface contradiction

#7 · 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync · claim 5b9ef118ff · "CVSS 9.0 (title, cves[]) beside the newly cited https://www.securityweek.com/elementor-pro-wordpress-plugin-vulnerability-exploited-to-hack-sites/"
  SecurityWeek, added by this update, gives 'CVE-2026-32475 (CVSS score of 9.8)'; the entry says 9.0 and does not mention the difference. 9.0 is right (CNA Patchstack record), so keep the score and, if wanted, add one sentence to sourcing_note: SecurityWeek prints 9.8, the 9.0 is Patchstack's as assigning authority.
  class: cvss

### F11 Editorial / less-is-more flags

#8 · 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be · claim d6bfdc129f · "Its status page renders by script, so the cited address returns the same post as text."
  Fetch-transport narration in a reader-facing field (the cited address in fact serves JSON). Cut the sentence and keep 'Only ZeroTier's own account.'

#9 · 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be · claim cd09dccea0 · "if any appear, recreate the network"
  Changes nothing: the headline, summary and first action already have every network recreated. The second half of actions[1] also repeats the Detection line. Cut the clause and keep the check in one of the two places.

#10 · 2026-12-26/adminer-unauthenticated-remote-code-execution-through · claim 39b6c6fe02 · "search back before patching"
  Unclear wording that can read as 'search first, patch later'. Say 'also search logs from before the update'.

#11 · 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync · "Attackers have exploited CVE-2026-32475 since 19 August, the day 4.2.2 shipped, according to Wordfence. (updates[] record summary)"
  The record summary states less than its section: it omits the newest fact, Censys's operator sending the exploit to 90 sites in December with 13 forms accepting it. Add that clause to the summary.

### F12 Single-source item without its flag

#3 · 2026-12-26/adminer-unauthenticated-remote-code-execution-through · claim fbb15ae755 · "verification: multi-source; sourcing_note: null"
  The flaw has one source, the maintainer's advisory. The Hacker News restates it ('according to the security advisory', 'the advisory says', 'The advisory reports the attack shown on...'); its own check covers only the Docker image tags. Set verification to single-source with a sourcing_note such as: 'The flaw is described by Adminer's own advisory. The Hacker News restates it and checked the Docker image tags itself.'

### F17 Classification missing or inconsistent

#2 · 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be · claim 5fb556abbd · "classification: reliability: A (verification: single-source-victim)"
  The only source is ZeroTier's statement about an intrusion into its own systems ('we detected unauthorized access to ZeroTier systems'); CyberInsider relays it. No tampered product is reported. A victim statement is reliability B, credibility stays 2.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 6, advisory: 4)

Coverage: no missed angle found in this shard (whole-run checks belong to shard s1)
Claims: 40 in scope, 40 with a verdict row (F12 1, F3 1, ok 38)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be
  claim_id: "5fb556abbd"
  url_or_quote: 'event_date: "2026-12-25"'
  summary: "25 December is when the notice was posted. The primary dates the event itself: 'On December 21, 2026, we detected unauthorized access' and 'unauthorized access between December 18 and December 22, 2026'. Set event_date to the incident date (2026-12-21, or 2026-12-18 for the start of the window)."
- code: F17
  category: classification
  entry: 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be
  claim_id: "5fb556abbd"
  url_or_quote: "classification: reliability: A (verification: single-source-victim)"
  summary: "The only source is ZeroTier's statement about an intrusion into its own systems ('we detected unauthorized access to ZeroTier systems'); CyberInsider relays it. No tampered product is reported. A victim statement is reliability B, credibility stays 2."
- code: F12
  category: single-source-flag-missing
  entry: 2026-12-26/adminer-unauthenticated-remote-code-execution-through
  claim_id: "fbb15ae755"
  url_or_quote: "verification: multi-source; sourcing_note: null"
  summary: "The flaw has one source, the maintainer's advisory. The Hacker News restates it ('according to the security advisory', 'the advisory says', 'The advisory reports the attack shown on...'); its own check covers only the Docker image tags. Set verification to single-source with a sourcing_note such as: 'The flaw is described by Adminer's own advisory. The Hacker News restates it and checked the Docker image tags itself.'"
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-26/adminer-unauthenticated-remote-code-execution-through
  url_or_quote: "The attack needs the pdo_pgsql driver (headline: 'on PDO PostgreSQL installs'; summary: 'Adminer through 6.3.3 with PDO PostgreSQL')"
  summary: "Who is exposed is unclear: a team using Adminer only for MySQL will read these as not applying. The Hacker News says 'An organization that uses Adminer only for MySQL can still have the PostgreSQL driver installed. Whether the driver is present depends on the PHP runtime, not on which database the team uses' and 'Both official 6.x Docker builds install that driver'. Say in the Exposure line (cited to The Hacker News) that the driver being installed is enough, whichever database Adminer is used for."
- code: F8
  category: needs-more-research
  entry: 2026-12-26/adminer-unauthenticated-remote-code-execution-through
  url_or_quote: "search back before patching, and check the host for processes started by the web server."
  summary: "The compromise check misses the persistence the sources name. Advisory: 'In the Docker image that user owns the web root, so the attacker can change Adminer itself and collect the database logins of everyone who uses it'. The Hacker News: 'Patching does not undo earlier tampering, so compare the deployed files with known-good copies and change database logins' (the latter for possibly tampered installations). A tampered adminer.php keeps harvesting logins and starts no process. Replace the process clause, or add to it: compare the Adminer files with known-good copies and, if changed, rotate the database logins entered through it."
- code: F8
  category: needs-more-research
  entry: 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync
  url_or_quote: "A successful attack writes a PHP file to `/wp-content/uploads/elementor/forms/`; also check logs for requests to `/wp-admin/admin-ajax.php` and look for backdoors where either shows compromise"
  summary: "The log check cannot be run: every WordPress site logs requests to admin-ajax.php and the sentence gives no sign to look for. It also never says to check the folder, so 'also' and 'either' have nothing to refer to. SecurityWeek says 'check the directory for the presence of any PHP file, which is a strong indicator of compromise'. Rewrite as: any PHP file in that folder is a sign of compromise; if one is there, look for backdoors. Cut the admin-ajax.php clause or give it the delivery shape the Triage line already states."
- code: F9
  category: surface-contradiction
  class: cvss
  entry: 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync
  claim_id: "5b9ef118ff"
  url_or_quote: "CVSS 9.0 (title, cves[]) beside the newly cited https://www.securityweek.com/elementor-pro-wordpress-plugin-vulnerability-exploited-to-hack-sites/"
  summary: "SecurityWeek, added by this update, gives 'CVE-2026-32475 (CVSS score of 9.8)'; the entry says 9.0 and does not mention the difference. 9.0 is right (CNA Patchstack record), so keep the score and, if wanted, add one sentence to sourcing_note: SecurityWeek prints 9.8, the 9.0 is Patchstack's as assigning authority."
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be
  claim_id: "d6bfdc129f"
  url_or_quote: "Its status page renders by script, so the cited address returns the same post as text."
  summary: "Fetch-transport narration in a reader-facing field (the cited address in fact serves JSON). Cut the sentence and keep 'Only ZeroTier's own account.'"
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be
  claim_id: "cd09dccea0"
  url_or_quote: "if any appear, recreate the network"
  summary: "Changes nothing: the headline, summary and first action already have every network recreated. The second half of actions[1] also repeats the Detection line. Cut the clause and keep the check in one of the two places."
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/adminer-unauthenticated-remote-code-execution-through
  claim_id: "39b6c6fe02"
  url_or_quote: "search back before patching"
  summary: "Unclear wording that can read as 'search first, patch later'. Say 'also search logs from before the update'."
- code: F11
  category: editorial-advisory
  entry: 2026-08-28/elementor-pro-unauth-file-upload-rce-validator-desync
  url_or_quote: "Attackers have exploited CVE-2026-32475 since 19 August, the day 4.2.2 shipped, according to Wordfence. (updates[] record summary)"
  summary: "The record summary states less than its section: it omits the newest fact, Censys's operator sending the exploit to 90 sites in December with 13 forms accepting it. Add that clause to the summary."
```

## Retro

Cheapest catch was a mechanical one: reliability A on a single-source-victim entry and event_date equal to the notice date; a gate WARN for both would spare a verification round.
The ZeroTier primary is a JSON endpoint whose human page is a script shell; reading the cached JSON twice (extract and raw) cost one extra call.

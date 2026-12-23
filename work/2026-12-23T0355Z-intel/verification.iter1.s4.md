**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T04:39:55Z · ended_at=2026-12-23T04:45:16Z · duration_seconds=321

## Verification report: 2026-12-23T0355Z-intel (iter1.s4, role first)

### F3 Citation does not support the claim

#1 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · claim 17a9eafa43 · "names release 123.PPP.006.34400 for them, which adds PHP 8.2.35 with the fixes for the PHP flaws"
  XRX26-016 v8 states 'adds PHP 8.2.35' only on the VersaLink row. The AltaLink 82xx/81xx and EC81xx row reads just 'Remediated Install Version 123.PPP.006.34400. See Xerox AltaLink ... Product Enhancement Document', yet the clause gives PHP 8.2.35 to all of them. Narrow to VersaLink; the bulletin's 'These releases fully remediate' carries the fix claim for the others.
  class: version

### F8 Needs more research

#4 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · "and the bulletin reports no known exploits of the two flaws against Xerox products and services"
  This record adds 'exploited' to both CVE statuses, but the section, the record summary and the rewritten summary state only that no exploits are known against Xerox products. v8 says 'Known Exploitation Exploited in the wild. Both CVEs added to the CISA ... (KEV) catalog on October 26, 2026', and the old summary's 'CISA lists both PHP flaws as exploited' was dropped. State the in-the-wild exploitation of the PHP flaws beside the Xerox statement in the section and summary.
  class: exploitation

#8 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "https://webmin.com/security/ : 'Webmin prior to 2.680 ... Remote root exploit when full PAM conversations are enabled ... Upgrading immediately is recommended!'"
  The entry cites this page only for the option's default, and omits that 2.680 itself fixed an earlier remote-root in the same full-PAM mode. A server below 2.680 with the option on has both flaws, so upgrading to 2.680 is still required and is not sufficient for CVE-2026-156569. Add one cited sentence; the store has no other entry on that flaw.
  class: fix

#9 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "**Detection:** requests to `/pam_login.cgi` in the miniserv log, then the Webmin Actions Log, new accounts, SSH keys and cron jobs"
  The cited README gives what a responder needs and the entry drops it: the exposure check is pam_conv=1 and pamany=<user> in /etc/webmin/miniserv.conf (it also ships a read-only check.sh), and the benign lookalike is 'A normal PAM login uses the same page, so a request to it is not proof of an attack' (plus 'An attacker with root access can also alter these logs'). Add the config keys to Exposure and the lookalike to Detection.
  class: scope

### F9 Surface contradiction

#2 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · "cves[CVE-2026-109618/-109619].fixed: 'releases from 123.xxx.006.29800 also carry the fix per XRX26-022' vs affected: 'VersaLink ... on 123.xxx builds before 123.xxx.006.30100'"
  XRX26-022 says 'The New General Release, 123.xxx.006.29800 or later, also contains the fix'; XRX26-016 (2026-11-06/13) named 123.xxx.006.30100 as VersaLink's remediating release. This fire added the 29800 statement and dropped 30100 from 'fixed', so one record calls a VersaLink on 29800-30099 both affected and fixed. Scope the 29800 statement to AltaLink or name the disagreement, in both cves rows.
  class: version

#3 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · "For the affected AltaLink, EC81xx, VersaLink and WorkCentre devices Xerox says the vulnerable PHP component ... names two interim measures"
  Superseded, though the fire rewrote the sentences around it. v8 (and v7) scope the interim measures to the mitigated-only 'AltaLink C80xx/B80xx, EC8036/EC8056, WorkCentre 3655 and EC7836/EC7856'; EC81xx and VersaLink are now fixed, as the summary and section say. The paragraph's 'newly listed ... stay affected', cited to 2026-11-06, is likewise 'Mitigated' in v8. Name the mitigated-only models, cite v8, drop 'newly listed'.
  class: scope

#11 · 2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup · "sourcing_note: 'The exploitation statement is Apple's alone and is hedged ("may have been")'"
  This fire's internal update adds CISA's Known Exploited Vulnerabilities listing (dateAdded 2026-12-22) to status, sources and evidence, so Apple is no longer the only party stating exploitation and the reader-facing note is stale. Reword it (Apple's statement is hedged; CISA has since listed the flaw) and declare sourcing_note in the record's fields.
  class: exploitation

### F11 Editorial / less-is-more flags

#5 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · "on WorkCentre 3655, EC7836 and EC7856 and the AltaLink C80xx and B80xx models apply Xerox's exposure-reducing patch"
  The Defender takeaway (and the record summary's 'WorkCentre and AltaLink C80xx and B80xx class models') omits EC8036 and EC8056, which v8 lists as 'Mitigated' under XRX26-018 and which the actions, cves and section include.
  class: scope

#6 · 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november · "(or SPAR 122.xxx.056.31800 where the 122.xxx firmware must stay)"
  (low confidence) The fire dropped 'on AltaLink and VersaLink devices' from the SPAR clause (action and takeaway), so it now reads as covering EC81xx too. XRX26-022's affected table lists only AltaLink B81xx/C81xx/B82xx/C82xx and VersaLink B415/C415/B620/C620/B625/C625. Restore the qualifier.
  class: fix

#10 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "the upstream fixes are commits after 2.680 with no fixed release, and no exploitation is reported"
  Two statuses that can change are undated in the summary; the README dates both ('Not in CISA KEV on 2026-12-21', 'latest release on 2026-12-21 was still 2.680'). Add 'as of 2026-12-21'.
  class: date

### F18 Action-item discipline

#7 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · claim 5dd1d0bfb1 · "turn off 'Support full PAM conversations?' and PAM-only logins and limit access"
  Planck's README offers the two as alternatives and warns of lock-out: 'Turn off "Support full PAM conversations?" ... Alternatively, turn off PAM-only logins ... Check first that you can still log in another way.' The action orders both and drops the warning. Make the action turn off full PAM conversations (PAM-only logins as the alternative) after confirming another way to log in.
  class: actions

### Verdict

NEEDS_FIXES (truth: 1, editorial: 7, advisory: 3)

Coverage: no missed angle found in shard s4 (whole-run checks belong to s1); the earlier Webmin 2.680 PAM flaw is filed as F8
Claims: 32 in scope, 32 with a verdict row (F18 1, F3 1, ok 30)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  claim_id: 17a9eafa43
  url_or_quote: names release 123.PPP.006.34400 for them, which adds PHP 8.2.35 with the fixes for the PHP flaws
  summary: XRX26-016 v8 states 'adds PHP 8.2.35' only on the VersaLink row. The AltaLink 82xx/81xx and EC81xx row reads just 'Remediated Install Version 123.PPP.006.34400. See Xerox AltaLink ... Product Enhancement Document', yet the clause gives PHP 8.2.35 to all of them. Narrow to VersaLink; the bulletin's 'These releases fully remediate' carries the fix claim for the others.
- code: F9
  category: surface-contradiction
  class: version
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  url_or_quote: 'cves[CVE-2026-109618/-109619].fixed: ''releases from 123.xxx.006.29800 also carry the fix per XRX26-022'' vs affected: ''VersaLink ... on 123.xxx builds before 123.xxx.006.30100'''
  summary: XRX26-022 says 'The New General Release, 123.xxx.006.29800 or later, also contains the fix'; XRX26-016 (2026-11-06/13) named 123.xxx.006.30100 as VersaLink's remediating release. This fire added the 29800 statement and dropped 30100 from 'fixed', so one record calls a VersaLink on 29800-30099 both affected and fixed. Scope the 29800 statement to AltaLink or name the disagreement, in both cves rows.
- code: F9
  category: surface-contradiction
  class: scope
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  url_or_quote: For the affected AltaLink, EC81xx, VersaLink and WorkCentre devices Xerox says the vulnerable PHP component ... names two interim measures
  summary: Superseded, though the fire rewrote the sentences around it. v8 (and v7) scope the interim measures to the mitigated-only 'AltaLink C80xx/B80xx, EC8036/EC8056, WorkCentre 3655 and EC7836/EC7856'; EC81xx and VersaLink are now fixed, as the summary and section say. The paragraph's 'newly listed ... stay affected', cited to 2026-11-06, is likewise 'Mitigated' in v8. Name the mitigated-only models, cite v8, drop 'newly listed'.
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  url_or_quote: and the bulletin reports no known exploits of the two flaws against Xerox products and services
  summary: This record adds 'exploited' to both CVE statuses, but the section, the record summary and the rewritten summary state only that no exploits are known against Xerox products. v8 says 'Known Exploitation Exploited in the wild. Both CVEs added to the CISA ... (KEV) catalog on October 26, 2026', and the old summary's 'CISA lists both PHP flaws as exploited' was dropped. State the in-the-wild exploitation of the PHP flaws beside the Xerox statement in the section and summary.
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  url_or_quote: on WorkCentre 3655, EC7836 and EC7856 and the AltaLink C80xx and B80xx models apply Xerox's exposure-reducing patch
  summary: The Defender takeaway (and the record summary's 'WorkCentre and AltaLink C80xx and B80xx class models') omits EC8036 and EC8056, which v8 lists as 'Mitigated' under XRX26-018 and which the actions, cves and section include.
- code: F11
  category: editorial-advisory
  class: fix
  entry: 2026-11-02/xerox-fiery-php2shell-printers-fixes-due-6-to-23-november
  url_or_quote: (or SPAR 122.xxx.056.31800 where the 122.xxx firmware must stay)
  summary: (low confidence) The fire dropped 'on AltaLink and VersaLink devices' from the SPAR clause (action and takeaway), so it now reads as covering EC81xx too. XRX26-022's affected table lists only AltaLink B81xx/C81xx/B82xx/C82xx and VersaLink B415/C415/B620/C620/B625/C625. Restore the qualifier.
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  claim_id: 5dd1d0bfb1
  url_or_quote: turn off 'Support full PAM conversations?' and PAM-only logins and limit access
  summary: 'Planck''s README offers the two as alternatives and warns of lock-out: ''Turn off "Support full PAM conversations?" ... Alternatively, turn off PAM-only logins ... Check first that you can still log in another way.'' The action orders both and drops the warning. Make the action turn off full PAM conversations (PAM-only logins as the alternative) after confirming another way to log in.'
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: 'https://webmin.com/security/ : ''Webmin prior to 2.680 ... Remote root exploit when full PAM conversations are enabled ... Upgrading immediately is recommended!'''
  summary: The entry cites this page only for the option's default, and omits that 2.680 itself fixed an earlier remote-root in the same full-PAM mode. A server below 2.680 with the option on has both flaws, so upgrading to 2.680 is still required and is not sufficient for CVE-2026-156569. Add one cited sentence; the store has no other entry on that flaw.
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: '**Detection:** requests to `/pam_login.cgi` in the miniserv log, then the Webmin Actions Log, new accounts, SSH keys and cron jobs'
  summary: 'The cited README gives what a responder needs and the entry drops it: the exposure check is pam_conv=1 and pamany=<user> in /etc/webmin/miniserv.conf (it also ships a read-only check.sh), and the benign lookalike is ''A normal PAM login uses the same page, so a request to it is not proof of an attack'' (plus ''An attacker with root access can also alter these logs''). Add the config keys to Exposure and the lookalike to Detection.'
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: the upstream fixes are commits after 2.680 with no fixed release, and no exploitation is reported
  summary: Two statuses that can change are undated in the summary; the README dates both ('Not in CISA KEV on 2026-12-21', 'latest release on 2026-12-21 was still 2.680'). Add 'as of 2026-12-21'.
- code: F9
  category: surface-contradiction
  class: exploitation
  entry: 2026-12-22/cve-2026-145459-apple-ios-and-ipados-27-3-1-mobilebackup
  url_or_quote: 'sourcing_note: ''The exploitation statement is Apple''s alone and is hedged ("may have been")'''
  summary: This fire's internal update adds CISA's Known Exploited Vulnerabilities listing (dateAdded 2026-12-22) to status, sources and evidence, so Apple is no longer the only party stating exploitation and the reader-facing note is stale. Reword it (Apple's statement is hedged; CISA has since listed the flaw) and declare sourcing_note in the record's fields.
```

## Retro

The Xerox PDF bodies cache as one JSON string, so comparing version rows meant reading all 20k characters; one line per table row would make row checks cheap.
The superseded sentences sit in body text the fire did not change and are not scope claims; listing an updated entry's unchanged main-analysis sentences that name a changed version or product would direct check 10g.

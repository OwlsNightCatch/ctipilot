**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T06:03:19Z · ended_at=2026-12-31T06:12:15Z · duration_seconds=536

## Verification report: 2026-12-31T0355Z-intel (iter3.s5, role post-fix)

### Deltas

- #17 (synkloader F5): confirmed fixed. The citation follows the Watch sentence; Unit 42 carries the randomized 9-character folders under %LOCALAPPDATA%, azcopy.exe from Downloads, --include-after and the 28 extensions.
- #18 (synkloader F8): confirmed fixed. The record summary states three confirmed intrusions at one organisation and the bulk upload in two, as the section and Unit 42 do.
- #33 (ui-tars F3): confirmed fixed. Takeaway matches Pluto: investigate for unexpected child processes, then rotate SSH keys, cloud credentials and tokens.
- #35 (ui-tars F3): confirmed fixed. Summary opens "In HTTP mode".
- #48 (blackboard F11): confirmed fixed. Record summary adds restoration and the remaining SAML steps; the CHECK flag pointed at the section text, which needed no change.
- #65 (otrs F3): confirmed fixed. The OTRS advisory metadata says modified 2026-12-30 and it states the flaw is currently exploited.
- #71 (webmin F8): confirmed fixed. Action says the interim step does not cover CVE-2026-158983; Webmin ties that flaw to full PAM conversations or local authentication.
- #72 (webmin F16): decline accepted. Both required settings are non-default; notable is defensible.

### F3 Citation does not support the claim

#1 · 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped · "**Exposure:** 7.0.19 to 7.0.33, 7.4.3 to 7.4.17, 8.0.0 to 8.0.1 and master. On a server the attack needs an enabled autoregistration action and a real agent that has connected before. `TLSListen=required`, a setting new in 7.4 ([Zabbix](https://www.zabbix.com/documentation/7.4/en/manual/introduction/whatsnew))"
  The next citation in the labelled line is the Zabbix 7.4 "What's new" page, so it vouches for the two sentences before it (claims b1c05128e7 and 3f704bf707, which the ledger binds to it). That page carries no 7.0.19-7.0.33, 7.4.3-7.4.17 or 8.0.0-8.0.1 range, no autoregistration condition and no real-agent condition (grep of the extract and the raw page). Both facts are on ZBX-28543 ("On Zabbix server, the attack requires that an autoregistration action is enabled and that the real agent has connected before"; "The vulnerable line is in 7.0.19 to 7.0.33, 7.4.3 to 7.4.17, 8.0.0 to 8.0.1 and the current master branch"). The mid-line citation added by the iter2 fix caused it. Fix: add ([Ada Logics, 2026-12-29](https://support.zabbix.com/browse/ZBX-28543)) after the autoregistration sentence.
  class: version

#2 · 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do · claim 2ee695fe72 · "Fluxpunkt reports one module for systems and one for backups ([Fluxpunkt, 2026-12-22](https://www.fluxpunkt.de/blog/fluxpunkt-blog-1/angriffswelle-auf-starface-anlagen-29))."
  The fact comes from a later revision of the page ("Update 29.12.: STARFACE hat eine FAQ und je ein Modul zur Bereinigung von Anlagen und Backups veröffentlicht"), but the clause is labelled 2026-12-22 and names no revision. It reads as if said before STARFACE shipped any hotfix (23 December). Same defect the iter1 fix removed for the STARFACE page. Fix: "Fluxpunkt's page, updated 29 December, says STARFACE released one module for systems and one for backups".
  class: revision

### F8 Needs more research

#3 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "headline: "Webmin: login bypass to root now listed as exploited; upgrade to 2.690""
  (Entry is named in this shard's brief but sits in s6's scope file.) This fire's headline drops the condition that decides who is exposed: the previous one read "with full PAM conversations on", and the VulnCheck title is "Authentication Bypass via PAM Conversation Login Field Injection", while Webmin says full PAM conversations are not on by default. The headline now reads as a login bypass on any Webmin. Fix: "Webmin: root login bypass with full PAM conversations on now listed as exploited; upgrade to 2.690".
  class: scope

### F11 Editorial / less-is-more flags

#4 · 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped · "receives that host's active checks, secret macro values such as database passwords in clear text"
  The sentence has lost a connective and reads as two list items. ZBX-28543 says the reply "contains the active checks of the host, with the values of secret macros, such as database passwords, in clear text". Fix: "receives that host's active checks with its secret macro values, such as database passwords, in clear text".

### Verdict

NEEDS_FIXES (truth: 2, editorial: 1, advisory: 1)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 39 in scope, 39 with a verdict row (F3 1, ok 38)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped
  url_or_quote: '**Exposure:** 7.0.19 to 7.0.33, 7.4.3 to 7.4.17, 8.0.0 to 8.0.1 and master. On a server the attack needs an enabled autoregistration action and a real agent that has connected before. `TLSListen=required`, a setting new in 7.4 ([Zabbix](https://www.zabbix.com/documentation/7.4/en/manual/introduction/whatsnew))'
  summary: 'The next citation in the labelled line is the Zabbix 7.4 "What''s new" page, so it vouches for the two sentences before it (claims b1c05128e7 and 3f704bf707, which the ledger binds to it). That page carries no 7.0.19-7.0.33, 7.4.3-7.4.17 or 8.0.0-8.0.1 range, no autoregistration condition and no real-agent condition (grep of the extract and the raw page). Both facts are on ZBX-28543 ("On Zabbix server, the attack requires that an autoregistration action is enabled and that the real agent has connected before"; "The vulnerable line is in 7.0.19 to 7.0.33, 7.4.3 to 7.4.17, 8.0.0 to 8.0.1 and the current master branch"). The mid-line citation added by the iter2 fix caused it. Fix: add ([Ada Logics, 2026-12-29](https://support.zabbix.com/browse/ZBX-28543)) after the autoregistration sentence.'
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-24/starface-phone-systems-takeover-without-login-hotfixes-do
  claim_id: 2ee695fe72
  url_or_quote: Fluxpunkt reports one module for systems and one for backups ([Fluxpunkt, 2026-12-22](https://www.fluxpunkt.de/blog/fluxpunkt-blog-1/angriffswelle-auf-starface-anlagen-29)).
  summary: 'The fact comes from a later revision of the page ("Update 29.12.: STARFACE hat eine FAQ und je ein Modul zur Bereinigung von Anlagen und Backups veröffentlicht"), but the clause is labelled 2026-12-22 and names no revision. It reads as if said before STARFACE shipped any hotfix (23 December). Same defect the iter1 fix removed for the STARFACE page. Fix: "Fluxpunkt''s page, updated 29 December, says STARFACE released one module for systems and one for backups".'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: 'headline: "Webmin: login bypass to root now listed as exploited; upgrade to 2.690"'
  summary: '(Entry is named in this shard''s brief but sits in s6''s scope file.) This fire''s headline drops the condition that decides who is exposed: the previous one read "with full PAM conversations on", and the VulnCheck title is "Authentication Bypass via PAM Conversation Login Field Injection", while Webmin says full PAM conversations are not on by default. The headline now reads as a login bypass on any Webmin. Fix: "Webmin: root login bypass with full PAM conversations on now listed as exploited; upgrade to 2.690".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-31/zabbix-server-and-proxy-psk-and-certificate-checks-skipped
  url_or_quote: receives that host's active checks, secret macro values such as database passwords in clear text
  summary: 'The sentence has lost a connective and reads as two list items. ZBX-28543 says the reply "contains the active checks of the host, with the values of secret macros, such as database passwords, in clear text". Fix: "receives that host''s active checks with its secret macro values, such as database passwords, in clear text".'
```

## Retro

scope.iter3.s5.yaml was regenerated at 06:03 after spawn.verify.iter3.s5.md (06:01): the brief names five other entries than the scope, so I verified the 39 scope claims and also walked the brief's eight deltas.
Have claim_ledger.py rewrite (or refuse to re-shard under) existing briefs, so shard entry lists and delta blocks match the scope files.
CERT-Bund's "unpatched" marking is not in the portal extract or CSAF; only the BSI list API (noPatch) shows it. Printing that flag in the extract would save a search.

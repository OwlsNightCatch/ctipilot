**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-01T05:03:56Z · ended_at=2027-01-01T05:09:41Z · duration_seconds=345

## Verification report: 2027-01-01T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- 6 (F3 Webmin restricted users): confirmed fixed, 'restricted users holding certain rights' matches the 2.691 list.
- 8 (F8 Webmin Usermin path): confirmed fixed, the GnuPG File Manager path is in the section's second sentence.
- 12 (F11 Webmin AI-agent text): declined, accepted; the page still addresses agents and was read as data.
- 13 (F11 Webmin page date): declined, accepted; the BSI citation of 2026-12-30 dates the 2.691 list.
- 16 (F4 Foxit Graph claim): confirmed removed.
- 17 (F3 Foxit 'after those sign-ins'): confirmed fixed.
- 18 (F3 Foxit Graph and Azure logs): confirmed fixed, Foxit release carries the bullet with the Azure role condition.
- 19 (F3 Foxit 'certain'): confirmed fixed in the body; the registry summary still omits it (#3).
- 20 (F8 Foxit Triage sign): confirmed fixed, eSentire carries the VPN exit and 07:18 to 07:35 UTC window; no IP or user agent copied.
- 21 (F8 Foxit other integrations): confirmed fixed, takeaway matches the release.
- 24 (F8 Brotli HCL BigFix): confirmed fixed in Exposure and takeaway; the compressed Exposure wording loses nothing it enumerated (see #4 on the product name).

### F3 Citation does not support the claim

#3 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · claim 55f3df2ab4 · "registry incident:foxit-entra-app-secret-abuse-2026-12: 'to access customer integration credentials, some Entra ID client secrets among them'"
  (low confidence) Foxit writes 'to access certain customer integration settings and credentials'. The registry summary drops 'certain', the same bound the entry body restored after iteration 1. Fix: 'to access certain customer integration credentials'.
  class: scope

### F8 Needs more research

#2 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · "actions[0]: 'delete every client secret of the Foxit directory synchronisation applications' (summary: 'Delete every Foxit sync secret')"
  The cited eSentire advisory asks for more than the directory-sync secret: 'Delete the client secret for any Foxit application registration in Microsoft Entra ID', having seen secrets used for applications named 'such as "Foxit PDF Editor", "Foxit SSO" or "Foxit Admin Console"', and says deleting 'may also stop Foxit user and license synchronization'. Foxit's release names only directory synchronisation. A customer whose Foxit application registration serves something else keeps a live secret. Fix: in actions[0], 'delete every client secret of any Foxit application registration (eSentire; Foxit names the directory synchronisation ones)', and align the summary's 'every Foxit sync secret'.
  class: actions

### F9 Surface contradiction

#1 · 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root · "With full PAM conversations (off by default) and PAM-only users enabled (summary; same condition in the analysis, the Exposure line and cves[CVE-2026-156569].affected)"
  The cited security page (https://webmin.com/security/, 2.690 list, credited to Prismiq Security) gives a wider precondition for this bypass: 'If the option to use full PAM conversations is active (which it is not by default), and Webmin also allows sudo logins or logins by Unix users without a Webmin account, an attacker can get a root session without a valid login.' The entry carries only the fix commit's 'PAM conversation logins and PAM-only users', so a server with sudo login and full PAM conversations reads as unexposed and skips the log check ('if the vulnerable settings were on'). Fix: state both in the summary, analysis, Exposure line and affected field ('PAM-only users, or, per Webmin's security page, sudo logins'), naming that the commit mentions only PAM-only users. Not raised by iteration 1.
  class: scope

### F11 Editorial / less-is-more flags

#4 · 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · "Update HCL BigFix to site version 104"
  KB0136181 scopes the fix to the Server Automation component: 'In HCL BigFix Server Automation, site version 104'. The takeaway names the whole BigFix family. Fix: 'Update HCL BigFix Server Automation to site version 104'.
  class: scope

#5 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · "Issued tokens keep working for about an hour"
  The sentence lost its antecedent: it follows 'review every customer you manage', while eSentire ties it to deletion ('Deleting a secret stops new tokens from being issued with it; tokens already issued keep working until they expire'). Fix: 'Tokens issued before you delete a secret keep working for about an hour'.

### Verdict

NEEDS_FIXES (truth: 0, editorial: 2, advisory: 3)

Coverage: whole-run coverage checks belong to shard s1
Claims: 37 in scope, 37 with a verdict row (F3 1, ok 36)

### Findings summary (machine-readable)

```yaml
- code: F9
  category: surface-contradiction
  class: scope
  entry: 2026-12-23/cve-2026-156569-webmin-pam-conversation-login-bypass-to-root
  url_or_quote: With full PAM conversations (off by default) and PAM-only users enabled (summary; same condition in the analysis, the Exposure line and cves[CVE-2026-156569].affected)
  summary: 'The cited security page (https://webmin.com/security/, 2.690 list, credited to Prismiq Security) gives a wider precondition for this bypass: ''If the option to use full PAM conversations is active (which it is not by default), and Webmin also allows sudo logins or logins by Unix users without a Webmin account, an attacker can get a root session without a valid login.'' The entry carries only the fix commit''s ''PAM conversation logins and PAM-only users'', so a server with sudo login and full PAM conversations reads as unexposed and skips the log check (''if the vulnerable settings were on''). Fix: state both in the summary, analysis, Exposure line and affected field (''PAM-only users, or, per Webmin''s security page, sudo logins''), naming that the commit mentions only PAM-only users. Not raised by iteration 1.'
- code: F8
  category: needs-more-research
  class: actions
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  url_or_quote: 'actions[0]: ''delete every client secret of the Foxit directory synchronisation applications'' (summary: ''Delete every Foxit sync secret'')'
  summary: 'The cited eSentire advisory asks for more than the directory-sync secret: ''Delete the client secret for any Foxit application registration in Microsoft Entra ID'', having seen secrets used for applications named ''such as "Foxit PDF Editor", "Foxit SSO" or "Foxit Admin Console"'', and says deleting ''may also stop Foxit user and license synchronization''. Foxit''s release names only directory synchronisation. A customer whose Foxit application registration serves something else keeps a live secret. Fix: in actions[0], ''delete every client secret of any Foxit application registration (eSentire; Foxit names the directory synchronisation ones)'', and align the summary''s ''every Foxit sync secret''.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  claim_id: 55f3df2ab4
  url_or_quote: 'registry incident:foxit-entra-app-secret-abuse-2026-12: ''to access customer integration credentials, some Entra ID client secrets among them'''
  summary: '(low confidence) Foxit writes ''to access certain customer integration settings and credentials''. The registry summary drops ''certain'', the same bound the entry body restored after iteration 1. Fix: ''to access certain customer integration credentials''.'
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo
  url_or_quote: Update HCL BigFix to site version 104
  summary: 'KB0136181 scopes the fix to the Server Automation component: ''In HCL BigFix Server Automation, site version 104''. The takeaway names the whole BigFix family. Fix: ''Update HCL BigFix Server Automation to site version 104''.'
- code: F11
  category: editorial-advisory
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  url_or_quote: Issued tokens keep working for about an hour
  summary: 'The sentence lost its antecedent: it follows ''review every customer you manage'', while eSentire ties it to deletion (''Deleting a secret stops new tokens from being issued with it; tokens already issued keep working until they expire''). Fix: ''Tokens issued before you delete a secret keep working for about an hour''.'
```

## Retro

The eSentire and Foxit pages are short, so full reads beat grepping; the Brotli cves[] row remains the costly claim (a dozen vendor pages for one class-sweep row).
A class-sweep that re-reads an unchanged multi-vendor cves[] record could be limited to the parts this fire changed.

**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-17T05:19:50Z · ended_at=2026-12-17T05:26:35Z · duration_seconds=405

## Verification report: 2026-12-17T0355Z-intel (iter2.s7, role post-fix)

### Deltas

- 10 (NetScaler, report date): confirmed fixed; section and record summary date the report 2026-12-15, Field Effect: 'On December 15, 2026, researchers at Defused Cyber reported exploitation'.
- 11 (NetScaler, hedge): confirmed fixed; section says 'suggesting the attacker adapted the exploit', Field Effect: 'suggesting the threat actor adapted the exploit rather than running it unchanged'.
- 12 (NetScaler, AI-attribution evidence): section and evidence quote now match the CSA sentence word for word; the record summary still widens it to 'no independent party has confirmed exploitation' (finding on claim 1cd3cb6a1b).
- 13 (NetScaler, record summary vs section): partly fixed; the bulletin clause is gone and the summary follows the section, but it adds the widening in 12 and credits the KEV point to Field Effect too. Declined source-role change accepted (only primary and corroborating exist).
- 29 (Acronis, vendor notice as primary): confirmed fixed; UPD-2612-a721-d5bc is the primary record, read through the jina copy.
- 30 (Acronis, unreadable-page premise): confirmed fixed; no 'could not be read' wording remains in the section or entry.
- 31 (Acronis, sourcing_note): confirmed fixed; the note cites the 2026-12-15 update notice and Help Net Security a day later.
- 32 (Acronis, Help Net attribution): confirmed fixed; section says Help Net 'notes it leaves open whether either exploited bug is the high-severity one', Help Net: 'The advisory leaves open whether either exploited bug is the high-severity one'.
- 47 (F5, EUVD exploited-since): confirmed fixed; section, record summary and actions[1] state 2026-11-23 attributed to ENISA's EUVD (page: 'Exploited since Nov 23, 2026').
- 48 (F5, modality): partly fixed; title, headline and summary keep 'may', but body paragraph 1 ('F5 says the flaw lets ...') and the Exposure line ('lose the boundary') stay flat (finding).
- 49 (F5, 'shell'): confirmed fixed; the takeaway now says 'the security boundary a successful exploit could cross', matching SecurityWeek.
- 50 (F5, record summary): confirmed fixed; the record summary now matches the section (KEV listing, superseded statement, EUVD date).

### F3 Citation does not support the claim

#1 · 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a · "F5 says the flaw lets a highly privileged attacker with network access to the iControl REST endpoint through the BIG-IP management port or self IP addresses escalate privileges or bypass Appliance mode restrictions, crossing a security boundary in Appliance mode deployments"
  Body paragraph 1 keeps a flat verb the iteration-1 fix removed from title, headline and summary. SecurityWeek quotes F5: 'This vulnerability may allow a highly privileged attacker ... to escalate their privileges or bypass Appliance mode restrictions. In appliance mode deployments, a successful exploit can allow the attacker to cross a security boundary.' The Exposure line has the same flat claim: 'Appliance mode deployments lose the boundary that mode is meant to enforce'. Write 'may let' and 'can allow ... cross' / 'could lose' on both.
  class: modality

#2 · 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical · claim 1cd3cb6a1b · "and that, as of 2026-12-15, the flaw was not in CISA's KEV catalogue and no independent party has confirmed exploitation"
  The CSA sentence is 'Defused has not published the evidence behind the AI attribution, and no independent party has confirmed it', where 'it' is the AI attribution, which is what the 2026-12-17 section and the evidence quote say. The record summary widens it to exploitation (CSA's separate sentence is 'The account of exploitation comes from a single source'). It also credits the KEV point to 'Field Effect and the Cloud Security Alliance' although the Field Effect page has no KEV, CISA or SSVC text (only the CSA says it). Fix: 'the CSA adds that, as of 2026-12-15, the flaw was not in CISA's KEV catalogue and that no independent party has confirmed the AI attribution'.
  class: exploitation

#3 · 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a · claim 415501208d · "the 16.1 branch is past end of technical support"
  (low confidence) The cited EUVD record lists 'F5 BIG-IP 16.1.0 <*' and a generic note 'Software versions which have reached End of Technical Support (EoTS) are not evaluated'; it never says 16.1 is past EoTS. F5's K000160932 and K000160916 are client-rendered shells (not readable with extract or WebFetch), so the primary could not settle it. The same wording sits in cves[].affected, the body and the 2026-10-21 correction. If no readable page names 16.1 as past EoTS, say 'F5's record lists 16.1.0 with no fixed version and states that versions past end of technical support are not evaluated'.
  class: scope

### F11 Editorial / less-is-more flags

#4 · 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve · claim e2a29224f7 · "1.9.4 has no fixed build and the Plesk fix is 1.8.12-659"
  The previous summary dated this changeable status ('as of 2026-12-04, plugin 1.9.4 has no fixed build yet'); the rewrite drops the date. The 2026-12-15 notice says 'a fixed build is being prepared', so write 'as of 2026-12-15, 1.9.4 has no fixed build'.

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 2)

Coverage: no missed angle found
Claims: 39 in scope, 39 with a verdict row (F3 2, ok 37)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a
  url_or_quote: "F5 says the flaw lets a highly privileged attacker with network access to the iControl REST endpoint through the BIG-IP management port or self IP addresses escalate privileges or bypass Appliance mode restrictions, crossing a security boundary in Appliance mode deployments"
  summary: "Body paragraph 1 keeps a flat verb the iteration-1 fix removed from title, headline and summary. SecurityWeek quotes F5: 'This vulnerability may allow a highly privileged attacker ... to escalate their privileges or bypass Appliance mode restrictions. In appliance mode deployments, a successful exploit can allow the attacker to cross a security boundary.' The Exposure line has the same flat claim: 'Appliance mode deployments lose the boundary that mode is meant to enforce'. Write 'may let' and 'can allow ... cross' / 'could lose' on both."
- code: F3
  category: claim-not-supported
  class: exploitation
  entry: 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical
  claim_id: "1cd3cb6a1b"
  url_or_quote: "and that, as of 2026-12-15, the flaw was not in CISA's KEV catalogue and no independent party has confirmed exploitation"
  summary: "The CSA sentence is 'Defused has not published the evidence behind the AI attribution, and no independent party has confirmed it', where 'it' is the AI attribution, which is what the 2026-12-17 section and the evidence quote say. The record summary widens it to exploitation (CSA's separate sentence is 'The account of exploitation comes from a single source'). It also credits the KEV point to 'Field Effect and the Cloud Security Alliance' although the Field Effect page has no KEV, CISA or SSVC text (only the CSA says it). Fix: 'the CSA adds that, as of 2026-12-15, the flaw was not in CISA's KEV catalogue and that no independent party has confirmed the AI attribution'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-05-17/cve-2026-41225-f5-big-ip-big-iq-icontrol-rest-manager-role-a
  claim_id: "415501208d"
  url_or_quote: "the 16.1 branch is past end of technical support"
  summary: "(low confidence) The cited EUVD record lists 'F5 BIG-IP 16.1.0 <*' and a generic note 'Software versions which have reached End of Technical Support (EoTS) are not evaluated'; it never says 16.1 is past EoTS. F5's K000160932 and K000160916 are client-rendered shells (not readable with extract or WebFetch), so the primary could not settle it. The same wording sits in cves[].affected, the body and the 2026-10-21 correction. If no readable page names 16.1 as past EoTS, say 'F5's record lists 16.1.0 with no fixed version and states that versions past end of technical support are not evaluated'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-04/acronis-backup-plugin-for-cpanel-whm-and-plesk-extension-cve
  claim_id: "e2a29224f7"
  url_or_quote: "1.9.4 has no fixed build and the Plesk fix is 1.8.12-659"
  summary: "The previous summary dated this changeable status ('as of 2026-12-04, plugin 1.9.4 has no fixed build yet'); the rewrite drops the date. The 2026-12-15 notice says 'a fixed build is being prepared', so write 'as of 2026-12-15, 1.9.4 has no fixed build'."
```

## Retro

The scope file repeated the same long passages on every claim of a page; the `pages:` block plus one grep per page was enough, so the claim rows could have been shorter.
F5's K-articles are client-rendered shells that extract and WebFetch both fail on; a readable F5 copy (BSI WID or CERT-EU) in the cache would settle the 16.1 end-of-support wording.
none further

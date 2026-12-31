**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-27T16:08:40Z · ended_at=2026-12-27T16:24:05Z · duration_seconds=925

## Verification report: 2026-12-27T1406Z-audit (iter1.s6, role first)

### F3 Citation does not support the claim

#1 · 2026-12-27/cve-2026-152679-xwiki-guest-code-execution-wikimanager · claim 38e39054c3 · "A server that stopped at the first fix for this flaw stays open to two others"
  GHSA-p7gw gives 17.10.9, 18.4.0 and 16.10.18 as the fixes; GHSA-r68m and GHSA-hcvw are fixed in 16.10.18, 17.10.10, 18.4.1, 18.5.0RC1. On 16.x the first fix (16.10.18) closes all three, so the sentence is false there. Fix: 'A server at 17.10.9 or 18.4.0, the first fixes on those branches, stays open to two others'.
  class: version

#3 · 2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited · claim 127de3920d · "are steps Arista says recovery may include after a compromise, not steps for every upgrade"
  Arista says nothing of 'not for every upgrade': the advisory lists 'Review recent administrator activity for unexpected changes' under Mitigation and heads the other steps 'Post-Remediation Guidance' ('operators should follow incident-response guidance appropriate for their deployment ... This may include credential rotation'). The clause also contradicts actions[1] and immediate_action, which tell every network-reachable VCO to review/validate. Fix: cut 'not steps for every upgrade'.
  class: scope

#4 · 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster · claim 8dabedc2b4 · "sit in the shared authentication subsystem: CVE-2026-40138 stems from improper validation of authentication data and CVE-2026-40139 from improper processing of authentication requests"
  The NCSC-CH post this fire cites for the sentence (#/posts/12751) has none of 'authentication subsystem', 'improper validation' or 'improper processing'; those words are The Hacker News's, and 'shared' is on no cited page. Fix: split the sentence, cite THN for the root causes, drop 'shared'.
  class: attribution

#5 · 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster · claim fbda627970 · "CVE-2026-40141 lets a low-privilege authenticated user reach resources beyond their authorization scope"
  THN: 'could allow an authenticated attacker with limited privileges to access unintended resources or data' and 'exploitation, should it occur, is restricted to accounts with specific permissions'. Both bounds are dropped. Fix: 'could let an authenticated user with limited privileges, and specific permissions, reach ...'.
  class: modality

#7 · 2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725 · claim 4060229ede · "in the cases that progressed the operator used PsExec, Impacket and Mimikatz ... before deploying DragonForce ransomware, contained to a single host"
  Huntress: 'In cases that progressed, the operator used the backdoor admin to:' lists the tooling, while DragonForce is only 'In the most progressed case we worked' with encryption mitigated 'to the singular host'. The edit makes ransomware deployment plural and contradicts the entry's own summary. Fix: split, e.g. '... in the cases that progressed ...; in the most progressed case it then deployed DragonForce, contained to one host'.
  class: scope

#8 · 2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector · claim f3bd9804a8 · "No source shows that Retelit left its customers uninformed, as first published."
  The cited page's 6 August update: 'numerosi clienti riferiscono di aver scritto a Retelit per chiedere come mai non fosse arrivata alcuna comunicazione in seguito al data breach', and the section's next sentence says 'numerous customers later said that nothing had reached them'. Same text is the record summary. Fix: 'The accounts conflict: Retelit says it informed affected customers; numerous customers told IrpiMedia nothing had reached them.'
  class: scope

#9 · 2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector · claim 6cce76108c · "an Italian trade blog, which IrpiMedia credits as having "riportato la prima volta" the attack ([Bismark.it, 2026-07-12])"
  The crediting is on IrpiMedia ('riportato la prima volta dal blog di settore Bismark'); the citation that ends the sentence is Bismark.it, which cannot carry what IrpiMedia says. Low severity. Fix: cite IrpiMedia for the sentence (the Bismark link can stay beside it).
  class: attribution

#10 · 2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat · claim ca748c9ef6 · "Affected: ... FortiSwitchManager 7.0-7.2.6, and FortiSASE 25.1.a.2/25.2.b ([SOCRadar, 2026-09-08])"
  SOCRadar never mentions FortiSASE (0 hits, extract and raw page); its affected list stops at FortiOS and FortiSwitchManager. The FortiSASE versions are on GHSA-mj8x-m8f5-x4w8 ('FortiSASE 25.2.b, FortiSASE 25.1.a.2'), already a source. Fix: cite it for the affected list.
  class: version

#11 · 2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat · claim 7d544d32aa, f9ba655587, db33ecbeea · "Clean an infected device before you rotate its credentials. / Check and clean the device first / first look for and remove an implant, then rotate"
  SOCRadar says an appliance with confirmed artifacts 'should be treated as compromised, rebuilt or restored from a known-good state, and followed by full credential rotation'; in-place cleaning is on no page, and the first sentence is covered by the Fortinet PSIRT, which says nothing about it. Fix: 'rebuild or restore an infected device, then rotate', cite SOCRadar, and give the action its check ('diagnose sys process list | grep node', 'fnsysctl ls -la /tmp/').
  class: fix

#12 · 2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat · claim 21822336dd · "title: unauthenticated CAPWAP heap overflow, exploited since July to install the PivotC2 RAT"
  SOCRadar: 'Active exploitation has been observed since at least July 2026'. The rewritten title drops 'at least' (the summary keeps it). Low severity. Fix: 'exploited since at least July'.
  class: modality

#13 · 2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix · claim 9636e440bb · "event_date: 2026-07-20"
  (pre-existing) 2026-07-20 is The Hacker News's date; the Rapid7 report, the primary, is dated 2026-07-17 (this fire corrected the source date but not event_date). Fix: set event_date 2026-07-17.
  class: date

### F4 Unsupported / hallucinated facts

#2 · 2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited · claim 8dda3b1547 · "sourcing_note: Arista does not name the vulnerable component or endpoint."
  Arista's own CSAF, linked from advisory 0144 (https://www.arista.com/assets/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_144_CSAF.json), says: '(a) unauthN'ed endpoint for CA rotation, (b) endpoint allows for bash command injection, leading to RCE.' Fix: drop the sentence, or name the unauthenticated CA-rotation endpoint and cite the CSAF (it helps log review).
  class: scope

#6 · 2026-07-10/m365-conditional-access-gaps-railway-lshiy-campaigns · claim 6c7c7729a1 · "Look for the policy gap in the Conditional Access configuration, not for a changed authentication method."
  No cited page says authentication methods were unchanged or need no check; the section's own basis is only that 'No source reports' a change. Telling responders not to look for one is unsupported. Fix: delete ', not for a changed authentication method'.
  class: scope

### F5 Claims missing inline citation

#14 · 2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector · claim 33c96a1896 · "As of 10 August 2026 Retelit's own press-release index carried no statement about the incident."
  Uncited sentence rewritten by this fire. Fix: cite the press-release index, a source of the entry (https://www.retelit.it/it/stampa/comunicati-stampa).
  class: uncited

#15 · 2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector · claim 63c94cef91 · "Retelit's reply also says that evidence compatible with an exfiltration of data has been observed."
  Uncited: it follows the paragraph's only citation. It also has no bearing on the correction. Fix: delete it, or cite IrpiMedia.
  class: uncited

#16 · 2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector · claim 7589c6f518, f93affe488 · "A second path reached public bodies through their own CERT. ... seven weeks after it happened."
  The whole CERT paragraph (30 July, Cineca, Lepida, Infocamere, 'seven weeks') carries no citation, and its sentences were rewritten by this fire. The facts are on IrpiMedia. Fix: add the IrpiMedia citation.
  class: uncited

#17 · 2026-07-10/m365-conditional-access-gaps-railway-lshiy-campaigns · claim 6597a65356 · "It compromised at least 78 accounts across 64 organisations; ... and two policies left in report-only mode."
  Follows the paragraph's last citation (The Hacker News) and carries none; the 78/64/55 figures and the policy gaps are Huntress's (2026-07-09). Fix: cite Huntress at the end of the sentence.
  class: uncited

### F8 Needs more research

#19 · 2026-12-27/cve-2026-152679-xwiki-guest-code-execution-wikimanager · "actions[0] 'Find the XWiki servers that visitors without an account can reach and upgrade them' / Exposure 'whose pages a guest can reach'"
  No cited page says a login-only wiki is unaffected: CVSS is PR:N and affected runs from 5.3-milestone-2 with no such condition, so the action and Exposure line leave closed wikis, where a logged-in user can send the same request, unpatched. Fix: 'Upgrade every XWiki ... , guest-reachable ones first.'
  class: scope

#21 · 2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat · "fixed: '... no fixed FortiOS 6.4 build and no customer step for FortiSASE in the vendor advisory'"
  The advisory has no FortiSASE row at all; Fortinet's CNA record says 'Fortinet remediated this issue in FortiSASE version 25.2.c and hence customers do not need to perform any action' (likewise 25.1.b). A FortiSASE customer cannot tell whether to act. Fix: replace with 'FortiSASE remediated in 25.1.b/25.2.c, no customer action (Fortinet CVE record https://www.cve.org/CVERecord?id=CVE-2025-25249)'.
  class: fix

### F9 Surface contradiction

#18 · 2026-12-27/cve-2026-152679-xwiki-guest-code-execution-wikimanager · "summary: 'through two WikiManager pages' vs Detection: 'JoinWiki, LeaveWiki and WikiActivityServiceCode pages'"
  XWiki (GHSA-p7gw) says 'Two pages of WikiManager'; NCSC-CH names three ('JoinWiki, LeaveWiki, and WikiActivityServiceCode'). The entry only says 'XWiki counts two', while the takeaway tells a reader to patch 'the two pages' by hand. Fix: say NCSC names three and which the workaround covers per the linked commit, or say 'check all three'. sourcing_note should also say NCSC adds the page and parameter names and the programming-rights execution, not only the proof-of-concept status.
  class: scope

#20 · 2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited · "Arista wrote that it was still patching the Hosted and Dedicated ones"
  Advisory: 'Hosted and Dedicated versions of VCO are being actively patched'; Arista's CNA record for CVE-2026-16812: they 'have already been patched in advance of this notice'. This fire replaced the latter with the former silently, and cves[] says 'affected and patched by Arista'. Fix: state both, or make cves[] and the section agree and say which source says what.
  class: fix

#22 · 2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat · "status exploited; affected 'FortiOS 7.0.0-7.0.17' beside the newly added Fortinet PSIRT source"
  The Fortinet PSIRT page this fire added prints 'Known Exploited | No' (updated Feb 23, 2026) and lists no FortiOS 7.0 row, while the entry states exploitation (CISA KEV, SOCRadar) and 7.0 as affected. Neither difference is surfaced. Fix: one clause saying Fortinet's own page still marks it not exploited and omits 7.0.
  class: exploitation

#24 · 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster · "cves[]/body: CVE-2026-40139 in 'RS/PRA'"
  (pre-existing) NCSC-CH lists CVE-2026-40139 under Remote Support and PRA, while The Hacker News and BleepingComputer put it in Remote Support only; the entry does not surface the disagreement.
  class: scope

### F11 Editorial / less-is-more flags

#26 · 2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector · "A customer checks its own inbox and contract contact for a June notice before it concludes that none was sent."
  Changes little for a responder and reads as a gloss on the dispute. Fix: cut it, or say 'Retelit customers: search for a June notice and ask your contract contact'.

#27 · 2026-07-10/m365-conditional-access-gaps-railway-lshiy-campaigns · "No source reports that the attackers changed a tenant's MFA settings, so the mapping to MFA modification is withdrawn."
  Technique-mapping narration and a repeat of the scoping gaps already in the body; the record summary also omits the removal of Continuous Access Evaluation. Fix: make the record internal, or state only what a responder does differently.

#28 · 2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat · "record summary and headline: 'months-old'"
  The record summary is narrower than its section (omits the workaround, the missing 6.4 fix and the clean-first advice), and the headline uses an age ('months-old') where check 8 wants a date. Fix: widen the summary or narrow the section; write 'flaw patched in January'.

#29 · 2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited · "record summary (Arista, 2026-12-27T15:15:54Z)"
  Narrower than its section: it does not state the change to the rotation/review guidance ('not steps for every upgrade'), which is the part a responder acts on. Fix: state it or drop it from the section.

#30 · 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster · "record summary: 'The two bypasses work only where a specific, non-default authentication configuration is enabled, and BeyondTrust has not said which one.'"
  Restates what the entry already said and omits the actual correction: the SAML/OIDC link was a guess and must not be used to rule a deployment out. Fix: say that in the summary.

### F16 Org-triage or priority miscalibration

#23 · 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster · claim 621a3b9143 · "priority: high"
  (pre-existing) high on an unexploited flaw reachable only in a non-default authentication configuration, which check 13 names as F16; 'notable' fits unless exploitation is reported.

### F18 Action-item discipline

#25 · 2026-07-10/m365-conditional-access-gaps-railway-lshiy-campaigns · claim e6db2d8f57 · "actions[2]: Hunt sign-in logs for successful ROPC/legacy-auth authentications ... not tied to a genuine input-constrained device."
  (pre-existing) Restates the Triage line's discriminators (ROPC sign-in without MFA; device-code completion from a non-input-constrained device) as an open-ended hunt. Fix: drop actions[2].
  class: actions

### Verdict

NEEDS_FIXES (truth: 12, editorial: 9, advisory: 9)

Coverage: no missed angle found (shard s6; whole-run checks 19/20 belong to s1)
Claims: 106 in scope, 106 with a verdict row (F16 1, F18 1, F3 13, F4 2, F5 5, ok 84)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-27/cve-2026-152679-xwiki-guest-code-execution-wikimanager
  claim_id: 38e39054c3
  url_or_quote: A server that stopped at the first fix for this flaw stays open to two others
  summary: 'GHSA-p7gw gives 17.10.9, 18.4.0 and 16.10.18 as the fixes; GHSA-r68m and GHSA-hcvw are fixed in 16.10.18, 17.10.10, 18.4.1, 18.5.0RC1. On 16.x the first fix (16.10.18) closes all three, so the sentence is false there. Fix: ''A server at 17.10.9 or 18.4.0, the first fixes on those branches, stays open to two others''.'
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited
  claim_id: 8dda3b1547
  url_or_quote: 'sourcing_note: Arista does not name the vulnerable component or endpoint.'
  summary: 'Arista''s own CSAF, linked from advisory 0144 (https://www.arista.com/assets/data/SecurityAdvisories/CSAF/arista_networks_security_advisory_144_CSAF.json), says: ''(a) unauthN''ed endpoint for CA rotation, (b) endpoint allows for bash command injection, leading to RCE.'' Fix: drop the sentence, or name the unauthenticated CA-rotation endpoint and cite the CSAF (it helps log review).'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited
  claim_id: 127de3920d
  url_or_quote: are steps Arista says recovery may include after a compromise, not steps for every upgrade
  summary: 'Arista says nothing of ''not for every upgrade'': the advisory lists ''Review recent administrator activity for unexpected changes'' under Mitigation and heads the other steps ''Post-Remediation Guidance'' (''operators should follow incident-response guidance appropriate for their deployment ... This may include credential rotation''). The clause also contradicts actions[1] and immediate_action, which tell every network-reachable VCO to review/validate. Fix: cut ''not steps for every upgrade''.'
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster
  claim_id: 8dabedc2b4
  url_or_quote: 'sit in the shared authentication subsystem: CVE-2026-40138 stems from improper validation of authentication data and CVE-2026-40139 from improper processing of authentication requests'
  summary: 'The NCSC-CH post this fire cites for the sentence (#/posts/12751) has none of ''authentication subsystem'', ''improper validation'' or ''improper processing''; those words are The Hacker News''s, and ''shared'' is on no cited page. Fix: split the sentence, cite THN for the root causes, drop ''shared''.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster
  claim_id: fbda627970
  url_or_quote: CVE-2026-40141 lets a low-privilege authenticated user reach resources beyond their authorization scope
  summary: 'THN: ''could allow an authenticated attacker with limited privileges to access unintended resources or data'' and ''exploitation, should it occur, is restricted to accounts with specific permissions''. Both bounds are dropped. Fix: ''could let an authenticated user with limited privileges, and specific permissions, reach ...''.'
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-07-10/m365-conditional-access-gaps-railway-lshiy-campaigns
  claim_id: 6c7c7729a1
  url_or_quote: Look for the policy gap in the Conditional Access configuration, not for a changed authentication method.
  summary: 'No cited page says authentication methods were unchanged or need no check; the section''s own basis is only that ''No source reports'' a change. Telling responders not to look for one is unsupported. Fix: delete '', not for a changed authentication method''.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-07-10/citrixbleed-2-dragonforce-iab-kill-chain-stac3725
  claim_id: 4060229ede
  url_or_quote: in the cases that progressed the operator used PsExec, Impacket and Mimikatz ... before deploying DragonForce ransomware, contained to a single host
  summary: 'Huntress: ''In cases that progressed, the operator used the backdoor admin to:'' lists the tooling, while DragonForce is only ''In the most progressed case we worked'' with encryption mitigated ''to the singular host''. The edit makes ransomware deployment plural and contradicts the entry''s own summary. Fix: split, e.g. ''... in the cases that progressed ...; in the most progressed case it then deployed DragonForce, contained to one host''.'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector
  claim_id: f3bd9804a8
  url_or_quote: No source shows that Retelit left its customers uninformed, as first published.
  summary: 'The cited page''s 6 August update: ''numerosi clienti riferiscono di aver scritto a Retelit per chiedere come mai non fosse arrivata alcuna comunicazione in seguito al data breach'', and the section''s next sentence says ''numerous customers later said that nothing had reached them''. Same text is the record summary. Fix: ''The accounts conflict: Retelit says it informed affected customers; numerous customers told IrpiMedia nothing had reached them.'''
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector
  claim_id: 6cce76108c
  url_or_quote: an Italian trade blog, which IrpiMedia credits as having "riportato la prima volta" the attack ([Bismark.it, 2026-07-12])
  summary: 'The crediting is on IrpiMedia (''riportato la prima volta dal blog di settore Bismark''); the citation that ends the sentence is Bismark.it, which cannot carry what IrpiMedia says. Low severity. Fix: cite IrpiMedia for the sentence (the Bismark link can stay beside it).'
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat
  claim_id: ca748c9ef6
  url_or_quote: 'Affected: ... FortiSwitchManager 7.0-7.2.6, and FortiSASE 25.1.a.2/25.2.b ([SOCRadar, 2026-09-08])'
  summary: 'SOCRadar never mentions FortiSASE (0 hits, extract and raw page); its affected list stops at FortiOS and FortiSwitchManager. The FortiSASE versions are on GHSA-mj8x-m8f5-x4w8 (''FortiSASE 25.2.b, FortiSASE 25.1.a.2''), already a source. Fix: cite it for the affected list.'
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat
  claim_id:
  - 7d544d32aa
  - f9ba655587
  - db33ecbeea
  url_or_quote: Clean an infected device before you rotate its credentials. / Check and clean the device first / first look for and remove an implant, then rotate
  summary: 'SOCRadar says an appliance with confirmed artifacts ''should be treated as compromised, rebuilt or restored from a known-good state, and followed by full credential rotation''; in-place cleaning is on no page, and the first sentence is covered by the Fortinet PSIRT, which says nothing about it. Fix: ''rebuild or restore an infected device, then rotate'', cite SOCRadar, and give the action its check (''diagnose sys process list | grep node'', ''fnsysctl ls -la /tmp/'').'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat
  claim_id: 21822336dd
  url_or_quote: 'title: unauthenticated CAPWAP heap overflow, exploited since July to install the PivotC2 RAT'
  summary: 'SOCRadar: ''Active exploitation has been observed since at least July 2026''. The rewritten title drops ''at least'' (the summary keeps it). Low severity. Fix: ''exploited since at least July''.'
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-07-26/rapid7-exposed-webdav-delivery-lab-cve-2025-33053-clickfix
  claim_id: 9636e440bb
  url_or_quote: 'event_date: 2026-07-20'
  summary: '(pre-existing) 2026-07-20 is The Hacker News''s date; the Rapid7 report, the primary, is dated 2026-07-17 (this fire corrected the source date but not event_date). Fix: set event_date 2026-07-17.'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector
  claim_id: 33c96a1896
  url_or_quote: As of 10 August 2026 Retelit's own press-release index carried no statement about the incident.
  summary: 'Uncited sentence rewritten by this fire. Fix: cite the press-release index, a source of the entry (https://www.retelit.it/it/stampa/comunicati-stampa).'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector
  claim_id: 63c94cef91
  url_or_quote: Retelit's reply also says that evidence compatible with an exfiltration of data has been observed.
  summary: 'Uncited: it follows the paragraph''s only citation. It also has no bearing on the correction. Fix: delete it, or cite IrpiMedia.'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector
  claim_id:
  - 7589c6f518
  - f93affe488
  url_or_quote: A second path reached public bodies through their own CERT. ... seven weeks after it happened.
  summary: 'The whole CERT paragraph (30 July, Cineca, Lepida, Infocamere, ''seven weeks'') carries no citation, and its sentences were rewritten by this fire. The facts are on IrpiMedia. Fix: add the IrpiMedia citation.'
- code: F5
  category: missing-citation
  class: uncited
  entry: 2026-07-10/m365-conditional-access-gaps-railway-lshiy-campaigns
  claim_id: 6597a65356
  url_or_quote: It compromised at least 78 accounts across 64 organisations; ... and two policies left in report-only mode.
  summary: 'Follows the paragraph''s last citation (The Hacker News) and carries none; the 78/64/55 figures and the policy gaps are Huntress''s (2026-07-09). Fix: cite Huntress at the end of the sentence.'
- code: F9
  category: surface-contradiction
  class: scope
  entry: 2026-12-27/cve-2026-152679-xwiki-guest-code-execution-wikimanager
  url_or_quote: 'summary: ''through two WikiManager pages'' vs Detection: ''JoinWiki, LeaveWiki and WikiActivityServiceCode pages'''
  summary: 'XWiki (GHSA-p7gw) says ''Two pages of WikiManager''; NCSC-CH names three (''JoinWiki, LeaveWiki, and WikiActivityServiceCode''). The entry only says ''XWiki counts two'', while the takeaway tells a reader to patch ''the two pages'' by hand. Fix: say NCSC names three and which the workaround covers per the linked commit, or say ''check all three''. sourcing_note should also say NCSC adds the page and parameter names and the programming-rights execution, not only the proof-of-concept status.'
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-27/cve-2026-152679-xwiki-guest-code-execution-wikimanager
  url_or_quote: actions[0] 'Find the XWiki servers that visitors without an account can reach and upgrade them' / Exposure 'whose pages a guest can reach'
  summary: 'No cited page says a login-only wiki is unaffected: CVSS is PR:N and affected runs from 5.3-milestone-2 with no such condition, so the action and Exposure line leave closed wikis, where a logged-in user can send the same request, unpatched. Fix: ''Upgrade every XWiki ... , guest-reachable ones first.'''
- code: F9
  category: surface-contradiction
  class: fix
  entry: 2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited
  url_or_quote: Arista wrote that it was still patching the Hosted and Dedicated ones
  summary: 'Advisory: ''Hosted and Dedicated versions of VCO are being actively patched''; Arista''s CNA record for CVE-2026-16812: they ''have already been patched in advance of this notice''. This fire replaced the latter with the former silently, and cves[] says ''affected and patched by Arista''. Fix: state both, or make cves[] and the section agree and say which source says what.'
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat
  url_or_quote: 'fixed: ''... no fixed FortiOS 6.4 build and no customer step for FortiSASE in the vendor advisory'''
  summary: 'The advisory has no FortiSASE row at all; Fortinet''s CNA record says ''Fortinet remediated this issue in FortiSASE version 25.2.c and hence customers do not need to perform any action'' (likewise 25.1.b). A FortiSASE customer cannot tell whether to act. Fix: replace with ''FortiSASE remediated in 25.1.b/25.2.c, no customer action (Fortinet CVE record https://www.cve.org/CVERecord?id=CVE-2025-25249)''.'
- code: F9
  category: surface-contradiction
  class: exploitation
  entry: 2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat
  url_or_quote: status exploited; affected 'FortiOS 7.0.0-7.0.17' beside the newly added Fortinet PSIRT source
  summary: 'The Fortinet PSIRT page this fire added prints ''Known Exploited | No'' (updated Feb 23, 2026) and lists no FortiOS 7.0 row, while the entry states exploitation (CISA KEV, SOCRadar) and 7.0 as affected. Neither difference is surfaced. Fix: one clause saying Fortinet''s own page still marks it not exploited and omits 7.0.'
- code: F16
  category: org-triage
  entry: 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster
  claim_id: 621a3b9143
  url_or_quote: 'priority: high'
  summary: (pre-existing) high on an unexploited flaw reachable only in a non-default authentication configuration, which check 13 names as F16; 'notable' fits unless exploitation is reported.
- code: F9
  category: surface-contradiction
  class: scope
  entry: 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster
  url_or_quote: 'cves[]/body: CVE-2026-40139 in ''RS/PRA'''
  summary: (pre-existing) NCSC-CH lists CVE-2026-40139 under Remote Support and PRA, while The Hacker News and BleepingComputer put it in Remote Support only; the entry does not surface the disagreement.
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-07-10/m365-conditional-access-gaps-railway-lshiy-campaigns
  claim_id: e6db2d8f57
  url_or_quote: 'actions[2]: Hunt sign-in logs for successful ROPC/legacy-auth authentications ... not tied to a genuine input-constrained device.'
  summary: '(pre-existing) Restates the Triage line''s discriminators (ROPC sign-in without MFA; device-code completion from a non-input-constrained device) as an open-ended hunt. Fix: drop actions[2].'
- code: F11
  category: editorial-advisory
  entry: 2026-08-10/retelit-qilin-italian-telco-cloud-operator-public-sector
  url_or_quote: A customer checks its own inbox and contract contact for a June notice before it concludes that none was sent.
  summary: 'Changes little for a responder and reads as a gloss on the dispute. Fix: cut it, or say ''Retelit customers: search for a June notice and ask your contract contact''.'
- code: F11
  category: editorial-advisory
  entry: 2026-07-10/m365-conditional-access-gaps-railway-lshiy-campaigns
  url_or_quote: No source reports that the attackers changed a tenant's MFA settings, so the mapping to MFA modification is withdrawn.
  summary: 'Technique-mapping narration and a repeat of the scoping gaps already in the body; the record summary also omits the removal of Continuous Access Evaluation. Fix: make the record internal, or state only what a responder does differently.'
- code: F11
  category: editorial-advisory
  entry: 2026-09-10/cve-2025-25249-fortinet-fortios-capwap-pivotc2-rat
  url_or_quote: 'record summary and headline: ''months-old'''
  summary: 'The record summary is narrower than its section (omits the workaround, the missing 6.4 fix and the clean-first advice), and the headline uses an age (''months-old'') where check 8 wants a date. Fix: widen the summary or narrow the section; write ''flaw patched in January''.'
- code: F11
  category: editorial-advisory
  entry: 2026-07-28/cve-2026-16812-arista-velocloud-orchestrator-exploited
  url_or_quote: record summary (Arista, 2026-12-27T15:15:54Z)
  summary: 'Narrower than its section: it does not state the change to the rotation/review guidance (''not steps for every upgrade''), which is the part a responder acts on. Fix: state it or drop it from the section.'
- code: F11
  category: editorial-advisory
  entry: 2026-07-08/beyondtrust-rs-pra-preauth-bypass-cve-2026-40138-cluster
  url_or_quote: 'record summary: ''The two bypasses work only where a specific, non-default authentication configuration is enabled, and BeyondTrust has not said which one.'''
  summary: 'Restates what the entry already said and omits the actual correction: the SAML/OIDC link was a guess and must not be used to rule a deployment out. Fix: say that in the summary.'
```

## Retro

The extract drops IrpiMedia's update and right-of-reply boxes; only the raw .url.txt has them, which cost a second read per Retelit claim.
Changed-section rows do not mark which words this fire changed; settling pre-existing versus new took the review diff for each entry.
Cheaper next pass: have the scope pages block name a cached vendor CSAF or CNA record beside the advisory, since two findings came only from those.

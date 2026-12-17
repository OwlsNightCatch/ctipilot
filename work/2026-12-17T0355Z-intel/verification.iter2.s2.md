**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-17T05:19:50Z · ended_at=2026-12-17T05:24:52Z · duration_seconds=302

## Verification report: 2026-12-17T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- 16 (F4 SAML2 Detection absence claim): confirmed fixed. Detection now cites watchTowr's SAML POST, metadata, privileged-logon, new-user and role checks, and keeps only 'no cited source names a Gateway indicator', which the cited Onapsis pages bear out.
- 17 (F8 watchTowr detail): confirmed fixed. Exposure carries the Assertion Consumer Service / ICF endpoint, Detection and actions[0] carry the log checks, and the section carries the preserve-logs step and the existing-user prerequisite. One residual ordering point on actions[0] (low confidence F18).
- 18 (F3 gw/acl_mode_proxy modality): confirmed fixed. Summary reads 'on most kernel releases', body reads 'on most releases', matching Onapsis.
- 19 (F14 ProxyGate 'each kernel release'): ProxyGate paragraph confirmed fixed ('the kernel releases that need a new kernel'). The same edit pass left the ICM2SHELL sentence reading 'Onapsis lists the fixed patch level of each kernel release' and dropped the out-of-maintenance caveat: new F14 on 835df02ce9, related F3 on actions[1].
- 20 (F3 CCCS date label): confirmed fixed. Label, sources[].date and evidence entry read 2026-11-10 and the clause names Update 1 of 2026-12-16 (page: Date November 10, Updated December 16).
- 21 (F16 priority, declined): re-read, kept as (low confidence) advisory F16.
- 24 (F11 record summary): the Onapsis clause is gone; one remaining clause the section does not state is raised as low-confidence F11.
- 52 (F4 communique attribution): confirmed fixed; sourcing_note now says the text was not found and the body attributes the press release to Le Matin and the protective-measures statement to Radio LFM.
- 53 and 54 (F3 shutdown wording): entry body and summary confirmed fixed (protective measures, no 'offline'). The registry summary still says 'taken offline as a protective measure': new F3 on 58bad3bad5.
- 55 (F11 title vs summary): confirmed aligned; title says disrupted, headline and summary attribute the disruption to protective measures and to tl's containment claim.
- 56 (F11 ot-ics tag, declined): accepted, no new finding.
- 57 (F4 ATS label): confirmed fixed; Le Matin carries no agency label, Radio LFM (ATS) matches the page's 'Source : ats' and 'Keystone ATS' author.

### F3 Citation does not support the claim

#2 · 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows · claim 3055264ef2 · "to every Web Dispatcher and every ABAP application server (kernel 7.40 or higher, including the Web Dispatcher embedded in SAP HANA XS) to at least the fixed patch levels Onapsis lists"
  On the ICM2SHELL page 'Note that for 7.93 a higher patch level does not always mean a fixed one: PL 419, for example, is still affected. Only the updated PL 401 Stack Kernel, PL 402 (once released) and PL 420 or higher include the fix', so 'at least the fixed patch levels' is wrong for 7.93. The page also lists no fixed level for kernels 7.40 to 7.49, 7.73, 7.81, 7.85 and 7.89, which 'may not receive a fix' and 'must be upgraded to a supported downward-compatible kernel', yet the action scopes 'kernel 7.40 or higher' to those levels. Reword to 'to a fixed patch level Onapsis lists (for 7.93 the updated PL 401 stack kernel or PL 420 and higher), and move kernels out of maintenance to a supported kernel'.
  class: fix

#3 · 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack · claim 58bad3bad5 · "the website, app and customer service were taken offline as a protective measure and tl says the threat is contained, with no vector or actor published (Le Matin, 2026-12-16)."
  This registry summary (entities/registry.yaml, key incident:transports-publics-lausannois-cyberattack-2026-12) still carries the wording the entry body dropped after iteration 1. No cited page says anything was taken offline: Le Matin says 'Ces perturbations résultent de mesures de protection prises à la suite de la cyberattaque', 20 Minutes says 'Ce sont toutefois ces mesures de protection qui perturbent encore plusieurs services ce mercredi', Radio LFM says 'Cette situation est due à des mesures de protection'. The cited Le Matin page also names neither the app, customer service nor the 'contenue' statement; those are on 20 Minutes ('Le site internet, l'application TL, le service client ainsi que l'information en temps réel restent notamment affectés'; 'La menace est désormais contenue'). Reword to 'the website, app and customer service were still affected by protective measures tl took, and tl says the threat is contained (20 Minutes, 2026-12-16)'.
  class: attribution

### F11 Editorial / less-is-more flags

#6 · 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows · claim ba4e2b6fa2 · "so the earlier statement that no source reports exploitation no longer holds"
  (low confidence) The 2026-12-17 section says what CISA, CCCS and watchTowr state but never mentions an earlier statement that no source reports exploitation, so the record summary states more than its section (check 10d). Cut the clause, or put the supersession in the section as a neutral current fact.

### F14 Quantifier without source

#1 · 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows · claim 835df02ce9 · "It affects ABAP systems on kernel 7.40 or higher and every Web Dispatcher; AS Java alone and kernel 7.22 are not affected. Onapsis lists the fixed patch level of each kernel release"
  https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/ lists fixed patch levels only for 7.53, 7.54, 7.77, 7.93, 9.16, 9.18 and 9.20 (plus the HANA XS rows), and says 'Kernel releases that are no longer under maintenance (7.40, 7.41, 7.42, 7.45, 7.49, 7.73, 7.81, 7.85 and 7.89) are also affected and may not receive a fix. They must be upgraded to a supported downward-compatible kernel'. After 'kernel 7.40 or higher', 'each kernel release' says every affected release has a listed fixed level, and the previous wording's out-of-maintenance caveat was dropped by this fire's iteration-1 edit. Write 'for the maintained kernel releases (7.53 to 9.20)' and restore that kernels out of maintenance may get no fix and must move to a supported kernel.
  class: scope

### F16 Org-triage or priority miscalibration

#4 · 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows · claim 3251065dff · "priority: high"
  (low confidence) Carried over from iteration 1 (declined there on the ground that an ERP application server is not edge, mail, identity or management infrastructure). CVE-2026-120017 is in KEV (added 2026-12-16, per the cisa-kev call), is an unauthenticated network-reachable SAML logon bypass that lets the attacker act as any user including privileged accounts, and watchTowr (https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/) says the server 'often handles employee, partner, and supplier logons through single sign-on' and 'Reports note that many such systems are internet-facing'. The authentication layer is the flaw, which reads as identity-facing infrastructure under the check 13 pattern, and exploitation was first reported in the window, so critical may be the right grade; exposure in this constituency is not evidenced, hence advisory only.

### F18 Action-item discipline

#5 · 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows · claim 8cd3ca7e10 · "Apply SAP Security Note 3849308 now to every ABAP system that runs the SAML2 service provider, because CISA lists CVE-2026-120017 as exploited, and, after preserving its audit logs, check each for logons by DDIC, SAP* or other privileged accounts"
  (low confidence) watchTowr's own order is 'Preserve audit logs and other system records from affected systems before making changes', then check, then 'Apply SAP Security Note 3849308'. The action leads with 'Apply ... now' and puts the log preservation after it, so a reader following the text order patches before preserving logs. Reorder to preserve the audit logs, apply the note, then check the listed accounts and changes.
  class: actions

### Verdict

NEEDS_FIXES (truth: 3, editorial: 0, advisory: 3)

Coverage: no missed angle found
Claims: 37 in scope, 37 with a verdict row (F14 1, F16 1, F18 1, F3 2, ok 32)

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows
  claim_id: "835df02ce9"
  url_or_quote: |-
    It affects ABAP systems on kernel 7.40 or higher and every Web Dispatcher; AS Java alone and kernel 7.22 are not affected. Onapsis lists the fixed patch level of each kernel release
  summary: |-
    https://onapsis.com/blog/icm2shell-cve-2026-76964-cve-2026-89126-sap-netweaver-web-dispatcher-threat-advisory/ lists fixed patch levels only for 7.53, 7.54, 7.77, 7.93, 9.16, 9.18 and 9.20 (plus the HANA XS rows), and says 'Kernel releases that are no longer under maintenance (7.40, 7.41, 7.42, 7.45, 7.49, 7.73, 7.81, 7.85 and 7.89) are also affected and may not receive a fix. They must be upgraded to a supported downward-compatible kernel'. After 'kernel 7.40 or higher', 'each kernel release' says every affected release has a listed fixed level, and the previous wording's out-of-maintenance caveat was dropped by this fire's iteration-1 edit. Write 'for the maintained kernel releases (7.53 to 9.20)' and restore that kernels out of maintenance may get no fix and must move to a supported kernel.
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows
  claim_id: "3055264ef2"
  url_or_quote: |-
    to every Web Dispatcher and every ABAP application server (kernel 7.40 or higher, including the Web Dispatcher embedded in SAP HANA XS) to at least the fixed patch levels Onapsis lists
  summary: |-
    On the ICM2SHELL page 'Note that for 7.93 a higher patch level does not always mean a fixed one: PL 419, for example, is still affected. Only the updated PL 401 Stack Kernel, PL 402 (once released) and PL 420 or higher include the fix', so 'at least the fixed patch levels' is wrong for 7.93. The page also lists no fixed level for kernels 7.40 to 7.49, 7.73, 7.81, 7.85 and 7.89, which 'may not receive a fix' and 'must be upgraded to a supported downward-compatible kernel', yet the action scopes 'kernel 7.40 or higher' to those levels. Reword to 'to a fixed patch level Onapsis lists (for 7.93 the updated PL 401 stack kernel or PL 420 and higher), and move kernels out of maintenance to a supported kernel'.
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-17/lausanne-public-transport-operator-tl-confirms-a-cyberattack
  claim_id: "58bad3bad5"
  url_or_quote: |-
    the website, app and customer service were taken offline as a protective measure and tl says the threat is contained, with no vector or actor published (Le Matin, 2026-12-16).
  summary: |-
    This registry summary (entities/registry.yaml, key incident:transports-publics-lausannois-cyberattack-2026-12) still carries the wording the entry body dropped after iteration 1. No cited page says anything was taken offline: Le Matin says 'Ces perturbations résultent de mesures de protection prises à la suite de la cyberattaque', 20 Minutes says 'Ce sont toutefois ces mesures de protection qui perturbent encore plusieurs services ce mercredi', Radio LFM says 'Cette situation est due à des mesures de protection'. The cited Le Matin page also names neither the app, customer service nor the 'contenue' statement; those are on 20 Minutes ('Le site internet, l'application TL, le service client ainsi que l'information en temps réel restent notamment affectés'; 'La menace est désormais contenue'). Reword to 'the website, app and customer service were still affected by protective measures tl took, and tl says the threat is contained (20 Minutes, 2026-12-16)'.
- code: F16
  category: org-triage
  entry: 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows
  claim_id: "3251065dff"
  url_or_quote: |-
    priority: high
  summary: |-
    (low confidence) Carried over from iteration 1 (declined there on the ground that an ERP application server is not edge, mail, identity or management infrastructure). CVE-2026-120017 is in KEV (added 2026-12-16, per the cisa-kev call), is an unauthenticated network-reachable SAML logon bypass that lets the attacker act as any user including privileged accounts, and watchTowr (https://watchtowr.com/intelligence/sap-netweaver-as-abap-and-platform-cve-2026-120017-faq/) says the server 'often handles employee, partner, and supplier logons through single sign-on' and 'Reports note that many such systems are internet-facing'. The authentication layer is the flaw, which reads as identity-facing infrastructure under the check 13 pattern, and exploitation was first reported in the window, so critical may be the right grade; exposure in this constituency is not evidenced, hence advisory only.
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows
  claim_id: "8cd3ca7e10"
  url_or_quote: |-
    Apply SAP Security Note 3849308 now to every ABAP system that runs the SAML2 service provider, because CISA lists CVE-2026-120017 as exploited, and, after preserving its audit logs, check each for logons by DDIC, SAP* or other privileged accounts
  summary: |-
    (low confidence) watchTowr's own order is 'Preserve audit logs and other system records from affected systems before making changes', then check, then 'Apply SAP Security Note 3849308'. The action leads with 'Apply ... now' and puts the log preservation after it, so a reader following the text order patches before preserving logs. Reorder to preserve the audit logs, apply the note, then check the listed accounts and changes.
- code: F11
  category: editorial-advisory
  entry: 2026-11-10/sap-november-2026-cna-records-four-unauth-cvss-10-rows
  claim_id: "ba4e2b6fa2"
  url_or_quote: |-
    so the earlier statement that no source reports exploitation no longer holds
  summary: |-
    (low confidence) The 2026-12-17 section says what CISA, CCCS and watchTowr state but never mentions an earlier statement that no source reports exploitation, so the record summary states more than its section (check 10d). Cut the clause, or put the supersession in the section as a neutral current fact.
```

## Retro

The scope's passages for the SAP claims pointed at the right pages but cut mid-sentence, so each Onapsis and watchTowr page was read whole once, which was cheaper than per-claim greps.
A registry summary claim carries no body of its own, so its cited page had to be inferred from the entry; the ledger row could name the registry file and line.

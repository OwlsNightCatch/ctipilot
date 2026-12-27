**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-27T04:58:04Z · ended_at=2026-12-27T05:06:48Z · duration_seconds=524

## Verification report: 2026-12-27T0355Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#1 · 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be · claim c1965ca61a · "A later FAQ on the same page says initial root-cause analysis points to a previously unknown zero-day ... ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB))"
  Undated publisher revision. The FAQ is a second update on the page, stamped reported_at 2026-12-27T03:00Z in the page's JSON (the first notice is 2026-12-25T01:00Z), yet the clause says only 'A later FAQ' under a 25 December citation. Fix: name it, e.g. 'ZeroTier's FAQ update of 27 December says ...'; keep the citation date.
  class: revision

#2 · 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be · claim a16cc8d78f · "## Update section: 'A later FAQ on the same page also points, in initial analysis, to a previously unknown zero-day in the Legacy Central codebase, now patched'"
  Same undated revision in this fire's section. The self-hosted statement in the sentence before it comes from the same 27 December FAQ update (PAFJ5FI) and reads as if it were in the 25 December notice. Fix: 'ZeroTier's FAQ update of 27 December says networks on self-hosted controllers are unaffected ... It also points, in initial analysis, to ...'.
  class: revision

#3 · 2026-12-27/freshworks-intruder-reached-freshdesk-production-databases · claim fbba062f12 · "Data that may have been accessed and copied is primarily support ticket subjects and bodies, in some cases with their conversations, plus customer data and authentication-related information."
  The FAQ names two categories: '1. Credential and secret exposure: Customer data and authentication-related information' and '2. Customer content exposure: Primarily support ticket subjects, bodies, and, in some cases, associated conversations.' 'Primarily' belongs to category 2 only; the entry applies it to all accessed data and pushes credential exposure to a 'plus'. Fix: 'Two kinds of data may have been accessed and copied: customer data and authentication-related information, and customer content, primarily ticket subjects and bodies, in some cases with conversations.'
  class: scope

### F4 Unsupported / hallucinated facts

#4 · runs/2026-12-27/2026-12-27T0355Z-intel · "borderline-drop: Apinizer API gateway CVE-2026-160189, CVE-2026-160190 and CVE-2026-160191 — the CNA records name authentication bypass only, with no mechanism, proof of concept, exploitation or vendor note"
  False. The TR-CERT CNA records name the mechanism of each: -160189 'Improper verification of cryptographic signature', -160190 'Missing authentication for critical function' (title: Cache Module), -160191 'Use of hard-coded cryptographic key' (title: API Gateway Manager), each with fixed version 'before 2027.01.02'. The note's own link EUVD-2026-167460 reads 'Use of hard-coded cryptographic key vulnerability in PruvaSoft Apinizer API GW allows Authentication Bypass'. Fix: e.g. 'the CNA records name a weakness class each (signature verification, missing authentication, hard-coded key) and a fixed version 2027.01.02, with no proof of concept, exploitation or vendor note'.
  class: scope

### F8 Needs more research

#5 · 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no · "summary: 'CSIRT Italia reports active exploitation of CVE-2026-126983, a nonce-reuse flaw in SMB 3.1.1 AES-GMAC signing. Windows has no update as of 27 December; apply Microsoft's mitigations.'"
  Dropped condition. This fire's rewrite removed the one limit on who can exploit it (the previous summary said 'an attacker intercepting the traffic could forge ...'); a reader now sees an actively exploited, unpatched SMB flaw with no hint that the attacker must be on-path. MSRC: 'An attacker who can intercept a victim's SMB traffic ... could forge validly signed SMB requests and responses'. Fix, in place of 'a nonce-reuse flaw in SMB 3.1.1 AES-GMAC signing': 'an SMB 3.1.1 AES-GMAC signing flaw that could let an on-path attacker forge signed traffic'.
  class: scope

#6 · 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no · "actions[0]: 'Windows: enforce SMB encryption on servers (...) and clients (RequireEncryption), ... elsewhere removing AES-GMAC ... also works, after a reboot.'"
  Dropped condition on the primary mitigation: enforced encryption does not protect sessions already open. MSRC ADV260003: 'The change takes effect immediately; however, a reboot is recommended to protect sessions established before the change.' The action names a reboot only for the AES-GMAC removal, so encryption reads as complete at once, under active exploitation. Fix: after 'clients (RequireEncryption)' add 'and reboot to cover sessions already open'.
  class: actions

### F11 Editorial / less-is-more flags

#7 · 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no · "CSIRT Italia reports active exploitation and names no actor or victim (translated from Italian)"
  The '(translated from Italian)' tag is on a paraphrase, not a quotation, and covers 'names no actor or victim', which is the composer's observation, not something CSIRT Italia wrote. It appears in the body, the Update section and the record summary. Fix: delete the parenthesis in all three.
  class: attribution

#8 · 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no · "updates[0].summary: 'CSIRT Italia reports active exploitation of CVE-2026-126983 and names no actor or victim (translated from Italian).'"
  The record summary states less than its section: it omits that Microsoft's advisory, read on 27 December, still marks the flaw 'Exploited: No' and lists no Windows update. Fix: add that clause to the summary.

#9 · 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be · "updates[0].summary: 'ZeroTier says networks on self-hosted controllers are unaffected, because it never held their keys.'"
  The record summary omits the other delta of the section (initial analysis points to a zero-day in Legacy Central, now patched), which also drove the new zero-day tag and T1190. Fix: add that sentence to the summary.

### Verdict

NEEDS_FIXES (truth: 4, editorial: 2, advisory: 3)

Coverage: no missed angle found (Valais, RailAway, Basel-Landschaft, BACS holiday advice and the recent KEV additions are covered; the dropped items carry stated reasons)
Claims: 43 in scope, 43 with a verdict row (F3 3, ok 40)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be
  claim_id: "c1965ca61a"
  url_or_quote: "A later FAQ on the same page says initial root-cause analysis points to a previously unknown zero-day ... ([ZeroTier, 2026-12-25](https://status.zerotier.com/api/posts/PEAUZTB))"
  summary: "Undated publisher revision. The FAQ is a second update on the page, stamped reported_at 2026-12-27T03:00Z in the page's JSON (the first notice is 2026-12-25T01:00Z), yet the clause says only 'A later FAQ' under a 25 December citation. Fix: name it, e.g. 'ZeroTier's FAQ update of 27 December says ...'; keep the citation date."
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be
  claim_id: "a16cc8d78f"
  url_or_quote: "## Update section: 'A later FAQ on the same page also points, in initial analysis, to a previously unknown zero-day in the Legacy Central codebase, now patched'"
  summary: "Same undated revision in this fire's section. The self-hosted statement in the sentence before it comes from the same 27 December FAQ update (PAFJ5FI) and reads as if it were in the 25 December notice. Fix: 'ZeroTier's FAQ update of 27 December says networks on self-hosted controllers are unaffected ... It also points, in initial analysis, to ...'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-27/freshworks-intruder-reached-freshdesk-production-databases
  claim_id: "fbba062f12"
  url_or_quote: "Data that may have been accessed and copied is primarily support ticket subjects and bodies, in some cases with their conversations, plus customer data and authentication-related information."
  summary: "The FAQ names two categories: '1. Credential and secret exposure: Customer data and authentication-related information' and '2. Customer content exposure: Primarily support ticket subjects, bodies, and, in some cases, associated conversations.' 'Primarily' belongs to category 2 only; the entry applies it to all accessed data and pushes credential exposure to a 'plus'. Fix: 'Two kinds of data may have been accessed and copied: customer data and authentication-related information, and customer content, primarily ticket subjects and bodies, in some cases with conversations.'"
- code: F4
  category: hallucinated-fact
  class: scope
  entry: runs/2026-12-27/2026-12-27T0355Z-intel
  url_or_quote: "borderline-drop: Apinizer API gateway CVE-2026-160189, CVE-2026-160190 and CVE-2026-160191 — the CNA records name authentication bypass only, with no mechanism, proof of concept, exploitation or vendor note"
  summary: "False. The TR-CERT CNA records name the mechanism of each: -160189 'Improper verification of cryptographic signature', -160190 'Missing authentication for critical function' (title: Cache Module), -160191 'Use of hard-coded cryptographic key' (title: API Gateway Manager), each with fixed version 'before 2027.01.02'. The note's own link EUVD-2026-167460 reads 'Use of hard-coded cryptographic key vulnerability in PruvaSoft Apinizer API GW allows Authentication Bypass'. Fix: e.g. 'the CNA records name a weakness class each (signature verification, missing authentication, hard-coded key) and a fixed version 2027.01.02, with no proof of concept, exploitation or vendor note'."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no
  url_or_quote: "summary: 'CSIRT Italia reports active exploitation of CVE-2026-126983, a nonce-reuse flaw in SMB 3.1.1 AES-GMAC signing. Windows has no update as of 27 December; apply Microsoft's mitigations.'"
  summary: "Dropped condition. This fire's rewrite removed the one limit on who can exploit it (the previous summary said 'an attacker intercepting the traffic could forge ...'); a reader now sees an actively exploited, unpatched SMB flaw with no hint that the attacker must be on-path. MSRC: 'An attacker who can intercept a victim's SMB traffic ... could forge validly signed SMB requests and responses'. Fix, in place of 'a nonce-reuse flaw in SMB 3.1.1 AES-GMAC signing': 'an SMB 3.1.1 AES-GMAC signing flaw that could let an on-path attacker forge signed traffic'."
- code: F8
  category: needs-more-research
  class: actions
  entry: 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no
  url_or_quote: "actions[0]: 'Windows: enforce SMB encryption on servers (...) and clients (RequireEncryption), ... elsewhere removing AES-GMAC ... also works, after a reboot.'"
  summary: "Dropped condition on the primary mitigation: enforced encryption does not protect sessions already open. MSRC ADV260003: 'The change takes effect immediately; however, a reboot is recommended to protect sessions established before the change.' The action names a reboot only for the AES-GMAC removal, so encryption reads as complete at once, under active exploitation. Fix: after 'clients (RequireEncryption)' add 'and reboot to cover sessions already open'."
- code: F11
  category: editorial-advisory
  class: attribution
  entry: 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no
  url_or_quote: "CSIRT Italia reports active exploitation and names no actor or victim (translated from Italian)"
  summary: "The '(translated from Italian)' tag is on a paraphrase, not a quotation, and covers 'names no actor or victim', which is the composer's observation, not something CSIRT Italia wrote. It appears in the body, the Update section and the record summary. Fix: delete the parenthesis in all three."
- code: F11
  category: editorial-advisory
  entry: 2026-12-25/cve-2026-126983-windows-smb-signing-nonce-reuse-with-no
  url_or_quote: "updates[0].summary: 'CSIRT Italia reports active exploitation of CVE-2026-126983 and names no actor or victim (translated from Italian).'"
  summary: "The record summary states less than its section: it omits that Microsoft's advisory, read on 27 December, still marks the flaw 'Exploited: No' and lists no Windows update. Fix: add that clause to the summary."
- code: F11
  category: editorial-advisory
  entry: 2026-12-26/zerotier-unauthorised-access-hosted-controller-keys-may-be
  url_or_quote: "updates[0].summary: 'ZeroTier says networks on self-hosted controllers are unaffected, because it never held their keys.'"
  summary: "The record summary omits the other delta of the section (initial analysis points to a zero-day in Legacy Central, now patched), which also drove the new zero-day tag and T1190. Fix: add that sentence to the summary."
```

## Retro

The ZeroTier FAQ's own timestamp sits only in the raw status-page JSON (reported_at); printing per-update dates in the scope pages: block would have made the revision-date check a one-line read.
The brief's PingIDM patch-available question was sent to every shard although only s3 holds that entry; it is not assessed here.
none further

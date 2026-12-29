**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:56:44Z · ended_at=2026-12-29T06:01:52Z · duration_seconds=308

## Verification report: 2026-12-29T0355Z-intel (iter4.s2, role post-fix)

### Deltas

- #3 (Citrix SOAP Fault log check): confirmed fixed; actions[2] and the Detection line say the check needs logs that keep request bodies, and the KEV row carries the crafted SOAP fault message.
- #6 (W3C main analysis dating): confirmed fixed; 'A later update to the post says' stands before the 26 December statement, which the post carries.
- #7 (W3C change kind 'exploited'): declined by the main agent for a tool constraint (advisory); the change line's facts are supported and claim no new exploitation, not re-raised.
- #8 (Citrix 'An attacker'): confirmed fixed; matches the notice.
- #11 (XWiki 18.5 to 18.9): confirmed fixed; WZ-IT says all fixes are included from 18.7.0 on those versions.
- #13 (PaperCut actions[2] qualifiers): confirmed fixed; 'unexpected .jar files' and 'a clean backup from before the suspicious behaviour' match the bulletin.

### F3 Citation does not support the claim

#1 · 2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed · claim 8defaf3cf0 · "A targeted attack on an external service provider of the Berikon electricity utility took e-mail directories with subject lines, user accounts with contact details and invoice data"
  The paragraph cites only https://www.berikon.ch/_rte/information/3100099, and that update does not say the attack was targeted: it speaks of "den Cyberangriff auf den IT-Dienstleister" (its only "gezielt" is "gezielte Betrugsversuche", about later fraud). "Targeted" is on the 23 December notice https://www.berikon.ch/_rte/information/3099892 ("Opfer eines gezielten Cyberangriffs"), already in sources. Fix: end the first sentence with [Gemeinde Berikon, 2026-12-23] for that notice, which carries the same list of taken data, or drop "targeted" from the sentence.

### F11 Editorial / less-is-more flags

#2 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · claim a06446f8c3 · "for the 29 December bulletin's signs (new or look-alike accounts, changed administrator rights"
  The bulletin (https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/) does not list "new" accounts as a sign: "Unfamiliar accounts, names that mimic an administrator's, accounts created and quickly deleted, or unexpected changes to administrator rights." With card self-registration, new accounts are normal (the entry's own Triage line). Fix: "unfamiliar or look-alike accounts".
  class: modality

#3 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · "An update to W3C's post says it discovered a secondary intrusion of smaller scope on 26 December and has temporarily disabled more public services, publication tools among them, expecting to reopen them in early January."
  The record summary of 2026-12-29T04:46:00Z states less than its section, which also says the flaw W3C says its attacker used now has CVE-2026-161211, rated critical and fixed in 26.12.22 (the reason title and cves changed). Fix: add to the record summary "The validator flaw now has CVE-2026-161211, rated critical and fixed in 26.12.22."

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 2)

Coverage: not this shard's check (runs on s1)
Claims: 38 in scope, 38 with a verdict row (F3 1, ok 37)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  entry: 2026-12-29/ew-berikon-attack-on-an-external-service-provider-exposed
  claim_id: "8defaf3cf0"
  url_or_quote: "A targeted attack on an external service provider of the Berikon electricity utility took e-mail directories with subject lines, user accounts with contact details and invoice data"
  summary: 'The paragraph cites only https://www.berikon.ch/_rte/information/3100099, and that update does not say the attack was targeted: it speaks of "den Cyberangriff auf den IT-Dienstleister" (its only "gezielt" is "gezielte Betrugsversuche", about later fraud). "Targeted" is on the 23 December notice https://www.berikon.ch/_rte/information/3099892 ("Opfer eines gezielten Cyberangriffs"), already in sources. Fix: end the first sentence with [Gemeinde Berikon, 2026-12-23] for that notice, which carries the same list of taken data, or drop "targeted" from the sentence.'
- code: F11
  category: editorial-advisory
  class: modality
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  claim_id: "a06446f8c3"
  url_or_quote: "for the 29 December bulletin's signs (new or look-alike accounts, changed administrator rights"
  summary: 'The bulletin (https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/) does not list "new" accounts as a sign: "Unfamiliar accounts, names that mimic an administrator''s, accounts created and quickly deleted, or unexpected changes to administrator rights." With card self-registration, new accounts are normal (the entry''s own Triage line). Fix: "unfamiliar or look-alike accounts".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  url_or_quote: "An update to W3C's post says it discovered a secondary intrusion of smaller scope on 26 December and has temporarily disabled more public services, publication tools among them, expecting to reopen them in early January."
  summary: 'The record summary of 2026-12-29T04:46:00Z states less than its section, which also says the flaw W3C says its attacker used now has CVE-2026-161211, rated critical and fixed in 26.12.22 (the reason title and cves changed). Fix: add to the record summary "The validator flaw now has CVE-2026-161211, rated critical and fixed in 26.12.22."'
```

## Retro

The Citrix notice answers 403 to every transport; its text sits only inside a cached RSS file that the scope's pages block does not name (body: null).
Naming the cached feed file as that page's body in the scope file would save the search.

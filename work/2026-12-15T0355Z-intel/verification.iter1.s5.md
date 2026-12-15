**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-15T04:48:40Z · ended_at=2026-12-15T04:52:05Z · duration_seconds=205

## Verification report: 2026-12-15T0355Z-intel (iter1.s5, role first)

### F3 Citation does not support the claim

#2 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim cee0a0af04 · "the minister said the internal network was destroyed and that rebuilding it may take weeks"
  Record summary attributes the destruction to the minister. Deník.cz (ČTK) narrates it in its own voice: 'Kyberútok ochromil o víkendu například Portál občana a zlikvidoval vnitřní síť resortu'; only the weeks-long rebuild is the minister's ('Ministr večer zopakoval, že náprava a výstavba nové vnitřní sítě ministerstva mohou trvat týdny'). The section itself attributes it correctly to ČTK, so the summary does not state what the section states. Reword: ČTK reported the internal network was destroyed, and the minister said rebuilding it may take weeks.
  class: attribution

#3 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim 2556b85660 · "Metnar said it cannot yet be confirmed whether the attack came from the direction of China or Russia"
  Deník.cz says 'nelze zatím potvrdit, zda útok přišel ze směru například Číny či Ruska' (for example China or Russia). The entry drops 'for example' and so presents China and Russia as the two candidate directions. Add 'for example' (or 'such as').
  class: scope

#4 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim ec110e6982 · "the deputy minister names an outside party's application and an account last active in August 2025 in this attack"
  (low confidence) forum24/ČTK says 'Adresa účtu, ze kterého byl útok aktivován, pochází z roku 2014 a naposled byla aktivní v srpnu 2025'; the feminine 'byla' agrees with 'adresa', so it is the address of the account that was last active, as the section's own wording has it ('the address of the account ... dates from 2014 and was last active in August 2025'). The Defender takeaway (and the Detection line's 'accounts dormant for months') turn this into an account last active in August 2025. Keep 'the address of the account' in the action sentence.
  class: attribution

#5 · 2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign · claim f4558068ee · "**Triage:** benign authenticator enrolments come from the user's own device and address; the signal is an enrolment seconds after a sign-in whose MFA came from a datacenter address"
  (low confidence) The cited Huntress page states no baseline for benign enrolments; it gives the signal as 'a new authenticator ... registered within a minute or two of a My Sign-Ins sign-in from a datacenter address'. The first clause is the entry's own inference cited to Huntress. The page also warns that 'Cloudflare WARP and several commercial VPN exits' carry 'thousands of legitimate users', so a datacenter-sourced MFA alone is not a clean discriminator (VPN/VDI users are the lookalike). Either drop the unsourced first clause or name the VPN/VDI lookalike.
  class: scope

### F4 Unsupported / hallucinated facts

#1 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim 79a6d57565 · "**Detection:** The sources describe no attacker behaviour beyond the shutdown."
  The sentence is false against the entry's own cited sources and its own next sentence. BleepingComputer (cited in the first body paragraph) says 'the incident involved an unusually high volume of operations' (the body repeats it); forum24/ČTK (cited in the same Detection line) reports the attack came 'přes aplikaci odborového svazu' and was 'aktivován' from an account whose address dates from 2014. The update removed 'and an unusually high volume of operations' from the line but kept the flat 'no attacker behaviour', which the new section now disproves. Narrow it to say the sources give no technical account (tooling, on-host or log-level behaviour) and name the reported access route.
  class: uncited

### F11 Editorial / less-is-more flags

#7 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · "techniques: [T1190]"
  (low confidence) The new section says 'The sources do not say whether the application was exploited through a flaw or reached with valid credentials'; T1190 now rests only on Deník N's unconfirmed single-source flaw claim, which the sourcing note calls unconfirmed. Consider whether T1190 still belongs or the entry should state it rests on that unconfirmed report.

### F14 Quantifier without source

#6 · 2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign · claim 4b5e078128 · "The lasting controls Huntress names are phishing-resistant authentication and a Conditional Access policy on the "Register security information" user action"
  (low confidence) Huntress says 'the best defenses are phishing-resistant authentication and detections built on behavior, not IP reputation', and its Harden list also names restricting OAuth app consent and requiring compliant devices; the page never calls any control 'lasting' and does not single these two out. 'The lasting controls Huntress names are' reads as exclusive and as Huntress's own label. Say 'Huntress also lists' or quote its 'best defenses' wording.
  class: scope

### Verdict

NEEDS_FIXES (truth: 3, editorial: 0, advisory: 4)

Coverage: no missed angle found (shard s5 only: whole-run checks 19 and 20 belong to s1). The Czech update is a genuine delta: it names the vector the earlier drop decision said would reopen the entry.
Claims: 34 in scope, 34 with a verdict row (F14 1, F3 4, F4 1, ok 28)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: uncited
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: "79a6d57565"
  url_or_quote: "**Detection:** The sources describe no attacker behaviour beyond the shutdown."
  summary: "The sentence is false against the entry's own cited sources and its own next sentence. BleepingComputer (cited in the first body paragraph) says 'the incident involved an unusually high volume of operations' (the body repeats it); forum24/ČTK (cited in the same Detection line) reports the attack came 'přes aplikaci odborového svazu' and was 'aktivován' from an account whose address dates from 2014. The update removed 'and an unusually high volume of operations' from the line but kept the flat 'no attacker behaviour', which the new section now disproves. Narrow it to say the sources give no technical account (tooling, on-host or log-level behaviour) and name the reported access route."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: "cee0a0af04"
  url_or_quote: "the minister said the internal network was destroyed and that rebuilding it may take weeks"
  summary: "Record summary attributes the destruction to the minister. Deník.cz (ČTK) narrates it in its own voice: 'Kyberútok ochromil o víkendu například Portál občana a zlikvidoval vnitřní síť resortu'; only the weeks-long rebuild is the minister's ('Ministr večer zopakoval, že náprava a výstavba nové vnitřní sítě ministerstva mohou trvat týdny'). The section itself attributes it correctly to ČTK, so the summary does not state what the section states. Reword: ČTK reported the internal network was destroyed, and the minister said rebuilding it may take weeks."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: "2556b85660"
  url_or_quote: "Metnar said it cannot yet be confirmed whether the attack came from the direction of China or Russia"
  summary: "Deník.cz says 'nelze zatím potvrdit, zda útok přišel ze směru například Číny či Ruska' (for example China or Russia). The entry drops 'for example' and so presents China and Russia as the two candidate directions. Add 'for example' (or 'such as')."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: "ec110e6982"
  url_or_quote: "the deputy minister names an outside party's application and an account last active in August 2025 in this attack"
  summary: "(low confidence) forum24/ČTK says 'Adresa účtu, ze kterého byl útok aktivován, pochází z roku 2014 a naposled byla aktivní v srpnu 2025'; the feminine 'byla' agrees with 'adresa', so it is the address of the account that was last active, as the section's own wording has it ('the address of the account ... dates from 2014 and was last active in August 2025'). The Defender takeaway (and the Detection line's 'accounts dormant for months') turn this into an account last active in August 2025. Keep 'the address of the account' in the action sentence."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign
  claim_id: "f4558068ee"
  url_or_quote: "**Triage:** benign authenticator enrolments come from the user's own device and address; the signal is an enrolment seconds after a sign-in whose MFA came from a datacenter address"
  summary: "(low confidence) The cited Huntress page states no baseline for benign enrolments; it gives the signal as 'a new authenticator ... registered within a minute or two of a My Sign-Ins sign-in from a datacenter address'. The first clause is the entry's own inference cited to Huntress. The page also warns that 'Cloudflare WARP and several commercial VPN exits' carry 'thousands of legitimate users', so a datacenter-sourced MFA alone is not a clean discriminator (VPN/VDI users are the lookalike). Either drop the unsourced first clause or name the VPN/VDI lookalike."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign
  claim_id: "4b5e078128"
  url_or_quote: "The lasting controls Huntress names are phishing-resistant authentication and a Conditional Access policy on the \"Register security information\" user action"
  summary: "(low confidence) Huntress says 'the best defenses are phishing-resistant authentication and detections built on behavior, not IP reputation', and its Harden list also names restricting OAuth app consent and requiring compliant devices; the page never calls any control 'lasting' and does not single these two out. 'The lasting controls Huntress names are' reads as exclusive and as Huntress's own label. Say 'Huntress also lists' or quote its 'best defenses' wording."
- code: F11
  category: editorial-advisory
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  url_or_quote: "techniques: [T1190]"
  summary: "(low confidence) The new section says 'The sources do not say whether the application was exploited through a flaw or reached with valid credentials'; T1190 now rests only on Deník N's unconfirmed single-source flaw claim, which the sourcing note calls unconfirmed. Consider whether T1190 still belongs or the entry should state it rests on that unconfirmed report."
```

## Retro

scope header gave 34 claims in one read and the pages: block mapped each claim to a cached body, so one cat per page sufficed
absence claim 8bccb639db needed one extra grep because its mentions block listed only the BleepingComputer page; listing the ČTK pages' flaw and credential terms in mentions would have settled it
none otherwise

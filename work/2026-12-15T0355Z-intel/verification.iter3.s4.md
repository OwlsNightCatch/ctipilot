**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-15T05:10:21Z · ended_at=2026-12-15T05:16:02Z · duration_seconds=341

## Verification report: 2026-12-15T0355Z-intel (iter3.s4, role post-fix)

### Deltas

- 9 (Booba record summary hedge): confirmed fixed. The record says Unit 42 'says it does not appear to run a ransomware-as-a-service programme', matching 'This group does not appear to be using ransomware-as-a-service (RaaS) operations at this time.'
- 10 (Booba main analysis vs Unit 42 patterns): confirmed fixed. The word diff removes 'no public investigation has reconstructed how Booba gets in'; 'no victim confirms a route' stays and the Detection line cites Unit 42's typical routes, consistent with the page.
- 11 (Booba section edit narration): partly fixed. 'the earlier update carried' is gone and the Wednesday 2026-12-09 ransomware.live date is stated, but the clause now ends on the Inside IT citation, which does not carry that date (Nau.ch does): new F3 on claim 2efd867402.
- 12 (Booba sourcing_note): confirmed fixed. Proven Data/The Record differences are separated from Unit 42, and the school case names the school's statement plus the group's own claim (Inside IT raw HTML: 'Zum Angriff hat sich die Ransomware-Bande Booba Project alias Booba Team bekannt').
- 15 (Czech Detection cite): confirmed fixed. The NemesIIS clause ends on Novinky.cz, which carries CVE-2026-142748, 'Microsoft chybu oznámil v úterý 8. prosince a ve stejný den vydal opravu' and a headline saying the fix came two days before the attack (ministry detected the attack Thursday 10 December).

### F3 Citation does not support the claim

#1 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · claim 2efd867402 · "which is earlier than the Wednesday 2026-12-09 date ransomware.live gave for the attack"
  The clause ends on the Inside IT citation only, but the Inside IT article (raw HTML article body, 0 hits for ransomware.live, Mittwoch) never mentions ransomware.live or a Wednesday listing. That date comes from Nau.ch (Keystone-SDA, 2026-12-11): 'Am Donnerstagmorgen tauchte die Primarschule Wilen auf dem Portal ransomware.live auf. Die Schule sei am Mittwoch Ziel eines Hackerangriffs geworden, heisst es dort.' Fix: end that comparison with a Nau.ch citation (already in sources[]) or split it into its own cited sentence. Note the cached Inside IT extract is the paywall teaser; the article text sits in the cached raw HTML (JSON blocks), where discovery on 21 November, the encryption, the police report, the 28 GB claim and the 95/3 victim count all read as the entry states.
  class: date

#2 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · claim 78300b528d · "having found no affiliate recruitment posts, forum presence or Telegram channels"
  Unit 42: 'Researchers have found no public affiliate recruitment posts, dark web forum presence or Telegram channels tied to the group, suggesting a private, invite-only network.' The entry drops the bounds 'public' and 'dark web' and credits the search to Unit 42 ('having found') where the page says 'Researchers'. Restore 'public' and 'dark web forum' and attribute as the page does.
  class: modality

#3 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim 7893f0eb2e · "without saying whether a flaw or a valid account was used"
  (low confidence) The summary makes the deputy minister the subject of the silence. The ČTK texts on forum24.cz and denik.cz report what Klučka said (union application on the external internet, account address from 2014 last active August 2025) but do not report him declining or being asked about flaw versus credentials; the body and record correctly say 'The sources do not say'. Suggest 'the reports do not say whether a flaw or a valid account was used'.
  class: modality

#4 · 2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign · claim e78e42d86b · "Huntress assesses the kit is a variant of RedLogin."
  (low confidence) Huntress: 'We assess with moderate-to-high confidence that Hostile Harbor is a new variant or customized version of RedLogin', and elsewhere 'it may overlap with RedLogin'. The summary keeps 'assesses' but drops the confidence level the body states; adding 'with moderate-to-high confidence' keeps the hedge on the one attribution the entry makes.
  class: attribution

### F4 Unsupported / hallucinated facts

#5 · 2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign · claim 155771fc08 · "techniques: [T1557, T1566.002, T1556.006, T1078.004, T1090.002, T1564.008]"
  (low confidence) T1556.006 is Modify Authentication Process: Multi-Factor Authentication (disabling or altering MFA defences). Huntress's own ATT&CK table maps the authenticator enrolment to 'Account Manipulation: Device Registration (T1098.005)': 'registered a code-only OATH TOTP authenticator named NO_DEVICE ... to retain access even after password resets', and nowhere maps T1556.006. The cited page does not describe MFA being disabled or modified, so T1098.005 (page-stated, absent from the list) fits the described behaviour; consider swapping.
  class: attribution

### F11 Editorial / less-is-more flags

#6 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · "techniques: [T1190]"
  (low confidence) T1190 (Exploit Public-Facing Application) now rests only on Deník N's unconfirmed anonymous-source flaw claim, while the new section says 'The sources do not say whether the application was exploited through a flaw or reached with valid credentials'. Not contradicted, but the mapping is the least supported field after this update; the main agent may keep it as the hedged vector or drop it.

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 4)

Coverage: no missed angle found (shard s4; the whole-run checks belong to s1)
Claims: 35 in scope, 35 with a verdict row (F3 4, F4 1, ok 30)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
  claim_id: "2efd867402"
  url_or_quote: "which is earlier than the Wednesday 2026-12-09 date ransomware.live gave for the attack"
  summary: "The clause ends on the Inside IT citation only, but the Inside IT article (raw HTML article body, 0 hits for ransomware.live, Mittwoch) never mentions ransomware.live or a Wednesday listing. That date comes from Nau.ch (Keystone-SDA, 2026-12-11): 'Am Donnerstagmorgen tauchte die Primarschule Wilen auf dem Portal ransomware.live auf. Die Schule sei am Mittwoch Ziel eines Hackerangriffs geworden, heisst es dort.' Fix: end that comparison with a Nau.ch citation (already in sources[]) or split it into its own cited sentence. Note the cached Inside IT extract is the paywall teaser; the article text sits in the cached raw HTML (JSON blocks), where discovery on 21 November, the encryption, the police report, the 28 GB claim and the 95/3 victim count all read as the entry states."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
  claim_id: "78300b528d"
  url_or_quote: "having found no affiliate recruitment posts, forum presence or Telegram channels"
  summary: "Unit 42: 'Researchers have found no public affiliate recruitment posts, dark web forum presence or Telegram channels tied to the group, suggesting a private, invite-only network.' The entry drops the bounds 'public' and 'dark web' and credits the search to Unit 42 ('having found') where the page says 'Researchers'. Restore 'public' and 'dark web forum' and attribute as the page does."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: "7893f0eb2e"
  url_or_quote: "without saying whether a flaw or a valid account was used"
  summary: "(low confidence) The summary makes the deputy minister the subject of the silence. The ČTK texts on forum24.cz and denik.cz report what Klučka said (union application on the external internet, account address from 2014 last active August 2025) but do not report him declining or being asked about flaw versus credentials; the body and record correctly say 'The sources do not say'. Suggest 'the reports do not say whether a flaw or a valid account was used'."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign
  claim_id: "e78e42d86b"
  url_or_quote: "Huntress assesses the kit is a variant of RedLogin."
  summary: "(low confidence) Huntress: 'We assess with moderate-to-high confidence that Hostile Harbor is a new variant or customized version of RedLogin', and elsewhere 'it may overlap with RedLogin'. The summary keeps 'assesses' but drops the confidence level the body states; adding 'with moderate-to-high confidence' keeps the hedge on the one attribution the entry makes."
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: 2026-12-15/hostile-harbor-aitm-kit-enrols-own-authenticator-after-sign
  claim_id: "155771fc08"
  url_or_quote: "techniques: [T1557, T1566.002, T1556.006, T1078.004, T1090.002, T1564.008]"
  summary: "(low confidence) T1556.006 is Modify Authentication Process: Multi-Factor Authentication (disabling or altering MFA defences). Huntress's own ATT&CK table maps the authenticator enrolment to 'Account Manipulation: Device Registration (T1098.005)': 'registered a code-only OATH TOTP authenticator named NO_DEVICE ... to retain access even after password resets', and nowhere maps T1556.006. The cited page does not describe MFA being disabled or modified, so T1098.005 (page-stated, absent from the list) fits the described behaviour; consider swapping."
- code: F11
  category: editorial-advisory
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  url_or_quote: "techniques: [T1190]"
  summary: "(low confidence) T1190 (Exploit Public-Facing Application) now rests only on Deník N's unconfirmed anonymous-source flaw claim, while the new section says 'The sources do not say whether the application was exploited through a flaw or reached with valid credentials'. Not contradicted, but the mapping is the least supported field after this update; the main agent may keep it as the hedged vector or drop it."
```

## Retro

The Inside IT cached extract is the paywall teaser; the article text is only in the raw HTML JSON blocks. A scope row for such a page should point at the raw copy (other:) and say the extract is truncated, because the extract grep shows 0 hits for every claim.
None else; the page-by-page grep plus review views kept this shard to about 25 calls.

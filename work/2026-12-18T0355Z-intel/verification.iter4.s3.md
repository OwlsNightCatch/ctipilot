**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-18T05:33:34Z · ended_at=2026-12-18T05:37:17Z · duration_seconds=223

## Verification report: 2026-12-18T0355Z-intel (iter4.s3, role post-fix)

### Deltas

- 7 (SIG rewritten around SIG's own notice): confirmed fixed for the counts and data classes ('plusieurs milliers de clients particuliers', 'Les entreprises ne sont pas touchées'); the rewrite introduced the two new F3 clauses (online service, impersonation channels) reported here
- 8 (registry summary counts): confirmed fixed, it now states several thousand private customers and no vector or actor, as the SIG notice does
- 9 (SIG source date): confirmed fixed, the notice prints no date (cached copy marks date_guess as inferred), source date is the read day 2026-12-18 and the sourcing_note names the relays' 2026-12-17 statement
- 10 (SIG as primary): confirmed fixed, ww2.sig-ge.ch/vol-donnees is the first source, role primary, relays corroborating
- 11 (PingAM 'administrative changes'): confirmed fixed, body Detection, actions[0] and immediate_action read 'changes made, accounts created and tokens issued' with no 'administrative'
- 12 (PingAM Exposure scope): confirmed fixed, Exposure reads 'a self-hosted PingAM in one of the listed ranges ... whose top-level realm publishes a self-service registration journey'

### F3 Citation does not support the claim

#1 · 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data · claim a57bbac477 · "says that on 2026-12-16 data of several thousand private customers, mainly customer and contract numbers, postal and e-mail addresses and phone numbers, was stolen through an online service; no bank data or passwords were taken and businesses are not affected ([SIG, 2026-12-18](https://ww2.sig-ge.ch/vol-donnees))"
  The SIG notice says 'Le 16 décembre, SIG a été victime d'un vol de données concernant plusieurs milliers de clients particuliers' and lists the data classes, but nowhere says the theft went through an online service (no 'en ligne', 'formulaire' or 'service' tied to the theft; its only service mention is 'Certains services digitaux ont été suspendus'). 'Via un service en ligne' is Keystone-ATS's description on bluewin and 'Le service en ligne attaqué' is 20 Minutes. The clause cites SIG alone and gives SIG as the speaker. Move 'through an online service' to a clause cited to the relays and attribute it to them. The summary and the registry note carry the same 'SIG says ... through an online service' phrasing, so align them.
  class: scope

#2 · 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data · claim 8434fcb6a7 · "SIG warns that e-mails, texts or WhatsApp messages posing as SIG may follow and advises checking the sender, and Keystone-ATS reports no fraudulent use observed ([Keystone-ATS via bluewin, 2026-12-17](https://www.bluewin.ch/fr/infos/suisse/gen-ve-les-sig-victimes-d-un-vol-de-donn-es-de-clients-li.3718124))"
  The cited bluewin page says only 'Avec les données volées, des personnes malveillantes pourraient se faire passer pour l'entreprise dans des communications. En cas de doute, il ne faut cliquer sur aucun lien, ni ouvrir aucune pièce jointe.' and 'Aucune utilisation frauduleuse n'a été constatée.' It names no SMS or WhatsApp and no sender check. Those details are on SIG's notice ('e-mails, SMS ou messages WhatsApp', 'vérifier la fiabilité de l'expéditeur') and on 20 Minutes ('e-mail, SMS, WhatsApp, téléphone'). Add the SIG notice (and 20 Minutes) as citations for the warning and keep bluewin for the no-fraudulent-use clause.
  class: scope

### Verdict

NEEDS_FIXES (truth: 2, editorial: 0, advisory: 0)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 35 in scope, 35 with a verdict row (F3 2, ok 33)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data
  claim_id: "a57bbac477"
  url_or_quote: "says that on 2026-12-16 data of several thousand private customers, mainly customer and contract numbers, postal and e-mail addresses and phone numbers, was stolen through an online service; no bank data or passwords were taken and businesses are not affected ([SIG, 2026-12-18](https://ww2.sig-ge.ch/vol-donnees))"
  summary: "The SIG notice says 'Le 16 décembre, SIG a été victime d'un vol de données concernant plusieurs milliers de clients particuliers' and lists the data classes, but nowhere says the theft went through an online service (no 'en ligne', 'formulaire' or 'service' tied to the theft; its only service mention is 'Certains services digitaux ont été suspendus'). 'Via un service en ligne' is Keystone-ATS's description on bluewin and 'Le service en ligne attaqué' is 20 Minutes. The clause cites SIG alone and gives SIG as the speaker. Move 'through an online service' to a clause cited to the relays and attribute it to them. The summary and the registry note carry the same 'SIG says ... through an online service' phrasing, so align them."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data
  claim_id: "8434fcb6a7"
  url_or_quote: "SIG warns that e-mails, texts or WhatsApp messages posing as SIG may follow and advises checking the sender, and Keystone-ATS reports no fraudulent use observed ([Keystone-ATS via bluewin, 2026-12-17](https://www.bluewin.ch/fr/infos/suisse/gen-ve-les-sig-victimes-d-un-vol-de-donn-es-de-clients-li.3718124))"
  summary: "The cited bluewin page says only 'Avec les données volées, des personnes malveillantes pourraient se faire passer pour l'entreprise dans des communications. En cas de doute, il ne faut cliquer sur aucun lien, ni ouvrir aucune pièce jointe.' and 'Aucune utilisation frauduleuse n'a été constatée.' It names no SMS or WhatsApp and no sender check. Those details are on SIG's notice ('e-mails, SMS ou messages WhatsApp', 'vérifier la fiabilité de l'expéditeur') and on 20 Minutes ('e-mail, SMS, WhatsApp, téléphone'). Add the SIG notice (and 20 Minutes) as citations for the warning and keep bluewin for the no-fraudulent-use clause."
```

## Retro

The Ping advisory SECADV202609 redirects to a sign-in page, so the fixed-build question rests on the EUVD and GHSA text alone; one fetch attempt confirmed it.
Cited-clause adjacency on relay pages (bluewin versus SIG notice versus 20 Minutes) needed a read of all three bodies; a ledger row that listed which co-cited page carries which detail would save that.

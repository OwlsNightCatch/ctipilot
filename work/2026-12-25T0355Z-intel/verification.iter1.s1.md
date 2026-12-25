**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-25T04:33:03Z · ended_at=2026-12-25T04:40:26Z · duration_seconds=443

## Verification report: 2026-12-25T0355Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#1 · 2026-12-25/oberentfelden-utility-customer-data-copied-at-software · claim f1b576e3e5 · ""Customers are told to check payment IBANs and change reused portal passwords." (summary) vs https://www.oberentfelden.ch/_rte/information/3100051"
  The page says "Ändern Sie vorsorglich Ihr Passwort für das Kundenportal sowie bei anderen Diensten, sofern Sie dort dasselbe Passwort verwenden": change the customer-portal password as a precaution (whether or not it is reused), and also the same password on other services. The summary tells a customer with a unique portal password to do nothing. Fix: "change the customer-portal password, and any other account that uses the same one".
  class: scope

#2 · 2026-12-25/oberentfelden-utility-customer-data-copied-at-software · claim 50ad87e09a · ""Expect fraudulent payment requests using the copied data: check any IBAN against the commune's official account and change customer-portal passwords that are reused elsewhere" vs https://www.oberentfelden.ch/_rte/information/3100051"
  Same narrowing as the summary: the page advises changing the portal password as a precaution, plus on other services that share it, not only "passwords that are reused elsewhere". The lead also hardens the page's caution ("Seien Sie vorsichtig bei ungewöhnlichen Zahlungsaufforderungen oder Aufforderungen zur Bekanntgabe persönlicher Daten") into a forecast that requests "using the copied data" will come. Fix: "Be wary of unusual payment or data requests, check any IBAN against the commune's official account, and change the customer-portal password, plus any other account that uses the same one".
  class: scope

### F6 Strengthen primary source

#4 · 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application · "https://www.finanzwire.com/press-release/vaudoise-assurances-etr-la-vaudoise-assurances-confrontee-a-un-vol-de-donnees-gxDwG1VDlAS"
  This fire added Vaudoise's own release of 22 December (the victim statement, fetched and resolving) with role corroborating and left the blue News Keystone-SDA relay as the first, primary record. The victim statement is the primary source kind. Fix: move the release to the first sources[] record with role primary and make blue News corroborating.

### F8 Needs more research

#3 · 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina · claim 2c6b6a9afa, 8b1c4ef283 · ""ideally straight to its hotfix release" (body) / "ideally straight to the hotfix release of 15.1.2" (actions[2]) vs https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/"
  The vendor names the target version: "auf Version 15.1.2 zu aktualisieren, am besten direkt auf den Hotfix 15.1.2.1". Both places drop "15.1.2.1", which SEPPmail's revision history (https://docs.seppmail.com/en/20_revision-history.html) lists as "Hotfix release 15.1.2.1 2026-12-21", already out. The entry also calls the unreleased GINA fix "the hotfix" (actions[1] "Install SEPPmail's hotfix once released"), so a responder can read the upgrade step as waiting for that fix. Fix: write "15.1.2.1 (released 21 December, not the GINA hotfix still to come)" in the Defender takeaway and in actions[2].
  class: version

### F10 Missed angles

#5 · 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root · "https://ubuntu.com/security/CVE-2026-99362"
  Ubuntu's page (last updated 25 December) now lists linux-hwe-5.15 on 20.04 "Fixed in 5.15.0-217.227~20.04.1 (Fix available with Ubuntu Pro)", 22.04 linux-gke "Fixed in 5.15.0-1123.129", linux-azure-fde "Fixed in 5.15.0-1130.139", and 16.04 generic fixed via the Legacy Support add-on. The stored entry still says in actions[0] "while 20.04's 5.15 HWE kernel and some Ubuntu flavours are still listed vulnerable", and its 2026-12-24 update names linux-gke, linux-azure-fde and the 20.04 HWE kernel as vulnerable. S1 flagged this; the run dropped it with "reader step unchanged. Reopen on exploitation or a changed fixed version", but the fixed versions did change and the reader can now patch. Fix: append an update record (actions[0], cves[].fixed, section) as on 2026-12-24 and drop or rewrite the run note line. Search: "Ubuntu CVE-2026-99362 linux-hwe-5.15 focal fixed".
  class: fix

### F11 Editorial / less-is-more flags

#6 · 2026-12-25/oberentfelden-utility-customer-data-copied-at-software · claim 60cfa943a7 · ""It is a Swiss communal supplier compromise, so other customers of the same provider may hear from it.""
  Unsourced speculation that gives the reader nothing to do: the notice names no provider and no other customer, and "may hear from it" does not say what would happen. Delete it, or state the relevance ground plainly (a Swiss communal utility's customer data copied at its software supplier).

#7 · 2026-12-25/oberentfelden-utility-customer-data-copied-at-software · claim c38f45568a · ""the utility writes to all active ones by post""
  The page says the active customers "werden baldmöglichst auch auf dem Postweg über den Vorfall und die empfohlenen Vorsichtsmassnahmen informiert" (will also be informed by post as soon as possible), so letters may not have arrived. Write "will write to all active customers by post".
  class: modality

#8 · 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina · claim 833c3c85b3 · ""**Exposure:** SEPPmail appliances running GINA.""
  The line leaves out SEPPmail.cloud, where the body says exploitation happened. The vendor's own sentence for cloud customers, "There is no acute risk for cloud customers" (status page, 24 December), appears nowhere in the entry, so a cloud tenant cannot tell whether it has anything to do. Add one clause: cloud customers need no action, GINA is switched off by the vendor, which contacts affected customers directly.
  class: scope

#9 · 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application · claim 277e0eed59 · ""Added Vaudoise's own release of 22 December as a source ... and named it in the sourcing note; no reader-facing change.""
  sources[] and sourcing_note both render on the entry page (site/build.py appends sourcing_note to the fact rail), so "no reader-facing change" is inaccurate. The record is internal and never rendered; drop the last clause.

### Verdict

NEEDS_FIXES (truth: 2, editorial: 3, advisory: 4)

Coverage: 1 F10: a changed-fixed-version update to the stored NFS2ROOT entry was found by the fire and dropped. No other missed angle found (Starface, CatDV, Trellix HX and Movable Type are already in the store; two reference searches found nothing further on SEPPmail or Oberentfelden).
Claims: 32 in scope, 32 with a verdict row (F3 2, ok 30)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-25/oberentfelden-utility-customer-data-copied-at-software
  claim_id: f1b576e3e5
  url_or_quote: '"Customers are told to check payment IBANs and change reused portal passwords." (summary) vs https://www.oberentfelden.ch/_rte/information/3100051'
  summary: 'The page says "Ändern Sie vorsorglich Ihr Passwort für das Kundenportal sowie bei anderen Diensten, sofern Sie dort dasselbe Passwort verwenden": change the customer-portal password as a precaution (whether or not it is reused), and also the same password on other services. The summary tells a customer with a unique portal password to do nothing. Fix: "change the customer-portal password, and any other account that uses the same one".'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-25/oberentfelden-utility-customer-data-copied-at-software
  claim_id: 50ad87e09a
  url_or_quote: '"Expect fraudulent payment requests using the copied data: check any IBAN against the commune''s official account and change customer-portal passwords that are reused elsewhere" vs https://www.oberentfelden.ch/_rte/information/3100051'
  summary: 'Same narrowing as the summary: the page advises changing the portal password as a precaution, plus on other services that share it, not only "passwords that are reused elsewhere". The lead also hardens the page''s caution ("Seien Sie vorsichtig bei ungewöhnlichen Zahlungsaufforderungen oder Aufforderungen zur Bekanntgabe persönlicher Daten") into a forecast that requests "using the copied data" will come. Fix: "Be wary of unusual payment or data requests, check any IBAN against the commune''s official account, and change the customer-portal password, plus any other account that uses the same one".'
- code: F8
  category: needs-more-research
  class: version
  entry: 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina
  claim_id:
  - 2c6b6a9afa
  - 8b1c4ef283
  url_or_quote: '"ideally straight to its hotfix release" (body) / "ideally straight to the hotfix release of 15.1.2" (actions[2]) vs https://www.seppmail.com/de/sicherheitsinformation-gina-vorbergehend-deaktiviert/'
  summary: 'The vendor names the target version: "auf Version 15.1.2 zu aktualisieren, am besten direkt auf den Hotfix 15.1.2.1". Both places drop "15.1.2.1", which SEPPmail''s revision history (https://docs.seppmail.com/en/20_revision-history.html) lists as "Hotfix release 15.1.2.1 2026-12-21", already out. The entry also calls the unreleased GINA fix "the hotfix" (actions[1] "Install SEPPmail''s hotfix once released"), so a responder can read the upgrade step as waiting for that fix. Fix: write "15.1.2.1 (released 21 December, not the GINA hotfix still to come)" in the Defender takeaway and in actions[2].'
- code: F6
  category: strengthen-primary-source
  entry: 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application
  url_or_quote: https://www.finanzwire.com/press-release/vaudoise-assurances-etr-la-vaudoise-assurances-confrontee-a-un-vol-de-donnees-gxDwG1VDlAS
  summary: 'This fire added Vaudoise''s own release of 22 December (the victim statement, fetched and resolving) with role corroborating and left the blue News Keystone-SDA relay as the first, primary record. The victim statement is the primary source kind. Fix: move the release to the first sources[] record with role primary and make blue News corroborating.'
- code: F10
  category: missed-angle
  class: fix
  entry: 2026-11-27/cve-2026-99362-nfs2root-linux-nfsd-unauth-heap-overflow-root
  url_or_quote: https://ubuntu.com/security/CVE-2026-99362
  summary: 'Ubuntu''s page (last updated 25 December) now lists linux-hwe-5.15 on 20.04 "Fixed in 5.15.0-217.227~20.04.1 (Fix available with Ubuntu Pro)", 22.04 linux-gke "Fixed in 5.15.0-1123.129", linux-azure-fde "Fixed in 5.15.0-1130.139", and 16.04 generic fixed via the Legacy Support add-on. The stored entry still says in actions[0] "while 20.04''s 5.15 HWE kernel and some Ubuntu flavours are still listed vulnerable", and its 2026-12-24 update names linux-gke, linux-azure-fde and the 20.04 HWE kernel as vulnerable. S1 flagged this; the run dropped it with "reader step unchanged. Reopen on exploitation or a changed fixed version", but the fixed versions did change and the reader can now patch. Fix: append an update record (actions[0], cves[].fixed, section) as on 2026-12-24 and drop or rewrite the run note line. Search: "Ubuntu CVE-2026-99362 linux-hwe-5.15 focal fixed".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-25/oberentfelden-utility-customer-data-copied-at-software
  claim_id: 60cfa943a7
  url_or_quote: '"It is a Swiss communal supplier compromise, so other customers of the same provider may hear from it."'
  summary: 'Unsourced speculation that gives the reader nothing to do: the notice names no provider and no other customer, and "may hear from it" does not say what would happen. Delete it, or state the relevance ground plainly (a Swiss communal utility''s customer data copied at its software supplier).'
- code: F11
  category: editorial-advisory
  class: modality
  entry: 2026-12-25/oberentfelden-utility-customer-data-copied-at-software
  claim_id: c38f45568a
  url_or_quote: '"the utility writes to all active ones by post"'
  summary: The page says the active customers "werden baldmöglichst auch auf dem Postweg über den Vorfall und die empfohlenen Vorsichtsmassnahmen informiert" (will also be informed by post as soon as possible), so letters may not have arrived. Write "will write to all active customers by post".
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-25/seppmail-gina-self-registration-flaw-exploited-disable-gina
  claim_id: 833c3c85b3
  url_or_quote: '"**Exposure:** SEPPmail appliances running GINA."'
  summary: 'The line leaves out SEPPmail.cloud, where the body says exploitation happened. The vendor''s own sentence for cloud customers, "There is no acute risk for cloud customers" (status page, 24 December), appears nowhere in the entry, so a cloud tenant cannot tell whether it has anything to do. Add one clause: cloud customers need no action, GINA is switched off by the vendor, which contacts affected customers directly.'
- code: F11
  category: editorial-advisory
  entry: 2026-12-23/vaudoise-personal-data-taken-through-a-connected-application
  claim_id: 277e0eed59
  url_or_quote: '"Added Vaudoise''s own release of 22 December as a source ... and named it in the sourcing note; no reader-facing change."'
  summary: sources[] and sourcing_note both render on the entry page (site/build.py appends sourcing_note to the fact rail), so "no reader-facing change" is inaccurate. The record is internal and never rendered; drop the last clause.
```

## Retro

The fire's borderline-drop lines had to be checked by hand against stored entries (actions and newest section); a drop whose finding says "novelty: update-of" could be listed in the shard brief with the stored sentence it would change.
The scope file and cached bodies were sufficient for all 32 claims; only the NFS2ROOT check and the Vaudoise release needed extra reads.

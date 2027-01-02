**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T05:18:58Z · ended_at=2027-01-02T05:24:04Z · duration_seconds=306

## Verification report: 2027-01-02T0355Z-intel (iter1.s2, role first)

### F3 Citation does not support the claim

#3 · 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated · claim 7c18b0afec · ""Two-factor authentication does not protect, because the same technique recovers TOTP secrets""
  The advisory says 'Two-factor authentication is not sufficient protection, because the same technique can be used to recover TOTP secrets.' Both hedges are dropped. Fix: 'Two-factor authentication is not sufficient protection, because the same technique can recover TOTP secrets'. Same class, minor: headline, summary and actions[0] say 'there is no workaround' where the page says 'There is no known workaround'.
  class: modality

### F4 Unsupported / hallucinated facts

#1 · 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated · claim 5455b19012 · "actions[0]: "Upgrade every Rocket.Chat server now to the 1 January 2027 fixed release of its branch""
  No cited page dates the fixed releases 1 January 2027, and the date is wrong. The advisory was published 2027-01-01 and its Remediation names versions only. The releases were published on 31 December 2026: GitHub release API published_at 2026-12-31T17:38:39Z for 9.1.3 and 18:01:11Z for 8.5.8 (also 31 December for 8.6.7 to 9.0.3; release records last updated 2027-01-01T16:50Z). An operator could take a 31 December build for a pre-fix one. Fix: delete '1 January 2027'.
  class: date

### F8 Needs more research

#4 · 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated · "summary: "Upgrade to the fixed release of your branch"; actions[0]: "fixed release of its branch"; Exposure: "below the fixed release of their branch""
  Dropped condition that changes what to do. The advisory lists 'affected < 8.5.8 · patched 8.5.8' and no fix on any line below 8.5, so a 7.x or 8.0 to 8.4 server has no fixed release on its branch and must move to 8.5.8 or later. Ostorlab likewise: 'Meteor 2.x has to migrate to Meteor 3 first'. Fix: in actions[0] and summary add 'servers older than 8.5 move to 8.5.8 or later' (it can take the place of '1 January 2027' and '(advisory GHSA-c4hh-x6mf-88r9)'); optionally note the Meteor 2.x migration in Exposure.
  class: fix

### F11 Editorial / less-is-more flags

#5 · 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated · ""**Defender takeaway:** upgrading does not remove an attacker who already has access, so treat an exposed server as possibly compromised until the account review is done""
  The account review is stated three times (Detection item 1, Defender takeaway, actions[1]); cut the takeaway or fold 'upgrading does not remove an attacker' into actions[1]. Also the second Exposure sentence ('Rocket.Chat servers below ... enabled') has no verb: add 'are affected'.

#6 · 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated · ""search DDP messages for `__proto__`, `$expr` and `requestLoginTokenForUser`""
  Ostorlab gives requestLoginTokenForUser as the method of the sibling CVE-2026-162164 (accounts-passwordless); the exploited path's method is /users/updateAsync (advisory and VulnCheck), which this item omits and only Triage names. Fix: name /users/updateAsync in the item and mark requestLoginTokenForUser as the CVE-2026-162164 marker.

#7 · 2027-01-01/france-suspends-tax-applications-as-a-wave-of-attacks-hits · "updates[0].summary: "The Interior Ministry established on 31 December that data at France Titres had been compromised and that personal data may have been stolen, and is closing all its public websites for three days.""
  The record summary states less than its section, which also reports the ANSSI e-voting reassessment, the Bourges website defacement and the 13.3 million Housing Ministry claim. Add one sentence for the Bourges defacement and the Housing Ministry claim (check 10d).

### F13 Analytical link as fact

#2 · 2027-01-01/france-suspends-tax-applications-as-a-wave-of-attacks-hits · claim 629b8ad7b6 · ""0xRuby claims about 13.3 million profiles from Housing Ministry applications; the ministry had not responded ([Le Figaro, 2027-01-01](...))""
  The Le Figaro page names no pseudonym ('0xRuby' appears nowhere on it). It says 'Le pirate informatique, qui aurait déjà ciblé le cadastre et l’Assemblée nationale' and relays FrenchBreaches. Fix: add https://www.cyberattaque.org/cyberattaque-du-ministere-du-logement-133-millions-de-personnes-revendiquees/ (2027-01-01, read fresh: 'le hacker 0xRuby affirme avoir dérobé plus de 1,45 milliard d’enregistrements ... du ministère du Logement ... 13,3 millions de personnes') to sources and cite it for the name, or write 'A hacker claims'.
  class: attribution

### Verdict

NEEDS_FIXES (truth: 3, editorial: 1, advisory: 3)

Coverage: no missed angle found in this shard's two entries (whole-run checks 19 and 20 belong to shard s1)
Claims: 33 in scope, 33 with a verdict row (F13 1, F3 1, F4 1, ok 30)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: date
  entry: 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated
  claim_id: 5455b19012
  url_or_quote: 'actions[0]: "Upgrade every Rocket.Chat server now to the 1 January 2027 fixed release of its branch"'
  summary: 'No cited page dates the fixed releases 1 January 2027, and the date is wrong. The advisory was published 2027-01-01 and its Remediation names versions only. The releases were published on 31 December 2026: GitHub release API published_at 2026-12-31T17:38:39Z for 9.1.3 and 18:01:11Z for 8.5.8 (also 31 December for 8.6.7 to 9.0.3; release records last updated 2027-01-01T16:50Z). An operator could take a 31 December build for a pre-fix one. Fix: delete ''1 January 2027''.'
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2027-01-01/france-suspends-tax-applications-as-a-wave-of-attacks-hits
  claim_id: 629b8ad7b6
  url_or_quote: '"0xRuby claims about 13.3 million profiles from Housing Ministry applications; the ministry had not responded ([Le Figaro, 2027-01-01](...))"'
  summary: 'The Le Figaro page names no pseudonym (''0xRuby'' appears nowhere on it). It says ''Le pirate informatique, qui aurait déjà ciblé le cadastre et l’Assemblée nationale'' and relays FrenchBreaches. Fix: add https://www.cyberattaque.org/cyberattaque-du-ministere-du-logement-133-millions-de-personnes-revendiquees/ (2027-01-01, read fresh: ''le hacker 0xRuby affirme avoir dérobé plus de 1,45 milliard d’enregistrements ... du ministère du Logement ... 13,3 millions de personnes'') to sources and cite it for the name, or write ''A hacker claims''.'
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated
  claim_id: 7c18b0afec
  url_or_quote: '"Two-factor authentication does not protect, because the same technique recovers TOTP secrets"'
  summary: 'The advisory says ''Two-factor authentication is not sufficient protection, because the same technique can be used to recover TOTP secrets.'' Both hedges are dropped. Fix: ''Two-factor authentication is not sufficient protection, because the same technique can recover TOTP secrets''. Same class, minor: headline, summary and actions[0] say ''there is no workaround'' where the page says ''There is no known workaround''.'
- code: F8
  category: needs-more-research
  class: fix
  entry: 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated
  url_or_quote: 'summary: "Upgrade to the fixed release of your branch"; actions[0]: "fixed release of its branch"; Exposure: "below the fixed release of their branch"'
  summary: 'Dropped condition that changes what to do. The advisory lists ''affected < 8.5.8 · patched 8.5.8'' and no fix on any line below 8.5, so a 7.x or 8.0 to 8.4 server has no fixed release on its branch and must move to 8.5.8 or later. Ostorlab likewise: ''Meteor 2.x has to migrate to Meteor 3 first''. Fix: in actions[0] and summary add ''servers older than 8.5 move to 8.5.8 or later'' (it can take the place of ''1 January 2027'' and ''(advisory GHSA-c4hh-x6mf-88r9)''); optionally note the Meteor 2.x migration in Exposure.'
- code: F11
  category: editorial-advisory
  entry: 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated
  url_or_quote: '"**Defender takeaway:** upgrading does not remove an attacker who already has access, so treat an exposed server as possibly compromised until the account review is done"'
  summary: 'The account review is stated three times (Detection item 1, Defender takeaway, actions[1]); cut the takeaway or fold ''upgrading does not remove an attacker'' into actions[1]. Also the second Exposure sentence (''Rocket.Chat servers below ... enabled'') has no verb: add ''are affected''.'
- code: F11
  category: editorial-advisory
  entry: 2027-01-02/cve-2026-162163-rocket-chat-and-meteor-unauthenticated
  url_or_quote: '"search DDP messages for `__proto__`, `$expr` and `requestLoginTokenForUser`"'
  summary: 'Ostorlab gives requestLoginTokenForUser as the method of the sibling CVE-2026-162164 (accounts-passwordless); the exploited path''s method is /users/updateAsync (advisory and VulnCheck), which this item omits and only Triage names. Fix: name /users/updateAsync in the item and mark requestLoginTokenForUser as the CVE-2026-162164 marker.'
- code: F11
  category: editorial-advisory
  entry: 2027-01-01/france-suspends-tax-applications-as-a-wave-of-attacks-hits
  url_or_quote: 'updates[0].summary: "The Interior Ministry established on 31 December that data at France Titres had been compromised and that personal data may have been stolen, and is closing all its public websites for three days."'
  summary: The record summary states less than its section, which also reports the ANSSI e-voting reassessment, the Bourges website defacement and the 13.3 million Housing Ministry claim. Add one sentence for the Bourges defacement and the Housing Ministry claim (check 10d).
```

## Retro

The one costly step was checking the release date in actions[0]: release pages print no date in the extract, so it took the release feed and API.
A gate WARN for a date in actions[] that no cached page of the entry prints would catch this before verification.
